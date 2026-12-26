"""TERRORES DA FLORESTA: monstros da mata para dar medo (originais, sem sangue). Feitos do que a floresta tem: casca, raiz, musgo, cogumelo, osso, pena, folha seca. Medo vem de: corpo quase humano com medida errada, dente demais, olho onde não devia, rosto escondido, luz de baixo.
Mesmo motor de monstros.py. No quadro: pouca luz na frente, contorno frio atrás, e a única cor acesa é a do próprio bicho."""
from monstros import *
from monstros import LUZES
V2 = lambda *a: A(a, float)
def casca(nome, claro=0, esc=2.6, sulco=9., topo=True, corte=.66): return mat(nome, (('#140d0f', '#2a1c1a', '#483226', '#6a4e38'), ('#2a201c', '#4c3a2e', '#705a44', '#96805e'), ('#3a3632', '#625a50', '#8c8272', '#b4aa92'))[claro], esc, (1, 1, .3), .9, ('#2c4a1a', '#6c9034') if topo else None, corte, aresta=('#8a6a48', '#c0a478', '#dcd0b0')[claro], sulco=sulco)
def fibra(k=.010, e=16., s=3): return lambda P: k*ruido(P*A([1, 1, .22]), e, s)+k*.6*np.abs(ruido(P*A([1, 1, .3]), e*2, s+2))-k*.4
def sorteia(s, F, N, meio, dirs):
    """N pontos na pele com a normal: para nascer musgo, cogumelo, galho"""
    g = s.g; L = []
    for i in range(N): c = A(meio(g), float); p = s.toca(F, c, dirs(g)); L.append((p, uni(A([F((p+d).astype(np.float32)[None])[0]-F((p-d).astype(np.float32)[None])[0] for d in np.eye(3)*.015]))))
    return L
def musgo(s, L, osso, comp=.16, larg=.011, cai=1.):
    m = mat('tr_musgo', ('#26401a', '#4e7228', '#8aa83e'), 6., transl=.25)
    for p, n in L: s.folha(m, p-n*.01, uni(n+V2(0, 0, -.6*cai)+s.g.normal(0, .3, 3)), comp*s.g.uniform(.5, 1.3), larg, osso(p) if callable(osso) else osso, .7*cai, n=5, cor=np.ones(3)*s.g.uniform(.6, 1.3))
def fungo(s, L, osso, r=.07, cor='#c86a2a', luz=.0):
    for p, n in L: q = r*s.g.uniform(.5, 1.2); s.cogumelo(p-n*.02, uni(n*.7+V2(0, 0, .6)), q*1.0, q, cor, osso(p) if callable(osso) else osso, luz=luz)
PRETO = lambda: mat('tr_preto', ('#050407', '#0c0a10'), 5., relevo=.3)
def fios(s, mt, raiz, N, comp, r, osso, fora, cai=1., cor=(1, 1, 1), junta=.0, n=9, ond=.05):
    """cabelo escorrido: nasce em raiz(g) -> (ponto, direção) e despenca"""
    g = s.g
    for i in range(N):
        p, d = raiz(g); p = A(p, float); L = comp*g.uniform(.55, 1.1); f = A(fora(p) if callable(fora) else fora, float); w = g.normal(0, ond, (2, 3)); P = [p, p+uni(d)*L*.16+f*.02, p+uni(d)*L*.20+V2(0, 0, -L*.40*cai)+f*.05+w[0]*L, p+uni(d)*L*.16+V2(0, 0, -L*cai)+f*.02+w[1]*L]; s.tubo(mt, P, [r*.7, r, r*.8, r*.1], osso, 5, n=n, traco=False, cor=A(cor)*g.uniform(.6, 1.5))
def mascara(s, c, R, esc, osso, humor=0, mt=None, luz='#ffb040'):
    """rosto de porcelana rachado; humor 0 sorriso, 1 choro, 2 grito, 3 nada"""
    s.T = (R, A(c, float), esc); m = mt or mat('tr_osso', ('#7c6c50', '#b4a27c', '#d8caa2', '#efe6c8'), 4.5, (1, 1, .5), .45, veia=('#3a2a1e', 3.4), aresta='#fff8e0'); ab = (.0, -.05, .06, .0)[humor % 4]; bc = [[E_(osso, (x, -.20, -.22+(.055*(abs(x)/.12)**2 if humor % 4 == 0 else -.03*(abs(x)/.09)**2)), (.035, .16, .017)) for x in np.linspace(-.12, .12, 7)], [E_(osso, (x, -.20, -.22-.05*(abs(x)/.08)**2), (.03, .16, .014)) for x in np.linspace(-.08, .08, 5)], [E_(osso, (0, -.20, -.235), (.075, .20, .115))], [E_(osso, (0, -.22, -.22), (.05, .12, .010))]][humor % 4]
    ol = [E_(osso, (l*.125, -.22, .055), (.072, .17, .050+.02*(humor % 4 == 2))) for l in (-1, 1)]
    F = s.massa(m, [E_(osso, (0, 0, .06), (.27, .20, .31)), E_(osso, (0, -.03, -.16), (.18, .17, .20)), E_(osso, (0, -.165, -.02), (.034, .065, .10)), E_(osso, (0, -.12, -.285), (.07, .07, .06)), E_(osso, (-.14, -.11, -.08), (.07, .06, .06)), E_(osso, (.14, -.11, -.08), (.07, .06, .06))], .035, .011, ol+bc+[E_(osso, (0, .24, 0), (.5, .16, .6))], .010, None, lambda P, N, d: _cor_mascara(P, d, humor % 4))
    s.bola(PRETO(), (0, .02, 0), (.245, .13, .30), osso, m=14, traco=False)
    for l in (-1, 1):
        if luz: s.bola(aceso('tr_pup'+luz, luz, 5.), (l*.125, -.115, .050), .013, osso, m=8, traco=False)
    na = lambda x, z: s.toca(F, (x, 0, z), (0, -1, 0))+V2(0, .003, 0); se = mat('tr_seiva', ('#1a0c08', '#3a1a0c'), 6., brilho=.35, rug=.15)
    for l in (-1, 1): s.tubo(se, [na(l*x, z) for x, z in ((.135, -.015), (.142, -.07), (.136, -.14), (.142, -.20-.02*l))], [.010, .008, .006, .002], osso, 6, n=10, traco=False)
    s.T = None
def _cor_mascara(P, d, h):
    f = P[:, 1] < -.03; labio = f & (d < .024) & (P[:, 2] < -.12); olheira = ps(-d, -.06, -.006)*(P[:, 2] > -.06)*f; c = np.ones((len(P), 3))*(1-olheira[:, None]*A([.62, .72, .62])); c = np.where(labio[:, None], A([.34, .02, .04]), c); return np.where((d < .005)[:, None], .01, c)
# ================= 1. SORRISO =================
class GalhoSeco(Monstro):
    """parece uma árvore seca no meio das outras. Só anda quando você pisca"""
    nome, nivel, poder = 'O GALHO-SECO', 41, 'Só anda quando você pisca'; cor_luz = '#ffa040'; pot = 1.8; foco = (0, -1.0, 2.3); traco = .007; alt = 3.05
    def monta(s):
        s.osso('q', (0, 0, 1.40)); s.osso('t', (0, 0, 1.6), 'q'); s.osso('n', (0, .02, 2.34), 't'); s.osso('h', (0, -.20, 2.62), 'n'); m = casca('so_pele', 1, 3., 12., True, .80); esc = lambda P: np.clip((P[:, 2]-.25)/1.3, .05, 1)
        R = [E_('q', (0, 0, 1.42), (.155, .11, .12)), C_('q', (0, .03, 1.45), (0, .06, 1.85), .078, .085), E_('t', (0, 0, 2.08), (.225, .16, .29)), C_('t', (-.26, .0, 2.30), (.26, .0, 2.30), .062), C_('n', (0, .02, 2.32), (0, -.20, 2.62), .062, .056)]; H = [E_('h', (0, -.27, 2.82), (.165, .185, .22)), E_('h', (0, -.29, 2.66), (.145, .165, .12))]
        for l, c in ((-1, 'e'), (1, 'd')):
            s.osso('o'+c, (l*.27, 0, 2.30), 't'); s.osso('a'+c, (l*.47, .14, 1.52), 'o'+c); s.osso('m'+c, (l*.46, -.22, .80), 'a'+c); s.osso('l'+c, (l*.10, 0, 1.38), 'q'); s.osso('j'+c, (l*.17, -.17, .74), 'l'+c); R += [E_('o'+c, (l*.27, 0, 2.30), .072), C_('o'+c, (l*.27, 0, 2.30), (l*.46, .13, 1.55), .054, .040), E_('a'+c, (l*.47, .14, 1.53), .055), C_('a'+c, (l*.47, .14, 1.52), (l*.46, -.21, .82), .046, .034), C_('l'+c, (l*.10, 0, 1.36), (l*.17, -.16, .76), .070, .046), E_('j'+c, (l*.17, -.17, .75), .058), C_('j'+c, (l*.17, -.16, .73), (l*.15, .10, .10), .048, .034), C_('j'+c, (l*.15, .10, .06), (l*.17, -.20, .035), .045, .035)]
            ck = [(.95, .9, .9), (.35, .3, .35), (.10, .07, .10)]; s.mao(m, 'm'+c, (l*.46, -.22, .80), (l*.05, -.16, -1), (l*.9, -.35, -.05), .56, .027, .30, .42, .11, ck, polegar=-l); [s.tubo(m, [(l*.17+x, -.18, .03), (l*.17+x*1.7, -.31, .035), (l*.17+x*2, -.40, .012)], [.022, .018, .006], 'j'+c, 6, n=6) for x in (-.03, 0, .03)]
        cost = lambda P: .012*np.sin(P[..., 2]*92+3*np.abs(P[..., 0])*6)*ps(P[..., 2], 1.80, 1.92)*(1-ps(P[..., 2], 2.20, 2.27))*(np.abs(P[..., 0]) < .25)-.018*np.exp(-(P[..., 0]/.018)**2)*(P[..., 1] < 0)*ps(P[..., 2], 1.85, 1.95)*(1-ps(P[..., 2], 2.2, 2.28))+fibra(.011, 24)(P)
        s.massa(m, R, .035, .0155, (), .02, cost, lambda P, N, d: (esc(P)*np.where(np.abs(P[:, 0]) > .33, np.clip((P[:, 2]-.75)/.9, .12, 1), 1))[:, None]*A([1, .96, .95]))
        U = np.linspace(-1, 1, 15); arc = lambda u, dz=0., k=1.: V2(.163*math.sin(u*1.62)*k, -.285-.178*math.cos(u*1.62)*k, 2.655+.155*u*u+dz); s.massa(m, H, .03, .0095, [E_('h', arc(u, 0, .97), (.040, .040, .052*(1-.45*u*u))) for u in U]+[E_('h', (l*.072, -.455, 2.865), (.040, .065, .052)) for l in (-1, 1)], .008, lambda P: fibra(.007, 30, 5)(P)-.007*np.abs(np.sin(P[..., 2]*62+np.abs(P[..., 0])*20))*(P[..., 2] > 2.93)*(P[..., 1] < -.25), lambda P, N, d: np.where((d < .006)[:, None], A([.05, .01, .02]), (1-.70*ps(-d, -.050, -.004))[:, None]*np.ones(3)))
        [s.bola(PRETO(), arc(u, 0, .72), (.05, .04, .05), 'h', m=8, traco=False) for u in U]; dt = mat('so_dente', ('#8a7448', '#c0a870', '#e6d8a8'), 12., (1, 1, .3), brilho=.12)
        for u in np.linspace(-.96, .96, 27): h = .056*(1-.45*u*u); s.dente(arc(u, h*.92, .93), (0, 0, -1), h*1.0*s.g.uniform(.86, 1.05), .0115, 'h', dt, chato=True); s.dente(arc(u+.02, -h*.92, .92), (0, 0, 1), h*.98*s.g.uniform(.8, 1.05), .0105, 'h', dt, chato=True)
        for l in (-1, 1): s.bola(PRETO(), (l*.070, -.425, 2.865), .036, 'h', m=8, traco=False); s.bola(aceso('so_pup', '#ffd070', 7.), (l*.072, -.452, 2.862), .0085, 'h', m=8, traco=False)
        g = s.g; F = lambda P: np.min([dist(P, p) for p in H], 0); T_ = lambda P: np.min([dist(P, p) for p in R if p[0] in 'tqn'], 0)
        for a, el, c in ((-.9, .9, .62), (-.45, 1.25, .50), (.3, 1.3, .70), (.8, 1.0, .55), (1.3, .6, .42), (-1.4, .6, .38)):
            p = V2(.13*math.sin(a), -.22, 2.90+.10*math.sin(el)); d = uni(V2(math.sin(a)*.8, .25, math.sin(el))); q = s.tubo(m, [p, p+d*c*.4+V2(0, .06, 0), p+d*c*.75+V2(.05, 0, .05), p+d*c], [.034, .024, .015, .002], 'h', 8, n=16)
            for i in (5, 8, 11): e = uni(d+g.normal(0, .55, 3)); s.tubo(m, [q[i], q[i]+e*.11, q[i]+e*.22+V2(0, 0, .03)], [.012, .008, .001], 'h', 5, n=6, traco=False)
        musgo(s, sorteia(s, F, 90, lambda g: (0, -.24, 2.86), lambda g: (g.normal(), g.uniform(-.1, 1), g.uniform(.1, 1.))), 'h', .22, .008); musgo(s, sorteia(s, T_, 130, lambda g: (g.uniform(-.2, .2), 0, 2.30), lambda g: (g.normal(0, .4), g.normal(0, 1), 1.)), 't', .26, .008); fungo(s, sorteia(s, T_, 5, lambda g: (0, 0, g.uniform(1.9, 2.25)), lambda g: (g.choice([-1, 1]), -.4, 0)), 't', .07)
        for l, c in ((-1, 'e'), (1, 'd')): musgo(s, [(V2(l*(.30+.15*t), .02+.10*t, 2.28-.7*t), uni(V2(l, g.normal(0, .5), .2))) for t in g.random(45)], 'o'+c, .24, .008); [s.tubo(m, [V2(l*(.30+.16*t), .02+.10*t, 2.28-.7*t), V2(l*(.38+.16*t), .10+.10*t, 2.36-.7*t), V2(l*(.42+.16*t), .10+.10*t, 2.50-.7*t)], [.016, .011, .001], 'o'+c, 6, n=8) for t in (.15, .5, .85)]
    def anima(s, f):
        q = .06*max(0, sen(f, 17))**8; o = dict(t=(.02*sen(f, 60), 0, .03*sen(f, 120)), n=(-.05, 0, .10*sen(f, 120)), h=(.03, .42+.05*sen(f, 60)+q, .10+q), oe=(.03*sen(f, 60), .03, 0), od=(.03*sen(f, 60, 1), -.03, 0), ae=(-.10+.05*sen(f, 60, .5), 0, 0), ad=(-.05+.05*sen(f, 60, 1.5), 0, 0))
        for c in 'ed':
            for k in range(4): o[f'm{c}d{k}'] = (.20*sen(f, 22, k*.9), 0, 0)
        return o
# ================= 2. MIL-OLHOS =================
class TocoDeOlhos(Monstro):
    """um toco podre; os buracos da casca abrem e todos olham para você"""
    nome, nivel, poder = 'TOCO DE MIL OLHOS', 33, 'Quem ele vê não se mexe'; cor_luz = '#ffb030'; pot = 6.; foco = (0, -1.2, .8); traco = .008; alt = 2.25
    def monta(s):
        s.osso('b', (0, 0, .0)); s.osso('c', (0, 0, .9), 'b'); s.osso('u', (0, 0, 1.5), 'c'); g = s.g; m = casca('mo_casca', 0, 2.4, 6., True, .62)
        L = [E_('b', (0, .05, .38), (.70, .60, .50)), E_('c', (.02, .02, 1.02), (.60, .50, .55)), E_('u', (-.10, .03, 1.62), (.42, .38, .38)), E_('u', (.20, .0, 1.84), (.24, .24, .22))]+[E_(o, (r*math.sin(a), -r*.8*math.cos(a)+.02, z), q) for o, a, z, r, q in (('c', .9, .75, .55, .20), ('c', -.8, 1.25, .52, .19), ('c', 1.3, 1.30, .50, .17), ('b', -.7, .45, .66, .21), ('b', .35, .30, .68, .19), ('u', -.9, 1.72, .36, .17), ('u', .5, 1.60, .38, .16), ('c', -1.5, .85, .56, .20), ('u', .3, 2.02, .18, .13))]
        B = [E_('c', (.02+.03*math.sin(z*9), -.52, z), (.115*math.sin(math.pi*(z-.52)/.78)**.6+.012, .30, .07)) for z in np.linspace(.58, 1.24, 8)]; F = s.massa(m, L, .06, .021, B, .02, lambda P: fibra(.030, 11)(P)+.028*np.abs(np.sin(np.arctan2(P[..., 0], -P[..., 1])*7+ruido(P*A([1, 1, .5]), 3., 3)*1.8)), lambda P, N, d: np.where((d < .02)[:, None], A([.12, .015, .04]), (.60+.45*ps(P[:, 2], .1, 1.6))[:, None]*np.ones(3)))
        for i, z in enumerate(np.linspace(.57, 1.25, 15)):
            w = .115*math.sin(math.pi*(z-.52)/.78)**.6; [s.dente((.02+.03*math.sin(z*9)+l*(w+.012), -.50+.02*g.normal(), z), (-l, -.15, g.normal(0, .15)), w*1.05*g.uniform(.6, 1.1)+.02, .019, 'c') for l in (-1, 1)]
        cor = ('#ffb428', '#ffd050', '#ff8a28', '#ffb428', '#e8e070', '#ff6a20'); pos = []; k = 0; T = 0; s.n_o = 0
        while k < 46 and T < 6000:
            T += 1; a = g.normal(0, 1.0); z = g.uniform(.22, 2.05); c0 = V2(-.03*(z > 1.4), .02, z); e = uni(V2(math.sin(a), -math.cos(a), g.uniform(-.2, .3))); r = (.135, .105, .115, .085, .09)[k % 5] if k < 14 else g.uniform(.030, .062); p = s.toca(F, c0, e)
            if any(np.linalg.norm(p-q) < (r+u)*1.18 for q, u in pos) or (abs(p[0]-.02) < .13+r and .45 < p[2] < 1.33 and p[1] < 0): continue
            pos.append((p, r)); N = uni(A([F((p+d).astype(np.float32)[None])[0]-F((p-d).astype(np.float32)[None])[0] for d in np.eye(3)*.02])); o = f'o{k}'; pai = 'b' if z < .6 else 'c' if z < 1.4 else 'u'; c = p-N*r*.30; s.osso(o, c, pai); olha = uni(N*.55+uni(V2(.6, -3.2, 1.5)-p)*.9)
            s.olho(c, r, olha, o, cor[k % 6], ('bola', 'bola', 'fenda')[k % 3], '#a48a5c', .25, k % 2 == 0)
            for sg, ab in ((1, 1.02+.10*g.normal()), (-1, .82)): t = uni(np.cross(N, V2(g.normal(0, .15), 0, 1.))); up = np.cross(t, N); s.bola(m, c, r*1.10, pai, A([.62, .55, .52]), m=14, eixo=uni(up*sg*(1. if sg > 0 else 1.05)+N*.12), corta=ab, traco=r > .06)
            k += 1
        s.n_o = k
        for i in range(17): a = i/17*6.283+.2; r = g.uniform(.85, 1.45); q = V2(math.sin(a), -math.cos(a), 0); t = V2(math.cos(a), math.sin(a), 0)*g.choice([-1, 1]); s.tubo(m, [q*.45+V2(0, .05, .22), q*.80+V2(0, 0, .10), q*r+t*.18+V2(0, 0, .055), q*(r+.14)+t*.42+V2(0, 0, .10+.12*g.random())], [.13, .085, .05, .008], 'b', 9, n=18, gomo=.05)
        for P, r_ in (([(-.16, .05, 1.80), (-.42, .08, 2.12), (-.78, .0, 2.30)], .13), ([(.20, .02, 1.90), (.30, .05, 2.28), (.18, .0, 2.62)], .12), ([(.05, .12, 1.9), (-.05, .25, 2.35), (-.22, .2, 2.62)], .10), ([(.42, .0, 1.55), (.75, .05, 1.80), (.95, -.08, 2.12)], .09)):
            q = s.tubo(m, P, [r_, r_*.62, r_*.38, .004], 'u', 9, n=18, gomo=.05)
            for i in (7, 10, 13, 15): e = uni(q[i+1]-q[i]+g.normal(0, .8, 3)); s.tubo(m, [q[i], q[i]+e*.16, q[i]+e*.34+V2(0, 0, .05)], [r_*.32, r_*.2, .002], 'u', 6, n=8, traco=False)
        D = lambda g: (lambda a: (math.sin(a), -math.cos(a), g.uniform(-.1, .5)))(g.uniform(-2, 2)); livre = lambda L, m_=1.15: [(p, n) for p, n in L if not (abs(p[0]-.02) < .24 and .42 < p[2] < 1.36 and p[1] < 0) and all(np.linalg.norm(p-q) > u*m_+.03 for q, u in pos)]; zz = lambda p: 'b' if p[2] < .6 else 'c' if p[2] < 1.4 else 'u'
        fungo(s, livre(sorteia(s, F, 22, lambda g: (0, .02, g.uniform(.25, 1.7)), D), 1.6), zz, .095, '#b8622a', .0); musgo(s, livre(sorteia(s, F, 420, lambda g: (0, .02, g.uniform(.3, 1.9)), D)), zz, .13, .009)
    def anima(s, f):
        o = dict(b=(0, 0, 0, 0, 0, 0, .012*sen(f, 45)), c=(.02*sen(f, 45, .6), .03*sen(f, 90), 0, 0, 0, 0, .02*sen(f, 45, 1)), u=(.05*sen(f, 45, 1.2), .06*sen(f, 90, .7), 0)); x = .30*math.copysign(abs(sen(f, 90))**.35, sen(f, 90)); y = .15*sen(f, 130)
        for k in range(s.n_o): o[f'o{k}'] = (y, 0, x)
        return o
# ================= 3. MÃE DAS MÃOS =================
class MaeDasRaizes(Monstro):
    """desce dos troncos em oito braços de raiz, com o rosto de quem ela levou"""
    nome, nivel, poder = 'MÃE DAS RAÍZES', 58, 'Puxa você para a copa'; cor_luz = '#ffa030'; pot = 4.; foco = (0, -1.35, 1.15); traco = .007; alt = 1.95; larg = 1.12
    def monta(s):
        s.osso('c', (0, .1, 1.05)); s.osso('ab', (0, .5, 1.05), 'c'); s.osso('n', (0, -.25, 1.15), 'c'); s.osso('h', (0, -.72, 1.42), 'n'); g = s.g; m = casca('mm_pele', 0, 3., 11., True, .70); R = [E_('ab', (0, .72, 1.12), (.36, .50, .33)), E_('c', (0, .05, 1.08), (.27, .42, .21)), C_('n', (0, -.28, 1.15), (0, -.70, 1.42), .085, .062)]+[E_('c', (0, y, 1.29+.07*math.sin((y+.3)*2.4)), .045) for y in np.linspace(-.3, .45, 7)]+[E_('ab', (0, y, 1.42-.6*(y-.68)**2), .05) for y in np.linspace(.5, 1.05, 5)]
        for k, (a, r) in enumerate(((.50, 1.05), (1.15, 1.10), (1.80, 1.10), (2.45, 1.15))):
            for l, c in ((-1, 'e'), (1, 'd')):
                d = V2(l*math.sin(a), -math.cos(a), 0); b = V2(l*.20, .02-.24*math.cos(a), 1.10); j = b+d*r*.44+V2(0, 0, .52-.05*k); w = b+d*r*.92; w[2] = .13; o, q, h = f'o{c}{k}', f'a{c}{k}', f'm{c}{k}'; s.osso(o, b, 'c'); s.osso(q, j, o); s.osso(h, w, q); R += [E_(o, b, .085), C_(o, b, b*.5+j*.5, .066, .070), C_(o, b*.5+j*.5, j, .070, .045), E_(q, j, .056), C_(q, j, j*.6+w*.4, .052, .055), C_(q, j*.6+w*.4, w, .055, .034)]; s.mao(m, h, w+V2(0, 0, -.01), d+V2(0, 0, -.16), (d[0]*.15, d[1]*.15, 1), .36, .023, .62, .40, .05, [(1, .95, .95), (.62, .5, .54), (.30, .2, .24)], polegar=-l)
        s.massa(m, R, .04, .018, (), .02, lambda P: fibra(.014, 20)(P)+.010*np.sin(P[..., 1]*40)*(np.abs(P[..., 0]) < .33)*(P[..., 2] > 1.)*(P[..., 1] > -.25)*(P[..., 1] < 1.1), lambda P, N, d: (np.clip((P[:, 2]-.0)/1.0, .35, 1)*(.65+.35*ps(P[:, 2], .8, 1.4)))[:, None]*A([1, .95, .95]))
        mascara(s, (0, -.84, 1.50), rot(.10, 0, 0), .98, 'h', 2); ca = mat('mm_cab', ('#1c2812', '#3c5420', '#6a8434'), 7., transl=.2); rz = mat('mm_raiz', ('#1a1210', '#3a281e', '#5a4230'), 8.)
        cb = lambda g: (lambda a, b: (V2(.265*math.sin(a)*math.sin(b), -.80+.20*math.cos(a)*math.sin(b), 1.56+.315*math.cos(b)), V2(math.sin(a), math.cos(a)*.8-.15, .35)))(g.uniform(-1.75, 1.75), g.uniform(.05, 1.35)); fios(s, ca, cb, 260, 1.05, .0085, 'h', lambda p: V2(p[0]*2.5, .3, 0), n=11, ond=.06); fios(s, rz, cb, 90, .95, .012, 'h', lambda p: V2(p[0]*3.5, .4, 0), n=11, ond=.09)
        s.bola(rz, (0, -.755, 1.575), (.268, .175, .315), 'h', m=16); g = s.g; F = lambda P: np.min([dist(P, p) for p in R if p[0] in ('ab', 'c')], 0); L = lambda n: sorteia(s, F, n, lambda g: (0, g.uniform(-.2, 1.1), 1.1), lambda g: (g.normal(0, .8), g.normal(0, .3), 1)); musgo(s, L(260), 'ab', .20, .010); fungo(s, L(9), 'ab', .09, '#a83a2a')
        for y in np.linspace(.35, 1.1, 6): l = (-1, 1)[int(y*10) % 2]; p = V2(l*.10, y, 1.40); s.tubo(m, [p, p+V2(l*.08, .05, .22), p+V2(l*.05, .16, .44)], [.035, .022, .002], 'ab', 7, n=10)
    def anima(s, f):
        o = dict(c=(.02*sen(f, 40), .03*sen(f, 80), 0, 0, 0, .02*sen(f, 40)), ab=(.05*sen(f, 40, 1), 0, .05*sen(f, 80)), n=(.05*sen(f, 80), 0, .10*sen(f, 80, .5)), h=(0, .38+.10*sen(f, 80, 1), 0))
        for k in range(4):
            for i, c in enumerate('ed'):
                w = max(0, sen(f, 60, k*1.7+i*3))**2; l = (1, -1)[i]; o[f'o{c}{k}'] = (0, l*.20*w, 0); o[f'a{c}{k}'] = (0, l*.12*w, 0)
                for j in range(4): o[f'm{c}{k}d{j}'] = (.10*sen(f, 20, j+k), 0, 0)
        return o
# ================= 4. CERVO OCO =================
class CervoOco(Monstro):
    """o rei morto da floresta; o que brilha no peito é o último que ele comeu"""
    nome, nivel, poder = 'CERVO OCO', 72, 'Imita a voz de quem você ama'; cor_luz = '#6aff9a'; pot = 14.; foco = (0, -.75, 1.85); traco = .009; alt = 3.75
    def monta(s):
        s.osso('q', (0, .05, 1.40)); s.osso('t', (0, .05, 1.6), 'q'); s.osso('n', (0, 0, 2.38), 't'); s.osso('h', (0, -.34, 2.68), 'n'); g = s.g; m = mat('ce_pele', ('#120e12', '#251c20', '#3c2e2c', '#5a463c'), 3., (1, 1, .4), .7, aresta='#80684e', sulco=9.); os_ = mat('ce_osso', ('#7a6a4c', '#b8a880', '#e0d4ae', '#f4ecd0'), 4., relevo=.5, aresta='#fffbe8', veia=('#4a3a28', 4.))
        R = [E_('q', (0, .05, 1.40), (.19, .15, .15)), C_('q', (0, .12, 1.42), (0, .20, 1.85), .075, .07), C_('t', (0, .20, 1.85), (0, .16, 2.36), .075, .085), C_('t', (-.36, .06, 2.36), (.36, .06, 2.36), .095), C_('n', (0, .08, 2.38), (0, -.26, 2.66), .115, .085)]
        for l, c in ((-1, 'e'), (1, 'd')):
            s.osso('o'+c, (l*.38, .05, 2.35), 't'); s.osso('a'+c, (l*.66, .16, 1.68), 'o'+c); s.osso('m'+c, (l*.62, -.26, 1.12), 'a'+c); s.osso('l'+c, (l*.13, .05, 1.38), 'q'); s.osso('j'+c, (l*.25, -.22, .92), 'l'+c); s.osso('k'+c, (l*.24, .26, .50), 'j'+c)
            R += [E_('o'+c, (l*.38, .05, 2.36), .125), C_('o'+c, (l*.38, .05, 2.34), (l*.65, .15, 1.70), .090, .055), C_('a'+c, (l*.66, .16, 1.68), (l*.62, -.25, 1.14), .060, .042), C_('l'+c, (l*.13, .05, 1.36), (l*.25, -.20, .95), .125, .075), C_('j'+c, (l*.25, -.21, .92), (l*.24, .25, .52), .070, .048), C_('k'+c, (l*.24, .26, .50), (l*.26, .02, .12), .050, .042)]; s.mao(m, 'm'+c, (l*.62, -.26, 1.12), (l*.02, -.42, -1), (l*.8, -.5, .1), .44, .026, .42, .50, .17, polegar=-l)
            for x in (-.036, .036): s.massa(mat('ce_casco', ('#0a080a', '#241c1e'), 6., brilho=.03, rug=.6), [C_('k'+c, (l*.26+x, .02, .13), (l*.26+x*1.3, -.10, .035), .042, .048)], .02, .014)
            for z in np.linspace(1.72, 2.26, 7): w = .27*math.sin(math.pi*(z-1.50)/1.02)**.7; s.tubo(os_, [(0, .17, z+.06), (l*w*.85, .14, z+.05), (l*w*1.05, -.06, z-.01), (l*w*.62, -.22, z-.06), (l*.035, -.235, z-.05+(.03 if z < 1.8 else 0))], [.018, .024, .022, .019, .013], 't', 7, n=18)
        s.massa(m, R, .05, .021, (), .02, lambda P: .012*ruido(P*A([1, 1, .4]), 18, 4), lambda P, N, d: (.55+.5*ps(P[:, 2], .3, 2.4))[:, None]*np.ones(3)); s.tubo(os_, [(0, -.24, 2.24), (0, -.255, 2.0), (0, -.24, 1.76)], [.026, .024, .012], 't', 7, n=10)
        fo = aceso('ce_fogo', '#4affa0', 2.0); s.bola(fo, (0, -.02, 1.98), (.085, .07, .11), 't', lambda a, d: np.where((ruido(d, 6, 3) > 0)[:, None], A([.8, 1, .85]), A([.2, .75, .5])), m=16, traco=False); [s.tubo(fo, [(.05*math.sin(i*2), .0, 2.05), (.09*math.sin(i*2+.8), -.02, 2.15), (.05*math.sin(i*2+2), .0, 2.27)], [.022, .013, .001], 't', 6, n=9, traco=False, cor=(.35, .9, .6)) for i in range(5)]
        s.T = (np.eye(3), V2(0, -.06, 2.56), 1.); X = [E_('h', (l*.105, -.36, .15), (.052, .10, .050)) for l in (-1, 1)]+[E_('h', (l*.030, -.86, -.075), (.020, .055, .034)) for l in (-1, 1)]+[E_('h', (l*.075, -.60, -.02), (.022, .09, .020)) for l in (-1, 1)]
        s.massa(os_, [E_('h', (0, -.22, .16), (.145, .185, .135)), E_('h', (0, -.36, .12), (.135, .14, .095)), C_('h', (0, -.42, .06), (0, -.84, -.09), .090, .050), E_('h', (0, -.30, .235), (.06, .16, .04))]+[C_('h', (l*.11, -.30, .20), (l*.135, -.42, .185), .030, .020) for l in (-1, 1)]+[C_('h', (l*.10, -.42, .02), (l*.05, -.80, -.12), .028, .020) for l in (-1, 1)], .025, .0105, X, .008, lambda P: .004*ruido(P, 34, 5), lambda P, N, d: np.where((d < .005)[:, None], .02, (1-.6*ps(-d, -.04, -.003))[:, None]*np.ones(3))); s.osso('q2', (0, -.26, 2.56), 'h')
        s.massa(os_, [C_('q2', (l*.085, -.22, .0), (l*.03, -.74, -.235), .028, .020) for l in (-1, 1)]+[E_('q2', (0, -.74, -.24), (.045, .05, .022))], .02, .011); [(s.dente((l*(.093-.05*t), -.44-.36*t, -.02-.105*t), (0, -.05, -1), .052, .013, 'h', os_), s.dente((l*(.075-.04*t), -.36-.34*t, -.065-.14*t), (0, 0, 1), .045, .012, 'q2', os_)) for l in (-1, 1) for t in np.linspace(0, 1, 9)]
        for l in (-1, 1): s.bola(PRETO(), (l*.085, -.33, .15), .055, 'h', m=8, traco=False); s.bola(aceso('ce_olho', '#7affb0', 7.), (l*.112, -.395, .152), .0155, 'h', m=8, traco=False)
        s.T = None; ga = mat('ce_galh', ('#2c2018', '#54402c', '#8a7048'), 5., (1, 1, .4), .7, aresta='#c8ac78'); mu = mat('ce_musgo', ('#2a3a1c', '#5a7a34'), 5.)
        for l in (-1, 1):
            G = s.tubo(ga, [(l*.07, -.22, 2.82), (l*.30, -.06, 3.02), (l*.62, -.10, 3.18), (l*.74, -.22, 3.62)], [.046, .040, .032, .005], 'h', 9, n=24, gomo=.05)
            for i, d, c in ((5, (l*-.1, -.35, 1), .34), (9, (l*-.25, -.3, 1), .44), (13, (l*-.05, -.5, 1), .40), (16, (l*.9, -.2, .35), .36), (19, (l*.7, -.35, .5), .26), (12, (l*.4, .5, .3), .24)): e = uni(V2(*d)); s.tubo(ga, [G[i], G[i]+e*c*.5+V2(l*.05, 0, 0), G[i]+e*c], [.028, .019, .003], 'h', 7, n=10)
            for i in range(2, 22): p = G[i]+g.normal(0, .02, 3); L = g.uniform(.10, .46); s.tubo(mu, [p, p+V2(.01, 0, -L*.5), p+V2(g.normal(0, .02), 0, -L)], [.006, .011, .001], 'h', 5, n=6, traco=False)
        ca = mat('ce_pelo', ('#0c090c', '#241a1a', '#3a2a24'), 6.)
        for N, (ax, ay, z0, z1), L in ((420, (.43, .20, 2.30, 2.48), .62), (260, (.20, .17, 2.40, 2.62), .42)): fios(s, ca, lambda g: (lambda a, z: (V2(ax*math.sin(a), .06-.0*a-(.10 if L < .5 else 0)*(z-2.4)*4+ay*math.cos(a), z), V2(math.sin(a), math.cos(a), .1)))(g.uniform(-2.0, 2.0), g.uniform(z0, z1)), N, L, .009, 't', lambda p: V2(p[0], .3, 0), ond=.07, n=7)
        for l in (-1, 1): fios(s, ca, lambda g: (V2(l*.66+g.normal(0, .035), .17+g.normal(0, .03), 1.70+g.uniform(-.1, .2)), V2(l*.4, .6, 0)), 50, .34, .008, 'a'+('e' if l < 0 else 'd'), 0*V2(0, 0, 0), n=6); fios(s, ca, lambda g: (V2(l*.20+g.normal(0, .07), .02+g.normal(0, .08), 1.25+g.uniform(-.2, .12)), V2(l*.4, .3, 0)), 120, .30, .009, 'l'+('e' if l < 0 else 'd'), V2(l*.1, .1, 0), n=8, ond=.03)
    def anima(s, f):
        o = dict(t=(.03*sen(f, 70), 0, .03*sen(f, 140), 0, 0, 0, .008*sen(f, 70)), n=(.05*sen(f, 70, .5), 0, .12*sen(f, 140)), h=(.10+.04*sen(f, 70, 1), .20+.06*sen(f, 140, 1), 0), q2=(.10+.16*max(0, sen(f, 70, 1))**2, 0, 0), oe=(.04*sen(f, 70, 1), .05, 0), od=(.04*sen(f, 70, 1.6), -.05, 0), ae=(-.25+.05*sen(f, 70), 0, 0), ad=(-.10+.05*sen(f, 70, 1), 0, 0))
        for c in 'ed':
            for k in range(4): o[f'm{c}d{k}'] = (.22*sen(f, 26, k*.8), 0, 0)
        return o
# ================= 5. BOCARRA =================
class Toca(Monstro):
    """parece um buraco no barranco, até o barranco levantar; no fundo da garganta tem alguém olhando"""
    nome, nivel, poder = 'A TOCA', 47, 'Engole até a luz'; cor_luz = '#ffb020'; pot = 9.; foco = (0, -.95, 1.0); traco = .009; alt = 1.95; larg = 1.12
    def monta(s):
        s.osso('c', (0, 0, .95)); s.osso('ma', (0, .1, .70), 'c'); g = s.g; m = mat('bo_terra', ('#1a100c', '#33211a', '#543a28', '#765a3c'), 3., relevo=.9, topo=('#2c4a1a', '#6c9034'), corte=.52, aresta='#a08458'); gg = mat('bo_garg', ('#3a0612', '#6e1020', '#a82a34'), 4., relevo=.8, brilho=.16, rug=.35)
        R = [E_('c', (0, .10, 1.08), (.66, .52, .60)), E_('c', (0, .22, 1.45), (.44, .36, .30)), E_('ma', (0, -.02, .72), (.58, .48, .34))]+[E_('c', (.12*math.sin(i*2.1), .42+.05*math.cos(i), 1.62-.13*i), .10-.006*i) for i in range(7)]
        for l, c in ((-1, 'e'), (1, 'd')):
            s.osso('o'+c, (l*.58, .10, 1.22), 'c'); s.osso('a'+c, (l*1.02, .16, .98), 'o'+c); s.osso('m'+c, (l*1.05, -.22, .22), 'a'+c); s.osso('p'+c, (l*.22, .15, .5), 'ma'); R += [E_('o'+c, (l*.62, .10, 1.22), (.25, .24, .25)), C_('o'+c, (l*.66, .10, 1.20), (l*1.02, .16, .98), .17, .12), E_('a'+c, (l*1.03, .17, .97), .125), C_('a'+c, (l*1.02, .14, .95), (l*1.05, -.18, .30), .125, .085), C_('p'+c, (l*.22, .15, .5), (l*.25, .05, .22), .07, .05), C_('p'+c, (l*.25, .05, .22), (l*.25, -.04, .10), .045, .035)]; s.mao(m, 'm'+c, (l*1.05, -.20, .16), (l*.12, -1, -.18), (0, -.2, 1), .52, .050, .62, .42, .13, polegar=-l)
        bo = [E_('c', (0, -.34, .98), (.47, .50, .40))]; s.massa(m, R, .07, .021, bo, .035, lambda P: .030*ruido(P, 8, 2)+.020*np.abs(ruido(P, 19, 5))+.008*ruido(P, 40, 7)+.010*np.sin(np.hypot(P[..., 0], (P[..., 2]-.98)*1.1)*62)*(P[..., 1] < -.12)*(np.hypot(P[..., 0]/.47, (P[..., 2]-.98)/.40) < 1.45), lambda P, N, d: np.where((d < .035)[:, None], A([.42, .04, .08])*(.25+.75*ps(-P[:, 1], -.10, .45))[:, None], (.62+.42*ps(P[:, 2], .3, 1.6))[:, None]*np.ones(3)))
        dm = mat('bo_dente', ('#4a3420', '#8a6a42', '#c4a470', '#e0cc9c'), 6., (1, 1, .4), .6)
        for k, (ra, rb, y, n, h, r) in enumerate(((.455, .385, -.36, 22, .23, .040), (.40, .335, -.20, 20, .17, .032), (.31, .26, -.06, 17, .12, .025))):
            for i in range(n): a = (i+.5*k)/n*6.283+g.normal(0, .04); e = V2(math.sin(a), 0, math.cos(a)); p = V2(ra*e[0], y+.12*abs(e[0])*(k == 0), .98+rb*e[2]); s.dente(p, -e*V2(1, 1, .95)+V2(0, -.35+.2*k, 0), h*g.uniform(.65, 1.2)*(1+.35*abs(e[2])), r*g.uniform(.8, 1.15), 'ma' if e[2] < -.2 else 'c', curva_=.18, mt=dm, cor=A([1, .94, .80])*(1-.18*k))
        s.osso('ol', (0, .06, 1.03), 'c'); s.olho((0, .04, 1.03), .150, (0, -1, .03), 'ol', '#ffa818', 'fenda', '#e6c8a0', 1.3)
        L = [(0, .02, .74), (.03, -.40, .64), (.05, -.78, .50), (.10, -.98, .20), (.24, -1.16, .05), (.46, -1.12, .09)]; [s.osso(f'l{i}', L[i+1], 'ma' if i == 0 else f'l{i-1}') for i in range(3)]; s.tubo(gg, L, [.14, .15, .125, .10, .07, .012], ['ma', 'l0', 'l1', 'l2'], 14, n=36, achata=.42, gomo=.03, cor=[(.5, .4, .4), (1.3, 1.1, 1.1), (1.3, 1.1, 1.1)])
        F = lambda P: np.min([dist(P, p) for p in R if p[0] in 'c'], 0); ci = lambda g: (g.uniform(-.4, .4), .15, 1.1); L = lambda n: [(p, q) for p, q in sorteia(s, F, n, ci, lambda g: (g.normal(0, .8), g.normal(.1, .6), 1.)) if p[2] > 1.30]
        cp = mat('bo_capim', ('#2c4a1a', '#5c8030', '#94ac48'), 4., transl=.3); [s.folha(cp, p-n*.02, uni(V2(g.normal(0, .5), g.normal(0, .5), 1)+n*.5), g.uniform(.12, .34), .013, 'c', .6, n=6, cor=np.ones(3)*g.uniform(.6, 1.3)) for p, n in L(620)]; fungo(s, L(9), 'c', .11, '#c8702a'); ra = mat('mm_raiz', ('#1a1210', '#3a281e', '#5a4230'), 8.)
        for i in range(24): a = g.uniform(-1.9, 1.9); p = V2(.50*math.sin(a), -.28+.10*abs(math.sin(a)), .98+.44*math.cos(a)); L_ = g.uniform(.12, .42); s.tubo(ra, [p+V2(0, .10, .05), p+V2(0, -.07, -.02), p+V2(g.normal(0, .04), -.10, -L_*.6), p+V2(g.normal(0, .07), -.07, -L_)], [.024, .020, .011, .001], 'c', 6, n=12, traco=False)
        for x, y, h, k in ((-.34, .25, .85, 1), (.30, .30, .62, -1)): q = s.tubo(casca('bo_arv', 0), [(x, y, 1.45), (x+.06*k, y, 1.45+h*.5), (x-.10*k, y+.05, 1.5+h)], [.075, .048, .006], 'c', 9, n=16, gomo=.05); [s.tubo(casca('bo_arv', 0), [q[i], q[i]+uni(V2(g.normal(), g.normal(0, .5), .5))*.18, q[i]+uni(V2(g.normal(), g.normal(0, .5), .7))*.36], [.024, .015, .002], 'c', 6, n=8) for i in (6, 8, 10, 12, 14)]
        for l, c in ((-1, 'e'), (1, 'd')): musgo(s, [(V2(l*(.55+.45*t), .02+g.normal(0, .1), 1.40-.30*t), uni(V2(l*.3, g.normal(0, .8), .6))) for t in g.random(110)], 'o'+c, .24, .011); musgo(s, [(V2(l*(1.03+g.normal(0, .06)), .1-.25*t, .98-.6*t), uni(V2(l, g.normal(0, .8), 0))) for t in g.random(60)], 'a'+c, .20, .010)
    def anima(s, f):
        q = max(0, sen(f, 60)); o = dict(c=(.04*sen(f, 60), .03*sen(f, 120), 0, 0, 0, .02*sen(f, 60)), ma=(.02+.13*q, 0, 0), ol=(.12*sen(f, 75), 0, .30*math.copysign(abs(sen(f, 90))**.4, sen(f, 90))), l0=(.04*sen(f, 45), 0, .08*sen(f, 60)), l1=(.05*sen(f, 45, 1), 0, .12*sen(f, 60, 1)), l2=(0, 0, .18*sen(f, 60, 2)))
        for c in 'ed':
            for k in range(4): o[f'm{c}d{k}'] = (.10*sen(f, 30, k), 0, 0)
        return o
# ================= 6. CORUJA VELHA =================
class CorujaVelha(Monstro):
    """a cabeça dela vira inteira; quando o bico abre, abre até o peito"""
    nome, nivel, poder = 'CORUJA VELHA', 39, 'Vê no escuro o seu medo'; cor_luz = '#ffb020'; pot = 6.; foco = (0, -1.0, 2.1); traco = .007; alt = 2.95; larg = 1.05
    def monta(s):
        g = s.g; s.osso('c', (0, .1, 1.1)); s.osso('h', (0, -.05, 2.05), 'c'); s.osso('ma', (0, -.20, 1.98), 'h'); fs = [mat('cv_p%d' % k, c, 7., (1, 1, .5), .4, transl=.12) for k, c in enumerate((('#1a1210', '#3a2a20', '#5c4632'), ('#2a2018', '#544030', '#846a4c'), ('#120d0e', '#241a18', '#3c2c24'), ('#5a4c3c', '#94846a', '#c4b492')))]; pe = mat('cv_couro', ('#1c1412', '#3a2c24', '#5e4a3a'), 5., relevo=.7); os_ = mat('ce_osso', ('#7a6a4c', '#b8a880', '#e0d4ae', '#f4ecd0'), 4., relevo=.5, aresta='#fffbe8', veia=('#4a3a28', 4.))
        R = [E_('c', (0, .12, 1.32), (.50, .42, .62)), E_('c', (0, .06, 1.72), (.42, .36, .34)), C_('c', (0, .25, .85), (0, .55, .45), .20, .08)]; Ro = [E_('h', (0, .0, 2.32), (.44, .34, .38))]
        F = s.massa(pe, R, .05, .024); H = s.massa(pe, Ro, .03, .018, [E_('h', (l*.175, -.40, 2.38), (.150, .16, .150)) for l in (-1, 1)]+[E_('h', (0, -.36, 2.10), (.085, .22, .20))], .02, None, lambda P, N, d: np.where((d < .02)[:, None], .06, .8)*np.ones(3))
        def pena(p, n, o, L, w, k, baixo=1., fora=.22): s.folha(fs[k], p, uni(V2(0, 0, -baixo)+n*fora+g.normal(0, .10, 3)), L, w, o, .05, cima=tuple(n), n=7, cor=np.ones(3)*g.uniform(.55, 1.25))
        for i in range(1500):
            z = g.uniform(.82, 2.0); a = g.uniform(-math.pi, math.pi); p = s.toca(F, (0, .10, z), (math.sin(a), -math.cos(a), 0)); n = uni((p-V2(0, .1, 1.45))*V2(1, 1, .4)); f_ = abs(a) < .85; pena(p-n*.01, n, 'c', g.uniform(.16, .28), g.uniform(.040, .062), (3 if g.random() < .45 else 1) if f_ else int(g.integers(3)))
        for i in range(900):
            d = uni(V2(g.normal(), g.normal(.25, .9), g.normal(.1, .8))); p = s.toca(H, (0, .02, 2.30), d); frente = p[1] < -.16 and abs(p[0]) < .36 and 1.95 < p[2] < 2.60
            if not frente: pena(p, d, 'h', g.uniform(.12, .22), .042, int(g.integers(3)), .8, .35)
        for l in (-1, 1): # disco do rosto: penas em leque em volta de cada olho
            c = V2(l*.175, -.33, 2.38)
            for k, (r0, L, w, m_) in enumerate(((.150, .15, .030, 3), (.158, .11, .024, 1), (.150, .07, .018, 2))):
                for a in np.linspace(0, 6.283, 40-6*k)[:-1]: d = V2(math.cos(a), 0, math.sin(a)); p = c+d*r0+V2(0, .02-.018*k+.10*(abs(c[0]+d[0]*r0)/.4)**2, 0); s.folha(fs[m_], p, uni(d+V2(0, -.10+.38*max(0, l*d[0]), 0)), L*g.uniform(.8, 1.2), w, 'h', .0, cima=(0, -1, .01), n=6, cor=np.ones(3)*g.uniform(.6, 1.2))
            s.osso('o%d' % l, c+V2(0, .03, 0), 'h'); s.olho(c+V2(0, .02, 0), .150, (l*.10, -1, 0), 'o%d' % l, '#ff8a10', 'bola', '#140805', 1.1, tam=.15); s.bola(pe, c+V2(0, .02, 0), .158, 'h', (.5, .45, .45), m=18, eixo=(-l*.45, .15, 1), corta=.98)
            for k in range(9): q = V2(l*(.20+.018*k), -.05, 2.62+.004*k); s.folha(fs[k % 3], q, uni(V2(l*(.35+.05*k), .1, 1)), .42-.022*k, .034, 'h', -.15, cima=(0, -1, .1), n=7)
        s.tubo(os_, [(0, -.32, 2.34), (0, -.47, 2.28), (0, -.52, 2.16), (0, -.47, 2.05)], [.055, .060, .040, .003], 'h', 12, n=16); gg = mat('bo_garg', ('#3a0612', '#6e1020', '#a82a34'), 4., relevo=.5, brilho=.4, rug=.2); s.bola(gg, (0, -.13, 2.04), (.095, .06, .19), 'h', (.35, .3, .3), m=12, traco=False)
        s.tubo(os_, [(0, -.24, 1.98), (0, -.38, 1.90), (0, -.42, 1.84)], [.070, .050, .006], 'ma', 10, n=8, achata=.5); [s.dente((l*(.082-.02*abs(t)), -.29-.03*(1-abs(t)), 2.08+.17*t), (-l, -.5, 0), .055, .013, 'h' if t > -.3 else 'ma', os_) for l in (-1, 1) for t in np.linspace(-.85, .85, 9)]; s.tubo(gg, [(0, -.18, 1.98), (0, -.36, 1.96), (.02, -.50, 1.84), (.05, -.50, 1.64)], [.04, .036, .024, .004], 'ma', 8, n=14, achata=.4)
        for l, c in ((-1, 'e'), (1, 'd')): # asa que termina em mão, e pé de garra
            s.osso('a'+c, (l*.42, .10, 1.86), 'c'); s.osso('b'+c, (l*.82, .20, 1.46), 'a'+c); s.osso('m'+c, (l*.92, -.12, .98), 'b'+c); s.massa(pe, [C_('a'+c, (l*.38, .10, 1.86), (l*.82, .20, 1.46), .12, .075), C_('b'+c, (l*.82, .20, 1.46), (l*.92, -.11, 1.0), .075, .045)], .03, .018); s.mao(pe, 'm'+c, (l*.92, -.12, .98), (l*.08, -.35, -1), (l*.9, -.4, .1), .42, .024, .5, .45, .17, polegar=-l)
            for i in range(230): t = g.random(); p = V2(l*(.38+.44*t), .10+.10*t, 1.88-.42*t); d = uni(V2(l*.4, g.normal(0, .9), .3)); pena(p+d*.10*(1-.4*t), d, 'a'+c, g.uniform(.20, .34), .052, int(g.integers(3)))
            for i in range(26): t = i/25; p = V2(l*(.55+.36*t), .16+.06*math.sin(t*3)-.20*max(0, t-.6), 1.70-.55*t); s.folha(fs[(0, 1, 2)[i % 3]], p, uni(V2(l*(.10+.10*t), .35, -1)), .85-.25*abs(t-.4), .055, 'b'+c if t > .5 else 'a'+c, .1, cima=(l, .2, .2), n=9, cor=np.ones(3)*g.uniform(.6, 1.1))
            for i in range(80): t = g.random(); p = V2(l*(.82+.10*t), .20-.28*t, 1.46-.40*t); d = uni(V2(l*.7, g.normal(0, .8), .2)); pena(p+d*.05, d, 'b'+c, g.uniform(.14, .22), .040, int(g.integers(3)))
            s.osso('p'+c, (l*.22, .10, .85), 'c'); s.tubo(pe, [(l*.22, .10, .92), (l*.26, -.02, .50), (l*.25, .08, .12)], [.13, .060, .045], 'p'+c, 10, n=14, gomo=.04); [s.tubo(pe, [(l*.25, .06, .12), (l*.25+x, y*.6, .12), (l*.25+x*1.7, y, .05)], [.045, .042, .030], 'p'+c, 8, n=8) is None or s.tubo(mat('mm_unha', ()), [(l*.25+x*1.7, y, .05), (l*.25+x*2.0, y*1.35, .09), (l*.25+x*2.15, y*1.55, .0)], [.028, .020, .001], 'p'+c, 7, n=8) for x, y in ((-.10, -.24), (0, -.30), (.10, -.24), (0, .28))]
            for i in range(60): d = uni(V2(g.normal(), g.normal(), 0)); pena(V2(l*.22, .08, g.uniform(.62, .95))+d*.11, d, 'p'+c, .20, .04, int(g.integers(3)))
        fungo(s, sorteia(s, F, 6, lambda g: (0, .1, g.uniform(1.4, 1.9)), lambda g: (g.choice([-1, 1]), .3, .3)), 'c', .10, '#c8702a'); musgo(s, sorteia(s, F, 130, lambda g: (0, .1, 1.9), lambda g: (g.normal(), g.normal(.2, .7), .6)), 'c', .22, .010)
    def anima(s, f):
        x = sen(f, 120); v = math.copysign(abs(x)**.4, x); o = dict(c=(.02*sen(f, 60), 0, 0, 0, 0, .012*sen(f, 60), .006*sen(f, 60)), h=(.10, .62+.30*v, .10+.10*v), ma=(.42+.20*max(0, sen(f, 60, 1)), 0, 0), ae=(.05*sen(f, 60), .06+.05*sen(f, 60, 1), 0), ad=(.05*sen(f, 60, .5), -.06-.05*sen(f, 60, 1.5), 0), be=(-.10, 0, 0), bd=(-.10, 0, 0)); 
        for c in 'ed':
            for k in range(4): o[f'm{c}d{k}'] = (.22*sen(f, 24, k*.9), 0, 0)
        return o
# ================= 7. CAPUZ =================
class GuiaDeFolhas(Monstro):
    """oferece luz a quem se perdeu; ninguém voltou para dizer onde ele leva"""
    nome, nivel, poder = 'O GUIA DE FOLHAS', 66, 'Apaga quem segue a luz'; cor_luz = '#a8ff50'; pot = 20.; foco = (-.30, -1.45, 1.45); traco = .008; alt = 2.75
    def monta(s):
        s.osso('c', (0, 0, 1.2)); s.osso('b', (0, 0, .8), 'c'); s.osso('h', (0, 0, 2.05), 'c'); g = s.g; m = mat('cp_pano', ('#0c0a08', '#1e1812', '#342a1c', '#4e4028'), 2.2, (1, 1, .35), .8, aresta='#7a6844', transl=.1); n, K = 180, 44; q = np.arange(n)/n*2*np.pi; v, c = [], []; barra = .30+.16*np.sin(q*5+1)+.10*np.sin(q*13)+.07*np.sin(q*29); 
        for i in range(K+1):
            u = i/K; z = 2.12*(1-u)+(barra)*u; r = .20+.30*u**.45+.26*u**2; dob = 1+(.05+.15*u)*np.sin(q*11+2.2*np.sin(q*2)+u*2)*ps(u, .05, .5)+.05*u*np.sin(q*23+1); fr = np.exp(-(np.angle(np.exp(1j*q))/.16)**2)*ps(u, .18, .4)*(1-ps(u, .85, 1.))*.5; v += list(np.stack([r*1.12*dob*(1-fr)*np.sin(q), -r*.86*dob*(1-fr)*np.cos(q), z], 1)); c += list(np.ones((n, 3))*(1-.35*u)*(1-fr*1.5)[:, None])
        W = np.repeat(np.linspace(0, 1, K+1), n); s.poe(m, v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(K) for j in range(n)], c, dict(c=1-ps(W, .3, .9), b=ps(W, .3, .9)))
        s.massa(m, [E_('h', (0, .04, 2.30), (.29, .29, .34)), C_('h', (0, .10, 2.50), (0, .30, 2.72), .12, .02), E_('c', (0, .02, 2.02), (.40, .28, .16))], .06, .018, [E_('h', (0, -.24, 2.27), (.195, .34, .27))], .02, lambda P: .010*ruido(P*A([1, 1, .5]), 9, 2)+.012*np.sin(np.arctan2(P[..., 0], P[..., 2]-2.2)*9), lambda P, N, d: np.where((d < .03)[:, None], .10, 1.)*np.ones(3)); s.bola(PRETO(), (0, .10, 2.27), (.20, .12, .27), 'h', m=12, traco=False)
        g_ = mat('cp_geng', ('#1a0810', '#40101c'), 6., brilho=.4, rug=.2); s.osso('es', (0, -.04, 2.27), 'h')
        for k in range(5): rr = .155-.027*k; y = -.10+.030*k; s.tubo(g_, [(rr*math.sin(a), y, 2.27+rr*1.30*math.cos(a)) for a in np.linspace(0, 6.283, 25)], [.015]*2, 'es', 7, n=36, traco=False); [s.dente((rr*math.sin(a), y-.006, 2.27+rr*1.30*math.cos(a)), (-math.sin(a), -.35, -math.cos(a)), .052-.005*k, .0085, 'es', cor=A([1, .96, .86])*(1-.12*k)) for a in np.arange(20-3*k)/(20-3*k)*6.283+k*.17]
        s.bola(aceso('cp_fundo', '#c8ff70', 5.), (0, .045, 2.27), .018, 'es', m=8, traco=False); pl = casca('cp_mao', 2, 4., 14., False); s.maos = []
        for i, (l, z, x, y, dx, dz) in enumerate(((-1, 1.50, -.42, -.80, 0, 0), (1, 1.42, .46, -.72, .3, .5), (1, 1.02, .30, -.66, .5, -.3), (-1, .98, -.34, -.62, -.5, -.4), (1, 1.70, .20, -.52, -.5, .5), (-1, 1.72, -.17, -.50, .4, .6), (1, .70, .10, -.60, .1, -.8), (-1, .66, -.46, -.50, -.6, -.5))):
            o, h = f'br{i}', f'ma{i}'; b = V2(l*.04, -.26, 1.0+.55*(z-1.0)); p = V2(x, y, z); s.osso(o, b, 'c'); s.osso(h, p, o); j = (b+p)/2+V2(l*.13, .02, -.10); s.tubo(pl, [b, j, p], [.034, .040, .026], o, 9, n=14, cor=[(.12, .12, .2), (.7, .7, .75), (1, 1, 1)]); s.maos.append(h); d = V2(dx, -.8, dz) if i else V2(0, -.6, -.75); s.mao(pl, h, p, d, (l*.2, -.35, 1) if i else (0, -1, .5), .29, .0165, .5 if i else .12, .45 if i else 1.3, .06, [(1, 1, 1), (.6, .6, .7), (.25, .25, .35)], polegar=-l)
        fe = mat('cp_ferro', ('#1c1814', '#3c3228', '#5c4c3a'), 6., brilho=.3); lz = aceso('cp_luz', '#a8ff50', 3.2); L = V2(-.42, -.98, 1.0); s.osso('la', L+V2(0, 0, .42), 'ma0'); s.tubo(fe, [L+V2(.09*math.cos(a), 0, .30+.13*math.sin(a)) for a in np.linspace(0, math.pi, 9)], [.009]*2, 'la', 6, n=14); [s.tubo(fe, [L+V2(0, 0, a), L+V2(0, 0, b)], [r, q], 'la', 6, n=2, liso=False) for a, b, r, q in ((.22, .32, .135, .03), (.20, .23, .14, .14), (-.03, .0, .13, .13), (-.06, -.03, .09, .11))]; [s.tubo(fe, [L+V2(.115*math.cos(a), .115*math.sin(a), -.01), L+V2(.115*math.cos(a), .115*math.sin(a), .21)], [.011]*2, 'la', 5, n=2) for a in np.arange(6)*1.047]; s.bola(lz, L+V2(0, 0, .10), (.055, .055, .085), 'la', lambda a, d: np.where((ruido(d, 5, 2) > 0)[:, None], 1.3, .75)*np.ones(3), m=14, traco=False)
        fs = [mat('cp_f%d' % k_, c_, 5., (1, 1, 1), .3, transl=.25) for k_, c_ in enumerate((('#2a1a10', '#523420', '#7a5430'), ('#3a1c10', '#6e3418', '#9a5626'), ('#28301a', '#465428', '#6c7836'), ('#1e1612', '#3a2c20', '#5a4630')))]
        for i in range(1500):
            u = g.uniform(.0, 1.)**.85; a = g.uniform(-math.pi, math.pi); j_ = int((a % 6.2832)/6.2832*n) % n; p = A(v[int(u*K)*n+j_]); o = V2(math.sin(a), -math.cos(a), 0); s.folha(fs[int(g.integers(4))], p+o*.012, uni(V2(0, 0, -1)+o*g.uniform(.12, .5)+g.normal(0, .22, 3)), g.uniform(.13, .27), g.uniform(.035, .062), 'c' if u < .5 else 'b', .1, cima=tuple(o), n=6, cor=np.ones(3)*g.uniform(.5, 1.25))
        for i in range(330): d = uni(V2(g.normal(), g.normal(.35, .8), g.normal(.3, .8))); p = V2(0, .04, 2.30)+d*V2(.30, .30, .35); (p[1] > -.17 or p[2] > 2.57) and s.folha(fs[int(g.integers(4))], p, uni(V2(0, 0, -1)+d*.5+g.normal(0, .25, 3)), g.uniform(.12, .22), .045, 'h', .1, cima=tuple(d), n=6, cor=np.ones(3)*g.uniform(.5, 1.25))
        for i in range(420): a = g.uniform(-math.pi, math.pi); t = g.random(); o = V2(math.sin(a), -math.cos(a), 0); s.folha(fs[int(g.integers(4))], V2(.41*math.sin(a), .02-.30*math.cos(a), 1.96+.16*t)*V2(1-.25*t, 1-.25*t, 1), uni(V2(0, 0, -1)+o*.7+g.normal(0, .25, 3)), g.uniform(.15, .27), .055, 'c', .2, cima=tuple(o), n=6, cor=np.ones(3)*g.uniform(.5, 1.25))
        ga = casca('cp_ga', 0, topo=False)
        for l in (-1, 1): q = s.tubo(ga, [(l*.14, .06, 2.56), (l*.30, .08, 2.82), (l*.24, .02, 3.05), (l*.42, .0, 3.28)], [.040, .030, .020, .002], 'h', 8, n=18, gomo=.05); [s.tubo(ga, [q[i], q[i]+uni(V2(l*w, -.2, .6))*c_], [.018, .001], 'h', 6, n=6) for i, w, c_ in ((6, 1, .26), (10, -.8, .22), (13, 1, .20))]
    def anima(s, f):
        o = dict(c=(.03*sen(f, 60), .03*sen(f, 120), 0, 0, 0, .05*sen(f, 60)), b=(.06*sen(f, 60, 1.2), .05*sen(f, 120, 1), 0), h=(.10+.04*sen(f, 60, .6), .14+.06*sen(f, 120, .8), 0), es=(0, f*.05, 0), la=(.10*sen(f, 45), .16*sen(f, 60), 0))
        for i, h in enumerate(s.maos):
            o[f'br{i}'] = (.05*sen(f, 50, i), 0, .07*sen(f, 70, i*1.7))
            for k in range(4): i and o.__setitem__(f'{h}d{k}', (.22*sen(f, 20, k*.9+i), 0, 0))
        return o
# ================= 8. LACRAIA DE CARAS =================
class Lacraia(Monstro):
    """mora embaixo do tronco podre; cada anel usa o rosto de quem dormiu perto"""
    nome, nivel, poder = 'LACRAIA DE CARAS', 85, 'Fala com a voz de todos'; cor_luz = '#ffa030'; pot = 5.; foco = (0, -1.5, 1.9); traco = .008; alt = 3.05; larg = 1.05
    def monta(s):
        g = s.g; m = mat('lc_casca', ('#120a08', '#2a1610', '#4c2818', '#744022'), 3., relevo=.8, brilho=.10, rug=.4, topo=('#2c4a1a', '#6c9034'), corte=.72, aresta='#b07a48'); mp = mat('lc_pata', ('#3a1410', '#8a3a1c', '#d07a30'), 5., relevo=.4, brilho=.25, aresta='#ffc070'); C = curva([(.55, 2.3, .28), (-.60, 1.75, .26), (.45, 1.05, .28), (.10, .42, .55), (-.12, .20, 1.25), (.05, -.05, 1.95), (0, -.42, 2.52)], 13); s.N = 14
        for i, p in enumerate(C):
            t = uni(C[min(i+1, 13)]-C[max(i-1, 0)]); o = f's{i}'; s.osso(o, p, 'r' if i == 0 else f's{i-1}') if i > 6 else s.osso(o, p); lad = uni(np.cross(t, V2(0, 0, 1) if i < 7 else V2(0, 1, .25))); lad = lad if lad[0] > 0 else -lad; fr = np.cross(lad, t); fr = -fr if (fr[2] > 0 if i < 7 else fr[1] > 0) else fr; Rm = np.stack([lad, -fr, uni(np.cross(lad, -fr))], 1); Rm[:, 2] *= np.sign(np.linalg.det(Rm)); w = .33-.012*abs(i-8)-.07*(i < 3)
            s.T = (Rm, p, 1.); s.massa(m, [E_(o, (0, .06, 0), (w, .17, .235)), E_(o, (0, .10, -.05*np.sign(Rm[:, 2]@t)), (w*.92, .15, .22))], .03, .022, desl=lambda P: .010*ruido(P, 14, i)+.012*np.sin(P[..., 2]*40), cor=lambda P, N, d: (.55+.6*ps(P[:, 1], -.05, .2))[:, None]*np.ones(3)); s.T = None
            for l in (-1, 1): b = p+lad*l*w*.85-fr*.03; ch = i < 7; q = b+lad*l*.36+(V2(0, 0, .18) if ch else fr*.10+t*.10); e = b+lad*l*.60-(V2(0, 0, b[2]) if ch else -fr*.36-t*(.05)); s.osso(f'p{i}{l}', b, o); s.tubo(mp, [b, q, q*.4+e*.6+lad*l*.05, e], [.050, .046, .030, .004], f'p{i}{l}', 8, n=14, cor=[(.5, .4, .4), (.8, .7, .7), (1.2, 1.2, 1.2)])
            if 7 <= i < 13: mascara(s, p+fr*.10, Rm@rot(0, g.normal(0, .16), 0) if Rm[2, 2] > 0 else Rm@np.diag([-1., 1, -1])@rot(0, g.normal(0, .16), 0), .80, o, (2, 1, 0, 3, 2, 1)[i-7])
        s.osso('h', C[13], 's12'); mascara(s, C[13]+V2(0, -.20, .16), rot(.12, 0, 0), 1.35, 'h', 0); 
        for l in (-1, 1): c = C[13]; s.tubo(m, [c+V2(l*.24, -.10, -.10), c+V2(l*.46, -.42, -.18), c+V2(l*.30, -.72, -.22), c+V2(l*.07, -.74, -.24)], [.075, .070, .045, .004], 'h', 10, n=18, cor=[(1, 1, 1), (1.2, 1, 1), (2.4, 1.6, 1.2)]); s.tubo(mp, [c+V2(l*.12, -.05, .50), c+V2(l*.45, -.35, .95), c+V2(l*1.0, -.55, .85), c+V2(l*1.35, -.70, .40)], [.026, .020, .014, .003], 'h', 7, n=26, gomo=.12)
        F = lambda P, i: np.linalg.norm(P-C[i], axis=-1)-.3
        for i in range(13):
            tr = uni(C[i+1]-C[i]); musgo(s, [(C[i]+uni(d)*A([.30, .26, .26]), uni(d)) for d in (g.normal(0, 1, (26, 3))+(V2(0, 0, 1.2) if i < 7 else V2(0, 1.4, 0)))], f's{i}', .16, .010); i % 2 and fungo(s, [(C[i]+(V2(.14, 0, .24) if i < 7 else V2(.22*(-1)**(i//2), .16, .05)), V2(.2, 0, 1) if i < 7 else V2(.6*(-1)**(i//2), .6, .4))], f's{i}', .10, '#c8702a')
    def anima(s, f):
        o = {f's{i}': (.022*sen(f, 60, -i*.5), .028*sen(f, 90, -i*.6), .02*sen(f, 90, -i*.6)) for i in range(7, 14)}; o['h'] = (.10*sen(f, 60, -7), .22+.10*sen(f, 90, -7), .10*sen(f, 90))
        for i in range(14):
            for l in (-1, 1): o[f'p{i}{l}'] = (.16*sen(f, 16, i*.8), .12*sen(f, 16, i*.8+1), 0)
        return o
TERRORES = [GalhoSeco, TocoDeOlhos, MaeDasRaizes, CervoOco, Toca, CorujaVelha, GuiaDeFolhas, Lacraia]
