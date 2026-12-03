import sys,os,json,subprocess,re,glob,numpy as np,cv2
from textcheck import flags
i,url=sys.argv[1],sys.argv[2]; out=f"hunt/res/{i}.json"; f=f"hunt/dl/{i}.mp4"
if os.path.exists(out): sys.exit()
def run(a,**k): return subprocess.run(a,capture_output=True,stdin=subprocess.DEVNULL,**k)
if url=="ID":
    run(["python3","scripts/ttdl.py",i,f]); import time; time.sleep(1.0)
else:
    run(["curl","-s","-L","--max-time","90","-o",f,url])
def done(res):
    json.dump(res,open(out,"w"))
    if not res and os.path.exists(f): os.remove(f)
    sys.exit()
if not os.path.exists(f) or os.path.getsize(f)<40000: done([])
pr=run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",f]).stdout.decode().strip()
try: w,h=[int(x) for x in pr.split(",")[:2]]
except Exception: done([])
if w>=h or w<540: done([])
D=float(run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).stdout.decode() or 0); T=min(D,45)
r=run(["ffmpeg","-i",f,"-t",str(T),"-vf","scale=180:-2,select='gt(scene,0.25)',showinfo","-an","-f","null","-"]).stderr.decode()
cuts=[0.0]+[float(x) for x in re.findall(r"pts_time:([0-9.]+)",r)]+[T]
W,H=270,480; FPS=4
raw=run(["ffmpeg","-v","error","-i",f,"-t",str(T),"-vf",f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"]).stdout
n=len(raw)//(W*H*3)
if n<12: done([])
fr=np.frombuffer(raw[:n*W*H*3],np.uint8).reshape(n,H,W,3)
det=cv2.FaceDetectorYN.create("models/yunet.onnx","",(W,H),0.6); rec=cv2.FaceRecognizerSF.create("models/sface.onnx",""); ref=np.load("hunt/jake_ref.npy")
frac=np.zeros(n); jk=np.zeros(n)
for k in range(n):
    _,d=det.detect(fr[k])
    if d is None: continue
    x=max(d,key=lambda q:q[2]); frac[k]=float(x[2])/W
    if frac[k]>=0.2 and k%2==0:
        e=rec.feature(rec.alignCrop(fr[k],x)); e=e/np.linalg.norm(e); jk[k]=float(np.sort((ref@e.T).ravel())[-5:].mean())
U=np.load("hunt/used.npy")
def norm(a):
    a=a-a.mean(axis=1,keepdims=True); return a/(np.linalg.norm(a,axis=1,keepdims=True)+1e-6)
res=[]; need=int(3.2*FPS)
for a,b in zip(cuts[:-1],cuts[1:]):
    if b-a<3.3: continue
    i0=int(np.ceil((a+0.12)*FPS)); i1=int(np.floor((b-0.1)*FPS))
    if i1-i0<need: continue
    fl=flags(f,i0/FPS,i1/FPS,FPS); m=min(len(fl),i1-i0)
    best=None
    for s in range(0,m-need+1):
        if max(fl[s:s+need])>=4: continue
        win=frac[i0+s:i0+s+need]; sc=float(np.sort(win)[len(win)//4])
        j=jk[i0+s:i0+s+need]; j=j[j>0]; js=float(np.median(j)) if len(j) else 0
        if sc<0.26 or js<0.33: continue
        if best is None or sc>best[0]: best=(sc,s,js)
    if best:
        sc,s,js=best; st=(i0+s)/FPS
        g=np.stack([cv2.resize(cv2.cvtColor(fr[k],cv2.COLOR_BGR2GRAY),(24,42),interpolation=cv2.INTER_AREA).reshape(-1).astype(np.float32) for k in range(i0+s,i0+s+need)])
        mt=float((norm(g)@U.T).max())
        if mt<0.88: res.append({"id":i,"file":f,"start":round(st,2),"take_end":round(b,2),"face":round(sc,3),"jake":round(js,2),"match":round(mt,2),"wh":f"{w}x{h}"})
done(res)
