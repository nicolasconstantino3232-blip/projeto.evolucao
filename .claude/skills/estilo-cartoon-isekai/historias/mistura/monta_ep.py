"""MONTAGEM DAS CENAS NOVAS DO EPISÓDIO 1: python3 monta_ep.py compoe|acaba <pasta> <cena> · mesma receita do refeitório, mais a luz de filme:
contorno de sol na gente, sombra de contato, raios na poeira, ar que esfria ao longe e brilho em volta do que emite luz"""
import monta_cena as MC; from monta_cena import *; from prova_monta import grito, nuvem
NOVAS = ('gancho', 'parede', 'toque', 'cola', 'tenta', 'sentenca', 'fera', 'luta', 'nada', 'corre', 'maos', 'onda', 'troca', 'placa', 'escolha')
for _c in NOVAS: # cena com nome igual ao de Lixo Lendário não herda efeito de lá
    [globals().pop(p+_c, None) for p in ('tr_', 'ef_', 'tx_')]; [vars(A).pop(p+_c, None) for p in ('tr_', 'ef_', 'tx_')]; A.IMP.pop(_c, None)
MC.FOCO.update(gancho=(9., 30., 4.5), parede=(7., 16., 4.), toque=(2.6, 7., 6.), cola=(2.6, 7., 6.), tenta=(2.6, 7., 6.), sentenca=(2.6, 5., 9.), fera=(16., 40., 4.), luta=(14., 34., 4.5), nada=(9., 26., 5.), corre=(8., 24., 6.), maos=(4., 14., 9.), onda=(16., 40., 3.5), troca=(4., 16., 8.), placa=(3., 9., 6.), escolha=(5., 18., 7.))
SOL = dict(parede=((-.55, -.80), '#ffe2b0', .55), escolha=((.6, -.7), '#a8b8ff', .60)); [SOL.setdefault(c, SOL['parede']) for c in ('toque', 'cola', 'tenta', 'sentenca', 'placa')]; SOL0 = ((-.62, -.72), '#ffd894', .75)   # de onde vem o contorno na tela, cor e força
def contorno(g, c):
    """fio de sol na borda da gente que olha para a luz"""
    (dx, dy), cor, k = SOL.get(c, SOL0); w, h = W//2, H//2; a = cv2.resize(g[..., 3], (w, h), interpolation=cv2.INTER_AREA); m = np.float32([[1, 0, -dx*9], [0, 1, -dy*9]]); b = cv2.GaussianBlur(cv2.warpAffine(a, m, (w, h), borderMode=cv2.BORDER_REPLICATE), (0, 0), 2.2); r = cv2.resize(np.clip(a-b, 0, 1), (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1)[..., None]*g[..., 3:]; claro = P.lin(hx(cor).astype(np.float32)); l = P.lin(np.clip(g[..., :3], 0, 1).astype(np.float32)); return np.dstack([P.srg(l+(claro*(.25+l*1.6))*r*k).clip(0, 1), g[..., 3]])
def raios(im, z, c, f):
    """fachos largos e macios, só onde há profundidade; andam devagar"""
    if c == 'escolha': return im
    y, x = np.mgrid[0:H//8, 0:W//8].astype(np.float32); u = (x*.80+y*.46)/(W//8); r = (.5+.5*np.sin(u*9.2+f*.006))*(.5+.5*np.sin(u*4.1+1.3-f*.004)); r = np.clip(r-.32, 0, 1)*np.clip(1.15-y/(H//8), 0, 1); p = np.clip(cv2.resize(np.clip(z, 0, 60).astype(np.float32), (W//8, H//8))/26, .15, 1); k = cv2.resize(cv2.GaussianBlur(r*p, (0, 0), 3), (W, H))[..., None]; return 1-(1-im)*(1-k*.42*hx('#ffe0a0').astype(np.float32))
PO_P = ('#a8744c', '#d8a470', '#f4d2a0'); LAMA = ('#5a3424', '#8a5a3c', '#b8824e'); GR = ('#8a6424', '#e0b450', '#fbe6a0'); VD = ('#3a96c8', '#9fe6f4', '#ffffff')
CE = dict(fogo=('#ff7a22', '#ffe08a'), som=('#ff5aa0', '#ffd8ea'), gravidade=('#8a5aff', '#e0d0ff'), cola=('#f0e8d0', '#ffffff'), gelo=('#6ac8ff', '#f0fbff'), planta=('#5ac84a', '#dcff9a'), areia=('#e0a83a', '#fff0b8'))
def pe_de_po(T, C, f, t0, xyz, r=.35, n=3, cor=PO_P, dur=.75, sem=0):
    t = f-t0
    if 0 <= t < dur*30: X, Y, M = C.m(f, xyz); [nuvem(T, X+M*r*(j-(n-1)/2)*1.1, Y+M*.02, t/30, M*r*(.8+.3*(j % 2)), 7*t0+j+sem, cor, dur, .9, 10) for j in range(n)]
def pedras(T, C, f, t0, xyz, n=12, k=1., cor=PO_P):
    """lascas do piso e pelotas de lama: sobem girando e caem com peso"""
    t = (f-t0)/30
    if not 0 <= t < .9: return
    g = np.random.default_rng(t0*3+1)
    for i in range(n):
        v = np.array([g.uniform(-2.6, 2.6), g.uniform(-2.4, 1.4), g.uniform(2.6, 6.4)])*k; r_ = g.uniform(.03, .11)*k; a = g.uniform(0, 6)+t*g.uniform(-9, 9); p = np.array(xyz)+v*t+np.array([0, 0, -5.6*t*t])
        if p[2] < 0: continue
        X, Y, M = C.m(f, p); R = M*r_
        if M > 0 and R > 2: Q = [(X+math.cos(a+b)*R*c, Y+math.sin(a+b)*R*c) for b, c in ((0, 1.), (1.2, .74), (2.5, 1.05), (3.9, .8), (5.1, .9))]; T.poli([(X+(x-X)*1.3, Y+(y-Y)*1.3) for x, y in Q], '#3a2030'); T.poli(Q, cor[i % 3])
def tx_grito(T, f, t0, dur, txt, x, y, tam, ang, cor):
    t = f-t0; 0 <= t < dur and grito(T, txt, x+9*math.sin(t*2.3)*math.exp(-t/8), y, tam*A.pop(t), ang, min(1, (dur-t)/5), cor)
def ef_parede(T, f, C): po_no_sol(T, f, 60, 21)
def ef_toque(T, f, C):
    po_no_sol(T, f, 26, 22)
    for e, t0 in (('fogo', 3), ('som', 22), ('gravidade', 37)):
        t = f-t0; X, Y, M = C.p(f, e); c, b = CE[e]
        if t < 0 or not -300 < X < W+300: continue
        T.claro(X, Y, M*.9, c, .50*max(.35, 1-t/16)); t < 9 and T.aro(X, Y, M*(.25+.11*t), 26*(1-t/9), b, .9*(1-t/9)); t < 3 and T.estrela(X, Y, M*.40*(1-.2*t), t, 10, '#ffffff', c); T.faiscas(X, Y, (t+1)/30, 26, 1.1, t0, (b, b, c))
        if e == 'fogo': [T.chama(X+M*x, Y+M*(.66+.05*(i % 2)), M*h*min(1, t/4), M*w, f, i) for i, (x, h, w) in enumerate(((-.40, .62, .19), (.40, .58, .19), (-.22, .92, .24), (.22, .86, .24), (0, 1.10, .28)))]; T.t *= np.clip(1-(np.arange(H, dtype=np.float32)-Y-M*.40)/(M*.16), 0, 1)[:, None, None]; T.claro(X, Y+M*.42, M*.60, '#ff9a3a', .60*min(1, t/4))
        if e == 'som': [T.aro(X, Y, M*(.2+((f*.05+i/3) % 1)*.85), 12, b, .7*(1-((f*.05+i/3) % 1))) for i in range(3)]
        if e == 'gravidade': [(T.bola(X+M*(.62*math.cos(i*1.05+f*.05)), Y+M*(.45*math.sin(i*1.9+f*.04)-.012*min(t, 20)), M*(.018+.010*(i % 3))+4, '#3a2a6a'), T.bola(X+M*(.62*math.cos(i*1.05+f*.05)), Y+M*(.45*math.sin(i*1.9+f*.04)-.012*min(t, 20)), M*(.018+.010*(i % 3)), (c, b)[i % 2])) for i in range(9)]
def ef_cola(T, f, C):
    po_no_sol(T, f, 26, 23); t = f-6; X, Y, M = C.p(f, 'mao'); 0 <= t < 9 and (T.aro(X, Y, M*(.2+.11*t), 24*(1-t/9), '#ffffff', .9*(1-t/9)), T.claro(X, Y, M*.7, '#fff4d8', .5*(1-t/9)))
    if f > 30: # fios de cola que esticam da placa até a mão
        k = .3+.7*sua((f-30)/12); P = C.p(f, 'placa'); g = np.random.default_rng(4)
        for i in range(8): x, y = X-M*g.uniform(.02, .10)*k*1.4, Y+M*g.uniform(-.20, .22); T.poli([(X+M*.03, Y-10+i*3), (X+M*.03, Y+10+i*3), (x, y+M*.018), (x, y-M*.018)], '#fffaf0', .92)
        [T.bola(X-M*.05*k+M*g.uniform(-.05, .05), Y+M*(.06+.05*i)+min(40, (f-30)*.8*i*.4), M*.016*(1.3-.2*i), '#fffaf0') for i in range(4)]
def ef_tenta(T, f, C):
    po_no_sol(T, f, 26, 24)
def ef_sentenca(T, f, C): po_no_sol(T, f, 30, 25)
def ef_fera(T, f, C):
    po_no_sol(T, f, 30, 26); [pe_de_po(T, C, f, q, (.2+1.7*math.cos(q*2.1), 4.2+.7*math.sin(q*1.3), 0), .30, 2, PO_P, .7) for q in range(2, 20, 4)]; [pedras(T, C, f, q, (.2+.8*math.cos(q), 4.6, 0), n, k, c) for q, n, k, c in ((8, 6, .6, PO_P), (18, 16, 1.25, PO_P), (24, 14, 1.5, LAMA), (32, 12, 1.4, LAMA))]
    [pe_de_po(T, C, f, q, (.2, 3.6, 0), r, 5, PO_P, 1.1) for q, r in ((19, .55), (27, .75), (36, .8))]; t = f-20; 0 <= t < 8 and T.claro(*C.p(f, 'buraco')[:2], C.p(f, 'buraco')[2]*2.6, '#ffd08a', .55*(1-t/8)); 56 <= f < 74 and T.velocidade(f, *C.p(f, 'boca')[:2], 34, .30*(1-(f-56)/18), '#fff0d8', 520)
def _jorro(C, f, l, z0, z1): # do meio das duas mãos até o alvo
    j = C.J[f]['p']; a = (np.array(j[l+'E'])+np.array(j[l+'D']))/2; return a, np.array(j['peito'])
def ef_luta(T, f, C):
    po_no_sol(T, f, 26, 27); q = lambda v: C.m(f, v)
    if 22 <= f < 80: # fogo
        a, b = _jorro(C, f, 'm', 0, 0); A_, B_ = q(a), q(b); av = sua((f-24)/6)*1.05; fi = 1-1.1*sua((f-71)/6); T.claro(A_[0], A_[1], A_[2]*.9, '#ff7a22', .5*fi); av > .03 and fi > .03 and T.jato(A_[:2], B_[:2], A_[2]*.10, B_[2]*.42, f, av, fi, semente=5)
        if f > 30: u = min(1, (f-30)/6)*max(0, fi); T.claro(B_[0], B_[1], B_[2]*1.7, '#ff8a30', .55*u); [T.chama(B_[0]+B_[2]*x, B_[1]+B_[2]*.35, B_[2]*h*u, B_[2]*w, f, 11+i) for i, (x, h, w) in enumerate(((-.62, .8, .28), (-.2, 1.2, .36), (.28, 1.05, .34), (.66, .7, .26)))]; T.faiscas(B_[0], B_[1], (f % 5)/30+.01, 16, 1.2, f//5); T.brasas(f, 26, 4, a=.8*u)
    for i, k in enumerate(range(70, 90, 3)): B_ = C.p(f, 'peito', k); t = f-k; 0 <= t < 26 and nuvem(T, B_[0]+B_[2]*.5*math.sin(i*2.1), B_[1]-t*B_[2]*.03, t/30, B_[2]*.34, 400+k, ('#4a3c44', '#7a6a70', '#a89a98'), .9, .7, 10)   # fumaça: a casca endureceu
    so = (-1.7, 1.35, .05); t = f-92
    if 0 <= t < 30: X, Y, M = C.m(f, so); t < 3 and T.estrela(X, Y-M*.2, M*1.0*(1-.2*t), t, 12, '#fffbe6', '#ffc27a'); t < 9 and T.aro(X, Y, M*(.6+.42*t), 44*(1-t/9), '#fff0d0', .8*(1-t/9), .30); t < 8 and T.velocidade(f, X, Y, 36, .5*(1-t/8), '#fff4e0', 460)
    pe_de_po(T, C, f, 92, so, .62, 5, PO_P, 1.); pedras(T, C, f, 92, so, 18, 1.1)
    [pe_de_po(T, C, f, k, p, .24, 3, PO_P, .55) for k, p in ((83, (-1.35, .9, 0)), (97, (-3.18, -.1, 0)), (100, (-3.3, -.15, 0)), (176, (3.04, -1.14, 0)), (179, (3.1, -1.2, 0)))]
    if 98 <= f < 160: # areia: entra no peito e sai do outro lado sem fazer nada
        a, b = _jorro(C, f, 'g', 0, 0); c = np.array(C.J[f]['p']['atras']); ini, fim_ = 100, 150
        g_ = cv2.imread(f'{C.pa}/{C.c}/g{f:04d}.png', -1); vaza = 1-cv2.resize(g_[..., 3].astype(np.float32)/(65535 if g_.dtype == np.uint16 else 255), (W, H)).clip(0, 1)[..., None]; costas = 104 <= f < 145
        for saida in (0, 1): # a parte que está atrás do corpo da fera some atrás dela
            T2 = Tela(); d = b-a; l = np.array([-d[1], d[0], 0]); l = l/np.linalg.norm(l); rn = np.random.default_rng(31+saida)
            for i in range(300 if saida else 620):
                n0, vida = rn.uniform(100, 150), (9 if saida else 13)*rn.uniform(.85, 1.2); r0 = abs(rn.normal(0, .5)); an = rn.uniform(0, 6.283); k = rn.uniform(); u = (f-n0-(13 if saida else 0))/vida
                if not 0 <= u <= 1: continue
                def onde(u): P1 = (b+(c-b)*(.25+.9*u) if saida else a+d*u)+(l*math.cos(an+u*3)+np.array([0, 0, math.sin(an+u*3)]))*r0*(.05+.42*u if not saida else .30+.5*u); return P1-np.array([0, 0, .55*u*u if saida else 0])
                p0, p1 = q(onde(max(0, u-.10))), q(onde(u))
                if min(p0[2], p1[2]) <= 0: continue
                T2.risco(p0[:2], p1[:2], max(5, p1[2]*(.050+.065*k)*(1-.35*u*saida)), GR[int(k*3) % 3], .95)
            if saida != costas: T2.t *= vaza
            T.t = T.t*(1-T2.t[..., 3:])+T2.t; T.usa = True
        A_, B_ = q(a), q(b); costas or T.claro(A_[0], A_[1], A_[2]*.7, '#f6cc6a', .35)
    t = f-162; 0 <= t < 10 and (lambda P: (T.velocidade(f, P[0], P[1], 30, .42*(1-t/10), '#fff2e0', 420), t < 3 and T.estrela(P[0], P[1]-P[2]*.8, P[2]*.7*(1-.2*t), t, 10, '#ffffff', '#ffc890')))(C.p(f, 'gael', 162)); pedras(T, C, f, 162, (1.6, .8, .9), 12, .8, LAMA)
def tx_luta(T, f, C):
    vida = 1.; T.bicho(720, 400, 40, 'Fera de Lama', vida, sua((f-2)/6)*min(1, (208-f)/6))
    t = f-40; 0 <= t < 24 and T.texto(1060, 640-t*4, '-0', 190*A.pop(t), '#ff9a6a', min(1, (24-t)/6), cont=15, tinta=(80, 20, 20)); t = f-116; 0 <= t < 24 and T.texto(390, 640-t*4, '-0', 190*A.pop(t), '#ffe08a', min(1, (24-t)/6), cont=15, tinta=(80, 50, 20)); tx_grito(T, f, 92, 20, 'BLAM!', 720, 700, 300, -6, ('#ffffff', '#ffc27a')); tx_grito(T, f, 163, 15, 'VUPT!', 760, 720, 220, 7, ('#ffffff', '#ffd8a0'))
def tx_fera(T, f, C): tx_grito(T, f, 19, 17, 'CRRRAC!', 720, 640, 250, -5, ('#ffffff', '#ffd0a0')); tx_grito(T, f, 57, 24, 'GROOOAR!', 720, 470, 212, 4, ('#ffe2a0', '#ff7a3a'))
def ef_nada(T, f, C):
    po_no_sol(T, f, 34, 28); g = np.random.default_rng(6)
    for i in range(16): t0 = g.uniform(-10, 66); t = f-t0; x, r = g.uniform(60, 1380), g.uniform(7, 20); y = -40+t*t*1.5+t*14; 0 <= t and y < H and T.poli([(x-r, y), (x, y-r*1.2), (x+r, y+2), (x+r*.2, y+r)], LAMA[i % 3])
    for l in 'ED': # procura e só sai um fiapo de nada
        t = f-30; X, Y, M = C.p(f, 'm'+l); 0 <= t < 14 and T.poeira(X, Y-M*.06, t/30, 5, M*.06, 9, ('#a89aa8', '#d0c4d0', '#f4ecf4'), .5)
def ef_corre(T, f, C):
    X, Y, _ = C.p(f, 'rosto'); T.velocidade(f, X, Y, 34, .34, '#fff4e0', 560); [pe_de_po(T, C, f, q, tuple(np.array(C.J[q]['p']['pes'])+np.array([.08*(-1)**i, .1, 0])), .16, 2, PO_P, .5, i) for i, q in enumerate(range(1, 58, 5))]
def _braco_luz(T, C, f, l, u, cores):
    """a luz corre da mão, passa pelo cotovelo e chega no peito"""
    if u <= 0: return
    P0 = [np.array(C.p(f, n)[:2]) for n in ('m'+l, 'c'+l, 'o'+l, 'peito')]; M = C.p(f, 'peito')[2]; S_ = [0]+list(np.cumsum([np.linalg.norm(b-a) for a, b in zip(P0, P0[1:])])); at = lambda s: next((P0[i]+(P0[i+1]-P0[i])*((s-S_[i])/(S_[i+1]-S_[i])) for i in range(3) if s <= S_[i+1]), P0[-1]); fim_ = u*S_[-1]; N_ = 26
    for w, c, a in ((.085, cores[0], .30), (.050, cores[0], .85), (.022, cores[1], 1.)):
        L = [at(fim_*i/N_)+np.array([0, M*.012*math.sin(i*1.1-f*.7)]) for i in range(N_+1)]; [T.risco(tuple(L[i]-(L[i+1]-L[i])*.6), tuple(L[i+1]+(L[i+1]-L[i])*.6), M*w*(1-.25*i/N_)*(1+.15*math.sin(i*.9-f*.8)), c, a) for i in range(N_)]
    h = at(fim_); T.claro(h[0], h[1]+M*.08, M*.42, cores[0], .30 if u < .7 else .30-.16*(u-.7)/.3); T.bola(h[0], h[1], M*.045, cores[1]); T.faiscas(h[0], h[1], (f % 4)/30+.02, 10, .45, f//4, (cores[1], cores[1], cores[0])); [T.bola(*(at(fim_*((i*.37+f*.02) % 1))+np.array([M*.05*math.sin(i*3+f*.2), -M*(.03+.05*((i*.61+f*.03) % 1))])), M*.010, cores[i % 2], .9) for i in range(12)]
def ef_maos(T, f, C):
    po_no_sol(T, f, 26, 29); u = sua((f-10)/46); ap = 1-sua((f-60)/8); _braco_luz(T, C, f, 'E', u if f < 60 else 1., CE['fogo']); _braco_luz(T, C, f, 'D', u if f < 60 else 1., CE['areia']); t = f-58; X, Y, M = C.p(f, 'peito')
    if t >= 0: # as duas viram uma terceira
        T.claro(X, Y, M*1.25, '#6fd8ff', .26*min(1, t/3)+.40*math.exp(-t/3.5)*(t > 0)); t < 4 and T.estrela(X, Y, M*.75*(1-.15*t), t, 12, '#ffffff', '#8fe8ff'); [0 <= t-d < 12 and T.aro(X, Y, M*(.2+.24*(t-d)), 34*(1-(t-d)/12), VD[1], .9*(1-(t-d)/12)) for d in (0, 6, 14)]; g = np.random.default_rng(12)
        for i in range(34): # cacos de vidro que nascem e giram em volta
            a0, r, z = g.uniform(0, 6.28), g.uniform(.5, 1.25), g.uniform(-.7, .75); a = a0+t*.085; k = min(1, t/10); x, y = X+M*math.cos(a)*r*k, Y+M*(z*k+.16*math.sin(a)); s_ = M*g.uniform(.02, .055)*k; q = f*.2+i; math.sin(a) > -.35 and s_ > 2 and not (abs(x-X) > M*.50 and y < Y+M*.05) and (T.poli([(x-s_*math.cos(q)*1.2, y), (x, y-s_*2.2), (x+s_*math.cos(q)*1.2, y), (x, y+s_*1.5)], VD[0]), T.poli([(x-s_*math.cos(q)*.8, y), (x, y-s_*1.7), (x+s_*math.cos(q)*.2, y), (x, y+s_*1.1)], VD[1+(i % 2)]))
def tr_onda(T, f, C):
    u = sua((f-2)/30); X, Y, M = C.p(f, 'centro'); T.claro(X, Y, M*4.5, '#7fe0ff', .55*u*(1-.55*sua((f-34)/30)))
def ef_onda(T, f, C):
    g = np.random.default_rng(3); X, Y, M = C.p(f, 'centro')
    for i in range(70): # borrifo de cacos na crista enquanto sobe
        t0 = g.uniform(3, 28); t = (f-t0)/30; k = t0/28; p0 = np.array([-5.4+7.5*k, g.uniform(3, 4.6), .5+6.*math.sin(min(1, k*1.2)*1.57)]); v = np.array([g.uniform(-1, 3.4), g.uniform(-2.6, .4), g.uniform(.5, 3.2)]); s_ = g.uniform(.05, .15)
        if not 0 <= t < .8: continue
        p = p0+v*t+np.array([0, 0, -4.9*t*t]); x, y, m = C.m(f, p); r = m*s_*(1-t); a = i+t*9; m > 0 and (T.poli([(x-r*math.cos(a), y-r*.3), (x, y-r*1.6), (x+r*math.cos(a), y+r*.2), (x, y+r)], VD[i % 3], .95))
    t = f-31; 0 <= t < 14 and (T.aro(X, Y, M*(1.+.55*t), 60*(1-t/14), '#e8fbff', .8*(1-t/14)), T.claro(X, Y, M*5, '#a8ecff', .7*max(0, 1-t/7)), t < 10 and T.velocidade(f, X, Y, 44, .45*(1-t/10), '#e8fbff', 620)); pe_de_po(T, C, f, 6, (-4.5, 3.6, 0), .5, 4); pe_de_po(T, C, f, 16, (-1.5, 3.2, 0), .5, 4); pe_de_po(T, C, f, 28, (2.4, 3.2, 0), .5, 5)
    for i, q in enumerate((36, 44, 53, 63, 74)): t = f-q; h = np.random.default_rng(q); 0 <= t < 16 and brilho(T, X+M*h.uniform(-3.6, 3.), Y-M*h.uniform(-.4, 3.2), 150*math.sin(math.pi*t/16))
def tx_onda(T, f, C): tx_grito(T, f, 31, 26, 'CRISHHH!', 720, 520, 270, -5, ('#ffffff', '#8fe4ff'))
def ef_troca(T, f, C):
    po_no_sol(T, f, 26, 30); X, Y, M = C.p(f, 'maoM', None if f < 62 else 62); t = f-20
    if 0 <= t < 8: P_ = C.p(f, 'maoM', 20); T.estrela(P_[0], P_[1], M*.13*(1-t/8), t, 8, '#ffffff', '#ffd27a')
    if f >= 21 and f < 66: # em vez de fogo, areia
        D_ = C.p(f, 'chao'); cai = min(1., ((f-21)/9)**2); solta = sua((f-56)/10); L, R_ = [], []
        for u in np.linspace(solta, max(solta+.01, cai), 40): y = Y+M*.02+(H+60-Y)*u; w = M*(.012+.030*u**.7)*(1+.22*math.sin(u*31-f*1.9)+.14*math.sin(u*67-f*2.7)); q = M*.010*math.sin(u*17-f*1.1); L.append((X+q-w, y)); R_.append((X+q+w*.9, y))
        T.poli([(x-5, y) for x, y in L]+[(x+5, y) for x, y in R_[::-1]], GR[0]); T.poli(L+R_[::-1], GR[1]); T.poli([(x*.8+a*.2, y) for (x, y), (a, _) in zip(L, R_)]+[(x*.52+a*.48, y) for (x, y), (a, _) in zip(L, R_)][::-1], GR[2]); g = np.random.default_rng(3)
        for i in range(150): # grãos soltos em volta do fio, caindo junto
            u = (g.uniform()+f*.055) % 1; x = X+M*g.normal(0, .020+.075*u); y = Y+M*.02+(H-Y)*u; solta < u < cai and T.risco((x, y-10-16*u), (x, y+10+16*u), g.uniform(5, 13), GR[i % 3], .95)
    t = f-51
    if 0 <= t < 26: # espirro de fogo
        X, Y, M = C.p(f, 'nariz', 51); u = sua(t/4); fi = 1-1.05*sua((t-9)/7); fi > .03 and (T.claro(X-M*.1, Y+M*.35, M*1.3, '#ff7a22', .65*fi), T.jato((X, Y), (X-M*.22, Y+M*1.0), M*.05, M*.36, f, u*1.05, fi, semente=8)); T.faiscas(X-M*.1, Y+M*.3, (t+1)/30, 34, 1.1, 51)
        N = C.p(f, 'nariz') # a fumaça sai pelo lado do rosto, sem tapar os olhos
        t > 7 and [nuvem(T, N[0]+M*(.17+.05*j+.10*sua((t-7)/14)), N[1]+M*(.07-.05*j-.012*(t-7)), (t-7)/30, M*.045, 90+j, ('#4a3c44', '#7a6a70', '#b0a4a2'), .6, .7, 8) for j in range(3)]
def tx_troca(T, f, C): tx_grito(T, f, 51, 22, 'ATCHIM!', 720, 480, 270, -6, ('#ffffff', '#ff9a4a'))
def ef_placa(T, f, C):
    po_no_sol(T, f, 22, 31); X, Y, M = C.p(f, 'placa'); k = sua((f-10)/3)*(1-.72*sua((f-41)/8)); g = .8+.2*math.sin(f*.5); on = f >= 10 and not 13 <= f < 15
    if on and Y > -900: T.claro(X, Y, M*1.9, '#7fe4ff', .62*k*g); [T.aro(X, Y, M*(.6+.10*(f-q)), 20*(1-(f-q)/12), '#dffaff', .8*(1-(f-q)/12)) for q in (10, 22, 34) if 0 <= f-q < 12]; h = np.random.default_rng(5); [T.bola(X+M*h.uniform(-.7, .7), Y+M*(.7-((f*.012+h.uniform()) % 1)*1.7), M*.010+2, '#e8fbff', .8*k) for _ in range(16)]
    t = f-49; 0 <= t < 20 and T.poeira(X, Y+M*.8, t/30, 12, M*.22, 50, ('#6a4a5a', '#a08090', '#d0b8c4'))
def ef_escolha(T, f, C):
    al = .5+.5*math.sin(f*.21); v = max(0, al-.25)*(1-.5*sua((f-60)/30)); T.claro(150, 760, 1150, '#ff3a3a', .30*v); T.claro(1290, 700, 1100, '#ff3a3a', .30*max(0, .75-al)*(1-.5*sua((f-60)/30)))
    T2 = Tela()
    for q, n in ((8, 'bu1'), (14, 'bu1'), (20, 'bu2'), (27, 'bu2')): p = C.J[f]['p'][n]; pe_de_po(T2, C, f, q, (p[0], p[1]-1.6, 0), .95, 7, ('#4a4478', '#6a62a0', '#9a92cc'), 1.); pedras(T2, C, f, q, (p[0], p[1]-1.2, 0), 10, 1.1, ('#3a3460', '#5a5490', '#8a82b8'))
    jm = f'{C.pa}/{C.c}/m{f:04d}.png'
    if os.path.exists(jm): T2.t *= 1-cv2.resize(cv2.imread(jm, -1)[..., 3].astype(np.float32)/255, (W, H), interpolation=cv2.INTER_CUBIC)[..., None].clip(0, 1)   # poeira das feras passa atrás dos amigos
    T.t = T.t*(1-T2.t[..., 3:])+T2.t; T.usa = True
    for n, e, t0 in (('mD', 'som', 38), ('mJ', 'gelo', 44), ('mI', 'gravidade', 41), ('mB', 'planta', 47)):
        t = f-t0
        if t < 0: continue
        X, Y, M = C.p(f, n); k = sua(t/8)*(1+.05*math.sin(f*.2+t0)); c, b = CE[e]; tr_ = n in ('mJ', 'mB'); Y -= M*(.17 if tr_ else .13); r = M*.105*k; T.claro(X, Y, r*2.6, c, (.20 if tr_ else .34)*k)
        if e == 'som': [T.aro(X, Y, r*(.3+1.5*((f*.035+i/3) % 1)), 11, b if i % 2 else c, 1-((f*.035+i/3) % 1)) for i in range(3)]; T.bola(X, Y, r*.32, b)
        if e == 'gelo': [T.risco((X-math.cos(a)*r*1.15, Y-math.sin(a)*r*1.15), (X+math.cos(a)*r*1.15, Y+math.sin(a)*r*1.15), r*.26, (c, b, b)[i]) for i, a in enumerate(np.arange(3)*1.047+f*.018)]; T.bola(X, Y, r*.30, '#ffffff'); [T.bola(X+r*1.7*math.cos(i*2.4+f*.03), Y+r*1.5*math.sin(i*1.7+f*.04), 5, '#ffffff', .9) for i in range(8)]
        if e == 'gravidade': T.bola(X, Y, r*.52+5, '#2a1a5a'); T.bola(X, Y, r*.52, c); T.bola(X-r*.16, Y-r*.16, r*.20, b); [T.bola(X+r*1.25*math.cos(f*.12+i*1.57), Y+r*.42*math.sin(f*.12+i*1.57), r*.15, b) for i in range(4)]
        if e == 'planta': T.risco((X, Y+r*1.2), (X+r*.1*math.sin(f*.1), Y-r*.3), r*.22, '#3a8a34'); [(T.poli([(X, Y), (X+l*r*.55, Y-r*.75), (X+l*r*1.25, Y-r*.72), (X+l*r*.85, Y-r*.12)], '#2f7a34'), T.poli([(X+l*r*.1, Y-r*.08), (X+l*r*.55, Y-r*.62), (X+l*r*1.08, Y-r*.62), (X+l*r*.75, Y-r*.18)], b if l > 0 else c)) for l in (-1, 1)]
def carta(T, y, letra, n1, n2, c1, c2, k, f, aceso):
    if k <= .03: return
    e = k*(1+.04*aceso); w, h = 560*e, 100*e; x = 720; aceso > .05 and T.claro(x, y, 620*e, c1, .30*aceso); T.caixa(x-w-9, y-h-9, x+w+9, y+h+9, 40*e, c1, 1.); T.caixa(x-w, y-h, x+w, y+h, 34*e, '#141030', .97); T.caixa(x-w+16*e, y-76*e, x-w+168*e, y+76*e, 74*e, c1, 1.); T.texto(x-w+92*e, y-6*e, letra, 116*e, '#ffffff', cont=4); tam = 92*e if len(n1+n2) < 10 else 76*e; l1, l2, lm = larg(n1, tam), larg(n2, tam), larg('+', tam); x0 = x+84*e-(l1+l2+lm+56*e)/2; [T.texto(p, y, t, tam, c, cont=4, anc='lm') for p, t, c in ((x0, n1, c1), (x0+l1+28*e, '+', '#ffffff'), (x0+l1+lm+56*e, n2, c2))]
def tx_escolha(T, f, C):
    d1, d2 = [max(0, math.sin(math.pi*min(1, max(0, (f-a)/34)))) for a in (142, 180)]; carta(T, 300, 'A', 'SOM', 'GELO', '#ff6aa8', '#8ad8ff', sua((f-112)/6), f, d1); carta(T, 560, 'B', 'GRAVIDADE', 'PLANTA', '#a07aff', '#86e06a', sua((f-126)/6), f, d2); t = f-168; t >= 0 and A.etiqueta(T, 720, 2130, 'COMENTA  A  OU  B', 112, '#ffdc62', a=sua(t/5), esc=A.pop(t)*(1+.02*math.sin(f*.25)))
def ef_gancho(T, f, C):
    po_no_sol(T, f, 46, 11)
    for i, q in enumerate((6, 40, 74, 118, 160, 200)): # o vidro estala e brilha
        t = f-q; g = np.random.default_rng(q); 0 <= t < 16 and brilho(T, g.uniform(150, 1290), g.uniform(160, 1100), 130*math.sin(math.pi*t/16))
def compoe(a):
    pa, c, _, f = a; d = f'{pa}/{c}'; o = f'{pa}/x_{c}'; C = Ctx(pa, c); C.pa, C.c = pa, c; CA = cam(C.J[f]); im, _s, _z = cenario(d, f, CA); tem = lambda i: os.path.exists(f'{d}/f{i:04d}.exr'); i = f if tem(f) else min((q for q in range(max(0, f-9), f+10) if tem(q)), key=lambda q: abs(q-f)); z = FV.le(f'{d}/f{i:04d}.exr')['z']; im = desfoca(im, z, c)*np.array([.955, 1.0, 1.08], np.float32); im = raios(im, z, c, f)
    T0 = Tela(); q = globals().get('tr_'+c); q and q(T0, f, C); im = T0.junta(im) if q else im
    if os.path.exists(f'{d}/g{f:04d}.png'):
        g = cv2.imread(f'{d}/g{f:04d}.png', -1); g = g.astype(np.float32)/(65535 if g.dtype == np.uint16 else 255); g = cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1); g = contorno(np.dstack([g[..., 2::-1], g[..., 3]]), c); al = g[..., 3:]; b = np.roll(cv2.resize(al, (W//4, H//4), interpolation=cv2.INTER_AREA), 5, 0); b = cv2.resize(cv2.GaussianBlur(b*HZ.chao_visto(CA.M, C.J[f]['lente'], W//4, H//4), (0, 0), 5.5), (W, H))[..., None]; im = im*(1-.40*b*np.array([1., .95, .80], np.float32)); im = P.junta(im, np.dstack([g[..., :3]*al, al]), W, raio=0)
    T = Tela(); q = globals().get('ef_'+c); q and q(T, f, C); jx = f'{d}/x{f:04d}.png'
    if os.path.exists(jx): xf = cv2.resize(cv2.imread(jx, -1)[..., 3].astype(np.float32)/255, (W, H), interpolation=cv2.INTER_CUBIC)[..., None].clip(0, 1); e = T.junta(im); im = e*(1-xf)+(im*.88+e*.12)*xf   # o efeito nasce atrás de quem está na frente: só um resto da luz passa por cima
    else: im = T.junta(im)
    os.makedirs(o, exist_ok=True); cv2.imwrite(f'{o}/c{f:04d}.jpg', (im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), [1, 98]); return f
def acaba(a): [setattr(A, k, v) for k, v in globals().items() if k[:3] == 'tx_']; return A.acaba(a)
if __name__ == '__main__':
    q, pa, c = sys.argv[1:4]; N = dict(FL.CORTES); i0, i1, st = [int(x) for x in (sys.argv[4:7] or (0, N[c], 1))]; L = [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else list(range(i0, min(i1, N[c]), st)); cv2.setNumThreads(1); n = int(os.environ.get('NUCLEOS', 4)); t0 = time.time()
    with Pool(n) as po: [None for _ in po.imap(compoe if q == 'compoe' else acaba, [(pa, c, c, f) for f in L], chunksize=max(1, len(L)//n//2))]
    print('FEITO', q, c, len(L), round(time.time()-t0, 1), flush=True)
