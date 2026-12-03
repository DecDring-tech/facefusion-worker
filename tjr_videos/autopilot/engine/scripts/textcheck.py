"""Per-frame subtitle check for a take. usage: textcheck.py <clip> <t0> <t1> -> prints longest text-free run (start,len) and per-frame flags"""
import subprocess,sys,numpy as np,cv2,json
def flags(f,t0,t1,fps=6):
    W,H=360,640
    raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{t0:.2f}","-t",f"{t1-t0:.2f}","-i",f,"-vf",f"fps={fps},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout
    n=len(raw)//(W*H*3); out=[]
    for i in range(n):
        im=np.frombuffer(raw[i*W*H*3:(i+1)*W*H*3],np.uint8).reshape(H,W,3)[int(H*0.42):int(H*0.80),int(W*0.06):int(W*0.94)]
        hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
        fill=((v>232)&(s<38))|((h>18)&(h<36)&(s>120)&(v>215))|((h>35)&(h<85)&(s>120)&(v>200))
        dark=cv2.dilate((v<60).astype(np.uint8),np.ones((5,5),np.uint8))>0
        m=(fill&cv2.dilate(dark.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)).astype(np.uint8)
        # letters: several small connected blobs lined up on a row
        nlab,lab,st,cen=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((2,2),np.uint8)),8)
        ok=[k for k in range(1,nlab) if 12<=st[k,4]<=900 and 5<=st[k,3]<=40 and st[k,2]<=60]
        best=0
        for k in ok:
            row=[j for j in ok if abs(cen[j][1]-cen[k][1])<6 and abs(st[j,3]-st[k,3])<8]; best=max(best,len(row))
        out.append(best)
    return out
if __name__=="__main__":
    f,t0,t1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); print(flags(f,t0,t1))
