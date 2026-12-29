"""gera texturas/pbr/pinceladas.png, ladrilho sem emenda: RGB = sorteio de cada pincelada (tom, temperatura, inclinação), A = cerdas. python3 pinceladas.py"""
import numpy as np, cv2, os
W = 1024; g = np.random.default_rng(12); im = np.zeros((W, W, 4), np.float32); im[...] = .5
for cam, (n, L, l) in enumerate(((1500, 120, 26), (2600, 84, 18), (3600, 54, 11))):
    for _ in range(n):
        x, y = g.uniform(0, W, 2); a = g.normal(0, .30); c = g.uniform(0, 1, 3); q, w = L*g.uniform(.6, 1.3), l*g.uniform(.6, 1.35); m = int(q)+4; Y, X = np.mgrid[-m:m+1, -m:m+1].astype(np.float32); u = X*np.sin(a)+Y*np.cos(a); v = X*np.cos(a)-Y*np.sin(a)+5*np.sin(u/q*2.2)
        e = 1-np.maximum(np.abs(u)/q, 0)**4-(np.abs(v)/w)**2.6; ce = .5+.5*np.sin(v*2.1+g.uniform(0, 6)+.7*np.sin(u*.05)); al = np.clip(e*3.2, 0, 1)*(.55+.45*np.clip(ce+1.1-np.abs(u)/q*1.3, 0, 1)); ix, iy = (np.arange(-m, m+1)+int(x)) % W, (np.arange(-m, m+1)+int(y)) % W; s = im[np.ix_(iy, ix)]; t = np.dstack([np.full_like(u, c[0]), np.full_like(u, c[1]), np.full_like(u, c[2]), ce]); al = al[..., None]*.92; im[np.ix_(iy, ix)] = s*(1-al)+t*al
o = (im.clip(0, 1)*255).astype('uint8'); cv2.imwrite(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pbr', 'pinceladas.png'), o[..., [2, 1, 0, 3]]); print(o.shape, o.mean((0, 1)))
