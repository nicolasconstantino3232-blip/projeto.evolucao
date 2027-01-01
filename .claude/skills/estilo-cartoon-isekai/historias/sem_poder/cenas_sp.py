"""SEM PODER, episódio 1, cena 6: a luta do pátio. Ravi não tem poder; três alunos do Fundão fazem os truques por ele. python cenas_sp.py <cena> previa|rascunho|mede|pontos <pasta>
Meio do pátio = (0, 0). O Fundão fica na roda, em -72, -60 e -48 graus."""
from pecas_sp import *; from pecas_sp import base_, fluxo; from movimento import corre as _corre
N_ = dict(FS.CORTES)
FUNDAO = dict(bento=-70., dora=-60., otto=-50.); T = V((-2.4, 0, 0)); PG = V((-.1, 0, 0))   # onde a areia prende o Ravi · onde o Gael fica colado
RODA_A = [a for a in np.arange(0, 360, 18.) if not 270 <= a <= 324]
class Luta(Ep):
    ar = '#ecdcd8'; monta_cen = None; olho = None; plat = {}
    def base(s, sem=(), so=None):
        luz_gente(s.ar); s.areia = Graos('sp_areia', '#f2cf88', '#b98a94'); s.A = RODA_A if so is None else so; s.pl = Plateia(s.n, s.A, **s.plat); s.tr = {}
        for q, fn in (('bento', E2.bento), ('dora', E2.dora), ('otto', otto)):
            if q in sem: continue
            x, y, g = lugar_roda(FUNDAO[q], 5.4); F = em_pe(fn(), x, y, g, .12); F.larg = 0; vive(F, s.n, len(q)*7, c=(-6, 0, 0)); s.tr[q] = F
    def fim(s, *L): s.fecha(*L, *s.tr.items())
    def poe(s, f): s.pl.poe(f); [F.pose(f) for _, F in s.F]; s.extra(f)
    def lado(s, q): x, y, _ = lugar_roda(FUNDAO[q], 5.4); return V((x, y, 0))
    def m(s, F, c, f): f = int(min(max(f, 0), len(F.Y)-1)); return V(s_mao(F, c, f))
def s_mao(F, c, f): y = F.Y[f]; return tuple(V(y['pos'])+Rz(y['giro'])@(V(y['mao'+c])+y['base'+c]@V((0, -.03, .09))))
def solta(F, bo='solta'): [F.col('de'+c, (0, bo)) for c in 'ED']; return F
def treme(f, *q): b = sum(max(0., 1-abs(f-x)/w)*k if f >= x else 0. for x, w, k in q); return V((.05*math.sin(f*2.7), .04*math.sin(f*2.1), .07*math.sin(f*3.3)))*b
# 1 ---------- "Mexe em MIM, então!" · "Mentira grande sempre chama briga grande."
def redemoinho_areia(f, k):
    """areia girando em volta do Gael parado: começa no desafio e continua na fuga até ele arremessar"""
    g = np.random.default_rng(5); n = 90; a = g.uniform(0, 6.283, n)+f*.17; z = (g.uniform(0, 1, n)+f*.012*g.uniform(.5, 1.5, n)) % 1; q = .55+.45*z+.12*np.sin(a*2); P = np.array([-1.5, 0, 0])+np.stack([np.cos(a)*q, np.sin(a)*q, z*1.9*k+.05], 1); return (P, .062*g.uniform(.5, 1.4, n)*np.sin(np.pi*z)**.6*k) if k > .02 else (None, None)
class Desafio(Luta):
    nome = 'desafio'
    def monta(s):
        s.base(); n = s.n
        Q = s.Q = em_pe(TU.gael(), -1.5, 0, 90, .16); Q.col('quad', (0, (0, 0, -.04)), (6, (0, .03, -.05), 's'), (16, (0, -.05, -.07), 's'), (50, (0, -.04, -.06)), (66, (0, .02, -.10), 's'), (80, (0, -.03, -.17), 's'), (n, (0, -.03, -.15))); Q.col('tronco', (0, (4, 0, 0)), (6, (-6, 0, 0), 's'), (16, (12, 0, 6), 's'), (50, (10, 0, 4)), (68, (-5, 0, -8), 's'), (82, (14, 0, 0), 's'), (n, (12, 0, 0))); Q.col('cab', (0, (-14, 0, 0)), (16, (-20, 5, 0), 's'), (50, (-18, 3, 0)), (82, (-22, 0, 0), 's'))
        Q.col('brD', (0, (30, 14, 20, 100)), (8, (20, 26, 10, 80), 's'), (15, (56, -6, 34, 138), 's'), (40, (54, -6, 34, 138)), (56, (30, 24, 10, 60), 's'), (72, (10, 46, 0, 40), 's'), (84, (40, 38, 10, 62), 's'), (n, (44, 38, 10, 60))); Q.col('brE', (0, (20, 12, 10, 40)), (15, (6, 26, 8, 34), 's'), (56, (10, 24, 8, 34)), (72, (10, 46, 0, 40), 's'), (84, (40, 38, 10, 62), 's'), (n, (44, 38, 10, 60))); Q.col('deD', (0, .6), (14, (1, 1, 1, 1, 0), 's'), (44, (1, 1, 1, 1, 0)), (72, 'aberta', 's'), (90, 'garra', 's')); Q.col('deE', (0, .5), (72, 'aberta', 's'), (90, 'garra', 's')); [Q.col('mu'+c, (0, (0, 0, 0)), (66, (0, 0, 0)), (84, (0, 0, 90 if c == 'E' else -90), 's')) for c in 'ED']; Q.rosto((-99, D(boca='torta', sobr=.7, sobry=-.2)), (50, D(boca='torta', sobr=.8, sobry=-.2)), (76, D(boca='dentes', sobr=1., sobry=-.4))).pisca(30, 58, 104)
        R = s.R = em_pe(TU.ravi(), 1.5, 0, -90, .12); vive(R, n, 3, t=(-3, 0, 0), c=(-6, 0, 0), q=(0, .02, -.05)); rel(R, (0, 14, 14, 16, 60), (20, 14, 14, 16, 60), (30, 52, 22, 20, 104, 's'), (78, 50, 22, 20, 104), (88, 62, 30, 14, 100, 's'), (n, 60, 30, 14, 102)); [R.col('de'+c, (0, .4), (30, 'aberta')) for c in 'ED']; [R.col('mu'+c, (0, (0, 0, 0)), (22, (0, 0, 0)), (32, (-40, 0, 0), 's')) for c in 'ED']; R.rosto((-99, D(boca='o', olho=1.15, sobr=-.4, sobry=.8)), (80, D(boca='dentes', olho=1.3, sobr=-.7, sobry=1., suor=True))).pisca(24, 70, 118); s.fim(('gael', Q), ('ravi', R))
    def extra(s, f): # a areia sobe do chão e roda nos braços dele
        s.areia.em(redemoinho_areia(f, float(sm((f-62)/40))))
    def camera(s, f): return s.cam(f, (-4, (.35, -1.35, 1.48), (-1.5, 0, 1.42), 24.), (34, (.10, -1.60, 1.46), (-1.5, 0, 1.40), 24.), (76, (-.8, -4.0, 1.40), (0, 0, 1.05), 15.5, 's'), (N_['desafio']+6, (-3.3, -2.5, 1.7), (.0, 0, 1.05), 16.))
# 2 ---------- "só sabia fazer UMA coisa: FUGIR!"
C0 = 146; C1 = 202
def curva_ravi(f):
    u = (f-C0)/(C1-C0); a = (-60+240*u)*G; r = 1.85+.55*float(sm(u*2)); return V((r*math.cos(a), r*math.sin(a), 0)), a
class Fuga(Luta):
    """uma volta inteira da câmera. Jato na cara: abaixa. Areia rasteira: pula. Pancada do alto: salta de lado. Corre em volta dele até a areia agarrar as pernas"""
    nome = 'fuga'; plat = dict(susto=(64, 130, 206))
    def monta(s):
        s.base(); n = s.n; Q = s.Q = em_pe(TU.gael(), -1.5, 0, 90, .20); Q.pes('E', ((-1.42, .22), 82), (78, 84, (-1.10, .24), 80, .08), (112, 119, (-.60, .24), 78, .10), (146, 152, (-.10, .16), 170, .08), (166, 172, (.10, .10), 270, .08), (188, 194, (.05, .20), 280, .07)); Q.pes('D', ((-1.62, -.18), 100), (50, 56, (-1.26, -.20), 98, .08), (106, 112, (-.84, -.20), 96, .10), (150, 156, (-.12, -.20), 190, .08), (170, 176, (-.10, -.14), 280, .08), (192, 198, (-.02, -.18), 282, .07))
        Q.col('lugar', (0, (-1.5, 0, 0)), (46, (-1.5, 0, 0)), (58, (-1.36, 0, 0), 's'), (76, (-1.34, 0, 0)), (86, (-1.18, .02, 0), 's'), (106, (-1.1, .02, 0)), (120, (-.72, .02, 0), 's'), (144, (-.7, .02, 0)), (160, (-.12, -.02, 0), 's'), (n, (0, 0, 0))); Q.col('giro', (0, 90), (118, 88), (140, 60, 's'), (150, 72, 's'), (200, 268), (216, 272, 's'))
        Q.col('quad', (0, (0, 0, -.14)), (46, (0, .04, -.16), 's'), (55, (0, -.05, -.18), 'a'), (72, (0, -.03, -.15)), (82, (.03, .04, -.26), 's'), (90, (-.02, -.03, -.30), 'a'), (106, (0, 0, -.16), 's'), (117, (0, .04, -.04), 's'), (126, (0, -.05, -.34), 'a'), (140, (0, -.03, -.30)), (152, (0, 0, -.14), 's'), (n, (0, 0, -.10))); Q.col('tronco', (0, (12, 0, 0)), (46, (-4, 0, -32), 's'), (55, (18, 0, 26), 'a'), (70, (14, 0, 18)), (82, (22, 0, -46), 's'), (90, (26, 0, 40), 'a'), (104, (14, 0, 20)), (117, (-14, 0, 0), 's'), (126, (44, 0, 0), 'a'), (140, (36, 0, 0)), (152, (10, 0, 14), 's'), (n, (8, 0, 0))); Q.col('cab', (0, (-20, 0, 0)), (55, (-24, 0, -20)), (90, (-28, 0, -30)), (126, (-42, 0, 0)), (152, (-14, 0, 20), 's'), (n, (-12, 0, 0)))
        Q.col('brD', (0, (44, 38, 10, 60)), (46, (-20, 40, 10, 110), 's'), (55, (92, 2, 0, 8), 'a'), (70, (86, 6, 0, 20)), (82, (24, 80, 0, 50), 's'), (90, (54, -28, 10, 14), 'a'), (104, (40, 10, 10, 60), 's'), (117, (168, 12, 0, 30), 's'), (126, (48, 8, 0, 8), 'a'), (140, (44, 10, 0, 16)), (156, (84, 14, 0, 14), 's'), (168, (60, 24, 10, 60), 's'), (174, (90, 6, 0, 8), 'a'), (184, (60, 24, 10, 60), 's'), (190, (90, 6, 0, 8), 'a'), (203, (112, 10, 0, 20), 's'), (209, (70, 4, 0, 6), 'a'), (n, (74, 6, 0, 10))); Q.col('brE', (0, (44, 38, 10, 60)), (46, (40, 20, 20, 90), 's'), (55, (20, 30, 20, 100), 'a'), (82, (30, 34, 20, 90), 's'), (104, (40, 20, 10, 70), 's'), (117, (168, 12, 0, 30), 's'), (126, (48, 8, 0, 8), 'a'), (140, (44, 10, 0, 16)), (156, (40, 30, 20, 90), 's'), (163, (88, 8, 0, 10), 'a'), (173, (50, 28, 14, 80), 's'), (182, (88, 8, 0, 10), 'a'), (192, (50, 28, 14, 80), 's'), (203, (112, 10, 0, 20), 's'), (209, (70, 4, 0, 6), 'a'), (n, (74, 6, 0, 10)))
        [Q.col('de'+c, (0, 'garra'), (44, .9), (54, 'aberta', 'a'), (80, .8), (89, 'aberta', 'a'), (112, 1.), (n, 'aberta')) for c in 'ED']; Q.rosto((-99, D(boca='dentes', sobr=1., sobry=-.4)), (54, D(boca='grito', sobr=1., sobry=-.4)), (72, D(boca='dentes', sobr=1., sobry=-.4)), (124, D(boca='grito', sobr=1., sobry=-.4)), (142, D(boca='dentes', sobr=.9, sobry=-.2, olho=1.1)), (212, D(boca='sorriso', sobr=1., sobry=-.3))).pisca(30, 100, 150)
        R = s.R = em_pe(TU.ravi(), 1.5, 0, -90, .14); R.pes('E', ((1.50, -.14), -98), (118, 134, (1.02, -1.70), -120, .0)); R.pes('D', ((1.48, .16), -82), (118, 134, (.90, -1.44), -140, .0))
        R.col('lugar', (0, (1.5, 0, 0)), (88, (1.5, 0, 0)), (97, (1.5, 0, .52), 'd'), (107, (1.5, 0, 0), 'a'), (118, (1.5, 0, 0)), (126, (1.30, -.85, .34)), (134, (.96, -1.57, 0)), (C0+4, (.93, -1.60, 0))); R.col('ar', (0, 0.), (88, 0.), (90, 1.), (105, 1.), (107, 0.), (117, 0.), (119, 1.), (133, 1.), (135, 0.)); R.col('voE', (0, (-.13, -.02, .0, 0)), (89, (-.13, -.02, .0, 0)), (92, (-.13, 0, .02, 30)), (98, (-.16, -.12, .40, 20)), (104, (-.13, -.06, .06, 6)), (106, (-.13, -.03, 0, 0)), (117, (-.13, -.03, 0, 0)), (120, (-.14, -.02, .03, 24)), (126, (-.20, -.20, .28, 14)), (132, (-.14, -.06, .05, 4)), (134, (-.13, -.03, 0, 0))); R.col('voD', (0, (.13, .02, .0, 0)), (89, (.13, .02, .0, 0)), (92, (.13, .02, .02, 30)), (98, (.18, .02, .34, 34)), (104, (.14, .03, .06, 6)), (106, (.13, .03, 0, 0)), (117, (.13, .03, 0, 0)), (120, (.14, .06, .02, 34)), (126, (.16, .22, .30, 44)), (132, (.13, .06, .05, 6)), (134, (.13, .03, 0, 0)))
        R.col('giro', (0, -90), (116, -90), (126, -40, 's'), (C0+4, 30, 's')); R.col('quad', (0, (0, .02, -.06)), (48, (0, .02, -.06)), (55, (0, .10, -.52), 's'), (68, (0, .10, -.50)), (78, (0, .02, -.10), 's'), (87, (0, .05, -.34), 's'), (92, (0, 0, -.02), 'd'), (109, (0, .04, -.34), 'd'), (116, (.03, .02, -.28)), (122, (0, 0, -.04)), (136, (0, .02, -.36), 'd'), (C0+4, (0, -.03, -.12), 's')); R.col('tronco', (0, (-5, 0, 0)), (48, (-10, 0, 0)), (55, (42, 0, 0), 's'), (68, (38, 0, 0)), (78, (0, 0, 0), 's'), (87, (30, 0, 0), 's'), (96, (8, 0, 0)), (109, (28, 0, 0), 'd'), (116, (16, 0, 24), 's'), (126, (10, -24, 0)), (136, (30, 0, 0), 'd'), (C0+4, (22, 0, 0))); R.col('cab', (0, (-6, 0, 0)), (55, (-34, 0, 0), 's'), (78, (-6, 0, 0)), (109, (-26, 0, 0)), (136, (-28, 0, 60)), (C0, (-20, 0, 30)))
        rel(R, (0, 58, 30, 14, 100), (12, 52, 34, 10, 84, 's'), (30, 60, 28, 14, 104, 's'), (47, 64, 30, 14, 100), (54, 118, 26, 30, 128, 's'), (68, 112, 26, 30, 128), (78, 50, 30, 14, 90, 's'), (87, -26, 24, 0, 40, 's'), (96, 96, 62, 0, 40, 'd'), (109, 30, 50, 0, 40), (116, 20, 30, 0, 60), (126, 84, 70, 0, 34, 'd'), (136, 30, 40, 0, 50, 'd'), (C0+4, 30, 20, 10, 96, 's')); [R.col('de'+c, (0, 'aberta'), (C0-6, 'aberta'), (C0+2, 1.)) for c in 'ED']; [R.col('mu'+c, (0, (-40, 0, 0)), (50, (-40, 0, 0)), (54, (0, 0, 0), 's')) for c in 'ED']; R.rosto((-99, D(boca='dentes', olho=1.2, sobr=-.7, sobry=1., suor=True)), (50, D(boca='grito', olho=1.35, sobr=-.6, sobry=1., suor=True)), (74, D(boca='o', olho=1.3, sobr=-.6, sobry=1., suor=True)), (90, D(boca='grito', olho=1.35, sobr=-.6, sobry=1., suor=True)), (110, D(boca='dentes', olho=1.3, sobr=-.6, sobry=1., suor=True)), (122, D(boca='grito', olho=1.35, sobr=-.6, sobry=1., suor=True))).pisca(28, 80, 112); s.fecha(('gael', Q), ('ravi', R), *s.tr.items())
        P = s.P = preso(s.R.h, 60); s.bo = dict(FL.bocas('ravi', 'fuga', larga='grito'))
    def poe(s, f):
        s.pl.poe(f); [F.pose(f) for q, F in s.F if q != 'ravi']
        if f < C0-5: s.R.pose(f)
        else:
            y = min(max(f, C0), C1); c, a = curva_ravi(y); p = _corre(y-C0, vel=1.08); v0, v1 = curva_ravi(y+.5)[0], curva_ravi(y-.5)[0]; d = v0-v1; p['pos'] = tuple(c); p['giro'] = math.atan2(d.x, -d.y) % (2*math.pi); p['tomba'] = p.get('tomba', 0)-.10; p['rosto'] = D(boca='grito', olho=1.3, sobr=-.6, sobry=1., suor=True)
            if f < C0+3: k = float(sm((f-C0+5)/8)); p = funde({q: v for q, v in s.R.Y[int(f)].items() if q[0] != '_'}, p, k)
            if f > C1-3: k = float(sm((f-C1+3)/8)); t = {q: v for q, v in s.P.Y[int(max(0, f-C1))].items() if q[0] != '_'}; p = funde(p, t, k)
            m = next((v for b, v in sorted(s.bo.items(), reverse=True) if b <= f), None)
            if m: p['rosto'] = dict(p['rosto'], boca=m)
            s.R.h.pose(**p)
        s.extra(f)
    def extra(s, f):
        L = [redemoinho_areia(f+136, 1-float(sm((f-44)/12)))] if f < 56 else []; L += [jato(f, 53, 66, s.m(s.Q, 'D', f), (3.6, .0, 1.45), 80, 12., .12, .10, .0, 1), estouro(f, 66, (3.9, 0, 1.2), 30, .05, .05, 18, .08, 2), jato(f, 86, 97, (-1.0, -.1, .25), (3.8, .15, .14), 80, 16., .16, .11, .0, 3, .6), estouro(f, 127, (1.55, 0, .05), 80, .085, .17, 26, .12, 4), monte((1.55, 0, 0), .8, .5, float(sm((f-126)/4)*(1-sm((f-190)/30))), 44, 5)]
        for i, q in enumerate((163, 174, 182, 190)): c = curva_ravi(q-6)[0]; L += [jato(f, q-2, q+4, s.m(s.Q, 'E' if i % 2 == 0 else 'D', f), c+V((0, 0, .2)), 26, 8., .10, .08, .0, 20+i), estouro(f, q+4, c, 26, .05, .11, 16, .09, 30+i)]
        L += [jato(f, 205, 216, s.m(s.Q, 'D', f), T+V((.2, 0, .1)), 40, 8., .10, .09, .0, 6), monte(T, .62, .62, float(sm((f-200)/14)), 80, 7, .12)]; s.areia.em(*L)
    ORB = ((-4, -56.), (46, -48.), (78, -24.), (110, 48.), (146, 136.), (204, 286.), (256, 372.)); ALT = ((-4, 1.75), (46, 1.7), (78, 1.45), (110, 1.3), (146, 1.65), (204, 1.7), (256, 1.4))
    def trilho(s):
        """câmera que enquadra os dois sozinha: dá a volta no ângulo pedido, mira no meio do ângulo entre eles e recua só o que precisa para os dois caberem. Depois alisa"""
        from scipy.ndimage import gaussian_filter1d as gs, maximum_filter1d as mx
        aq = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'trilho_fuga.npz')
        if not hasattr(s, 'Q'): z = np.load(aq); s.tri = (z['a'], z['b']); return # só o pátio: usa o trilho guardado quando a gente foi desenhada
        n = s.n; O = Coluna([(a, (b, 0, 0), 'c') for a, b in s.ORB]); A = Coluna([(a, (b, 0, 0), 'c') for a, b in s.ALT]); L = []; M = []
        for f in range(-3, n+4):
            k = min(max(f, 0), n-1); g = V(s.Q.Y[k]['pos']); v = curva_ravi(min(max(f, C0), C1))[0] if f >= C0-5 and f < C1 else (T if f >= C1 else V(s.R.Y[k]['pos'])); g.z = v.z = 0; u = O.em(f)[0]*G; d = V((math.sin(u), -math.cos(u), 0)); lado = V((math.cos(u), math.sin(u), 0)); c = (g+v)*.5
            for r in np.arange(2.9, 7., .05):
                an = []
                for p in (g, v): q = p-c; z = r-q.dot(d); an += [math.atan2(q.dot(lado)+e, max(z, .3)) for e in (-.46, .46)]
                if (max(an)-min(an))/2 < .375 and min(r-(p-c).dot(d) for p in (g, v)) > 2.0: break
            m = (max(an)+min(an))/2; L.append((u, r, A.em(f)[0])); M.append(tuple(c+lado*(r*math.tan(m))))
        L = np.array(L); M = np.array(M); L[:, 1] = gs(mx(L[:, 1], 9), 9, mode='nearest'); s.tri = (L, gs(M, 8, axis=0, mode='nearest')); np.savez(aq, a=s.tri[0], b=s.tri[1])
    def camera(s, f):
        if not hasattr(s, 'tri'): s.trilho()
        x = min(max(f+3, 0), len(s.tri[0])-1); i = int(x); k = x-i; j = min(i+1, len(s.tri[0])-1); u, r, h = s.tri[0][i]*(1-k)+s.tri[0][j]*k; m = s.tri[1][i]*(1-k)+s.tri[1][j]*k; c = V(m); v = treme(f, (55, 8, .6), (127, 12, 1.2), (209, 10, .7)); return V((c.x+math.sin(u)*r, c.y-math.cos(u)*r, h))+v, V((c.x, c.y, 1.0))+v*.6, 16.
def funde(p, q, k):
    """do desenho p para o q"""
    r = dict(q if k > .5 else p)
    for c in set(p) & set(q):
        a, b = p[c], q[c]
        if c == 'giro': d = (b-a+math.pi) % (2*math.pi)-math.pi; r[c] = a+d*k
        elif isinstance(a, (int, float)) and isinstance(b, (int, float)): r[c] = a+(b-a)*k
        elif c[:3] in ('pos', 'qua', 'mao', 'cot', 'pan', 'ded') or c[:2] == 'pe' and hasattr(a, '__len__'): r[c] = tuple(x+(y-x)*k for x, y in zip(a, b))
    return r
def preso(h, n, giro=0., f0=0):
    """Ravi com areia até o joelho, braços procurando equilíbrio"""
    F = Folha(h, lugar=tuple(T), giro=giro); R = Rz(giro*G); [F.pes(c, (tuple((T+R@V((l*.12, 0, 0)))[:2]), giro+l*8)) for c, l in (('E', -1), ('D', 1))]; F.col('quad', (0, (0, -.12, -.12)), (9, (0, .08, -.10), 's'), (18, (0, -.05, -.08), 's'), (28, (0, .02, -.06), 's')); F.col('tronco', (0, (34, 0, 0)), (9, (-20, 8, 20), 's'), (18, (16, -8, -16), 's'), (28, (-6, 0, 8), 's'), (40, (-4, 0, 0), 's')); F.col('cab', (0, (-20, 0, 0)), (9, (10, 0, 0)), (20, (-16, 0, 0)), (32, (14, 0, 0), 's')); F.col('brE', (0, (90, 40, 0, 40)), (7, (170, 40, 0, 20), 's'), (14, (-40, 60, 0, 20)), (21, (80, 60, 0, 20)), (30, (30, 40, 0, 60), 's')); F.col('brD', (0, (90, 40, 0, 40)), (7, (-40, 60, 0, 20), 's'), (14, (90, 60, 0, 20)), (21, (150, 40, 0, 30)), (30, (30, 40, 0, 60), 's')); [F.col('de'+c, (0, 'aberta')) for c in 'ED']; F.rosto((-99, D(boca='grito', olho=1.35, sobr=-.7, sobry=1., suor=True))); F.assa(n); return F
def ravi_preso(s, giro=80.): # nas cenas seguintes: já virado para o Gael
    F = Folha(TU.ravi(), lugar=tuple(T), giro=giro); R = Rz(giro*G); [F.pes(c, (tuple((T+R@V((l*.12, 0, 0)))[:2]), giro+l*8)) for c, l in (('E', -1), ('D', 1))]; return F
# 3 ---------- "Só que TRÊS pessoas não iam deixar ele apanhar."
class Tres(Luta):
    """a câmera desliza pelas três caras do Fundão; atrás da câmera, a luta: eles olham, se olham e decidem"""
    nome = 'tres'
    def monta(s):
        s.base(so=[a for a in RODA_A if a > 200 or a < 60]); B, O, X = s.tr['bento'], s.tr['dora'], s.tr['otto']
        for F, q, b1, b2, vir in ((B, 'bento', 'dentes', 'sorriso', 1), (O, 'dora', 'o', 'torta', -1), (X, 'otto', 'triste', 'sorriso', -1)): F.C.pop('cab'); F.col('cab', (0, (-4, 0, 0)), (46, (-4, 0, 0)), (54, (-6, 0, 44*vir), 's'), (70, (-6, 0, 44*vir)), (80, (-10, 0, 0), 's')); F.rosto((-99, D(boca=b1, olho=1.25, sobr=-.5, sobry=.9)), (54, D(boca=b2, olho=1.05, sobr=.3, sobry=.2)), (78, D(boca=b2, olho=1., sobr=.9, sobry=-.3))).pisca(20, 60)
        rel(B, (0, 30, 20, 20, 100), (72, 30, 20, 20, 100), (82, 60, 20, 30, 120, 's')); [B.col('de'+c, (0, .5), (80, 1.)) for c in 'ED']; rel(O, (0, 96, 10, 40, 128), (50, 96, 10, 40, 128), (62, 20, 16, 14, 50, 's')); rel(X, (0, 50, 6, 50, 130), (70, 50, 6, 50, 130), (80, 26, 30, 0, 60, 's')); s.areia.em((None, None)); s.fim()
    def camera(s, f):
        def p(a, r, z): a *= G; return (r*math.cos(a), r*math.sin(a), z)
        return s.cam(f, (-4, p(-72, 3.55, 1.42), p(-70.5, 5.4, 1.42), 24.), (22, p(-69, 3.6, 1.42), p(-69, 5.4, 1.42), 24.), (58, p(-51, 3.6, 1.44), p(-50.5, 5.4, 1.42), 24.), (N_['tres']-6, p(-60, 1.7, 1.30), p(-60, 5.4, 1.12), 19., 's'), (N_['tres']+4, p(-60, 1.9, 1.30), p(-60, 5.4, 1.12), 19.))
# 4 ---------- "O Bento… GRUDA."
class Cola(Luta):
    """a mão bate no chão, a cola corre pelo piso e chega na sola do Gael, que vinha andando com o punho armado"""
    nome = 'cola'; BATE, CHEGA = 30, 56
    def monta(s):
        s.base(); n = s.n; s.goma = Graos('sp_cola', '#b8f0a0', '#5fae7a', 120, .008); B = s.tr['bento']; x, y, g = lugar_roda(FUNDAO['bento'], 5.4); [B.C.pop(k) for k in ('quad', 'tronco', 'cab')]; B.col('quad', (0, (0, 0, -.04)), (14, (0, .02, 0), 's'), (s.BATE, (0, .10, -.62), 'a'), (n, (0, .10, -.60))); B.col('tronco', (0, (4, 0, 0)), (14, (-8, 0, 0), 's'), (s.BATE, (52, 0, 0), 'a'), (n, (48, 0, 0))); B.col('cab', (0, (-4, 0, 0)), (14, (-10, 0, 0)), (s.BATE, (-44, 0, 0)), (n, (-46, 0, 0))); B.col('brD', (0, (30, 20, 20, 100)), (15, (150, 14, 0, 50), 's'), (s.BATE, (62, 4, 0, 10), 'a'), (n, (62, 4, 0, 10))); B.col('brE', (0, (30, 20, 20, 100)), (s.BATE, (30, 30, 20, 90), 's')); B.col('deD', (0, 1.), (15, 'aberta', 's')); B.rosto((-99, D(boca='sorriso', sobr=.8, sobry=-.2)), (24, D(boca='dentes', sobr=1., sobry=-.4)), (46, D(boca='riso', sobr=.7, sobry=0.)))
        Q = s.Q = em_pe(TU.gael(), PG.x+1.1, 0, -90, .13); Q.pes('E', ((PG.x+1.0, .13), -98), (12, 26, (PG.x+.1, .13), -98, .10)); Q.pes('D', ((PG.x+1.45, -.13), -82), (28, 44, (PG.x+.0, -.15), -84, .10)); Q.col('lugar', (0, (PG.x+1.2, 0, 0)), (22, (PG.x+.65, 0, 0)), (48, (PG.x+.05, 0, 0), 's'), (n, (PG.x+.03, 0, 0))); Q.col('quad', (0, (0, 0, -.07)), (48, (0, 0, -.10)), (n, (0, 0, -.08))); Q.col('tronco', (0, (10, 0, -10)), (48, (12, 0, -20)), (n, (-2, 0, -26), 's')); Q.col('cab', (0, (-16, 0, 8)), (n, (-10, 0, 14))); Q.col('brD', (0, (-10, 34, 10, 100)), (48, (-20, 44, 10, 112)), (n, (-24, 50, 10, 116))); Q.col('brE', (0, (30, 20, 20, 80)), (n, (50, 16, 20, 80))); [Q.col('de'+c, (0, 1.)) for c in 'ED']; Q.rosto((-99, D(boca='sorriso', sobr=1., sobry=-.3))); R = s.R = ravi_preso(s); vive(R, n, 4, t=(-6, 0, 0), c=(4, 0, 0)); rel(R, (0, 60, 30, 20, 110)); R.rosto((-99, D(boca='dentes', olho=1.3, sobr=-.7, sobry=1., suor=True))); s.fim(('gael', Q), ('ravi', R))
    def rota(s, u): a = s.lado('bento')*.84; b = V((PG.x+.02, -.16, 0)); p = a.lerp(b, u); return p+V((.16*math.sin(u*11), .05*math.sin(u*7), 0))
    def extra(s, f):
        k = float(np.clip((f-s.BATE)/(s.CHEGA-s.BATE), 0, 1)); n = int(1+80*k); P = np.array([s.rota(i/80)[:] for i in range(n)]); P[:, 2] = .012; r = np.stack([np.full(n, .10), np.full(n, .10), np.full(n, .026)], 1)*(1+.25*np.sin(np.arange(n)*1.7))[:, None]; L = [(P, r)] if f >= s.BATE else [(None, None)]
        if f >= s.CHEGA: j = float(sm((f-s.CHEGA)/6)); g = np.random.default_rng(3); a = g.uniform(0, 6.283, 16); L += [(np.stack([PG.x+.02+np.cos(a)*.17*j, -.16+np.sin(a)*.22*j, np.full(16, .03)], 1), np.array([[.09, .09, .055]])*j*g.uniform(.7, 1.2, (16, 1)))]
        s.goma.em(*L); s.areia.em(monte(T, .62, .62, 1., 80, 7, .12))
    def pontos(s, f): return dict(sola=(PG.x, -.16, .1))
    def camera(s, f):
        a = s.lado('bento'); r = s.rota(float(np.clip((f-s.BATE)/(s.CHEGA-s.BATE), 0, 1))); return s.cam(f, (-4, a*.52+V((1.0, 0, .80)), a+V((0, 0, .95)), 22.), (24, a*.55+V((.9, 0, .52)), a*.95+V((0, 0, .62)), 22.), (34, a*.54+V((.8, 0, .36)), a*.80+V((0, 0, .25)), 22.), (46, s.rota(.42)+V((.75, -.25, .42)), (PG.x+.05, -.05, .42), 20.), (60, (PG.x+.85, -1.15, .30), (PG.x+.02, -.08, .16), 24.), (N_['cola']+4, (PG.x+.75, -1.05, .28), (PG.x+.02, -.10, .15), 25.))
# 5 ---------- "A Dora…" "GAEL!"
class DoraVoz(Luta):
    nome = 'dora'; BO = 25
    def monta(s):
        s.base(so=[a for a in RODA_A if a > 200 or a < 60]); n = s.n; O = s.tr['dora']; [O.C.pop(k) for k in ('cab', 'tronco', 'quad')]; O.col('quad', (0, (0, 0, -.02)), (20, (0, .04, -.03), 's'), (27, (0, -.05, -.05), 'a')); O.col('tronco', (0, (0, 0, 0)), (20, (-13, 0, 0), 's'), (27, (14, 0, 0), 'a'), (n, (10, 0, 0))); O.col('cab', (0, (-4, 0, 0)), (8, (-4, 0, 30), 's'), (16, (-4, 0, 0), 's'), (20, (6, 0, 0)), (27, (-16, 0, 0), 'a')); O.col('brE', (0, (12, 12, 10, 30)), (18, (76, 40, 20, 134), 's'), (27, (92, 34, 24, 128), 's')); O.col('brD', (0, (12, 12, 10, 30)), (18, (76, 40, 20, 134), 's'), (27, (92, 34, 24, 128), 's')); [O.col('de'+c, (0, 'solta'), (18, 'meia')) for c in 'ED']; O.rosto((-99, D(boca='torta', olho=1., sobr=.5, sobry=.1)), (18, D(boca='o', olho=.8, sobr=.6)), (25, D(boca='grito', olho=.75, sobr=1., sobry=-.4))).pisca(12)
        for q in ('bento', 'otto'): F = s.tr[q]; F.C.pop('cab'); d = 1 if q == 'bento' else -1; F.col('cab', (0, (-4, 0, 30*d)), (24, (-4, 0, 30*d)), (32, (-4, 8*d, 50*d), 's')); F.rosto((-99, D(boca='sorriso')), (28, D(boca='o', olho=1.35, sobr=-.3, sobry=1.)))
        s.som = Aneis('#efe0ff', '#c0a4ea'); s.areia.em((None, None)); s.fim()
    def extra(s, f): # a voz sai em anéis
        a = s.lado('dora'); d = (-a).normalized(); o = a+V((0, 0, 1.40))+d*.16; L = []
        for j in range(4): t = f-s.BO-j*4.5; L.append((o+d*t*.12, math.atan2(d.x, -d.y), .07+t*.050) if 0 < t < 17 else None)
        s.som.em(L)
    def camera(s, f):
        a = s.lado('dora'); d = a.normalized(); l = V((-d.y, d.x, 0)); return s.cam(f, (-4, a-d*1.75+l*.55+V((0, 0, 1.44)), a+V((0, 0, 1.36)), 24.), (22, a-d*1.45+l*.35+V((0, 0, 1.42)), a+V((0, 0, 1.38)), 24.), (30, a-d*2.0+l*.62+V((0, 0, 1.34)), a+V((0, 0, 1.36)), 22., 's'), (N_['dora']+4, a-d*2.1+l*.75+V((0, 0, 1.34)), a+V((0, 0, 1.36)), 22.))
# 6 ---------- "DIRETORA?!" e a queda
class Cai(Luta):
    """ele vira a cabeça, o pé não sai do chão, o corpo sai: cai de cara. O Ravi estava com a mão esticada"""
    nome = 'cai'; plat = dict(susto=(62,)); TOMBO = 60
    def monta(s):
        s.base(); n = s.n; s.goma = Graos('sp_cola', '#b8f0a0', '#5fae7a', 160, .008); Q = s.Q = em_pe(TU.gael(), PG.x, 0, -90, .14); Q.pes('E', ((PG.x+.10, .13), -98)); Q.pes('D', ((PG.x, -.15), -84)); t = s.TOMBO
        Q.col('giro', (0, -90)); Q.col('solto', (0, 0.), (38, 0.), (48, 1.)); Q.col('quad', (0, (0, 0, -.08)), (8, (0, .02, -.05), 's'), (28, (0, .02, -.06)), (36, (0, .05, -.10), 's'), (45, (0, -.18, -.06), 'a'), (t, (0, -.74, -.73), 'a'), (t+4, (0, -.74, -.69), 'd'), (t+8, (0, -.74, -.735), 'a'), (n, (0, -.74, -.735))); Q.col('tronco', (0, (-4, 0, -20)), (8, (-8, 0, 30), 's'), (28, (-6, 0, 34)), (36, (-6, 0, -8), 's'), (45, (26, 0, 0), 'a'), (t, (88, 0, 0), 'a'), (t+4, (80, 0, 0), 'd'), (t+8, (88, 0, 0), 'a')); Q.col('cab', (0, (-10, 0, 10)), (7, (-8, 0, 74), 's'), (28, (-8, 0, 78)), (36, (-12, 0, 0), 's'), (48, (-10, 0, 0)), (t, (-4, 0, 0)))
        Q.col('brD', (0, (-24, 50, 10, 116)), (8, (10, 40, 10, 90), 's'), (28, (10, 38, 10, 84)), (37, (-24, 46, 10, 112), 's'), (47, (96, 50, 0, 40), 'a'), (54, (150, 60, 0, 20)), (t, (156, 40, 0, 16)), (n, (156, 40, 0, 16))); Q.col('brE', (0, (50, 16, 20, 80)), (8, (14, 26, 10, 50), 's'), (36, (20, 26, 10, 60)), (47, (100, 56, 0, 30), 'a'), (54, (160, 60, 0, 20)), (t, (156, 44, 0, 16)), (n, (156, 44, 0, 16))); [Q.col('de'+c, (0, 1.), (6, .8), (36, 1.), (46, 'aberta', 'a')) for c in 'ED']; Q.rosto((-99, D(boca='sorriso', sobr=1., sobry=-.3)), (3, D(boca='o', olho=1.35, sobr=-.6, sobry=1.)), (30, D(boca='traco', olho=1.2, sobr=-.3, sobry=.6)), (44, D(boca='grito', olho=1.35, sobr=-.6, sobry=1.)), (t, D(boca='traco', olho=.1, modo='pisca')))
        R = s.R = ravi_preso(s); vive(R, n, 4, t=(-6, 0, 0), c=(4, 0, 0)); R.C.pop('tronco'); R.col('tronco', (0, (-10, 0, 0)), (30, (-14, 0, 0)), (42, (4, 0, 14), 's'), (n, (0, 0, 6))); R.col('brE', (0, (60, 30, 20, 110)), (30, (64, 30, 24, 116)), (42, (30, 34, 20, 90), 's')); R.col('brD', (0, (60, 30, 20, 110)), (30, (64, 30, 24, 116)), (42, (90, 2, 0, 8), 's'), (72, (88, 2, 0, 10)), (82, (52, 10, 24, 96), 's'), (n, (50, 10, 24, 98))); [R.col('de'+c, (0, 'aberta')) for c in 'ED']; R.col('muD', (0, (0, 0, 0)), (34, (0, 0, 0)), (42, (58, 0, 0), 's'), (74, (58, 0, 0)), (84, (0, 0, 80), 's')); R.C.pop('cab'); R.col('cab', (0, (4, 0, 0)), (36, (10, 0, 0)), (62, (12, 0, 0)), (72, (12, 0, 0), 's'), (84, (22, 0, 10), 's')); R.rosto((-99, D(boca='dentes', olho=1.3, sobr=-.7, sobry=1., suor=True)), (38, D(boca='dentes', olho=.1, modo='pisca', sobr=-.7, sobry=.4, suor=True)), (68, D(boca='o', olho=1.35, sobr=-.4, sobry=1.))).pisca(98); s.fim(('gael', Q), ('ravi', R))
    def extra(s, f):
        g = np.random.default_rng(3); a = g.uniform(0, 6.283, 16); L = [(np.stack([PG.x+.02+np.cos(a)*.17, -.16+np.sin(a)*.22, np.full(16, .03)], 1), np.array([[.09, .09, .055]])*g.uniform(.7, 1.2, (16, 1)))]; s.goma.em(*L); c = (PG.x-1.35, 0, .05); s.areia.em(monte(T, .62, .62, 1., 80, 7, .12), estouro(f, s.TOMBO, c, 60, .075, .09, 24, .085, 8))
    def camera(s, f): v = treme(f, (s.TOMBO, 9, .9)); r = s.cam(f, (-4, (PG.x-1.2, -2.1, 1.30), (PG.x-.05, 0, 1.36), 24.), (26, (PG.x-1.4, -2.3, 1.25), (PG.x-.15, 0, 1.28), 24.), (46, (PG.x-1.3, -4.1, 1.10), (PG.x-1.15, 0, .92), 16.), (68, (PG.x-.6, -4.0, .95), (PG.x-1.2, 0, .78), 16.), (N_['cai']+4, (PG.x-.7, -1.75, 1.15), (T.x, 0, 1.18), 23., 's')); return r[0]+v, r[1]+v*.6, r[2]
# 7 ---------- "E o Gael… PERDEU a paciência." "CHEGA!"
GG = V((1.75, 0, 0))
class Cresce(Luta):
    nome = 'gigante'; plat = dict(susto=(74,))
    def monta(s):
        s.base(); n = s.n; Q = s.Q = em_pe(TU.gael(), .9, 0, -90, .20); Q.col('quad', (0, (0, -.10, -.50)), (14, (0, -.10, -.46)), (36, (0, 0, -.14), 's'), (62, (0, 0, -.16)), (74, (0, .05, -.26), 's'), (82, (0, -.02, -.10), 'd')); Q.col('tronco', (0, (58, 0, 0)), (14, (54, 0, 0)), (36, (18, 0, 0), 's'), (62, (14, 0, 0)), (74, (34, 0, 0), 's'), (82, (-14, 0, 0), 'd')); Q.col('cab', (0, (30, 0, 0)), (22, (26, 0, 0)), (38, (4, 0, 0), 's'), (62, (0, 0, 0)), (74, (20, 0, 0), 's'), (82, (-24, 0, 0), 'd')); rel(Q, (0, 40, 16, 10, 40), (14, 40, 16, 10, 40), (36, 14, 26, 10, 50, 's'), (62, 18, 28, 10, 60), (74, 60, 6, 40, 120, 's'), (82, 60, 76, -10, 40, 'd'), (n, 60, 78, -10, 40)); [Q.col('de'+c, (0, .3), (36, 1.), (72, 1.), (82, 'aberta', 'd')) for c in 'ED']; Q.rosto((-99, D(boca='traco', olho=.6, sobr=1., sobry=-.4)), (30, D(boca='dentes', sobr=1., sobry=-.5)), (72, D(boca='grito', sobr=1., sobry=-.5)))
        B = s.B = Gigante((GG.x, 0, -6.), -90.); B.anda((0, (GG.x, 0, -6.)), (74, (GG.x, 0, -6.)), (102, (GG.x, 0, .25), 'd'), (110, (GG.x, 0, 0), 's')); B.col('omD', (0, (-.3, .3, 0)), (96, (-.2, .9, .2)), (108, (-.5, .7, .2)), (124, (-2.6, .3, 0), 's')); B.col('omE', (0, (-.3, -.3, 0)), (96, (-.2, -.9, -.2)), (112, (-.5, -.5, 0), 's')); B.col('anD', (0, (-.3, 0, 0)), (124, (-.9, 0, 0), 's')); B.col('queixo', (0, (.0, 0, 0)), (92, (.5, 0, 0), 's'), (116, (.3, 0, 0))); B.col('tr', (0, (0, 0, 0)), (100, (-.22, 0, 0), 's'), (124, (-.12, 0, -.2), 's')); B.col('cab', (0, (0, 0, 0)), (98, (-.3, 0, 0), 's'), (112, (.35, 0, 0), 's'))
        R = s.R = ravi_preso(s); vive(R, n, 4, t=(-4, 0, 0), c=(0, 0, 0)); R.C.pop('cab'); R.col('cab', (0, (10, 0, 0)), (60, (0, 0, 0)), (80, (0, 0, 0)), (104, (-38, 0, 0), 's')); rel(R, (0, 20, 16, 10, 40), (70, 40, 24, 20, 100), (96, 70, 34, 20, 110, 's')); [R.col('de'+c, (0, 'aberta')) for c in 'ED']; R.rosto((-99, D(boca='sorriso', olho=1.1, sobr=-.3, sobry=.7)), (40, D(boca='dentes', olho=1.2, sobr=-.6, sobry=1., suor=True)), (84, D(boca='grito', olho=1.4, sobr=-.7, sobry=1., suor=True))); s.fim(('gael', Q), ('ravi', R))
    def extra(s, f):
        s.B.poe(f); g = np.random.default_rng(6); n = 200; k = float(sm((f-30)/50)); a = g.uniform(0, 6.283, n)-f*(.10+.16*k); z = (g.uniform(0, 1, n)+f*.016*g.uniform(.5, 1.5, n)) % 1; fr = float(1-sm((f-98)/18)); al = 1.5+3.2*float(sm((f-66)/30)); q = (.6+1.1*z+1.2*float(sm((f-70)/26)))*(1+.10*np.sin(a*3)); P = np.array([.9+.8*float(sm((f-70)/24)), 0, 0])+np.stack([np.cos(a)*q, np.sin(a)*q, z*al*max(k, .05)+.05], 1); L = [(P, .13*g.uniform(.5, 1.4, n)*np.sin(np.pi*z)**.6*k*(.6+.9*float(sm((f-66)/26)))*fr+1e-4)]; s.areia.em(*L, monte(T, .62, .62, 1., 60, 7, .13))
        if f >= 94:
            def e(o): o.hide_render = o.hide_viewport = True; [e(c) for c in o.children]
            e(s.Q.h.raiz)
    def camera(s, f): v = treme(f, (76, 24, .7)); r = s.cam(f, (-4, (-.55, -.95, 1.0), (.55, 0, .98), 24.), (36, (-.85, -1.25, .95), (.75, 0, 1.18), 24.), (66, (-1.3, -1.9, .85), (.8, 0, 1.15), 22.), (100, (-3.9, -2.2, .75), (.9, 0, 2.5), 18.), (N_['gigante']+4, (-4.3, -1.5, .90), (.9, 0, 2.55), 18.)); return r[0]+v, r[1]+v*.6, r[2]
# 8 ---------- "Faltava UM. O OTTO. O poder dele… é CHEIRO."
class OttoCheiro(Luta):
    """por cima do ombro do Otto: o punho lá em cima. A câmera vem até a cara dele. Ele enche o peito, aponta e solta"""
    nome = 'otto'; SOLTA = 92
    def monta(s):
        s.base(); n = s.n; s.fumo = Graos('sp_fumo', '#a9dc4c', '#6a9c62', 90, .014); O = s.tr['otto']; [O.C.pop(k) for k in ('cab', 'tronco', 'quad')]; S_ = s.SOLTA; O.col('quad', (0, (0, 0, -.03)), (50, (0, 0, -.03)), (66, (0, .03, -.02), 's'), (84, (0, .06, -.02), 's'), (S_+3, (0, -.07, -.14), 'a')); O.col('tronco', (0, (2, 0, 0)), (28, (0, 0, 0)), (62, (0, 0, 0)), (84, (-16, 0, -14), 's'), (S_+3, (20, 0, 10), 'a'), (n, (15, 0, 8))); O.col('cab', (0, (-14, 0, 0)), (28, (-14, 0, 0)), (40, (2, 0, 0), 's'), (56, (4, 0, 0)), (84, (6, 0, 6), 's'), (S_+3, (-20, 0, 0), 'a')); O.col('brD', (0, (12, 10, 10, 30)), (40, (12, 10, 10, 30)), (56, (40, 12, 30, 110), 's'), (84, (10, 40, 10, 120), 's'), (S_+3, (94, 2, 0, 6), 'a'), (n, (92, 4, 0, 8))); O.col('brE', (0, (12, 10, 10, 30)), (40, (12, 10, 10, 30)), (56, (40, 12, 30, 110), 's'), (84, (60, 20, 40, 130), 's'), (S_+3, (20, 40, 10, 70), 's')); O.col('deD', (0, .4), (56, 'aberta', 's'), (72, 1., 's'), (86, 1.), (S_+2, 'aberta', 'a')); O.col('deE', (0, .4), (56, 'aberta', 's'), (72, 1., 's')); O.rosto((-99, D(boca='o', olho=1.2, sobr=-.5, sobry=.9)), (32, D(boca='traco', olho=1., sobr=0., sobry=.3)), (56, D(boca='sorriso', olho=1., sobr=.6, sobry=0.)), (84, D(boca='traco', olho=.8, sobr=1., sobry=-.4)), (S_, D(boca='riso', olho=1., sobr=1., sobry=-.2))).pisca(36, 50, 76)
        B = s.B = Gigante((GG.x, 0, 0), -90.); braco(B, 0.); R = s.R = ravi_preso(s); mao_erguida(R, n); s.fim(('ravi', R))
    def extra(s, f):
        s.B.poe(f); s.areia.em(monte(T, .62, .62, 1., 60, 7, .13)); O = s.tr['otto']; o = s.m(O, 'D', f); alvo = V(s.B.onde('cab', (0, -1.0, 2.6))); g = np.random.default_rng(8); L = []
        if 58 < f: k = float(sm((f-58)/24))*float(1-sm((f-s.SOLTA)/10)); a = g.uniform(0, 6.283, 12)+f*.2; L.append((np.array(o[:])+np.stack([np.cos(a)*.11, np.sin(a)*.11, .10*np.sin(a*2)], 1), .050*k*g.uniform(.6, 1.3, 12)+1e-4))
        L.append(nuvem(f, s.SOLTA, o, alvo)); s.fumo.em(*L)
    def camera(s, f):
        a = s.lado('otto'); d = a.normalized(); l = V((-d.y, d.x, 0)); q = Coluna([(-4, (150, 1.35, 1.80, 1.), 'c'), (20, (142, 1.35, 1.72, 1.), 'c'), (46, (32, 1.75, 1.40, 0.), 's'), (90, (18, 1.70, 1.36, 0.), 'c'), (N_['otto']+2, (128, 1.9, 1.75, .8), 's')]).em(f); w = q[0]*G; k = float(q[3]); c = a-d*math.cos(w)*q[1]+l*math.sin(w)*q[1]+V((0, 0, q[2])); al = (a+V((0, 0, 1.30))).lerp(V((-.1, 0, 1.75)), max(k, 0.))
        if k < 0: al = al-d*(-k*4)+V((0, 0, .1))
        return c, al, 22.-6.*max(k, 0.)-2.*max(-k, 0.)*7
def braco(B, d): # o punho lá em cima, tremendo
    B.col('omD', (0, (-2.6, .3, 0)), (400, (-2.7, .3, 0))); B.col('anD', (0, (-.9, 0, 0))); B.col('omE', (0, (-.5, -.5, 0))); B.col('tr', (0, (-.12, 0, -.2))); B.col('cab', (0, (.35, 0, 0))); B.col('queixo', (0, (.3, 0, 0)))
def mao_erguida(R, n): R.col('quad', (0, (0, .03, -.06))); R.col('tronco', (0, (-8, 0, 10)), (n, (-10, 0, 10))); R.col('cab', (0, (18, 0, 0)), (n, (22, 0, 0))); R.col('brD', (0, (118, 4, 0, 14))); R.col('brE', (0, (100, 10, 40, 128))); [R.col('de'+c, (0, 'aberta')) for c in 'ED']; R.col('muD', (0, (50, 0, 0))); R.rosto((-99, D(boca='dentes', olho=.1, modo='pisca', sobr=-.8, sobry=.5, suor=True)))
def nuvem(f, f0, o, alvo, n=36, vida=26., fim=1e9):
    """gomos verdes que saem da mão, sobem em arco e fecham em volta da cara do gigante"""
    if f < f0: return None, None
    g = np.random.default_rng(77); b = f0+g.uniform(0, 14, n); u = np.clip((f-b)/vida, 0, 1); k = f > b; a = g.uniform(0, 6.283, n)+f*.05; q = g.uniform(.2, 1., n); u_ = sm(u)[:, None]; o, alvo = np.array(o[:]), np.array(alvo[:]); P = o+(alvo-o)*u_; P[:, 2] += 1.1*np.sin(np.pi*u)*(.5+.5*q); e = np.stack([.55*np.cos(a)+.35, np.sin(a)*1.15, .75*np.sin(a*2+q*5)+.05], 1); P += e*(.08+1.0*u_)*(.7+.4*q[:, None]); r = (.06+.15*u)*g.uniform(.7, 1.3, n); r *= 1-float(sm((f-fim)/26)); return P[k], r[k]+1e-4
# 9 ---------- o golpe para no ar e o gigante desmonta
class Desmonta(Luta):
    nome = 'desmonta'; plat = dict(susto=(14, 74)); PARA, CAI = 14, 74
    def monta(s):
        s.base(); n = s.n; s.fumo = Graos('sp_fumo', '#a9dc4c', '#6a9c62', 90, .014); B = s.B = Gigante((GG.x, 0, 0), -90.); P, C = s.PARA, s.CAI
        B.col('omD', (0, (-2.7, .3, 0)), (P, (-1.27, .01, -.08), 'a'), (P+3, (-1.38, .01, -.08), 's'), (40, (-1.42, .01, -.08)), (54, (.1, .35, 0), 's'), (66, (.25, .5, 0), 's'), (C, (0, .6, 0), 's')); B.col('anD', (0, (-.9, 0, 0)), (P, (-.18, 0, 0), 'a'), (40, (-.18, 0, 0)), (54, (-.25, 0, 0), 's'), (66, (-.15, 0, 0), 's')); B.col('omE', (0, (-.5, -.5, 0)), (30, (-.5, -.5, 0)), (52, (-1.5, -.2, .5), 's')); B.col('anE', (0, (-.45, 0, 0)), (52, (-1.7, 0, 0), 's')); B.col('tr', (0, (-.12, 0, -.2)), (P, (.30, .01, -.55), 'a'), (40, (.27, .01, -.5)), (52, (.05, .12, 0), 's'), (60, (.02, -.14, 0), 's'), (68, (-.05, .12, 0), 's'), (C+16, (-.5, 0, 0), 'a')); B.col('cab', (0, (.35, 0, 0)), (P, (-.1, 0, 0)), (26, (-.1, 0, .25), 's'), (34, (-.1, 0, -.25), 's'), (42, (-.25, .2, 0), 's'), (54, (.2, -.2, .2), 's'), (66, (-.4, .2, 0), 's')); B.col('queixo', (0, (.3, 0, 0)), (22, (0, 0, 0)), (40, (.1, 0, 0)), (50, (.65, 0, 0), 's'), (C, (.5, 0, 0))); B.anda((0, (GG.x, 0, 0)), (C, (GG.x, 0, 0)), (C+22, (GG.x, 0, -5.6), 'a'))
        Q = s.Q = em_pe(TU.gael(), 1.2, -.1, -80, .26); Q.col('solto', (0, 1.)); Q.col('quad', (0, (0, .05, -.20))); Q.pes('E', ((.72, .20), -98)); Q.pes('D', ((.74, -.34), -66)); Q.col('tronco', (0, (4, 0, 0)), (98, (4, 6, 0)), (108, (4, -6, 0), 's'), (120, (4, 6, 0), 's')); Q.col('cab', (0, (0, -10, 0)), (96, (0, -12, -20)), (108, (0, 12, 20), 's'), (122, (0, -12, -20), 's')); rel(Q, (0, 20, 30, 0, 30)); Q.rosto((-99, D(boca='torta', olho=.7, sobr=-.4, sobry=.6)))
        R = s.R = ravi_preso(s); mao_erguida(R, n); R.C.pop('cab'); R.C.pop('tronco'); R.C.pop('brE'); R.C.pop('brD'); R.col('tronco', (0, (-8, 0, 10)), (P, (-22, 0, 10), 'a'), (46, (-20, 0, 10)), (60, (-8, 0, 4), 's'), (C+4, (-16, 0, 0), 's'), (100, (0, 0, 0), 's')); R.col('cab', (0, (18, 0, 0)), (P, (26, 0, 0)), (34, (24, 0, 0)), (48, (-14, 0, 0), 's'), (C, (-20, 0, 0)), (96, (6, 0, 0), 's')); R.col('brD', (0, (118, 4, 0, 14)), (P, (104, 4, 0, 30), 'a'), (n, (100, 6, 0, 24))); R.col('brE', (0, (100, 10, 40, 128)), (50, (90, 12, 40, 120)), (66, (30, 20, 10, 60), 's')); R.rosto((36, D(boca='traco', olho=.6, sobr=-.3, sobry=1., suor=True)), (50, D(boca='o', olho=1.35, sobr=-.5, sobry=1.)), (C+26, D(boca='o', olho=1.2, sobr=-.2, sobry=.9))).pisca(92); s.fim(('gael', Q), ('ravi', R))
    def extra(s, f):
        s.B.poe(f); C = s.CAI; k = float(sm((f-C)/18)); alvo = V(s.B.onde('cab', (0, -1.0, 2.6))); alvo.z = max(alvo.z, 1.6); s.fumo.em(nuvem(f+116, 62, V((2.6, -3.2, 1.5)), alvo, vida=26., fim=C+116-4)); g = np.random.default_rng(12); n = 170; t = f-C-g.uniform(0, 12, n); z0 = g.uniform(1., 4.6, n); a = g.uniform(0, 6.283, n); q = g.uniform(.2, 1.5, n); P = np.stack([GG.x+np.cos(a)*q*(1+.02*np.maximum(t, 0)), np.sin(a)*q*(1+.02*np.maximum(t, 0)), np.maximum(.06, z0-.012*np.maximum(t, 0)**2)], 1); v = t > 0
        s.areia.em((P[v], (.17*g.uniform(.6, 1.4, n)*float(1-sm((f-C-30)/16)))[v]+1e-4), monte((GG.x-.1, 0, 0), 1.7, .75, k, 80, 13, .24), monte(T, .62, .62, 1., 50, 7, .14)); sobe = f > C+14
        def e(o): o.hide_render = o.hide_viewport = not sobe; [e(c) for c in o.children]
        e(s.Q.h.raiz)
    def camera(s, f): v = treme(f, (s.PARA, 9, .8), (s.CAI+8, 16, 1.)); r = s.cam(f, (-4, (-4.3, -2.6, 1.9), (-1.0, 0, 2.0), 15.), (12, (-4.2, -3.2, 3.1), (-.9, 0, 2.1), 15.), (44, (-3.3, -4.4, 3.1), (-.55, 0, 2.1), 13.), (52, (-1.6, -4.9, 2.6), (-.1, 0, 2.0), 11.), (66, (-.9, -5.1, 2.1), (.30, 0, 1.9), 10.), (84, (-.7, -5.0, 1.9), (.25, 0, 1.75), 10.4), (N_["desmonta"]+4, (-.6, -4.7, 1.35), (-.45, 0, .95), 14.5)); return r[0]+v, r[1]+v*.6, r[2]
# 10 ---------- "E todo mundo achou que foi o RAVI."
class Fama(Luta):
    """festa em volta do Ravi. A câmera recua e passa pelos três, parados na frente, que ninguém olha"""
    nome = 'fama'; plat = dict(festa=1)
    def monta(s):
        s.base(so=[]); n = s.n; R = s.R = em_pe(TU.ravi(), -.6, .6, 10, .12); vive(R, n, 4, t=(-2, 0, 0)); R.C.pop('cab'); R.col('cab', (0, (-4, 0, 20)), (24, (-4, 0, -20), 's'), (46, (4, 0, 24), 's'), (n, (4, 0, 24))); R.col('brD', (0, (30, 14, 20, 90)), (12, (74, 62, 0, 104), 's'), (24, (70, 62, 0, 96), 's'), (36, (74, 62, 0, 106), 's'), (n, (52, 40, 10, 96))); R.col('brE', (0, (20, 14, 20, 50)), (20, (120, 30, 40, 140), 's')); R.rosto((-99, D(boca='o', olho=1.2, sobr=-.3, sobry=.9)), (20, D(boca='dentes', olho=1.1, sobr=-.4, sobry=.8)), (52, D(boca='traco', olho=1.05, sobr=-.6, sobry=.8))).pisca(30, 62)
        s.pl = Plateia(n, [], festa=1); L = [(-1.5, .9), (.35, .95), (-2.2, .2), (1.05, .3), (-1.0, 1.9), (.1, 2.0), (-2.1, 1.7), (1.2, 1.6), (-.45, 3.0), (-1.7, 2.9), (.9, 2.8)]; F0 = Plateia(n, [i*18. for i in range(len(L))], festa=1)
        for F, (x, y) in zip(F0.F, L): d = V((-.6-x, .6-y, 0)); F.C['lugar'] = [(k[0], (x, y, float(k[1][2]) if len(k[1]) > 2 else 0.), k[2]) for k in F.C.get('lugar', [(0, (x, y, 0), 'c')])]; F.k0['lugar'] = (x, y, 0); F.k0['giro'] = gi = math.degrees(math.atan2(d.x, -d.y)); F.pes('E', ((x-.12, y), gi)); F.pes('D', ((x+.12, y), gi)); F.assa(n)
        s.pl = F0
        for i, (q, x, y) in enumerate((('bento', -.95, -2.5), ('dora', -.15, -2.35), ('otto', .65, -2.5))): F = s.tr[q]; F.C.clear(); F.k0['lugar'] = (x, y, 0); F.k0['giro'] = 172-8*i; F.pes('E', ((x+.12, y), 172)); F.pes('D', ((x-.12, y), 188)); vive(F, n, 40+i, t=(6, 0, 0)); F.C.pop('cab'); F.col('cab', (0, (4, 0, 0)), (44, (4, 0, 0)), (60, (14, 0, (60, 40, -60)[i]), 's')); F.rosto((-99, D(boca='traco', sobr=-.4, sobry=.4)))
        s.areia.em((None, None)); s.fim(('ravi', R))
    def camera(s, f): return s.cam(f, (-4, (-.9, -1.55, 1.40), (-.6, .6, 1.38), 22.), (22, (-.8, -1.75, 1.42), (-.6, .7, 1.36), 21.), (62, (-.1, -5.2, 1.62), (-.25, .2, 1.18), 20.), (N_['fama']+4, (-.05, -5.5, 1.62), (-.2, .2, 1.16), 20.))
def poda(C, pl, i):
    """quem está atrás da câmera ou fora do quadro não é calculado"""
    I = C.cam.matrix_world.inverted(); tx = C.cam.data.sensor_height*9/32/C.cam.data.lens
    for F in [*pl.pl.F, *[f for q, f in pl.tr.items() if q not in getattr(pl, 'sempre', ())]]:
        p = I@(V(F.Y[int(i)]['pos'])+V((0, 0, .9))); some = p.z > -.2 or abs(p.x) > -p.z*tx*1.1+.75
        if getattr(F, 'some', None) != some:
            F.some = some
            for o in F.pecas if hasattr(F, 'pecas') else junta_pecas(F): o.hide_render = some
def junta_pecas(F):
    def ts(o): return [o]+[x for c in o.children for x in ts(c)]
    F.pecas = [o for o in ts(F.h.raiz) if o.type == 'MESH' and not o.hide_render]; return F.pecas
def previa(P, pa, q):
    """rascunho em movimento em duas camadas: 'pvfundo' = só o pátio, que não muda, com a cena guardada na memória; 'pvgente' = gente, areia e plateia sobre o vazio, com a sombra no chão. env LISTA, PARTE=i/n, LARG, AM"""
    import palco as PC, os, time; os.makedirs(pa, exist_ok=True); t0 = time.time(); fu = q == 'pvfundo'; PC.monta = lambda cam, patio=False, roda=None: PR.monta(cam, poco_=False); W = int(os.environ.get('LARG', 540))
    if fu: P.monta = lambda s: None
    C = PC.Palco(P, fu); pl = C.pl; [i.scale(max(8, i.size[0]//k), max(8, i.size[1]//k)) for i in bpy.data.images for k in [4 if i.name.startswith('fig') else 2] if not fu and i.size[0] > 64]; print('monta', round(time.time()-t0, 1), pl.n, flush=True); C.saida(W, W*16//9, int(os.environ.get('AM', 4 if fu else 6)), not fu); c = C.sc.cycles; c.max_bounces = 3; c.diffuse_bounces = 1; i_ = C.sc.render.image_settings
    if fu: c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; C.sc.render.use_persistent_data = True; i_.file_format = 'JPEG'; i_.quality = 95
    else:
        c.use_denoising = False; C.sc.render.use_persistent_data = os.environ.get('GUARDA', '1') == '1'
        for o in bpy.data.objects: # figurante aparece com 60 pixels: sem traço e com o cabelo ralo
            if not o.name.startswith('fig') or o.type != 'MESH': continue
            [o.modifiers.remove(m) for m in list(o.modifiers) if m.type == 'SOLIDIFY']
            if 'cabelo' in o.name or 'bola' in o.name: m = o.modifiers.new('ralo', 'DECIMATE'); m.ratio = .18; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='ralo')
    L = list(range(pl.n)); a, b = map(int, os.environ.get('PARTE', '0/1').split('/')); L = [int(x) for x in os.environ['LISTA'].split(',')] if os.environ.get('LISTA') else L[len(L)*a//b:len(L)*(a+1)//b]
    if not fu: bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, .004)); bpy.context.object.is_shadow_catcher = True; K = PR.PT.HORAS['tarde']; so = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN']; so or bpy.ops.object.light_add(type='SUN', rotation=V(K['dir']).to_track_quat('-Z', 'Y').to_euler()); so = so or [bpy.context.object]; so[0].data.energy = 4; so[0].data.angle = .02
    for i in L:
        aq = f'{pa}/{"f" if fu else "g"}{i:04d}.{"jpg" if fu else "png"}'
        if os.path.exists(aq): continue
        t = time.time(); C.mira(i) if fu else (C.poe(i), poda(C, pl, i)); fu and C.A['vivo'](i) if False else None; t1 = time.time(); C.bate(aq); print(q, i, round(t1-t, 1), round(time.time()-t1, 1), flush=True)
    print('FEITO', P.nome, q, flush=True)
CENAS = dict(desafio=Desafio, fuga=Fuga, tres=Tres, cola=Cola, dora=DoraVoz, cai=Cai, gigante=Cresce, otto=OttoCheiro, desmonta=Desmonta, fama=Fama)
if __name__ == '__main__': previa(CENAS[sys.argv[1]], sys.argv[3], sys.argv[2]) if sys.argv[2][:2] == 'pv' else principal(CENAS)
