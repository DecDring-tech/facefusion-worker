"""Simple 'put money in and leave it' portfolios vs trend-filtered versions — strict test on ETF data 2004–2026.
Monthly rebalance at the next day's OPEN after month-end; 0.1% cost per unit turnover. Filter version: hold each asset
only while its month-end close is above its 10-month (≈210-day) average, else hold cash (BIL, or 0% before BIL).
Three periods by date. PASS = positive return in all three AND worst drop smaller than 35%."""
import json, math, os, time
H = os.path.dirname(os.path.abspath(__file__))
def L(s): return {r[0]//86400: (r[1]*r[2]/r[3], r[2]) for r in json.load(open(f"{H}/data/markets/ETF_{s}.json")) if r[3]}
PORTS = {
 "60/40 (SPY/TLT)": {"SPY": .6, "TLT": .4},
 "Global 60/40 (SPY,EFA,EEM / TLT,IEF)": {"SPY": .35, "EFA": .18, "EEM": .07, "TLT": .2, "IEF": .2},
 "All-weather style (SPY30 TLT40 IEF15 GLD7.5 DBC7.5)": {"SPY": .3, "TLT": .4, "IEF": .15, "GLD": .075, "DBC": .075},
 "Permanent portfolio (SPY/TLT/GLD/BIL 25 each)": {"SPY": .25, "TLT": .25, "GLD": .25, "BIL": .25},
 "Golden butterfly (SPY20 IWM20 TLT20 SHY20 GLD20)": {"SPY": .2, "IWM": .2, "TLT": .2, "SHY": .2, "GLD": .2},
 "Equity + gold (SPY60 EFA20 GLD20)": {"SPY": .6, "EFA": .2, "GLD": .2},
 "100% S&P 500 (SPY)": {"SPY": 1.0},
 "100% gold (GLD)": {"GLD": 1.0},
}
data = {s: L(s) for s in {x for p in PORTS.values() for x in p} | {"BIL"}}
def run(w, filt):
    syms = list(w)
    days = sorted(set.intersection(*[set(data[s]) for s in syms if s != "BIL"]))
    days = [d for d in days if d >= max(min(data[s]) for s in syms if s != "BIL") + 300]
    out = [0.0]; hold = {}
    for i in range(1, len(days)):
        d0, d1 = days[i-1], days[i]
        r = 0.0
        for s, x in hold.items():
            a, b = data[s].get(d0), data[s].get(d1)
            if a and b: r += x * (b[1]/a[1] - 1)
        month_end = time.gmtime(d0*86400).tm_mon != time.gmtime(d1*86400).tm_mon
        if month_end or not hold:
            new = {}
            for s, x in w.items():
                ok = True
                if filt and s not in ("BIL", "SHY"):
                    c = [data[s][d][1] for d in days[max(0, i-211):i] if d in data[s]]
                    ok = c[-1] > sum(c)/len(c)
                key = s if ok else ("BIL" if d1 in data["BIL"] else None)
                if key: new[key] = new.get(key, 0) + x
            r -= sum(abs(new.get(s,0)-hold.get(s,0)) for s in set(new)|set(hold)) * 0.001
            hold = new
        out.append(r)
    return days, out
def st(x):
    eq=pk=1; dd=0
    for r in x: eq*=1+r; pk=max(pk,eq); dd=min(dd,eq/pk-1)
    m=sum(x)/len(x); sd=math.sqrt(sum((r-m)**2 for r in x)/len(x)) or 1e-9
    return eq**(252/len(x))-1, m/sd*math.sqrt(252), dd
for name, w in PORTS.items():
    for filt in (False, True):
        days, r = run(w, filt); n=len(r); cuts=[1,n//2,3*n//4,n]
        S=[st(r[cuts[k]:cuts[k+1]]) for k in range(3)]; A=st(r[1:])
        ok = all(s[0] > 0 for s in S) and A[2] > -0.35
        print(f"{'PASS' if ok else '    '} {name[:44]:44s} {'+trend filter' if filt else '             '} "
              + " | ".join(f"{c*100:+5.1f}%/yr DD {d*100:3.0f}%" for c,_,d in S)
              + f" || all {A[0]*100:+5.1f}%/yr Sh {A[1]:.2f} worst drop {A[2]*100:.0f}%  ({time.strftime('%Y', time.gmtime(days[1]*86400))}-2026)")
