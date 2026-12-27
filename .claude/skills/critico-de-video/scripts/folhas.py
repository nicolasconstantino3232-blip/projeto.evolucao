"""Folhas de contato: o vídeo inteiro em miniaturas com tempo e número do quadro.
python folhas.py <video> <pasta> [passo em quadros=6] [de_s] [ate_s] [largura da miniatura=250]"""
import cv2, numpy as np, sys, os
v, o = sys.argv[1:3]; passo = int(sys.argv[3]) if len(sys.argv) > 3 else 6; c = cv2.VideoCapture(v); fps = c.get(5) or 30; a = float(sys.argv[4]) if len(sys.argv) > 4 else 0.; b = float(sys.argv[5]) if len(sys.argv) > 5 else 1e9; lg = int(sys.argv[6]) if len(sys.argv) > 6 else 250
os.makedirs(o, exist_ok=True); L = []; q = n = 0; W = int(c.get(3)); H = int(c.get(4)); col = 8 if H > W else 4; lin = 2 if H > W else 4; lg = lg if H > W else int(lg*1.8); alt = int(lg*H/W); folhas = []
def fecha():
    global L, n
    if not L: return
    while len(L) % (col*lin): L.append(np.zeros_like(L[0]))
    p = f'{o}/folha_{n:03d}.jpg'; cv2.imwrite(p, np.vstack([np.hstack(L[i*col:(i+1)*col]) for i in range(lin)]), [1, 90]); folhas.append(p); n += 1; L = []
while c.grab():
    t = q/fps
    if q % passo == 0 and a <= t < b:
        _, i = c.retrieve(); i = cv2.resize(i, (lg, alt), interpolation=cv2.INTER_AREA); s = f'{t:.1f}s q{q}'
        for cor, g in (((0, 0, 0), 5), ((0, 255, 255), 2)): cv2.putText(i, s, (6, 24), 0, .62, cor, g, cv2.LINE_AA)
        L.append(i)
        if len(L) == col*lin: fecha()
    q += 1
fecha(); print(f'{q} quadros, {q/fps:.1f} s, {len(folhas)} folhas de {col*lin} miniaturas (1 a cada {passo} quadros = {passo/fps:.2f} s)'); print('\n'.join(folhas))
