"""python acaba.py <pasta dos .exr> <saída> [quadros]: desenha os poderes (cortados pela profundidade), clareia e grava NN.jpg. Serve ao storyboard (quadros.py) e ao vídeo (trailer.py): no vídeo o quadro traz f (tempo), sem (acaso fixo da cena), cam e vel (borrão de movimento)"""
import sys, os, json, glob; A_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sys.path.insert(0, os.path.join(A_, 'efeitos')); from poderes import *; from poderes import _fita; from fluido import pinta_fogo; import OpenEXR; from multiprocessing import Pool
P, S = sys.argv[1:3]; FG = os.environ.get('FOGO', ''); os.makedirs(S, exist_ok=True); J = {}; [J.__setitem__(k, v) for f in glob.glob(P+'/pontos_*.json') for k, v in json.load(open(f)).items() if v.get('hora', 0) >= J.get(k, {}).get('hora', 0)]
FI = {k: (lambda z: (z['T'], z['D']))(np.load(f'{FG}/{k}.npz')) for k in ('estouro', 'tocha', 'cometa', 'labareda')}; AZUL = dict(nucleo=hx('#f4fcff'), meio=hx('#a8dcff'), fora=hx('#3f8fe0')); VERM = dict(nucleo=hx('#ffe0d0'), meio=hx('#ff5a3c'), fora=hx('#ff1c10'))
_GB = cv2.GaussianBlur
def _borrao(m, k, sigmaX=0, sigmaY=0, **q):
    """GaussianBlur que não engasga: zera números minúsculos e faz o desfoque grande em tamanho menor"""
    if m.dtype == np.uint8: return _GB(m, k, sigmaX, sigmaY=sigmaY, **q)
    m = np.where(np.abs(m) < 1e-6, 0, m).astype(np.float32); f = min(int(sigmaX//4), min(m.shape[:2])//30)
    if k == (0, 0) and not sigmaY and f >= 2: h, w = m.shape[:2]; return cv2.resize(_GB(cv2.resize(m, (w//f, h//f), interpolation=cv2.INTER_AREA), (0, 0), sigmaX/f), (w, h), interpolation=cv2.INTER_LINEAR)
    return _GB(m, k, sigmaX, sigmaY=sigmaY, **q)
cv2.GaussianBlur = _borrao
_RU = {}
I2 = lambda x: int(np.clip(x, -9999, 9999))
def _ruido():
    """ruído de nuvem que emenda nas bordas"""
    if 'r' not in _RU:
        g = np.random.default_rng(8); o = np.zeros((1024, 1024), np.float32)
        for n, k in ((4, .5), (8, .27), (16, .14), (32, .07), (64, .04)): z = np.pad(g.random((n, n)).astype(np.float32), 2, mode='wrap'); b = cv2.resize(z, None, fx=1024//n, fy=1024//n, interpolation=cv2.INTER_CUBIC); c = 2*1024//n; o += b[c:c+1024, c:c+1024]*k
        _RU['r'] = (o-o.min())/(o.max()-o.min())
    return _RU['r']
def jorro(t, a, f, n, forca, vida, cor, sobe, abre, sem, cada=4):
    """brasas que nascem sem parar: uma rajada pequena a cada 4 quadros"""
    [brasas(t, a, f, i, max(2, round(n*cada/vida*1.6)), forca, vida, cor, sobe, abre, sem+i % 97) for i in range((f//cada)*cada, f-int(vida*1.2)-5, -cada)]
def corte(q, v):
    """a câmera pulou de um plano para outro? No corte não existe borrão: sem isto, o último quadro de cada plano sai esticado na direção do plano seguinte"""
    A, B = (np.array(m['cam'])[:, :3] for m in (q, v)); a, b = (-R_.T@np.array(m['cam'])[:, 3] for R_, m in ((A, q), (B, v))); g_ = np.degrees(np.arccos(np.clip((np.trace(A@B.T)-1)/2, -1, 1)))
    return bool(abs(q['lente']/v['lente']-1) > .02 or g_ > 5 or np.linalg.norm(a-b) > (2.5 if a[2] > 70 else .35))
PELO_ALFA = {'capivaras'}
def borra(im, Z, n, q, W, H, ID, MX=None):
    """borrão de movimento pela profundidade: onde cada ponto estava no quadro vizinho, contando a câmera e quem anda"""
    v = next((J[str(k)] for k in (n+1, n-1) if str(k) in J and J[str(k)].get('cena') == q['cena'] and not corte(q, J[str(k)])), None)
    if v is None: return im, Z
    sg = 1 if v['f'] > q['f'] else -1; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); A, B = (np.vstack([np.array(m['cam']), [0, 0, 0, 1]]) for m in (q, v)); K = q['lente']*H; K2 = v['lente']*H; Zs = cv2.medianBlur(np.minimum(Z, 400).astype(np.float32), 5); c = np.stack([(xx-W/2)/K*Zs, -(yy-H/2)/K*Zs, -Zs, np.ones_like(Zs)], -1); M = B@np.linalg.inv(A); D = c@M.T.astype(np.float32)
    if q.get('vel') and ID is not None:
        i_ = cv2.resize(np.asarray(ID, np.float32), (W, H), interpolation=cv2.INTER_NEAREST)
        for k, w in q['vel'].items(): D[..., :3] += (np.abs(i_-int(k)) < .3)[..., None]*(B[:3, :3]@np.array(w)*sg).astype(np.float32)
    if MX is not None: D[..., :3] += (MX@B[:3, :3].T.astype(np.float32))*sg   # cada pata e cada gota com a velocidade dela
    z = np.maximum(-D[..., 2], .05); dx = (D[..., 0]/z*K2+W/2-xx)*sg; dy = (-D[..., 1]/z*K2+H/2-yy)*sg; m = np.hypot(dx, dy); k = np.minimum(1, 96/np.maximum(m, 1e-3))*.62
    if MX is not None and q.get('cena') in PELO_ALFA: li = 1-cv2.GaussianBlur((np.abs(MX).max(-1) > .002).astype(np.float32), (0, 0), 1.2); dx, dy, m = dx*li, dy*li, m*li   # pelo em lâminas transparentes soma a velocidade de cada camada: o corpo borrava e a perna ficava fantasma
    if (np.percentile(m, 98) if MX is None else np.percentile(m, 99.8)) < 1.: return im, Z
    dx, dy = cv2.blur(dx*k, (9, 9)), cv2.blur(dy*k, (9, 9)); N = 15 if m.max() > 30 else 9 if m.max() > 12 else 5; mv = np.hypot(dx, dy).astype(np.float32); G = np.stack([Zs, mv], -1)
    def junta(a, U, esc):
        """soma ao longo do movimento. Quem está na frente e quase parado não entra no borrão do fundo (senão a perna deixa um fantasma)"""
        so = np.zeros_like(a, np.float32); pe = np.zeros((H, W, 1), np.float32)
        for u in U:
            x_, y_ = xx+dx*u*esc, yy+dy*u*esc; g = cv2.remap(G, x_, y_, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE); w = np.where(g[..., 0] < Zs*.86, np.clip(g[..., 1]*.5-abs(u)*mv*esc+1.5, 0, 1), 1.)[..., None].astype(np.float32); so += cv2.remap(a, x_, y_, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)*w; pe += w
        return np.where(pe > .5, so/np.maximum(pe, 1e-3), a)
    b = junta(im.astype(np.float32), np.linspace(-.5, .5, N, dtype=np.float32), 1.); return (junta(b, np.linspace(-.5, .5, 5, dtype=np.float32), 1.25/N) if mv.max() > N*1.5 else b), Z   # a 2ª passada curta tampa os vãos (luz rápida não vira pente)
def oclusao(im, Z, q, W, H, px=2):
    """OCLUSÃO DE AMBIENTE pela profundidade: três tamanhos de sombra (contato do pé no chão, canto entre peças, vão entre prédios). A sombra é fria e nunca cai no que emite luz"""
    w, h = W//px, H//px; z = cv2.medianBlur(cv2.resize(np.minimum(Z, 400).astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST), 3); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); K = q['lente']*h; P_ = np.stack([(xx-w/2)/K*z, (yy-h/2)/K*z, z], -1)
    a, b = np.roll(P_, -1, 1)-P_, P_-np.roll(P_, 1, 1); du = np.where(np.abs(a[..., 2:]) < np.abs(b[..., 2:]), a, b); a, b = np.roll(P_, -1, 0)-P_, P_-np.roll(P_, 1, 0); dv = np.where(np.abs(a[..., 2:]) < np.abs(b[..., 2:]), a, b); N_ = np.cross(dv, du); N_ /= np.linalg.norm(N_, axis=-1, keepdims=True)+1e-9; N_ *= np.where((N_*P_).sum(-1, keepdims=True) > 0, -1, 1); g = np.random.default_rng(3); gi = cv2.resize(g.random((8, 8)).astype(np.float32), (8, 8)); gi = np.tile(gi, (h//8+1, w//8+1))[:h, :w]*6.283; tot = np.zeros((h, w), np.float32)
    for Rm, pe, n in ((.16, .9, 8), (.55, 1., 10), (None, .8, 10)):
        R_ = np.full_like(z, Rm) if Rm else z*.045+.4; rp = np.clip(R_*K/z, 1.5, 46); o = np.zeros((h, w), np.float32)
        for i in range(n):
            an = gi+i*2.399; rr = rp*((i+.6)/n)**.7; sx, sy = xx+np.cos(an)*rr, yy+np.sin(an)*rr; zs = cv2.remap(z, sx, sy, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE); v = np.stack([(sx-w/2)/K*zs, (sy-h/2)/K*zs, zs], -1)-P_; d = np.sqrt((v*v).sum(-1))+1e-6; o += np.maximum(0, (v*N_).sum(-1)/d-.10)/(1+(d/R_)**2*2.2)
        tot += pe*o/n
    tot = cv2.medianBlur(np.clip(tot*1.55, 0, 1), 5); pesos = 0; so = 0
    for dx in range(-3, 4, 1):
        for dy in (-3, -1, 1, 3): p = np.exp(-np.abs(np.roll(z, (dy, dx), (0, 1))-z)/(z*.02+.03)); so = so+np.roll(tot, (dy, dx), (0, 1))*p; pesos = pesos+p
    A = cv2.resize((so+tot*1e-4)/(pesos+1e-4), (W, H), interpolation=cv2.INTER_LINEAR); A = np.clip(A, 0, 1)*np.clip(1.25-im.max(2)*1.1, 0, 1)*np.clip((398-Z)/40, 0, 1); return im*(1-A[..., None]*np.array((.86, .82, .70), np.float32))
def disco(r):
    r = max(1, int(r)); y, x = np.mgrid[-r:r+1, -r:r+1]; k = (np.hypot(x, y) <= r+.3).astype(np.float32); return k/k.sum()
def macio(o, px=1.05):
    """a profundidade vem sem suavização: recortar a névoa direto por ela deixa a borda do personagem em degraus"""
    b = cv2.GaussianBlur(np.asarray(o, np.float32), (0, 0), px*LARG/720); x = np.clip((b-.12)/.76, 0, 1); return x*x*(3-2*x)
def foco(im, Z, F, forca):
    """lente aberta: o que está longe do ponto de foco desmancha, e luz pequena vira bolinha"""
    for ri, z0, z1 in ((3, 1.35, 1.9), (7, 1.9, 3.6)):
        m = np.clip((Z/F-z0)/(z1-z0), 0, 1).astype(np.float32); k = disco(ri*forca); lu = 1+np.clip(im.max(2, keepdims=True)-.5, 0, 2)*2.5; w = (m[..., None]+.002)*lu; b = cv2.filter2D(im*w, -1, k)/cv2.filter2D(w, -1, k)[..., None] if w.ndim == 2 else cv2.filter2D(im*w, -1, k)/cv2.filter2D(w[..., 0], -1, k)[..., None]; m = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)), (0, 0), .9)[..., None]; im = im*(1-m)+b*m   # o pixel da borda, que já vem suavizado do render, não troca pelo fundo borrado: sem degrau no contorno
    m = np.clip((.55-Z/F)/.25, 0, 1).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), max(.4, 5*forca))[..., None]; return im*(1-m)+cv2.filter2D(im, -1, disco(9*forca))*m if m.max() > .02 else im
def lente(im, n, W, H):
    """o que uma lente de cinema faz: risco azul nas luzes fortes, halo, cor que abre nas bordas e grão"""
    br = np.clip(im.max(2)-.90, 0, 1)*im.mean(2); p = cv2.resize(br, (W//4, H//4), interpolation=cv2.INTER_AREA); ri = cv2.GaussianBlur(p, (0, 0), sigmaX=26, sigmaY=.7)*1.5+cv2.GaussianBlur(p, (0, 0), sigmaX=9, sigmaY=.6)*.6; ha = cv2.GaussianBlur(p, (0, 0), 14)*.7; up = lambda x: cv2.resize(x, (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; im = im+up(ri)*np.array((.30, .55, 1.), np.float32)*.55+up(ha)*np.array((1., .62, .40), np.float32)*.55
    for c, k in ((0, 1.0016), (2, .9984)): im[..., c] = cv2.warpAffine(im[..., c], np.array([[k, 0, W/2*(1-k)], [0, k, H/2*(1-k)]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    g = cv2.GaussianBlur(np.random.default_rng(n).normal(0, 1, (H, W)).astype(np.float32), (0, 0), .7); return np.clip(im+g[..., None]*.016*(1-.6*im.mean(2, keepdims=True)), 0, 1)
def calor(im, L, f, W, H):
    """ar quente que ondula acima da chama: L = [(x, y, raio)]"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dx = np.zeros((H, W), np.float32)
    for x, y, r_ in L: dx += np.exp(-((xx-x)/(r_*1.5))**2-((yy-(y-r_*2.2))/(r_*2.6))**2)*np.sin(yy/r_*3.2+f*.9+np.sin(xx/r_*2+f*.4))*min(5., r_*.07)
    return cv2.remap(im, xx+dx, yy+dx*.4, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def filme(t, nome, q, c, px, ang=0., alt=1., cor=FOGO, forca=1., brilho=1.):
    T, D = FI[nome]; i = int(q) % len(T); ax, ay = dict(estouro=(160, 214), tocha=(160, 230), cometa=(236, 160), labareda=(160, 280))[nome]; ca, sa = np.cos(ang), np.sin(ang); k = .5; A = np.array([[ca*px, -sa*px*alt], [sa*px, ca*px*alt]])*k; M = np.hstack([A, (np.array(c)*k-A@np.array([ax, ay]))[:, None]]); W, H = t.W, t.H; z = lambda x: cv2.warpAffine(x.astype(np.float32)/150., M, (W//2, H//2), flags=cv2.INTER_LINEAR); pinta_fogo(t, z(T[i]), z(D[i]), cor, forca, brilho=brilho)
LARG = int(os.environ.get('LARG', 720))
ARQ = lambda n: next((x for x in (f'{P}/{n:04d}.exr', f'{P}/{n:03d}.exr') if os.path.exists(x)), f'{P}/{n:03d}.exr')
def um(n):
    q = J[str(n)]; video = 'cena' in q; ch = {k: v for z in OpenEXR.File(ARQ(n) if video else f'{P}/{n:02d}.exr', separate_channels=True).parts for k, v in z.channels.items()}; pega = lambda s: [v.pixels for k, v in ch.items() if k.endswith(s)][0]; im = np.stack([pega('Combined.'+c) for c in 'RGB'], -1).astype(np.float32); Z = pega('.Z').astype(np.float32); W, H = LARG, LARG*16//9
    im = np.clip(cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4), 0, 4); Z = cv2.resize(np.minimum(Z, 400), (W, H), interpolation=cv2.INTER_LINEAR); ln = q['lente']; G = Tela(W, H); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); xy = lambda p: np.array((p[0]*H, p[1]*H)); tam = lambda r, d: r*H*ln/max(d, .25); f = 40+q['f'] if video else 40+n; g = rg(q['sem'] if video else n, 5); lz = np.zeros_like(im); im_c = np.zeros((H, W), np.float32)
    ID_ = next((v.pixels for k, v in ch.items() if 'Object Index' in k or 'IndexOB' in k), None)
    MX = [v.pixels for c_ in 'RGB' for k, v in ch.items() if k.endswith('mexe.'+c_)]; MX = cv2.resize(np.stack(MX, -1).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR) if len(MX) == 3 else None
    if video: im = oclusao(im, Z, q, W, H)*1.10*q.get('ganho', 1.); im = foco(im, Z, *q['foco']) if q.get('foco') else im; im, Z = borra(im, Z, n, q, W, H, ID_, MX)
    def cola(k, d, folga=.12, mole=.10):
        o = macio(np.clip((Z-d+folga)/mole+.5, 0, 1))[..., None]; a = k.tinta[..., 3:]*o; G.tinta[..., :3] = G.tinta[..., :3]*(1-a)+k.tinta[..., :3]*o; G.tinta[..., 3:] = 1-(1-G.tinta[..., 3:])*(1-a); G.luz += k.luz*o; G.nitido += k.nitido*o; G.halo += k.halo*(o if video else .10+.90*o); G.dx += k.dx; G.dy += k.dy; G.torto |= k.torto
    def banha(p, cor, F, raio_=1.2):
        c = xy(p); R = tam(raio_, p[2]); lz[...] += (np.exp(-((xx-c[0])**2+(yy-c[1])**2)/R**2)*np.exp(-((Z-p[2])/(raio_*1.1))**2)*F)[..., None]*(cor['fora']*.6+cor['meio']*.4).astype(np.float32)
    for e in q['e']:
        k, t = e[0], Tela(W, H); L = [x for x in e[1:] if isinstance(x, list)]; a = xy(L[0]) if L else None; d = L[0][2] if L else 0
        if k == 'fogo': r = tam(e[2], d); filme(t, 'tocha', f*1.2, a+(0, r*.5), r/30, 0, 1.25); (jorro(t, a, f, 26, 1., 30, FOGO, 2.2, max(.3, r/70), 1) if video else brasas(t, a, f, f-14, 26, 1., 30, FOGO, 2.2, max(.3, r/70), 1)); cola(t, d, .15, .12); banha(L[0], FOGO, .9, e[2]*5)
        elif k == 'buraco': # facho azul que atravessa a poeira
            ab = e[4] if len(e) > 4 else 1.
            b = xy(L[1]); r = tam(e[2], d); v = b-a; l = np.hypot(*v); v = v/l; s = ((xx-a[0])*v[0]+(yy-a[1])*v[1])/l; w = np.abs(-(xx-a[0])*v[1]+(yy-a[1])*v[0]); lg = r*.55*(1+1.9*np.clip(s, 0, 2)); m = np.clip(1-w/lg, 0, 1)**.8*np.clip(s*7+.4, 0, 1)*np.exp(-np.clip(s, 0, 9)*1.9); m *= 1+.35*np.sin(w/r*9+2)*np.exp(-s); o = np.clip((Z-d*.86)/(d*.12)+.5, .25, 1); G.luz += (m*o*.42*ab)[..., None]*AZUL['fora']; G.luz += (np.exp(-((xx-a[0])**2+(yy-a[1])**2)/(r*1.5)**2)*.30*o*ab)[..., None]*AZUL['meio']
            for i_ in range(70): u = (g.uniform(0, 1.1)+f*.0018*video) % 1.1; c = a+v*l*u+np.array((-v[1], v[0]))*g.uniform(-.8, .8)*r*(1+1.6*u); t.soma(t.mascara([[(c[0]+np.cos(h)*z, c[1]+np.sin(h)*z) for h in np.arange(8)*.785] for z in (g.uniform(.8, 2.6),)]), AZUL['nucleo'], .7*np.exp(-u), True)
            cola(t, d*.8); banha(L[0], AZUL, .7*ab, 1.6)
        elif k == 'brilho_buraco': r = tam(e[2], d); G.luz += (np.exp(-((xx-a[0])**2+(yy-a[1])**2)/(r*1.7)**2)*.20)[..., None]*AZUL['fora']; banha(L[0], AZUL, .35, 1.6); [t.soma(t.mascara([[(c[0]+np.cos(h)*z, c[1]+np.sin(h)*z) for h in np.arange(8)*.785] for z in (g.uniform(1, 3.4),)]), AZUL['nucleo'], .6, True) for c in (a+g.normal(0, 1.3, (60, 2))*r)]; cola(t, d*.8)
        elif k == 'faisca': (jorro(t, a, f, 130, 1.3, 26, FOGO, .4, tam(.10, d)/13, 1, 2) if video else (brasas(t, a, f, f-9, 90, 1.3, 26, FOGO, .4, tam(.10, d)/14, 1), brasas(t, a, f, f-20, 60, 1.2, 34, FOGO, .3, tam(.10, d)/11, 2))); estrela(t, a, 1+f//2*4*video, f//2*4*video, tam(.32, d)*(1+.25*np.sin(f*2.3)*video), LUZ, 12); cola(t, d, .3); banha(L[0], FOGO, .8)
        elif k == 'costura': # solda em brasa: do branco (acabou de fazer) ao vermelho
            P_ = np.array([xy(x) for x in L]); e_ = max(1.6, tam(.016, d)); n_ = len(P_)
            for i in range(n_-1): u = i/(n_-2); c = hx('#ff4a1c')*(1-u)+hx('#fff2c8')*u; m = np.maximum(t.mascara([_fita(_l(P_[i], P_[i+1], 6), np.full(6, e_*2))]), t.mascara([[(P_[q][0]+np.cos(h)*e_, P_[q][1]+np.sin(h)*e_) for h in np.arange(12)*.5236] for q in (i, i+1)])); t.pinta(cv2.GaussianBlur(m, (0, 0), e_*1.6), hx('#ff6a1c')*(.7+.3*u), .8); t.pinta(m, c*1.15, 1.); t.soma(cv2.GaussianBlur(m, (0, 0), e_*3), FOGO['fora'], .35+.5*u)
            cola(t, d-.1, .3)
        elif k == 'solda': # arco da solda: pisca, solta fagulha que cai e quica
            r = tam(.066*e[2], d); b_ = (1., .55, .85, .35, .95, .7)[f % 6]; bl_ = .72+(b_-.72)*.4; estrela(t, a, 1+f*8, f*8, max(14, r*3.4)*(.7+.5*b_), LUZ, 11); t.soma(np.exp(-((xx-a[0])**2+(yy-a[1])**2)/(r*.55+2)**2), hx('#e8f6ff'), 2.2*b_); t.soma(np.exp(-((xx-a[0])**2+(yy-a[1])**2)/(r*3+4)**2), hx('#8fc4ff'), .38*bl_); S_ = []
            for i in range(f, f-26, -1):
                h_ = rg(i, 77)
                for _ in range(7):
                    an_ = h_.uniform(-2.9, .3); vl = h_.uniform(.10, .55)*r*.55; w = f-i+h_.random(); vi = h_.uniform(9, 24)
                    if w > vi: continue
                    p_ = lambda w: (a[0]+np.cos(an_)*vl*w*.9, a[1]+np.sin(an_)*vl*w*.75+.030*r*w*w*.42); S_.append(_fita(np.array([p_(max(0, w-1.1)), p_(w-.5 if w > .5 else 0), p_(w)]), np.array([.3, .8, 1.])*max(1.1, r*.055)*(1-w/vi)**.5))
            if S_: m = t.mascara(S_); t.soma(m, hx('#ffd890'), 1.5, True); t.soma(cv2.GaussianBlur(m, (0, 0), 5), FOGO['fora'], .9)
            cola(t, d, .5, .3); banha(L[0], dict(meio=hx('#cfe6ff'), fora=hx('#8fc0ff')), 1.5*bl_, 1.1)
        elif k == 'jato': # língua de fogo que sai da palma e toca a emenda
            b = xy(L[1]); w_ = max(3., tam(e[3], d)); v = b-a; l = np.hypot(*v)+1; nn = np.array((-v[1], v[0]))/l; u = np.linspace(0, 1, 16); X = a+np.outer(u, v)+np.outer(np.sin(u*9-f*1.9)*l*.05*np.sin(u*3.14), nn)
            for m_, c_, i_ in ((1.5, FOGO['fora'], .8), (.95, FOGO['meio'], 1.1), (.45, FOGO['nucleo'], 1.5)): m = t.mascara([_fita(X, w_*m_*(1.1-.7*u)*(1+.18*np.sin(u*14-f*2.7)))]); t.soma(cv2.GaussianBlur(m, (0, 0), max(1., w_*.22)), c_, i_, m_ < .5)
            cola(t, min(d, L[1][2]), .5, .2)
        elif k == 'po': # baque: anel de pó e lascas
            r = tam(e[2], d); w_ = e[3]; q_ = 1-np.exp(-w_/7); g2 = rg(3, 9); m = np.zeros((H, W), np.float32)
            for i in range(26): h_ = i/26*6.283+g2.uniform(-.1, .1); c = a+np.array((np.cos(h_)*.55, np.sin(h_)))*r*(.80+.55*q_*g2.uniform(.2, 1.6))+(0, -w_*.4); z_ = np.zeros_like(m); cv2.circle(z_, I(c), int(r*(.05+.13*q_)*g2.uniform(.3, 1.3)*16), float(g2.uniform(.12, .42)*np.exp(-w_/9)), -1, cv2.LINE_AA, 4); m = 1-(1-m)*(1-z_)
            t.pinta(cv2.GaussianBlur(m, (0, 0), max(2, r*.035)), hx('#c9b49a')*.50); cacos(t, a, w_, 0, 26, r/210, cor=dict(nucleo=hx('#e8c89a'), meio=hx('#a87848'), fora=hx('#6a4630'), fim=hx('#2a1812')), r=r*.8); cola(t, d, .5, .3)
        elif k == 'agua': # pisão na poça: coroa de gotas que sobe e cai, e anéis no chão
            r = tam(e[2], d); w_ = e[3]; g2 = rg(5, 31); GO = []
            if w_ < 24:
                for i in range(90):
                    h_ = g2.uniform(0, 6.283); fo = g2.random()**2.2; vx, vy = np.cos(h_)*(.02+.11*g2.random())*r, -(.035+.20*fo)*r; w0 = w_-g2.uniform(0, 2.5); y0 = np.sin(h_)*.16*r; z_ = r*g2.uniform(.004, .021)*(1.3-fo)
                    if w0 < 0: continue
                    p_ = lambda w: np.array((a[0]+np.cos(h_)*.20*r+vx*w, a[1]+y0+vy*w+.0115*r*w*w))
                    if p_(w0)[1] > a[1]+y0+.05*r and w0 > 2: continue
                    p1 = p_(w0); v_ = p1-p_(max(0, w0-.9)); l_ = np.hypot(*v_)+1e-3; nn = np.array((-v_[1], v_[0]))/l_; GO.append([tuple(p1-v_*g2.uniform(.4, 1.1))]+[tuple(p1+nn*np.cos(q_)*z_+v_/l_*np.sin(q_)*z_) for q_ in np.linspace(3.14, 0, 7)])
                if GO: m = t.mascara(GO); t.pinta(m, hx('#9fbcd0'), .52); t.soma(m, hx('#ffd8a0'), .20)
            for w1 in (w_, w_-5, w_-11):
                if 0 <= w1 < 26: z_ = np.zeros((H, W), np.float32); cv2.ellipse(z_, (I2(a[0]), I2(a[1])), (I2(r*(.18+.045*w1)), I2(r*(.18+.045*w1)*.30)), 0, 0, 360, float((1-w1/26)**1.5), max(1, int(r*.010)), cv2.LINE_AA); t.soma(z_, hx('#bcd8ec'), .45)
            cola(t, d-.3, .3, .2)
        elif k == 'nuvem': # nuvem que o drone atravessa: azul em cima, brasa da cidade por baixo
            r = tam(e[2], d); vi = float(np.clip((d-3)/14, 0, 1)); qd = 8; h_, w_ = H//qd, W//qd; m = np.zeros((h_, w_), np.float32); lu = np.zeros((h_, w_), np.float32); g2 = rg(int(e[2]*10), 21)
            if vi > .01 and abs(a[0]-W/2) < W+r*1.6 and abs(a[1]-H/2) < H+r*1.6:
                for i in range(30): c = (a+np.array((g2.normal(0, .55), g2.normal(0, .20)))*r)/qd; z = r/qd*g2.uniform(.18, .42); dd = np.exp(-((np.arange(w_)[None]-c[0])**2+(np.arange(h_)[:, None]-c[1])**2)/(z*z)); m = 1-(1-m)*(1-dd*.42); lu += dd*np.clip(.5-(np.arange(h_)[:, None]-c[1])/(z*2), 0, 1)
                nz = cv2.resize(cv2.GaussianBlur(np.random.default_rng(int(e[2])).random((24, 14)).astype(np.float32), (0, 0), 1.1), (w_, h_), interpolation=cv2.INTER_CUBIC); m = np.clip(m*(.55+.9*nz), 0, 1)*e[3]*vi; lu = np.clip(lu/2.2, 0, 1)[..., None]; c = hx('#93b4dc')*lu+hx('#5a4a5c')*(1-lu); up = lambda x: cv2.resize(x.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); A = np.clip(up(m)*macio(np.clip((Z-d*.92)/(d*.16)+.5, 0, 1)), 0, 1)[..., None]; C_ = np.clip(up(c*np.ones((h_, w_, 1))), 0, 1)*.42; G.tinta[..., :3] = G.tinta[..., :3]*(1-A)+C_*A; G.tinta[..., 3:] = 1-(1-G.tinta[..., 3:])*(1-A)
        elif k == 'cogumelo': # nuvem da bomba no horizonte: caule, saia e chapéu que sobem devagar, brasa por dentro
            esc = tam(e[2], d); w_ = e[3]; vr_ = int(e[5]) if len(e) > 5 else 0; q_ = 1-np.exp(-w_/1.5)+.045*w_; fr_ = np.exp(-w_/2.6); qd = 2; h_, wd = H//qd, W//qd; yq, xq = np.mgrid[0:h_, 0:wd].astype(np.float32); g2 = rg(int(e[2]*7), 13); al = esc*(.10+(.90, 1.16, .66)[vr_]*q_); lc = esc*(.10+((.30, .21, .40) if len(e) > 5 else (.34,)*3)[vr_]*q_); C_ = np.zeros((h_, wd, 3), np.float32); A_ = np.zeros((h_, wd), np.float32); L_ = []
            for i in range(34): u = i/33; L_.append((0, a[0]+g2.normal(0, .035)*esc*(.4+u), a[1]-al*u*.92, esc*(.050+.055*(1-u)**2+.03*u)*(.55+.45*q_), .55*(1-u)))   # caule
            for i in range(22): h = g2.uniform(-1, 1); L_.append((1, a[0]+h*lc*.62, a[1]-al*.50+abs(h)*esc*.02, esc*.045*q_, .25))   # saia
            for i in range(20): h = g2.uniform(-1, 1); L_.append((2, a[0]+h*lc*1.25, a[1]-esc*.015, esc*g2.uniform(.03, .065)*(.4+.6*q_), .5))   # poeira do chão
            for i in range(64): h = g2.uniform(0, 6.283); z_ = g2.uniform(.2, 1)**.5; vr_ == 1 and i % 3 == 0 and L_.append((3, a[0]+np.cos(h)*lc*.72*z_, a[1]-al*.70+np.sin(h)*lc*.26*z_, lc*g2.uniform(.16, .28), .5+.4*np.sin(h))); L_.append((3, a[0]+np.cos(h)*lc*z_, a[1]-al*(.96)+np.sin(h)*lc*(.42, .58, .30)[vr_]*z_-lc*.16*(1-z_), lc*g2.uniform(.22, .40), .5+.5*np.sin(h)))   # chapéu: embaixo é mais quente
            for ca, x_, y_, r_, qt in sorted(L_, key=lambda v: (v[0] == 3, v[2])):
                x_, y_, r_ = x_/qd, y_/qd, max(1.2, r_/qd); X0_, X1_, Y0_, Y1_ = max(0, int(x_-r_-2)), min(wd, int(x_+r_+3)), max(0, int(y_-r_-2)), min(h_, int(y_+r_+3))
                if X1_ <= X0_ or Y1_ <= Y0_: continue
                sx, sy = (xq[Y0_:Y1_, X0_:X1_]-x_)/r_, (yq[Y0_:Y1_, X0_:X1_]-y_)/r_; rr = np.hypot(sx, sy); m = np.clip((1-rr)*r_*.5+.3, 0, 1); luz_ = np.clip(.5+sy*.55*(1 if ca == 3 else .3)+(qt-.5)*.7, 0, 1); qe = np.clip(fr_*1.25*(.45+.75*luz_)+.10*luz_, 0, 1)[..., None]; c = np.where(qe > .62, hx('#ffd27a')+(hx('#fff6dc')-hx('#ffd27a'))*(qe-.62)/.38, np.where(qe > .3, hx('#e8662a')+(hx('#ffd27a')-hx('#e8662a'))*(qe-.3)/.32, hx('#3a2230')+(hx('#e8662a')-hx('#3a2230'))*qe/.3)); c = c*(1-.35*np.clip((rr-.72)/.25, 0, 1)[..., None]); m3 = m[..., None]; C_[Y0_:Y1_, X0_:X1_] = C_[Y0_:Y1_, X0_:X1_]*(1-m3)+c*m3; A_[Y0_:Y1_, X0_:X1_] = 1-(1-A_[Y0_:Y1_, X0_:X1_])*(1-m)
            o_ = np.clip((Z-min(d, 400)*.97)/(400*.02), 0, 1)*np.clip((a[1]+2-yy)/3, 0, 1); U_ = lambda x: cv2.resize(x, (W, H), interpolation=cv2.INTER_LINEAR); A2 = (U_(A_)*o_*min(1, w_/.10))[..., None]; G.tinta[..., :3] = G.tinta[..., :3]*(1-A2)+U_(C_)*A2*(.80+.9*fr_); G.tinta[..., 3:] = 1-(1-G.tinta[..., 3:])*(1-A2); bl = np.exp(-w_/.35)*1.7+.55*fr_; dd = np.hypot((xx-a[0])*.8, yy-(a[1]-al*.55)); G.luz += ((np.exp(-(dd/(esc*.62))**2)*.8+np.exp(-dd/(esc*1.5))*.28)*bl*.62*np.clip((Z-300)/60, .025, 1))[..., None]*hx('#ffb060')
            an_ = 1-np.exp(-w_/.8); el_ = np.zeros((H, W), np.float32); cv2.ellipse(el_, (I2(a[0]), I2(a[1]-al*.62)), (I2(esc*(.25+.75*an_)), I2(esc*(.05+.13*an_))), 0, 0, 360, float(max(0, 1-w_/1.9))**1.5, max(1, int(esc*.012)), cv2.LINE_AA) if w_ < 1.9 else None; G.luz += (cv2.GaussianBlur(el_, (0, 0), 1.5)*.7*o_)[..., None]*hx('#ffe6c0')   # anel de vapor
            wr = np.exp(-((xx-a[0])/(esc*(.10+.16*(yy-a[1])/H)))**2)*(yy > a[1])*np.exp(-np.clip(yy-a[1], 0, 9e9)/(H*.34)); wr *= np.clip((Z-7)/10, 0, 1)*(.45+.55*np.sin(yy*.9+np.sin(xx*.09+f*.5)*2.6+f*.6)); G.luz += (np.clip(wr, 0, 1)*bl*.42)[..., None]*hx('#ffa850')   # rastro no mar
        elif k == 'rolo_vapor': # rolo de vapor pintado: gomos com luz em cima, some atrás do que está na frente
            r = tam(e[2], d)
            if r > 1.5 and -r*3 < a[0] < W+r*3 and -r*3 < a[1] < H+r*3:
                g2 = rg(int(e[4]), 77); X0_, X1_, Y0_, Y1_ = max(0, int(a[0]-r*2.4)), min(W, int(a[0]+r*2.4)), max(0, int(a[1]-r*2.4)), min(H, int(a[1]+r*2.4))
                if X1_ > X0_+2 and Y1_ > Y0_+2:
                    sx, sy = xx[Y0_:Y1_, X0_:X1_]-a[0], yy[Y0_:Y1_, X0_:X1_]-a[1]; al_ = np.zeros_like(sx); cl_ = np.zeros_like(sx)
                    for i in range(11): h = g2.uniform(0, 6.283); q0 = g2.uniform(.1, 1.)*r; px, py, pr = np.cos(h)*q0*1.1, np.sin(h)*q0*.72, r*g2.uniform(.50, .85)*(1-.3*q0/r); dd = np.hypot(sx-px, sy-py)/pr; m = np.clip((1-dd)*2.6, 0, 1); lu_ = np.clip(.62-.55*(sy-py)/pr+.25*(sx-px)/pr, 0, 1); cl_ = cl_*(1-m)+lu_*m; al_ = 1-(1-al_)*(1-m*.72)
                    al_ = al_*float(e[3])*macio(np.clip((Z[Y0_:Y1_, X0_:X1_]-d)/max(.4, d*.07)+.6, 0, 1)); c = hx('#b98a70')+(hx('#fff1dc')-hx('#b98a70'))*cl_[..., None]; m3 = al_[..., None]; G.tinta[Y0_:Y1_, X0_:X1_, :3] = G.tinta[Y0_:Y1_, X0_:X1_, :3]*(1-m3)+c*m3; G.tinta[Y0_:Y1_, X0_:X1_, 3:] = 1-(1-G.tinta[Y0_:Y1_, X0_:X1_, 3:])*(1-m3)
        elif k == 'olhos': # o que a pessoa está vendo aparece dentro do olho: cogumelos na linha do horizonte, ou a fresta do céu
            r = tam(e[2], d); o_ = np.clip((d+.04-Z)/.02, 0, 1)*0+1; mk = np.clip((1-np.hypot((xx-a[0])/r, (yy-a[1])/(r*1.12)))*r*.5, 0, 1)*(Z > d-.03)
            for dx, w_, qk in e[3]:
                if w_ > 90: m = np.exp(-((xx-a[0]-r*.08)/(r*max(.05, .34*qk)))**2)*(np.abs(yy-a[1]+r*.10) < r*.80)*min(1, qk*3); G.luz += (m*mk*.85)[..., None]*hx('#ffd89a'); continue
                b_ = (.45+.55*np.exp(-w_/.35))*min(1, w_/.06); cx_, cy_ = a[0]+dx*r*1.15, a[1]+r*.18; al_ = r*(.25+.75*(1-np.exp(-w_/.9)))*(.55+.45*qk); lc = al_*.42; cap = np.clip((1-np.hypot((xx-cx_)/lc, (yy-cy_+al_*.86)/(lc*.62)))*lc*.6, 0, 1); hs = np.clip((lc*.30-np.abs(xx-cx_))*.8+.5, 0, 1)*(yy < cy_)*(yy > cy_-al_*.8); m = np.maximum(cap, hs)*mk*b_; G.luz += m[..., None]*hx('#ff9a40')*.75; G.luz += (np.exp(-np.hypot(xx-cx_, yy-cy_+al_*.5)/(r*.55))*mk*np.exp(-w_/.16)*.55)[..., None]*hx('#ffd8a0')
            if any(w_ < 90 for _, w_, _ in e[3]): G.luz += (np.clip(1-np.abs(yy-a[1]-r*.18)/(r*.07), 0, 1)*mk*.22)[..., None]*hx('#ff9a50')
        elif k == 'cinza': # cinza que cai devagar e balança, em três distâncias
            for i in range(int(230*e[1])):
                pr = g.uniform(.25, 1.); vx, vy = g.uniform(-26, -8)*pr, g.uniform(34, 70)*pr; x_ = (g.uniform(0, W)+vx*e[2]+22*pr*np.sin(e[2]*g.uniform(.6, 1.6)+g.uniform(0, 6))) % (W+40)-20; y_ = (g.uniform(0, H)+vy*e[2]) % (H+40)-20; z_ = g.uniform(1.2, 3.0)*pr**1.6*1.5; an = e[2]*g.uniform(-2, 2)+i; Pp = [(x_+np.cos(an+q0)*z_*k0, y_+np.sin(an+q0)*z_*k0) for q0, k0 in ((0, 1.2), (1.4, .7), (2.9, 1.1), (4.5, .8))]; t.pinta(t.mascara([Pp]), hx('#efe6cc') if i % 3 else hx('#6a5a48'), .30+.45*pr) if i < 90 else cv2.fillPoly(im_c, [np.array(Pp, np.float32).astype(np.int32)], 1.)
            G.tinta[..., :3] = G.tinta[..., :3]*(1-t.tinta[..., 3:])+t.tinta[..., :3]; G.tinta[..., 3:] = 1-(1-G.tinta[..., 3:])*(1-t.tinta[..., 3:]); m = cv2.GaussianBlur(im_c, (0, 0), .8)[..., None]*.42; G.tinta[..., :3] = G.tinta[..., :3]*(1-m)+hx('#efe6cc')*m; G.tinta[..., 3:] = 1-(1-G.tinta[..., 3:])*(1-m)
        elif k == 'polen': # pólen e semente que boiam no sol: poucos perto e moles, muitos longe e miúdos
            for i in range(int(90*e[1])):
                pr = g.random()**2; vx, vy = g.uniform(8, 26)*(.4+pr), g.uniform(-9, 5)*(.4+pr); x_ = (g.uniform(0, 1.1)*W+vx*e[2]*W/720+W*.015*np.sin(e[2]*g.uniform(.5, 1.3)+i)) % (W*1.1)-W*.05; y_ = (g.uniform(0, 1.1)*H+vy*e[2]*W/720+W*.012*np.sin(e[2]*g.uniform(.6, 1.5)+i*2)) % (H*1.1)-H*.05; z_ = W/720*(1.1+4.6*pr**2); br_ = (.55+.45*np.sin(e[2]*g.uniform(1, 3)+i))*(.75-.45*pr); x0, x1, y0, y1 = int(max(0, x_-z_*3)), int(min(W, x_+z_*3+1)), int(max(0, y_-z_*3)), int(min(H, y_+z_*3+1))
                if x1 > x0 and y1 > y0: G.luz[y0:y1, x0:x1] += (np.clip(1.25-np.hypot(xx[y0:y1, x0:x1]-x_, yy[y0:y1, x0:x1]-y_)/z_, 0, 1)*br_)[..., None]*hx('#ffe9b0')
        elif k == 'facho': # holofote que varre o ar da cidade
            b = xy(L[1]); v = b-a; l = np.hypot(*v)+1; v = v/l; s = ((xx-a[0])*v[0]+(yy-a[1])*v[1])/l; w = np.abs(-(xx-a[0])*v[1]+(yy-a[1])*v[0]); m = np.clip(1-w/(4+np.clip(s, 0, 3)*l*.10), 0, 1)**1.2*(s > 0)*np.exp(-np.clip(s, 0, 9)*1.7)*np.clip((Z-d*.9)/(d*.25)+.5, 0, 1); G.luz += (m*.20)[..., None]*hx(e[3]); G.luz += (np.exp(-((xx-a[0])**2+(yy-a[1])**2)/60.)*.8)[..., None]*hx(e[3])
        elif k == 'ponto': # luz que anda na cidade
            r = max(1.3, tam(e[3], d)); c = hx(e[2]); t.soma(np.exp(-((xx-a[0])**2+(yy-a[1])**2)/r**2), c, 1.5, True); t.soma(np.exp(-((xx-a[0])**2+(yy-a[1])**2)/(r*4)**2), c, .35); 0 <= a[0] <= W and 0 <= a[1] <= H and d > .3 and cola(t, d, 1.5, 1.)
        elif k == 'riscos': riscos(G, (W*.5, H*.42), f, 40, e[1]*.55, hx('#ffe6c4'), .46)
        elif k in ('raio', 'arco', 'ima'):
            b = xy(L[1]); co = RAIO if k == 'raio' else ROXO
            if k == 'ima': [raio(t, a+g.normal(0, 14, 2), b+g.normal(0, 20, 2), f+i*7, 2.5, .6-.25*video, 3, .16, co, 1, i) for i in range(3-video)]
            else: raio(t, a, b, f, e[3], 1., 6, .15, co, 1, 1); raio(t, a, b, f+9, e[3]*.5, .8, 4, .24, co, 1, 2); faiscas_eletricas(t, a, max(12, tam(.16, d)), f, 7, 1., co, 3); estrela(t, b, 1, 0, max(30, tam(.35, L[1][2])), co); banha(L[0], co, .8); banha(L[1], co, .7)
            cola(t, min(d, L[1][2]), .5, .4)
        elif k == 'raio_mao': r = tam(e[2], d); esfera_energia(t, a, r*.4, f, RAIO, .8); faiscas_eletricas(t, a, r*1.7, f, 9, 1., RAIO, 3); [raio(t, a, a+np.array((np.cos(h), np.sin(h)))*r*g.uniform(1.4, 3.), f, 4, .9, 2, .2, RAIO, 1, i) for i, h in enumerate(g.uniform(0, 6.28, 4))]; cola(t, d, .15); banha(L[0], RAIO, .9, .9)
        elif k == 'vapor': # nuvem mole que sobe
            r = tam(e[2], d); m = np.zeros((H, W), np.float32); us = [(u, g.normal(0, .35)) for u in np.linspace(0, .95, 16)]; us = sorted((((u+f*.007*video) % 1., z_) for u, z_ in us), reverse=True) if video else us; d > .4 and r < H*2 and [cv2.circle(m, I(a+np.array((z_*r*(1+u), -u*r*1.9))), int(r*(.20+.34*u)*16), float(.42*(1-u)*min(1, u*7+(not video))), -1, cv2.LINE_AA, 4) for u, z_ in us]; m = cv2.GaussianBlur(m, (0, 0), r*.16); t.pinta(m*.55, hx('#e8c6a4')*.6); cola(t, d, .4, .8)
        elif k == 'sirene': # giroflex: dois fachos vermelhos
            co = VERM; r = max(8, tam(.5, d)); G.luz += (np.exp(-((xx-a[0])**2+(yy-a[1])**2)/(r*(1.7 if video else 3))**2)*(.75 if video else 1.1)*(np.clip((Z-d*.8)/(d*.1)+.5, .08, 1) if video else 1))[..., None]*co['meio']
            video and len(e) > 3 and banha(L[0], VERM, .55*(.5+.5*np.sin(e[3])), 2.2)
            for s_ in (-1, 1): fa_ = np.cos(e[3]+(3.14 if s_ < 0 else 0)) if video and len(e) > 3 else s_; an = -.35*np.sign(fa_)*(.4+.6*abs(fa_))+(0 if fa_ > 0 else 3.14); v = (np.cos(an), np.sin(an)); s = (xx-a[0])*v[0]+(yy-a[1])*v[1]; w = np.abs(-(xx-a[0])*v[1]+(yy-a[1])*v[0]); G.luz += (np.clip(1-w/(6+np.clip(s, 0, 9e9)*.20), 0, 1)*(s > 0)*np.exp(-np.clip(s, 0, 9e9)/(H*.30*max(.12, abs(fa_))))*.50)[..., None]*co['fora']
        elif k in ('laser', 'leitura'): # leque de leitura
            b = xy(L[1]); v = b-a; l = np.hypot(*v)+1; v = v/l; nn = np.array((-v[1], v[0])); ab = l*(.42 if k == 'laser' else .20); q0 = [a+nn*l*.06, b+nn*ab, b-nn*ab, a-nn*l*.06]; m = t.mascara([q0]); s = np.clip(((xx-a[0])*v[0]+(yy-a[1])*v[1])/l, 0, 1); t.soma(m*(1-s*.75 if k == 'laser' else 1-.3*s), VERM['fora'], .34); bd = [_l(q0[0], q0[1]), _l(q0[3], q0[2])]; t.soma(t.mascara([_fita(x, np.full(len(x), 3.)) for x in bd])*(1-s*.8), VERM['meio'], .8)
            if k == 'leitura': x = _l(q0[1], q0[2]); t.soma(t.mascara([_fita(x, np.full(len(x), 9.))]), VERM['nucleo'], 1.2, True); t.soma(cv2.GaussianBlur(t.mascara([_fita(x, np.full(len(x), 22.))]), (0, 0), 7), VERM['fora'], 1.); banha(L[1], VERM, 1.1, .6)
            estrela(t, a, 1, 0, max(26, tam(.30, d)), VERM, 8); cola(t, min(d, L[1][2]) if k == 'leitura' else d-.3, .3, .5); banha(L[0], VERM, .8, .9)
        elif k == 'some': [raio(t, a, a+np.array((-1.1, .1+.5*h))*H*.10*g.uniform(.6, 1.5), f, 3., .55, 2, .25, ROXO, 1, i) for i, h in enumerate(g.uniform(-1, 1, 4))]; brasas(t, a, f, f-16, 70, .9, 40, ROXO, 1.2, 1.3, 2); cola(t, d, .4)
        elif k == 'uniao': # fogo e raio trançados
            r = tam(e[2], d); topo = a+np.array((0, -r*2.9)); T = np.linspace(0, 1, 70)
            filme(t, 'tocha', f*1.3, a+(r*.10, r*.2), r/52, .10, 2.0); filme(t, 'labareda', 9+f*.6*video, a+(0, r*.2), r/70, 0, 2.2, FOGO, .8)
            for h in (0, 2.1, 4.2): X = np.stack([a[0]+np.sin(T*11+h-f*.42*video)*r*(.14+.42*T), a[1]-T*r*2.9], 1); [raio(t, X[i], X[i+10], f+i, 8*(1-.5*T[i]), 1., 2, .10, RAIO, 1, i+int(h)) for i in range(0, 60, 10)]
            for h in (1., 3.1, 5.2): X = np.stack([a[0]+np.sin(T*11+h-f*.42*video)*r*(.12+.36*T), a[1]-T*r*2.7], 1); t.soma(t.mascara([_fita(X, 12*(1-.7*T)*(.55+.45*np.cos(T*11+h-f*.42*video)))]), FOGO['meio'], .9)
            esfera_energia(t, a, r*.34, f, LUZ, 1.1); estrela(t, a, 1, 0, r*1.5, LUZ, 16); onda(t, a, 4+(f % 11)*video, 0, r*2.1, 14, LUZ, 1., 14); (jorro(t, a, f, 90, 1.2, 40, FOGO, 2., r/90, 4), jorro(t, a, f, 50, 1.1, 34, RAIO, 1.2, r/90, 5)) if video else (brasas(t, a, f, f-16, 110, 1.2, 40, FOGO, 2., r/90, 4), brasas(t, a, f, f-12, 60, 1.1, 34, RAIO, 1.2, r/90, 5)); cola(t, d, .35, .15); banha(L[0], FOGO, 1.3, 1.3); banha(L[0], RAIO, 1., 1.3)
        elif k == 'feixe':
            b = xy(L[1]); m_ = e[3]; feixe(t, a, b, f, m_, 1., dict(LUZ, fora=FOGO['fora'])); [raio(t, a, b, f+i*5, 9-2*i, 1., 9, .07+.03*i, RAIO, 1, i+40) for i in range(3)]; v = b-a; [filme(t, 'cometa', f*1.4+i*11, a+v*u, 1.1, np.arctan2(v[1], v[0]), 1.2, FOGO, .9) for i, u in enumerate((.25, .5, .78))]; estrela(t, a, 1, 0, 90, LUZ, 14); (jorro(t, a, f, 50, 1.2, 30, FOGO, .8, 1., 3) if video else brasas(t, a, f, f-14, 50, 1.2, 30, FOGO, .8, 1., 3)); G.tinta[...] = t.tinta; G.luz += t.luz; G.nitido += t.nitido; G.halo += t.halo
        elif k == 'rasgo': # o teto se abre: luz do dia entrando
            r = tam(e[2], d); V_ = []; nb = 34; an = np.arange(nb)/nb*6.283; ra = r*(.62+.55*np.where(np.arange(nb) % 2, g.uniform(.5, 1.2, nb), g.uniform(0, .3, nb))); pol = [(a[0]+np.cos(h)*z*.80, a[1]+np.sin(h)*z*1.15) for h, z in zip(an, ra)]
            m = t.mascara([pol]); G.tinta[..., :3] = G.tinta[..., :3]*(1-m[..., None])+hx('#c4e8ff')*m[..., None]*1.0; G.tinta[..., 3] = np.maximum(G.tinta[..., 3], m); m2 = cv2.GaussianBlur(m, (0, 0), r*.12); G.luz += m2[..., None]*AZUL['meio']*.7
            for h in g.uniform(0, 6.283, 26): z = g.uniform(.02, .07); D_ = r*g.uniform(2.4, 6.5); t.soma(t.mascara([[a, a+np.array((np.cos(h-z), np.sin(h-z)))*D_, a+np.array((np.cos(h+z), np.sin(h+z)))*D_]])*np.exp(-np.hypot(xx-a[0], yy-a[1])/(r*2.4)), AZUL['meio'], .42)
            w_ = e[3] if video else 9; r0 = tam(5., d); r_ = r if not video else r0; filme(t, 'estouro', min(w_, 30), a+(0, r_*.9), r_/70, .3, 1., FOGO, .9*(1-min(1, max(0, w_-16)/12))); onda(t, a, 5 if not video else w_*.55, 0, r_*3.2, 14, LUZ, 1., 22); brasas(t, a, w_ if video else f, 0 if video else f-18, 150, 1.4, 46, FOGO, -1., r_/60, 6); cacos(t, a, w_, 0, 40, r_/70, dict(nucleo=hx('#c89a6a'), meio=hx('#8a5a3a'), fora=hx('#5a3424'), fim=hx('#2a1812')), r*.5); G.tinta[..., :3] = G.tinta[..., :3]*(1-t.tinta[..., 3:])+t.tinta[..., :3]; G.tinta[..., 3:] = 1-(1-G.tinta[..., 3:])*(1-t.tinta[..., 3:]); G.luz += t.luz; G.nitido += t.nitido; G.halo += t.halo; lz += (np.exp(-np.hypot(xx-a[0], yy-a[1])/(H*.34))*.55)[..., None]*AZUL['meio'].astype(np.float32)
    if q.get('ceu'): # noite lá fora: estrelas, faixas de nuvem e o clarão da cidade no horizonte
        R_ = np.array(q['cam'])[:, :3]; K = ln*H; D = np.stack([(xx-W/2)/K, -(yy-H/2)/K, -np.ones_like(xx)], -1)@R_.astype(np.float32); D /= np.linalg.norm(D, axis=-1, keepdims=True); el = D[..., 2]; vt = 1. if D[..., 1].mean() > 0 else -1.; az = np.arctan2(D[..., 0]*vt, D[..., 1]*vt); m = (Z > 398).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 1.2)
        nz = _ruido(); am = lambda x, y: cv2.remap(nz, (x % 1*1024).astype(np.float32), (y % 1*1024).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); nv = np.clip((am(az*.35+f*.0004, el*1.7)*.62+am(az*1.1, el*4.6+.3)*.38-.47)*4.2, 0, 1); ho = np.exp(-np.clip(el+.10, 0, 9)/.16); ce_ = hx('#0f2346')*.55+(hx('#5a86c0')*.32-hx('#0f2346')*.3)*ho[..., None]+hx('#c8703c')*(.30*np.exp(-np.clip(el+.12, 0, 9)/.07)*np.exp(-(az/.5)**2))[..., None]; ce_ = ce_*(1-.75*nv[..., None])+(hx('#7f9cc8')*.30*(.5+.6*am(az*.35+.02, el*1.7+.03)[..., None]))*nv[..., None]
        es = (am(az*6.1, el*6.1) > .74)*np.clip(np.random.default_rng(4).random((H, W))-.9985, 0, 1)*0; im = im*(1-m[..., None])+(ce_+es[..., None])*m[..., None]
    if q.get('frestas'): # raios de sol descendo da abertura do teto: o claro do céu esticado para baixo
        c_ = np.clip(im.max(2)-.45, 0, 1)*(Z > 390); s4 = cv2.resize(c_.astype(np.float32), (W//4, H//4), interpolation=cv2.INTER_AREA); so = np.zeros_like(s4); hh, ww = s4.shape; cx, cy = ww*.5, -hh*.55
        for i in range(28): z = 1+.030*i; so += cv2.warpAffine(s4, np.array([[z, 0, cx*(1-z)], [0, z, cy*(1-z)]], np.float32), (ww, hh))*.93**i
        im = im+cv2.resize(cv2.GaussianBlur(so/9, (0, 0), 3), (W, H), interpolation=cv2.INTER_CUBIC)[..., None]*hx('#ffdf9c')*.42*q['frestas']*np.clip(Z/22, 0, 1)[..., None]
    if q.get('raios'): # sol de lado: feixes largos que descem da esquerda e só aparecem no ar entre as coisas
        an_ = .62; u_ = ((xx+W*.55)*np.cos(an_)-(yy+H*.10)*np.sin(an_)*.62)/W; am_ = np.interp(u_, np.linspace(-1.6, 2.2, 90), cv2.GaussianBlur(np.random.default_rng(21).random((90, 1)), (0, 0), 1.5)[:, 0]+.10*np.sin(np.arange(90)*.9+f*.01)); fx_ = np.clip((am_-.50)*4.2, 0, 1)*np.clip((Z-14)/160, 0, 1)*np.clip(1.15-yy/H*1.05, 0, 1)*np.clip(1.25-xx/W*.75, .2, 1); im = im+(cv2.GaussianBlur(fx_.astype(np.float32), (0, 0), 3*W/720)*.30*q['raios'])[..., None]*hx('#ffe6a8')
    im = im*(1+lz*2.2)+lz*.03; im = G.junta(im)
    if q.get('choque') is not None: # a onda de choque vem pelo mar: parede de pó branco e o que ela já passou
        zc = max(q['choque'], .3); hy = q.get('hor', .5)*H; nu_ = max(5, int(W/72)|1); Zs = cv2.morphologyEx(Z.astype(np.float32), cv2.MORPH_CLOSE, np.ones((nu_, nu_))); fio_ = cv2.GaussianBlur(cv2.dilate(((Zs-Z > 5) & (Z >= 8)).astype(np.float32), np.ones((3, 3))), (0, 0), .8); Zs = np.where(Z < 8, Z, Zs)   # fio fino some dentro do pó em vez de virar pontilhado
        z_ = np.where(Zs > 390, 1100., Zs).astype(np.float32); sky = np.clip((Zs-380)/15, 0, 1); nas_ = float(np.clip((1100-zc)/1100/.20, 0, 1))**.5 if zc > 700 else 1.; alto = ln*H*150/zc*nas_;  nz_ = _ruido(); am_ = lambda x, y: cv2.remap(nz_, (x % 1*1024).astype(np.float32), (y % 1*1024).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); ex = 300/max(alto, 90)**.5/20; bo_ = lambda x, y: 1-np.abs(2*np.clip((am_(x, y)-.5)*1.7+.5, 0, 1)-1); xw = xx/W; gomo = lambda x, y: np.abs(2*np.clip((am_(x, y)-.5)*1.5+.5, 0, 1)-1)**.75; crista = hy-alto*(.70+.30*am_(xw*.16+.1+f*.0006, xx*0+.31+f*.0016)+.17*gomo(xw*.42+f*.001, xx*0+.62+f*.003)+.07*gomo(xw*1.15, xx*0+.11+f*.006)); pare = np.clip((yy-crista)/(5+alto*.045), 0, 1); jn = np.clip((z_-zc)/(zc*.10+.4), 0, 1)*(1-sky)+sky*pare; jn = cv2.GaussianBlur(jn.astype(np.float32), (0, 0), 1.25*W/720); hz_ = [max(J.get(str(n-k), q).get('choque') or 999., .3) for k in range(7)]; some = lambda D: np.mean([np.clip((D-z0)/(z0*.10+.4), 0, 1) for z0 in hz_], 0).astype(np.float32); Zp = cv2.medianBlur(Zs.astype(np.float32), 5); jn = np.where(Zs < 60, cv2.GaussianBlur(some(np.where(Zp < 60, Zp, Zs)), (0, 0), 1.25*W/720), jn); jn = jn*(1-.55*fio_*(1-some(cv2.erode(Z.astype(np.float32), np.ones((5, 5))))))   # quem está perto é engolido em 7 quadros, não de uma vez
        ew = np.clip((yy-crista)/np.maximum(alto, 60), 0, 1); tx = np.clip(bo_(xw*.42+f*.0012, yy/H*.55+f*.004)*.55+bo_(xw*1.05-f*.002, yy/H*1.25+f*.007)*.30+bo_(xw*2.6, yy/H*3.1+f*.011)*.15, 0, 1); cp = (hx('#d8925a')+(hx('#ffeccc')-hx('#d8925a'))*np.clip(-.12+1.05*tx+.50*ew, 0, 1)[..., None]); im = im*(1-jn[..., None]*.93)+jn[..., None]*.93*cp; mar_ = np.clip((yy-hy)/3, 0, 1)*(1-sky)*(1-jn)*(Zs > 12)*np.exp(-np.maximum(yy-hy, 0)/(18+alto*.62))*nas_; lu_ = im.mean(2, keepdims=True); im = im+mar_[..., None]*(.10+2.6*lu_)*hx('#ffc888')*min(1.6, .55+300/max(zc, 200)); im = im+(np.exp(-((z_-zc)/(zc*.07+.3))**2)*(1-sky)*(yy > hy+2)*.8*min(1, zc/14))[..., None]*hx('#fff2da')
    if video: QT = [(e[1][0]*H, e[1][1]*H, max(6., tam(e[2], e[1][2]))) for e in q['e'] if e[0] == 'fogo']; im = calor(im.astype(np.float32), QT, f, W, H) if QT else im
    if q.get('chapa') is not None or (n == 16 and not video): # a chapa fecha: sobra uma fresta, com a solda brilhando na beira
        fx = (q['chapa']-.5) if video else 0.; x0 = np.array(((W*(.475+fx), -20), (W*(.555+fx), H+20))); an = lambda y: x0[0][0]+(x0[1][0]-x0[0][0])*(y/H)+7*np.sin(y*.05)+4*np.sin(y*.13); m = np.clip((an(yy)-xx)/2+.5, 0, 1); tx = cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'texturas', 'pintadas', 'metal_pintado', 'PaintedMetal004.jpg')); tx = cv2.resize(tx, (H, H), interpolation=cv2.INTER_AREA)[:, H-W:][..., ::-1].astype(np.float32)/255; tx = tx.max(2, keepdims=True); tx = (tx/tx.mean())**1.6; ox = cv2.GaussianBlur(np.random.default_rng(3).random((40, 24)).astype(np.float32), (0, 0), 2.2); ox = cv2.resize((ox-ox.min())/(ox.max()-ox.min()), (W, H), interpolation=cv2.INTER_CUBIC)[..., None]; ox = np.clip((ox-.5)*5+.3*(1-tx), 0, 1); tx = tx*(np.array((.060, .066, .078), np.float32)*(1-ox)+np.array((.115, .046, .020), np.float32)*ox); rb = np.zeros((H, W), np.float32); [(cv2.circle(rb, (int(an(y_)-46), y_), 11, 1., -1, cv2.LINE_AA)) for y_ in range(60, H, 118)]; rs = cv2.GaussianBlur(np.roll(rb, (5, 4), (0, 1)), (0, 0), 4); tx = tx*(1-.6*rs[..., None]*(1-rb[..., None]))*(1+.9*rb[..., None]); pe = np.clip(1-(an(yy)-xx)/9, 0, 1)*m; som = np.exp(-np.clip(xx-an(yy), 0, None)/26)*(1-m); im = im*(1-.72*som[..., None]); luz_ = .55+1.9*np.exp(-np.hypot(xx-an(H*.62), yy-H*.62)/190); im = im*(1-m[..., None])+(tx*luz_[..., None]*(1+1.4*pe[..., None]))*m[..., None]; ds = np.abs(an(yy)-xx); q_ = np.clip((yy/H-.62)*6+.5, 0, 1); im += (np.exp(-ds/5)*q_*1.6)[..., None]*np.array((1., .75, .35), np.float32)+(np.exp(-ds/40)*q_*.28)[..., None]*np.array((1., .42, .12), np.float32); t = Tela(W, H); c = (an(H*.62), H*.62); brasas(t, c, f, f-10, 90, 1.3, 26, FOGO, .4, 1.5, 1); estrela(t, c, 1, 0, 170, LUZ, 14); im = t.junta(im)
    if 'impacto' in q and ID_ is not None: # quadros de impacto (E1): fundo vinho, invertido, meio a meio
        fg = cv2.GaussianBlur(cv2.resize((np.asarray(ID_, np.float32) > .5).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR), (0, 0), 1.2); al = next((e for e in q['e'] if e[0] in ('feixe', 'arco')), None); c = xy(al[1]) if al else (W/2, H*.4); im = impacto(np.clip(im, 0, 1.5), np.clip(fg*1.6-.3, 0, 1), c, int(q['impacto'])).astype(np.float32)
    if q.get('clarao'): k_ = float(q['clarao']); im = im*(1-k_)+np.array((1., .97, .90), np.float32)*1.6*k_
    im = np.clip(im, 0, 4); im = np.where(im > .70, .70+.30*(1-np.exp(-(im-.70)/.42)), im); im = np.clip(im, 0, 1)**(1/2.2); br = np.clip(im-.82, 0, 1); im = im+cv2.GaussianBlur(br, (0, 0), 12)*.30; canto = 1-.34*np.clip(np.hypot((xx/W-.5)*1.15, (yy/H-.5)*1.05)-.38, 0, 1)[..., None]*1.5; canto = canto+(1-canto)*float(q.get('clarao') or 0); im = im*canto; l = im.mean(2, keepdims=True); im = np.clip(l+(im-l)*1.12, 0, 1); im = im+(im*im*(3-2*im)-im)*.30
    if video: im = lente(im.astype(np.float32), n, W, H)
    cv2.imwrite(f'{S}/{n:03d}.jpg' if video else f'{S}/{n:02d}.jpg', (np.clip(im, 0, 1)*255).astype('uint8')[..., ::-1], [1, 94]); return n
def _l(a, b, n=20): return np.array(a)+np.linspace(0, 1, n)[:, None]*(np.array(b)-np.array(a))
if __name__ == '__main__':
    N = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else sorted(int(k) for k in J); N = [n for n in N if str(n) in J and os.path.exists(ARQ(n) if 'cena' in J[str(n)] else f'{P}/{n:02d}.exr')]
    with Pool(int(os.environ.get('NUCLEOS', 3))) as p: print('prontos', list(p.imap_unordered(um, N, 1)))
