"""MONTAGEM DA PARTE 2 (25,9 s): python3 parte2.py compoe|acaba <pasta> <corte> [i0 i1 passo] · python3 parte2.py lista <pasta>. Mesma máquina da abertura (abre_monta), com cortes, falas e efeitos desta parte.
Os cortes 'agua' e 'sabao' são desenhados em 2D por sabao2d.py; os outros vêm dos passes de parte2_planos.py."""
import sys, os, json, math, time, numpy as np, cv2; from multiprocessing import Pool
import abre_monta as A, dublagem as DB, sabao2d as S2; from abre_monta import nuvem, PO, grito, pop, etiqueta, brilho, sua, W, H
from tela import Tela
CORTES = [('baba', 'baba', 0, 99), ('agua', None, 0, 82), ('eca', 'eca', 0, 62), ('sabao', None, 0, 190), ('tranca', 'tranca', 0, 124), ('ninguem', 'ninguem', 0, 112), ('zero', 'zero', 0, 108)]
INI = {}; _t = 0
for c, _, a, b in CORTES: INI[c] = _t-a; _t += b-a
TOTAL = _t; seg = lambda c, f: (INI[c]+f)/30; A.CORTES, A.INI, A.TOTAL, A.IMP = CORTES, INI, TOTAL, {}
VOZES, FALA, FIM_ = DB.monta(DB.PARTE2); A.LEG = [(p[0][1]-.05, b, p) for p, b in zip(FALA, FIM_)]; Q = A.Q
M_SABAO = (22, 34, 50, 77, 98, 135, 155, 170)   # quadros das palavras: gordura, a outra, água, a sujeira, embora
VERDE = ('#6f9a26', '#b6d83c', '#e6f79a'); AGUA = ('#3a86d8', '#66c4f2', '#dff6ff')
def gotas(T, C, f, t0, xyz, n, forca, cores, r0=.014, semente=1, cai=5.5, sobe=(.2, 1.1)):
    """gotas com peso, no espaço da cena: saem do ponto, sobem e caem até o chão"""
    t = (f-t0)/30
    if not .05 <= t < .9: return
    g = np.random.default_rng(semente)
    for i in range(n):
        a = g.uniform(0, 6.283); v = g.uniform(.3, 1.)*forca; vz = g.uniform(*sobe)*forca; r = g.uniform(.6, 1.5)*r0; z = xyz[2]+vz*t-cai*t*t
        if z < .01: continue
        X, Y, M = C.m(f, (xyz[0]+math.cos(a)*v*t, xyz[1]+math.sin(a)*v*t, z)); R = M*r; q = (vz-2*cai*t)*.02
        if M > 0 and R > 2: T.bola(X, Y, R*1.35+2, cores[0]); T.bola(X, Y, R, cores[1]); T.bola(X-R*.3, Y-R*.35, R*.32, cores[2])
def agua_cai(T, C, f, a, b, la, lb, sem=0, borda=True):
    """fita de água entre dois pontos do mundo, com barriga de queda, contorno e riscos claros que descem"""
    a, b = np.array(a, float), np.array(b, float); n = 14; P = []
    for i in range(n+1): u = i/n; p = a*(1-u)+b*u; p[:2] = a[:2]+(b[:2]-a[:2])*(1-(1-u)**1.6); X, Y, M = C.m(f, p); w = M*(la*(1-u)+lb*u)*(1+.10*math.sin(u*9-f*.9+sem)); P.append((X, Y, w))
    P = np.array(P); e = np.stack([P[:, 0]-P[:, 2], P[:, 1]], 1); d = np.stack([P[:, 0]+P[:, 2], P[:, 1]], 1); cresce = lambda k: np.concatenate([np.stack([P[:, 0]-P[:, 2]-k, P[:, 1]], 1), np.stack([P[:, 0]+P[:, 2]+k, P[:, 1]], 1)[::-1]]); T.poli(cresce(9), '#1d4f9a'); T.poli(np.concatenate([e, d[::-1]]), AGUA[1], .96)
    for k in range(5): u = ((f*.13+k*.21) % 1.); i = min(n-3, int(u*n)); o = (-.5, .1, .55, -.15, .35)[k]; T.risco((P[i, 0]+P[i, 2]*o, P[i, 1]), (P[i+3, 0]+P[i+3, 2]*o, P[i+3, 1]), 11, AGUA[2], .9)
def fio_agua(T, C, f, topo, sai, z1, la, sem=0, cheio=1., seco=0.):
    """fio que escorre: sai para o lado em arco, afina ao cair, serpenteia de cima para baixo e termina em ponta de gota; z1 é onde ele se parte"""
    topo = np.array(topo, float); g = 5.5; tq = math.sqrt(2*(topo[2]-z1)/(2*g)); n = 30; P = []
    for i in range(n+1):
        u = seco+(cheio-seco)*i/n; t = tq*math.sqrt(max(0., u)); k = (i/n); on = .030*u*math.sin(u*6.5-f*.75+sem*2.1)+.012*u*math.sin(u*13-f*1.15+sem)
        X, Y, M = C.m(f, (topo[0]+sai*t*1.0+on, topo[1]-.04, topo[2]-g*t*t)); w = M*la*(1/(1+1.1*u))*(1+.28*math.sin(u*11-f*1.05+sem*1.7)); w *= min(1., (1-k)*3.2)**.8*min(1., .25+k*7); P.append((X, Y, max(w, .5)))
    P = np.array(P); N = np.gradient(P[:, :2], axis=0); N = np.stack([-N[:, 1], N[:, 0]], 1)/(np.linalg.norm(N, axis=1)[:, None]+1e-6)
    faixa = lambda m: np.concatenate([P[:, :2]+N*(P[:, 2:]+m), (P[:, :2]-N*(P[:, 2:]+m))[::-1]]); T.poli(faixa(8), '#1d4f9a'); T.bola(*P[-1, :2], P[-3, 2]*.9+8, '#1d4f9a'); T.poli(faixa(0), AGUA[1], .96); T.bola(*P[-1, :2], P[-3, 2]*.9, AGUA[1])
    for q in range(4):
        i = int(((f*.11+q*.27+sem*.13) % 1.)*(n-5)); o = (-.35, .25, 0., -.1)[q]; T.risco(tuple(P[i, :2]+N[i]*P[i, 2]*o), tuple(P[i+3, :2]+N[i+3]*P[i+3, 2]*o), 9, AGUA[2], .9)
    if cheio > .98 and seco < .5: # a ponta solta gotas que seguem caindo
        for q in range(3):
            t = ((f*.16+q/3+sem*.21) % 1.)*.20; X, Y, M = C.m(f, (topo[0]+sai*(tq+t)+.02*math.sin(q*3+sem), topo[1]-.04, z1-2*g*tq*t-g*t*t)); z = z1-2*g*tq*t-g*t*t
            if z > .02: r = M*la*(.50-.10*q); T.bola(X, Y, r+7, '#1d4f9a', rx=r*.8+7); T.bola(X, Y, r, AGUA[1], rx=r*.8); T.bola(X-r*.25, Y-r*.3, r*.28, AGUA[2])
def ef_baba(T, f, C):
    j = lambda q, n: C.J[q]['p'][n]; gotas(T, C, f, 37, j(37, 'mao'), 16, 1.0, VERDE, .013, 3); a_, b_ = 69, 87
    if a_ <= f < b_+7:
        ba, mo, ch = np.array(j(f, 'balde')), np.array(j(f, 'baba')), np.array(j(f, 'chao')); de = sua((f-a_)/4); fim = sua((f-b_)/6); topo = ba*(1-fim)+(mo+[0, 0, .06])*fim; pe = ba*(1-de)+(mo+[0, 0, .05])*de
        if f >= a_+3: # bate na baba e escorre pelos lados, sem levar nada
            d2 = sua((f-a_-3)/5); f2 = sua((f-b_-1)/6)
            for s_, dx, sai, la, z1 in ((1, -.085, -.10, .021, mo[2]*.50), (2, .015, .04, .026, .06), (3, .088, .16, .019, mo[2]*.64), (4, -.045, -.03, .012, mo[2]*.74)): fio_agua(T, C, f, mo+[dx, -.03, .02], sai, z1, la, s_, d2, f2) if f2 < .93 else None
            for q in range(a_+7, b_+2, 2): gotas(T, C, f, q, (mo[0]+.17, mo[1]-.05, mo[2]*.45), 4, .35, AGUA, .012, 70+q, sobe=(-.4, .1))
        fim < .98 and agua_cai(T, C, f, topo, pe, .050, .060, 0)
        for q in range(a_+3, b_+2, 3): gotas(T, C, f, q, j(q, 'baba'), 9, 1.25, AGUA, .010, q)
        for q in range(a_+8, b_+5, 4): gotas(T, C, f, q, (*ch[:2], .02), 7, 1.0, AGUA, .010, 50+q, sobe=(.8, 1.5))
    if f > a_+8: # poça
        ch = j(f, 'chao'); X, Y, M = C.m(f, ch); r = M*.30*sua((f-a_-8)/14); r > 5 and (T.bola(X, Y, r*.22+5, '#1d4f9a', .55, rx=r+8), T.bola(X, Y, r*.22, AGUA[1], .70, rx=r), T.bola(X-r*.3, Y-r*.05, r*.035, AGUA[2], .8, rx=r*.35))
def ef_eca(T, f, C):
    gotas(T, C, f, 19, C.J[19]['p']['mao'], 9, .9, VERDE, .010, 8); t = f-43; X, Y, M = C.p(f, 'sabao')
    if 0 <= t < 14: brilho(T, X+M*.07, Y-M*.06, M*.16*math.sin(math.pi*(t+1)/15)); t > 3 and brilho(T, X-M*.08, Y+M*.03, M*.08*math.sin(math.pi*(t-3)/11))
def ef_tranca(T, f, C):
    if f < 100: # espuma e brilho no focinho limpo
        foc = lambda q: (lambda p, k: p*(1-k)+(np.array([.855, 3.44, 1.22])+.30*(p-[.64, 3.5, 1.28]))*k)(np.array(C.J[q]['p']['pano']), 1-sua((q-28)/24)) # de perto, a espuma fica no focinho, ao lado do ombro, e não por cima das costas dela
        X, Y, M = C.m(f, foc(f)); f > 6 and T.espuma(X, Y+M*.01, M*.060*sua((f-6)/5), f//3, 9)
        for t0 in (10, 24, 41, 60, 78): t = f-t0; 0 <= t < 9 and brilho(T, *C.m(f, foc(t0))[:2], M*.13*math.sin(math.pi*(t+1)/10))
    t = f-88
    if 0 <= t < 24:
        for i, x in enumerate(np.linspace(-1.25, 1.25, 6)): X, Y, M = C.m(f, (x, -4.6, .02)); nuvem(T, X, Y, t/30, M*.17, 80+i, PO, .6, .9, 9); T.faiscas(X, Y, t/30, 7, .5, 90+i)
        X, Y, M = C.m(f, (0, -4.6, .02)); t < 3 and [T.estrela(*C.m(f, (x, -4.6, .06))[:2], M*.16*(1-.2*t), t, 8) for x in (-.75, .25, 1.25)]; t < 8 and T.aro(X, Y, M*(.6+.30*t), 26*(1-t/8), '#fff2d8', .55*(1-t/8), .22)
    if 80 <= f <= 92: X, Y, M = C.p(f, 'grade'); T.velocidade(f, X, Y, 26, .30, '#eef0ff', 620)
def ef_ninguem(T, f, C):
    for j in (47, 65): t = f-j; 0 <= t < 15 and (lambda p: nuvem(T, p[0], p[1], t/30, p[2]*.11, j, PO, .5, .9, 9))(C.m(f, (-.20, -3.98, .02)))
    if f < 74: # riscos de quem abana os braços
        for m_, s_ in (('mE', -1), ('mD', 1)): X, Y, M = C.p(f, m_); [T.risco((X+s_*M*(.10+.05*k), Y-M*(.02+.05*k)), (X+s_*M*(.13+.05*k), Y+M*(.10-.02*k)), 10, '#ffffff', .8) for k in range(2) if (f//3+k) % 3]
def ef_zero(T, f, C):
    if f < 20: return
    u = sua((f-20)/16); X, Y, M = C.p(f, 'nariz'); T.claro(X, Y, M*1.3, '#ff7a22', .34*u)
    for i in range(70): # brasas que sobem do chão, atrás dela, puxadas para o bicho
        g = np.random.default_rng(i); t0 = g.uniform(18, 100); d = g.uniform(22, 40); k = (f-t0)/d
        if not 0 < k < 1: continue
        x, y = g.uniform(-2.2, 2.4), g.uniform(-3.2, 2.2); z = 3.0*k**1.2; at = lambda e: C.m(f, (x+.25*math.sin(e*7+i), y, 3.0*max(0, e)**1.2)); a, b = at(k-.05), at(k); b[2] > 0 and T.risco(a[:2], b[:2], b[2]*g.uniform(.010, .024), ('#ffd257', '#ff8a2a', '#ff5a1c')[i % 3], u*min(1, (1-k)*4))
    t = f-58
    if 0 <= t < 16: X, Y, M = C.p(f, 'nariz', 58); [nuvem(T, X+M*dx, Y+M*.10, t/30, M*.15, 40+j, A.CINZA, .5, 1., 8) for j, dx in enumerate((-.10, .12))]   # bufada
    if f > 92: X, Y, M = C.p(f, 'boca'); T.claro(X, Y, M*.7, '#ff9a30', .6*sua((f-92)/10)); T.brasas(f, 14, 5, area=(X-M*.5, Y-M*.6, X+M*.5, Y+M*.2), a=sua((f-92)/8))
FIMZ = 22.80
def conta(T, corte, f, y=430, tam=170, a=1.): s = FIMZ-seg(corte, f); k = max(0, math.ceil(s)); fr = (k-s)*30 if k else (-s)*30; T.relogio(k, a, y=y, tam=tam*(1.+(.28*math.exp(-fr/3) if not k and fr >= 0 else 0)), alerta=True, pulo=math.exp(-max(0, fr)/4), rotulo='ELE VOLTA EM' if k else 'ELE VOLTOU')
def tx_tranca(T, f, C):
    t = f-88; 0 <= t < 22 and grito(T, 'CLANG!', 560+10*math.sin(t*2.3)*math.exp(-t/7), 1330+8*math.cos(t*2.9)*math.exp(-t/7), 270*pop(t), -7, min(1, (22-t)/6), ('#ffffff', '#b9c4ff')); t = f-100; t >= 0 and conta(T, 'tranca', f, a=sua(t/5))
def tx_ninguem(T, f, C): conta(T, 'ninguem', f, y=330, tam=150)
def tx_zero(T, f, C): conta(T, 'zero', f, y=360, tam=190)
def _dois(corte, f): return S2.cena_agua(f, 82) if corte == 'agua' else S2.cena_sabao(f, 190, M_SABAO)
def tx_agua(T, f, C): _dois('agua', f)[1](T)
def tx_sabao(T, f, C): _dois('sabao', f)[1](T)
for k, v in list(globals().items()):
    if k[:3] in ('ef_', 'tx_'): setattr(A, k, v)
def compoe2d(a): pa, corte, _, f = a; o = f'{pa}/x_{corte}'; os.makedirs(o, exist_ok=True); im = _dois(corte, f)[0]; cv2.imwrite(f'{o}/c{f:04d}.jpg', (im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), [1, 98]); return f
if __name__ == '__main__':
    q, pa = sys.argv[1:3]
    if q == 'lista': L = [f'{pa}/x_{c}/j{f:04d}.jpg' for c, _, a, b in CORTES for f in range(a, b)]; fal = [x for x in L if not os.path.exists(x)]; print('quadros', len(L), 'segundos', round(len(L)/30, 2), 'faltam', len(fal), fal[:3]); open(pa+'/ordem2.txt', 'w').write('\n'.join(L)); [print(c, 'começa em', round(seg(c, a), 2)) for c, _, a, b in CORTES]; sys.exit()
    corte = sys.argv[3]; _, pl, a, b = next(c for c in CORTES if c[0] == corte); i0, i1, st = [int(x) for x in (sys.argv[4:7] or (a, b, 1))]; L = [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else [f for f in range(i0, i1, st) if a <= f < b]; cv2.setNumThreads(1); n = int(os.environ.get('NUCLEOS', 4)); t0 = time.time()
    if pl is None: pl = 'v2d_'+corte; os.makedirs(f'{pa}/{pl}', exist_ok=True); json.dump([], open(f'{pa}/{pl}/pontos.json', 'w')); fn = compoe2d if q == 'compoe' else A.acaba
    else: fn = A.compoe if q == 'compoe' else A.acaba
    with Pool(n) as po: [None for _ in po.imap(fn, [(pa, corte, pl, f) for f in L], chunksize=max(1, len(L)//n))]
    print('FEITO', q, corte, len(L), round(time.time()-t0, 1), flush=True)
