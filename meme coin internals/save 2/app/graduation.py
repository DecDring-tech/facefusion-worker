"""Graduation strategy ("lead 2") — the one that tested profitable.

Rule: when a pump.fun coin graduates (moves to its PumpSwap pool), look at how much SOL was bought in the very
first block of its launch. If it was >= 21.8568 SOL (and the creator alone didn't buy >= 50 SOL, which is the
scripted fake-cap template), buy right away. Sell everything at 3x, or at -50%, or after 16 hours.

Tested: ~475 coins it was found on (+15%/trade), 233 older coins it had never seen (+19%/trade),
and brand-new coins (forward test). Most trades lose; the ~30% that hit 3x pay for them. Losing days happen.
"""
import asyncio
import os
import sys
import time

from solders.pubkey import Pubkey

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "research"))

MIGRATION_AUTH = "39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg"   # signs every pump.fun graduation ⏳
PUMP = Pubkey.from_string("6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P")
SOL = "So11111111111111111111111111111111111111112"


def canonical_pool(mint):
    """The PumpSwap pool pump.fun creates at graduation — where the coin really trades afterwards."""
    import struct
    amm = Pubkey.from_string("pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA")
    m = Pubkey.from_string(mint)
    auth, _ = Pubkey.find_program_address([b"pool-authority", bytes(m)], PUMP)
    pool, _ = Pubkey.find_program_address([b"pool", struct.pack("<H", 0), bytes(auth), bytes(m),
                                           bytes(Pubkey.from_string(SOL))], amm)
    return str(pool)


async def launch_block(chain, mint, max_pages=300):   # same depth as the tested scan
    """SOL bought in the launch block of `mint`, and how much of it was the creator's own buy."""
    import boomer_study as B                     # trade-event decoder shared with the research scripts
    curve, _ = Pubkey.find_program_address([b"bonding-curve", bytes(Pubkey.from_string(mint))], PUMP)
    sigs, before = [], None
    for _ in range(max_pages):
        p = {"limit": 1000}
        if before:
            p["before"] = before
        r = await chain.rpc("getSignaturesForAddress", [str(curve), p])
        if not r:
            break
        sigs += r
        before = r[-1]["signature"]
        if len(r) < 1000:
            break
    else:
        return None                              # too much history to find the launch quickly: skip
    ok = [x for x in sigs[::-1] if not x.get("err") and x.get("blockTime")]
    if not ok:
        return None
    slot, launch_ts = ok[0]["slot"], ok[0]["blockTime"]
    first = [x for x in ok if x["slot"] == slot][:40]
    sol, dev, creator, skip, fails = 0.0, 0.0, None, None, 0
    for x in first:
        tx = await chain.rpc("getTransaction", [x["signature"], {"encoding": "json",
                                                                 "maxSupportedTransactionVersion": 1}])
        if not tx:
            fails += 1
            continue
        for e in B.trade_events(tx):
            if e["mint"] != mint:
                continue
            if creator is None:
                creator = e["user"]
                if abs((e["vs"] - e["sol"] * 1e9) - 30e9) > 3e9:
                    skip = "not priced in SOL"
            if e["buy"]:
                sol += e["sol"]
                if e["user"] == creator:
                    dev += e["sol"]
    if fails and fails >= len(first) / 2:
        return None                              # same rule as the test: too many unreadable launch txs -> skip
    return {"launch_sol": sol, "dev_sol": dev, "launch_ts": launch_ts, "skip": skip}


class GraduationFeed:
    """Checks for new graduations every second and hands qualifying coins to the engine."""

    def __init__(self, engine):
        self.e = engine
        self.seen_sigs = set()
        self.seen_mints = set()
        self.primed = False
        self.busy = 0
        self.backlog = []          # graduations waiting for a free checker (never silently dropped)
        self.missed = 0

    async def run(self):
        e = self.e
        while True:
            try:
                res = await e.chain.rpc("getSignaturesForAddress",
                                        [MIGRATION_AUTH, {"limit": 25, "commitment": "confirmed"}])
                e.feed_status = f"watching graduations (every {e.s.get('grad_poll_seconds', 4):g}s)"
                for x in res or []:
                    sig = x["signature"]
                    if sig in self.seen_sigs:
                        continue
                    self.seen_sigs.add(sig)
                    if not self.primed or x.get("err"):
                        continue
                    ts = x.get("blockTime") or time.time()
                    if time.time() - ts > 300:
                        continue
                    self.backlog.append((sig, ts))
                self.primed = True
                while self.backlog and self.busy < 6:
                    sig, ts = self.backlog.pop(0)
                    self.busy += 1
                    asyncio.get_running_loop().create_task(self._check(sig, ts))
                if len(self.seen_sigs) > 5000:
                    self.seen_sigs = set(list(self.seen_sigs)[-2000:])
            except Exception as ex:  # noqa: BLE001
                e.feed_status = f"retrying ({ex.__class__.__name__})"
                await asyncio.sleep(3)
            # Helius FREE plan = 1M requests/month: checking every 4s keeps the whole bot under it
            # (every 1s alone would be ~2.6M/month). On the $49 Developer plan set grad_poll_seconds to 1.
            await asyncio.sleep(float(e.s.get("grad_poll_seconds", 4)))

    async def _check(self, sig, ts):
        e, s = self.e, self.e.s
        try:
            tx = None
            for attempt in range(8):        # a brand-new transaction can take a few seconds to be readable
                try:
                    tx = await e.chain.rpc("getTransaction", [sig, {"encoding": "json", "commitment": "confirmed",
                                                                    "maxSupportedTransactionVersion": 1}])
                except Exception:  # noqa: BLE001
                    tx = None
                if tx:
                    break
                await asyncio.sleep(1 + attempt)
            if not tx:
                self.missed += 1
                e.stats["missed_unreadable"] += 1
                e.log(f"⚠️ Couldn't read a graduation transaction after 8 tries — that coin was missed ({sig[:8]}…)")
                return
            # exactly the tested population: pump.fun coins (address ends in "pump"); others were never tested
            mints = sorted({b["mint"] for b in (tx["meta"].get("postTokenBalances") or []) if b["mint"].endswith("pump")})
            for mint in mints:
                if mint in self.seen_mints:
                    continue
                self.seen_mints.add(mint)
                e.stats["seen"] += 1
                row = {"time": e.now(), "mint": mint, "stage": "graduation"}
                lb = None
                for attempt in range(3):
                    try:
                        lb = await launch_block(e.chain, mint)
                        break
                    except Exception:  # noqa: BLE001
                        await asyncio.sleep(2)
                if not lb:
                    e.launch_log.write({**row, "decision": "skip", "reason": "launch not found quickly"})
                    continue
                row.update({"dev_buy_sol": round(lb["dev_sol"], 3), "growth_pct": round(lb["launch_sol"], 2),
                            "age_s": round(ts - lb["launch_ts"])})
                reason = None
                if lb["skip"]:
                    reason = lb["skip"]
                elif lb["dev_sol"] >= 50:
                    reason = f"scripted launch (creator bought {lb['dev_sol']:.0f} SOL)"
                elif ts - lb["launch_ts"] > 7 * 86400:
                    reason = "old coin re-migrating"
                elif lb["launch_sol"] < s["grad_min_launch_block_sol"]:
                    reason = f"launch block only {lb['launch_sol']:.1f} SOL"
                if reason:
                    e.launch_log.write({**row, "decision": "reject", "reason": reason})
                    continue
                e.stats["passed_creation"] += 1
                if time.time() - ts > 120:
                    e.stats["fit_too_late"] += 1
                    e.launch_log.write({**row, "decision": "pass-no-buy", "reason": "fit, but checked too late to buy"})
                    e.log(f"· {mint[:6]}… fits the pattern but was checked {time.time() - ts:.0f}s after graduating — too late, skipped")
                    continue
                ok, why = e._can_open()
                if not ok:
                    e.launch_log.write({**row, "decision": "pass-no-buy", "reason": why})
                    e.log(f"· fits the pattern ({lb['launch_sol']:.0f} SOL launch block) but {why}: {mint[:6]}…")
                    continue
                e.launch_log.write({**row, "decision": "BUY", "reason": f"launch block {lb['launch_sol']:.1f} SOL"})
                await e._grad_buy(mint, lb)
        except Exception as ex:  # noqa: BLE001
            e.log(f"Graduation check issue: {ex.__class__.__name__}: {str(ex)[:80]}")
        finally:
            self.busy -= 1
