"""Gold daily-strategy edge test (strict).

Series: GLD (a real, investable gold ETF; UK twin SGLN), daily since Nov 2004.
Rules decide on the CLOSE of day t, trade at the OPEN of day t+1. Cost per trade side COST (spread+dealing).
Positions: long (1) or flat (0); optional long/short variant (-1) for trend rules.
Benchmark: buy-and-hold GLD over the same period.
Three gates by time: TRAIN oldest 50% / CHECK next 25% / FINAL newest 25%.
A rule PASSES only if, in all three gates, it beats buy-and-hold on Sharpe ratio AND has a positive return
(for long/short rules: positive return and Sharpe > buy-and-hold's).
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COST = float(os.environ.get("COST", "0.0005"))   # 0.05% each side
rows = json.load(open(os.path.join(HERE, "data", "gld_daily.json")))
T = [r[0] for r in rows]
O = [r[1] for r in rows]
H = [r[2] for r in rows]
L = [r[3] for r in rows]
C = [r[4] for r in rows]
N = len(C)


def sma(x, n):
    out, s = [None] * len(x), 0.0
    for i, v in enumerate(x):
        s += v
        if i >= n:
            s -= x[i - n]
        if i >= n - 1:
            out[i] = s / n
    return out


def rsi(x, n):
    out = [None] * len(x)
    g = l = 0.0
    for i in range(1, len(x)):
        d = x[i] - x[i - 1]
        up, dn = max(d, 0), max(-d, 0)
        if i <= n:
            g += up / n
            l += dn / n
        else:
            g = (g * (n - 1) + up) / n
            l = (l * (n - 1) + dn) / n
        if i >= n:
            out[i] = 100 if l == 0 else 100 - 100 / (1 + g / l)
    return out


def backtest(signal):
    """signal[i] = desired position after the close of day i (decided with data up to i).
    Returns daily returns list r[i] for day i (open-to-open accounting simplified to close-to-close
    with the position switch happening at the next open)."""
    rets = [0.0] * N
    pos = 0
    for i in range(1, N):
        # position held from open(i) is signal[i-1]
        new = signal[i - 1] if signal[i - 1] is not None else 0
        r = 0.0
        if pos == new:
            r = pos * (C[i] / C[i - 1] - 1)
        else:
            # hold old position close(i-1)->open(i), new position open(i)->close(i), pay cost on change
            r = pos * (O[i] / C[i - 1] - 1) + new * (C[i] / O[i] - 1) - COST * abs(new - pos)
        rets[i] = r
        pos = new
    return rets


def stats(rets, a, b):
    seg = rets[a:b]
    eq = 1.0
    peak = 1.0
    mdd = 0.0
    for r in seg:
        eq *= 1 + r
        peak = max(peak, eq)
        mdd = min(mdd, eq / peak - 1)
    yrs = len(seg) / 252
    cagr = eq ** (1 / yrs) - 1 if yrs > 0 and eq > 0 else -1
    m = sum(seg) / len(seg)
    sd = math.sqrt(sum((r - m) ** 2 for r in seg) / len(seg)) or 1e-9
    return {"cagr": cagr, "sharpe": m / sd * math.sqrt(252), "mdd": mdd, "tot": eq - 1}


bh = [0.0] + [C[i] / C[i - 1] - 1 for i in range(1, N)]
a, b = N // 2, (3 * N) // 4
gates = {"TRAIN": (1, a), "CHECK": (a, b), "FINAL": (b, N)}

rules = {}
for n in (20, 50, 100, 150, 200):
    s = sma(C, n)
    rules[f"close>SMA{n}"] = [None if s[i] is None else (1 if C[i] > s[i] else 0) for i in range(N)]
    rules[f"close>SMA{n} L/S"] = [None if s[i] is None else (1 if C[i] > s[i] else -1) for i in range(N)]
for f, sl in ((10, 50), (20, 100), (50, 200)):
    sf, ss = sma(C, f), sma(C, sl)
    rules[f"SMA{f}>SMA{sl}"] = [None if ss[i] is None else (1 if sf[i] > ss[i] else 0) for i in range(N)]
for lb in (21, 63, 126, 252):
    rules[f"TSMOM{lb}"] = [None if i < lb else (1 if C[i] > C[i - lb] else 0) for i in range(N)]
    rules[f"TSMOM{lb} L/S"] = [None if i < lb else (1 if C[i] > C[i - lb] else -1) for i in range(N)]
for ent, ex in ((20, 10), (55, 20), (100, 50)):
    sig, pos = [None] * N, 0
    for i in range(ent, N):
        if C[i] >= max(H[i - ent:i]):
            pos = 1
        elif C[i] <= min(L[i - ex:i]):
            pos = 0
        sig[i] = pos
    rules[f"Donchian{ent}/{ex}"] = sig
r2 = rsi(C, 2)
s5 = sma(C, 5)
s200 = sma(C, 200)
for th in (5, 10, 20):
    sig, pos = [None] * N, 0
    for i in range(200, N):
        if pos == 0 and r2[i] is not None and r2[i] < th:
            pos = 1
        elif pos == 1 and C[i] > s5[i]:
            pos = 0
        sig[i] = pos
    rules[f"RSI2<{th} dip-buy"] = sig
    sig2 = [None if s is None else (s if C[i] > s200[i] else 0) for i, s in enumerate(sig)]
    rules[f"RSI2<{th} dip-buy (above SMA200)"] = sig2

bstat = {g: stats(bh, *ab) for g, ab in gates.items()}
print(f"GLD daily {N} days, cost {COST*100:.2f}% per side")
print("BUY&HOLD  " + "  ".join(f"{g}: CAGR {s['cagr']*100:+.1f}% Sharpe {s['sharpe']:.2f} MaxDD {s['mdd']*100:.0f}%" for g, s in bstat.items()))
res = []
for name, sig in rules.items():
    rets = backtest(sig)
    st = {g: stats(rets, *ab) for g, ab in gates.items()}
    ok = all(st[g]["tot"] > 0 and st[g]["sharpe"] > bstat[g]["sharpe"] for g in gates)
    res.append((ok, min(st[g]["sharpe"] - bstat[g]["sharpe"] for g in gates), name, st))
res.sort(key=lambda r: -r[1])
print(f"rules: {len(res)}  PASS (beat buy&hold Sharpe in all 3 periods): {sum(r[0] for r in res)}")
for ok, d, name, st in res:
    print(f"{'PASS' if ok else '    '} {name:34s} " + "  ".join(
        f"{g}: {st[g]['cagr']*100:+5.1f}%/yr Sh {st[g]['sharpe']:.2f} DD {st[g]['mdd']*100:.0f}%" for g in gates))
