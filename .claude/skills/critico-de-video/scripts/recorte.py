"""Lupa: o mesmo pedaço da tela em vários quadros, lado a lado, para provar ou derrubar uma suspeita.
python recorte.py <video> <saida.jpg> <quadros: 12,13,14 ou 100-160:4> [x y w h em fração da tela 0..1] [colunas=6] [largura=320]"""
import cv2, numpy as np, sys
v, s, qs = sys.argv[1:4]; Q = []
for p in qs.split(','):
    if '-' in p: r, _, k = p.partition(':'); a, b = map(int, r.split('-')); Q += list(range(a, b+1, int(k or 1)))
    else: Q.append(int(p))
x, y, w, h = [float(k) for k in sys.argv[4:8]] if len(sys.argv) > 7 else (0, 0, 1, 1); col = int(sys.argv[8]) if len(sys.argv) > 8 else 6; lg = int(sys.argv[9]) if len(sys.argv) > 9 else 320; c = cv2.VideoCapture(v); I = {}; q = 0; mx = max(Q)
while q <= mx and c.grab():
    if q in Q: _, i = c.retrieve(); H, W = i.shape[:2]; i = i[int(y*H):int((y+h)*H), int(x*W):int((x+w)*W)]; i = cv2.resize(i, (lg, int(lg*i.shape[0]/i.shape[1])), interpolation=cv2.INTER_CUBIC); [cv2.putText(i, f'q{q}', (6, 24), 0, .65, cor, g, cv2.LINE_AA) for cor, g in (((0, 0, 0), 5), ((0, 255, 255), 2))]; I[q] = i
    q += 1
L = [I[k] for k in Q if k in I]; L += [np.zeros_like(L[0])]*(-len(L) % col); cv2.imwrite(s, np.vstack([np.hstack(L[k:k+col]) for k in range(0, len(L), col)]), [1, 92]); print(s, len(Q), 'quadros')
