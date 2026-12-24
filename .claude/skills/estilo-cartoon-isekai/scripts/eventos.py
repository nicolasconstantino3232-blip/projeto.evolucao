"""Cataloga flashes de impacto, cortes, paleta e sincronia som-imagem.
uso: python3 eventos.py dados/ v1 [v2 ...]   (precisa de dados/frames/vN/ e, se houver, dados/vN.wav)"""
import cv2,numpy as np,sys,glob,os,json
from multiprocessing import Pool
D=sys.argv[1]
def h(p):
    q=cv2.resize(cv2.imread(p),(45,80),interpolation=cv2.INTER_AREA)
    x=(q//43).reshape(-1,3).astype(int); c=np.bincount(x[:,0]*36+x[:,1]*6+x[:,2],minlength=216)/len(x)
    return c,np.sort(c)[-3:].sum(),q
def run(v):
    F=sorted(glob.glob(f"{D}/frames/{v}/*.jpg")); R=[h(p) for p in F]
    H=np.array([r[0] for r in R]); T=np.array([r[1] for r in R]); n=len(F)
    d=lambda a,b:np.abs(H[a]-H[b]).sum()/2
    fl=[];i=2
    while i<n-6:
        if d(i-1,i)>.45:
            back=[k for k in range(1,6) if d(i-1,i+k)<.6*d(i-1,i) and d(i-1,i+k)<.42]
            if back: fl.append((i,back[0])); i+=back[0]+1; continue
        i+=1
    cut=[i for i in range(1,n) if d(i-1,i)>.45 and not any(a<=i<=a+b for a,b in fl)]
    out={"video":v,"quadros":n,"flashes":fl,"cortes":cut}
    w=f"{D}/{v}.wav"
    if os.path.exists(w):
        import librosa
        y,sr=librosa.load(w,sr=22050); hop=245
        o=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop); rms=librosa.feature.rms(y=y,hop_length=hop)[0]
        t=librosa.onset.onset_detect(onset_envelope=o,sr=sr,hop_length=hop,units='time')*30
        big=[f for f in t if o[min(int(f/30*sr/hop),len(o)-1)]>np.percentile(o,93)]
        q=lambda L:[round(float(min((b-x for b in big),key=abs,default=99)),1) for x in L]
        out["atraso_som_flash_quadros"]=q([a for a,_ in fl]); out["atraso_som_corte_quadros"]=q(cut)
        out["onsets_fortes_por_s"]=round(len(big)/(n/30),2)
    pal=[]
    b=[0]+cut+[n]
    for a,e in zip(b,b[1:]):
        if e-a<20: continue
        X=np.concatenate([R[k][2].reshape(-1,3) for k in np.linspace(a+2,e-3,6).astype(int)]).astype(np.float32)
        _,l,c=cv2.kmeans(X,5,None,(3,20,1),2,cv2.KMEANS_PP_CENTERS); o_=np.argsort(-np.bincount(l.ravel(),minlength=5))
        pal.append((a,e,["#%02X%02X%02X"%tuple(int(z) for z in c[k][::-1]) for k in o_]))
    out["paletas"]=pal; json.dump(out,open(f"{D}/{v}_eventos.json","w")); return out
if __name__=="__main__":
    with Pool(5) as p:
        for o in p.imap(run,sys.argv[2:]):
            print("\n==",o["video"],"flashes",o["flashes"],"\nsom-flash",o.get("atraso_som_flash_quadros"),"\ncortes",o["cortes"],"\nsom-corte",o.get("atraso_som_corte_quadros"),"onsets/s",o.get("onsets_fortes_por_s"))
            for a,e,c in o["paletas"]: print(a,e,*c)
