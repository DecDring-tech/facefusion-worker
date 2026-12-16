"""SAVE 2 — rug spotting: does SKIPPING risky-looking coins turn "buy after graduation" into a profit?

Everything a filter uses is known at the moment we buy (the open of minute 1 after graduation):
  launch facts (Save 1 scan files, read-only): SOL in the launch block, creator's own buy, seconds to graduate,
    trades before graduating
  first buyers (Save 2 early_buyers files): how many different wallets, top buyer's share, creator sold early?,
    sells among the first trades, buyers inside the launch block
  graduation minute (minute 0 candle): how far it moved, how wide it swung, volume
Filters keep coins on one side of a threshold (20/40/60/80th percentile of TRAIN). Same no-cheat simulator and
three gates as finder.py. Also reports how often kept coins crash >= 70% within 30 min ("rug rate").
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

REPORT = os.path.join(HERE, "data", "RUGCHECK_REPORT.md")


def features():
    feats = F.launch_features()
    early = {}
    for f in glob.glob(os.path.join(HERE, "data", "early_buyers_*.jsonl")):
        for line in open(f):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("early"):
                early[r["mint"]] = r
    return feats, early


def coin_features(c, scan, eb):
    m = c["m"]
    o, h, l, cl, v, real = m[0]
    x = {"grad minute move": (cl / o) if o else None,
         "grad minute swing": (h / l) if l else None,
         "grad minute volume": v if real else 0.0}
    if scan:
        x.update({"launch block SOL": scan["first_slot_sol"], "creator buy SOL": scan.get("dev_buy_sol", 0),
                  "seconds to graduate": scan.get("secs_to_grad"), "trades before graduating": scan.get("curve_txs_to_grad")})
    if eb:
        buys = [b for b in eb["early"] if b[2] == 1]
        tot = sum(b[1] for b in buys) or 1e-9
        per = {}
        for b in buys:
            per[b[0]] = per.get(b[0], 0) + b[1]
        x.update({"different early buyers": len(per),
                  "top early buyer share": max(per.values()) / tot if per else None,
                  "creator sold early": float(any(b[0] == eb.get("creator") and b[2] == 0 for b in eb["early"])),
                  "early sells": float(sum(1 for b in eb["early"] if b[2] == 0)),
                  "launch-block buyers": float(sum(1 for b in buys if b[4] == 1))})
    return x


def rug(m, e):
    entry = m[e][0]
    return any(x[2] <= entry * 0.3 for x in m[e:e + 30] if x[5])


def main():
    t0 = time.time()
    coins = F.load()
    feats, early = features()
    rows = []
    for c in coins:
        e = next((i for i in range(1, len(c["m"])) if c["m"][i][5]), None)
        if e is None:
            continue
        rows.append({"m": c["m"], "e": e, "g": c["g"], "x": coin_features(c, feats.get(c["mint"]), early.get(c["mint"]))})
    rows.sort(key=lambda r: r["g"])
    n = len(rows)
    parts = {"TRAIN": rows[: n // 2], "CHECK": rows[n // 2: 3 * n // 4], "FINAL": rows[3 * n // 4:]}
    names = sorted({k for r in rows for k in r["x"]})
    filters = [("all coins (no filter)", lambda x: True)]
    for k in names:
        vals = sorted(r["x"][k] for r in parts["TRAIN"] if r["x"].get(k) is not None)
        if len(vals) < 100:
            continue
        for q in (0.2, 0.4, 0.6, 0.8):
            th = vals[int(q * (len(vals) - 1))]
            filters.append((f"{k} <= {th:.3g}", lambda x, k=k, th=th: x.get(k) is not None and x[k] <= th))
            filters.append((f"{k} > {th:.3g}", lambda x, k=k, th=th: x.get(k) is not None and x[k] > th))
    exits = [(tp, sl, h) for tp in (1.5, 2.0, 3.0) for sl in (0.7, 0.85) for h in (30, 240, 960)]
    results = []
    for (fname, flt), (tp, sl, h) in itertools.product(filters, exits):
        res = {p: [F.exit_return(r["m"], r["e"], tp, sl, h) for r in lst if flt(r["x"])] for p, lst in parts.items()}
        rr = {p: (sum(rug(r["m"], r["e"]) for r in lst if flt(r["x"])) / max(1, len(res[p]))) for p, lst in parts.items()}
        results.append((f"{fname} · sell at {tp}x, or {int(round((1-sl)*100))}% loss, or after {h}m", res, rr))
    results.sort(key=lambda x: -(F.score(x[1]["TRAIN"])["avg"] if F.score(x[1]["TRAIN"]) and F.score(x[1]["TRAIN"])["n"] >= 50 else -9))
    fmt = lambda s: "—" if not s else f"{s['n']} · {100*s['avg']:+.1f}% · {100*s['win']:.0f}%"
    base_rug = sum(rug(r["m"], r["e"]) for r in rows) / n
    lines = ["# Save 2 — rug-spotting test", "",
             f"_Updated {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC · {n} coins · {len(filters)} filters × {len(exits)} exits · "
             f"base rug rate (≥70% crash within 30 min of buying): {100*base_rug:.0f}%_", "",
             "| Keep only coins where… | TRAIN n · avg · win | CHECK | FINAL | rug rate T/C/F | verdict |", "|---|---|---|---|---|---|"]
    passes = 0
    shown = results[:30] + [r for r in results if r[0].startswith("all coins")][:2]
    for name, res, rr in shown:
        s_tr, s_ck = F.score(res["TRAIN"]), F.score(res["CHECK"])
        ok = bool(s_tr and s_tr["avg"] > 0 and s_ck and s_ck["n"] >= 25 and s_ck["avg"] > 0.05)
        s_fi = F.score(res["FINAL"]) if ok else None
        v = ("PASSES ALL" if (s_fi and s_fi["n"] >= 25 and s_fi["avg"] > 0.05) else "fails FINAL") if ok else "fails CHECK"
        passes += v == "PASSES ALL"
        lines.append(f"| {name} | {fmt(s_tr)} | {fmt(s_ck)} | {fmt(s_fi)} | "
                     f"{100*rr['TRAIN']:.0f}/{100*rr['CHECK']:.0f}/{100*rr['FINAL']:.0f}% | {v} |")
    lines += ["", f"**Filters passing all three gates: {passes}** · {time.time()-t0:.0f}s", ""]
    open(REPORT, "w").write("\n".join(lines))
    print("\n".join(lines[:3]))
    print("\n".join(l for l in lines if "PASSES ALL" in l or "all coins" in l or l.startswith("| ") and lines.index(l) < 10)[:3000])
    print(lines[-2])


if __name__ == "__main__":
    main()
