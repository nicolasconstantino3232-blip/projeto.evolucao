"""MONTAGEM DA PARTE 3 (35,3 s): python3 parte3.py compoe|acaba <pasta> <corte> [i0 i1 passo] · python3 parte3.py lista <pasta>. Cortes 'oleo' e 'tampa' são 2D (oleo2d.py); o resto vem dos passes de parte3_planos.py."""
import sys, os, json, math, time, numpy as np, cv2; from multiprocessing import Pool
import abre_monta as A, dublagem as DB, oleo2d as O2; from abre_monta import nuvem, PO, CINZA, grito, pop, etiqueta, brilho, sua, deriva, pancada, W, H
from tela import Tela
CORTES = [('sopro', 'sopro', 0, 154), ('guarda', 'guarda', 0, 158), ('aguanao', 'aguanao', 0, 80), ('oleo', None, 0, 151), ('bola', 'bola', 0, 90), ('tampa', None, 0, 159), ('ideia', 'ideia', 0, 114), ('arranca', 'arranca', 0, 40), ('enfia', 'enfia', 0, 112)]
INI = {}; _t = 0
for c, _, a, b in CORTES: INI[c] = _t-a; _t += b-a
TOTAL = _t; seg = lambda c, f: (INI[c]+f)/30; A.CORTES, A.INI, A.TOTAL, A.IMP = CORTES, INI, TOTAL, {'enfia': (45,)}
VOZES, FALA, FIM_ = DB.monta(DB.PARTE3); A.LEG = [(p[0][1]-.05, b, p) for p, b in zip(FALA, FIM_)]
IDT = O2.Cam(O2.X0, O2.Y0, 1.)   # câmera neutra: desenha as chamas do 2D direto na tela
AGUA = ('#1d4f9a', '#66c4f2', '#dff6ff'); FOGO = (-2.40, -3.05, 0.)
def fogo_(T, X, Y, alt, w, f, i=0): O2.chama_viva(T, IDT, X, Y, w, f, alt/(w*2.0), 0., False, i*2.3, .30)   # chama de desenho, com o mesmo traço da gente
def bolha3(T, C, f, t0, xyz, n, semente, k=1., dur=46, forca=1.):
    """bolhas de sabão que escapam: saem empurradas, freiam e sobem balançando"""
    t = f-t0; g = np.random.default_rng(semente)
    if not 0 <= t < dur: return
    for i in range(n):
        v = g.normal(0, 1, 3)*np.array([.9, .7, .5])*forca; d = 1-math.exp(-t/7); r = g.uniform(.018, .065)*k; X, Y, M = C.m(f, (xyz[0]+v[0]*d*.6+.03*math.sin(t*.2+i), xyz[1]+v[1]*d*.6, max(.05, xyz[2]+v[2]*d*.5+.012*t))); vive = g.uniform(.5, 1.)*dur
        if M > 0 and t < vive: T.bolha(X, Y, M*r*min(1, (t+1)/5), f+i*7, .95)
        elif M > 0 and t < vive+3 and X > 0 and Y > 0: T.estrela(X, Y, M*r*1.2, 0, 6, '#ffffff', '#cfe6ff')
def poca_fogo(T, C, f, xyz, k=1., a0=0, n=5):
    """gordura que queima no chão: mancha escura, brilho e línguas desiguais"""
    X, Y, M = C.m(f, xyz)
    if M <= 0 or k < .03: return
    T.bola(X, Y, M*.10*k+4, '#3a1420', .85, rx=M*.46*k+8); T.bola(X, Y, M*.085*k, '#ffb02e', .95, rx=M*.42*k); T.claro(X, Y-M*.2*k, M*1.0*k, '#ff8a2a', .42)
    for i in sorted(range(n), key=lambda i: -abs(i-(n-1)/2)): u = (i-(n-1)/2)/max(1, (n-1)/2); fogo_(T, X+u*M*.27*k, Y+M*.03*k*(1-u*u), M*k*(.66-.30*abs(u))*(1+.12*math.sin(f*.5+i*2)), M*k*.13, f, a0+i)
def pingo_fogo(T, C, f, t0, a, vel, semente, fica=60, k=1.):
    """pingo de gordura em chamas: sai do sopro, cai em arco e continua queimando no chão"""
    t = (f-t0)/30
    if t < 0: return
    a, vel = np.array(a, float), np.array(vel, float); tc = (vel[2]+math.sqrt(max(0, vel[2]**2+2*5.2*(a[2]-.02))))/5.2; P = lambda t: a+vel*t-np.array([0, 0, 2.6*t*t])
    if t < tc: X, Y, M = C.m(f, P(t)); x0, y0, _ = C.m(f, P(max(0, t-.09))); M > 0 and O2.gota_acesa(T, IDT, X, Y, M*.030*k, X-x0, Y-y0, f, semente)
    else:
        p = P(tc); q = f-t0-tc*30; p[2] = 0; X, Y, M = C.m(f, p); vive = min(1, q/4)*min(1, max(0, fica-q)/10); q < 8 and T.faiscas(X, Y, q/30, 8, .4, semente); vive > .05 and poca_fogo(T, C, f, p, .36*k*vive, semente, 3)
def tr_sopro(T, f, C): # atrás da Nina: recortada pela silhueta dela (palco xfrente)
    a, z = 38, 136
    if a <= f <= z+10: # a labareda passa por cima dela e da lente
        b = np.array(C.J[f]['p']['boca']); ni = np.array(C.J[f]['p']['nina']); M4 = np.array(C.J[f]['M'])[:3, 3]; d = M4-b; d[2] = 0; L = np.linalg.norm(d); d /= L; e = b+d*(L*.74); e[2] = max(ni[2]+1.05, M4[2]+1.05); X0, Y0, m0 = C.m(f, b-d*.10+[0, 0, .05]); X1, Y1, m1 = C.m(f, e); v = np.array([X1-X0, Y1-Y0]); v /= max(1, np.hypot(*v)); P1 = np.array([X0, Y0])+v*max(1700, np.hypot(X1-X0, Y1-Y0)); av = sua((f-a)/7)*1.12; fi = 1-1.15*sua((f-z)/9); T.jato((X0, Y0), tuple(P1), m0*.13, 620, f*.72, av, fi); T.claro(X0, Y0, m0*.8, '#ffd890', .5*min(1, (f-a)/4)*max(0, fi))
        f < a+10 and T.velocidade(f, X0, Y0, 40, .45*(1-(f-a)/10), '#fff2e0', 560)
def ef_sopro(T, f, C):
    a, z = 38, 136
    if 6 <= f < a+3: # puxa o ar
        X, Y, M = C.p(f, 'boca'); u = sua((f-6)/26); T.claro(X, Y, M*.8, '#ff7a20', .7*u); g = np.random.default_rng(5)
        for i in range(56): t0 = g.uniform(3, 32); dur = g.uniform(7, 13); k = (f-t0)/dur; an = g.uniform(0, 6.283); D = M*g.uniform(.9, 2.4); at = lambda e: (X+math.cos(an)*D*(1-e), Y+math.sin(an)*D*(1-e)*.8); 0 < k < 1 and T.risco(at(max(0, k*k-.10)), at(k*k), g.uniform(8, 18), ('#ffd257', '#ff8a2a', '#ffffff')[i % 3], min(1, 3*k))
    if a <= f <= z+10: T.brasas(f, 40, 4, a=.9*min(1, (f-a)/6)*max(0, min(1, 2-2.3*sua((f-z)/9))))
    g = np.random.default_rng(17); px = C.J[0]['p']['pe']
    for i in range(11): t0 = 48+i*7.5; pingo_fogo(T, C, f, t0, (px[0]+(1 if i % 2 else -1)*g.uniform(.55, 1.5), px[1]+g.uniform(.2, 1.4), 2.35), (g.uniform(-.1, .1), g.uniform(-.7, -.2), 0), 30+i, 66)
    pingo_fogo(T, C, f, 72, (px[0]-.62, px[1]+.15, 2.4), (-.05, -.75, 0), 91, 200, 1.5)   # o que ela olha
def ef_guarda(T, f, C):
    poca_fogo(T, C, f, FOGO, 1.); T.brasas(f, 10, 6, a=.6)
    t = f-9; 0 <= t < 14 and (lambda p: nuvem(T, p[0], p[1], t/30, p[2]*.10, 5, PO, .5, .9, 8))(C.p(f, 'muro'))
    if 124 <= f < 142: X, Y, M = C.p(f, 'balde'); [T.risco((X+s*M*.20, Y-M*.02), (X+s*M*(.27+.03*(f % 3)), Y-M*.07), 10, '#dff6ff', .8) for s in (-1, 1)]
    if f >= 141: # a água sai do balde
        t = f-141; p0 = np.array(C.J[141]['p']['balde']); al = np.array([FOGO[0], FOGO[1], 1.0]); lamina(T, C, f, p0, al, t/34., 0)
def lamina(T, C, f, a, b, u, semente, tam=1.):
    """a água arremessada: língua grossa com gotas na frente e atrás, em arco"""
    a, b = np.array(a, float), np.array(b, float); at = lambda k: a+(b-a)*k+np.array([0, 0, .50*math.sin(min(1, max(0, k))*math.pi)]); K = np.linspace(max(0, u-.42), u, 22); P = np.array([C.m(f, at(k)) for k in K]); e = np.linspace(0, 1, 22); w = P[:, 2]*.13*tam*(e**.45)*(1.03-e**7)*(1+.14*np.sin(e*9-f*.5+semente)); d = np.gradient(P[:, :2], axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-3); n = np.stack([-d[:, 1], d[:, 0]], 1)
    for ex, cor in ((10, AGUA[0]), (0, AGUA[1])): T.poli(np.concatenate([P[:, :2]+n*(w+ex)[:, None], (P[:, :2]-n*(w+ex)[:, None])[::-1]]), cor)
    T.poli(np.concatenate([P[6:, :2]+n[6:]*(w*.55)[6:, None], (P[6:, :2]+n[6:]*(w*.20)[6:, None])[::-1]]), AGUA[2], .9); g = np.random.default_rng(semente+3)
    for i in range(16): k = u+g.uniform(-.5, .16); r = g.uniform(.012, .04)*tam; k > 0 and (lambda q: q[2] > 0 and (T.bola(q[0], q[1], q[2]*r+6, AGUA[0]), T.bola(q[0], q[1], q[2]*r, AGUA[1]), T.bola(q[0]-q[2]*r*.3, q[1]-q[2]*r*.35, q[2]*r*.3, AGUA[2])))(C.m(f, at(k)+g.normal(0, .10, 3)*tam))
def ef_aguanao(T, f, C):
    """câmera lenta: a água entra por cima da lente e quase para antes de tocar no fogo"""
    X, Y, M = C.m(f, FOGO); fx, fy = min(W-300, max(260, X)), min(H-170, max(H*.86, Y)); k = 1.
    for i, u in enumerate((-.9, .9, -.45, .45, 0)): O2.chama_viva(T, IDT, fx+u*300, fy+150, 190-60*abs(u), f*.45, 1.15-.25*abs(u), 0., False, i*2.1)
    T.claro(fx, fy-120, 700, '#ff8a2a', .35); u = 1-math.exp(-f/26.); cx, cy = fx-150+110*u, -360+(fy-760+360)*u; g = np.random.default_rng(2); di = np.array([.16, .987]); no = np.array([-di[1], di[0]])
    q = np.linspace(0, 1, 40); L = 900-240*u; ce = np.array([cx, cy])-di*L*(1-q)[:, None]+no*(46*np.sin(q*7-f*.10))[:, None]; w = 140*(q**.5)*(1.02-q**9)*(1+.12*np.sin(q*11+f*.13))
    for ex, cor in ((15, AGUA[0]), (0, AGUA[1])): T.poli(np.concatenate([ce+no*(w+ex)[:, None], (ce-no*(w+ex)[:, None])[::-1]]), cor)
    T.poli(np.concatenate([ce[8:]+no*(w*.62)[8:, None], (ce[8:]+no*(w*.30)[8:, None])[::-1]]), AGUA[2], .9); T.poli(np.concatenate([ce[16:36]-no*(w*.30)[16:36, None], (ce[16:36]-no*(w*.42)[16:36, None])[::-1]]), '#a8e2fb', .9)
    for i in range(22): s = g.uniform(-.7, .42); p = np.array([cx, cy])+di*L*s*(.7+.3*u)+no*g.normal(0, 150)*(.5+.6*u); r = g.uniform(16, 52); T.bola(*p, r+9, AGUA[0]); T.bola(*p, r, AGUA[1]); T.bola(p[0]-r*.3, p[1]-r*.35, r*.3, AGUA[2])
def ef_bola(T, f, C):
    poca_fogo(T, C, f, FOGO, 1.25, 3, 6); O2.parede_fogo(T, f+151, 1.25*max(0, 1-f/15.)**.8); X, Y, M = C.p(f, 'guarda')
    for i in range(16): # a fumaça abre
        g = np.random.default_rng(i); t0 = 3+g.uniform(0, 9); t = f-t0; x, y = g.uniform(0, W), g.uniform(H*.05, H*.95); l = 1 if x > X else -1; 0 <= t < 30 and nuvem(T, x+l*t*13, y-t*9, t/30, 300, 60+i, CINZA, 1.0, .5, 10)
    f < 40 and T.brasas(f, 50, 9, a=1-f/40)
    for q in range(18, 90, 7): t = f-q; 0 <= t < 26 and (lambda p: nuvem(T, p[0]+p[2]*(.10*math.sin(q)), p[1]-p[2]*(.42+.022*t), t/30, p[2]*.13, q, CINZA, .87, .45, 7))(C.p(f, 'guarda'))   # chapéu fumegando
    t = f-57; 0 <= t < 16 and nuvem(T, X-M*.02, Y+M*.06-t*2, t/30, M*.09, 7, CINZA, .55, .8, 6)
def ef_ideia(T, f, C):
    X, Y, M = C.p(f, 'balde'); [bolha3(T, C, f, q, C.J[q]['p']['balde'], 2, q, .8, 40, .5) for q in range(4, 110, 13)]
    for i, (t0, dx, dy) in enumerate(((36, -.09, -.05), (44, .08, -.10), (52, .0, .02))): t = f-t0; 0 <= t < 14 and brilho(T, X+M*dx, Y+M*dy, M*.10*math.sin(math.pi*(t+1)/15))
    t = f-72; X, Y, M = C.p(f, 'nina'); 0 <= t < 12 and brilho(T, X+M*.15, Y+M*.03, M*.12*math.sin(math.pi*(t+1)/13))
def ef_arranca(T, f, C):
    X, Y, M = C.p(f, 'nina'); T.velocidade(f, X, Y, 40, .42, '#f2f4ff', 660); [bolha3(T, C, f, q, C.J[q]['p']['balde'], 2, q, 1., 26, .5) for q in range(0, 40, 3)]; deriva(T, C, f, 0, 39, 5, .10, 'pe')
    if f > 26: X, Y, M = C.p(f, 'boca'); T.claro(X, Y, M*.7, '#ff7a22', .5*sua((f-26)/8))
def ef_enfia(T, f, C):
    t0 = 45; f < 28 and deriva(T, C, f, 0, 26, 2, .12, 'bumbum'); f < 16 and T.velocidade(f, *C.p(f, 'nina')[:2], 26, .30, '#f2f4ff', 800)
    [bolha3(T, C, f, q, C.J[q]['p']['balde'], 2, q, 1., 26, .6) for q in range(0, 44, 4)]; t = f-t0
    if t >= 0:
        X, Y, M = C.p(f, 'golpe', t0); 0 < t < 12 and pancada(T, C, f, t, t0, .8, '#e8f4ff'); [bolha3(T, C, f, q, C.J[q]['p']['balde'], 9 if q < 52 else 3, q, 1.5, 50, 1.6 if q < 52 else .9) for q in range(t0+1, 111, 5 if t < 12 else 7)]
        for i in range(26): # nacos de espuma que voam da boca
            g = np.random.default_rng(i); v = g.normal(0, 1, 3)*np.array([1.3, 1.0, 1.0])+[0, -.9, 1.1]; q = (t-1)/30; p = np.array(C.J[t0]['p']['balde'])+v*q-np.array([0, 0, 2.8*q*q]); a = C.m(f, p); 0 < q < .9 and p[2] > .03 and a[2] > 0 and T.espuma(a[0], a[1], a[2]*g.uniform(.03, .07), i, 5)
        X, Y, M = C.p(f, 'balde'); t > 6 and T.espuma(X, Y+M*.04, M*(.07+.05*sua((t-6)/40)), f//4, 11)
        for i in range(5): q = (t-8-i*9)/30; pp = np.array(C.J[f]['p']['balde'])+[.06*(i-2), -.05, -.1-1.6*max(0, q)**2]; a = C.m(f, pp); 0 < q < .8 and pp[2] > .02 and T.espuma(a[0], a[1], a[2]*.045, i, 5)   # escorre
def tx_aguanao(T, f, C):
    t = f-41
    if t < 0: return
    k = pop(t); r = 230*k; X0_, Y0_, _ = C.m(f, FOGO); X, Y = min(W-300, max(260, X0_))+40, 1500; a = min(1, t/2)
    for s in (-1, 1):
        for e, c in ((24, '#2a0a1a'), (0, '#ff3b4a')): w = 46*k+e; q = np.array([[-r-e, -w], [r+e, -w], [r+e, w], [-r-e, w]]); an = s*.785+.05*math.sin(t*1.9)*math.exp(-t/6); R = np.array([[math.cos(an), -math.sin(an)], [math.sin(an), math.cos(an)]]); T.poli(q@R.T+[X, Y], c, a)
    for s in (-1, 1): q = np.array([[-r+20, -40*k], [r-20, -40*k], [r-20, -18*k], [-r+20, -18*k]]); an = s*.785+.05*math.sin(t*1.9)*math.exp(-t/6); R = np.array([[math.cos(an), -math.sin(an)], [math.sin(an), math.cos(an)]]); T.poli(q@R.T+[X, Y], '#ff8a90', a*.9)
def tx_sopro(T, f, C): t = f-40; 0 <= t < 22 and grito(T, 'FUOOOOSH!', 720+8*math.sin(t*2.3)*math.exp(-t/9), 2050, 220*pop(t), -4, min(1, (22-t)/6), ('#ffe2a0', '#ff6a2a'))
def tx_enfia(T, f, C):
    t = f-46; 0 <= t < 24 and grito(T, 'CLONC!', 700+12*math.sin(t*2.3)*math.exp(-t/7), 560+9*math.cos(t*2.9)*math.exp(-t/7), 270*pop(t), -7, min(1, (24-t)/6), ('#ffffff', '#c9d4ff')); t = f-13; 0 <= t < 14 and grito(T, 'VUUSH', 760, 560, 180*pop(t), 6, min(1, (14-t)/5), ('#ffffff', '#ffd0a0'))
def _dois(corte, f): return O2.CENAS[corte](f)
def tx_oleo(T, f, C): _dois('oleo', f)[1](T)
def tx_tampa(T, f, C): _dois('tampa', f)[1](T)
for k, v in list(globals().items()):
    if k[:3] in ('ef_', 'tx_', 'tr_'): setattr(A, k, v)
def compoe2d(a): pa, corte, _, f = a; o = f'{pa}/x_{corte}'; os.makedirs(o, exist_ok=True); im = _dois(corte, f)[0]; cv2.imwrite(f'{o}/c{f:04d}.jpg', (im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), [1, 98]); return f
if __name__ == '__main__':
    q, pa = sys.argv[1:3]
    if q == 'lista': L = [f'{pa}/x_{c}/j{f:04d}.jpg' for c, _, a, b in CORTES for f in range(a, b)]; fal = [x for x in L if not os.path.exists(x)]; print('quadros', len(L), 'segundos', round(len(L)/30, 2), 'faltam', len(fal), fal[:3]); open(pa+'/ordem3.txt', 'w').write('\n'.join(L)); [print(c, 'começa em', round(seg(c, a), 2)) for c, _, a, b in CORTES]; sys.exit()
    corte = sys.argv[3]; _, pl, a, b = next(c for c in CORTES if c[0] == corte); i0, i1, st = [int(x) for x in (sys.argv[4:7] or (a, b, 1))]; L = [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else [f for f in range(i0, i1, st) if a <= f < b]; cv2.setNumThreads(1); n = int(os.environ.get('NUCLEOS', 4)); t0 = time.time()
    if pl is None: pl = 'v2d_'+corte; os.makedirs(f'{pa}/{pl}', exist_ok=True); json.dump([], open(f'{pa}/{pl}/pontos.json', 'w')); fn = compoe2d if q == 'compoe' else A.acaba
    else: fn = A.compoe if q == 'compoe' else A.acaba
    with Pool(n) as po: [None for _ in po.imap(fn, [(pa, corte, pl, f) for f in L], chunksize=max(1, len(L)//n))]
    print('FEITO', q, corte, len(L), round(time.time()-t0, 1), flush=True)
