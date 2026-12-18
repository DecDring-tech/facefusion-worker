"""Macro filters for holding gold (GLD): hold only when real yields are falling (TIP ETF rising) or the dollar
(DXY) is falling over the past N days. Decide on close, trade next open, 0.05% a side, three gates vs buy-and-hold."""
import json, math
def load(f): return {r[0]//86400: r for r in json.load(open("data/"+f))}
g=load("gld_daily.json"); tip=load("tip_daily.json"); dxy=load("dxy_daily.json")
days=sorted(set(g)&set(tip)&set(dxy)); C=[g[d][4] for d in days]; O=[g[d][1] for d in days]
TIP=[tip[d][4] for d in days]; DX=[dxy[d][4] for d in days]; N=len(days); COST=0.0005
def bt(sig):
    rets=[0.0]*N; pos=0
    for i in range(1,N):
        new=sig[i-1] or 0
        rets[i]= pos*(C[i]/C[i-1]-1) if new==pos else pos*(O[i]/C[i-1]-1)+new*(C[i]/O[i]-1)-COST*abs(new-pos)
        pos=new
    return rets
def st(x):
    eq=1;pk=1;dd=0
    for r in x: eq*=1+r; pk=max(pk,eq); dd=min(dd,eq/pk-1)
    m=sum(x)/len(x); sd=math.sqrt(sum((r-m)**2 for r in x)/len(x)) or 1e-9
    return (eq**(252/len(x))-1, m/sd*math.sqrt(252), dd)
a,b=N//2,3*N//4; G=[(1,a),(a,b),(b,N)]
bh=[0.0]+[C[i]/C[i-1]-1 for i in range(1,N)]; B=[st(bh[x:y]) for x,y in G]
print("BUY&HOLD", " | ".join(f"{c*100:+.1f}%/yr Sh {s:.2f} DD {d*100:.0f}%" for c,s,d in B))
p=0
for nm,ser,sign in (("TIP rising (real yields falling)",TIP,1),("DXY falling (dollar weaker)",DX,-1)):
    for lb in (5,21,63,126):
        sig=[None if i<lb else (1 if sign*(ser[i]-ser[i-lb])>0 else 0) for i in range(N)]
        S=[st(bt(sig)[x:y]) for x,y in G]
        ok=all(S[k][1]>B[k][1] and S[k][0]>0 for k in range(3)); p+=ok
        print(f"{'PASS' if ok else '    '} {nm} {lb}d: "+" | ".join(f"{c*100:+.1f}%/yr Sh {s:.2f} DD {d*100:.0f}%" for c,s,d in S))
print("passed",p,"of 8")
