import json,subprocess,urllib.parse,time,glob,os
known={os.path.basename(f)[:-4] for f in glob.glob("**/*.mp4",recursive=True)}|{os.path.basename(f)[:-5] for f in glob.glob("jk6/scan/*.json")}|{os.path.basename(f)[:-5] for f in glob.glob("facescan/*.json")}
def get(u):
    for a in range(3):
        r=subprocess.run(["curl","-s","--max-time","40",u],capture_output=True,text=True,stdin=subprocess.DEVNULL).stdout
        try:
            d=json.loads(r)
            if d.get("code")==0: time.sleep(1.05); return d["data"]
        except Exception: pass
        time.sleep(2.5)
    return {}
KW=["jakepaul","jake paul","problemchild","paulbrothers","jakepaulclips","jakepaulfan","jakepaulvlog","jakepaulchain","jakepauljewelry","jakepaulcar","jakepaullambo","jakepaulferrari","jakepaulhouse","jakepaulrich","jakepaulmoney","jakepaulsnap","jakepaulstory","jakepaulinstagram","jakepaulflex","jakepaulfunny","jakepaulmoments","elgallodedorado","jakepaulvs","jakepaulmotivation","jakepaullifestyle","jakepauldiamond","jakepaulwatch"]
tags={}
for kw in KW:
    d=get(f"https://www.tikwm.com/api/challenge/search?keywords={urllib.parse.quote(kw)}&count=20&cursor=0")
    for c in d.get("challenge_list",[]):
        n=c.get("cha_name","").lower()
        if ("jake" in n and "paul" in n) or n in ("problemchild","paulbrothers","elgallodedorado","team10"): tags[n]=(c["id"],c.get("view_count") or 0)
T=sorted(tags.items(),key=lambda x:-x[1][1]); print(len(T),"tags:",[(n,v[1]) for n,v in T[:40]],flush=True)
C={}; out=open("hunt/cands.tsv","w")
for n,(cid,vc) in T[:45]:
    cur=0; pages=25 if n=="jakepaul" else 8; got=0
    for p in range(pages):
        d=get(f"https://www.tikwm.com/api/challenge/posts?challenge_id={cid}&count=30&cursor={cur}")
        V=d.get("videos") or []
        for v in V:
            i=v.get("video_id") or v.get("id"); du=v.get("duration") or 0
            if not i or i in known or i in C or not (4<=du<=40): continue
            C[i]=1; got+=1; out.write(f"{i}\t{v.get('play')}\t{du}\t{(v.get('author') or {}).get('unique_id')}\t{n}\n"); out.flush()
        cur=d.get("cursor") or 0
        if not V or not d.get("hasMore"): break
    print(n,got,len(C),flush=True)
print("GATHERDONE",len(C),flush=True)
