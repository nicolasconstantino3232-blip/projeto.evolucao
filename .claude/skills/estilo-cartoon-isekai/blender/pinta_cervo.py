"""Pinta a textura do cervo no mapa do autor: pelagem com pincelada, pintas, barriga e garganta claras, focinho, boca, orelha, chifre e casco.
python3 pinta_cervo.py <cervo.npz> <saida.jpg> [lado em pontos]"""
import sys, numpy as np, cv2; from scipy.ndimage import map_coordinates
z = np.load(sys.argv[1]); T = int(sys.argv[3]) if len(sys.argv) > 3 else 3072; s = .0088; f = z['f'].reshape(-1, 4); uv = z['uv'].reshape(-1, 4, 2); P = z['V'][0].astype(float)/s; P[:, 1] += 10; N = z['N0']; ch = z['chifre'].astype(float); A = np.concatenate([P, N, ch[:, None], z['olho'][:, None].astype(float)], 1)
B = np.zeros((T, T, 8), np.float32); M = np.zeros((T, T), np.uint8)
for q, u in zip(f, uv):
    for t in ((0, 1, 2), (0, 2, 3)):
        a = np.stack([u[list(t), 0]*T, (1-u[list(t), 1])*T], 1); x0, y0 = np.maximum(np.floor(a.min(0)).astype(int)-1, 0); x1, y1 = np.minimum(np.ceil(a.max(0)).astype(int)+2, T); X, Y = np.meshgrid(np.arange(x0, x1)+.5, np.arange(y0, y1)+.5); d = (a[1, 1]-a[2, 1])*(a[0, 0]-a[2, 0])+(a[2, 0]-a[1, 0])*(a[0, 1]-a[2, 1])
        if abs(d) < 1e-9: continue
        w0 = ((a[1, 1]-a[2, 1])*(X-a[2, 0])+(a[2, 0]-a[1, 0])*(Y-a[2, 1]))/d; w1 = ((a[2, 1]-a[0, 1])*(X-a[2, 0])+(a[0, 0]-a[2, 0])*(Y-a[2, 1]))/d; w2 = 1-w0-w1; m = np.minimum(np.minimum(w0, w1), w2) > -.02; i = q[list(t)]; B[y0:y1, x0:x1][m] = w0[m][:, None]*A[i[0]]+w1[m][:, None]*A[i[1]]+w2[m][:, None]*A[i[2]]; M[y0:y1, x0:x1][m] = 1
I = np.where(M); D = B[I]; x, y, h, n, chi = D[:, 0], D[:, 1], D[:, 2], D[:, 3:6]/np.maximum(np.linalg.norm(D[:, 3:6], axis=1, keepdims=True), 1e-6), D[:, 6]; n = -n if (N[:, 2]*(P[:, 2]-90))[np.abs(P[:, 1]-20) < 30].mean() < 0 else n; g = np.random.default_rng(3); C3 = g.random((48, 48, 48)).astype(np.float32)
def ruido(a, b, c, o=3):
    r, am, to = 0., 1., 0.
    for i in range(o): r = r+am*map_coordinates(C3, [a*2**i+7*i, b*2**i, c*2**i+3*i], order=1, mode='grid-wrap'); to += am; am *= .55
    return r/to
hx = lambda c: (np.array([int(c[i:i+2], 16) for i in (1, 3, 5)])/255.)[None]; ss = lambda v, a, b: (lambda t: t*t*(3-2*t))(np.clip((v-a)/(b-a), 0, 1))
def linha(pt, larg): # distância até um traço desenhado de perfil (y, z)
    d = np.full(len(y), 1e9)
    for (a, b), (c, e) in zip(pt[:-1], pt[1:]): v = np.array([c-a, e-b]); t = np.clip(((y-a)*v[0]+(h-b)*v[1])/(v@v), 0, 1); d = np.minimum(d, np.hypot(y-a-t*v[0], h-b-t*v[1]))
    return 1-ss(d, larg*.25, larg)
tr = ruido(y*.10+h*.03, h*.55, x*.55, 4)-.5; pel = ruido(y*.32, h*2.6, x*2.6, 3)-.5; gr = ruido(y*.05, h*.05, x*.05, 2)-.5; cx = 5.9*ss(-y, 25, 65); l = x-cx; lado = np.where(l > 0, 1., -1.); corpo = (h > 62).astype(float); c = np.repeat(hx('#bd7638'), len(y), 0)
def poe(cor, m): global c; m = np.clip(m, 0, 1)[:, None]; c = c*(1-m)+hx(cor)*m
poe('#8f4f26', ss(n[:, 2]+.6*tr, .15, .75)*ss(h, 92, 110)*.9); poe('#d29a5c', ss(90-h+14*tr, 0, 10)*corpo*.8); poe('#5b3220', (1-ss(np.abs(x-.2)+3*tr, .8, 2.6))*ss(n[:, 2], .5, .8)*(h > 100)*(y > -45)*(y < 78)*.85)
poe('#f6ead6', ss(-n[:, 2]+.9*tr+.25*(78-h)/10, .22, .55)*(h > 60)*(h < 90)*(y > -30)*(y < 72)); pern = ss(66-h+6*tr, 0, 8); poe('#b67b46', pern); poe('#f0dfc6', pern*ss(-n[:, 0]*lado+.6*tr, .25, .6)*.85); poe('#cfa270', ss(34-h+5*tr, 0, 8)*.7); poe('#8a5630', pern*ss(-n[:, 1]+.5*tr, .55, .85)*(h > 22)*.45)
poe('#f7ecd9', ss(y+6*tr, 74, 78)*ss(h, 80, 86)*(1-ss(h, 108, 113))*ss(n[:, 1], .15, .5)); poe('#4a2a1c', linha([(75, 112), (77, 100), (74, 86)], 2.2)*ss(n[:, 1], .0, .3)*.6)
rabo = ((y > 80)&(h > 106))|((y > 74)&(h > 114)); poe('#8f4f26', rabo*1.); poe('#fdf5e6', rabo*ss(n[:, 1]+.5*tr, -.05, .25)); poe('#3a2118', rabo*ss(h+3*tr, 130, 134)*(n[:, 1] < .2)*.7)
for q, (r_, z_) in enumerate(((1.9, 112.5), (1.75, 106.5), (1.65, 100), (1.5, 93.5), (1.35, 87.5))): # pintas em fileiras, com falhas
    for k in range(15):
        for sd in (-1, 1): y0 = -25+7.1*k+3.4*(q % 2)+g.normal(0, 1.), z_+g.normal(0, .9); a = r_*g.uniform(.72, 1.15); m = 1-ss(np.hypot((y-y0[0])/1.25, (h-y0[1])*np.where(np.abs(n[:, 2]) > .6, 1.6, 1.))+.8*pel, a*.72, a); g.random() > .10 and y0[0] < 72 and poe('#fbefd8', m*(np.sign(x) == sd)*(n[:, 2] > -.35)*corpo*.95)
for pt, w, k in (([(-24, 112), (-15, 99), (-12, 85), (-17, 72)], 3.4, .42), ([(53, 115), (43, 100), (44, 85), (55, 70)], 3.6, .42), ([(-36, 104), (-28, 92), (-26, 80)], 2.4, .28), ([(66, 100), (62, 86), (66, 72)], 2.6, .25), ([(8, 82), (16, 88), (24, 84)], 1.8, .15), ([(-40, 124), (-50, 112), (-52, 100)], 2.6, .25)): poe('#5e321c', linha(pt, w)*k*(np.abs(n[:, 0]) > .35))
gar = ss(-n[:, 1]+.7*tr, .35, .7)*(y < -28)*(y > -64); poe('#f6ead6', gar*ss(h+16*tr-.35*np.abs(l), 101, 113)*(1-ss(h, 121, 124))); poe('#d8a46a', gar*(1-ss(h+16*tr, 98, 108))*.45)
cab = (y < -56)&(h > 119)&(chi < .4); poe('#b5702f', cab*1.); poe('#7a4424', cab*ss(n[:, 2]+.6*tr, .45, .85)*(h > 138)*.85); poe('#6c3c22', cab*ss(-y, 77, 82)*ss(n[:, 2]+.5*tr, .35, .75)*.8); poe('#f8edda', cab*ss(-n[:, 2]+.5*tr, .10, .45)*(h < 131)); poe('#f8edda', cab*ss(-y+2*tr, 82.5, 84.5)*(1-ss(-y, 87.2, 88.4))*(h < 132)*.85); poe('#9a5a2c', cab*linha([(-60, 131), (-68, 128.5), (-75, 128)], 1.6)*.5)
do = np.hypot((y+67.6)/1.35, h-136.1); al = cab*(np.abs(l) > 5); poe('#f6e6cc', al*(1-ss(do+1.2*tr, 3.5, 4.6))*.9); poe('#22140f', al*(1-ss(do, 2.5, 3.0))); poe('#22140f', al*linha([(-70.6, 134.6), (-73.4, 132.6)], .9)); poe('#3a2016', al*linha([(-64.5, 139.6), (-68, 140.4), (-71.5, 138.9)], .7)*.8)
poe('#1b1213', cab*ss(-y+.35*(h-127), 86.9, 87.5)*ss(h, 125.9, 126.5)); poe('#6d6470', cab*(1-ss(np.hypot((y+89)/1.6, (h-128.7)/.55), .6, 1.1))*.8); poe('#050303', cab*(1-ss(np.hypot((y+88.6)/.9, (h-127)/.6), .6, 1.))*(np.abs(l) > 1)); poe('#4a271a', cab*linha([(-90.6, 125.1), (-86, 124.7), (-80, 125.0), (-76.4, 126.2)], .55)*.95)
ore = (np.abs(l) > 11.8)&(h > 137)&(y < -50)&(chi < .5)&(y > -64); poe('#a5642f', ore*1.); poe('#efcdb2', ore*ss(-n[:, 1]+.5*tr, .05, .4)); poe('#7a4a34', ore*ss(-n[:, 1], .05, .4)*(ruido(l*.35, h*.35, y*2., 2) > .60)*.7); poe('#2e1b15', ore*ss(np.abs(l)+4*tr, 25, 28)*.9)
cf = ss(chi, .3, .7); e = ruido(x*.9, y*.9, h*.12, 3); poe('#a98a5e', cf); poe('#d9c196', cf*ss(e, .42, .62)); poe('#6b4c32', cf*ss(-e, -.40, -.30)); poe('#fbf0d4', cf*ss(h+18*np.abs(gr), 170, 182)*.9); poe('#5a3b28', cf*(1-ss(h, 151, 156))*.7)
poe('#2b211e', 1-ss(h+.8*tr, 6.2, 7.0)); poe('#6b5a52', (1-ss(np.abs(h-4.2), .3, .8))*.55); poe('#8d6a4c', ss(9.6-h, 0, 1.6)*(h > 6.4)*.6)
c = c*(1+.34*pel*(1-cf*.5)+.22*tr+.16*gr)[:, None]; c = np.where(((pel > .17)&(chi < .3)&(h > 8))[:, None], c*1.10+.012, c); im = np.zeros((T, T, 3), np.float32); im[I] = np.clip(c, 0, 1)
for _ in range(10): k = cv2.dilate(M, np.ones((3, 3), np.uint8)); b = cv2.blur(im, (3, 3))/np.maximum(cv2.blur(M.astype(np.float32), (3, 3)), 1e-6)[..., None]; im = np.where(((k == 1)&(M == 0))[..., None], b, im); M = k   # sobra de tinta além da borda, para não abrir costura
cv2.imwrite(sys.argv[2], (np.clip(im, 0, 1)[..., ::-1]*255).astype('uint8'), [1, 92]); print('pintado', im.shape)
