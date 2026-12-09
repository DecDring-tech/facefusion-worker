"""Build a static mask of a semi-transparent corner logo from many frames: pixels whose high-pass value stays the same sign
across varied backgrounds are the logo's strokes. usage: logomask.py <out.png> <x0,y0,x1,y1> <video>..."""
import sys,subprocess,numpy as np,cv2
out=sys.argv[1]; x0,y0,x1,y1=[float(v) for v in sys.argv[2].split(",")]; W,H=720,1280
acc=None; n=0
for v in sys.argv[3:]:
    raw=subprocess.run(["ffmpeg","-v","error","-i",v,"-vf",f"fps={__import__("os").environ.get("FPS","4")},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},format=gray","-f","rawvideo","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout
    k=len(raw)//(W*H); F=np.frombuffer(raw[:k*W*H],np.uint8).reshape(k,H,W)[:,int(y0*H):int(y1*H),int(x0*W):int(x1*W)].astype(np.float32)
    for f in F:
        hp=f-cv2.GaussianBlur(f,(0,0),6); hp/=max(8.0,float(np.std(hp)))
        acc=hp if acc is None else acc+hp; n+=1
m=acc/n; print("frames",n,"max",float(np.abs(m).max()),"p99",float(np.percentile(np.abs(m),99)))
np.save(out.replace(".png",".npy"),m)
full=np.zeros((H,W),np.uint8); thr=float(sys.argv[0] and __import__("os").environ.get("THR","0.45"))
mk=(np.abs(m)>thr).astype(np.uint8)*255; mk=cv2.morphologyEx(mk,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
full[int(y0*H):int(y0*H)+mk.shape[0],int(x0*W):int(x0*W)+mk.shape[1]]=mk; cv2.imwrite(out,full)
vis=np.clip(np.abs(m)/max(1e-6,np.percentile(np.abs(m),99.7))*255,0,255).astype(np.uint8); cv2.imwrite(out.replace(".png","_vis.png"),np.hstack([vis,mk]))
print("mask px",int((mk>0).sum()))
