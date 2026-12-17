"""SAVE 2 — run-up-to-graduation test (strict, no-cheat).

Idea: buy a coin on the pump.fun curve once it has filled P% of the way to graduation within T seconds
of launch, then sell at graduation (or on take-profit / stop).

Rules (all strict):
- Only "standard" SOL curves: every live sample satisfies v_sol * v_tok = 30e9 * 1.073e15 (+-2%).
- Decide only on samples already seen; BUY at the NEXT sample's price + 1.25% fee + 3% slippage.
- Take-profit / stop are DECIDED on a sample and FILLED at the next sample's price (never at the level).
- Graduation exit: the final curve price (v_sol = 115 SOL) times GRAD_HAIRCUT (default 1.0 = optimistic;
  0.8 = pessimistic, since the price often dumps right after migration). Run both.
- Coins that never graduate exit at their last recorded sample.
- Three gates by launch time: TRAIN oldest 50% / CHECK next 25% / FINAL newest 25%; all must be > 0
  on average with >= MIN_N trades each.
Pre-fix records (before 16 Dec 13:30 UTC) had no graduated_at: a coin that ended on time but whose
samples stop before 2000 s, having reached >= 60% progress, is counted as graduated (likely; ~1% rate).

Usage: python runup_test.py [--haircut 0.8]
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
import glob
DATA_FILES = sorted(glob.glob(os.path.join(HERE, "data", "launches", "tokens*.jsonl")))
K = 30e9 * 1.073e15
COST = 0.0125 + 0.03
MIN_N = 20
HAIRCUT = float(sys.argv[sys.argv.index("--haircut") + 1]) if "--haircut" in sys.argv else 1.0
GRAD_VS = 115.0e9                       # 30 virtual + 85 real SOL at completion
GRAD_PRICE = GRAD_VS / (K / GRAD_VS)    # price = v_sol / v_tok

PROGRESS = [0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
WITHIN = [60, 180, 600, 1200, 2700]
EXITS = [("hold", None, None), ("tp1.5", 1.5, None), ("tp2", 2.0, None),
         ("stop0.7", None, 0.7), ("tp1.5/stop0.7", 1.5, 0.7), ("tp2/stop0.7", 2.0, 0.7)]


def load():
    coins = []
    for path in DATA_FILES:
      with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            raw = d.get("samples") or []
            live = [x for x in raw if x[2] and x[3] and not x[4]]
            if not live or not all(abs(x[2] * x[3] / K - 1) < 0.02 for x in live):
                continue
            grad = bool(d.get("graduated_at")) or any(x[4] for x in raw)
            if not grad and d.get("ended") == "time" and live[-1][1] < 2000:
                if max((x[2] / 1e9 - 30) / 85 for x in live) >= 0.6:
                    grad = True          # pre-fix record: samples stopped because the curve emptied
            # path: list of (secs, price or None-for-graduated)
            path = [(x[0], x[2] / x[3], (x[2] / 1e9 - 30) / 85) for x in live]
            coins.append({"t0": d["t0"], "path": path, "grad": grad})
    coins.sort(key=lambda c: c["t0"])
    return coins


def trade(c, p_thr, within, tp, stop):
    path = c["path"]
    gp = GRAD_PRICE * HAIRCUT
    for i, (secs, price, prog) in enumerate(path):
        if secs > within:
            return None
        if prog >= p_thr:
            break
    else:
        return None
    # buy at the next sample; if there is none and the coin graduated, it was too late to buy
    if i + 1 >= len(path):
        return None
    entry = path[i + 1][1] * (1 + COST)
    j = i + 1
    while j < len(path):
        px = path[j][1]
        hit = (tp and px * (1 - COST) >= tp * entry) or (stop and px <= stop * path[i + 1][1])
        if hit:
            fill = path[j + 1][1] if j + 1 < len(path) else (gp if c["grad"] else px)
            return fill * (1 - COST) / entry - 1
        j += 1
    fill = gp if c["grad"] else path[-1][1]
    return fill * (1 - COST) / entry - 1


def main():
    coins = load()
    n = len(coins)
    g = sum(c["grad"] for c in coins)
    print(f"standard coins: {n}  graduated: {g} ({100 * g / max(n, 1):.1f}%)  grad-exit haircut: {HAIRCUT}")
    a, b = n // 2, (3 * n) // 4
    gates = {"TRAIN": coins[:a], "CHECK": coins[a:b], "FINAL": coins[b:]}
    rows = []
    for p in PROGRESS:
        for w in WITHIN:
            for name, tp, stop in EXITS:
                res = {}
                for gname, gc in gates.items():
                    r = [x for x in (trade(c, p, w, tp, stop) for c in gc) if x is not None]
                    res[gname] = (len(r), sum(r) / len(r) if r else 0.0, sum(x > 0 for x in r))
                ok = all(v[0] >= MIN_N and v[1] > 0 for v in res.values())
                rows.append((ok, p, w, name, res))
    passed = [r for r in rows if r[0]]
    print(f"rules tested: {len(rows)}  passed all three gates: {len(passed)}")
    best = sorted(rows, key=lambda r: min(v[1] for v in r[4].values()), reverse=True)[:12]
    print("best by worst-gate average:")
    for ok, p, w, name, res in best:
        s = "  ".join(f"{k} n={v[0]} avg={100 * v[1]:+.1f}% win={v[2]}" for k, v in res.items())
        print(f"  {'PASS' if ok else '    '} {int(p * 100)}% within {w}s, {name}: {s}")


if __name__ == "__main__":
    main()
