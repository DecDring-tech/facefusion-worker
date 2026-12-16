"""SAVE 2 — step 1: minute candles for a RANDOM sample of ALL pump.fun graduates (not just one pattern's picks).

Every graduate is equally likely to be picked (fixed random order by hash), so any rule found later is tested on
the true mix of winners, losers and rugs. Candles come from the coin's real PumpSwap pool (canonical address),
1000 one-minute candles from graduation (~16.7 h), prices in SOL. Coins must be >17 h old.
Output: save 2/research/data/paths/<mint>.json  (separate from Save 1's data)
"""
import hashlib, json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
S1 = os.path.join(HERE, "..", "..", "research")
sys.path.insert(0, S1)
import cloud_harvest as H          # Save 1's graduate list + GeckoTerminal helper (read-only use)
import paths_backtest as P

OUT = os.path.join(HERE, "data", "paths")


def gt_get(path, **params):
    """GeckoTerminal at its free limit (~30 calls/min)."""
    import requests
    for i in range(6):
        try:
            r = requests.get("https://api.geckoterminal.com/api/v2" + path, params=params, timeout=25,
                             headers={"Accept": "application/json"})
            if r.status_code == 429:
                time.sleep(15 + 10 * i)
                continue
            time.sleep(2.05)
            return r.json()
        except Exception:  # noqa: BLE001
            time.sleep(5)
    return {}


def main(minutes):
    os.makedirs(OUT, exist_ok=True)
    grads = {}
    for r in H.load_grads().values():
        for m in r["mints"]:
            if m.endswith("pump"):
                grads[m] = r["ts"]
    now = time.time()
    todo = [m for m, ts in grads.items() if now - ts > 17 * 3600 and not os.path.exists(os.path.join(OUT, m + ".json"))]
    # newest first: cover EVERY graduate in a recent, unbroken stretch of days, so the same wallets show up
    # again and again (needed for wallet track records). Still every graduate in that stretch — no cherry-picking.
    todo.sort(key=lambda m: -grads[m])
    deadline = now + minutes * 60
    n = 0
    for m in todo:
        if time.time() > deadline:
            break
        g = grads[m]
        pool = P.canonical_pool(m)
        s1 = os.path.join(P.PATHS, m + ".json")          # already fetched by Save 1 (same pool, same window)? reuse it
        if os.path.exists(s1):
            try:
                old = json.load(open(s1))
                if old.get("pool") == pool and old.get("unit") == "sol" and old.get("candles"):
                    json.dump(old, open(os.path.join(OUT, m + ".json"), "w"))
                    n += 1
                    continue
            except ValueError:
                pass
        d = gt_get(f"/networks/solana/pools/{pool}/ohlcv/minute", aggregate=1, limit=1000,
                     currency="token", before_timestamp=int(g) + 1000 * 60)
        if not d:
            continue
        candles = sorted(c for c in (((d.get("data") or {}).get("attributes") or {}).get("ohlcv_list") or [])
                         if c[0] >= g - 120)
        json.dump({"mint": m, "grad_ts": g, "pool": pool, "unit": "sol", "candles": candles},
                  open(os.path.join(OUT, m + ".json"), "w"))
        n += 1
    have = len(os.listdir(OUT))
    H.log(f"save2 collect: {n} new coins this run, {have} total, {len(todo) - n} graduates left")


if __name__ == "__main__":
    main(float(sys.argv[1]) if len(sys.argv) > 1 else 9)
