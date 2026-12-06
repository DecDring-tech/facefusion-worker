import subprocess,numpy as np,cv2,sys
def line_of(f,st,du=3.3):
    W,H=360,640
    raw=subprocess.run(["ffmpeg","-v","error","-ss",f"{st}","-t",f"{du}","-i",f,"-vf",f"fps=6,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout
    n=len(raw)//(W*H*3); ys=[]; KE=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))
    for i in range(n):
        fr=np.frombuffer(raw[i*W*H*3:(i+1)*W*H*3],np.uint8).reshape(H,W,3); a,b=int(H*0.30),int(H*0.92); roi=fr[a:b]
        g=cv2.cvtColor(roi,cv2.COLOR_BGR2GRAY); hsv=cv2.cvtColor(roi,cv2.COLOR_BGR2HSV); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]; th=cv2.morphologyEx(g,cv2.MORPH_TOPHAT,KE)
        fill=(((v>222)&(s<48)&(th>16))|((h>=18)&(h<=40)&(s>90)&(v>200)&(th>6))).astype(np.uint8)
        k,lab,stt,cen=cv2.connectedComponentsWithStats(fill,8); C=[j for j in range(1,k) if 4<=stt[j][3]<=42 and stt[j][4]>=6 and stt[j][2]<=80]
        rows={}
        for j in C: rows.setdefault(int(cen[j][1]//8),[]).append(j)
        for key,r in rows.items():
            if len(r)>=3 and max(stt[j][0]+stt[j][2] for j in r)-min(stt[j][0] for j in r)<300: ys.append((a+np.mean([cen[j][1] for j in r]))/H)
    if len(ys)<6: return None,0
    hist,edges=np.histogram(ys,bins=40,range=(0.3,0.92)); b=int(hist.argmax()); sel=[y for y in ys if edges[max(0,b-1)]<=y<=edges[min(40,b+2)]]
    return round(float(np.median(sel)),3),len(sel)
if __name__=="__main__": print(line_of(sys.argv[1],float(sys.argv[2])))
