"""Remove burned-in subtitles with the LaMa fill model (no blur patch). Same detection as desub.py.
usage: desub2.py <src> <start> <dur> <out.mp4> [y0 y1]    env: BAND (px half-height, default 48), EXTRA="x0,y0,x1,y1;..." fixed
boxes (fractions of the frame) that are always filled, e.g. a title card. Prints the text line height (use as spec "y").
About 3 s per frame on 4 cores; run one at a time."""
import subprocess,sys,os,numpy as np,cv2,onnxruntime as ort
src,start,dur,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
y0f,y1f=(float(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>6 else (0.40,0.88)
W,H=720,1280; HW=int(os.environ.get("BAND","48"))
raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{start}","-t",f"{dur}","-i",src,"-vf",f"fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout
n=len(raw)//(W*H*3); F=np.frombuffer(raw[:n*W*H*3],np.uint8).reshape(n,H,W,3).copy()
Y0,Y1=int(H*y0f),int(H*y1f); KE=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))
def layers(fr):
    roi=fr[Y0:Y1]; g=cv2.cvtColor(roi,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(roi,cv2.COLOR_BGR2HSV); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
    th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,KE); bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,KE)
    col=((h>=18)&(h<=40)&(s>60)&(v>200))|(((h<=7)|(h>=173))&(s>170)&(v>175))|((h>=55)&(h<=95)&(s>110)&(v>140)&(th>4))
    fill=(((v>222)&(s<48)&(th>16))|((s>125)&(v>195)&(th>8))|col).astype(np.uint8)
    return fill,(bh>42).astype(np.uint8)
def rows_of(m,minn=3):
    k,lab,st,cen=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)),8); C=[]
    for i in range(1,k):
        x,y,w,h,a=st[i]
        if 11<=h<=78 and 3<=w<=150 and a>=22: C.append((x,y,w,h,cen[i][1]))
    R=[]
    for c in sorted(C,key=lambda c:c[0]):
        for r in R:
            if abs(r[-1][4]-c[4])<13 and abs(r[-1][3]-c[3])<20 and c[0]-(r[-1][0]+r[-1][2])<70: r.append(c); break
        else: R.append([c])
    return [r for r in R if len(r)>=minn]
L=[layers(F[i]) for i in range(n)]; ys=[]
for fill,edge in L: ys+=[float(np.mean([c[4] for c in r])) for r in rows_of(fill)]
cy=None
if len(ys)>=5:
    hist,edges=np.histogram(ys,bins=max(1,(Y1-Y0)//16),range=(0,Y1-Y0)); b=int(hist.argmax())
    cy=float(np.median([y for y in ys if edges[max(0,b-1)]<=y<=edges[min(len(edges)-1,b+2)]])); print(f"text line at y={(cy+Y0)/H:.3f} of height ({len(ys)} rows seen)",flush=True)
else: print("no text found",flush=True)
if os.environ.get("NOSUB"): cy=None
if os.environ.get("LINE"): cy=float(os.environ["LINE"])*H-Y0      # text line given by hand (fraction of height)
boxes=[]
for i in range(n):
    bx=None
    if cy is not None:
        fill,edge=L[i]; a,b=int(max(0,cy-HW)),int(min(Y1-Y0,cy+HW))
        R=[r for r in rows_of(fill,2)+rows_of(edge,4) if a<=np.mean([c[4] for c in r])<=b]
        if R:
            bx=[min(c[0] for r in R for c in r)-12,max(a,min(c[1] for r in R for c in r)-10)+Y0,max(c[0]+c[2] for r in R for c in r)+12,min(b,max(c[1]+c[3] for r in R for c in r)+10)+Y0]
    boxes.append(bx)
CREG=[float(v) for v in os.environ["REGION"].split(",")] if os.environ.get("COLOR")=="yellow" else None
EX=[[float(v) for v in e.split(",")] for e in os.environ.get("EXTRA","").split(";") if e]
so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get("THREADS","4")); S=ort.InferenceSession("models/lama_fp32.onnx",so,providers=["CPUExecutionProvider"])
def lama(img,mask):
    o=S.run(None,{"image":(img[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None],"mask":(mask>0).astype(np.float32)[None,None]})[0][0]
    return np.clip(o.transpose(1,2,0),0,255).astype(np.uint8)[...,::-1]
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=1080:1920:flags=lanczos","-an","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
for i in range(n):
    m=np.zeros((H,W),np.uint8); B=[boxes[j] for j in range(max(0,i-2),min(n,i+3)) if boxes[j]]       # hold boxes 2 frames either side
    if B:
        x0=max(0,min(b[0] for b in B)); y0=min(b[1] for b in B); x1=min(W,max(b[2] for b in B)); y1=max(b[3] for b in B); m[y0:y1,x0:x1]=255
    for e in EX: m[int(e[1]*H):int(e[3]*H),int(e[0]*W):int(e[2]*W)]=255
    if CREG:                                         # COLOR=yellow: bright yellow lettering anywhere inside REGION
        hsv=cv2.cvtColor(F[i],cv2.COLOR_BGR2HSV); yl=((hsv[...,0]>=21)&(hsv[...,0]<=36)&(hsv[...,1]>150)&(hsv[...,2]>190)).astype(np.uint8)*255
        rg=np.zeros((H,W),np.uint8); rg[int(CREG[1]*H):int(CREG[3]*H),int(CREG[0]*W):int(CREG[2]*W)]=255; yl&=rg
        yl=cv2.morphologyEx(yl,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        if cv2.countNonZero(yl)>60: m|=cv2.dilate(yl,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)))
    fr=F[i]
    if m.any():
        ys_,xs_=np.where(m>0); bx0,bx1,by0,by1=xs_.min(),xs_.max()+1,ys_.min(),ys_.max()+1
        soft=cv2.GaussianBlur(m,(0,0),2.5).astype(np.float32)[...,None]/255
        if bx1-bx0<=470 and by1-by0<=470:
            cx=int(np.clip((bx0+bx1)//2-256,0,W-512)); cyy=int(np.clip((by0+by1)//2-256,0,H-512))
            o=fr.copy(); o[cyy:cyy+512,cx:cx+512]=lama(fr[cyy:cyy+512,cx:cx+512],cv2.dilate(m[cyy:cyy+512,cx:cx+512],np.ones((5,5),np.uint8)))
        else:                                        # wide or tall area: 720x720 window resized to the model's 512
            cyy=int(np.clip((by0+by1)//2-360,0,H-720)); win=fr[cyy:cyy+720]; mm=cv2.dilate(m[cyy:cyy+720],np.ones((5,5),np.uint8))
            r=lama(cv2.resize(win,(512,512),interpolation=cv2.INTER_AREA),cv2.resize(mm,(512,512),interpolation=cv2.INTER_NEAREST))
            o=fr.copy(); o[cyy:cyy+720]=cv2.resize(r,(720,720),interpolation=cv2.INTER_CUBIC)
        # keep the model's texture, but take the overall colour from a smooth fill of the surroundings, so the
        # filled area can't come out paler or greyer than what's around it
        y_a,y_b,x_a,x_b=max(0,by0-40),min(H,by1+40),max(0,bx0-40),min(W,bx1+40)
        reg=fr[y_a:y_b,x_a:x_b]; mk=cv2.dilate(m[y_a:y_b,x_a:x_b],np.ones((7,7),np.uint8))
        smooth=cv2.inpaint(reg,mk,9,cv2.INPAINT_TELEA).astype(np.float32); lo=o[y_a:y_b,x_a:x_b].astype(np.float32)
        det=lo-cv2.GaussianBlur(lo,(0,0),9); o=o.copy(); o[y_a:y_b,x_a:x_b]=np.clip(cv2.GaussianBlur(smooth,(0,0),9)+det,0,255).astype(np.uint8)
        fr=(fr*(1-soft)+o*soft).astype(np.uint8)
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); print("done",out,flush=True)
