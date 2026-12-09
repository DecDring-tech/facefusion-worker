"""Remove burned-in subtitles leaving no visible block: only the letter shapes (plus outline) are masked, and the holes
are filled by the LaMa model at native resolution. usage: desub3.py <src> <start> <dur> <out.mp4>
env: LINE (text line, fraction of height; required unless COLOR), BAND (half-height px at 720 wide, default 46),
     GROW (mask dilation px, default 11), COLOR=yellow + REGION="x0,y0,x1,y1" (yellow lettering anywhere in a region),
     THREADS. Run one at a time (about 3 s a frame)."""
import subprocess,sys,os,numpy as np,cv2,onnxruntime as ort
src,start,dur,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
W,H=720,1280; HW=int(os.environ.get("BAND","46")); GROW=int(os.environ.get("GROW","11"))
raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{start}","-t",f"{dur}","-i",src,"-vf",f"fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout
n=len(raw)//(W*H*3); F=np.frombuffer(raw[:n*W*H*3],np.uint8).reshape(n,H,W,3).copy()
KE=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)); KG=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(GROW,GROW))
MINH=int(os.environ.get("MINH","6")); MINA=int(os.environ.get("MINA","12")); MINW=int(os.environ.get("MINW","40"))
LINE=float(os.environ["LINE"]) if os.environ.get("LINE") else None
CREG=[float(v) for v in os.environ["REGION"].split(",")] if os.environ.get("COLOR")=="yellow" else None
EX=[[float(v) for v in e.split(",")] for e in os.environ.get("EXTRA","").split(";") if e]
SM=cv2.imread(os.environ["MASKPNG"],0) if os.environ.get("MASKPNG") else None      # MASKPNG: a fixed 720x1280 mask (a logo's own lines, from logomask.py)
def rows_of(m,minn):
    k,lab,st,cen=cv2.connectedComponentsWithStats(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)),8); C=[]
    for i in range(1,k):
        x,y,w,h,a=st[i]
        if 9<=h<=84 and 3<=w<=170 and a>=20: C.append((x,y,w,h,cen[i][1]))
    R=[]
    for c in sorted(C,key=lambda c:c[0]):
        for r in R:
            if abs(r[-1][4]-c[4])<14 and abs(r[-1][3]-c[3])<22 and c[0]-(r[-1][0]+r[-1][2])<75: r.append(c); break
        else: R.append([c])
    return [r for r in R if len(r)>=minn]
def mask_of(fr):
    m=np.zeros((H,W),np.uint8)
    if LINE is not None:
        a,b=int(LINE*H-HW),int(LINE*H+HW); roi=fr[a:b]; g=cv2.cvtColor(roi,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(roi,cv2.COLOR_BGR2HSV); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
        th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,KE); bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,KE)
        col=((h>=18)&(h<=40)&(s>60)&(v>200))|(((h<=7)|(h>=173))&(s>170)&(v>175))|((h>=55)&(h<=95)&(s>110)&(v>140)&(th>4))
        if os.environ.get("PALE"): col=col|((h>=14)&(h<=42)&(s>22)&(v>205)&(th>10))
        if os.environ.get("PURPLE"): col=col|((h>=122)&(h<=165)&(s>70)&(v>150)&(th>4))
        if os.environ.get("BLUE"): col=col|((h>=98)&(h<=128)&(s>110)&(v>140)&(th>4))
        fill=(((v>222)&(s<48)&(th>16))|((s>125)&(v>195)&(th>8))|col).astype(np.uint8); edge=(bh>42).astype(np.uint8)
        k,lab,st,cen=cv2.connectedComponentsWithStats(fill,8); C=[i for i in range(1,k) if MINH<=st[i][3]<=84 and st[i][4]>=MINA and st[i][2]<=440]
        rows=[]
        for i in sorted(C,key=lambda i:cen[i][1]):
            for r in rows:
                if abs(np.mean([cen[j][1] for j in r])-cen[i][1])<16: r.append(i); break
            else: rows.append([i])
        keep=[i for r in rows if sum(st[j][2] for j in r)>=MINW and (len(r)>=2 or max(st[j][2] for j in r)>=50 or os.environ.get("SINGLE")) for i in r]
        if keep: m[a:b]=np.isin(lab,keep).astype(np.uint8)*255          # the letters themselves; GROW covers their outline
    if CREG:
        hsv=cv2.cvtColor(fr,cv2.COLOR_BGR2HSV); yl=((hsv[...,0]>=20)&(hsv[...,0]<=36)&(hsv[...,1]>int(os.environ.get("YSAT","140")))&(hsv[...,2]>185)).astype(np.uint8)*255
        rg=np.zeros((H,W),np.uint8); rg[int(CREG[1]*H):int(CREG[3]*H),int(CREG[0]*W):int(CREG[2]*W)]=255; yl&=rg
        yl=cv2.morphologyEx(yl,cv2.MORPH_OPEN,np.ones((2,2),np.uint8))
        if cv2.countNonZero(yl)>30: m|=cv2.dilate(yl,np.ones((5,5),np.uint8))
    m=cv2.dilate(m,KG) if m.any() else m
    if SM is not None: m|=SM
    for e in EX: m[int(e[1]*H):int(e[3]*H),int(e[0]*W):int(e[2]*W)]=255      # EXTRA: small fixed boxes (a corner logo)
    return m
M=[mask_of(F[i]) for i in range(n)]
SMOOTH=bool(os.environ.get("SMOOTH"))
so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get("THREADS","4")); S=ort.InferenceSession("models/lama_fp32.onnx",so,providers=["CPUExecutionProvider"])
def lama(img,mask):
    o=S.run(None,{"image":(img[...,::-1].astype(np.float32)/255).transpose(2,0,1)[None],"mask":(mask>0).astype(np.float32)[None,None]})[0][0]
    return np.clip(o.transpose(1,2,0),0,255).astype(np.uint8)[...,::-1]
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=1080:1920:flags=lanczos","-an","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
tot=0
for i in range(n):
    m=M[i].copy()
    if i>0: m|=M[i-1]
    if i<n-1: m|=M[i+1]                          # words fade over a frame
    fr=F[i]
    if m.any():
        tot+=1; o=fr.copy(); todo=m.copy(); guard=0
        if SMOOTH: o=cv2.inpaint(fr,m,9,cv2.INPAINT_TELEA); todo[:]=0      # plain backgrounds: smooth fill, no model
        while todo.any() and guard<5:
            guard+=1; ys,xs=np.where(todo>0); cx=int(np.clip(xs.min()-24,0,W-512)); cy=int(np.clip((ys.min()+ys.max())//2-256,0,H-512)) if ys.max()-ys.min()<460 else int(np.clip(ys.min()-24,0,H-512))
            sub=m[cy:cy+512,cx:cx+512]; o[cy:cy+512,cx:cx+512]=np.where(sub[...,None]>0,lama(o[cy:cy+512,cx:cx+512],sub),o[cy:cy+512,cx:cx+512]); todo[cy:cy+512,cx:cx+512]=0
        # colour safety: keep the model's texture, take the broad tone from a smooth fill of the surroundings
        ys,xs=np.where(m>0); ya,yb,xa,xb=max(0,ys.min()-30),min(H,ys.max()+31),max(0,xs.min()-30),min(W,xs.max()+31)
        reg=fr[ya:yb,xa:xb]; mk=m[ya:yb,xa:xb]; tone=cv2.GaussianBlur(cv2.inpaint(reg,mk,5,cv2.INPAINT_TELEA).astype(np.float32),(0,0),7)
        lo=o[ya:yb,xa:xb].astype(np.float32); fix=np.clip(lo+0.6*(tone-cv2.GaussianBlur(lo,(0,0),7)),0,255)
        soft=cv2.GaussianBlur(mk,(0,0),1.5).astype(np.float32)[...,None]/255
        o[ya:yb,xa:xb]=(reg*(1-soft)+fix*soft).astype(np.uint8); fr=o
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); print(f"done {out} frames filled {tot}/{n} mean mask {np.mean([float((x>0).mean()) for x in M])*100:.2f}%",flush=True)
