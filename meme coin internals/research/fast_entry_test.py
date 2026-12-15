"""Would buying SECONDS after graduation have worked for instant-graduation ("85 SOL") coins?

For a sample of priced 85-SOL coins: page the PumpSwap pool's transaction history back to its first trades,
decode each swap's price from the pool's token-balance changes, and find the price at graduation +1s/+2s/+5s/+10s/+20s.
Then re-run the exit rule (3x / -50% / 16h, wick-proof minute candles) from each of those entry prices.
Public RPC only (never the user's Helius key).
"""
import json, os, random, statistics as st, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lead2_test as L, paths_backtest as P
from backfill import FastRpc
os.environ.pop("HELIUS_API_KEY", None)

SOL = "So11111111111111111111111111111111111111112"


def first_prices(rpc, pool, mint, max_pages=40):
    sigs, before = [], None
    for _ in range(max_pages):
        p = {"limit": 1000}
        if before: p["before"] = before
        r = rpc("getSignaturesForAddress", [pool, p])
        if not r: break
        sigs += r; before = r[-1]["signature"]
        if len(r) < 1000: break
    else:
        return None
    ok = [x for x in sigs[::-1] if not x.get("err") and x.get("blockTime")]
    if not ok: return None
    t0 = ok[0]["blockTime"]; out = []
    for x in ok[:60]:
        if x["blockTime"] - t0 > 40: break
        tx = rpc("getTransaction", [x["signature"], {"encoding": "json", "maxSupportedTransactionVersion": 1}])
        if not tx: continue
        pre = {(b["owner"], b["mint"]): float(b["uiTokenAmount"]["uiAmount"] or 0) for b in tx["meta"].get("preTokenBalances") or []}
        post = {(b["owner"], b["mint"]): float(b["uiTokenAmount"]["uiAmount"] or 0) for b in tx["meta"].get("postTokenBalances") or []}
        # pool reserves after the tx: the owner holding both the token and WSOL with the largest token balance
        owners = {}
        for (o, m), v in post.items():
            owners.setdefault(o, {})[m] = v
        cands = [(d.get(mint, 0), d.get(SOL, 0)) for d in owners.values() if d.get(mint, 0) > 0 and d.get(SOL, 0) > 0]
        if not cands: continue
        tok, sol = max(cands)
        out.append((x["blockTime"] - t0, sol / tok))
    return out


def main():
    rows = L.load_scan(); q = L.qualifying(rows, L.THRESH)
    pool85 = []
    for m, r in q.items():
        if r["first_slot_sol"] < 84: continue
        f = os.path.join(P.PATHS, m + ".json")
        if not os.path.exists(f): continue
        p = json.load(open(f))
        if p.get("pool") and len(p["candles"]) >= 5 and p.get("unit") == "sol":
            pool85.append((m, p))
    random.seed(4); random.shuffle(pool85)
    rpc = FastRpc(3.0); res = {d: [] for d in (1, 2, 5, 10, 20)}; jumps = {d: [] for d in res}
    n = 0; deadline = time.time() + float(sys.argv[1] if len(sys.argv) > 1 else 8) * 60
    for m, p in pool85:
        if time.time() > deadline: break
        fp = first_prices(rpc, p["pool"], m)
        if not fp or len(fp) < 3: continue
        n += 1
        p0 = fp[0][1]; c = p["candles"]
        for d in res:
            px = next((pr for t, pr in fp if t >= d), fp[-1][1])
            jumps[d].append(px / p0)
            x = P.simulate(c, [(3, 1.0)], 0.5, None, 960, entry_px=px)
            if x is not None: res[d].append(0.43 if 0.4 < x < 0.6 else x)
    print(f"coins measured: {n}")
    for d in res:
        v = res[d]; j = sorted(jumps[d])
        if v: print(f"buy {d:>2}s after pool opens: price vs first trade median {j[len(j)//2]:.2f}x | {len(v)} trades avg {100*(st.mean(v)-1):+.0f}% win {100*sum(x>1 for x in v)/len(v):.0f}%")

if __name__ == "__main__":
    main()
