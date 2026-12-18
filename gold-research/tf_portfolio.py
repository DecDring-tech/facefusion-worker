"""Diversified trend following (time-series momentum) across many markets — strict test.

Data: daily ETF prices (dividend-adjusted, real tradeable funds) in data/markets/ETF_*.json.
Signal per market (decided on the close of day t, traded at the next day's OPEN):
  blend of 1-, 3- and 12-month returns (each +1 if positive, -1 if negative; or 0 instead of -1 for long-only).
Sizing: each market gets weight = signal x (TARGET_VOL / its 60-day volatility) / number of live markets,
  then the whole portfolio is scaled so its own 60-day volatility is about TARGET_VOL (capped at 3x gross leverage).
Rebalance weekly (Fridays) or monthly. Costs: COST per unit of turnover (spread + commission + slippage) and a
  borrow/financing charge on gross exposure above 1x and on shorts (FIN per year).
Benchmarks: equal-weight buy-and-hold of the same ETFs, and 60/40 SPY/TLT.
Three periods by date (TRAIN oldest 50% / CHECK 25% / FINAL 25%). PASS = positive return AND Sharpe > 0.3 in all three.
"""
import glob
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
COST = float(os.environ.get("COST", "0.001"))      # 0.10% per unit of turnover
FIN = float(os.environ.get("FIN", "0.03"))         # financing on leverage/shorts, per year
TARGET_VOL = float(os.environ.get("TVOL", "0.10"))
EXCLUDE = {"BIL", "SHY"}                           # cash-like, used only as benchmarks


def load():
    data = {}
    for f in glob.glob(os.path.join(HERE, "data", "markets", "ETF_*.json")):
        s = os.path.basename(f)[4:-5]
        rows = json.load(open(f))
        # adj open = open * adj_close/close (dividend adjustment)
        data[s] = {r[0] // 86400: (r[1] * r[2] / r[3], r[2]) for r in rows if r[3]}
    return data


def run(data, lookbacks=(21, 63, 252), long_only=False, rebalance="W", syms=None):
    syms = [s for s in (syms or data) if s not in EXCLUDE]
    days = sorted(set().union(*[data[s].keys() for s in syms]))
    days = [d for d in days if sum(d in data[s] for s in syms) >= 8]
    closes = {s: [] for s in syms}
    opens = {s: [] for s in syms}
    for d in days:
        for s in syms:
            v = data[s].get(d)
            closes[s].append(v[1] if v else None)
            opens[s].append(v[0] if v else None)
    # forward-fill missing closes (holidays) but mark markets not yet listed as None
    for s in syms:
        last = None
        for i in range(len(days)):
            if closes[s][i] is None and last is not None:
                closes[s][i] = last
                opens[s][i] = last
            if closes[s][i] is not None:
                last = closes[s][i]
    n = len(days)
    w = {s: 0.0 for s in syms}
    port = [0.0] * n
    hist = []
    maxlb = max(lookbacks)
    for i in range(1, n):
        # P&L from holding weights decided at close i-1, executed at open i:
        # close(i-1)->open(i) with OLD weights, open(i)->close(i) with NEW weights (set below at i-1)
        r = 0.0
        for s in syms:
            c0, o1, c1 = closes[s][i - 1], opens[s][i], closes[s][i]
            if c0 is None or o1 is None or c1 is None:
                continue
            r += w_old.get(s, 0.0) * (o1 / c0 - 1) + w[s] * (c1 / o1 - 1) if i > 1 else 0.0
        gross = sum(abs(x) for x in w.values())
        shorts = sum(-x for x in w.values() if x < 0)
        r -= (max(gross - 1, 0) + shorts) * FIN / 252
        r -= turnover_today if i > 1 else 0.0
        port[i] = r
        hist.append(r)
        # decide new weights at close i (to be executed at open i+1)
        w_old = dict(w)
        d = days[i]
        rb = (rebalance == "W" and (i + 1 < n and days[i + 1] - d > 1 or (d + 4) % 7 == 0)) or \
             (rebalance == "M" and (i + 1 < n and (d + 1) // 30 != (days[i + 1] + 1) // 30)) or rebalance == "D"
        turnover_today = 0.0
        if i < maxlb + 60 or not rb:
            w_new = w
        else:
            raw = {}
            for s in syms:
                c = closes[s]
                if c[i - maxlb] is None or c[i] is None:
                    continue
                sig = 0.0
                for lb in lookbacks:
                    ret = c[i] / c[i - lb] - 1
                    sig += (1 if ret > 0 else (0 if long_only else -1))
                sig /= len(lookbacks)
                rets = [c[k] / c[k - 1] - 1 for k in range(i - 59, i + 1) if c[k - 1]]
                vol = math.sqrt(sum(x * x for x in rets) / len(rets) * 252) or 1e-9
                raw[s] = sig * TARGET_VOL / vol
            if raw:
                k = len(raw)
                w_new = {s: raw.get(s, 0.0) / k * 2.5 for s in syms}  # 2.5: diversification boost before vol scaling
                # scale whole portfolio to target vol using last 60 days of the strategy's own returns (proxy)
                recent = hist[-60:]
                if len(recent) >= 40 and sum(abs(x) for x in w.values()) > 0:
                    pv = math.sqrt(sum(x * x for x in recent) / len(recent) * 252)
                    scale = min(max(TARGET_VOL / pv, 0.5), 2.0) if pv > 0 else 1.0
                    w_new = {s: x * scale for s, x in w_new.items()}
                g = sum(abs(x) for x in w_new.values())
                if g > 3:
                    w_new = {s: x * 3 / g for s, x in w_new.items()}
            else:
                w_new = w
        turnover_today = sum(abs(w_new.get(s, 0) - w.get(s, 0)) for s in syms) * COST
        w = dict(w_new)
    return days, port


def stats(rets):
    if not rets:
        return None
    eq, pk, dd = 1.0, 1.0, 0.0
    for r in rets:
        eq *= 1 + r
        pk = max(pk, eq)
        dd = min(dd, eq / pk - 1)
    yrs = len(rets) / 252
    m = sum(rets) / len(rets)
    sd = math.sqrt(sum((r - m) ** 2 for r in rets) / len(rets)) or 1e-9
    return {"cagr": eq ** (1 / yrs) - 1, "sharpe": m / sd * math.sqrt(252), "mdd": dd, "vol": sd * math.sqrt(252)}


def bench(data, days, syms, kind):
    out = [0.0] * len(days)
    for i in range(1, len(days)):
        if kind == "6040":
            parts = [("SPY", 0.6), ("TLT", 0.4)]
        else:
            live = [s for s in syms if s not in EXCLUDE and days[i] in data[s] and days[i - 1] in data[s]]
            parts = [(s, 1 / len(live)) for s in live] if live else []
        r = 0.0
        for s, wt in parts:
            a, b = data[s].get(days[i - 1]), data[s].get(days[i])
            if a and b:
                r += wt * (b[1] / a[1] - 1)
        out[i] = r
    return out


def fmt(st):
    return f"{st['cagr']*100:+5.1f}%/yr Sh {st['sharpe']:.2f} DD {st['mdd']*100:.0f}%"


def main():
    data = load()
    print(f"markets: {len([s for s in data if s not in EXCLUDE])} ETFs | cost {COST*100:.2f}% per turnover, "
          f"financing {FIN*100:.1f}%/yr on leverage+shorts, target vol {TARGET_VOL*100:.0f}%")
    configs = []
    for lbs in ((21, 63, 252), (63, 126, 252), (252,), (126,), (63,), (21, 63, 126, 252)):
        for lo in (False, True):
            for rb in ("W", "M"):
                configs.append((lbs, lo, rb))
    first = True
    passed = 0
    for lbs, lo, rb in configs:
        days, port = run(data, lbs, lo, rb)
        start = next(i for i, r in enumerate(port) if r != 0)
        n = len(days) - start
        cuts = [start, start + n // 2, start + 3 * n // 4, len(days)]
        if first:
            import time
            seg = [f"{time.strftime('%Y-%m', time.gmtime(days[cuts[k]]*86400))}..{time.strftime('%Y-%m', time.gmtime(days[cuts[k+1]-1]*86400))}" for k in range(3)]
            print("periods:", seg)
            for kind in ("EW", "6040"):
                b = bench(data, days, list(data), kind)
                print(f"BENCH {kind:6s}            " + " | ".join(fmt(stats(b[cuts[k]:cuts[k + 1]])) for k in range(3)),
                      "| all", fmt(stats(b[start:])))
            first = False
        sts = [stats(port[cuts[k]:cuts[k + 1]]) for k in range(3)]
        ok = all(s["cagr"] > 0 and s["sharpe"] > 0.3 for s in sts)
        passed += ok
        name = f"TF lb={'/'.join(map(str, lbs))} {'long-only' if lo else 'long/short'} {rb}"
        print(f"{'PASS' if ok else '    '} {name:34s} " + " | ".join(fmt(s) for s in sts) + " | all " + fmt(stats(port[start:])))
    print(f"configs {len(configs)}, passed {passed}")


if __name__ == "__main__":
    main()
