"""Get to the bottom of the London breakout: vary the Asian range window, the entry window, the stop, the
reward:risk and the exit time one at a time, on all minute data available, split into three periods by date."""
import ict_backtest as ib
from ict_backtest import m, resample, rng, simulate
bars = ib.load()
for i, b in enumerate(bars):
    b["i"] = i
days = ib.by_day(bars)
keys = sorted(days)
def lbo(asia, win, stop_mode, rr, exit_min):
    out = []
    for d in keys:
        idx = days[d]
        r = rng(bars, idx, *asia)
        if not r:
            continue
        hi, lo = r; mid = (hi + lo) / 2
        sel = [bars[i] for i in idx if win[0] <= bars[i]["min"] < win[1]]
        for x in resample(sel, 5):
            ei = x["i1"] + 1
            if ei >= len(bars): break
            if x["c"] > hi or x["c"] < lo:
                side = 1 if x["c"] > hi else -1
                e = bars[ei]["ao"] if side > 0 else bars[ei]["bo"]
                stop = {"range": lo if side > 0 else hi, "mid": mid}[stop_mode]
                tgt = e + side * rr * abs(e - stop)
                res = simulate(bars, ei, side, e, stop, tgt, exit_min, False)
                if res: out.append((d, *res))
                break
    return out
def show(name, tr):
    tr.sort(); n = len(tr)
    if n < 30: print(f"{name:52} n={n}"); return
    g = [tr[:n//2], tr[n//2:3*n//4], tr[3*n//4:]]
    usd = [sum(x[2] for x in q)/len(q) for q in g]
    allu = sum(x[2] for x in tr)/n
    print(f"{name:52} n={n:3d}  $/oz/trade by period {usd[0]:+6.2f} {usd[1]:+6.2f} {usd[2]:+6.2f}  all {allu:+6.2f} {'ALL3+' if all(u>0 for u in usd) else ''}")
base = dict(asia=(m(19), m(24)), win=(m(2), m(5)), stop_mode="range", rr=1.5, exit_min=m(11))
print(f"data {keys[0]}..{keys[-1]}  (three periods by date: oldest half / next quarter / newest quarter)")
show("BASE: Asia 19-24 NY, entry 02-05 NY, stop range, 1.5R, exit 11:00", lbo(**base))
for lab, kw in [("Asia 18-24", dict(asia=(m(18), m(24)))), ("Asia 20-24", dict(asia=(m(20), m(24)))),
                ("Asia 19-01 (to 06 UK)", dict(asia=(m(19), m(24)))),
                ("entry 01-04 NY", dict(win=(m(1), m(4)))), ("entry 03-06 NY", dict(win=(m(3), m(6)))),
                ("entry 02-04 NY", dict(win=(m(2), m(4)))), ("stop mid", dict(stop_mode="mid")),
                ("1.0R", dict(rr=1.0)), ("2.0R", dict(rr=2.0)), ("3.0R", dict(rr=3.0)),
                ("exit 09:00 NY", dict(exit_min=m(9))), ("exit 13:00 NY", dict(exit_min=m(13))),
                ("exit 16:00 NY", dict(exit_min=m(16)))]:
    k = dict(base); k.update(kw); show(lab, lbo(**k))
