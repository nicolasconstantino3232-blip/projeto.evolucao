"""ACABAMENTO da cena de prova em 2K. python3 prova_fim.py <pasta exr> <pasta jpg> [cena:quadro,...]
EXR linear → desfoque de movimento pelo caminho real de cada ponto (só onde o caminho é confiável) → brilho da luz → cor de filme neutra → nitidez → 1440x2560 → relógio e legenda. Nada de pincelada por cima: o desenho já vem da textura."""
import sys, os, math, numpy as np, cv2, OpenEXR; from multiprocessing import Pool
W, H = 1440, 2560; ORDEM = (('zero', 114), ('patada', 72), ('sabao', 76), ('saida', 70)); EXPO = dict(zero=1.75, patada=2.05, sabao=1.75, saida=1.95); G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); lim = lambda x: min(1., max(0., x))
sua = lambda u: (lambda u: u*u*(3-2*u))(lim(u))
def le(D, n, i):
    f = f'{D}/{n}_{i:03d}.exr'
    if not 0 <= i < dict(ORDEM)[n] or not os.path.exists(f): return None
    return np.maximum(np.nan_to_num(np.array(OpenEXR.File(f).channels()['RGB'].pixels).astype(np.float32)), 0)
def cinza(a): x = np.clip(a*2, 0, None); x = (x/(1+x))**(1/2.2); return (cv2.cvtColor(x, cv2.COLOR_RGB2GRAY)*255).astype(np.uint8)
def fluxo(a, b): d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); return d.calc(a, b, None)
def firme_(f, v): h, w = f.shape[:2]; Y, X = np.mgrid[0:h, 0:w].astype(np.float32); return f+cv2.remap(v, X+f[..., 0], Y+f[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def borra(a, ant, dep, obt=.46, n=11, maxpx=70.):
    """obturador de quase meia volta: cada ponto borra na direção em que andou. Onde ida e volta não batem (coisa que surgiu, faísca), usa o caminho da vizinhança com menos força"""
    if ant is None and dep is None: return a
    h, w = a.shape[:2]; k = 2; p = lambda x: cinza(cv2.resize(x, (w//k, h//k), interpolation=cv2.INTER_AREA)); g = p(a); F = np.zeros((h//k, w//k, 2), np.float32); P = np.zeros((h//k, w//k), np.float32)
    for o, s in ((dep, 1), (ant, -1)):
        if o is None: continue
        q = p(o); f = fluxo(g, q); er = np.linalg.norm(firme_(f, fluxo(q, g)), axis=-1); c = np.exp(-(er/(1.2+.10*np.linalg.norm(f, axis=-1)))**2); F += f*s*c[..., None]; P += c
    F = F/np.maximum(P, .25)[..., None]; r = G(F*P[..., None], 7)/np.maximum(G(P, 7), .15)[..., None]; c = np.clip(P, 0, 1)[..., None]; F = (F*c+r*(1-c)*.7)*k*obt; m = np.linalg.norm(F, axis=-1, keepdims=True); F = F*np.minimum(1, maxpx/np.maximum(m, 1e-3)); F = cv2.resize(G(F, 2.), (w, h), interpolation=cv2.INTER_LINEAR)
    if np.abs(F).max() < .6: return a
    n = int(np.clip(math.ceil(float(np.percentile(np.linalg.norm(F, axis=-1), 99.8))/1.3), n, 55))   # um passo a cada 1,3 ponto: com passos largos o risco vira pente listrado
    Y, X = np.mgrid[0:h, 0:w].astype(np.float32); o = np.zeros_like(a); T = lambda x: x/(1+x*.25); I = lambda x: x/(1-x*.25)   # média com o brilho domado: faísca vira risco, não bola
    b = T(a)
    for s in np.linspace(-.5, .5, n, dtype=np.float32): o += cv2.remap(b, X+F[..., 0]*s, Y+F[..., 1]*s, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return I(np.minimum(o/n, 3.9))
def filme(a, expo, sem):
    """brilho em 4 tamanhos + curva de filme (sombra com corpo, luz que dobra devagar) + cor neutra"""
    h, w = a.shape[:2]; a = a*expo; y = a.max(-1, keepdims=True); b = a*np.clip((y-.95)/(y+1e-4), 0, 1); b = b*np.minimum(1, 14/np.maximum(y, 1e-3)); p = cv2.resize(b, (w//3, h//3), interpolation=cv2.INTER_AREA); s = sum(k*G(p, r) for k, r in ((.40, 1.8), (.30, 6.), (.19, 17.), (.11, 46.))); a = a+cv2.resize(s, (w, h), interpolation=cv2.INTER_LINEAR)*.30
    M = np.array(((.90, .08, .02), (.05, .92, .03), (.02, .10, .88)), np.float32); a = a@M.T; x = (a*(2.51*a+.03))/(a*(2.43*a+.59)+.14); L = x@np.array((.25, .64, .11), np.float32); x = L[..., None]+(x-L[..., None])*1.10; x = np.clip(x, 0, 1)**(1/2.2); d = np.clip(1-x.max(-1, keepdims=True)/.30, 0, 1)**2; return np.clip(x+d*np.array((.004, .008, .016), np.float32), 0, 1).astype(np.float32)   # sombra puxa um fio para o azul, nunca para o roxo
def amplia(x): # 900 → 1440 com o detalhe do material de volta, sem halo e sem degrau
    x = cv2.resize(x, (W, H), interpolation=cv2.INTER_LANCZOS4); y = cv2.cvtColor(np.clip(x, 0, 1), cv2.COLOR_RGB2GRAY); d = (y-G(y, 1.5))*.75+(y-G(y, 5))*.16; lo, hi = cv2.erode(y, np.ones((5, 5))), cv2.dilate(y, np.ones((5, 5))); n = np.clip(y+d, lo-.02, hi+.02); return np.clip(x*((n+.02)/(y+.02))[..., None], 0, 1)
def lente(x, sem):
    Y, X = np.ogrid[-1:1:H*1j, -1:1:W*1j]; x = x*(1-.17*np.clip(X*X*.7+Y*Y*.7-.30, 0, 1))[..., None]; g = np.random.default_rng(sem).normal(0, 1, (H//2, W//2)).astype(np.float32); L = x.mean(-1, keepdims=True); return x+cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]*.012*(1-L)*(.35+L)
def telas(C, n, t, MT):
    if n == 'zero' and t < 2.30: # 1 segundo de verdade por algarismo
        s = 2 if t < .30 else 1 if t < 1.30 else 0; z = lim((t-1.30)/.12) if s == 0 else 0; q = 1+.10*math.exp(-abs(t-(1.30 if s == 0 else .30 if s == 1 else 0))*14)*(t > .05); MT.relogio(C, s, 1-sua((t-1.95)/.30), tam=190*q, alerta=s == 0, rotulo='')
    LEG = dict(zero=((3.04, 3.80, '…Oi.', False),), saida=((1.52, 2.35, 'Sabão.', True),))
    for a, b, tx, am in LEG.get(n, ()):
        if a <= t < b: u = lim((t-a+.02)/.11); C.texto(W/2, 2010+(1-u)**2*26, tx, 118*(1+.05*math.sin(math.pi*u)), MT.AMB if am else (255, 255, 255), u, 'mm', 'Black', 14)
def um(a):
    D, S, n, i, k = a; cv2.setNumThreads(1); f = le(D, n, i)
    if f is None: return None
    sys.argv = ['monta.py']; import monta as MT
    x = borra(f, le(D, n, i-1), le(D, n, i+1)); t = i/30; ex = EXPO[n]*(1+.35*sua((t-1.3)/.6) if n == 'zero' else 1); x = filme(x, ex, k); x = lente(amplia(x), k); C = MT.Camada(); telas(C, n, t, MT); x = x if C.nada else C.junta(x.astype(np.float32)); cv2.imwrite(f'{S}/{k:05d}.jpg', (np.clip(x, 0, 1)[..., ::-1]*255+.5).astype(np.uint8), [1, 96]); return k
if __name__ == '__main__':
    D, S = sys.argv[1:3]; os.makedirs(S, exist_ok=True); so = {tuple(q.split(':')) for q in sys.argv[3].split(',')} if len(sys.argv) > 3 else None; L = []; k = 0
    for n, q in ORDEM: L += [(D, S, n, i, k+i) for i in range(q)]; k += q
    L = [a for a in L if so is None or (a[2], str(a[3])) in so]
    with Pool(int(os.environ.get('NP', '4'))) as p: r = [x for x in p.imap_unordered(um, L, 2) if x is not None]
    print('prontos', len(r), 'de', len(L))
