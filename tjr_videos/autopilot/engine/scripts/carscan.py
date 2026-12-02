import cv2,numpy as np,subprocess,sys,os,json
f=sys.argv[1]; out=f"cars/{os.path.basename(f)[:-4]}.json"
if os.path.exists(out): sys.exit()
net=cv2.dnn.readNet("models/yolox_s.onnx")
g=[];s=[]
for st in (8,16,32):
    n=640//st; yy,xx=np.meshgrid(np.arange(n),np.arange(n),indexing="ij"); g.append(np.stack([xx,yy],-1).reshape(-1,2)); s.append(np.full((n*n,1),st))
g=np.concatenate(g);s=np.concatenate(s)
W,H=360,640
raw=subprocess.run(["ffmpeg","-v","error","-i",f,"-t","60","-vf",f"fps=0.5,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
n=len(raw)//(W*H*3); res=[]
for i in range(n):
    img=np.frombuffer(raw[i*W*H*3:(i+1)*W*H*3],np.uint8).reshape(H,W,3)
    pad=np.full((640,640,3),114,np.uint8); pad[:H,:W]=img
    net.setInput(cv2.dnn.blobFromImage(pad.astype(np.float32),1.0,(640,640),swapRB=False)); o=net.forward()[0].copy()
    o[:,2:4]=np.exp(o[:,2:4])*s; sc=o[:,4:5]*o[:,5:]; cls=sc.argmax(1); conf=sc.max(1)
    k=(conf>0.5)&((cls==2)|(cls==7)); car=float((o[k,2]*o[k,3]).max()/(W*H)) if k.any() else 0.0
    kp=(conf>0.5)&(cls==0); per=float((o[kp,2]*o[kp,3]).max()/(W*H)) if kp.any() else 0.0
    res.append([i*2.0,round(car,3),round(per,3)])
json.dump({"file":f,"frames":res},open(out,"w"))
