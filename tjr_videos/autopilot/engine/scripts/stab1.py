"""Cut one end shot and stabilise it. usage: stab1.py name src start end [crop]"""
import subprocess,sys,re,json,numpy as np,cv2
name,src,a,b=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); crop=sys.argv[5] if len(sys.argv)>5 else ""
raw=f"stab/raw/{name}.mp4"; out=f"stab/{name}.mp4"; trf=f"stab/raw/{name}.trf"
vf=(crop+"," if crop else "")+"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30"
subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{a:.3f}","-t",f"{b-a:.3f}","-i",src,"-an","-vf",vf,"-c:v","libx264","-crf","10","-preset","fast","-pix_fmt","yuv420p",raw],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",raw,"-vf",f"vidstabdetect=shakiness=7:accuracy=15:result={trf}","-f","null","-"],check=True)
def jitter(p):
    r=subprocess.run(["ffmpeg","-v","error","-i",p,"-vf","scale=135:240","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
    n=len(r)//(135*240); fr=np.frombuffer(r[:n*135*240],np.uint8).reshape(n,240,135).astype(np.float32)
    mv=np.array([cv2.phaseCorrelate(fr[i],fr[i+1])[0] for i in range(n-1)])
    acc=np.diff(mv,axis=0); return float(np.sqrt((acc**2).sum(1)).mean())*8, n      # px at 1080 wide, change in motion per frame
res={}
for sm in (12,8,5):
    r=subprocess.run(["ffmpeg","-v","info","-y","-i",raw,"-vf",f"vidstabtransform=input={trf}:smoothing={sm}:optzoom=1:interpol=bicubic:crop=black,unsharp=5:5:0.3","-c:v","libx264","-crf","13","-preset","medium","-pix_fmt","yuv420p",out],capture_output=True,text=True).stderr
    z=re.findall(r"Final zoom: ([0-9.\-]+)",r); z=float(z[-1]) if z else 0.0
    if z<=9.0 or sm==5: break
j0,n=jitter(raw); j1,_=jitter(out)
json.dump({"name":name,"src":src,"a":a,"b":b,"len":round(n/30,3),"zoom_pct":round(z,1),"smoothing":sm,"jitter_before":round(j0,2),"jitter_after":round(j1,2)},open(f"stab/{name}.json","w"))
