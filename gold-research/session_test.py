"""Gold time-of-day test on GC=F hourly bars (UTC). Strict: hold from the OPEN of the entry hour bar to the OPEN
of the exit hour bar, cost per side COST (CFD spread ~0.3$ on ~$3,000+ = ~0.01%). Gates by time (50/25/25).
Benchmark: holding through every hour (buy & hold). PASS = mean per-trade > 0 in all three gates
AND t-stat > 2 overall."""
import json, math, os, time
COST=float(os.environ.get("COST","0.0001"))
rows=json.load(open("data/gc_1h.json"))
# hour-of-day mean returns
by={}
for i in range(1,len(rows)):
    t,o,h,l,c,v=rows[i]
    if rows[i-1][4] and abs(c/rows[i-1][4]-1)>0.04: continue   # drop contract-roll jumps
    hr=time.gmtime(t).tm_hour
    by.setdefault(hr,[]).append(c/o-1)
print("hour(UTC)  mean%   n")
for hr in sorted(by):
    x=by[hr]; m=sum(x)/len(x); sd=math.sqrt(sum((a-m)**2 for a in x)/len(x))
    print(f"{hr:02d}  {m*100:+.4f}  t={m/(sd/math.sqrt(len(x))):+.2f}  n={len(x)}")
# window trades: enter at open of first bar with hour==start each day, exit at open of first bar with hour==end
def trades(start,end,side):
    out=[]; entry=None
    for i,(t,o,h,l,c,v) in enumerate(rows):
        hr=time.gmtime(t).tm_hour
        if entry is None and hr==start: entry=(t,o)
        elif entry is not None and hr==end and t-entry[0]<24*3600:
            r=side*(o/entry[1]-1)-2*COST
            if abs(o/entry[1]-1)<0.06: out.append((entry[0],r))
            entry=None
        elif entry is not None and t-entry[0]>=24*3600: entry=None
    return out
res=[]
for s in range(24):
    for d in (1,2,3,4,6,8):
        e=(s+d)%24
        for side in (1,-1):
            tr=trades(s,e,side)
            if len(tr)<200: continue
            n=len(tr); a,b=n//2,3*n//4
            g=[tr[:a],tr[a:b],tr[b:]]
            ms=[sum(r for _,r in x)/len(x) for x in g]
            allr=[r for _,r in tr]; m=sum(allr)/n; sd=math.sqrt(sum((r-m)**2 for r in allr)/n)
            tst=m/(sd/math.sqrt(n))
            res.append((all(x>0 for x in ms) and tst>2, tst, s, e, side, n, ms))
res.sort(key=lambda r:-r[1])
print(f"\nwindows tested: {len(res)}  PASS: {sum(r[0] for r in res)}")
for ok,tst,s,e,side,n,ms in res[:12]:
    print(f"{'PASS' if ok else '    '} {'LONG ' if side>0 else 'SHORT'} {s:02d}:00->{e:02d}:00 UTC  n={n} t={tst:.2f}  per-trade TRAIN {ms[0]*100:+.3f}% CHECK {ms[1]*100:+.3f}% FINAL {ms[2]*100:+.3f}%")
