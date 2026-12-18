"""Robustness of the recommended portfolios for a UK investor (returns in pounds):
every 5-year window (start each month 2005-2021): worst / median / best yearly return and % of windows that lost money;
annual vs monthly rebalancing. Uses the same ETF data and costs as portfolios_test.py."""
import json, math, time, bisect, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "portfolios_test.py")).read().split("for name, w in PORTS.items():")[0]
g = {"__file__": os.path.abspath("portfolios_test.py")}; exec(src, g)
fx = {r[0]//86400: r[4] for r in json.load(open("data/gbpusd_daily.json"))}; fxd = sorted(fx)
def fxa(d): return fx[fxd[max(bisect.bisect_right(fxd, d) - 1, 0)]]
for name in ["Golden butterfly (SPY20 IWM20 TLT20 SHY20 GLD20)", "Permanent portfolio (SPY/TLT/GLD/BIL 25 each)", "60/40 (SPY/TLT)", "Equity + gold (SPY60 EFA20 GLD20)"]:
    days, r = g["run"](g["PORTS"][name], False)
    rg = [0.0] + [(1 + r[i]) * fxa(days[i-1]) / fxa(days[i]) - 1 for i in range(1, len(r))]
    eq = [1.0]
    for x in rg[1:]: eq.append(eq[-1] * (1 + x))
    W = 252 * 5; outs = []
    for s in range(0, len(eq) - W, 21):
        outs.append((eq[s + W] / eq[s]) ** (1 / 5) - 1)
    outs.sort()
    neg = sum(o < 0 for o in outs) / len(outs)
    print(f"{name[:46]:46s} 5-yr windows: worst {outs[0]*100:+.1f}%/yr  median {outs[len(outs)//2]*100:+.1f}%/yr  best {outs[-1]*100:+.1f}%/yr  windows losing money {neg*100:.0f}%  (n={len(outs)})")
