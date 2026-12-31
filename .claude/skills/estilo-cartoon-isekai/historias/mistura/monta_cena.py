"""MONTAGEM DO REFEITÓRIO (desenha em 1440x2560): python3 monta_cena.py compoe|acaba <pasta> <cena> [i0 i1 passo] · lista <pasta>   (env LISTA, NUCLEOS)
fundo pintado → desfoque pela distância → gente nítida → efeitos grudados no mundo → desfoque de movimento, cor e legenda"""
import sys, os, json, math, time; _d = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, _d); import falas as FL, dublagem as DB
import abre_monta as A; from abre_monta import *
A.VOZES, A.FALA, A.FIM_ = DB.monta(FL.FALAS); A.LEG = [(p[0][1]-.05, b, p) for p, b in zip(A.FALA, A.FIM_)]; A.INI = FL.INI
_CT = sorted(v/30 for v in FL.INI.values())+[FL.TOTAL/30]; A.LEG = [(a, min((c for c in _CT if c > p[-1][1]+.12), default=b) if b and any(p[-1][1]+.12 < c < b for c in _CT) else b, p) for a, b, p in A.LEG]   # a legenda morre no corte, nunca sobra na cena seguinte
FOCO = dict(cadeira=(3.6, 9., 3.6), suco=(1.9, 6., 9.5), pao=(1.9, 6., 9.5), briga=(3.0, 8., 6.5), regra=(30., 60., 0.))   # distância até onde fica nítido, distância do desfoque cheio, tamanho em pontos
AREIA = ('#8a6424', '#d8ac4c', '#f6dc8c'); CARV = ('#1c141c', '#3a2e38', '#6a5a66')
def desfoca(im, z, c):
    a, b, r = FOCO[c]
    if r <= 0: return im
    k = cv2.resize(np.clip((z-a)/(b-a), 0, 1).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR); k = cv2.GaussianBlur(k, (0, 0), 3)[..., None]; l = P.lin(im.astype(np.float32)).astype(np.float32); b1, b2 = cv2.GaussianBlur(l, (0, 0), r*.42), cv2.GaussianBlur(l, (0, 0), r); u = k*2; return P.srg(np.where(u < 1, l+(b1-l)*u, b1+(b2-b1)*(u-1))).astype(np.float32)
def po_no_sol(T, f, n=34, semente=0):
    """pozinho dourado boiando na luz da janela"""
    g = np.random.default_rng(90+semente)
    for i in range(n): x, y, v, r, k = g.uniform(0, W), g.uniform(0, H*.62), g.uniform(.4, 1.4), g.uniform(2.2, 5.2), g.uniform(0, 6.28); X, Y = (x+f*v*1.3+18*math.sin(f*.05+k)) % W, (y+f*v*.7+10*math.sin(f*.07+k)) % (H*.7); T.bola(X, Y, r, '#fff0c0', .55*(.5+.5*math.sin(f*.09+k)))
def monte(T, x, y, w, h, cores, sem=1):
    """montinho no tampo, com três tons e grãos na borda"""
    if w < 4: return
    g = np.random.default_rng(sem); t = np.linspace(0, math.pi, 22); r = 1+.07*np.sin(t*7+sem); [T.poli([(x+math.cos(a)*w*k*q+dx*w, y-math.sin(a)**1.3*h*k*q) for a, q in zip(t, r)]+[(x-w*k+dx*w, y+h*.10), (x+w*k+dx*w, y+h*.10)], c) for k, dx, c in ((1.08, 0, cores[0]), (1., 0, cores[1]), (.62, -.14, cores[2]))]; [T.bola(x+g.uniform(-1.5, 1.5)*w, y+g.uniform(-.02, .16)*h, g.uniform(3, 7), cores[int(g.integers(1, 3))]) for _ in range(14)]
def cai_po(T, C, f, f0, f1, orig, dest, cores, n, tam, lado=0., sem=3):
    """grãos que saem do ponto orig entre f0 e f1 e caem até dest"""
    g = np.random.default_rng(sem)
    for i in range(n):
        t0 = f0+(f1-f0)*i/n; t = f-t0; vx, vz, r, c = g.normal(lado, .12), g.uniform(-.1, .25), g.uniform(*tam), cores[int(g.integers(3))]
        if t < 0: continue
        q = min(len(C.J)-1, max(0, int(t0))); a, b = np.array(C.J[q]['p'][orig]), np.array(C.J[q]['p'][dest]); s = t/30; p = a+np.array([g.normal(0, .008)+vx*s, g.normal(0, .008), vz*s-4.9*s*s])
        if p[2] <= b[2]: continue
        X, Y, M = C.m(f, p); v = (vz-9.8*s)*M/30*.55; T.risco((X, Y+v*.4), (X-vx*M/60, Y-v*.4-r), r*1.9, c) if abs(v) > 9 else T.bola(X, Y, r, c)
def ef_cadeira(T, f, C): po_no_sol(T, f, 30, 1)
def ef_suco(T, f, C):
    po_no_sol(T, f, 22, 2); f0, f1 = 28, 47; g = np.random.default_rng(f)
    if f0 <= f < f1+7: # o jorro: largo na boca do copo, abre um pouco embaixo
        i = min(f, f1); X, Y, M = C.p(f, 'boca', i); U, D_, _ = C.p(f, 'tampo', i); ini = max(0., (f-f1)/7)**2; fim = min(1., ((f-f0+1)/6)**2); L, R = [], []
        for u in np.linspace(ini, max(ini+.01, fim), 16): x = X-M*.045*u**.6; y = Y+(D_-Y)*u; w = M*(.021+.008*u)*(1+.10*math.sin(u*19-f*1.9))*(1 if f <= f1 else min(1., .12+(u-ini)*5)); L.append((x-w, y)); R.append((x+w*.9, y))
        T.poli([(x-5, y) for x, y in L]+[(x+5, y) for x, y in R[::-1]], AREIA[0]); T.poli(L+R[::-1], AREIA[1]); T.poli([(x+(a-x)*.18, y) for (x, y), (a, _) in zip(L, R)]+[(x+(a-x)*.52, y) for (x, y), (a, _) in zip(L, R)][::-1], AREIA[2])
    cai_po(T, C, f, f0, f1+4, 'boca', 'tampo', AREIA, 90, (3.5, 7.5), -.12)
    if f > f0+4: i = min(f, 47); X, Y, M = C.p(f, 'tampo', 44); k = sua((f-f0-4)/20); monte(T, X-M*.045, Y+M*.03, M*.115*k**.5, M*.075*k, AREIA, 2); t = f-f0-5; 0 <= t < 26 and T.poeira(X-M*.045, Y, t, 7, 60, 5, ('#a8823c', '#d8b468', '#f2dc9c'), .9)
PO_ = (lambda g: [(g.normal(0, .042), g.normal(0, .007), g.uniform(0, .99)) for _ in range(90)])(np.random.default_rng(8))   # pó espalhado em volta do montinho
def ef_pao(T, f, C):
    po_no_sol(T, f, 22, 3); cai_po(T, C, f, 31, 46, 'ponta', 'tampo', CARV, 110, (4, 11), .02, 7); X, Y, M = C.p(f, 'ponta'); t = f-32
    if 0 <= t < 30: T.poeira(X, Y, t, 9, 78, 4, ('#2a2028', '#4a3c46', '#7a6a76'), 1.); T.poeira(X+M*.03, Y+M*.05, max(0, t-6), 7, 70, 9, ('#2a2028', '#4a3c46', '#7a6a76'), 1.)
    if f > 36: X, Y, M = C.p(f, 'tampo', 50); k = sua((f-36)/14); [T.bola(X+M*q, Y+M*(.004+r), 3+4*z, CARV[int(3*z)]) for n_, (q, r, z) in enumerate(PO_) if n_ < 90*k]; monte(T, X, Y+M*.008, M*.055*k**.5, M*.026*k, CARV, 4)
def ef_briga(T, f, C):
    po_no_sol(T, f, 26, 4); k = sua((f-62)/7); X, Y, M = C.p(f, 'po'); [T.bola(X+M*q, Y+M*(.004+r), 2+3*z, CARV[int(3*z)]) for q, r, z in PO_]; monte(T, X, Y+M*.008, M*.050, M*.024, CARV, 4)   # o carvão da cena anterior continua na mesa
    if k > 0: # fogo na mão dela, areia rodando na dele: a luz de cada um pinta em volta
        X, Y, M = C.p(f, 'maoM'); r = M*.085*k; T.claro(X, Y-r, r*3.2, '#ff7a22', .42*k); T.chama(X, Y+r*.2, r*2.5, r*1.3, f, 3); [T.bola(X+r*1.3*math.sin(i*2.1+f*.21), Y-r*(((f*.055+i*.17) % 1)*3.6), 7*(1-((f*.055+i*.17) % 1))+2, ('#ffd257', '#ff8a2a')[i % 2]) for i in range(8)]
        X, Y, M = C.p(f, 'maoG'); r = M*.125*k; T.claro(X, Y, r*2.6, '#f2cc6a', .34*k)
        for i in range(120): a = i*2.399+f*(.30-.0012*i); q = i/120; R = r*(.35+1.0*q); x, y = X+math.cos(a)*R, Y-r*1.3*(q-.35)+math.sin(a)*R*.34; T.risco((x-math.sin(a)*-13, y-math.cos(a)*4.5), (x+math.sin(a)*-13, y+math.cos(a)*4.5), 14-5*q, AREIA[1+(i % 2)] if math.sin(a) > -.2 else AREIA[0])
def ef_regra(T, f, C):
    po_no_sol(T, f, 40, 5); cx, cy = 720, 1330; t = f-44; F0 = 108
    if 0 <= t and f < F0: # brasa e grão se aproximam em espiral
        u = t/(F0-44); R = 520*(1-u)**1.15+4; a = 2.6+u*u*7.5
        for s_, c, b in ((0, '#ff7a22', '#ffe08a'), (math.pi, '#c8963a', '#fbe6a4')):
            P_ = lambda w: (cx+math.cos(a-w+s_)*(R+w*70), cy+math.sin(a-w+s_)*(R+w*70)*.62-120*math.sin(u*3.14)); [T.bola(*P_(w), 34*(1-w/1.1)+7, '#5a2016', .8*(1-w/1.1)) for w in np.linspace(1., .05, 16)]; [T.bola(*P_(w), 34*(1-w/1.1), c, .95*(1-w/1.2)) for w in np.linspace(1., .05, 16)]; x, y = P_(0); T.claro(x, y, 190, c, .5 if s_ == 0 else .3); T.bola(x, y, 45, '#5a2016'); T.bola(x, y, 38, c); T.bola(x-6, y-6, 22, b); [T.bola(x+math.cos(i*2.4+f*.3)*(58+14*(i % 3)), y+math.sin(i*2.4+f*.3)*(58+14*(i % 3)), 8, (c, b)[i % 2]) for i in range(7)]
    t = f-F0
    if t >= 0: # os dois viram uma gota de vidro que cai
        y = cy+max(0, t-9)**2*1.9; x = cx; e = math.exp(-t/4); t < 11 and (T.claro(x, cy, 300*(1-t/11), '#e8fbff', .7), T.aro(x, cy, 40+t*32, 13*(1-t/11), '#ffffff', 1-t/11))
        if y < H+80: r = 74*(1+.5*e); T.claro(x, y, r*2.6, '#bfeeff', .4); T.bola(x, y, r+6, '#3a7a9a', .9); T.bola(x, y, r, '#a8e4f4', .72); T.bola(x+r*.2, y+r*.25, r*.62, '#e0fbff', .55); T.bola(x-r*.34, y-r*.36, r*.26, '#ffffff'); 2 < t < 14 and brilho(T, x+r*.7, y-r*.8, 90*math.sin(math.pi*(t-2)/12))
def compoe(a):
    pa, c, _, f = a; d = f'{pa}/{c}'; o = f'{pa}/x_{c}'; C = Ctx(pa, c); CA = cam(C.J[f]); im, _s, _z = cenario(d, f, CA); tem = lambda i: os.path.exists(f'{d}/f{i:04d}.exr'); i = f if tem(f) else min((q for q in range(max(0, f-9), f+10) if tem(q)), key=lambda q: abs(q-f)); z = FV.le(f'{d}/f{i:04d}.exr')['z']; im = desfoca(im, z, c)*np.array([.955, 1.0, 1.085], np.float32)
    if os.path.exists(f'{d}/g{f:04d}.png'): g = cv2.imread(f'{d}/g{f:04d}.png', -1); g = g.astype(np.float32)/(65535 if g.dtype == np.uint16 else 255); g = cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1); al = g[..., 3:]; g = np.dstack([g[..., 2::-1]*al*np.array([1.01, .995, .965], np.float32), al]); im = P.junta(im, g, W, raio=0)
    T = Tela(); globals()['ef_'+c](T, f, C); im = T.junta(im); os.makedirs(o, exist_ok=True); cv2.imwrite(f'{o}/c{f:04d}.jpg', (im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), [1, 98]); return f
def acaba(a): return A.acaba(a)
if __name__ == '__main__':
    q, pa = sys.argv[1:3]; N = dict(FL.CORTES)
    if q == 'lista': L = [f'{pa}/x_{c}/j{f:04d}.jpg' for c, n in FL.CORTES for f in range(n)]; fal = [x for x in L if not os.path.exists(x)]; print('quadros', len(L), 'faltam', len(fal), fal[:3]); open(pa+'/ordem.txt', 'w').write(''.join(f"file '{x}'\nduration {1/30:.8f}\n" for x in L)); sys.exit()
    c = sys.argv[3]; i0, i1, st = [int(x) for x in (sys.argv[4:7] or (0, N[c], 1))]; L = [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else list(range(i0, min(i1, N[c]), st)); cv2.setNumThreads(1); n = int(os.environ.get('NUCLEOS', 4)); t0 = time.time()
    with Pool(n) as po: [None for _ in po.imap(compoe if q == 'compoe' else acaba, [(pa, c, c, f) for f in L], chunksize=max(1, len(L)//n//2))]
    print('FEITO', q, c, len(L), round(time.time()-t0, 1), flush=True)
