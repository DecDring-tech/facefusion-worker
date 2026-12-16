"""SAVE 2 — live practice for the smart-wallet rule (real coins, real live prices, fake money).

Rule under test (passed the three historical gates on 2026-12-16, not yet proven live):
  a coin graduates -> if at least one of its first ~12 buyers on pump.fun (creator excluded) is a SMART wallet
  (>= 3 earlier coins with >= 40% of them reaching 3x after graduation) -> wait until ~60 s after graduation
  (the test bought at the open of minute 1) -> buy at a real Jupiter quote -> sell at 3x, -30%, or after 16 h.
Smart wallets are rebuilt every hour from the collected history (coins graduated > 17 h ago only).
Public RPC only. State: data/live_wallet.json · report: data/LIVE_WALLET.md
Run:  python live_wallet_paper.py --minutes 115
"""
import argparse
import json
import os
import statistics as st
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
S1 = os.path.join(HERE, "..", "..", "research")
sys.path.insert(0, HERE)
sys.path.insert(0, S1)
os.environ.pop("HELIUS_API_KEY", None)
import wallet_finder as W               # noqa: E402
import wallets_collect as WC            # noqa: E402
from backfill import FastRpc            # noqa: E402
from live_paper import Jup, SOL         # noqa: E402  (read-only reuse of Save 1's quote helper)

MIGRATION_AUTH = "39azUYFWPz3VHgKCf3VChUwbpURdCHRxjWVowf5jUJjg"
STATE = os.path.join(HERE, "data", "live_wallet.json")
REPORT = os.path.join(HERE, "data", "LIVE_WALLET.md")
STAKE = 0.1                    # SOL per coin (paper)
TIP = 0.002                    # SOL network fee per transaction
TP, SL, TMAX = 3.0, 0.7, 16 * 3600
MIN_COINS, MIN_RATE = 3, 0.4


def smart_wallets():
    coins, early = W.load_all()
    now = time.time()
    rec = {}
    for mint, r in early.items():
        c = coins[mint]
        if c["g"] > now - 17 * 3600:
            continue
        won, e = W.outcome(c["m"])
        if e is None:
            continue
        for w in {b[0] for b in r["early"] if b[2] == 1 and b[0] != r.get("creator")}:
            a = rec.setdefault(w, [0, 0])
            a[0] += 1
            a[1] += won
    return {w for w, (n, k) in rec.items() if n >= MIN_COINS and k / n >= MIN_RATE}


def load():
    if os.path.exists(STATE):
        return json.load(open(STATE))
    return {"seen": [], "pending": {}, "open": {}, "closed": [], "checked": 0, "signals": 0, "started": time.time()}


def save(s):
    s["seen"] = s["seen"][-3000:]
    tmp = STATE + ".tmp"
    json.dump(s, open(tmp, "w"))
    os.replace(tmp, STATE)
    cl = s["closed"]
    rs = [c["ret"] for c in cl if c.get("ret") is not None]
    lines = ["# Save 2 — live practice: smart-wallet rule (real prices, fake money)", "",
             f"_Updated {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC · since "
             f"{time.strftime('%Y-%m-%d %H:%M', time.gmtime(s['started']))} UTC · {STAKE} SOL per coin_", "",
             f"- Graduations checked: **{s['checked']}** · had a smart early buyer: **{s['signals']}** · open: **{len(s['open'])}** · "
             f"closed: **{len(cl)}**",
             f"- Closed: {sum(r > 0 for r in rs)} won · avg **{100*st.mean(rs):+.1f}%** per trade · total **{sum(r*STAKE for r in rs):+.3f} SOL**"
             if rs else "- Closed: none yet", "",
             "| Coin | Bought (UTC) | Exit | Result |", "|---|---|---|---|"]
    for c in cl[-50:][::-1]:
        res = "—" if c.get("ret") is None else f"{100 * c['ret']:+.0f}%"
        lines.append(f"| {c['mint'][:8]} | {time.strftime('%m-%d %H:%M', time.gmtime(c['t_buy']))} | {c['why']} | {res} |")
    for m, p in s["open"].items():
        lines.append(f"| {m[:8]} | {time.strftime('%m-%d %H:%M', time.gmtime(p['t_buy']))} | open | {p.get('x', 1):.2f}x |")
    open(REPORT, "w").write("\n".join(lines) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=115)
    a = ap.parse_args()
    deadline = time.time() + a.minutes * 60
    rpc, jup = FastRpc(2.0), Jup()
    s = load()
    smart, smart_at = smart_wallets(), time.time()
    print(time.strftime("%H:%M:%S"), f"smart wallets: {len(smart)}", flush=True)
    seen = set(s["seen"])
    primed = bool(seen)
    last_save = 0
    while time.time() < deadline:
        now = time.time()
        if now - smart_at > 3600:
            smart, smart_at = smart_wallets(), now
        # 1) new graduations
        res = rpc("getSignaturesForAddress", [MIGRATION_AUTH, {"limit": 25, "commitment": "confirmed"}]) or []
        for x in res:
            sig = x["signature"]
            if sig in seen:
                continue
            seen.add(sig)
            s["seen"].append(sig)
            if not primed or x.get("err") or now - (x.get("blockTime") or now) > 120:
                continue
            tx = None
            for i in range(6):
                tx = rpc("getTransaction", [sig, {"encoding": "json", "maxSupportedTransactionVersion": 1,
                                                  "commitment": "confirmed"}])
                if tx:
                    break
                time.sleep(1 + i)
            if not tx:
                continue
            for m in {b["mint"] for b in (tx["meta"].get("postTokenBalances") or []) if b["mint"].endswith("pump")}:
                if m in s["pending"] or m in s["open"]:
                    continue
                s["checked"] += 1
                eb = WC.early_buyers(rpc, m)
                if not eb or not eb.get("early"):
                    continue
                hits = [b[0] for b in eb["early"] if b[2] == 1 and b[0] != eb.get("creator") and b[0] in smart]
                if hits:
                    s["signals"] += 1
                    s["pending"][m] = {"grad_ts": x.get("blockTime") or now, "smart": sorted(set(hits))}
                    print(time.strftime("%H:%M:%S"), f"SIGNAL {m[:8]} smart early buyers: {len(set(hits))}", flush=True)
        primed = True
        # 2) buy ~60 s after graduation (same timing as the test)
        for m, p in list(s["pending"].items()):
            if time.time() - p["grad_ts"] < 60:
                continue
            out, _ = jup.quote(SOL, m, STAKE * 1e9)
            del s["pending"][m]
            if not out:
                continue
            s["open"][m] = {"t_buy": time.time(), "grad_ts": p["grad_ts"], "tokens": out, "smart": p["smart"], "x": 1.0}
            print(time.strftime("%H:%M:%S"), f"BUY {m[:8]} {time.time() - p['grad_ts']:.0f}s after graduation", flush=True)
        # 3) manage open positions
        for m, p in list(s["open"].items()):
            if time.time() - p.get("t_chk", 0) < 5:
                continue
            p["t_chk"] = time.time()
            out, _ = jup.quote(m, SOL, p["tokens"])
            if out is None:
                continue
            x = (out / 1e9 - TIP) / (STAKE + TIP)
            p["x"] = x
            why = "take profit 3x" if x >= TP else ("stop -30%" if x <= SL else
                                                     ("16h limit" if time.time() - p["t_buy"] >= TMAX else None))
            if why:
                s["closed"].append({**p, "mint": m, "t_exit": time.time(), "why": why, "ret": x - 1})
                del s["open"][m]
                print(time.strftime("%H:%M:%S"), f"EXIT {m[:8]} {why} {100*(x-1):+.0f}%", flush=True)
        if time.time() - last_save > 30:
            save(s)
            last_save = time.time()
        time.sleep(4)
    save(s)


if __name__ == "__main__":
    main()
