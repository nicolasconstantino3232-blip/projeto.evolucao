"""EPISÓDIO 1, primeira metade: gancho (onda de vidro) e teste na parede. python cenas_a.py <cena> rascunho|mede|pontos|fundo|gente <pasta>"""
import cenas as CN; from cenas import *; import patio as PT, parede as PD, elenco2 as E2, falas as FL; from scipy.optimize import minimize
N_ = dict(FL.CORTES); XP = lambda e: PD.lugar(PD.NOMES.index(e))[0]; TOCA_Y = PD.YP-.115
def corpo(F, f):
    T = {k: Coluna(F.C[k]) if k in F.C else Coluna([(0, v, 'c')]) for k, v in F.k0.items()}; q = T['quad'].em(f); i, a, t = [x*G for x in T['tronco'].em(f)]; return V(T['lugar'].em(f)), float(T['giro'].em(f)[0])*G, V((q[0], q[1], .885+q[2])), Matrix.Rotation(t, 3, 'Z')@Matrix.Rotation(a, 3, 'Y')@Matrix.Rotation(i, 3, 'X')
def alcanca(F, c, f, alvo, roda=10., perto=(60, 20, 40)):
    """ângulos do braço c que levam o punho ao ponto alvo (mundo) no quadro f. chamar depois de lugar, giro, quad e tronco. A sola tem de já estar em pé reto (sem agachar)"""
    pos, g, h, R = corpo(F, f); l = -1 if c == 'E' else 1; om = h+R@V((l*.142, -.006, .398)); t = Rz(-g)@(V(alvo)-pos)
    def mao(q): A = R@F._braco(c, (q[0], q[1], roda, q[2])); return om+A@V((0, 0, -.276))+A@(Rx(-q[2]*G)@V((0, 0, -.258)))
    r = min((minimize(lambda q: (mao(q)-t).length_squared*400+1e-5*sum((a-b)**2 for a, b in zip(q, perto))+max(0, 6-q[2])**2+max(0, q[2]-140)**2, p, method='Nelder-Mead', options=dict(maxiter=500)) for p in (perto, (90, 10, 30), (40, 40, 90))), key=lambda r: r.fun).x
    e = (mao(r)-t).length; e > .03 and print('  braço curto', c, f, round(e, 3), flush=True); return (float(r[0]), float(r[1]), roda, float(r[2]))
def em_pe(h, x, y, giro=0., ab=.12):
    F = Folha(h, lugar=(x, y, 0), giro=giro); R = Rz(giro*G); [F.pes(c, (tuple((V((x, y, 0))+R@V((l*ab, dy, 0)))[:2]), giro+l*8)) for c, l, dy in (('E', -1, .02), ('D', 1, -.03))]; return F
def vive(F, n, seed=0, t=(0, 0, 0), c=(0, 0, 0), q=(0, 0, -.012)):
    """quem espera em pé: troca o peso devagar, olha em volta, respira"""
    g = np.random.default_rng(seed); K = np.arange(-10, n+40, 26)+g.uniform(0, 10); F.col('quad', *[(k, (q[0]+(-1)**i*.018, q[1], q[2]-.006*(i % 2))) for i, k in enumerate(K)]); F.col('tronco', *[(k+4, (t[0]+2*(i % 2), t[1]+(-1)**i*1.5, t[2]+g.normal(0, 3))) for i, k in enumerate(K)]); F.col('cab', *[(k+7, (c[0]+g.normal(0, 3), c[1]+g.normal(0, 3), c[2]+g.normal(0, 14)), 's') for k in K]); F.pisca(*[int(k)+9 for k in K if k > 0]); return F
class Ep(Cena):
    monta_cen = None; hora = 'tarde'
    def __init__(s, p): super().__init__(p); s.n = N_[s.nome]
class Parede(Ep): monta_cen = staticmethod(lambda cam: PD.monta(cam)); ar = '#d8ccec'
class Patio(Ep): rach = 1.; monta_cen = None; ar = '#ecdcd8'
# ---------- 1. o gancho ----------
def tralha(raiz):
    """o que a onda engoliu: cadeira, mochila e a peruca do professor"""
    def grupo(n, p, r, e=1.): o = bpy.data.objects.new(n, None); bpy.context.scene.collection.objects.link(o); o.parent = raiz; o.location = p; o.rotation_euler = r; o.scale = (e,)*3; return o
    ma = tinta2('tr_mad', '#b87440'); c = grupo('tr_cad', (-3.5, -1.5, 2.1), (.5, .9, .4), 1.3); [tubo_('tr_p', [(a*.19, b*.18, -.45), (a*.19, b*.18, .5 if b > 0 else 0)], [.028, .028], ma, 8, 2, .006, c) for a in (-1, 1) for b in (-1, 1)]; [tubo_('tr_t', [(-.22, y, z), (.22, y, z)], [w, w], ma, 8, 2, .006, c, .3) for y, z, w in ((-.10, 0, .11), (.10, 0, .11), (.18, .42, .09))]
    mo = tinta2('tr_moc', '#d84a3a'); b = grupo('tr_moc', (-2.2, -1.9, 4.1), (.3, -.5, .2), 1.4); tubo_('tr_m', [(0, 0, -.24), (0, 0, -.1), (0, 0, .14), (0, 0, .26)], [.17, .20, .19, .10], mo, 20, 14, .008, b, .7); tubo_('tr_m2', [(0, -.15, -.16), (0, -.15, .02)], [.12, .12], tinta2('tr_moc2', '#f0b43a'), 14, 6, .006, b, .5); [tubo_('tr_al', [(l*.10, .12, .2), (l*.16, .25, .05), (l*.11, .14, -.18)], [.018, .018], mo, 8, 10, .004, b) for l in (-1, 1)]
    pe = tinta2('tr_per', '#8a5a34'); p = grupo('tr_per', (1.75, -1.75, 5.1), (-.5, .3, .1), 1.5); [tubo_('tr_f', [(0, .02, .16), (math.cos(a)*.13, math.sin(a)*.13, .13), (math.cos(a)*.20, math.sin(a)*.20, -.02), (math.cos(a)*.21, math.sin(a)*.21, -.10)], [.05, .055, .045, .015], pe, 8, 10, .006, p) for a in np.linspace(0, 6.283, 13, endpoint=False)]; return [c, b, p]
FERA_P, FERA_E = (.35, 6.5, -.1), 1.62
PRESA = dict(tr=(.10, 0, -.10), omD=(.18, -.25, 0), anD=(-.35, 0, 0), omE=(.25, .30, 0), anE=(-.5, 0, 0), queixo=(.42, 0, 0), cab=(.10, 0, .10))   # braço erguido para o golpe que não chegou
ONDA_P = (-.35, 5.2, 0)
class Gancho(Patio):
    """começa colado no vidro, no pano com o brasão; a câmera desce e recua até o Ravi, que olha para trás, olha para nós e pergunta"""
    nome = 'gancho'
    def monta(s):
        ra = TU.ravi(); luz_gente(s.ar); s.fe = E2.Fera(); s.fe.pose(pos=FERA_P, giro=0., esc=FERA_E, osso=PRESA); s.on = PT.Onda(ONDA_P); s.on.poe(1.); s.on.bloco((.7, 1.4, 2.2), (4.7, 3.5, 3.9)); tralha(s.on.raiz); R = em_pe(ra, 0, -.4, 0., .17); n = s.n
        R.col('quad', (0, (0, .02, -.10)), (96, (0, .02, -.10)), (110, (0, .0, -.05), 's'), (150, (0, 0, -.045)), (160, (0, .02, -.08), 's'), (184, (0, .02, -.075)), (191, (0, 0, -.03), 's'), (n, (0, 0, -.035))); R.col('tronco', (0, (10, 0, 0)), (98, (10, 0, 0)), (110, (-4, 0, 34), 's'), (148, (-5, 0, 37)), (160, (4, 0, 0), 's'), (184, (4, 0, 0)), (192, (8, 4, 0), 's'), (n, (8, 4, 0)))
        R.col('cab', (0, (-6, 0, 0)), (92, (-6, 0, 0)), (104, (-22, 0, 66), 's'), (146, (-24, 0, 70)), (156, (4, 0, 0), 's'), (184, (2, 0, 0)), (190, (4, 11, 0), 's'), (n, (3, 12, 0))); a = (58, 58, 0, 20)
        for c, q in (('E', 0), ('D', 3)): R.col('br'+c, (0, a), (30, (59, 60, 0, 17)), (60, (57, 57, 0, 21)), (98+q, a), (112+q, (44, 48, 0, 36), 's'), (150+q, (44, 48, 0, 36)), (164+q, (20, 22, 6, 40), 's'), (184+q, (20, 22, 6, 40)), (194+q, (42, 40, -10, 104), 's'), (n, (42, 40, -10, 102))); R.col('de'+c, (0, 'aberta'), (150, 'aberta'), (164, .3), (184, .3), (192, 'aberta')); R.col('mu'+c, (0, (-24, 0, 0)), (150, (-24, 0, 0)), (164, (0, 0, 0)), (186, (0, 0, 0)), (195, (0, 0, 70 if c == 'E' else -70), 's'))
        R.rosto((-99, D(boca='dentes', olho=1.25, sobr=-.7, sobry=1., suor=True)), (100, D(boca='o', olho=1.2, sobr=-.5, sobry=1., suor=True)), (156, D(boca='traco', olho=1.1, sobr=-.6, sobry=.8, suor=True)), (186, D(boca='triste', olho=1.05, sobr=-.6, sobry=.9, suor=True))).pisca(62, 150, 176, 214); s.fecha(('ravi', R)); s.R = R
    def pontos(s, f): return D(pano=(.35, 4.7, 2.6), topo=(.6, 5., 6.4), rosto=(0, -.5, 1.62), peruca=(1.4, 3.5, 5.1))
    def camera(s, f): return s.cam(f, (0, (1.0, 1.25, 2.55), (.35, 5., 3.0), 34.), (34, (.8, .5, 2.7), (.30, 5., 3.2), 32., 's'), (92, (-.9, -4.6, 1.25), (-.05, 2.2, 2.38), 23., 's'), (150, (.35, -4.5, 1.35), (0, 2.2, 2.25), 24., 's'), (182, (.30, -2.75, 1.52), (0, 0, 1.48), 30., 's'), (s.n+8, (.22, -2.45, 1.52), (0, 0, 1.49), 31.))
# ---------- 2. o teste ----------
class Fila(Parede):
    """a fila no tapete, de costas; a câmera sobe por cima das cabeças e a parede cresce"""
    nome = 'parede'
    def monta(s):
        L = [('icaro', E2.icaro, .28, -.7), ('dora', E2.dora, -.32, -1.5), ('maya', TU.maya, .30, -2.3), ('colado', E2.colado, -.28, -3.1), ('ravi', TU.ravi, .22, -4.0)]; luz_gente(s.ar); s.F = []
        for i, (q, fn, x, y) in enumerate(L):
            F = em_pe(fn(), x, y, 180.); 
            if q != 'ravi': vive(F, s.n, i, c=(-10, 0, 0)); F.rosto((-99, D(boca='traco')))
            else: F.col('quad', (0, (0, 0, -.012)), (40, (0, 0, -.012)), (47, (0, 0, .0), 's'), (58, (0, 0, -.02)), (70, (0, 0, 0)), (82, (0, 0, -.02)), (s.n, (.015, 0, -.012))); F.col('tronco', (0, (0, 0, 0)), (38, (0, 0, 0)), (50, (6, 10, -14), 's'), (84, (6, 11, -14)), (98, (-3, 0, 10), 's')); F.col('cab', (0, (-8, 0, 6)), (38, (-8, 0, 6)), (50, (-4, 12, -34), 's'), (84, (-4, 12, -36)), (98, (-20, 0, 8), 's')); F.rosto((-99, D(boca='riso', olho=1.1))).pisca(30, 90)
            s.F.append((q, F))
        s.fecha(*s.F)
    def pontos(s, f): return D(risco=(PD.RISCO[0], PD.YP-.2, PD.RISCO[1]))
    def camera(s, f): return s.cam(f, (-4, (1.5, -7.6, 1.0), (.1, 0, 1.4), 25.), (62, (.7, -7.0, 2.1), (0, 1, 2.0), 25., 's'), (s.n+6, (.1, -5.7, 3.1), (0, 2, 2.9), 25., 's'))
def encosta(F, c, f, e=None, x=None, z=None, dx=0.):
    """mão espalmada na placa: o punho para 7 cm antes da pedra"""
    return alcanca(F, c, f, ((XP(e) if e else x)+dx, TOCA_Y-.075, (z or PD.ZP)-.12), 14., (70, 10, 40))
class Toque(Parede):
    """três mãos, três luzes: a câmera pula de placa em placa no ritmo do narrador"""
    def frente(s): return [F.h.raiz for _, F in s.F]
    nome = 'toque'; CH = (('maya', 'fogo', 2), ('dora', 'som', 21), ('icaro', 'gravidade', 36))
    def monta(s):
        fn = dict(maya=TU.maya, dora=E2.dora, icaro=E2.icaro); luz_gente(s.ar); L = []; s.pl = {}
        for q, e, f0 in s.CH:
            x = XP(e); F = em_pe(fn[q](), x+.10, PD.YP-.62, 180.); f1 = f0+1; F.col('quad', (0, (0, .02, -.02)), (f1-7, (0, .04, -.03)), (f1, (0, -.05, -.01), 'a'), (f1+7, (0, .02, -.02), 's')); F.col('tronco', (0, (0, 0, 0)), (f1-7, (-4, 0, 12)), (f1, (7, 0, -12), 'a'), (f1+7, (-2, 0, -4), 's')); F.col('cab', (0, (-4, 0, 10)), (f1, (-4, 0, 12)), (f1+7, (-10, 0, 30), 's'))
            a = encosta(F, 'D', f1, e); F.col('brD', (-20, (30, 20, 10, 80)), (f1-7, (34, 22, 10, 96)), (f1, a, 'a'), (f1+7, encosta(F, 'D', f1+7, e), 's')); F.col('muD', (-20, (0, 0, 0)), (f1-7, (0, 0, 0)), (f1, (-62, 0, 0), 'a')); F.col('deD', (0, .2), (f1-2, 'aberta')); F.rosto((-99, D(boca='traco', olho=1.1)), (f1+2, D(boca='riso', olho=1.15, sobry=.7))); L.append((q, F)); s.pl[e] = (PD.Placa(e), f1)
        i = dict(L)['icaro']; i.C.pop('quad'); i.col('quad', (0, (0, .02, -.02)), (30, (0, .04, -.03)), (37, (0, -.05, -.01), 'a'), (44, (0, 0, 0), 's')); i.col('lugar', (0, (XP('gravidade')+.10, PD.YP-.62, 0)), (40, (XP('gravidade')+.10, PD.YP-.62, 0)), (70, (XP('gravidade')+.10, PD.YP-.66, .26), 's')); i.col('ar', (0, 0.), (40, 0.), (46, 1., 's')); i.col('voE', (0, (-.10, .02, .0, 8)), (70, (-.12, .06, .02, 34))); i.col('voD', (0, (.10, .02, .0, 8)), (70, (.11, -.02, .06, 30))); s.fecha(*L)   # gravidade: ele sai do chão
    def extra(s, f): [p.acende(1. if f >= f1 else 0.) for p, f1 in s.pl.values()]
    def pontos(s, f): return {e: (XP(e), PD.YP-.14, PD.ZP) for _, e, _ in s.CH}
    def camera(s, f):
        P = lambda e, a=0.: ((XP(e)-1.85+a, PD.YP-1.22, 1.52), (XP(e)+.02, PD.YP-.42, 1.40), 25.); return s.cam(f, (-6, *P('fogo', -.10)), (14, *P('fogo', .05)), (20, *P('som', -.06), 's'), (30, *P('som', .05)), (36, *P('gravidade', -.06), 's'), (76, *P('gravidade', .16)))
class Cola(Parede):
    """a placa acende e a mão não sai mais: puxa, puxa com o pé na parede"""
    nome = 'cola'
    def monta(s):
        luz_gente(s.ar); x = XP('cola'); F = em_pe(E2.colado(), x+.08, PD.YP-.62, 180.); q = [(0, (0, .02, -.03)), (5, (0, -.04, -.02), 'a'), (30, (0, -.02, -.03)), (36, (0, .06, -.07), 'a'), (41, (0, .02, -.05), 's'), (46, (0, .08, -.09), 'a'), (51, (0, .03, -.06), 's'), (57, (0, .09, -.10), 'a'), (66, (0, .085, -.095))]; F.col('quad', *q); t = [(0, (-3, 0, 10)), (5, (6, 0, -10), 'a'), (30, (4, 0, -8)), (36, (-7, 0, -20), 'a'), (41, (-4, 0, -10), 's'), (46, (-9, 0, -24), 'a'), (51, (-6, 0, -10), 's'), (57, (-11, 0, -26), 'a')]; F.col('tronco', *t)
        F.col('brD', (-9, (34, 22, 10, 96)), *[(k, encosta(F, 'D', k, 'cola'), m) for k, m in ((5, 'a'), (30, 'c'), (36, 'a'), (41, 's'), (46, 'a'), (51, 's'), (57, 'a'))]); F.col('muD', (0, (0, 0, 0)), (5, (-62, 0, 0), 'a')); F.col('deD', (0, .2), (4, 'aberta')); F.col('brE', (0, (10, 14, 8, 24)), (30, (10, 14, 8, 24)), (36, (46, -8, 20, 92), 's'), (57, (48, -8, 20, 96))); F.col('deE', (0, 'solta'), (34, .8)); F.col('cab', (0, (-4, 0, 20)), (8, (-8, 0, 30), 's'), (28, (-8, 0, 32)), (36, (6, 6, 36), 's'), (47, (4, 6, 38)), (54, (0, 4, 66), 's'), (66, (0, 4, 70)))
        F.rosto((-99, D(boca='riso', olho=1.1, sobry=.6)), (24, D(boca='traco', olho=1.2, sobry=.9)), (35, D(boca='dentes', olho=1.1, sobr=.8, sobry=-.2, suor=True)), (50, D(boca='dentes', olho=1.25, sobr=-.9, sobry=.9, suor=True))).pisca(18); s.pl = PD.Placa('cola'); s.fecha(('colado', F)); s.C_ = F
    def extra(s, f): s.pl.acende(1. if f >= 6 else 0.)
    def pontos(s, f): y = s.C_.Y[f]; return D(placa=(XP('cola'), PD.YP-.14, PD.ZP), mao=V(y['pos'])+Rz(y['giro'])@V(y['maoD']))
    def camera(s, f): x = XP('cola'); return s.cam(f, (-6, (x-1.95, PD.YP-1.25, 1.52), (x+.05, PD.YP-.50, 1.36), 24.), (70, (x-1.75, PD.YP-1.38, 1.52), (x, PD.YP-.62, 1.36), 24.))
class Tenta(Parede):
    """uma mão, duas mãos, a testa: a parede não responde"""
    nome = 'tenta'
    def monta(s):
        luz_gente(s.ar); XD = lambda k: -.46 if k < 35 else -.30; F = em_pe(TU.ravi(), 0, PD.YP-.60, 180.); F.col('quad', (0, (0, .03, -.02)), (7, (0, .05, -.03)), (13, (0, -.03, -.01), 'a'), (30, (0, 0, -.015)), (35, (0, .05, -.03)), (41, (0, -.04, -.01), 'a'), (64, (0, -.02, -.015)), (70, (0, .06, -.03), 's'), (76, (0, -.02, -.05), 'A'), (106, (0, -.02, -.07))); F.col('tronco', (0, (0, 0, 0)), (7, (-4, 0, 14)), (13, (7, 0, -12), 'a'), (30, (3, 0, -8)), (35, (-3, 0, 4)), (41, (8, 0, 0), 'a'), (64, (5, 0, 0)), (70, (-8, 0, 0), 's'), (76, (18, 0, 0), 'A'), (79, (15, 0, 0), 's'), (106, (18, 0, 0)))
        F.col('cab', (0, (-6, 0, 8)), (13, (-6, 0, 16)), (22, (-10, 0, 34), 's'), (30, (-10, 0, 34)), (41, (-4, 0, 6), 's'), (50, (-6, 0, 42), 's'), (58, (-6, 0, -10), 's'), (66, (-6, 0, 10), 's'), (76, (12, 0, 14), 'a'), (90, (13, 5, 40), 's')); F.col('brD', (-9, (30, 20, 10, 84)), (7, (34, 22, 10, 96)), *[(k, encosta(F, 'D', k, x=XD(k)), m) for k, m in ((13, 'a'), (30, 'c'), (41, 'c'), (64, 'c'), (70, 's'), (76, 'c'), (106, 'c'))]); F.col('brE', (0, (8, 10, 8, 22)), (28, (8, 10, 8, 22)), (35, (36, 24, 10, 96), 's'), *[(k, encosta(F, 'E', k, x=XD(41)*-1), m) for k, m in ((41, 'a'), (64, 'c'), (70, 's'), (76, 'c'), (106, 'c'))])
        F.col('muD', (0, (0, 0, 0)), (7, (0, 0, 0)), (13, (-62, 0, 0), 'a')); F.col('muE', (0, (0, 0, 0)), (35, (0, 0, 0)), (41, (-62, 0, 0), 'a')); F.col('deD', (0, .2), (11, 'aberta')); F.col('deE', (0, 'solta'), (38, 'aberta')); F.rosto((-99, D(boca='riso', olho=1.1, sobry=.5)), (24, D(boca='traco', olho=1.1, sobry=.8)), (44, D(boca='triste', olho=1.15, sobr=-.5, sobry=.9, suor=True)), (74, D(boca='triste', olho=.7, sobr=-1., sobry=.6, suor=True))).pisca(19, 60, 82, 96); s.fecha(('ravi', F)); s.R = F
    def pontos(s, f): return D(som=(XP('som'), PD.YP-.14, PD.ZP), areia=(XP('areia'), PD.YP-.14, PD.ZP), testa=(0, PD.YP-.2, 1.52))
    def camera(s, f): return s.cam(f, (-4, (-2.05, .55, 1.62), (.0, 1.72, 1.38), 24.), (62, (-1.85, .72, 1.60), (0, 1.72, 1.40), 25.), (74, (-1.50, 1.12, 1.52), (.0, 1.78, 1.46), 29., 's'), (108, (-1.42, 1.20, 1.50), (0, 1.80, 1.44), 30.))
class Sentenca(Parede):
    """a diretora fala por cima da prancheta; o Ravi, de costas, vai murchando"""
    nome = 'sentenca'
    def monta(s):
        sa, ra = E2.salina(), TU.ravi(); luz_gente(s.ar); F = em_pe(sa, -.12, 1.05, 0.); n = s.n; F.col('quad', (0, (0, 0, -.01)), (40, (.012, 0, -.01)), (n, (0, 0, -.012))); F.col('tronco', (0, (2, 0, 0)), (6, (0, 0, 0)), (42, (-2, 0, 0)), (48, (5, 0, 4), 's'), (92, (5, 0, 4)), (102, (0, 0, -16), 's')); F.col('cab', (0, (20, 0, 0)), (4, (20, 0, 0)), (9, (4, 0, -6), 's'), (40, (4, 0, -6)), (47, (10, 4, -8), 's'), (92, (10, 4, -8)), (103, (2, 0, -40), 's'))
        F.col('brE', (0, (16, 2, 40, 74)), (n, (15, 2, 40, 75))); F.col('brD', (0, (4, 10, 8, 16)), (37, (4, 10, 8, 16)), (43, (34, 50, 12, 36)), (49, (60, 10, 12, 66), 's'), (60, (56, 10, 12, 72)), (90, (56, 10, 12, 72)), (97, (34, 50, 12, 36)), (105, (4, 16, 8, 16), 's')); F.col('deE', (0, .5)); F.col('deD', (0, .6), (41, .6), (47, 'aponta'), (92, 'aponta'), (102, .6)); F.rosto((-99, D(boca='traco', sono=.45)), (6, D(boca='traco', sono=.35, sobr=.4, sobry=-.1)), (98, D(boca='traco', sono=.55))).pisca(36, 84)
        s.pr = bpy.data.objects.new('prancheta', None); bpy.context.scene.collection.objects.link(s.pr); m = lambda nm, w, h, d_, c, y: malha(nm, [(x*w, y+q*d_, z*h) for x in (-1, 1) for q in (-1, 1) for z in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], tinta2(nm+'m', c), liso=False, pai=s.pr); a = m('pran', .135, .18, .008, '#8a5a3a', 0); tracar(a, TR(), .008); m('papel', .115, .15, .004, '#fff8e8', .012); m('clipe', .045, .02, .014, '#c8a040', 0.); [setattr(o, 'location', (0, 0, .165)) for o in s.pr.children if o.name.startswith('clipe')]
        R = em_pe(ra, .50, -.62, 176.); R.col('quad', (0, (0, 0, -.01)), (22, (0, 0, -.01)), (34, (0, 0, -.035), 's'), (70, (0, 0, -.035)), (92, (0, 0, -.06), 's')); R.col('tronco', (0, (-2, 0, 0)), (20, (-2, 0, 0)), (32, (10, 0, 0), 's'), (74, (10, 0, 0)), (94, (18, 0, 0), 's')); R.col('cab', (0, (-8, 0, 10)), (22, (-8, 0, 10)), (34, (4, 0, 8), 's'), (76, (4, 0, 8)), (94, (22, 0, 4), 's')); [R.col('br'+c, (0, (6, 9, 8, 18)), (74, (5, 8, 8, 14)), (94, (10, 6, 4, 6), 's')) for c in 'ED']; R.rosto((-99, D(boca='traco'))); s.fecha(('salina', F), ('ravi', R)); s.S = F
    def extra(s, f): y = s.S.Y[f]; q = V(y['pos'])+Rz(y['giro'])@V(y['maoE']); s.pr.location = q+V((.15, -.045, -.02)); s.pr.rotation_euler = (-.62, 0, .06)
    def pontos(s, f): return D(rosto=(-.12, .9, 1.6))
    def camera(s, f): return s.cam(f, (-4, (.30, -1.95, 1.42), (-.02, 1., 1.44), 31.), (44, (.22, -1.80, 1.42), (-.02, 1., 1.45), 32.), (s.n+4, (.05, -1.48, 1.44), (-.04, 1., 1.47), 34.))
CENAS = dict(gancho=Gancho, parede=Fila, toque=Toque, cola=Cola, tenta=Tenta, sentenca=Sentenca)
def principal(CENAS):
    n, q, pa = sys.argv[1:4]; P = CENAS[n]
    palco.monta = (lambda cam, patio=False, roda=None: P.monta_cen(cam)) if P.monta_cen else (lambda cam, patio=False, roda=None: PT.monta(cam, hora=P.hora, rachado=P.rach))
    if q == 'fundo': # a sombra das pessoas cai no cenário; elas não aparecem
        c0, m2 = palco.Palco.saida, palco.Palco.mira
        def c1(s, *a, **k): c0(s, *a, **k); [(setattr(o, 'hide_render', False), setattr(o, 'visible_camera', False)) for o in s.gente if len(o.data.materials) and not o.name.startswith(('acesa', 'copo'))]
        def m3(s, f, folga=1.): s.pl.poe(f); m2(s, f, folga)
        palco.Palco.saida, palco.Palco.mira = c1, m3
    roda(P, q, pa, [int(x) for x in (sys.argv[4:7] or (0, 9999, 1))])
if __name__ == '__main__': principal(CENAS)
