"""Remove burned-in word-by-word subtitles from a short clip, frame by frame.
usage: desub.py <src> <start> <dur> <out.mp4> [y0 y1]   (band to search, fractions of height; default 0.40 0.88)
env BAND = half-height in px (at 720 wide) of the strip around the subtitle line that may be touched (default 48).
Letters are thin strokes: pure white or strongly coloured (top-hat keeps strokes, drops big white areas like shirts and
sky) plus their thin dark outline/shadow (black-hat). A row needs 3+ letter-sized pieces lined up, and has to sit on the
line where text shows up most across the clip, so teeth, eyes and jewellery elsewhere are left alone.
Prints the line's height as a fraction (put our own caption there)."""
import subprocess,sys,os,numpy as np,cv2
src,start,dur,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
y0f,y1f=(float(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>6 else (0.40,0.88)
W,H=720,1280; HW=int(os.environ.get("BAND","48"))
raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{start}","-t",f"{dur}","-i",src,"-vf",f"fps=30,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout
n=len(raw)//(W*H*3); F=np.frombuffer(raw[:n*W*H*3],np.uint8).reshape(n,H,W,3).copy()
Y0,Y1=int(H*y0f),int(H*y1f); KE=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))
def layers(fr):
    roi=fr[Y0:Y1]; g=cv2.cvtColor(roi,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(roi,cv2.COLOR_BGR2HSV); s,v=hsv[...,1],hsv[...,2]
    th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,KE); bh=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,KE)
    h=hsv[...,0]
    col=((h>=18)&(h<=40)&(s>60)&(v>200))|(((h<=7)|(h>=173))&(s>170)&(v>175))|((h>=55)&(h<=95)&(s>110)&(v>140)&(th>4))   # yellow, red, green highlight words
    fill=(((v>222)&(s<48)&(th>16))|((s>125)&(v>195)&(th>8))|col).astype(np.uint8)
    edge=(bh>42).astype(np.uint8)
    loose=((th>8)|(bh>22)|col).astype(np.uint8)
    return fill,edge,loose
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
for fill,edge,loose in L: ys+=[float(np.mean([c[4] for c in r])) for r in rows_of(fill)]
if len(ys)<5: print("no text found"); cy=None
else:
    hist,edges=np.histogram(ys,bins=max(1,(Y1-Y0)//16),range=(0,Y1-Y0)); b=int(hist.argmax())
    cy=float(np.median([y for y in ys if edges[max(0,b-1)]<=y<=edges[min(len(edges)-1,b+2)]])); print(f"text line at y={(cy+Y0)/H:.3f} of height ({len(ys)} rows seen)")
if os.environ.get("LINE"): cy=float(os.environ["LINE"])*H-Y0      # text line given by hand
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-vf","scale=1080:1920:flags=lanczos","-an","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)); masks=[]
for i in range(n):
    m=np.zeros((Y1-Y0,W),np.uint8)
    if cy is not None:
        fill,edge,loose=L[i]; a,b=int(max(0,cy-HW)),int(min(Y1-Y0,cy+HW))
        R=[r for r in rows_of(fill,2)+rows_of(edge,4) if a<=np.mean([c[4] for c in r])<=b]
        for r in R:
            x0=max(0,min(c[0] for c in r)-14); x1=min(W,max(c[0]+c[2] for c in r)+14); ya=max(a,min(c[1] for c in r)-8); yb=min(b,max(c[1]+c[3] for c in r)+8)
            m[ya:yb,x0:x1]|=((fill[ya:yb,x0:x1]|edge[ya:yb,x0:x1]|loose[ya:yb,x0:x1])*255).astype(np.uint8)   # inside a found row, take every thin or coloured bit
    masks.append(cv2.dilate(m,K))
for i in range(n):                                   # hold each mask a frame either side: words fade in and out
    m=masks[i].copy()
    if i>0: m|=masks[i-1]
    if i<n-1: m|=masks[i+1]
    full=np.zeros((H,W),np.uint8); full[Y0:Y1]=m
    enc.stdin.write((cv2.inpaint(F[i],full,5,cv2.INPAINT_TELEA) if full.any() else F[i]).tobytes())
enc.stdin.close(); enc.wait()
