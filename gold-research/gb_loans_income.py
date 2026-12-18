"""Golden Butterfly (in pounds, 2005-2026): (1) borrow-to-invest with a UK personal loan; (2) living off withdrawals.
Uses the same tested daily return series as portfolios_test.py, converted to GBP."""
import json, math, time, bisect, os
src = open("portfolios_test.py").read().split("for name, w in PORTS.items():")[0]
g = {"__file__": os.path.abspath("portfolios_test.py")}; exec(src, g)
fx = {r[0]//86400: r[4] for r in json.load(open("data/gbpusd_daily.json"))}; fxd = sorted(fx)
def fxa(d): return fx[fxd[max(bisect.bisect_right(fxd, d) - 1, 0)]]
days, r = g["run"](g["PORTS"]["Golden butterfly (SPY20 IWM20 TLT20 SHY20 GLD20)"], False)
rg = [(1 + r[i]) * fxa(days[i-1]) / fxa(days[i]) - 1 for i in range(1, len(r))]
# monthly returns
mon = []; cur = 1.0; last = time.gmtime(days[1]*86400).tm_mon
for d, x in zip(days[1:], rg):
    m = time.gmtime(d*86400).tm_mon
    if m != last: mon.append(cur - 1); cur = 1.0; last = m
    cur *= 1 + x
print(f"monthly returns: {len(mon)} months")

print("\n(1) BORROW £10,000, invest it all on day 1, repay the loan monthly from the portfolio (sell units).")
print("    Result = what's left after the last repayment. Every possible start month 2005+ is tested.")
for apr in (0.06, 0.08, 0.10, 0.12, 0.15):
    for years in (3, 5, 7):
        n = years * 12; i_m = apr / 12
        pay = 10000 * i_m / (1 - (1 + i_m) ** -n)
        ends = []
        for s in range(0, len(mon) - n):
            v = 10000.0
            for k in range(n):
                v = v * (1 + mon[s + k]) - pay
            ends.append(v)
        ends.sort()
        lose = sum(e < 0 for e in ends) / len(ends)
        print(f"   APR {apr*100:4.1f}%  {years}-yr loan (pay £{pay:,.0f}/mo, total interest £{pay*n-10000:,.0f}): "
              f"left over worst £{ends[0]:,.0f}  median £{ends[len(ends)//2]:,.0f}  best £{ends[-1]:,.0f}  "
              f"ended BELOW zero in {lose*100:.0f}% of start dates (n={len(ends)})")

print("\n(2) LIVE OFF IT: start with £1,000,000, take a fixed yearly income monthly (rising 2.5%/yr for inflation).")
for rate in (0.04, 0.05, 0.06, 0.07, 0.09):
    res = []
    for s in range(0, len(mon) - 120, 1):
        v = 1_000_000.0; inc = 1_000_000 * rate / 12
        for k in range(s, len(mon)):
            v = v * (1 + mon[k]) - inc
            if (k - s) % 12 == 11: inc *= 1.025
            if v <= 0: break
        yrs = (len(mon) - s) / 12
        res.append((v, yrs))
    worst = min(res, key=lambda x: x[0]); bust = sum(v <= 0 for v, _ in res) / len(res)
    print(f"   take {rate*100:.0f}% = £{rate*1e6:,.0f}/yr: worst ending £{max(worst[0],0):,.0f} (after {worst[1]:.0f} yrs), "
          f"ran out in {bust*100:.0f}% of start dates; median ending £{sorted(v for v,_ in res)[len(res)//2]:,.0f}")
