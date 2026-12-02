"""Whole-file scan: every take >=3.2 s, best face-on window in each. usage: jk6_scan.py <clip> -> facescan_all/<id>.json (list)"""
import subprocess,re,sys,json,os,numpy as np,cv2
f=sys.argv[1]; key=os.path.basename(f)[:-4]; out=f"facescan_all/{key}.json"
if os.path.exists(out): sys.exit()
def run(a): return subprocess.run(a,capture_output=True)
pr=run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",f]).stdout.decode().strip()
if not pr: json.dump([],open(out,"w")); sys.exit()
w,h=[int(x) for x in pr.split(",")[:2]]
if w>h: json.dump([],open(out,"w")); sys.exit()
D=float(run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).stdout.decode() or 0); T=min(D,90)
r=run(["ffmpeg","-i",f,"-t",str(T),"-vf","scale=180:-2,select='gt(scene,0.25)',showinfo","-an","-f","null","-"]).stderr.decode()
cuts=[0.0]+[float(x) for x in re.findall(r"pts_time:([0-9.]+)",r)]+[T]
W,H=270,480; FPS=4
raw=run(["ffmpeg","-v","error","-i",f,"-t",str(T),"-vf",f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"]).stdout
n=len(raw)//(W*H*3); fr=np.frombuffer(raw[:n*W*H*3],np.uint8).reshape(n,H,W,3)
det=cv2.FaceDetectorYN.create("models/yunet.onnx","",(W,H),0.6); frac=np.zeros(n)
for i in range(n):
    _,d=det.detect(fr[i])
    if d is None: continue
    x=max(d,key=lambda q:q[2]); ed=abs(x[6]-x[4])+1e-6; off=abs(x[8]-(x[4]+x[6])/2)/ed
    frac[i]=float(x[2])/W*(1.0 if off<0.3 else 0.5)
res=[]; need=int(3.15*FPS)
for a,b in zip(cuts[:-1],cuts[1:]):
    if b-a<3.25: continue
    i0=int(np.ceil((a+0.12)*FPS)); i1=int(np.floor((b-0.1)*FPS)); best=None
    for s in range(i0,i1-need+1):
        win=frac[s:s+need]; sc=float(np.sort(win)[len(win)//4]); first=float(frac[s:s+3].max()); tot=sc+0.3*first
        if best is None or tot>best[0]: best=(tot,sc,first,s/FPS,b-s/FPS)
    if best and best[1]>=0.22: res.append({"file":f,"score":round(best[0],3),"face":round(best[1],3),"first":round(best[2],3),"start":round(best[3],2),"avail":round(best[4],2),"wh":f"{w}x{h}","take":[round(a,2),round(b,2)]})
json.dump(res,open(out,"w"))
