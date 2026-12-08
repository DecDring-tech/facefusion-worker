"""Scan one downloaded fan clip: every take >=3.3 s with Jake's face; records face size, text rows, car size. Deletes the clip if nothing kept."""
import sys,os,json,subprocess,re,numpy as np,cv2
from textcheck import flags
f=sys.argv[1]; i=os.path.basename(f)[:-4]; out=f"fan/res/{i}.json"
if os.path.exists(out): sys.exit()
def run(a): return subprocess.run(a,capture_output=True,stdin=subprocess.DEVNULL)
def done(res):
    json.dump(res,open(out,"w"))
    if not res and os.path.exists(f): os.remove(f)
    sys.exit()
if not os.path.exists(f) or os.path.getsize(f)<40000: done([])
pr=run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",f]).stdout.decode().strip()
try: w,h=[int(x) for x in pr.split(",")[:2]]
except Exception: done([])
if w>=h or w<540: done([])
D=float(run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).stdout.decode() or 0); T=min(D,32)
r=run(["ffmpeg","-i",f,"-t",str(T),"-vf","scale=180:-2,select='gt(scene,0.22)',showinfo","-an","-f","null","-"]).stderr.decode()
cuts=[0.0]+[float(x) for x in re.findall(r"pts_time:([0-9.]+)",r)]+[T]
W,H=270,480; FPS=4
raw=run(["ffmpeg","-v","error","-i",f,"-t",str(T),"-vf",f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"]).stdout
n=len(raw)//(W*H*3)
if n<13: done([])
fr=np.frombuffer(raw[:n*W*H*3],np.uint8).reshape(n,H,W,3)
det=cv2.FaceDetectorYN.create("models/yunet.onnx","",(W,H),0.6); rec=cv2.FaceRecognizerSF.create("models/sface.onnx",""); ref=np.load("hunt/jake_ref.npy")
frac=np.zeros(n); jk=np.zeros(n)
for k in range(n):
    _,d=det.detect(fr[k])
    if d is None: continue
    best=0
    for x in d:
        if x[2]/W<0.10: continue
        if k%2==0:
            e=rec.feature(rec.alignCrop(fr[k],x)); e=e/np.linalg.norm(e); s=float(np.sort((ref@e.T).ravel())[-5:].mean())
            if s>jk[k]: jk[k]=s; frac[k]=float(x[2])/W
        elif float(x[2])/W>frac[k]: frac[k]=float(x[2])/W
U=np.load("hunt/used.npy")
def norm(a):
    a=a-a.mean(axis=1,keepdims=True); return a/(np.linalg.norm(a,axis=1,keepdims=True)+1e-6)
net=None; res=[]; need=int(3.3*FPS)
for a,b in zip(cuts[:-1],cuts[1:]):
    if b-a<3.4: continue
    i0=int(np.ceil((a+0.1)*FPS)); i1=int(np.floor((b-0.05)*FPS))
    if i1-i0<need: continue
    best=None
    for s in range(i0,i1-need+1):
        j=jk[s:s+need]; j=j[j>0]
        if len(j)<3 or np.median(j)<0.36: continue
        sc=float(np.sort(frac[s:s+need])[need//4])
        if best is None or sc>best[0]: best=(sc,s,float(np.median(j)))
    if not best or best[0]<0.2: continue
    sc,s,js=best; st=s/FPS
    g=np.stack([cv2.resize(cv2.cvtColor(fr[k],cv2.COLOR_BGR2GRAY),(24,42),interpolation=cv2.INTER_AREA).reshape(-1).astype(np.float32) for k in range(s,s+need)])
    if float((norm(g)@U.T).max())>=0.88: continue
    fl=flags(f,st,st+3.3,4); txt=int(np.median(fl)) if fl else 0
    if net is None:
        net=cv2.dnn.readNet("models/yolox_s.onnx"); gg=[];ss=[]
        for stp in (8,16,32):
            m=640//stp; yy,xx=np.meshgrid(np.arange(m),np.arange(m),indexing="ij"); gg.append(np.stack([xx,yy],-1).reshape(-1,2)); ss.append(np.full((m*m,1),stp))
        ss=np.concatenate(ss)
    car=0.0
    for k in (s+2,s+need-3):
        img=cv2.resize(fr[k],(360,640)); pad=np.full((640,640,3),114,np.uint8); pad[:640,:360]=img
        net.setInput(cv2.dnn.blobFromImage(pad.astype(np.float32),1.0,(640,640),swapRB=False)); o=net.forward()[0].copy()
        o[:,2:4]=np.exp(o[:,2:4])*ss; scs=o[:,4:5]*o[:,5:]; cls=scs.argmax(1); conf=scs.max(1); kk=(conf>0.5)&((cls==2)|(cls==7))
        if kk.any(): car=max(car,float((o[kk,2]*o[kk,3]).max()/(360*640)))
    res.append({"id":i,"file":f,"start":round(st,2),"take":[round(a,2),round(b,2)],"face":round(sc,3),"jake":round(js,2),"text":txt,"car":round(car,3),"wh":f"{w}x{h}"})
done(res)
