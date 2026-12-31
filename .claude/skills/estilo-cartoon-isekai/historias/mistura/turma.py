"""TURMA DE MISTURA PROIBIDA (originais): ravi() sem elemento, maya() fogo, gael() areia. Uniforme do Colégio Prisma: colete verde-escuro com friso mostarda sobre camisa creme; a gravata e o losango do peito têm a cor do elemento."""
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(_d, '..', p)) for p in ('lixo_lendario', 'lixo_cel')]
from boneco import *; from modelo2 import _dir, fluxo
VERDE, CREME, MOST = '#1f6a5c', '#f4ead2', '#e6a92e'
# ---------- cabelos ----------
def base_(g, el0=44, nuca=60, cai=20, esp=1.03): # touca de mechas que cobre a cabeça toda
    T = []; k = _dir(180, 60)
    for i in range(26): az = -180+360*i/26; el = el0-(nuca if abs(az) > 62 else cai)*abs(az)/180; a = _dir(az, el); T.append(([a.lerp(k, u).normalized()*R*(esp+.09*math.sin(math.pi*u)) for u in np.linspace(0, .96, 7)], .038, .016, i % 3, 0.))
    return T
def redemoinho(semente=11):
    """RAVI: cabelo cheio que não obedece, cada ponta para um lado, com um tufo em pé atrás"""
    g = np.random.default_rng(semente); T = base_(g)
    for el, n, L in ((40, 8, .34), (54, 8, .44), (68, 7, .48), (82, 5, .46)):
        for i in range(n): a = -100+200*(i+.5)/n+g.uniform(-8, 8); d = _dir(a, el); v = (d*.8+V((g.uniform(-.7, .7), -.25, g.uniform(-.1, .5)))).normalized(); q = R*L*g.uniform(.8, 1.2); T.append(([d*R*1.0, d*R*1.07+v*q*.4, d*R*1.07+v*q*.85, d*R*1.05+v*q*1.15+V((0, 0, -R*.06))], .046, .026, int(g.integers(3)), .35))
    d = _dir(170, 78); T += [([d*R, d*R*1.2+V((x, 0, 0)), d*R*1.5+V((x*2.4, 0, R*.10))], .034, .020, 1, .3) for x in (-.02, .012, .035)]
    return T
def rabo_chama(semente=7):
    """MAYA: franja reta de um lado, rabo de cavalo alto que sobe em ponta, como labareda"""
    g = np.random.default_rng(semente); T = base_(g, 42, 58, 18); c = _dir(180, 58)*R*1.05
    for i in range(16): a = i*2.39996; u = i/15; t = V((math.cos(a)*.5, .55, .75+.35*math.sin(a))).normalized(); L = R*(1.0+.55*g.random()); T.append(([c, c+t*L*.35, c+t*L*.75+V((0, R*.10, R*.10)), c+t*L*1.10+V((0, R*.05, R*.34))], .048, .030, i % 3, .3))
    for i in range(6): T.append((fluxo(34-i*13, 54, -22, -30-i*1.5, 1.07, .13, 1.10, -3, 7), .032, .018, i % 3, .2))
    for l in (-1, 1): T.append((fluxo(l*66, 34, l*4, -62, 1.06, .10, 1.10, l*5, 8), .026, .014, 1, .4))
    return T
def duna(semente=9):
    """GAEL: cabelo claro e pesado repartido no meio, em ondas como duna, até a orelha"""
    g = np.random.default_rng(semente); T = base_(g, 46, 66, 14)
    for l in (-1, 1):
        for j in range(8): T.append((fluxo(l*(3+j*3), 74-j*4, l*(50+j*7), -34-j*3, 1.05+.012*j, .13, 1.10, l*(9-j), 9), .036, .018, j % 3, .15))
        for j in range(3): T.append((fluxo(l*(82+j*16), 34, l*4, -42, 1.05, .08, 1.10, l*5, 8), .034, .016, j % 3, .2))
    return T
# ---------- logo ----------
ARCO = ('#f0602a', '#f2b632', '#5fb85a', '#3f9fe0', '#8a5ac8')   # fogo, areia, planta, gelo, sombra
def logo(d, x, y, r, fundo=CREME, ln='#17332e', nome=False):
    """Colégio Prisma: escudo com um prisma; entra um raio branco e sai um leque de cores. nome=True escreve embaixo"""
    P = [(x-r, y-r*.92), (x, y-r*1.12), (x+r, y-r*.92), (x+r*.94, y+r*.30), (x+r*.55, y+r*.86), (x, y+r*1.22), (x-r*.55, y+r*.86), (x-r*.94, y+r*.30)]; w = max(3, int(r*.12)); d.polygon(P, fill=MOST); d.line(P+P[:2], fill=ln, width=w, joint='curve'); Q = [(x+(a-x)*.84, y+(b-y)*.84) for a, b in P]; d.polygon(Q, fill='#17463e')
    for i, c in enumerate(ARCO): a, b = -.42+i*.20, -.42+(i+1)*.20; d.polygon([(x+r*.10, y-r*.04), (x+r*.80, y+r*a*1.05+r*.04), (x+r*.80, y+r*b*1.05+r*.04)], fill=c)
    d.line((x-r*.80, y+r*.26, x-r*.16, y+r*.02), fill='#ffffff', width=max(3, int(r*.11))); T = [(x, y-r*.62), (x+r*.52, y+r*.42), (x-r*.52, y+r*.42)]; d.polygon(T, fill='#dff4f2'); d.polygon([T[0], T[1], (x+r*.10, y+r*.42)], fill='#a9d8dc'); d.line(T+T[:2], fill=ln, width=w, joint='curve')
    if nome: d.text((x, y+r*1.62), nome if isinstance(nome, str) else 'PRISMA', font=E.fonte_(int(r*.62)), fill=fundo, stroke_width=max(2, int(r*.05)), stroke_fill=ln, anchor='mm')
# ---------- roupa ----------
def colete(cor_el, sujo=None):
    def f(d, X, B, Y, c):
        es, ln, cl = E.mul(c, .68), E.mul(c, .38), E.mul(c, 1.22)
        for F in (X, B): [E.vinco(d, F, Y, l, v, .05, es, 24) for l in (-1, 1) for v in (.26, .54)]; E.mancha(d, [(F(.55), Y(.90)), (F(.97), Y(.95)), (F(.97), Y(.12)), (F(.72), Y(.12))], es)
        d.polygon([(X(-.42), Y(1)), (X(.42), Y(1)), (X(0), Y(.42))], fill=CREME); g_ = [(X(-.085), Y(.93)), (X(.085), Y(.93)), (X(.13), Y(.56)), (X(0), Y(.45)), (X(-.13), Y(.56))]; d.polygon(g_, fill=cor_el); d.line(g_+g_[:1], fill=E.mul(cor_el, .42), width=9, joint='curve'); [d.polygon([(X(l*.02), Y(.93)), (X(l*.10), Y(1)), (X(l*.44), Y(1)), (X(l*.24), Y(.80))], fill='#fffaf0', outline=ln) for l in (-1, 1)]
        for l in (-1, 1): d.line((X(l*.45), Y(1), X(0), Y(.40)), fill=MOST, width=30); d.line((X(l*.49), Y(1), X(0), Y(.355)), fill=ln, width=9)
        [(d.rectangle((min(F(-1), F(1)), Y(.10), max(F(-1), F(1)), Y(.04)), fill=MOST), d.line((F(-1), Y(.10), F(1), Y(.10)), fill=ln, width=8)) for F in (X, B)]
        logo(d, X(.50), Y(.62), 104); logo(d, B(0), Y(.64), 215, nome=True)
        sujo and sujo(d, X, Y)
    return f
def manga_camisa(dobra=.60, pele='#c98a5c'):
    def f(d, X, B, Y, c): es, ln = E.mul(c, .80), E.mul(c, .46); [E.vinco(d, F, Y, l, v, e, es) for F in (X, B) for l, v, e in ((-1, .40, .03), (1, .30, -.025), (-1, .14, .02))]; d.rectangle((0, Y(1), 900, Y(dobra)), fill=pele); d.rectangle((0, Y(dobra+.02), 900, Y(dobra-.08)), fill='#fffaf0'); [d.line((0, Y(v), 900, Y(v)), fill=ln, width=9) for v in (dobra+.02, dobra-.08)]
    return f
def calca_escola():
    def f(d, X, B, Y, c): es = E.mul(c, .70); [d.line((F(0), 0, F(0), 1800), fill=es, width=10) for F in (X, B)]; [E.vinco(d, F, Y, l, v, e, es) for F in (X, B) for l, v, e in ((-1, .46, .024), (1, .47, .02), (-1, .86, .02))]
    return f
def aluno(nome, pele, cabelo, risco, iris, el, pent, bota, sobr, dobra=.60, sujo=None, **r):
    return troca_rosto(E.Morador(nome, pele=pele, sombra='#d0c4c8', cabelo=cabelo, risco=risco, iris=iris, cab=dict(semente=3, alto=(0, 0), ondas=(8, .03), franja=.42, bico=0), penteado=pent, rosto_=dict(), extra=None, cinto='#4a3226', bota=bota, biqueira='#f4ead2', cano=.085, kit=[], roupa=dict(tronco=VERDE, manga=CREME, calca='#4a4660', punho=el, punho_liso=1, detalhe=CREME), arte=dict(tronco=colete(el, sujo), manga=manga_camisa(dobra, pele), calca=calca_escola())), sobrancelha=sobr, iris_=iris, **r)
def ravi(): return aluno('ravi', '#d79a6c', '#4a2c22', '#8a5a40', '#6a4426', '#b9b4ac', redemoinho, '#3f7fc0', '#33201a', rubor=.30, sono=.0)
def maya(): return aluno('maya', '#a9643c', '#2a1620', '#c8442c', '#c8641e', '#f0602a', rabo_chama, '#d8432e', '#20101a', .72, rubor=.20, sono=.25, cilio=1)
def gael(): return aluno('gael', '#f0c49c', '#dcb263', '#a87c34', '#6a8a5a', '#e2bc62', duna, '#a07a4a', '#a37a38', .56, rubor=.40, sono=.50)
