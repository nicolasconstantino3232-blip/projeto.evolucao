"""Mede 100% dos quadros. uso: python3 medir.py saida/ video1.mp4 [video2.mp4 ...]  (um processo por video)"""
import cv2,numpy as np,csv,sys,subprocess,os
from multiprocessing import Pool
def run(a):
    out,path=a; cv2.setNumThreads(1); v=os.path.splitext(os.path.basename(path))[0]
    os.makedirs(f"{out}/frames/{v}",exist_ok=True)
    pts=[p.strip(",") for p in subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","packet=pts_time","-of","csv=p=0",path],capture_output=True,text=True).stdout.split()]
    pts=sorted(map(float,pts))
    W,H=360,640
    p=subprocess.Popen(["ffmpeg","-v","error","-threads","1","-i",path,"-fps_mode","passthrough","-vf",f"scale={W}:{H}:flags=area","-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    rows=[];pg=ps=ph=None;i=0
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        im=np.frombuffer(b,np.uint8).reshape(H,W,3)
        cv2.imwrite(f"{out}/frames/{v}/{i:05d}.jpg",im,[1,88])
        s=cv2.resize(im,(180,320),interpolation=cv2.INTER_AREA); g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY)
        hsv=cv2.cvtColor(s,cv2.COLOR_BGR2HSV); m=s.reshape(-1,3).mean(0)
        p1,p50,p99=np.percentile(g,[1,50,99])
        hist=cv2.calcHist([hsv],[0,1,2],None,[16,4,4],[0,180,0,256,0,256]); cv2.normalize(hist,hist,1,0,cv2.NORM_L1)
        nit=cv2.Laplacian(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.CV_32F).var()
        # particulas quentes: pontos pequenos, claros, laranja/amarelos (fora da faixa da legenda)
        h2=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); mk=((h2[...,0]<32)&(h2[...,1]>110)&(h2[...,2]>215)).astype(np.uint8); mk[int(H*.60):int(H*.78)]=0
        n,_,st,_=cv2.connectedComponentsWithStats(mk,connectivity=8); ar=st[1:,4]; fa=int(((ar>=1)&(ar<=30)).sum()); fogo=float(mk.mean()*100)
        d=hd=dx=dy=rot=res=0.;zoom=1.
        if pg is not None:
            d=float(np.abs(s.astype(np.int16)-ps).mean()); hd=float(cv2.compareHist(ph,hist,cv2.HISTCMP_BHATTACHARYYA))
            pt=cv2.goodFeaturesToTrack(pg,200,0.01,6)
            if pt is not None and len(pt)>12:
                nx,stt,_=cv2.calcOpticalFlowPyrLK(pg,g,pt,None,winSize=(17,17),maxLevel=3); ok=stt.ravel()==1
                if ok.sum()>12:
                    M,inl=cv2.estimateAffinePartial2D(pt[ok],nx[ok],ransacReprojThreshold=1.0)
                    if M is not None:
                        zoom=float(np.hypot(M[0,0],M[1,0])); rot=float(np.degrees(np.arctan2(M[1,0],M[0,0]))); c=M@np.array([90,160,1]); dx,dy=float((c[0]-90)/1.8),float((c[1]-160)/3.2); res=float(1-inl.mean())
        rows.append([v,i,round(pts[i],3) if i<len(pts) else -1]+[round(float(x),3) for x in (g.mean(),p1,p50,p99,g.std(),hsv[...,1].mean(),m[2],m[1],m[0],nit,d,hd,dx,dy,zoom,rot,res)]+[fa,round(fogo,3)])
        pg,ph,ps=g,hist,s.astype(np.int16); i+=1
    with open(f"{out}/{v}.csv","w",newline="") as f:
        w=csv.writer(f); w.writerow("video quadro t luma p1 p50 p99 contraste sat R G B nitidez dif dif_hist cam_dx cam_dy cam_zoom cam_rot fora_camera faiscas area_fogo".split()); w.writerows(rows)
    return v,len(rows)
if __name__=="__main__":
    with Pool(min(4,os.cpu_count())) as P:
        for r in P.imap_unordered(run,[(sys.argv[1],x) for x in sys.argv[2:]]): print(*r,flush=True)
