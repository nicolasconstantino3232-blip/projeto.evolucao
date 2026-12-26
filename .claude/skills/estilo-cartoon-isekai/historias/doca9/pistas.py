"""recorta as 4 pistas dos quadros finais: python pistas.py <pasta jpg>"""
import cv2, sys, os
D = sys.argv[1]
def rec(n, cx, cy, w, sai, r=403/520.):
    i = cv2.imread(f'{D}/{n:02d}.jpg'); H, W = i.shape[:2]; w_ = int(w*W); h_ = int(w_/r); x = max(0, min(W-w_, int(cx*W-w_/2))); y = max(0, min(H-h_, int(cy*H-h_/2))); cv2.imwrite(f'{D}/pista{sai}.jpg', cv2.resize(i[y:y+h_, x:x+w_], (806, 1040), interpolation=cv2.INTER_CUBIC), [1, 92])
C = [x.split(',') for x in sys.argv[2:]]
for k, (n, cx, cy, w) in enumerate(C, 1): rec(int(n), float(cx), float(cy), float(w), k)
