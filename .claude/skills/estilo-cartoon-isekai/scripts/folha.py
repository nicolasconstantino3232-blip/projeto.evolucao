"""Folha de contato. uso: python3 folha.py dados/ video passo colunas linhas largura saida/ [ini fim]"""
import cv2,numpy as np,sys,glob
D,v=sys.argv[1:3]; st,C,R,W=map(int,sys.argv[3:7]); O=sys.argv[7]
n=len(glob.glob(f"{D}/frames/{v}/*.jpg")); a,b=map(int,sys.argv[8:10]) if len(sys.argv)>9 else (0,n)
F=list(range(a,min(b,n),st)); H=W*16//9
for k in range(0,len(F),C*R):
    P=F[k:k+C*R]; S=np.zeros((H*((len(P)+C-1)//C),W*C,3),np.uint8)
    for j,f in enumerate(P):
        y,x=j//C*H,j%C*W; S[y:y+H-1,x:x+W-1]=cv2.resize(cv2.imread(f"{D}/frames/{v}/{f:05d}.jpg"),(W-1,H-1),interpolation=cv2.INTER_AREA)
        cv2.rectangle(S,(x,y),(x+32,y+11),(0,0,0),-1); cv2.putText(S,str(f),(x+1,y+9),0,.35,(0,255,255),1,cv2.LINE_AA)
    o=f"{O}/{v}_{P[0]:05d}_{P[-1]:05d}_p{st}.jpg"; cv2.imwrite(o,S,[1,86]); print(o)
    open(f"{D}/vistos.log","a").write(f"{v} {' '.join(map(str,P))}\n")
