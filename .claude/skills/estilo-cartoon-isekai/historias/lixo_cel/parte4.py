"""MONTAGEM DA PARTE 4 (29,7 s): python3 parte4.py compoe|acaba <pasta> <corte> [i0 i1 passo] · python3 parte4.py lista <pasta>. Passes de parte4_planos.py."""
import sys, os, json, math, time, numpy as np, cv2; from multiprocessing import Pool
import abre_monta as A, dublagem as DB, parte3 as P3, oleo2d as O2; from abre_monta import nuvem, PO, CINZA, grito, pop, etiqueta, brilho, sua, deriva, W, H; from tela import Tela; from parte3 import bolha3, fogo_, IDT
CORTES = [('bolha', 'bolha', 0, 129), ('escorrega', 'escorrega', 0, 114), ('naovoltou', 'naovoltou', 0, 150), ('limpei', 'limpei', 0, 111), ('poderes', 'poderes', 0, 186), ('escolha', 'escolha', 0, 200)]
INI = {}; _t = 0
for c, _, a, b in CORTES: INI[c] = _t-a; _t += b-a
TOTAL = _t; seg = lambda c, f: (INI[c]+f)/30; A.CORTES, A.INI, A.TOTAL, A.IMP = CORTES, INI, TOTAL, {}
VOZES, FALA, FIM_ = DB.monta(DB.PARTE4); A.LEG = [(p[0][1]-.05, b, p) for p, b in zip(FALA, FIM_)]
BABA = ('#4a6a1c', '#b6d83c', '#e6f79a'); AZ, LA = '#6ad0ff', '#ff8a2a'
def manha(corte, f): return {'bolha': 0., 'escorrega': 0., 'naovoltou': sua((f-82)/56)}.get(corte, 1.)
def _pt(C, pl, q, n): # ponto de outro plano da mesma cena, para o que continua depois do corte
    if (pl, q) not in _PT: _PT[pl, q] = json.load(open(f'{A._PA}/{pl}/pontos.json'))[q]['p']
    return _PT[pl, q][n]
_PT = {}
def pocas(T, f, C):
    """poças de baba no chão, por baixo de todo mundo"""
    pE, pD = _pt(C, 'escorrega', 0, 'pataE'), _pt(C, 'escorrega', 0, 'pataD'); cr = lambda i: sua((f-6-i*5)/26) if A._CO == 'bolha' else 1.; [cr(i) > .03 and gosma(T, C, f, x, y, r*cr(i), i) for i, (x, y, r) in enumerate(((pE[0], pE[1]-.85, .50), (pD[0], pD[1]-.75, .55), (.75, 3.0, .60)))]
def baba_cai(T, f, C):
    """fios de baba que caem da boca do bicho e enchem as poças"""
    for i in range(11):
        t0 = i*3.2-3; x, y, z = C.J[max(0, int(t0))]['p']['boca']; t = (f-t0)/30; g = np.random.default_rng(60+i); q = z-.12-4.9*t*t; ox, oy = g.uniform(-.22, .22), g.uniform(-.55, -.1)
        if t < 0: continue
        if q > .03: X, Y, M = C.m(f, (x+ox, y+oy, q)); X0, Y0, _ = C.m(f, (x+ox, y+oy, q+.10+.9*t)); T.risco((X0, Y0), (X, Y), M*.050+5, BABA[0]); T.risco((X0, Y0), (X, Y), M*.050, BABA[1]); T.bola(X, Y, M*.040+3, BABA[0]); T.bola(X, Y, M*.040, BABA[1]); T.bola(X-M*.012, Y-M*.012, M*.011, BABA[2])
        else:
            u = t-math.sqrt(max(0, z-.15)/4.9); X, Y, M = C.m(f, (x+ox, y+oy, .02))
            if u < .2: [T.bola(X+a*M*(.10+.9*u), Y-M*(1.3*u-6*u*u)*(1+.3*a*a), M*.022, BABA[1]) for a in (-1, -.4, .5, 1.1)]
def ceu4(corte, im, so, V):
    """a mata clareia depois do zero: luz mais quente e alta"""
    u = manha(corte, A._f)
    if corte in ('bolha', 'escorrega', 'naovoltou'): T = Tela(); pocas(T, A._f, A._C); im, so = T.junta(im), T.junta(so)
    r = im*V+so*(1-V); q = np.array([1.20, 1.06, .84], np.float32); return r*(1+(q*1.10-1)*u), tuple(1+(np.array([1.08, 1.02, .93])-1)*u)
def raios_sol(T, f, u):
    """feixes dourados e poeira de luz que descem da copa"""
    if u < .02: return
    for i, (x, w, a) in enumerate(((150, 110, .15), (480, 70, .11), (860, 150, .14), (1240, 90, .12))): d = 40*math.sin(f*.02+i*1.7); T.poli([(x+d-w*.5, -40), (x+d+w*.5, -40), (x+d-520+w*1.7, H*.80), (x+d-520-w*1.3, H*.80)], '#ffe9a8', a*u, 26.)
    g = np.random.default_rng(12)
    for i in range(26): x = (g.uniform(0, W)+f*g.uniform(-1.4, .6)) % W; y = (g.uniform(0, H)+f*g.uniform(.4, 2.0)) % H; T.bola(x, y, g.uniform(3, 9), '#fff2b8', u*(.45+.35*math.sin(f*.16+i)))
def borboletas(T, f, u, n=4, sem=1):
    g = np.random.default_rng(sem)
    for i in range(n): x = g.uniform(100, W-100)+150*math.sin(f*.031+i*2)+f*g.uniform(-1.5, 1.5); y = g.uniform(260, 1100)+70*math.sin(f*.11+i); a = abs(math.sin(f*.55+i)); r = 26*u; c = ('#ffd257', '#ff9ac0', '#8ad4ff')[i % 3]; r > 3 and [T.poli([(x, y), (x+s*r*1.5*a, y-r*1.2), (x+s*r*1.8*a, y-r*.1), (x+s*r*1.1*a, y+r*.8)], c) for s in (-1, 1)]
def osso(T, p, u, e): d = (u-p)/max(np.hypot(*(u-p)), 1e-3); n = np.array([-d[1], d[0]])*e*.5; T.poli([p+n, u+n*.4, u-n*.4, p-n], '#ffffff')
def asinha(T, X, Y, r, f, cor=(AZ, '#eaf8ff', '#1f4f9a')):
    """ícone das asas: duas asas de luz que batem"""
    a = .90+.12*math.sin(f*.45); r = r*1.30; Y = Y+r*.08; D = ((1.22, -.42), (1.02, .22), (.56, .58)); W_ = (.40, -.78)
    for s in (-1, 1):
        q = lambda L: np.array(L, float)*[s*a*r, r]+[X, Y]; L = q([(.02, .02), (.18, -.40), W_, (.80, -.72), D[0], (.98, -.10), D[1], (.68, .18), D[2], (.34, .26), (.05, .40)]); [T.poli(L+[math.cos(t)*r*.075, math.sin(t)*r*.075], cor[2]) for t in np.arange(0, 6.28, .3)]; T.poli(L, cor[0]); T.poli(q([(.10, -.10), (.38, -.62), (.78, -.58), (1.02, -.38), (.70, -.28), (.34, .02)]), cor[1], .55)
        for d in D: p, u = q([W_, d]); osso(T, p, u, r*.045)
        p, u = q([(.03, .20), W_]); osso(T, p, u, r*.075)
def orbe(T, f, X, Y, M, qual, k=1.):
    if k < .03: return
    r = M*.098*k; T.claro(X, Y, r*2.3, LA if qual == 'fogo' else AZ, .42); T.aro(X, Y, r*(1.45+.06*math.sin(f*.3)), 7, '#ffe2a0' if qual == 'fogo' else '#e2f6ff', .8); fogo_(T, X, Y+r*.62, r*2.0, r*.62, f, 1) if qual == 'fogo' else asinha(T, X, Y+r*.10, r*.98, f)
    for i in range(6): a = f*.13+i*1.047; T.bola(X+math.cos(a)*r*1.45, Y+math.sin(a)*r*1.45, 5, '#ffd257' if qual == 'fogo' else '#e2f6ff', .8)
def cauda_luz(T, f, C, nome, a, cor):
    K = np.array([C.p(f, nome, q)[:3] for q in range(max(a, f-9), f+1)])
    if len(K) > 3 and np.hypot(*(K[-1, :2]-K[0, :2])) > 40: d = np.gradient(K[:, :2], axis=0); d /= np.maximum(np.hypot(*d.T)[:, None], 1e-3); n = np.stack([-d[:, 1], d[:, 0]], 1)*(np.linspace(0, 1, len(K))**1.2*K[-1, 2]*.07)[:, None]; [T.poli(np.concatenate([K[:, :2]+n*e, (K[:, :2]-n*e)[::-1]]), c, al, 3.) for e, c, al in ((1., cor, .55), (.45, '#ffffff', .75))]
def gosma(T, C, f, x, y, r, sem=0):
    X, Y, M = C.m(f, (x, y, 0)); g = np.random.default_rng(sem)
    if M <= 0: return
    h = g.uniform(0, 6.283, 4); w = lambda a: 1+.10*math.sin(2*a+h[0])+.08*math.sin(3*a+h[1])+.05*math.sin(5*a+h[2])   # borda redonda, com lóbulos
    P = [(X+math.cos(a)*M*r*w(a), Y+math.sin(a)*M*r*.26*w(a)) for a in np.linspace(0, 6.283, 72, endpoint=False)]; c = np.mean(P, 0); T.poli(c+(np.array(P)-c)*1.06+[0, 3], BABA[0]); T.poli(P, BABA[1], .95); T.bola(X-M*r*.3, Y-M*r*.06, M*r*.05, BABA[2], .9, rx=M*r*.32)
def ef_bolha(T, f, C):
    f < 50 and baba_cai(T, f, C)
    u = sua((f-10)/42)*(1-sua((f-86)/6)); X, Y, M = C.p(f, 'peito'); T.claro(X, Y, M*1.1, '#ff7a22', .55*u); X, Y, M = C.p(f, 'boca'); T.claro(X, Y, M*.7, '#ff9a30', .75*u)
    if 14 <= f < 86:
        g = np.random.default_rng(5)
        for i in range(60): t0 = g.uniform(12, 78); dur = g.uniform(7, 13); k = (f-t0)/dur; an = g.uniform(0, 6.283); D = M*g.uniform(.8, 2.); at = lambda e: (X+math.cos(an)*D*(1-e), Y+math.sin(an)*D*(1-e)*.8); 0 < k < 1 and T.risco(at(max(0, k*k-.10)), at(k*k), g.uniform(8, 18), ('#ffd257', '#ff8a2a')[i % 2], min(1, 3*k))
        [bolha3(T, C, f, q, C.J[q]['p']['balde'], 2, q, 1., 40, .6) for q in range(0, 84, 8)]
    if f >= 88:
        p = C.J[90]['p']['boca']; [bolha3(T, C, f, 88+q, (p[0], p[1]-.15, p[2]), 7, 200+q, 4.2-.05*q, 60, 1.9) for q in range(0, 40, 5)]; [bolha3(T, C, f, 88+q, (p[0], p[1]-.1, p[2]), 8, 300+q, 1.6, 50, 2.2) for q in range(0, 40, 4)]; t = f-88; t < 10 and T.velocidade(f, X, Y, 34, .4*(1-t/10), '#eaf6ff', 600)
def ef_escorrega(T, f, C):
    p = _pt(C, 'bolha', 90, 'boca')   # as bolhas do sopro continuam no ar depois do corte
    for q in range(0, 40, 4): bolha3(T, C, f, 88+q-129, (p[0], p[1]-.1, p[2]), 8, 300+q, 1.6, 50, 2.2); q % 5 == 0 and bolha3(T, C, f, 88+q-129, (p[0], p[1]-.15, p[2]), 7, 200+q, 4.2-.05*q, 60, 1.9)
    for a, b, n in ((16, 24, 'pataE'), (27, 36, 'pataD')): # a pata foge: riscos e respingos
        if a <= f < b+6:
            X, Y, M = C.p(f, n); [T.risco((X+(k-.5)*M*.35, Y+M*.04*k), (X+(k-.5)*M*.75, Y+M*.10*k), 15, BABA[2], .8) for k in (0, .5, 1)]; g = np.random.default_rng(a); t = (f-a)/30
            for i in range(14): v = g.normal(0, 1, 2); p = C.J[a+3]['p'][n]; z = (g.uniform(.8, 2.2))*t-5*t*t; q = C.m(f, (p[0]+v[0]*t*1.6, p[1]+v[1]*t*1.2, max(0, z)+.02)); z > 0 and (T.bola(q[0], q[1], q[2]*.035+4, BABA[0]), T.bola(q[0], q[1], q[2]*.035, BABA[1]))
    [bolha3(T, C, f, q, C.J[min(q, 113)]['p']['boca'], 3, 40+q, 1.6, 54, 1.) for q in range(0, 100, 7)]; t = f-42
    if t >= 0:
        X, Y, M = C.p(f, 'golpe', 44)
        for j in range(8): a = -1 if j % 2 else 1; k = (j//2)*.42+.35; nuvem(T, X+M*a*(k+.055*t), Y+M*.25, max(0, t-j//2)/30, M*.30, 31+j, PO, .85, 1.5, 11)
        t < 10 and T.aro(X, Y+M*.2, M*(.6+.34*t), 34*(1-t/10), '#fff2d8', .6*(1-t/10), .22); t < 3 and T.estrela(X, Y+M*.15, M*.5*(1-.2*t), t, 10, '#ffffff', '#d8f08a')
    t = f-92; t >= 0 and [T.bola(*(lambda p: (p[0]+40*math.sin(t*.2+i), p[1]-t*(5+i % 4)*2.2, max(2, 11-t*.3)))(C.m(f, (.9+.25*(i % 5-2), 3.4+.3*(i % 3), .6))), '#ffd257', .8) for i in range(14)]
def ef_naovoltou(T, f, C):
    raios_sol(T, f, manha('naovoltou', f)); borboletas(T, f, sua((f-104)/14), 4); [bolha3(T, C, f, q, (.9, 4.0, .9), 2, 20+q, 1.4, 60, .8) for q in range(0, 140, 12)]; ronca(T, C, f)
def ronca(T, C, f):
    """bolha de sono na narina: cresce e murcha no ritmo da respiração"""
    X, Y, M = C.p(f, 'nariz'); r = M*(.05+.10*(.5-.5*math.cos(f*.0924*2))); T.bolha(X+M*.10, Y+r*.55, r, f, .95)
def ef_limpei(T, f, C):
    raios_sol(T, f, 1.); ronca(T, C, f); borboletas(T, f, 1., 3, 4); X, Y, M = C.p(f, 'mao')
    for q in (10, 18, 26): t = f-q; 0 <= t < 14 and (lambda p: (nuvem(T, p[0], p[1], t/30, p[2]*.075, q, CINZA, .5, .8, 8), t < 3 and T.estrela(p[0], p[1], p[2]*.10, t, 7, '#ffffff', '#ffe6a0')))(C.p(f, 'mao', q))
    for i, (t0, x, y, z) in enumerate(((40, 1.5, 6.0, 2.4), (52, .4, 6.6, 2.9), (63, 1.9, 4.9, 1.6), (80, 1.2, 5.6, 2.2), (92, .8, 6.8, 2.7))): t = f-t0; p = C.m(f, (x, y, z)); 0 <= t < 16 and p[2] > 0 and brilho(T, p[0], p[1], p[2]*.26*math.sin(math.pi*(t+1)/17))
ATRAS = 60   # até aqui as luzes voam atrás dela: recortadas pela silhueta (palco xfrente)
def tr_poderes(T, f, C): f < ATRAS and luzes(T, f, C)
def ef_poderes(T, f, C): raios_sol(T, f, .9); ronca(T, C, f); f >= ATRAS and luzes(T, f, C)
def luzes(T, f, C):
    a, c = 22, 84; k = sua((f-a)/10)
    if f < a+16: X, Y, M = C.m(f, (.9, 4.6, 1.3)); T.claro(X, Y, M*1.2, '#fff2c0', .7*sua((f-6)/14)*(1-sua((f-a)/16)))
    if f >= a:
        P_ = {n: C.p(f, n) for n in ('fogo', 'asas')}; f < c+6 and (cauda_luz(T, f, C, 'fogo', a, LA), cauda_luz(T, f, C, 'asas', a, AZ)); esc = {n: k*(1+(.30*math.exp(-(f-c)/5)*math.cos((f-c)*.7) if f >= c else 0)+(.28*sua((f-t0)/7)*(1-sua((f-t0-24)/6)))) for n, t0 in (('asas', 154), ('fogo', 126))}
        for n in ('fogo', 'asas'): orbe(T, f, *P_[n], n, esc[n]); t = f-c; 0 <= t < 10 and T.aro(P_[n][0], P_[n][1], P_[n][2]*(.12+.07*t), 20*(1-t/10), '#ffffff', .8*(1-t/10)); 0 <= t < 12 and T.faiscas(P_[n][0], P_[n][1], t/30, 16, .5, 3)
def tr_ladoa(T, f, C):
    """ferro derretido: pinga e empoça por trás dela"""
    for i in range(6): # cada barra: brasa no topo derretido, fio de ferro que escorre, poça
        x, y, m = C.p(f, f'b{i}'); bx, by, bm = C.m(f, (float(np.linspace(-1.25, 1.25, 6)[i]), -4.6, .02)); q = sua((f-14-abs(i-2)*3)/14)
        if q < .03 or m <= 0: continue
        z0 = C.m(f, (float(np.linspace(-1.25, 1.25, 6)[i]), -4.6, 1.35 if f < 30 else max(.02, 1.35-.02*(f-30)))); T.claro(z0[0], z0[1], m*.42, '#ff8a2a', .55*q); r = bm*(.10+.12*sua((f-30)/50))*q; T.bola(bx, by, r*.34+4, '#7a1c10', .95, rx=r+6); T.bola(bx, by, r*.34, '#ff9a2e', 1., rx=r); T.bola(bx, by, r*.16, '#fff0b0', 1., rx=r*.6)
        for j in range(3): k = ((f*.045+j*.33+i*.17) % 1); yy = z0[1]+(by-z0[1])*k**1.7; f > 18 and yy < by-6 and (T.risco((z0[0]+m*.012*(j-1), yy-m*.10), (z0[0]+m*.012*(j-1), yy), m*.045, '#ff7a1c'), T.bola(z0[0]+m*.012*(j-1), yy, m*.018, '#ffe08a'))
    v = sua((f-60)/10)
    if v > .03: x, y, m = C.p(f, 'saco'); [fogo_(T, x+dx*m, y+m*.20, m*al*v, m*.13, f, i) for i, (dx, al) in enumerate(((-.22, .72), (.24, .80), (.02, 1.05)))]   # labareda grande atrás do saco
def ef_ladoa(T, f, C):
    X, Y, M = C.p(f, 'mao'); fora = f > 70; u = sua((f-6)/14); T.claro(X, Y, M*.42, LA, .38)
    f < 76 and (fogo_(T, X, Y+M*.06, M*.34, M*.085, f, 2), T.faiscas(X, Y, (f % 5)/30, 7, .4, f//5)); v = sua((f-60)/10)
    if v > .03:
        x, y, m = C.p(f, 'saco'); g, gy = x, C.m(f, (.30, -2.6, 0))[1]; T.claro(x, y, m*.9, LA, .28*v); [fogo_(T, x+dx*m, y+m*dy, m*al*v, m*w, f, i+4) for i, (dx, dy, al, w) in enumerate(((-.19, .27, .24, .075), (.12, .30, .17, .07), (.07, -.20, .30, .06)))]; T.brasas(f, 26, 5, a=v)
        for q in range(64, 119, 6): t = f-q; 0 <= t < 30 and nuvem(T, x+m*.1*math.sin(q), y-m*(.55+.028*t), t/30, m*.17, q, CINZA, 1.0, .55, 8)
        for i in range(5): t = f-74-i*8; g_ = np.random.default_rng(i); 0 <= t < 34 and (lambda xx, yy, a: T.poli([(xx+math.cos(a)*34, yy+math.sin(a)*16), (xx-math.sin(a)*20, yy+math.cos(a)*14), (xx-math.cos(a)*34, yy-math.sin(a)*16), (xx+math.sin(a)*20, yy-math.cos(a)*14)], '#8fd08a' if t < 18 else '#5a4a4a'))(x+g_.uniform(-140, 140)+8*math.sin(t*.4+i)*4, y-m*.3-t*15, t*.3+i)   # notas de dinheiro subindo
def ef_ladob(T, f, C):
    X, Y, M = C.p(f, 'nina'); T.claro(X, Y+M*.3, M*1.3, AZ, .10); g = np.random.default_rng(4)
    for i in range(30): t0 = g.uniform(0, 115); t = f-t0; q = int(max(0, t0)); p = C.p(f, 'nina', q); 0 <= t < 26 and p[2] > 0 and T.bola(p[0]+g.normal(0, .35)*p[2], p[1]+p[2]*(.4+.02*t), 9*(1-t/26)+2, '#dff4ff', .85)
    for i, (x, d) in enumerate(((130, 0), (420, 7), (740, 3), (1080, 9), (1340, 5))): # celulares que sobem
        u = sua((f-70-d)/9)
        if u <= 0: continue
        y = H+260-u*(520+60*(i % 2))+8*math.sin(f*.2+i); a = .10*math.sin(i*2.1); c_, s_ = math.cos(a), math.sin(a); R = lambda L: [(x+px*c_-py*s_, y+px*s_+py*c_) for px, py in L]; T.poli(R([(-46, 120), (60, 110), (90, 620), (-90, 620)]), '#20163a'); T.poli(R([(-104, -186), (104, -186), (104, 176), (-104, 176)]), '#120c24'); T.poli(R([(-90, -166), (90, -166), (90, 156), (-90, 156)]), '#8fb4ff'); asinha(T, *R([(0, -10)])[0], 62, f+i*3, ('#ffffff', '#ffffff', '#4a72d8')); [T.bola(*R([(-108, 40+36*k)])[0], 22, '#2c2050') for k in range(4)]; T.bola(*R([(66, -146)])[0], 9, '#ff4a4a')
        t = (f-82-d*3) % 26; f > 82+d*3 and t < 4 and (T.estrela(*R([(-60, -150)])[0], (190, 240, 140, 70)[t], 0, 8, '#ffffff', '#dfe8ff'), T.claro(x, y-150, 600, '#e6ecff', .4*(1-t/4)))
def ef_escolha(T, f, C): raios_sol(T, f, .9); ronca(T, C, f); d = destaque(f); [orbe(T, f, *ao_lado(C, f, n, 1+.30*k), n, 1+.30*k) for n, k in (('fogo', d[0]), ('asas', d[1]))]
def ao_lado(C, f, n, k): # a bola nunca tapa o rosto de quem fala
    X, Y, M = C.p(f, n); x, _, m = C.p(f, 'nina'); e = m*.150+M*.098*k*1.45*.88; return (min(X, x-e) if n == 'fogo' else max(X, x+e)), Y, M
def aproxima(o, f): # o corte entra de perto, no rosto, e a câmera recua até mostrar os dois poderes
    z = 1+.24*(1-sua((f-6)/26))
    if z > 1.001: i = cv2.imread(o); x, y, _ = A._C.p(f, 'nina'); cv2.imwrite(o, cv2.warpAffine(i, np.float32([[z, 0, x*(1-z)], [0, z, (y+60)*(1-z)]]), (W, H), flags=cv2.INTER_LANCZOS4), [1, 98])
def destaque(f):
    """qual lado está aceso: fogo quando ela diz fogo, asas quando diz asas, depois um de cada vez"""
    on = lambda a, b: sua((f-a)/5)*(1-sua((f-b)/5)); return on(28, 48)+sum(on(a, a+24) for a in (106, 154)), on(50, 74)+sum(on(a, a+24) for a in (130, 178))
def cartao(T, x, y, letra, nome, cor, k, f, qual, tam=1., aceso=0.):
    if k <= .03: return
    e = k*tam*(1+.07*aceso); w, h = 300*e, 128*e; aceso > .05 and T.claro(x, y, 420*e, cor, .45*aceso); T.caixa(x-w-10, y-h-10, x+w+10, y+h+10, 40*e, cor, min(1, .55+.45*aceso)); T.caixa(x-w, y-h, x+w, y+h, 34*e, '#12142a', .96); T.caixa(x-w+20*e, y-72*e, x-w+164*e, y+72*e, 71*e, cor, 1.); T.texto(x-w+92*e, y-6*e, letra, 112*e, '#ffffff', cont=4); T.texto(x+80*e, y+2*e, nome, 112*e, '#ffffff' if aceso < .5 else cor, cont=4)
def tx_bolha(T, f, C): t = f-90; 0 <= t < 24 and grito(T, 'BLUP!', 720+14*math.sin(t*1.7)*math.exp(-t/9), 560, 280*pop(t), -5, min(1, (24-t)/6), ('#ffffff', '#a8dcff')); t = f-24; 0 <= t < 40 and grito(T, 'HRRRR', 720+6*math.sin(t*2.9), 480, 170*pop(t), 4, min(1, (40-t)/8), ('#ffe2a0', '#ff6a2a'))
def tx_escorrega(T, f, C):
    for a, x, y in ((17, 420, 700), (28, 1010, 830)): t = f-a; 0 <= t < 13 and grito(T, 'VUPT', x, y-t*4, 150*pop(t), (-8, 7)[a > 20], min(1, (13-t)/4), ('#ffffff', '#d8f08a'))
    t = f-43; 0 <= t < 26 and grito(T, 'TUUM!', 720+12*math.sin(t*2.3)*math.exp(-t/7), 520+9*math.cos(t*2.9)*math.exp(-t/7), 300*pop(t), -5, min(1, (26-t)/6), ('#ffffff', '#ffd0a0')); t = f-94; t >= 0 and T.bicho(720, 400, 40, 'Dragão de Brasa', 0., sua(t/6))
def tx_naovoltou(T, f, C):
    z = 74; k = max(0, math.ceil((z-f)/30)); fr = (k*30-(z-f)) if f < z else f-z; q = f-108
    if q < 0: pisca = 1. if f < z else (.35 if (f//4) % 2 else 1.) if f < z+16 else 1.; T.relogio(k, pisca, y=420, tam=190, alerta=True, pulo=math.exp(-max(0, fr)/4), rotulo='ELE VOLTA EM')
    else: cai = .5*q*q*2.6; cai < 900 and T.relogio(0, max(0, 1-q/16), y=420+cai, tam=190*(1-.01*q), alerta=False, rotulo=''); etiqueta(T, 720, 430, 'NÃO VOLTOU', 128, '#d4f25a', a=sua((q-3)/4), esc=pop(q-3))
def tx_limpei(T, f, C): t = f-70; t >= 0 and etiqueta(T, 720, 330, 'CHEFÃO LIMPO · 1ª VEZ', 92, '#ffdc62', a=sua(t/4)*min(1, (111-f)/3), esc=pop(t))
def tx_poderes(T, f, C):
    t = f-96; t >= 0 and etiqueta(T, 720, 330, '2 PODERES', 116, '#ffdc62', a=sua(t/4)*(1-sua((f-116)/5)), esc=pop(t)); [cartao(T, 720, 380, *q, sua((f-a)/5)*(1-sua((f-b)/5)), f, None, .92, 1.) for a, b, q in ((124, 150, ('A', 'FOGO', LA)), (154, 183, ('B', 'ASAS', AZ)))]
def tx_ladoa(T, f, C): cartao(T, 720, 360, 'A', 'FOGO', LA, sua((f+2)/5), f, None, .92, 1.)
def tx_ladob(T, f, C): cartao(T, 720, 360, 'B', 'ASAS', AZ, sua((f+2)/5), f, None, .92, 1.); t = f-78; t >= 0 and (T.caixa(70, 310, 376, 410, 18, '#d8283a', .96*sua(t/4)), T.bola(122, 360, 16, '#ffffff', 1. if (f//12) % 2 == 0 else .35), T.texto(236, 356, 'AO VIVO', 66, '#ffffff', sua(t/4), cont=0))
def tx_escolha(T, f, C): d = destaque(f); cartao(T, 380, 420, 'A', 'FOGO', LA, sua((f-26)/5), f, None, .95, d[0]); cartao(T, 1060, 420, 'B', 'ASAS', AZ, sua((f-48)/5), f, None, .95, d[1]); t = f-80; t >= 0 and etiqueta(T, 720, 2130, 'COMENTA  A  OU  B', 116, '#ffdc62', a=sua(t/5), esc=pop(t)*(1+.02*math.sin(f*.25)))
for k, v in list(globals().items()):
    if k[:3] in ('ef_', 'tx_', 'tr_'): setattr(A, k, v)
A.ceu = ceu4; _comp = A.compoe
def compoe(a): A._f, A._PA, A._CO, A._C = a[3], a[0], a[1], A.Ctx(a[0], a[2]); r = _comp(a); a[1] == 'escolha' and aproxima(f'{a[0]}/x_escolha/c{a[3]:04d}.jpg', a[3]); return r
if __name__ == '__main__':
    q, pa = sys.argv[1:3]
    if q == 'lista': L = [f'{pa}/x_{c}/j{f:04d}.jpg' for c, _, a, b in CORTES for f in range(a, b)]; fal = [x for x in L if not os.path.exists(x)]; print('quadros', len(L), 'segundos', round(len(L)/30, 2), 'faltam', len(fal), fal[:3]); open(pa+'/ordem4.txt', 'w').write('\n'.join(L)); [print(c, 'começa em', round(seg(c, a), 2)) for c, _, a, b in CORTES]; sys.exit()
    corte = sys.argv[3]; _, pl, a, b = next(c for c in CORTES if c[0] == corte); i0, i1, st = [int(x) for x in (sys.argv[4:7] or (a, b, 1))]; L = [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else [f for f in range(i0, i1, st) if a <= f < b]; cv2.setNumThreads(1); n = int(os.environ.get('NUCLEOS', 4)); t0 = time.time(); fn = compoe if q == 'compoe' else A.acaba
    with Pool(n) as po: [None for _ in po.imap(fn, [(pa, corte, pl, f) for f in L], chunksize=max(1, len(L)//n))]
    print('FEITO', q, corte, len(L), round(time.time()-t0, 1), flush=True)
