"""MONTAGEM DA ABERTURA em 1440x2560: python3 abre_monta.py compoe|acaba <pasta> <corte> [i0 i1 passo] · python3 abre_monta.py lista <pasta>   (env LISTA, NUCLEOS)
Cada corte usa os passes de um plano do palco (f = cenário, g = gente, s = sombra do sol, b = sombra da luz colorida). compoe → c####.jpg; acaba → j####.jpg na pasta do corte."""
import sys, os, json, glob, math, time, numpy as np, cv2; from multiprocessing import Pool
import pinta as P, fundo_vivo as FV, horizonte as HZ, prova_monta as PM; from prova_monta import cam, px, chave, grito, nuvem, PO, CINZA; from tela import Tela, fonte, hx, lim, sua, mix, W, H, larg
# ---------------------------------------------------------------- a linha do tempo: corte, plano que o alimenta, primeiro e último quadro
CORTES = [('boca', 'boca', 0, 93), ('morto', 'morto', 0, 64), ('olho', 'olho', 0, 50), ('corre', 'corre', 0, 26), ('luta', 'luta', 0, 240), ('salto', 'salto', 0, 22), ('cai', 'cai', 0, 23), ('premio', 'premio', 0, 64), ('volta', 'volta', 0, 50), ('dia1', 'salto', 1, 21), ('dia2', 'dia2', 1, 21), ('dia3', 'dia3', 1, 22), ('limpa', 'limpa', 0, 128)]
INI = {}; _t = 0
for c, _, a, b in CORTES: INI[c] = _t-a; _t += b-a
TOTAL = _t; seg = lambda c, f: (INI[c]+f)/30
AV = 240/30   # a luta empurra tudo o que vem depois dela
VOZES = [('abertura', 0., 6.86, 0.), ('luta', 0., 1.19, 6.87), ('luta', 1.19, 2.62, 6.74), ('luta', 2.62, 3.78, 6.85), ('luta', 3.78, 4.80, 7.02), ('luta', 4.80, 6.52, 7.46), ('luta', 6.56, 7.82, 9.55), ('luta', 7.82, 9.80, 9.56), ('abertura', 11.43, 19.9, AV)]   # gravação, de, até, quanto anda no filme
_a = lambda p, d: [(w, t+d, k) for w, t, k in p]
FALA = [[('Essa', .08, 0), ('é', .347, 0), ('a', .40, 0), ('Nina,', .48, 1)], [('escovando', 1.12, 0), ('o', 1.627, 0), ('dente', 1.68, 0)], [('de', 1.96, 0), ('um', 2.04, 0), ('DRAGÃO.', 2.16, 1)], [('Calma.', 3.28, 0)], [('Ele', 4.0, 0), ('tá', 4.16, 0), ('morto.', 4.32, 1)], [('Por', 5.41, 0), ('mais', 5.48, 0), ('um', 5.76, 0), ('minuto.', 5.92, 1)],
        _a([('Masmorra', .08, 0), ('é', .62, 0), ('assim:', .74, 0)], 6.87), _a([('o', 1.28, 0), ('herói', 1.36, 0), ('DESVIA…', 1.72, 1)], 6.74), _a([('APANHA…', 2.72, 1)], 6.85), _a([('PULA…', 3.90, 1)], 7.02), _a([('quase', 4.86, 0), ('vira', 5.20, 0), ('CHURRASCO…', 5.44, 1)], 7.46), _a([('e', 6.71, 0), ('MATA', 6.80, 1)], 9.55), _a([('o', 7.0, 0), ('chefão.', 7.16, 0)], 9.55), _a([('Pega', 7.84, 0), ('o', 8.04, 0), ('prêmio,', 8.16, 1)], 9.56), _a([('e', 8.68, 0), ('vai', 8.80, 0), ('dar', 8.96, 0), ('entrevista.', 9.04, 1)], 9.56)]+[_a(p, AV) for p in (
        [('Só', 11.50, 0), ('que', 11.60, 0), ('o', 11.71, 0), ('chefão', 11.76, 0), ('VOLTA.', 12.28, 1)], [('Todo', 13.09, 0), ('dia,', 13.28, 0)], [('na', 13.84, 0), ('mesma', 14.04, 0), ('hora.', 14.40, 1)], [('E', 15.52, 0), ('alguém', 15.60, 0)], [('tem', 16.0, 0), ('que', 16.12, 0), ('LIMPAR', 16.24, 1), ('tudo…', 16.72, 0)], [('antes.', 17.44, 1)])]
FIM_ = (.95, 1.85, 3.02, 3.86, 5.1, 6.75, 7.97, 9.32, 10.70, 11.95, 13.95, 16.50, 17.32, 18.16, 19.42)+tuple(x+AV for x in (13.02, 13.80, 15.08, 15.96, 17.38, 18.7)); LEG = [(p[0][1]-.05, b, p) for p, b in zip(FALA, FIM_)]
def Q(s, c): return round(s*30)-INI[c]        # segundo do filme → quadro do corte
# ---------------------------------------------------------------- efeitos grudados no mundo (antes do desfoque de movimento)
class Ctx:
    def __init__(s, pa, pl): s.J = json.load(open(f'{pa}/{pl}/pontos.json'))
    def p(s, f, nome, ref=None): """onde o ponto do quadro ref aparece na câmera do quadro f"""; j = s.J[f]; r = s.J[max(0, min(len(s.J)-1, f if ref is None else ref))]['p'][nome]; return px(cam(j), r)
    def m(s, f, xyz): return px(cam(s.J[f]), xyz)
def ef_boca(T, f, C):
    x, y, m = C.p(f, 'escova'); esf = f < 58
    toca = [0, 6, 14, 20, 27, 32, 39, 42, 45, 48, 51, 54, 57]
    for i, t0 in enumerate(toca): # espuma que espirra em cada puxada
        t = f-t0
        if 0 <= t < 12:
            X, Y, M = C.p(f, 'escova', t0); g = np.random.default_rng(i)
            for _ in range(5): vx, vy = g.uniform(-.5, .25), g.uniform(-.55, .05); k = t/30; r = M*g.uniform(.010, .026)*(1-t/12); r > 2 and (T.bola(X+M*vx*k*2.2, Y+M*(vy*k*2.2+4*k*k), r+3, '#6a68a8'), T.bola(X+M*vx*k*2.2, Y+M*(vy*k*2.2+4*k*k), r, '#f6f7ff'))
    if esf: T.espuma(x-m*.01, y+m*.01, m*.075, f//3, 11)
    else: # a escova sai e a espuma cai em pedaços
        for i in range(3):
            t = f-57-i*1.5; X, Y, M = C.p(f, 'escova', 57); k = 1-t/(13+2*i); 0 <= t and k > .05 and T.espuma(X+M*(-.05+.05*i-.004*t*(1-i)), Y+M*(.01+4.9*(t/30)**2*.8), M*.060*k, 19+i, 6)
    for i in range(9): # bolhas que sobem, balançam e estouram
        g = np.random.default_rng(60+i); t0 = int(g.uniform(2, 62)); t = f-t0; vida = int(g.uniform(24, 46))
        if 0 <= t < vida: X, Y, M = C.p(f, 'escova', t0); r = M*g.uniform(.018, .048)*min(1, t/6); T.bolha(X+M*(g.uniform(-.18, .10)+.03*math.sin(t*.22+i)), Y-M*(.010*t+.02), r, f, min(1, (vida-t)/3))
    for i, t0 in enumerate((60, 66, 74, 79)): # dente limpo brilha; toc toc
        t = f-t0
        if 0 <= t < 9: X, Y, M = C.m(f, (.142+(-.03, .04, .0, .02)[i], 4.52, (1.66, 1.42, 1.36, 1.36)[i])); r = M*(.17 if i < 2 else .13)*math.sin(math.pi*(t+1)/10); brilho(T, X, Y, r)
def brilho(T, x, y, r, cor='#fffdf0'):
    if r < 3: return
    for a in (0, math.pi/2): c, s = math.cos(a), math.sin(a); k = 1. if a == 0 else 1.35; T.poli([(x+c*r*k, y+s*r*k), (x-s*r*.10, y+c*r*.10), (x-c*r*k, y-s*r*k), (x+s*r*.10, y-c*r*.10)], cor)
    T.claro(x, y, r*1.3, '#fff2c0', .35)
def ef_morto(T, f, C):
    for t0, k in ((36, 1.), (45, .75)):
        t = f-t0
        if 0 <= t < 16: X, Y, M = C.p(f, 'topo', t0); t < 3 and T.estrela(X, Y, M*.26*k*(1-.2*t), t, 8); [nuvem(T, X+M*dx, Y+M*.02, t/30, M*.13*k, 7*t0+j, PO, .5, 1.1, 8) for j, dx in enumerate((-.12, .14))]; T.faiscas(X, Y, t/30, 9, .55*k, t0)
    for i in range(3): # moscas: ponto que dá voltas, some com a pancada
        a = f*.31+i*2.1; X, Y, M = C.p(f, 'nariz', 0); r = M*(.34+.05*i); T.bola(X+M*.35+r*math.cos(a)*1.2, Y-M*.45+r*.45*math.sin(a*1.7), max(3, M*.011), '#2a1838'); T.bola(X+M*.35+r*math.cos(a)*1.2, Y-M*.45+r*.45*math.sin(a*1.7)-M*.012, max(3, M*.013), '#d8d4f0', .6, rx=max(3, M*.020))
def ef_corre(T, f, C):
    for k in range(-1, f+1, 6): # pó de cada pisada
        t = f-k; 0 <= t < 14 and k >= 0 and (lambda q: nuvem(T, q[0], q[1], t/30, q[2]*.11, k, PO, .48, 1.2, 8))(C.p(f, 'heroi', k))
    if f > 12: # o bicho enche o peito: brasa na garganta
        X, Y, M = C.p(f, 'boca'); u = sua((f-12)/8); T.claro(X, Y, M*.55, '#ff7a20', .5*u); T.brasas(f, 10, 3, area=(X-M*.5, Y-M*.6, X+M*.5, Y+M*.2), a=u)
    x, y, _ = C.p(f, 'nariz'); T.velocidade(f, x, y, 22, .22, '#f2f4ff', 980)
def rastro(T, C, f, n=5, cor=('#fff6cc', '#ffd257'), dur=6):
    """risco largo da espada: do cabo à ponta, dos últimos quadros, na câmera de agora"""
    L = [i for i in range(max(0, f-dur), f+1)]
    if len(L) < 2: return
    A, B = [], []
    for i in L: e = (i-f+dur)/dur; g_, p_ = np.array(C.J[i]['p']['cabo']), np.array(C.J[i]['p']['ponta']); a = px(cam(C.J[f]), g_+(p_-g_)*(1-.62*e)); b = px(cam(C.J[f]), p_+(p_-g_)*.03); A.append(a[:2]); B.append(b[:2])
    def curva(P): P = np.array(P); t = np.arange(len(P)); u = np.linspace(0, len(P)-1, len(P)*5); return np.stack([np.interp(u, t, P[:, k]) for k in (0, 1)], 1) if len(P) < 4 else np.stack([__import__('scipy.interpolate', fromlist=['x']).PchipInterpolator(t, P[:, k])(u) for k in (0, 1)], 1)
    a, b = curva(A), curva(B); T.poli(np.concatenate([b, a[::-1]]), cor[1], .55, 2.); m = a+(b-a)*.55; T.poli(np.concatenate([b, m[::-1]]), cor[0], .88, 1.5)
def rastro_arco(T, C, f, dur=5, cor=('#fffbe6', '#ffd257')):
    """rastro da lâmina como arco de verdade: gira a direção da espada no espaço entre um quadro e outro, então golpe rápido não vira quina"""
    L = list(range(max(0, f-dur), f+1)); c = cam(C.J[f]); g_ = np.array([C.J[i]['p']['cabo'] for i in L]); p_ = np.array([C.J[i]['p']['ponta'] for i in L]); d = p_-g_; n = np.linalg.norm(d[0]); d /= np.linalg.norm(d, axis=1)[:, None]; A, B, E_ = [], [], []
    for i in range(len(L)-1):
        w = math.acos(max(-1, min(1, float(d[i]@d[i+1]))))
        for k in np.linspace(0, 1, 10, endpoint=i == len(L)-2): u = (d[i]*math.sin((1-k)*w)+d[i+1]*math.sin(k*w))/math.sin(w) if w > .02 else d[i]*(1-k)+d[i+1]*k; o = g_[i]*(1-k)+g_[i+1]*k; e = (i+k)/(len(L)-1); A.append(px(c, o+u*n*(1-.50*e))[:2]); B.append(px(c, o+u*n*1.02)[:2]); E_.append(e)
    for q, co, al in ((0., cor[1], .55), (.45, cor[0], .85)):
        m = np.zeros((H, W), np.uint8)
        for i in range(len(A)-1): a0, a1, b0, b1 = (np.array(v) for v in (A[i], A[i+1], B[i], B[i+1])); a0, a1 = a0+(b0-a0)*q, a1+(b1-a1)*q; P_ = np.clip(np.array([a0, a1, b1, b0]), -4000, 6000); t = np.zeros_like(m) if False else m; cv2.fillConvexPoly(t, np.round(P_*16).astype(np.int32), int(255*E_[i+1]**1.2), cv2.LINE_AA, 4)
        T.cobre(cv2.GaussianBlur(m, (0, 0), 1.6).astype(np.float32)/255, hx(co), al)
def garra(T, C, f, dur=6):
    """quatro riscos das unhas: do começo ao fim da patada"""
    for n in range(4):
        L = [i for i in range(max(42, f-dur), min(f, 58)+1)]
        if len(L) < 3 or f'g{n}' not in C.J[f]['p']: continue
        c = cam(C.J[f]); Pt = np.array([px(c, C.J[i]['p'][f'g{n}'])[:2] for i in L]); M = px(c, C.J[f]['p'][f'g{n}'])[2]; t = np.arange(len(Pt)); u = np.linspace(0, len(Pt)-1, len(Pt)*5); K = np.stack([__import__('scipy.interpolate', fromlist=['x']).PchipInterpolator(t, Pt[:, k])(u) for k in (0, 1)], 1); d = np.gradient(K, axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-3); no = np.stack([-d[:, 1], d[:, 0]], 1)*(np.linspace(0, 1, len(K))**1.3*M*.045)[:, None]
        for e, cor, a in ((1., '#ff9a6a', .55), (.5, '#fff2dc', .9)): T.poli(np.concatenate([K+no*e, (K-no*e)[::-1]]), cor, a, 1.5)
def pancada(T, C, f, t, ref, k=1., cor='#ffd27a'):
    """estrela, luz, faíscas, aro e riscos no ponto do golpe"""
    X, Y, M = C.p(f, 'golpe', ref); t < 3 and T.estrela(X, Y, M*(.62-.10*t)*k, t, 11); T.claro(X, Y, M*1.3*k, cor, .8*max(0, 1-t/5)); T.faiscas(X, Y, (t+1)/30, int(44*k), 1.25*k, ref); t < 7 and T.aro(X, Y, M*(.30+.34*t)*k, 38*(1-t/7), '#fff2c8', .85*(1-t/7)); t < 7 and T.velocidade(f, X, Y, 40, .5*(1-t/7), '#fff6e0', 420+t*90)
def lascas(T, C, f, t0, xyz, n=9, k=1.):
    """pedrinhas do piso que saltam e caem"""
    t = f-t0
    if not 0 <= t < 20: return
    g = np.random.default_rng(t0)
    for i in range(n):
        vx, vy, vz = g.uniform(-2.2, 2.2)*k, g.uniform(-1.6, 1.6)*k, g.uniform(2.0, 4.4)*k; q = t/30; z = xyz[2]+vz*q-6.5*q*q; r_ = g.uniform(.022, .055)*k; a = g.uniform(0, 6)+t*g.uniform(-.5, .5)
        if z < 0: continue
        X, Y, M = C.m(f, (xyz[0]+vx*q, xyz[1]+vy*q, z)); R = M*r_
        if M > 0 and R > 2: P_ = [(X+math.cos(a+b)*R*c, Y+math.sin(a+b)*R*c) for b, c in ((0, 1.), (1.3, .75), (2.6, 1.05), (4.2, .8))]; T.poli([(X+(x-X)*1.35, Y+(y-Y)*1.35) for x, y in P_], '#2c2140'); T.poli(P_, ('#b9a6cc', '#d9c6a0', '#9784b4')[i % 3])
def deriva(T, C, f, a, b, passo_=3, k=.10, ref='pes'):
    """rastro de pó de quem escorrega ou corre: uma bolota nova a cada poucos quadros"""
    k *= 1.9
    for q in range(a, b+1, passo_): t = f-q; 0 <= t < 15 and (lambda p: nuvem(T, p[0], p[1], t/30, p[2]*k, q, PO, .5, .75, 9))(C.p(f, ref, q))
def _fogo(C, f):
    """boca, espada e para onde o fogo vai depois de se partir nela, dos dois lados do herói (longe e perto da câmera)"""
    j = C.J[f]['p']; b, g_, p_ = (np.array(j[k]) for k in ('boca', 'cabo', 'ponta')); S = g_*.5+p_*.5; d = (S-b)*np.array([1, 1, 0]); d /= np.linalg.norm(d); l = np.array([-d[1], d[0], 0]); c = np.array(C.J[f]['M'])[:3, 3]; l = l if (c-S)@l < 0 else -l; h = np.array([0, 0, 1.]); return b-d*.42+h*.05, S, S+l*.10-d*.15, S+d*2.6+l*1.5+h*.25, S-l*.40+d*.05-h*.35, S+d*2.5-l*1.15-h*.80
def tr_luta(T, f, C):
    for q in range(87, 104):
        t = f-q
        if 0 <= t < 18: B = C.J[q]['p']['boca']; X, Y, M = C.m(f, (B[0], B[1], .03)); nuvem(T, X, Y, t/30, M*.26, 200+q, PO, .62, .9, 9)
    if not 125 <= f <= 175: return
    b, S, l0, l1, _, _ = _fogo(C, f); q = lambda v: px(cam(C.J[f]), v); B_, S_, A0, A1 = q(b), q(S), q(l0), q(l1); av = sua((f-125.5)/4)*1.12; fi = 1-1.15*sua((f-166)/8); av2 = sua((f-129)/5)*1.1; fi2 = 1-1.15*sua((f-168)/7)
    av2 > .02 and fi2 > .02 and T.jato(A0[:2], A1[:2], S_[2]*.40, S_[2]*.95, f, av2, fi2, semente=3)
    fi > .02 and T.jato(B_[:2], S_[:2], B_[2]*.10, S_[2]*.78, f, av, fi)
def ef_luta(T, f, C):
    p0 = lambda n, q: C.J[q]['p'][n]; deriva(T, C, f, 0, 9, 3); x, y, _ = C.p(f, 'heroi'); f < 14 and T.velocidade(f, x, y, 22, .22*(1-f/14), '#f2f4ff', 900)
    # 1. a mordida pega só pedra
    t = f-18
    if 0 <= t < 20: B = p0('boca', 18); ch = (B[0], B[1]-.1, .02); X, Y, M = C.m(f, ch); t < 3 and T.estrela(X, Y-M*.1, M*.34*(1-.2*t), t, 8, '#ffffff', '#ffd8a0'); [nuvem(T, X+M*dx, Y, t/30, M*.30, 60+j, PO, .7, .9, 11) for j, dx in enumerate((-.42, .05, .48))]; T.faiscas(X, Y-M*.05, t/30, 14, .7, 3); t < 8 and T.aro(X, Y, M*(.3+.26*t), 26*(1-t/8), '#fff2d8', .6*(1-t/8), .24)
    lascas(T, C, f, 18, (p0('boca', 18)[0], p0('boca', 18)[1]-.1, .05), 11); deriva(T, C, f, 24, 31, 2, .12)
    # 2. a patada
    43 <= f <= 62 and garra(T, C, f); t = f-48
    if 0 <= t < 14: pancada(T, C, f, t, 48)
    50 <= f <= 60 and T.velocidade(f, x, y, 30, .34, '#fff2e0', 620); deriva(T, C, f, 61, 71, 2, .13); lascas(T, C, f, 61, (*p0('pes', 61)[:2], .03), 7, .7)
    if 61 <= f <= 71: X, Y, M = C.p(f, 'ponta'); T.faiscas(X, Y, (f % 3)/30+.02, 9, .5, f//3, abre=2.2, rumo=-1.6)
    t = f-76; 0 <= t < 12 and (lambda q: (nuvem(T, q[0], q[1], t/30, q[2]*.07, 76, PO, .4, .9, 6), T.faiscas(q[0], q[1], t/30, 7, .4, 76)))(C.p(f, 'ponta', 76))
    # 3. o pescoço varre o piso
    lascas(T, C, f, 95, (p0('boca', 95)[0], p0('boca', 95)[1], .05), 9, .8); deriva(T, C, f, 103, 110, 2, .12)
    # 4. o fogo: puxa o ar, sopra, a espada parte a chama
    if 111 <= f < 128:
        X, Y, M = C.p(f, 'boca'); u = sua((f-111)/14); T.claro(X, Y, M*.75, '#ff7a20', .75*u); g = np.random.default_rng(5)
        for i in range(46): t0 = g.uniform(108, 122); dur = g.uniform(6, 11); k = (f-t0)/dur; a = g.uniform(0, 6.283); D = M*g.uniform(.8, 2.0); at = lambda e: (X+math.cos(a)*D*(1-e), Y+math.sin(a)*D*(1-e)*.8); 0 < k < 1 and T.risco(at(max(0, k*k-.10)), at(k*k), g.uniform(8, 18), ('#ffd257', '#ff8a2a')[i % 2], min(1, 3*k))
    if 125 <= f <= 175:
        b, S, _, _, r0, r1 = _fogo(C, f); q = lambda v: px(cam(C.J[f]), v); R0, R1, S_ = q(r0), q(r1), q(S); av2 = sua((f-129)/5)*1.1; fi2 = 1-1.15*sua((f-163)/6); av2 > .02 and fi2 > .02 and T.jato(R0[:2], R1[:2], S_[2]*.16, S_[2]*.52, f, av2, fi2, semente=9); k = min(1, max(0, f-128)/4)*min(1, max(0, 170-f)/5)
        k > 0 and (T.claro(S_[0], S_[1], S_[2]*.6, '#ffd890', .34*k), T.faiscas(S_[0], S_[1], (f % 4)/30+.01, 12, .9, f//4), T.brasas(f, 40, 4, a=.95*k)); t = f-128; 0 <= t < 3 and T.estrela(S_[0], S_[1], S_[2]*.5*(1-.25*t), t, 10)
    for q in range(134, 172, 5): t = f-q; 0 <= t < 14 and (lambda p: nuvem(T, p[0], p[1], t/30, p[2]*.19, q, PO, .45, .75, 8))(C.p(f, 'pes', q))   # empurrado para trás
    for i, q in enumerate(range(166, 181, 3)): t = f-q; 0 <= t < 20 and (lambda p: nuvem(T, p[0], p[1]-t*p[2]*.012, t/30, p[2]*(.36 if i % 2 else .20), 300+q, CINZA, .66, .7, 10))(C.p(f, 'golpe' if i % 2 else 'boca', q))
    # 5. o troco
    184 <= f <= 192 and rastro_arco(T, C, f); t = f-188; 0 <= t < 14 and pancada(T, C, f, t, 188, .95); deriva(T, C, f, 204, 211, 2, .13); lascas(T, C, f, 204, (*p0('pes', 204)[:2], .03), 7, .7)
    # 6. o rugido, e o herói arranca para o golpe final
    t = f-221
    if t >= 0: X, Y, M = C.p(f, 'boca'); T.claro(X, Y, M*.8, '#ff7a22', .55*sua(t/4)); T.velocidade(f, X, Y, 40, .42, '#fff2e0', 620); [(lambda k: k < 13 and T.aro(X, Y, M*(.30+.28*k), 24*(1-k/13), '#ffe2b8', .5*(1-k/13), .85))(t-d) for d in range(0, t+1, 5)]; T.brasas(f, 24, 8, a=.8*sua(t/4))
    t = f-232
    if 0 <= t < 16: X, Y, M = C.p(f, 'pes', 232); [nuvem(T, X+M*dx, Y, t/30, M*.27, 70+j, PO, .55, .85, 10) for j, dx in enumerate((-.18, .20))]; T.aro(X, Y, M*(.2+.20*t), 24*max(0, 1-t/8), '#fff2d8', .5*max(0, 1-t/8), .24)
def ef_salto(T, f, C):
    H_ = 18
    if 14 <= f <= 21: rastro_arco(T, C, f, 6)
    t = f-H_
    if t >= 0:
        X, Y, M = C.p(f, 'golpe', H_); t < 3 and T.estrela(X, Y, M*(.62-.10*t), t, 11); T.claro(X, Y, M*1.3, '#ffd27a', .8*(1-t/5)); T.faiscas(X, Y, (t+1)/30, 46, 1.35, 5); T.aro(X, Y, M*(.35+.36*t), 40*(1-t/6), '#fff2c8', .85*(1-t/6)); T.velocidade(f, X, Y, 40, .55*(1-t/6), '#fff6e0', 420+t*90)
    else: x, y, _ = C.p(f, 'heroi'); T.velocidade(f, x, y, 26, .20+.25*sua((f-8)/8), '#f2f4ff', 860)
def ef_cai(T, f, C):
    t = f-4
    if 0 <= t < 16: X, Y, M = C.p(f, 'pes', 4); [nuvem(T, X+M*dx, Y+M*.06, t/30, M*.13, 11+j, PO, .5, 1.2, 9) for j, dx in enumerate((-.34, .30))]
def tr_cai(T, f, C):
    t = f-11
    if t >= 0: # a cabeça bate no chão: onda de pó para os dois lados
        X, Y, M = C.m(f, (.95, 3.8, .02))
        for j in range(8): a = -1 if j % 2 else 1; k = (j//2)*.42+.35; nuvem(T, X+M*a*(k+.055*t), Y+M*.05, max(0, t-j//2)/30, M*.34, 31+j, PO, .85, 1.5, 11)
        t < 10 and T.aro(X, Y, M*(.6+.34*t), 34*(1-t/10), '#fff2d8', .6*(1-t/10), .22); T.faiscas(X, Y-M*.2, t/30, 18, 1.1, 9)
def ef_premio(T, f, C):
    q = 10; t = f-q
    if 0 <= t < 10: X, Y, M = C.p(f, 'saco', q); t < 3 and T.estrela(X, Y, M*.30, t, 9); T.faiscas(X, Y, t/30, 16, .7, 3)
    for i, t0 in enumerate((37, 42, 45, 51, 55, 60)): # flashes das câmeras, embaixo, fora do rosto
        t = f-t0
        if 0 <= t < 5: g = np.random.default_rng(i+5); x = g.uniform(90, 330) if i % 2 else g.uniform(1090, 1370); y = g.uniform(1980, 2440); r = (230, 300, 200, 110, 50)[t]; T.estrela(x, y, r, 0, 8, '#ffffff', '#dfe8ff'); T.claro(x, y, 760, '#e6ecff', .55*(1-t/5))
    for i in range(3): X, Y, M = C.p(f, 'saco'); a = (f*.9+i*17) % 34; a < 10 and brilho(T, X+M*(-.10, .12, .02)[i], Y+M*(-.10, -.02, .13)[i], M*.055*math.sin(math.pi*a/10))
def ef_volta(T, f, C):
    if f < 24: # as brasas correm do chão para o corpo que se refaz
        X, Y, M = C.p(f, 'peito'); u = f/24
        for i in range(90):
            g = np.random.default_rng(i); t0 = g.uniform(-14, 13); dur = g.uniform(8, 15); k = (f-t0)/dur
            if not 0 < k < 1: continue
            e = k*k; a0 = np.array(C.m(f, (g.uniform(-2.6, 4.2), g.uniform(4.4, 8.5), 0))[:2]); b0 = np.array(C.m(f, (g.normal(.9, .9), 7., g.uniform(.3, 3.4)))[:2]); no = np.array([-(b0-a0)[1], (b0-a0)[0]])*g.uniform(-.35, .35); at = lambda e: a0*(1-e)+b0*e+no*math.sin(math.pi*e); p1, p0 = at(e), at(max(0, e-.09)); T.risco(p0, p1, g.uniform(9, 22), ('#ffd257', '#ff8a2a', '#ffb040')[i % 3], min(1, (1-k)*4))
        T.claro(X, Y, M*2.4, '#ff7a22', .50*sua(u*1.6)); T.aro(X, Y+M*.5, M*(2.6-2.2*((f % 12)/12)), 16*((f % 12)/12), '#ffb060', .5, .3)
        for i, (gx, gy, al, la) in enumerate(((-1.6, 5.3, .75, .24), (-.55, 6.3, 1.45, .40), (.35, 5.6, .55, .20), (1.15, 6.6, 1.7, .46), (1.9, 5.4, .70, .25), (3.0, 6.0, 1.2, .36))): xx, yy, mm = C.m(f, (gx, gy, 0)); k = sua((f-i % 3)/9)*(1-sua((f-17-i % 3)/6)); k > .05 and T.chama(xx, yy, mm*al*k, mm*la*(.5+.5*k), f, i)
    t = f-28
    if t >= 0: # o rugido
        X, Y, M = C.p(f, 'boca'); T.claro(X, Y, M*.9, '#ff7a22', .55); T.velocidade(f, X, Y, 46, .50*max(.25, 1-t/26), '#fff2e0', 560)
        for d in range(0, t+1, 5): k = t-d; k < 13 and T.aro(X, Y, M*(.35+.30*k), 26*(1-k/13), '#ffe2b8', .5*(1-k/13), .85)
        T.brasas(f, 34, 8, a=.9); T.faiscas(X, Y+M*.15, (t % 9)/30, 14, .8, t//9)
def ef_limpa(T, f, C):
    for b in (-4, 23): # poeira da varrida
        for j in (9, 12, 15): i = f-b-j; 0 <= i < 18 and b+j >= 0 and (lambda q: nuvem(T, q[0], q[1]-6, i/30, q[2]*.085, 90+b+j))(C.p(f, 'vassoura', b+j))
    if f > 89: X, Y, M = C.p(f, 'olho'); T.claro(X, Y, M*.45, '#ffb030', .55*sua((f-89)/8))
def chuva(T, f, a=.55):
    g = np.random.default_rng(3)
    for i in range(170): v = g.uniform(150, 230); l = g.uniform(70, 170); x = g.uniform(-200, W); y = (g.uniform(0, H+300)+f*v) % (H+300)-200; z = g.uniform(.4, 1.); T.risco((x+y*.10, y), (x+y*.10+l*.10, y+l), 7*z, '#dfe6ff', a*z)
def ventania(T, f):
    g = np.random.default_rng(8)
    for i in range(60): v = g.uniform(26, 60); x = (g.uniform(0, W+400)+f*v) % (W+400)-200; y = g.uniform(200, H)+60*math.sin(f*.3+i); r = g.uniform(16, 52); a = f*.4+i; c, s = math.cos(a), math.sin(a); T.poli([(x+c*r, y+s*r), (x-s*r*.45, y+c*r*.45*math.cos(a*1.3)), (x-c*r, y-s*r), (x+s*r*.45, y-c*r*.45*math.cos(a*1.3))], ('#f0852a', '#ffb23c', '#d8501e')[i % 3])
def ef_dia1(T, f, C): ef_salto(T, f, C)
def ef_dia2(T, f, C): ef_salto(T, f, C); chuva(T, f)
def ef_dia3(T, f, C): ef_salto(T, f, C); ventania(T, f)
# ---------------------------------------------------------------- cor do dia de cada corte: (cenário com sol, sem sol, sombra) → cenário; e o tom da gente
def outono(im):
    """troca o verde da mata por laranja, sem mexer em pedra nem céu"""
    v = np.clip((im[..., 1]-np.maximum(im[..., 0], im[..., 2])*.98)*9, 0, 1)[..., None]; l = im.max(-1, keepdims=True); o = np.concatenate([l*1.12, l*.60, l*.16], -1); return im*(1-v*.92)+o*v*.92
def ceu(corte, im, so, V):
    if corte == 'dia2': c = so*.80+im*.10; l = c.mean(-1, keepdims=True); return (c*.62+l*.38)*np.array([.66, .78, 1.02], np.float32), (.66, .74, .94)
    r = im*V+so*(1-V)
    if corte == 'dia3': r = outono(r); l = r.mean(-1, keepdims=True); return (r*.62+l*.38*np.array([1.30, .92, .62], np.float32))*np.array([1.22, .98, .70], np.float32), (1.08, .95, .80)
    return r, (1., 1., 1.)
IMP = {'salto': (18,), 'dia1': (18,), 'luta': (48, 188)}   # quadro de impacto: dois tons, um quadro só, seguido de um quadro claro
def impacto(im, C, f):
    """quadro de impacto de anime: preto-roxo e amarelo claro, riscos saindo do golpe"""
    l = cv2.GaussianBlur(P.srg(im.clip(0, 1)).astype(np.float32)@np.array([.26, .62, .12], np.float32), (0, 0), 1.2); m = np.clip((l-.47)/.05, 0, 1)[..., None]; X, Y, M = C.p(f, 'golpe', f); d = np.hypot(PM.np.arange(W)[None]-X, np.arange(H)[:, None]-Y)/M; m = np.maximum(m, np.clip((.30-d)/.05, 0, 1)[..., None]); r = P.lin(hx('#1c0a2c').astype(np.float32))*(1-m)+P.lin(hx('#fff3c4').astype(np.float32))*m; T = Tela(); T.velocidade(f, X, Y, 70, .95, '#fff3c4', 560); T.estrela(X, Y, M*.55, 0, 12, '#ffffff', '#ff9a30'); return P.lin(T.junta(P.srg(r)).clip(0, 1))
# ---------------------------------------------------------------- texto e placas do jogo (por cima de tudo, sem desfoque)
def pop(t, d=7.): return 0. if t < 0 else 1+.30*math.exp(-t/2.2)*math.cos(t*1.2) if t < 14 else 1.
def etiqueta(T, x, y, t, tam, cor='#ffffff', fundo='#12142a', borda='#e8b84a', a=1., esc=1.):
    if a <= .01 or esc < .1: return
    tm = tam*esc; w = larg(t, tm)+tm*.9; T.caixa(x-w/2, y-tm*.72, x+w/2, y+tm*.72, 24, fundo, .90*a, borda, 5); T.texto(x, y-tm*.05, t, tm, cor, a, cont=3)
def tx_boca(T, f, C):
    for i, t0 in enumerate((74, 79)): t = f-t0; X, Y, M = C.p(f, 'ponta'); 0 <= t < 12 and grito(T, 'TOC', X+(210, 330)[i], Y+(150, 330)[i]-t*2, 120*pop(t), (8, -6)[i], min(1, (12-t)/4), ('#ffffff', '#cfe0ff'))
def tx_morto(T, f, C):
    t = f-14; X, Y, M = C.m(f, (1.5, 7.2, 3.55)); a = sua(t/6)*min(1, (64-f)/3); N = C.p(f, 'topo', 0); t >= 0 and T.bicho(min(960, max(500, X-60)), 420, 40, 'Dragão de Brasa', 0., a); t0 = Q(4.32, 'morto'); u = f-t0; 0 <= u and etiqueta(T, min(960, max(500, X-60)), 560, 'MORTO', 70, '#ffb0b0', '#4a0f1e', '#ff5a5a', a, pop(u))
def tx_olho(T, f, C):
    t0 = Q(5.41, 'olho'); t = f-t0; v = f < 34; a = sua((t+3)/6)*min(1, (50-f)/3); T.relogio(60 if v else 59, a, y=520, tam=190, alerta=not v, pulo=0 if v else math.exp(-(f-34)/4), rotulo='ELE VOLTA EM')
def tx_luta(T, f, C):
    vida = 1. if f < 188 else 1-.16*sua((f-188)/4); T.bicho(720, 420, 40, 'Dragão de Brasa', vida, sua((f-2)/6), dano=1. if 188 <= f < 200 else None)
    def num(ref, t, txt, dx, dy, tam, cor, tinta): X, Y, M = C.p(f, 'golpe', ref); T.texto(min(1080, max(330, X+dx)), Y-M*dy-t*12, txt, tam*pop(t), cor, min(1, (22-t)/6), cont=15, tinta=tinta)
    t = f-19; 0 <= t < 16 and (lambda q: grito(T, 'NHAC!', 1010, 700-t*3, 180*pop(t), 8, min(1, (16-t)/5), ('#ffffff', '#ffd0a0')))(C.p(f, 'boca', 18))
    t = f-49; 0 <= t < 22 and num(48, t, '-120', 60, .75, 170, '#ff8a80', (90, 10, 24)); t = f-189; 0 <= t < 22 and T.texto(1080, 690-t*5, '-1.600', 170*pop(t), '#fff3c4', min(1, (22-t)/6), cont=15, tinta=(120, 20, 24))
    t = f-223; 0 <= t < 17 and grito(T, 'ROOAR!', 760+8*math.sin(t*2.3)*math.exp(-t/9), 640, 210*pop(t), -5, min(1, (17-t)/5), ('#ffe2a0', '#ff6a2a'))
def tx_salto(T, f, C, barra=True):
    t = f-18
    if barra: T.bicho(720, 420, 40, 'Dragão de Brasa', .84 if t < 0 else .84*(1-sua(t/4)), dano=.84 if t >= 0 else None)   # a barra zera no golpe
    if t >= 1: X, Y, M = C.p(f, 'golpe', 18); T.texto(min(1020, X+150), Y-M*.55-t*14, '-9.999', 190*pop(t), '#fff3c4', 1., cont=16, tinta=(120, 20, 24))
def tx_cai(T, f, C): T.bicho(720, 420, 40, 'Dragão de Brasa', 0., min(1, (13-f)/4)); f >= 14 and etiqueta(T, 720, 470, 'CHEFÃO DERROTADO', 92, '#ffdc62', a=sua((f-14)/3)*min(1, (23-f)/2), esc=pop(f-14))
def tx_premio(T, f, C):
    t = f-10
    if 0 <= t < 24: X, Y, M = C.p(f, 'saco'); v = int(20000*sua(t/11)); T.texto(min(1010, X+60), Y-M*.42-t*3, '+R$ '+f'{v:,}'.replace(',', '.'), 128*pop(t), '#ffdc62', min(1, (24-t)/6), cont=13, brilho=True)
    t = f-36; t >= 0 and (T.caixa(96, 356, 402, 456, 18, '#d8283a', .96*sua(t/4)), T.bola(148, 406, 16, '#ffffff', 1. if (f//12) % 2 == 0 else .35), T.texto(262, 402, 'AO VIVO', 66, '#ffffff', sua(t/4), cont=0))
def tx_volta(T, f, C):
    z = 13-f/2.2; f < 22 and T.relogio(max(1, 3-f//7), sua((f+2)/4)*min(1, (22-f)/3), y=380, tam=180, alerta=True, pulo=math.exp(-(f % 7)/3))
    t = f-27; t >= 0 and (T.bicho(720, 430, 40, 'Dragão de Brasa', sua(t/12), sua(t/3)), 0 <= t < 20 and grito(T, 'ROOOAR!', 720+9*math.sin(t*2.3)*math.exp(-t/9), 2110+7*math.cos(t*2.9)*math.exp(-t/9), 300*pop(t), 5+2*math.sin(t*1.7)*math.exp(-t/6), min(1, (22-t)/5), ('#ffe2a0', '#ff6a2a')))
def dia(n): 
    def g(T, f, C): etiqueta(T, 720, 330, f'DIA {n}', 140, '#ffffff', a=1., esc=pop(f-1)); T.texto(720, 478, '00:00', 84, '#ff9a8a', 1., cont=8); tx_salto(T, f, C, False)
    return g
tx_dia1, tx_dia2, tx_dia3 = dia(1), dia(47), dia(112)
def tx_limpa(T, f, C):
    t0 = Q(17.44+AV, 'limpa'); t = f-t0; a = sua(t/5); s = max(0, 10-max(0, t)//30); t >= 0 and T.relogio(s, a, y=470, tam=180, alerta=True, pulo=math.exp(-(t % 30)/4), rotulo='ELE VOLTA EM')
# ---------------------------------------------------------------- junta os passes
def cenario(base, f, CA):
    """cenário pintado do quadro f, com sol e só com a luz do céu. todo quadro tem o seu desenho; os vizinhos só tiram o grão"""
    J = lambda i: cam(json.load(open(f'{base}/f{i:04d}.json'))); d = FV.junta_vizinhos(base, f, J); s = lambda x: cv2.resize(P.kuwahara(P.tira_ponto(P.srg(np.maximum(x, 0)).astype(np.float32)), 5).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1); return s(d['cor']), s(d['sem']*np.array([.96, .98, 1.10], np.float32))
def compoe(a):
    pa, corte, pl, f = a; d = f'{pa}/{pl}'; o = f'{pa}/x_{corte}'; C = Ctx(pa, pl); CA = cam(C.J[f]); base = f'{pa}/salto' if pl in ('dia2', 'dia3') else d; im, so = cenario(base, f, CA)
    up = lambda v, s: cv2.GaussianBlur(cv2.resize(cv2.medianBlur(v.astype(np.float32), 3), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), s)[..., None]; sv = cv2.imread(f'{d}/s{f:04d}.png'); hz = HZ.chao_visto(CA.M, C.J[f]['lente'], sv.shape[1], sv.shape[0]); v = sv.min(2).astype(np.float32)/255; V = np.clip((P.lin(v)/.70-.22)/.55, 0, 1); V = 1-(1-V)*hz; V = up(V, 2.6).clip(0, 1); im, tom = ceu(corte, im, so, V)
    if os.path.exists(f'{d}/b{f:04d}.png'): b = P.lin(cv2.imread(f'{d}/b{f:04d}.png').min(2).astype(np.float32)/255); b = b*hz; b = up(b, 2.2).clip(0, 1.4); im = im+(so*2.6+.05)*b*P.lin(hx({'volta': '#ff7a22', 'luta': '#ff7a22'}.get(pl, '#ffd27a')).astype(np.float32))   # luz de efeito: clareia o chão e recorta a sombra na cor dela
    le = lambda n: (lambda i: i if i.shape[0] == H else cv2.resize(i, (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1))(cv2.imread(n, -1).astype(np.float32)/255); g = le(f'{d}/g{f:04d}.png'); al = g[..., 3:]; g = np.dstack([g[..., 2::-1]*al*np.array(tom, np.float32), al])
    if os.path.exists(f'{d}/m{f:04d}.png'): m = le(f'{d}/m{f:04d}.png'); ma = m[..., 3:]; m = np.dstack([m[..., 2::-1]*ma*np.array([.70, .62, .86], np.float32)*np.array(tom, np.float32), ma]); g = m+g*(1-ma); al = g[..., 3:]
    b = cv2.resize(al[..., 0], (W//4, H//4), interpolation=cv2.INTER_AREA); b = np.roll(b, 5, 0); b = b*HZ.chao_visto(CA.M, C.J[f]['lente'], W//4, H//4); b = cv2.resize(cv2.GaussianBlur(b, (0, 0), 5.5), (W, H))[..., None]; im = im*(1-.42*b*np.array([1., 1., .82], np.float32))   # contato com o chão
    im = P.junta(im, g, W, raio=0); T = Tela()
    if 'tr_'+corte in globals() and os.path.exists(f'{d}/x{f:04d}.png'): # efeitos que nascem atrás de alguém: desenhados à parte e recortados pela silhueta
        U = Tela(); globals()['tr_'+corte](U, f, C); xf = cv2.resize(cv2.imread(f'{d}/x{f:04d}.png', -1)[..., 3].astype(np.float32)/255, (W, H), interpolation=cv2.INTER_CUBIC)[..., None].clip(0, 1); im = im*xf+U.junta(im)*(1-xf)
    E = globals().get('ef_'+corte); E and E(T, f, C); im = T.junta(im)
    if f in IMP.get(corte, ()): im = P.srg(impacto(P.lin(im.clip(0, 1)), C, f))
    os.makedirs(o, exist_ok=True); cv2.imwrite(f'{o}/c{f:04d}.jpg', (im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), [1, 98]); return f
def acaba(a):
    pa, corte, pl, f = a; o = f'{pa}/x_{corte}'; import importlib.util as iu; sp = iu.spec_from_file_location('pf', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lixo_lendario', 'prova_fim.py')); pf = iu.module_from_spec(sp); sp.loader.exec_module(pf); h = IMP.get(corte, ()); L = lambda i: P.lin(cv2.imread(f'{o}/c{i:04d}.jpg')[..., ::-1].astype(np.float32)/255).astype(np.float32) if os.path.exists(f'{o}/c{i:04d}.jpg') and (i not in h or i == f) else None
    im = L(f) if f in h else pf.borra(L(f), L(f-1), L(f+1), .40, 9, 60.); im = P.final(P.srg(im).astype(np.float32), INI[corte]+f); C = Ctx(pa, pl); T = Tela(); E = globals().get('tx_'+corte); E and f not in h and E(T, f, C); T.legenda(LEG, seg(corte, f), y=1790); im = T.texto_por_cima(T.junta(im)); cv2.imwrite(f'{o}/j{f:04d}.jpg', (im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), [1, 96]); return f
if __name__ == '__main__':
    q, pa = sys.argv[1:3]
    if q == 'lista': # ordem final dos quadros, para o ffmpeg
        L = [f'{pa}/x_{c}/j{f:04d}.jpg' for c, _, a, b in CORTES for f in range(a, b)]; fal = [x for x in L if not os.path.exists(x)]; print('quadros', len(L), 'segundos', round(len(L)/30, 2), 'faltam', len(fal), fal[:3]); open(pa+'/ordem.txt', 'w').write(''.join(f"file '{x}'\nduration {1/30:.8f}\n" for x in L)); [print(c, 'começa em', round(seg(c, a), 2)) for c, _, a, b in CORTES]; sys.exit()
    corte = sys.argv[3]; _, pl, a, b = next(c for c in CORTES if c[0] == corte); i0, i1, st = [int(x) for x in (sys.argv[4:7] or (a, b, 1))]; L = [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else [f for f in range(i0, i1, st) if a <= f < b]; cv2.setNumThreads(1); n = int(os.environ.get('NUCLEOS', 4)); t0 = time.time(); fn = compoe if q == 'compoe' else acaba
    with Pool(n) as po: [None for _ in po.imap(fn, [(pa, corte, pl, f) for f in L], chunksize=max(1, len(L)//n))]
    print('FEITO', q, corte, len(L), round(time.time()-t0, 1), flush=True)
