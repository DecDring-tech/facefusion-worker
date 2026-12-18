"""London breakout, deeper: is the profit just gold's bull market? Split by long/short, by year, measure in R
(scale-free) with t-stats, and compare with a plain 'buy at 03:00 NY, sell at 11:00 NY' benchmark."""
import math, ict_backtest as ib
from ict_backtest import m, resample, rng, simulate
import lbo_robust as L   # reuses loaded bars/days (prints its own grid first)
bars, days, keys = L.bars, L.days, L.keys

def lbo_sided(asia=(m(19), m(24)), win=(m(2), m(5)), rr=1.5, exit_min=m(11)):
    out = []
    for d in keys:
        idx = days[d]; r = rng(bars, idx, *asia)
        if not r: continue
        hi, lo = r
        sel = [bars[i] for i in idx if win[0] <= bars[i]["min"] < win[1]]
        for x in resample(sel, 5):
            ei = x["i1"] + 1
            if ei >= len(bars): break
            if x["c"] > hi or x["c"] < lo:
                side = 1 if x["c"] > hi else -1
                e = bars[ei]["ao"] if side > 0 else bars[ei]["bo"]
                stop = lo if side > 0 else hi
                res = simulate(bars, ei, side, e, stop, e + side * rr * abs(e - stop), exit_min, False)
                if res: out.append((d, side, *res))
                break
    return out

def stats(name, R):
    n = len(R)
    if n < 20: print(f"  {name:34} n={n}"); return
    mu = sum(R)/n; sd = math.sqrt(sum((x-mu)**2 for x in R)/n) or 1e-9
    print(f"  {name:34} n={n:4d} avgR {mu:+.3f}  t={mu/(sd/math.sqrt(n)):+.2f}  win {100*sum(x>0 for x in R)/n:4.1f}%")

print("\n=== London breakout BASE (1.5R, exit 11:00 NY), results in R ===")
tr = lbo_sided()
stats("all", [t[2] for t in tr])
stats("longs only", [t[2] for t in tr if t[1] > 0])
stats("shorts only", [t[2] for t in tr if t[1] < 0])
for y in sorted({str(t[0])[:4] for t in tr}):
    stats(f"{y} all", [t[2] for t in tr if str(t[0])[:4] == y])
    stats(f"{y} longs", [t[2] for t in tr if str(t[0])[:4] == y and t[1] > 0])
    stats(f"{y} shorts", [t[2] for t in tr if str(t[0])[:4] == y and t[1] < 0])

