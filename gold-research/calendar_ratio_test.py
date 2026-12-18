"""Calendar effects (day of week, turn of month) on GLD and gold/silver ratio mean reversion (GC=F/SI=F).
Strict: positions decided on closes, traded next open; cost per side 0.05%. Three time gates; PASS needs
positive average in all three AND overall t-stat > 2."""
import json, math, time
def load(f): return json.load(open("data/"+f))
def verdict(name, tr):
    n=len(tr); a,b=n//2,3*n//4
    ms=[sum(x)/len(x) for x in (tr[:a],tr[a:b],tr[b:])]
    m=sum(tr)/n; sd=math.sqrt(sum((r-m)**2 for r in tr)/n) or 1e-9; t=m/(sd/math.sqrt(n))
    ok=all(x>0 for x in ms) and t>2
    print(f"{'PASS' if ok else '    '} {name:40s} n={n:5d} t={t:+.2f}  TRAIN {ms[0]*100:+.3f}% CHECK {ms[1]*100:+.3f}% FINAL {ms[2]*100:+.3f}%")
    return ok
C=0.0005; g=load("gld_daily.json"); passed=0; tested=0
# day of week: buy open, sell close same day (intraday), and close->close holds
for wd,nm in enumerate(["Mon","Tue","Wed","Thu","Fri"]):
    tr=[g[i][4]/g[i][1]-1-2*C for i in range(1,len(g)) if time.gmtime(g[i][0]).tm_wday==wd]
    passed+=verdict(f"GLD long {nm} open->close",tr); tested+=1
# turn of month: hold from open of last trading day of month to close of 3rd trading day of next month
months={}
for i,r in enumerate(g): months.setdefault(time.strftime("%Y-%m",time.gmtime(r[0])),[]).append(i)
ks=sorted(months); tr=[]
for k1,k2 in zip(ks,ks[1:]):
    i0=months[k1][-1]; i1=months[k2][min(2,len(months[k2])-1)]
    tr.append(g[i1][4]/g[i0][1]-1-2*C)
passed+=verdict("GLD turn-of-month (last day -> day 3)",tr); tested+=1
# gold/silver ratio z-score mean reversion: long gold/short silver when z>th, reverse when z<-th, exit at |z|<0.5
gc={r[0]//86400:r for r in load("gc_daily.json")}; si={r[0]//86400:r for r in load("si_daily.json")}
days=sorted(set(gc)&set(si)); R=[gc[d][4]/si[d][4] for d in days]
for look in (60,120,250):
    for th in (1.5,2.0):
        tr=[]; pos=0; entry=None
        for i in range(look,len(days)-1):
            w=R[i-look:i]; m=sum(w)/look; sd=math.sqrt(sum((x-m)**2 for x in w)/look) or 1e-9; z=(R[i]-m)/sd
            if pos==0 and abs(z)>th:
                pos=-1 if z>th else 1   # ratio high -> expect fall -> short gold/long silver (pos=-1 on ratio)
                d=days[i+1]; entry=gc[d][1]/si[d][1]
            elif pos!=0 and abs(z)<0.5:
                d=days[i+1]; ex=gc[d][1]/si[d][1]; tr.append(pos*(ex/entry-1)-4*C); pos=0
        if len(tr)>=20: passed+=verdict(f"gold/silver ratio z{look} >{th}",tr); tested+=1
print(f"\ntested {tested}, passed {passed}")
