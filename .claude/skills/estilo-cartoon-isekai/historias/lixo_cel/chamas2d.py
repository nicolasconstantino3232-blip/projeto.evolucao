"""CHAMA DOS BRASEIROS desenhada na montagem: a mesma labareda de ruina.Chama (três tintas, sempre de frente), com desenho novo nos 30 quadros por segundo, mesmo quando o cenário é reconstruído pelos vizinhos."""
import math, numpy as np, cv2
BRASEIROS = [(5.1402, 11.2261, 0.0), (-5.1402, 11.2261, 0.0), (9.3242, 5.6737, 0.0), (-9.3242, 5.6737, 0.0), (8.5646, -1.5539, 0.0), (-8.5646, -1.5539, 0.0)]   # iguais aos de ruina.py
CORES = ('#ff6a1c', '#ffb02e', '#fff0a8')
def junta(im, f, CA, zc, px, lin, srg):
    """im = cenário em sRGB (h, w, 3); zc = distância de cada ponto do cenário. Do fundo para a frente: clarão, depois as três tintas; a coluna que está na frente tapa"""
    H, W = im.shape[:2]; cam = np.array(CA.M)[:3, 3]; inv = np.linalg.inv(CA.M); L = []
    for i, p in enumerate(BRASEIROS):
        p = np.array([p[0], p[1], p[2]+1.46]); d = cam-p; d[2] = 0; d /= max(np.linalg.norm(d), 1e-6); z = -(inv@np.append(p, 1))[2]
        if z > .6: L.append((z, i*1.7, p, np.array([-d[1], d[0], 0])))
    for z, s, p, r in sorted(L, key=lambda q: -q[0]):
        a, l = 1.9, .62; X, Y, M = px(CA, p+[0, 0, a*.40]); R = 2.7*(1+.05*math.sin(f*1.3+s))*M; x0, x1, y0, y1 = [int(v) for v in (max(0, X-R), min(W, X+R), max(0, Y-R), min(H, Y+R))]
        if x1-x0 < 4 or y1-y0 < 4: continue
        k = zc.shape[1]/W; mx, my = np.meshgrid((np.arange(x0, x1, dtype=np.float32)+.5)*k-.5, (np.arange(y0, y1, dtype=np.float32)+.5)*k-.5); vz = cv2.remap((zc > z*.985).astype(np.float32), mx, my, cv2.INTER_LINEAR)[..., None]; gx, gy = np.meshgrid(np.arange(x0, x1), np.arange(y0, y1)); g = np.clip(1-np.hypot(gx-X, gy-Y)/R, 0, 1).astype(np.float32)[..., None]**2*.5*vz; roi = lin(im[y0:y1, x0:x1].astype(np.float32)); roi = srg(roi+(lin(_h('#ff9a3c'))-roi)*g)
        for i, c in enumerate(CORES):
            q = (1., .70, .40)[i]; A, B = [], []; pu = 1+.10*math.sin(f*.9+s)+.06*math.sin(f*2.1+s*2)
            for j in range(25):
                v = j/24; w = l*q*(math.sin(math.pi*min(1, v*.86+.14))**.8)*(1-v)**.35*(1+.16*math.sin(v*9-f*.75+s+i)); x = l*.42*v**1.3*math.sin(v*4.2-f*.52+s)+l*.12*math.sin(f*.31+s)*v; h = v*a*q**.75*pu; A.append(px(CA, p+r*(x-w)+[0, 0, h])[:2]); B.append(px(CA, p+r*(x+w)+[0, 0, h])[:2])
            m = np.zeros(roi.shape[:2], np.uint8); cv2.fillPoly(m, [((np.array(A+B[::-1])-[x0, y0])*16).round().astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(np.float32)[..., None]/255*vz; roi = roi+(_h(c)-roi)*m
        im = im.copy(); im[y0:y1, x0:x1] = roi
    return im
_h = lambda c: np.array([int(c[i:i+2], 16)/255 for i in (1, 3, 5)], np.float32)
