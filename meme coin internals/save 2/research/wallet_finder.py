"""SAVE 2 — smart-wallet test: does copying wallets with a winning record make money?

Walk forward in time, no peeking:
  * A wallet's record only counts coins that graduated MORE THAN 17 h before the coin being judged
    (their outcome was already known), never the coin itself or anything later.
  * "Winner" = after graduation the price reached 3x the price we could actually have paid (open of minute 1).
  * Signal: the coin's early buyers (first ~12 trades on pump.fun, creator excluded) include >= K wallets whose
    record so far is >= N coins with a win rate >= R.
  * Trade: buy at the open of minute 1 after graduation (+ fee + slippage), exits as in finder.py.
Three gates by graduation time: TRAIN (oldest 50%) / CHECK (next 25%) / FINAL (newest 25%).
"""
import glob
import itertools
import json
import os
import statistics as st
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import finder as F  # noqa: E402

REPORT = os.path.join(HERE, "data", "WALLET_REPORT.md")


def load_all():
    coins = {}
    for d in (os.path.join(HERE, "..", "..", "research", "cloud_data", "paths"), os.path.join(HERE, "data", "paths")):
        F.PATHS = d
        for c in F.load():
            coins[c["mint"]] = c
    early = {}
    for f in glob.glob(os.path.join(HERE, "data", "early_buyers_*.jsonl")):
        for line in open(f):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("early") and r["mint"] in coins:
                early[r["mint"]] = r
    return coins, early


def outcome(m):
    """(won 3x from the minute-1 open?, entry index) — None if no tradable minute 1."""
    e = next((i for i in range(1, len(m)) if m[i][5]), None)
    if e is None:
        return None, None
    entry = m[e][0]
    won = any(max(x[0], x[3]) >= 3 * entry for x in m[e:] if x[5])
    return won, e


def main():
    t0 = time.time()
    coins, early = load_all()
    rows = []
    for mint, r in early.items():
        c = coins[mint]
        won, e = outcome(c["m"])
        if e is None:
            continue
        buyers = {b[0] for b in r["early"] if b[2] == 1 and b[0] != r.get("creator")}
        rows.append({"mint": mint, "g": c["g"], "m": c["m"], "e": e, "won": won, "buyers": buyers})
    rows.sort(key=lambda x: x["g"])
    n = len(rows)
    lines = ["# Save 2 — smart-wallet test", "",
             f"_Updated {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC · {n} coins with early-buyer wallets and prices_", ""]
    if n < 200:
        lines += [f"Not enough coins yet (need about 200+; have {n}).", ""]
        open(REPORT, "w").write("\n".join(lines))
        print(lines[2], lines[4])
        return
    base_win = sum(r["won"] for r in rows) / n
    # walk forward: wallet records using only coins graduated > 17 h earlier
    rec, done_i, hist = {}, 0, []
    for r in rows:
        while done_i < n and rows[done_i]["g"] < r["g"] - 17 * 3600:
            for w in rows[done_i]["buyers"]:
                a = rec.setdefault(w, [0, 0])
                a[0] += 1
                a[1] += rows[done_i]["won"]
            done_i += 1
        r["records"] = [tuple(rec[w]) for w in r["buyers"] if w in rec]
    split = {"TRAIN": rows[: n // 2], "CHECK": rows[n // 2: 3 * n // 4], "FINAL": rows[3 * n // 4:]}
    lines += [f"Base rate: {100*base_win:.0f}% of these coins reached 3x after graduation.", "",
              "| Rule | TRAIN n · avg · win | CHECK n · avg · win | FINAL n · avg · win | verdict |", "|---|---|---|---|---|"]
    fmt = lambda s: "—" if not s else f"{s['n']} · {100*s['avg']:+.1f}% · {100*s['win']:.0f}%"
    results = []
    for K, N, R in itertools.product((1, 2, 3), (2, 3, 5), (0.3, 0.4, 0.5, 0.6)):
        sel = lambda r: sum(1 for a, b in r["records"] if a >= N and b / a >= R) >= K
        for tp, sl, h in F.EXITS:
            res = {p: [F.exit_return(r["m"], r["e"], tp, sl, h) for r in lst if sel(r)] for p, lst in split.items()}
            results.append((f"≥{K} early buyer(s) with ≥{N} past coins and ≥{int(R*100)}% winners · sell at {tp}x, "
                            f"or {int(round((1-sl)*100))}% loss, or after {h}m", res))
    results.sort(key=lambda x: -(F.score(x[1]["TRAIN"])["avg"] if F.score(x[1]["TRAIN"]) and F.score(x[1]["TRAIN"])["n"] >= 20 else -9))
    passes = 0
    for name, res in results[:30]:
        s_tr, s_ck = F.score(res["TRAIN"]), F.score(res["CHECK"])
        ok = bool(s_tr and s_tr["avg"] > 0 and s_tr["n"] >= 20 and s_ck and s_ck["n"] >= 15 and s_ck["avg"] > 0.05)
        s_fi = F.score(res["FINAL"]) if ok else None
        v = ("PASSES ALL" if (s_fi and s_fi["n"] >= 15 and s_fi["avg"] > 0.05) else "fails FINAL") if ok else "fails CHECK"
        passes += v == "PASSES ALL"
        lines.append(f"| {name} | {fmt(s_tr)} | {fmt(s_ck)} | {fmt(s_fi)} | {v} |")
    lines += ["", f"**Rules passing all three gates: {passes}** · {len(results)} rules · {time.time()-t0:.0f}s", ""]
    open(REPORT, "w").write("\n".join(lines))
    print("\n".join(lines[:6]))
    print("\n".join(l for l in lines if "PASSES ALL" in l)[:2000])
    print(lines[-2])


if __name__ == "__main__":
    main()
