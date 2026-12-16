"""SAVE 2 — the crack finder. Tests many trading rules on a RANDOM sample of all graduates, with no way to cheat.

No-cheat rules (the Save 1 mistake can't happen here):
  * A rule only sees candles that have CLOSED (minute t). It decides at the end of minute t.
  * It buys at the OPEN of the next minute that actually has trades (never at a price from before its decision),
    plus slippage and fee. A coin whose first price is already far above graduation is still bought at that price.
  * Exits are checked only on later minutes: take-profit on the candle BODY (no wick spikes), stop-loss fills at
    the stop or worse if the price gaps through it, time exit at the close.
  * Costs every trade: fee + slippage on both sides (default 1.25% + 3% each way) — harsh on purpose.
  * One trade per coin per rule (the first signal).

Three gates (coins split by graduation time, oldest -> newest):
  TRAIN (oldest 50%)   rules are ranked here
  CHECK (next 25%)     the best TRAIN rules must also make money here
  FINAL (newest 25%)   only the few rules that pass CHECK are shown here — one look, no re-tuning
Then: live practice on brand-new coins before any real money.

Run:  python finder.py            -> writes data/FINDER_REPORT.md
"""
import glob
import itertools
import json
import os
import statistics as st
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PATHS = os.environ.get("FINDER_PATHS") or os.path.join(HERE, "data", "paths")
REPORT = os.environ.get("FINDER_REPORT") or os.path.join(HERE, "data", "FINDER_REPORT.md")
GRAD_PX = 411 / 1e9          # SOL per token at graduation (~411 SOL market cap)
FEE, SLIP = 0.0125, float(os.environ.get("FINDER_SLIP", "0.03"))
MAX_MIN = 960                # look at the first 16 hours after graduation


def load():
    coins = []
    for f in glob.glob(os.path.join(PATHS, "*.json")):
        try:
            p = json.load(open(f))
        except ValueError:
            continue
        c = p.get("candles") or []
        if len(c) < 3 or p.get("unit") != "sol":
            continue
        g = p["grad_ts"]
        # dense minute series from graduation: (open, high, low, close, volume, has_trades)
        by = {int((k[0] - g) // 60): k for k in c if 0 <= (k[0] - g) // 60 < MAX_MIN}
        if not by:
            continue
        dense, last = [], None
        for t in range(max(by) + 1):
            k = by.get(t)
            if k:
                dense.append((k[1], k[2], k[3], k[4], k[5], True))
                last = k[4]
            else:
                px = last if last is not None else GRAD_PX
                dense.append((px, px, px, px, 0.0, False))
        coins.append({"mint": p["mint"], "g": g, "m": dense})
    coins.sort(key=lambda x: x["g"])
    return coins


# ---------------------------------------------------------------- signals
# Each signal is f(m, t, hi_before, hi_now) -> bool, using ONLY minutes 0..t (hi_before = highest high before t).
def sig_dip(drop, after):            # bought the dump: price fell `drop` from the high, and this minute closed green
    return (lambda m, t, hb, hn: t >= after and m[t][5] and m[t][3] <= hn * (1 - drop) and m[t][3] > m[t][0],
            f"dip {int(drop*100)}% from high after {after}m, green close")


def sig_breakout(after, volx):       # new high after `after` minutes on a volume surge
    def f(m, t, hb, hn):
        if t < after or not m[t][5] or m[t][3] <= hb:
            return False
        vols = [x[4] for x in m[max(0, t - 30):t] if x[5]]
        return bool(vols) and m[t][4] >= volx * (sum(vols) / len(vols))
    return f, f"new high after {after}m, volume x{volx}"


def sig_momo(k, rise):               # "green candles" sniper: up `rise` over the last k minutes, every candle green
    return (lambda m, t, hb, hn: t >= k and m[t][3] >= m[t - k][3] * (1 + rise)
            and all(m[i][5] and m[i][3] > m[i][0] for i in range(t - k + 1, t + 1)),
            f"momentum: +{int(rise*100)}% over {k}m, all green")


def sig_hold(at, above):             # still above `above` x graduation price at minute `at`
    return (lambda m, t, hb, hn: t == at and m[t][3] >= GRAD_PX * above,
            f"still >= {above}x graduation price at {at}m")


def sig_first():                     # baseline: decide at the end of minute 0, buy at the next minute's open
    return (lambda m, t, hb, hn: t == 0, "baseline: buy right after graduation")


def entry_minute(m, sig):
    """First minute index e at which we BUY (the open of the next traded minute after the signal), or None."""
    hb = 0.0
    for t in range(len(m) - 1):
        hn = max(hb, m[t][1]) if m[t][5] else hb
        if sig(m, t, hb, hn):
            return next((i for i in range(t + 1, len(m)) if m[i][5]), None)
        hb = hn
    return None


def exit_return(m, e, tp, sl, hold, slip=SLIP):
    entry = m[e][0] * (1 + slip) / (1 - FEE)
    end = min(len(m), e + hold)
    for i in range(e, end):
        o, h, l, c, v, real = m[i]
        if not real:
            continue
        if l <= entry * sl:
            fill = min(o, entry * sl) if i > e else entry * sl
            return fill * (1 - slip) * (1 - FEE) / entry
        if max(o, c) >= entry * tp:
            return tp * (1 - slip) * (1 - FEE)
    last = next((m[i][3] for i in range(end - 1, e - 1, -1) if m[i][5]), m[e][3])
    return last * (1 - slip) * (1 - FEE) / entry


def signals():
    sigs = [sig_first()]
    sigs += [sig_dip(d, a) for d, a in itertools.product((0.3, 0.5, 0.7), (2, 10, 30))]
    sigs += [sig_breakout(a, v) for a, v in itertools.product((5, 30, 120), (2, 4))]
    sigs += [sig_momo(k, r) for k, r in itertools.product((1, 2, 3), (0.1, 0.25))]
    sigs += [sig_hold(a, x) for a, x in itertools.product((15, 60, 240), (1.0, 1.5, 3.0))]
    return sigs


EXITS = [(tp, sl, h) for tp in (1.15, 1.3, 1.5, 2.0, 3.0) for sl in (0.7, 0.85) for h in (5, 30, 240, 960)]


def score(xs):
    if not xs:
        return None
    s = sorted(xs)
    return {"n": len(xs), "avg": st.mean(xs) - 1, "win": sum(x > 1 for x in xs) / len(xs),
            "wo3": (st.mean(s[:-3]) - 1) if len(xs) > 10 else float("nan")}


def launch_features():
    """What we know about each coin's LAUNCH (from Save 1's scan files, read-only)."""
    feats = {}
    for f in glob.glob(os.path.join(HERE, "..", "..", "research", "cloud_data", "lead2_scan*.jsonl")):
        for line in open(f):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if "error" in r or r.get("skip") or "first_slot_sol" not in r:
                continue
            feats[r["mint"]] = r
    return feats


FILTERS = [
    ("any coin", lambda r: True),
    ("launch block < 5 SOL", lambda r: r and r["first_slot_sol"] < 5),
    ("launch block 5-22 SOL", lambda r: r and 5 <= r["first_slot_sol"] < 21.8568),
    ("launch block 22-84 SOL", lambda r: r and 21.8568 <= r["first_slot_sol"] < 84),
    ("instant graduation (85 SOL)", lambda r: r and r["first_slot_sol"] >= 84),
    ("graduated < 2 min after launch", lambda r: r and r["secs_to_grad"] < 120),
    ("graduated 2-30 min after launch", lambda r: r and 120 <= r["secs_to_grad"] < 1800),
    ("graduated 30 min - 1 day after launch", lambda r: r and 1800 <= r["secs_to_grad"] < 86400),
    ("graduated > 1 day after launch", lambda r: r and r["secs_to_grad"] >= 86400),
    ("< 200 trades before graduating", lambda r: r and r.get("curve_txs_to_grad", 0) < 200),
    ("200-1000 trades before graduating", lambda r: r and 200 <= r.get("curve_txs_to_grad", 0) < 1000),
    ("1000+ trades before graduating", lambda r: r and r.get("curve_txs_to_grad", 0) >= 1000),
]


def main():
    t0 = time.time()
    coins = load()
    feats = launch_features()
    for c in coins:
        c["f"] = feats.get(c["mint"])
    n = len(coins)
    split = {"TRAIN": coins[: n // 2], "CHECK": coins[n // 2: 3 * n // 4], "FINAL": coins[3 * n // 4:]}
    results = []                                   # (name, {part: [returns]})
    for sig, sname in signals():
        entries = {part: [(c["m"], c["f"], entry_minute(c["m"], sig)) for c in cs] for part, cs in split.items()}
        for fname, flt in FILTERS:
            sub = {part: [(m, e) for m, fr, e in lst if e is not None and flt(fr)] for part, lst in entries.items()}
            if len(sub["TRAIN"]) < 30:
                continue
            for tp, sl, h in EXITS:
                r = {part: [exit_return(m, e, tp, sl, h) for m, e in lst] for part, lst in sub.items()}
                results.append((f"{fname} · {sname} | sell at {tp}x, or {int(round((1-sl)*100))}% loss, or after {h}m", r))
    results.sort(key=lambda x: -(score(x[1]["TRAIN"])["avg"] if score(x[1]["TRAIN"]) and score(x[1]["TRAIN"])["n"] >= 30 else -9))
    fmt = lambda s: "—" if not s else f"{s['n']} · {100*s['avg']:+.1f}% · {100*s['win']:.0f}%"
    lines = ["# Save 2 — crack finder report", "",
             f"_Updated {time.strftime('%Y-%m-%d %H:%M', time.gmtime())} UTC · {n} random graduates · "
             f"TRAIN {len(split['TRAIN'])} · CHECK {len(split['CHECK'])} · FINAL {len(split['FINAL'])} · "
             f"costs {FEE*100:.2f}% fee + {SLIP*100:.0f}% slippage each way · {len(results)} rules_", "",
             "Ranked on TRAIN only. Passes CHECK = avg > +5%/trade with ≥ 20 trades. FINAL shown only for CHECK passes.", "",
             "| # | Rule | TRAIN n · avg · win | CHECK n · avg · win | FINAL n · avg · win | verdict |", "|---|---|---|---|---|---|"]
    top = results[:40] + [r for r in results if r[0].startswith("any coin · baseline")][:2]
    passes = 0
    for i, (name, r) in enumerate(top):
        s_tr, s_ck = score(r["TRAIN"]), score(r["CHECK"])
        ok = bool(s_tr and s_tr["avg"] > 0 and s_ck and s_ck["n"] >= 20 and s_ck["avg"] > 0.05)   # must make money on TRAIN too
        s_fi = score(r["FINAL"]) if ok else None
        verdict = ("PASSES ALL" if (s_fi and s_fi["n"] >= 20 and s_fi["avg"] > 0.05) else "fails FINAL") if ok else "fails CHECK"
        passes += verdict == "PASSES ALL"
        lines.append(f"| {i+1} | {name} | {fmt(s_tr)} | {fmt(s_ck)} | {fmt(s_fi)} | {verdict} |")
    lines += ["", f"**Rules passing all three gates: {passes}**", "", f"_Run took {time.time()-t0:.0f}s._", ""]
    os.makedirs(os.path.dirname(REPORT), exist_ok=True)
    open(REPORT, "w").write("\n".join(lines))
    print("\n".join(lines[:4]))
    print("\n".join(l for l in lines if l.startswith("| 1 ") or l.startswith("| 2 ") or l.startswith("| 3 ") or "PASSES ALL" in l or "any coin · baseline" in l))
    print(lines[-3])


if __name__ == "__main__":
    main()
