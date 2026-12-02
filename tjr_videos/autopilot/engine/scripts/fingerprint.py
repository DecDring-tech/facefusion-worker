import subprocess,sys,os,numpy as np
f,out,fps=sys.argv[1],sys.argv[2],sys.argv[3]
if os.path.exists(out): sys.exit()
W,H=24,42
raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-t","90","-vf",f"fps={fps},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
n=len(raw)//(W*H); a=np.frombuffer(raw[:n*W*H],np.uint8).reshape(n,W*H).astype(np.float32) if n else np.zeros((0,W*H),np.float32)
np.save(out,a)
