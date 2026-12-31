"""MONTAGEM DAS CENAS NOVAS DO EPISÓDIO 1: python3 monta_ep.py compoe|acaba <pasta> <cena> · mesma receita do refeitório, mais a luz de filme:
contorno de sol na gente, sombra de contato, raios na poeira, ar que esfria ao longe e brilho em volta do que emite luz"""
import monta_cena as MC; from monta_cena import *
MC.FOCO.update(gancho=(9., 30., 4.5), parede=(7., 16., 4.), toque=(2.6, 7., 6.), cola=(2.6, 7., 6.), tenta=(2.6, 7., 6.), sentenca=(2.6, 5., 9.), fera=(16., 40., 4.), luta=(14., 34., 4.5), nada=(9., 26., 5.), corre=(8., 24., 6.), maos=(4., 14., 9.), onda=(16., 40., 3.5), troca=(4., 16., 8.), placa=(3., 9., 6.), escolha=(5., 18., 7.))
SOL = dict(parede=((-.55, -.80), '#ffe2b0', .55), escolha=((.6, -.7), '#a8b8ff', .60)); [SOL.setdefault(c, SOL['parede']) for c in ('toque', 'cola', 'tenta', 'sentenca', 'placa')]; SOL0 = ((-.62, -.72), '#ffd894', .75)   # de onde vem o contorno na tela, cor e força
def contorno(g, c):
    """fio de sol na borda da gente que olha para a luz"""
    (dx, dy), cor, k = SOL.get(c, SOL0); w, h = W//2, H//2; a = cv2.resize(g[..., 3], (w, h), interpolation=cv2.INTER_AREA); m = np.float32([[1, 0, -dx*9], [0, 1, -dy*9]]); b = cv2.GaussianBlur(cv2.warpAffine(a, m, (w, h), borderMode=cv2.BORDER_REPLICATE), (0, 0), 2.2); r = cv2.resize(np.clip(a-b, 0, 1), (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1)[..., None]*g[..., 3:]; claro = P.lin(hx(cor).astype(np.float32)); l = P.lin(np.clip(g[..., :3], 0, 1).astype(np.float32)); return np.dstack([P.srg(l+(claro*(.25+l*1.6))*r*k).clip(0, 1), g[..., 3]])
def raios(im, z, c, f):
    """fachos largos e macios, só onde há profundidade; andam devagar"""
    if c == 'escolha': return im
    y, x = np.mgrid[0:H//8, 0:W//8].astype(np.float32); u = (x*.80+y*.46)/(W//8); r = (.5+.5*np.sin(u*9.2+f*.006))*(.5+.5*np.sin(u*4.1+1.3-f*.004)); r = np.clip(r-.32, 0, 1)*np.clip(1.15-y/(H//8), 0, 1); p = np.clip(cv2.resize(np.clip(z, 0, 60).astype(np.float32), (W//8, H//8))/26, .15, 1); k = cv2.resize(cv2.GaussianBlur(r*p, (0, 0), 3), (W, H))[..., None]; return 1-(1-im)*(1-k*.42*hx('#ffe0a0').astype(np.float32))
def ef_nada_(T, f, C): pass
def ef_gancho(T, f, C):
    po_no_sol(T, f, 46, 11)
    for i, q in enumerate((6, 40, 74, 118, 160, 200)): # o vidro estala e brilha
        t = f-q; g = np.random.default_rng(q); 0 <= t < 16 and brilho(T, g.uniform(150, 1290), g.uniform(160, 1100), 130*math.sin(math.pi*t/16))
def compoe(a):
    pa, c, _, f = a; d = f'{pa}/{c}'; o = f'{pa}/x_{c}'; C = Ctx(pa, c); C.pa, C.c = pa, c; CA = cam(C.J[f]); im, _s, _z = cenario(d, f, CA); tem = lambda i: os.path.exists(f'{d}/f{i:04d}.exr'); i = f if tem(f) else min((q for q in range(max(0, f-9), f+10) if tem(q)), key=lambda q: abs(q-f)); z = FV.le(f'{d}/f{i:04d}.exr')['z']; im = desfoca(im, z, c); im = raios(im, z, c, f)
    T0 = Tela(); q = globals().get('tr_'+c); q and q(T0, f, C); im = T0.junta(im) if q else im
    if os.path.exists(f'{d}/g{f:04d}.png'):
        g = cv2.imread(f'{d}/g{f:04d}.png', -1); g = g.astype(np.float32)/(65535 if g.dtype == np.uint16 else 255); g = cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1); g = contorno(np.dstack([g[..., 2::-1], g[..., 3]]), c); al = g[..., 3:]; b = np.roll(cv2.resize(al, (W//4, H//4), interpolation=cv2.INTER_AREA), 5, 0); b = cv2.resize(cv2.GaussianBlur(b*HZ.chao_visto(CA.M, C.J[f]['lente'], W//4, H//4), (0, 0), 5.5), (W, H))[..., None]; im = im*(1-.40*b*np.array([1., .95, .80], np.float32)); im = P.junta(im, np.dstack([g[..., :3]*al, al]), W, raio=0)
    T = Tela(); q = globals().get('ef_'+c); q and q(T, f, C); im = T.junta(im); os.makedirs(o, exist_ok=True); cv2.imwrite(f'{o}/c{f:04d}.jpg', (im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), [1, 98]); return f
def acaba(a): [setattr(A, k, v) for k, v in globals().items() if k[:3] == 'tx_']; return A.acaba(a)
if __name__ == '__main__':
    q, pa, c = sys.argv[1:4]; N = dict(FL.CORTES); i0, i1, st = [int(x) for x in (sys.argv[4:7] or (0, N[c], 1))]; L = [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else list(range(i0, min(i1, N[c]), st)); cv2.setNumThreads(1); n = int(os.environ.get('NUCLEOS', 4)); t0 = time.time()
    with Pool(n) as po: [None for _ in po.imap(compoe if q == 'compoe' else acaba, [(pa, c, c, f) for f in L], chunksize=max(1, len(L)//n//2))]
    print('FEITO', q, c, len(L), round(time.time()-t0, 1), flush=True)
