"""SAVE 2 copy of Save 1's launch recorder (only the output folder changed) — data for the run-up-to-graduation test.

Launch recorder: logs EVERY new pump.fun launch and its price path, for backtesting.

For each launch it stores the creation event, the curve state at many points in
time (dense early, sparser later), the transaction count at 10s/30s/60s, and the
DEX market cap after graduation. Output: ../data/research/tokens.jsonl
(one JSON object per finished token).

Run:  python recorder.py --minutes 120 [--rpc URL]
Uses getMultipleAccounts batching (100 curves per call), so even the public RPC
can keep up. Read-only: it never trades.
"""
import argparse
import asyncio
import base64
import json
import os
import struct
import time

import requests
import websockets

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "data", "launches")          # Save 2's own copy (Save 1 untouched)
WS = "wss://pumpportal.fun/api/data"
JUP_QUOTE = "https://lite-api.jup.ag/swap/v1/quote"
SOL = "So11111111111111111111111111111111111111112"
USDC = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"

# seconds after creation at which to sample the curve
OFFSETS = ([3, 5, 8, 10, 13, 16, 20, 25, 30, 35, 40, 50, 60, 75, 90, 105, 120]
           + list(range(140, 301, 20)) + list(range(330, 1201, 30)) + list(range(1260, 2701, 60)))
TX_AT = (10, 30, 60)
ENTRY_USD = (5000, 8000, 12000, 16000, 20000)   # snapshot the coin when it first crosses each
TRACK_SECONDS = 2700          # 45 minutes
DEAD_AFTER = 600              # stop early if dead this long after creation
DEAD_RATIO = 0.75             # "dead" = mcap below 75% of creation mcap


def decode(b64):
    d = base64.b64decode(b64)
    if len(d) < 49:
        return None
    vt, vs, rt, rs, ts = struct.unpack_from("<QQQQQ", d, 8)
    if vt == 0:
        # graduated coins have their curve emptied (reserves zeroed) - keep the
        # 'complete' flag so the graduation is recorded instead of silently lost
        return (0, 0, rt, rs, True) if d[48] else None
    return vt, vs, rt, rs, bool(d[48])


class Recorder:
    def __init__(self, rpc, minutes=None, verbose=True):
        self.rpc = rpc
        self.verbose = verbose
        self.holders_ok = True
        self.until = time.time() + minutes * 60 if minutes else float("inf")
        self.s = requests.Session()
        self.tokens = {}
        self.sol_usd = None
        self.stats = {"seen": 0, "finished": 0, "rpc_calls": 0, "rpc_errors": 0}
        os.makedirs(OUT_DIR, exist_ok=True)
        self.out = os.path.join(OUT_DIR, "tokens.jsonl")

    def call(self, method, params):
        for attempt in range(4):
            try:
                self.stats["rpc_calls"] += 1
                r = self.s.post(self.rpc, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
                                timeout=20)
                if r.status_code == 429:
                    time.sleep(1 + attempt)
                    continue
                j = r.json()
                if "error" in j:
                    raise RuntimeError(j["error"])
                return j["result"]
            except Exception:  # noqa: BLE001
                self.stats["rpc_errors"] += 1
                time.sleep(1 + attempt)
        return None

    async def feed(self):
        while time.time() < self.until:
            try:
                async with websockets.connect(WS, open_timeout=20, ping_interval=20) as ws:
                    await ws.send(json.dumps({"method": "subscribeNewToken"}))
                    async for raw in ws:
                        if time.time() >= self.until:
                            return
                        m = json.loads(raw)
                        if m.get("txType") == "create" and m.get("mint"):
                            self.stats["seen"] += 1
                            if not m.get("bondingCurveKey") or m.get("vSolInBondingCurve") is None:
                                # non-SOL-quoted or new-format launch: keep raw sample, don't track
                                self.stats["skipped_nonstd"] = self.stats.get("skipped_nonstd", 0) + 1
                                with open(os.path.join(OUT_DIR, "nonstandard_creates.jsonl"), "a") as f:
                                    f.write(json.dumps(m) + "\n")
                                continue
                            self.tokens[m["mint"]] = {
                                "t0": time.time(), "create": m, "samples": [], "txs": {},
                                "next": 0, "done": False, "graduated_at": None, "dex": [],
                                "entry": {}, "entry_pending": []}
            except Exception:  # noqa: BLE001
                await asyncio.sleep(3)

    async def sampler(self):
        while time.time() < self.until + TRACK_SECONDS + 60 or self.tokens:
            now = time.time()
            due = []
            for mint, t in self.tokens.items():
                if t["done"] or t["graduated_at"]:
                    continue
                if t["next"] < len(OFFSETS) and now - t["t0"] >= OFFSETS[t["next"]]:
                    due.append(mint)
            for i in range(0, len(due), 100):
                chunk = due[i:i + 100]
                keys = [self.tokens[m]["create"]["bondingCurveKey"] for m in chunk]
                res = await asyncio.to_thread(self.call, "getMultipleAccounts", [keys, {"encoding": "base64"}])
                if not res:
                    continue
                ts = time.time()
                for mint, acc in zip(chunk, res["value"]):
                    t = self.tokens[mint]
                    off = OFFSETS[t["next"]]
                    t["next"] += 1
                    dec = decode(acc["data"][0]) if acc else None
                    if not dec:
                        continue
                    vt, vs, rt, rs, complete = dec
                    t["samples"].append([round(ts - t["t0"], 2), off, vs, vt, complete])
                    if self.sol_usd and not complete:
                        mc_sol = (vs / 1e9) / (vt / 1e6) * 1e9
                        for thr in ENTRY_USD:
                            label = str(thr)
                            if label not in t["entry"] and mc_sol * self.sol_usd >= thr:
                                t["entry"][label] = {"secs": round(ts - t["t0"], 1), "mcap_sol": round(mc_sol, 2),
                                                     "sol_usd": self.sol_usd, "real_tok": rt}
                                t["entry_pending"].append(label)
                    if complete:
                        t["graduated_at"] = round(ts - t["t0"], 1)
            await self.finish_old()
            await asyncio.sleep(0.5)

    async def tx_counter(self):
        while time.time() < self.until + 120 or any(not t["done"] for t in self.tokens.values()):
            now = time.time()
            for mint, t in list(self.tokens.items()):
                for at in TX_AT:
                    if str(at) not in t["txs"] and now - t["t0"] >= at and not t["done"]:
                        res = await asyncio.to_thread(self.call, "getSignaturesForAddress",
                                                      [t["create"]["bondingCurveKey"], {"limit": 200}])
                        t["txs"][str(at)] = len(res) if res is not None else None
                while t["entry_pending"] and not t["done"]:
                    label = t["entry_pending"].pop(0)
                    snap = t["entry"][label]
                    res = await asyncio.to_thread(self.call, "getSignaturesForAddress",
                                                  [t["create"]["bondingCurveKey"], {"limit": 1000}])
                    snap["txs"] = len(res) if res is not None else None
                    if self.holders_ok:
                        h = await asyncio.to_thread(self.call, "getTokenLargestAccounts", [mint])
                        if h is None:
                            self.holders_ok = False      # public RPC blocks this; needs Helius
                        else:
                            amts = [int(a["amount"]) for a in h.get("value", [])]
                            rt = snap.get("real_tok") or 0
                            for i, amt in enumerate(amts):
                                if rt and abs(amt - rt) <= 0.005 * rt:
                                    amts.pop(i)
                                    break
                            snap["top1_pct"] = round(100 * (amts[0] if amts else 0) / 1e15, 2)
                            snap["top10_pct"] = round(100 * sum(amts[:10]) / 1e15, 2)
            await asyncio.sleep(0.5)

    async def dex_loop(self):
        while time.time() < self.until + TRACK_SECONDS + 60 or self.tokens:
            grads = [m for m, t in self.tokens.items() if t["graduated_at"] and not t["done"]]
            for i in range(0, len(grads), 30):
                chunk = grads[i:i + 30]
                try:
                    r = await asyncio.to_thread(self.s.get, "https://api.dexscreener.com/tokens/v1/solana/"
                                                + ",".join(chunk), timeout=20)
                    pairs = r.json() if r.ok else []
                    best = {}
                    for p in pairs:
                        mint = p.get("baseToken", {}).get("address")
                        cap = p.get("marketCap") or p.get("fdv") or 0
                        liq = (p.get("liquidity") or {}).get("usd") or 0
                        if mint in chunk and cap >= best.get(mint, (0, 0))[0]:
                            best[mint] = (cap, liq)
                    ts = time.time()
                    for mint, (cap, liq) in best.items():
                        t = self.tokens[mint]
                        t["dex"].append([round(ts - t["t0"], 1), round(cap), round(liq)])
                except Exception:  # noqa: BLE001
                    pass
            await asyncio.sleep(45)

    async def price_loop(self):
        while time.time() < self.until + TRACK_SECONDS + 60 or self.tokens:
            try:
                r = await asyncio.to_thread(self.s.get, JUP_QUOTE, params={
                    "inputMint": SOL, "outputMint": USDC, "amount": "1000000000", "slippageBps": "50"}, timeout=15)
                self.sol_usd = int(r.json()["outAmount"]) / 1e6
            except Exception:  # noqa: BLE001
                pass
            await asyncio.sleep(60)

    async def finish_old(self):
        now = time.time()
        for mint, t in list(self.tokens.items()):
            age = now - t["t0"]
            dead = False
            if age > DEAD_AFTER and t["samples"] and not t["graduated_at"]:
                first = t["samples"][0]
                last = t["samples"][-1]
                # mcap ratio = (vs/vt) ratio
                r = (last[2] / last[3]) / (first[2] / first[3])
                dead = r < DEAD_RATIO
            if age > TRACK_SECONDS or dead:
                t["done"] = True
                rec = {"mint": mint, "t0": t["t0"], "create": t["create"], "samples": t["samples"],
                       "txs": t["txs"], "graduated_at": t["graduated_at"], "dex": t["dex"],
                       "entry": t["entry"],
                       "sol_usd": self.sol_usd, "ended": "dead" if dead else "time"}
                with open(self.out, "a", encoding="utf-8") as f:
                    f.write(json.dumps(rec) + "\n")
                self.stats["finished"] += 1
                del self.tokens[mint]

    async def status(self):
        while time.time() < self.until + TRACK_SECONDS + 60 or self.tokens:
            if self.verbose:
                print(time.strftime("%H:%M:%S"), json.dumps(self.stats), "tracking", len(self.tokens),
                      "sol_usd", self.sol_usd, flush=True)
            await asyncio.sleep(60)

    async def guard(self, name, fn):
        while True:
            try:
                return await fn()
            except Exception as e:  # noqa: BLE001
                print(f"{time.strftime('%H:%M:%S')} {name} error: {e!r} (restarting loop)", flush=True)
                await asyncio.sleep(2)

    async def run(self):
        await asyncio.gather(self.guard("feed", self.feed), self.guard("sampler", self.sampler),
                             self.guard("tx", self.tx_counter), self.guard("dex", self.dex_loop),
                             self.guard("price", self.price_loop), self.guard("status", self.status))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=0, help="0 = run until stopped")
    ap.add_argument("--rpc", default="https://api.mainnet-beta.solana.com")
    a = ap.parse_args()
    asyncio.run(Recorder(a.rpc, a.minutes or None).run())
