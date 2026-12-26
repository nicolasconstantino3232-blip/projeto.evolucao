"""ACABAMENTO DA LUTA CORPO A CORPO. python luta_corpo_monta.py <quadros crus> <pontos.json> <saída>
Rastro do golpe, estrela e faísca no contato, quadro de impacto (vinho e creme) só nos três golpes grandes, onda de ar, brilho da luz e canto escuro."""
import sys, os, json, cv2, numpy as np; from multiprocessing import Pool
P, J, S = sys.argv[1:4]; D = json.load(open(J)); Q, C = D['quadros'], D['contatos']; os.makedirs(S, exist_ok=True)
W, H = 720, 1280; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); hx = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (1, 3, 5)], np.float32)
DONO = ('lia', 'lia', 'lia', 'lia', 'teo', 'teo', 'teo', 'lia', 'lia', 'lia', 'lia', 'teo'); canto = 1-.34*np.clip(np.hypot((xx/W-.5)*1.15, (yy/H-.5)*1.05)-.36, 0, 1)[..., None]*1.5; GRANDES = {27, 134, 159, 172}
def grande(c): return c['forca'] >= 1.
def poligono(m, P_, cor=1.): cv2.fillPoly(m, [np.round(np.array(P_)*16).astype(np.int32)], cor, cv2.LINE_AA, 4)
def rastro(f, luz):
    """fita que a mão ou o pé rápido deixa no ar: larga na ponta nova, some na antiga"""
    q = Q[f]
    for c_, dono in zip(C, DONO):
        if c_['m'] == 'costas' or not -5 <= f-c_['f'] <= 3: continue
        k = dono+'_'+c_['m']; L = q[k]
        p = np.array([[a*H, b*H] for a, b, d in L]); d = L[0][2]; v = np.linalg.norm(p[0]-p[1])
        if d < .6 or v < 30: continue
        t = np.linspace(0, 1, 26); i = np.minimum((t*4).astype(int), 3); u = t*4-i; g = lambda j: p[np.clip(j, 0, 5)]; c = .5*(2*g(i)+(g(i+1)-g(i-1))*u[:, None]+(2*g(i-1)-5*g(i)+4*g(i+1)-g(i+2))*u[:, None]**2+(3*g(i)-g(i-1)-3*g(i+1)+g(i+2))*u[:, None]**3)
        n = np.gradient(c, axis=0); n = np.stack([-n[:, 1], n[:, 0]], 1)/np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-3); lg = (.055 if '_pe' in k else .036)*H*1.9/d; a = min(1, (v-30)/60)
        for s, op in ((1., .16), (.55, .22), (.22, .40)): m = np.zeros((H, W), np.float32); r = (lg*s*.5*(1-t)**.7)[:, None]; poligono(m, np.concatenate([c+n*r, (c-n*r)[::-1]])); luz += cv2.GaussianBlur(m, (0, 0), 2.2)[..., None]*op*a*np.array((1., .93, .80), np.float32)
def estrela(m, x, y, r, n, g, fino=.16):
    a0 = g.uniform(0, 6.28); P_ = []
    for i in range(n*2): a = a0+i*np.pi/n+g.uniform(-.10, .10); R = r*(g.uniform(.65, 1.15) if i % 2 == 0 else fino); P_.append((x+np.cos(a)*R, y+np.sin(a)*R))
    poligono(m, P_)
def um(f):
    im = cv2.imread(f'{P}/{f:05d}.jpg')
    if im is None: return f
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4) if im.shape[1] != W else im; im = im[..., ::-1].astype(np.float32)/255
    for c in C: # onda de ar entorta a imagem
        w = f-c['f']
        if grande(c) and 1 <= w < 9: x, y, d = c['p'][min(w, len(c['p'])-1)]; x, y = x*H, y*H; R = 60+w*62; dx, dy = xx-x, yy-y; q = np.hypot(dx, dy)+1e-3; e = np.exp(-((q-R)/34)**2)*20*c['forca']*(1-w/9); im = cv2.remap(im, xx-dx/q*e, yy-dy/q*e, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    luz = np.zeros((H, W, 3), np.float32); rastro(f, luz)
    for k, c in enumerate(C):
        w = f-c['f']; F = c['forca']; g = np.random.default_rng(k*7+1)
        if not 0 <= w < 11 or w >= len(c['p']): continue
        x, y, d = c['p'][w]; x, y = x*H, y*H; e = min(1.6, 2.3/max(d, .8))
        if w < (4 if grande(c) else 3): # estrela de dois tons, muda de desenho a cada quadro
            g2 = np.random.default_rng(k*31+w); r = H*(.055+.085*F)*e*(1, .82, .5, .3)[w]
            for cor, s in (('#ff9a34', 1.), ('#ffe9b0', .66), ('#ffffff', .38)): m = np.zeros((H, W), np.float32); estrela(m, x, y, r*s, 7 if F < 1 else 11, g2); im = im*(1-m[..., None])+hx(cor)*m[..., None]; luz += cv2.GaussianBlur(m, (0, 0), 26*e)[..., None]*hx('#ffb45a')*.55*(1-w*.2)
        n = int(7+22*F); m = np.zeros((H, W, 3), np.float32) # faíscas com queda
        for i in range(n):
            a = g.uniform(0, 6.28); v = g.uniform(9, 30)*(.5+.6*F)*e; t = w+.6; p0 = np.array((x+np.cos(a)*v*t*(1-.030*t), y+np.sin(a)*v*t*(1-.030*t)+.55*t*t)); p1 = p0-np.array((np.cos(a)*v, np.sin(a)*v+1.1*t))*.75; b = max(0, 1-w/g.uniform(6, 11)); cv2.line(m, tuple(int(q*16) for q in p1), tuple(int(q*16) for q in p0), (1.*b, .72*b, .30*b), max(1, int(3*e*b)), cv2.LINE_AA, 4)
        luz += m*1.2+cv2.GaussianBlur(m, (0, 0), 7)*1.4
        if w >= 1: # anel fino de ar
            R = H*(.04+.035*w)*(.5+.6*F)*e; m = np.zeros((H, W), np.float32); cv2.ellipse(m, (int(x), int(y)), (int(R), int(R*.86)), 0, 0, 360, 1., max(1, int((7-w*.6)*e*(.4+.6*F))), cv2.LINE_AA); luz += cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]*max(0, .55-.055*w)*np.array((1, .95, .85), np.float32)
    if any(grande(c) and -1 <= f-c['f'] < 6 for c in C): # linhas de velocidade fugindo do contato
        c = next(c for c in C if grande(c) and -1 <= f-c['f'] < 6); w = f-c['f']; x, y, d = c['p'][max(0, w)]; x, y = x*H, y*H; g = np.random.default_rng(f); m = np.zeros((H, W), np.float32)
        for a in g.uniform(0, 6.28, 34): r0 = g.uniform(.34, .60)*H; b = g.uniform(.003, .011); poligono(m, [(x+np.cos(a)*r0, y+np.sin(a)*r0), (x+np.cos(a-b)*H*1.3, y+np.sin(a-b)*H*1.3), (x+np.cos(a+b)*H*1.3, y+np.sin(a+b)*H*1.3)])
        luz += m[..., None]*.55*(1-max(0, w)/6)
    t = Q[f]['t'] # poder nasce na mão: raio nela, fogo nele
    if t > 226:
        a = min(1, (t-226)/10); x, y, d = Q[f]['lia_maoD'][0]; x, y = x*H, y*H; e = H*.10*1.9/d; g = np.random.default_rng(f//2); m = np.zeros((H, W), np.float32)
        for _ in range(int(3+6*a)):
            b = g.uniform(0, 6.28); p = np.array((x, y)); L = [p]
            for _ in range(6): b += g.normal(0, .75); p = p+np.array((np.cos(b), np.sin(b)-.25))*e*g.uniform(.12, .34)*a; L.append(p)
            cv2.polylines(m, [np.round(np.array(L)*16).astype(np.int32)], False, 1., max(1, int(e*.035)), cv2.LINE_AA, 4)
        luz += m[..., None]*np.array((.85, 1., 1.), np.float32)*1.1+(cv2.GaussianBlur(m, (0, 0), e*.07)*2.2)[..., None]*hx('#38a8ff')+(cv2.GaussianBlur(m, (0, 0), e*.5)*2.)[..., None]*hx('#2a7cff')
    if t > 229:
        a = min(1, (t-229)/10); x, y, d = Q[f]['teo_maoE'][0]; x, y = x*H, y*H; e = H*.12*1.9/d; X, Y = (xx-x)/e, (yy-y)/e; r_ = np.zeros((H, W), np.float32)
        for i in range(9): u = (f*.045*(1+i % 3*.25)+i*.37) % 1; r_ += np.exp(-(((X-.22*np.sin(i*2.4+f*.21+u*4)*(.4+u))/(.26*(1-u*.75)))**2+((Y+u*1.5-.08)/(.34*(1-u*.55)))**2))*(1-u)**.6
        r_ = np.clip(r_*a*.62, 0, 1.4)[..., None]; fg = np.clip((r_-.22)*5, 0, 1); cor = np.where(r_ > .80, hx('#fff2b8'), np.where(r_ > .50, hx('#ffb52e'), hx('#ff5a18'))); im = im*(1-fg)+cor*fg; luz += cv2.GaussianBlur(fg[..., 0], (0, 0), e*.4)[..., None]*hx('#ff7a22')*.8
    im = im+luz; br = np.clip(im-.80, 0, 2); im = im+cv2.GaussianBlur(br, (0, 0), 9)*.40+cv2.GaussianBlur(br, (0, 0), 34)*.38; im = im*canto; im = np.clip(im, 0, 3); im = np.where(im > .82, .82+.18*(1-np.exp(-(im-.82)/.18)), im); l = im.mean(2, keepdims=True); im = np.clip(l+(im-l)*1.10, 0, 1); im = im+(im*im*(3-2*im)-im)*.32
    for c in C: # quadro de impacto: 2 de vinho e creme, 1 invertido
        w = f-c['f']
        if c['forca'] >= 1. and c['m'] != 'costas' and 0 <= w < 3:
            x, y, d = c['p'][w]; x, y = x*H, y*H; g = cv2.GaussianBlur(im.mean(2), (0, 0), 1.6); lim_ = cv2.GaussianBlur(g, (0, 0), 60)*.55+.5*g.mean(); fg = np.clip((g-lim_)*14+.5, 0, 1); raio = np.zeros((H, W), np.float32); q = np.random.default_rng(f)
            for a in q.uniform(0, 6.28, 46): r0 = q.uniform(.16, .40)*H; b = q.uniform(.006, .030); poligono(raio, [(x+np.cos(a)*r0, y+np.sin(a)*r0), (x+np.cos(a-b)*H*1.4, y+np.sin(a-b)*H*1.4), (x+np.cos(a+b)*H*1.4, y+np.sin(a+b)*H*1.4)])
            A, B = (hx('#4a0d1c'), hx('#fff0cc')) if w < 2 else (hx('#ffe6a8'), hx('#d8542a')); q2 = fg[..., None]; k = A*(1-q2)+B*q2; k = k*(1-raio[..., None])+B*raio[..., None]; m = np.zeros((H, W), np.float32); estrela(m, x, y, H*.20, 12, q, .22); k = k*(1-m[..., None])+(np.ones(3, np.float32) if w < 2 else hx('#4a0d1c'))*m[..., None]; im = k if w < 2 else k*.88+im*.12
    cv2.imwrite(f'{S}/{f:05d}.jpg', (im.clip(0, 1)*255).astype('uint8')[..., ::-1], [1, 95]); return f
if __name__ == '__main__':
    F = [f for f in range(len(Q)) if os.path.exists(f'{P}/{f:05d}.jpg')]
    with Pool(int(os.environ.get('NUCLEOS', 3))) as p: list(p.imap_unordered(um, F, 4))
    print('prontos', len(F))
