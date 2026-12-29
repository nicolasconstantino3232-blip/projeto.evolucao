"""ELENCO DE LIXO LENDÁRIO (originais): nina() faxineira de masmorra, valente() herói dourado, terno() homem da Masmorras S.A."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'blender'))
from roupas_doca9 import *; import roupas_doca9 as RO; from modelo2 import _dir, fluxo, vinco, mancha, linha, mul, pesponto
def oval(d, x, y, a, b, **k): d.ellipse((x-a, y-b, x+a, y+b), **k)
# ---------- cabelos ----------
def abacaxi(semente=4):
    """NINA: tudo puxado para o alto e um monte de cachos explodindo em cima do lenço; dois cachos soltos no rosto"""
    g = np.random.default_rng(semente); T = []; k = _dir(180, 74)
    for i in range(30): az = -180+360*i/30; el = 40-(62 if abs(az) > 60 else 26)*abs(az)/180+(6 if abs(az) < 50 else 0); a = _dir(az, el); T.append(([a.lerp(k, u).normalized()*R*(1.03+.09*math.sin(math.pi*u)) for u in np.linspace(0, .97, 7)], .034, .015, i % 3, 0.))
    c = k*R*1.02
    for i in range(46): # bola de cachos
        a = i*2.39996; e = 1-(i+.5)/46*1.22; r = math.sqrt(max(0, 1-e*e)); d = V((math.cos(a)*r, math.sin(a)*r*.92, e)).normalized(); t = d.cross(V((0, 0, 1))).normalized()*(1 if i % 2 else -1); L = g.uniform(.85, 1.15)
        T.append(([c+d*R*.10, c+d*R*.46*L+t*R*.02, c+d*R*.74*L+t*R*.16, c+d*R*.84*L+t*R*.36-V((0, 0, R*.04)), c+d*R*.74*L+t*R*.48-V((0, 0, R*.12))], .036*g.uniform(.9, 1.15), .026, int(g.integers(3)), .55))
    for l, da in ((-1, -10), (1, 12)): T += [(fluxo(l*46, 42, da, -58, 1.10, .20, 1.16, l*6, 8), .022, .015, 1, .7), (fluxo(l*60, 36, da*.5, -44, 1.08, .14, 1.14, l*-5, 7), .018, .012, 2, .7)]
    T += [(fluxo(10, 50, -26, -30, 1.10, .20, 1.17, 6, 7), .026, .016, 2, .5), (fluxo(-12, 50, -14, -24, 1.10, .18, 1.14, -5, 7), .022, .014, 0, .5)]
    return T
def juba(semente=6):
    """VALENTE: topete em pontas que sobem e viram para o lado, laterais varridas para trás"""
    g = np.random.default_rng(semente); T = []; k = _dir(180, 34)
    for i in range(22): az = -180+360*i/22; el = 46-(68 if abs(az) > 64 else 20)*abs(az)/180; a = _dir(az, el); T.append(([a.lerp(k, u).normalized()*R*(1.03+.10*math.sin(math.pi*u)) for u in np.linspace(0, .94, 7)], .038, .016, i % 3, 0.))
    for j, (el, n, L, ab) in enumerate(((50, 7, .50, 52), (62, 7, .60, 62), (75, 6, .58, 80), (88, 5, .50, 150))):
        for i in range(n): # cada ponta nasce grossa e afina virada para a direita
            a = -ab+2*ab*(i+.5)/n+g.uniform(-4, 4); d = _dir(a, el); v = (d*.62+V((.34, -.20+.16*j, .72))).normalized(); q = L*g.uniform(.86, 1.16)*(1.12 if abs(a) < 30 else .92); T.append(([d*R*1.00, d*R*1.05+v*R*q*.34, d*R*1.05+v*R*q*.70+V((R*.05, 0, 0)), d*R*1.05+v*R*q*.98+V((R*.17, -R*.03, -R*.02)), d*R*1.05+v*R*q*1.08+V((R*.30, -R*.05, -R*.08))], .046, .030, (i+j) % 3, .3))
    for l in (-1, 1):
        for j in range(6): T.append((fluxo(l*(72+j*14), 36-j*3, l*24, 0, 1.05, .14, 1.30+.05*g.random(), l*4), .034, .018, j % 3, .3))
        T.append((fluxo(l*68, 28, l*5, -36, 1.05, .07, 1.05, l*3), .024, .013, 1, .15))
    return T
def gomalina(semente=2):
    """HOMEM DE TERNO: risca do lado, mechas lisas penteadas de través, nuca curta"""
    T = []
    for i, el in enumerate((46, 53, 60, 67, 74, 81)): T.append((fluxo(-30+i*2, el, 118-i*4, -16+i*2, 1.045, .10+.012*i, 1.055, 0, 9), .029, .014, (i % 2)*1, 0.))
    for i, el in enumerate((84, 78, 70, 62)): T.append((fluxo(-24+i*4, el, 150+i*6, -44+i*6, 1.05, .11, 1.05, 0, 9), .032, .014, i % 2, 0.))
    for i, el in enumerate((44, 52, 60, 68, 76)): T.append((fluxo(-34, el, -96, -20+i*2, 1.04, .07, 1.05, 0, 8), .028, .012, i % 2, 0.))
    for l in (-1, 1):
        for j in range(3): T.append((fluxo(l*68, 34-j*10, l*92, -18+j*4, 1.035, .045, 1.04, 0, 8), .026, .010, j % 2, 0.))
        T.append((fluxo(l*70, 30, l*2, -30, 1.04, .03, 1.02, 0), .018, .009, 0, 0.))
    for j in range(12): T.append((fluxo(120+j*11, 34, 0, -46, 1.045, .06, 1.03, 0), .034, .012, j % 2, 0.))
    return T
# ---------- pintura ----------
def faxina(av='#ffc928', pano='#e2483a'):
    """uniforme azul de limpeza, avental amarelo de borracha, bolso com pano xadrez, crachá torto; LIMPEZA nas costas"""
    def f(d, X, B, Y, c):
        es, ln = mul(c, .66), mul(c, .40); riscos(d, 1400, 1400, mul(c, .90), 50); riscos(d, 1400, 1400, mul(c, 1.14), 34, 8)
        for l in (-1, 1): vinco(d, X, Y, l, .70, -.06, es, 26); vinco(d, B, Y, l, .30, -.06, es, 28); vinco(d, B, Y, l, .66, -.05, es, 24)
        for l in (-1, 1): d.polygon([(X(l*.03), Y(.84)), (X(l*.30), Y(1)), (X(l*.60), Y(1)), (X(l*.48), Y(.84)), (X(l*.20), Y(.76))], fill='#f6efe0', outline=ln)
        P = [(X(-.46), Y(.74)), (X(.46), Y(.74)), (X(.72), Y(.44)), (X(.80), Y(0)), (X(-.80), Y(0)), (X(-.72), Y(.44))]; d.polygon([(a+12, b+9) for a, b in P], fill=ln); d.polygon(P, fill=av); mancha(d, [(X(.30), Y(.72)), (X(.44), Y(.72)), (X(.68), Y(.42)), (X(.76), Y(.02)), (X(.52), Y(.02)), (X(.48), Y(.42))], mul(av, .82)); mancha(d, [(X(-.40), Y(.70)), (X(-.30), Y(.70)), (X(-.52), Y(.40)), (X(-.62), Y(.40))], mul(av, 1.25)); d.line(P+P[:1], fill=mul(av, .42), width=11, joint='curve'); pesponto(d, [(X(a*.92), Y(.36+(v-.36)*.93)) for a, v in ((-.80, .01), (-.72, .44), (-.46, .74), (.46, .74), (.72, .44), (.80, .01))], '#fff3c4', 7, 20)
        [d.polygon([(X(l*.46), Y(.74)), (X(l*.30), Y(.74)), (X(l*.44), Y(1)), (X(l*.62), Y(1))], fill=mul(av, .86), outline=mul(av, .42)) for l in (-1, 1)]; [oval(d, X(l*.38), Y(.72), 24, 24, fill='#e8ecf2', outline='#3a2418', width=7) for l in (-1, 1)]
        d.rounded_rectangle((X(-.48), Y(.36), X(.48), Y(.08)), 26, fill=mul(av, .90), outline=mul(av, .42), width=9)
        Q = [(X(-.40), Y(.38)), (X(-.02), Y(.38)), (X(.02), Y(.20)), (X(-.12), Y(.13)), (X(-.24), Y(.19)), (X(-.38), Y(.14))]; d.polygon(Q, fill=pano); [d.line((X(-.40+.10*i), Y(.38), X(-.38+.10*i), Y(.16)), fill='#ffd9c8', width=10) for i in range(1, 4)]; [d.line((X(-.40), Y(v), X(.01), Y(v)), fill='#ffd9c8', width=10) for v in (.33, .26)]; d.line(Q+Q[:1], fill=mul(pano, .4), width=8, joint='curve')
        d.rounded_rectangle((X(.06), Y(.66), X(.36), Y(.50)), 10, fill='#fbf6ea', outline=ln, width=8); d.text((X(.21), Y(.60)), 'NINA', font=fonte_(31), fill='#c0392b', anchor='mm'); d.line((X(.10), Y(.535), X(.32), Y(.535)), fill='#8a93a8', width=9)
        graxa(d, X(.44), Y(.24), 58, mul(av, .60)); graxa(d, X(-.52), Y(.30), 38, mul(av, .66), 8)
        [d.polygon([(B(l*.62), Y(1)), (B(l*.42), Y(1)), (B(-l*.82), Y(.22)), (B(-l*.62), Y(.22))], fill=av, outline=mul(av, .42)) for l in (-1, 1)]; d.rectangle((min(B(-1), B(1)), Y(.24), max(B(-1), B(1)), Y(.14)), fill=mul(av, .88)); estencil(d, B(0), Y(.80), 'LIMPEZA', 112, '#f6efe0', .12)
    return f
def fonte_(t):
    from cenarios import fonte
    return fonte(t)
def manga_luva(lu='#ffd23a'):
    """manga dobrada no cotovelo e luva de borracha até o meio do antebraço"""
    def f(d, X, B, Y, c):
        es, ln = mul(c, .66), mul(c, .40); riscos(d, 900, 1800, mul(c, .88), 44); [vinco(d, F, Y, l, v, e, es) for F in (X, B) for l, v, e in ((-1, .36, .030), (1, .30, -.025), (-1, .12, .02))]
        d.rectangle((0, Y(.52), 900, Y(.43)), fill=mul(c, 1.22)); [d.line((0, Y(v), 900, Y(v)), fill=ln, width=9) for v in (.43, .475, .52)]
        d.rectangle((0, Y(.62), 900, Y(.52)), fill='#c07c50'); d.rectangle((0, Y(.555), 900, Y(.52)), fill='#8a5236')
        d.rectangle((0, Y(1), 900, Y(.62)), fill=lu); d.rectangle((0, Y(.665), 900, Y(.615)), fill=mul(lu, 1.22)); [d.line((0, Y(v), 900, Y(v)), fill=mul(lu, .46), width=10) for v in (.617, .667)]; [d.line((x, Y(.70), x+20, Y(.96)), fill=mul(lu, .80), width=16) for x in range(60, 900, 150)]; [vinco(d, F, Y, 1, .82, .03, mul(lu, .72)) for F in (X, B)]
    return f
def couraca(ou='#f2b62a', gema='#e0304a'):
    """armadura de vitrine: peito dourado com músculo desenhado, gema vermelha, brilho em faixa"""
    def f(d, X, B, Y, c):
        ln, es, cl = mul(ou, .36), mul(ou, .70), mul(ou, 1.35); d.rectangle((0, 0, 1400, 1400), fill=ou)
        for F in (X, B):
            for l in (-1, 1):
                P = [(F(l*.03), Y(.86)), (F(l*.62), Y(.90)), (F(l*.86), Y(.70)), (F(l*.62), Y(.52)), (F(l*.03), Y(.50))]; d.polygon(P, fill=mul(ou, 1.10)); mancha(d, [(F(l*.03), Y(.60)), (F(l*.60), Y(.62)), (F(l*.80), Y(.70)), (F(l*.62), Y(.52)), (F(l*.03), Y(.50))], es); mancha(d, [(F(l*.16), Y(.85)), (F(l*.44), Y(.87)), (F(l*.30), Y(.70)), (F(l*.12), Y(.72))], cl); d.line(P+P[:1], fill=ln, width=12, joint='curve')
                for i in range(3): v = .45-.14*i; d.rounded_rectangle((min(F(l*.04), F(l*.42)), Y(v), max(F(l*.04), F(l*.42)), Y(v-.115)), 22, fill=mul(ou, 1.02), outline=ln, width=10); d.line((F(l*.10), Y(v-.028), F(l*.32), Y(v-.028)), fill=cl, width=12); d.line((F(l*.10), Y(v-.095), F(l*.36), Y(v-.095)), fill=es, width=12)
                vinco(d, F, Y, l, .30, .05, es, 40)
        for F in (X, B): d.polygon([(F(-1), Y(1)), (F(1), Y(1)), (F(1), Y(.93)), (F(0), Y(.88)), (F(-1), Y(.93))], fill='#c0283c'); d.line([(F(-1), Y(.93)), (F(0), Y(.88)), (F(1), Y(.93))], fill=ln, width=11)
        oval(d, X(0), Y(.70), 92, 92, fill=mul(ou, .62), outline=ln, width=11); oval(d, X(0), Y(.70), 66, 66, fill=gema); oval(d, X(-.05), Y(.725), 24, 20, fill='#ffd0d0'); d.arc((X(0)-52, Y(.70)-52, X(0)+52, Y(.70)+52), 20, 110, fill='#ff8a7a', width=12)
    return f
def manga_ouro(ou='#f2b62a', pano='#c0283c'):
    def f(d, X, B, Y, c):
        ln = mul(ou, .36); d.rectangle((0, 0, 900, 1800), fill=pano); [vinco(d, F, Y, l, v, e, mul(pano, .66)) for F in (X, B) for l, v, e in ((-1, .34, .03), (1, .26, -.025))]
        for a, b in ((.40, .56), (.60, .98)): d.rectangle((0, Y(b), 900, Y(a)), fill=ou); d.rectangle((0, Y(b), 900, Y(b-.03)), fill=mul(ou, .72)); [d.line((0, Y(v), 900, Y(v)), fill=ln, width=11) for v in (a, b)]; [d.rectangle((F(-.35), Y(b-.05), F(-.12), Y(a+.03)) if F(-.35) < F(-.12) else (F(-.12), Y(b-.05), F(-.35), Y(a+.03)), fill=mul(ou, 1.36)) for F in (X, B)]
    return f
def calca_ouro(ou='#f2b62a'):
    def f(d, X, B, Y, c):
        es, ln = mul(c, .74), mul(ou, .36); [vinco(d, F, Y, l, v, e, es) for F in (X, B) for l, v, e in ((-1, .30, .03), (1, .34, .02), (-1, .10, .05), (1, .12, .04))]
        for a, b in ((.10, .26), (.54, .96)): d.rectangle((0, Y(b), 900, Y(a)), fill=ou); d.rectangle((0, Y(b), 900, Y(b-.03)), fill=mul(ou, .72)); [d.line((0, Y(v), 900, Y(v)), fill=ln, width=11) for v in (a, b)]; [d.rectangle((min(F(-.3), F(-.1)), Y(b-.05), max(F(-.3), F(-.1)), Y(a+.03)), fill=mul(ou, 1.36)) for F in (X, B)]
    return f
def paleto(gravata='#c4263a'):
    """terno risca de giz, camisa branca, gravata vermelha com portal da empresa, lenço no bolso"""
    def f(d, X, B, Y, c):
        es, ln, cl = mul(c, .62), mul(c, .34), mul(c, 1.35); [d.line((x, 0, x, 1400), fill=mul(c, 1.22), width=5) for x in range(12, 1400, 46)]
        for l in (-1, 1): vinco(d, X, Y, l, .30, .05, es, 26); vinco(d, B, Y, l, .30, -.05, es, 26); vinco(d, B, Y, l, .64, -.05, es, 24)
        d.polygon([(X(-.40), Y(1)), (X(.40), Y(1)), (X(.10), Y(.34)), (X(-.04), Y(.34))], fill='#f8f5ee'); d.polygon([(X(-.07), Y(.95)), (X(.07), Y(.95)), (X(.055), Y(.88)), (X(.10), Y(.46)), (X(0), Y(.36)), (X(-.10), Y(.46)), (X(-.055), Y(.88))], fill=gravata); d.line([(X(-.055), Y(.88)), (X(.055), Y(.88))], fill=mul(gravata, .5), width=9); mancha(d, [(X(.02), Y(.86)), (X(.05), Y(.86)), (X(.09), Y(.48)), (X(.02), Y(.40))], mul(gravata, .70)); d.arc((X(-.05), Y(.66), X(.05), Y(.56)), 180, 360, fill='#ffd9a0', width=9); [d.line((X(q), Y(.61), X(q), Y(.565)), fill='#ffd9a0', width=9) for q in (-.045, .045)]
        [d.polygon([(X(l*.02), Y(.96)), (X(l*.10), Y(1)), (X(l*.34), Y(1)), (X(l*.18), Y(.84))], fill='#ffffff', outline='#8d93a8') for l in (-1, 1)]
        for l in (-1, 1): P = [(X(l*.36), Y(1)), (X(l*.62), Y(.98)), (X(l*.56), Y(.78)), (X(l*.68), Y(.74)), (X(l*.04), Y(.32))]; d.polygon(P, fill=mul(c, .84)); d.line(P+P[:1], fill=ln, width=10, joint='curve')
        d.line((X(.02), Y(.33), X(.02), Y(0)), fill=ln, width=10); [oval(d, X(.10), Y(v), 17, 17, fill='#d9b25a', outline=ln, width=6) for v in (.26, .12)]; d.polygon([(X(.40), Y(.66)), (X(.62), Y(.68)), (X(.56), Y(.74)), (X(.50), Y(.69)), (X(.45), Y(.745))], fill='#f8f5ee'); d.line((X(.38), Y(.66), X(.66), Y(.68)), fill=ln, width=10); [d.line((X(l*.50), Y(.20), X(l*.86), Y(.18)), fill=ln, width=10) for l in (-1, 1)]; d.line((B(0), Y(.94), B(0), Y(0)), fill=ln, width=9)
    return f
def manga_terno():
    def f(d, X, B, Y, c): es, ln = mul(c, .62), mul(c, .34); [d.line((x, 0, x, 1800), fill=mul(c, 1.22), width=5) for x in range(12, 900, 46)]; [vinco(d, F, Y, l, v, e, es) for F in (X, B) for l, v, e in ((-1, .46, .03), (1, .42, -.025), (-1, .14, .02))]; d.rectangle((0, Y(1), 900, Y(.955)), fill='#f8f5ee'); d.line((0, Y(.955), 900, Y(.955)), fill=ln, width=10); [oval(d, X(.75), Y(v), 14, 14, fill='#d9b25a', outline=ln, width=5) for v in (.92, .885)]
    return f
def calca_terno():
    def f(d, X, B, Y, c): es = mul(c, .62); [d.line((x, 0, x, 1800), fill=mul(c, 1.22), width=5) for x in range(12, 900, 46)]; [d.line((F(0), 0, F(0), 1800), fill=es, width=12) for F in (X, B)]; [vinco(d, F, Y, l, v, e, es) for F in (X, B) for l, v, e in ((-1, .46, .024), (1, .47, .02), (-1, .86, .02))]
    return f
# ---------- peças ----------
def capa(cor='#c0283c', forro='#7c1830', comp=1.05):
    """capa de herói: sai dos ombros, abre e atrasa com o vento (pano)"""
    def cria(s):
        f = lambda d, w, h: (riscos(d, w, h, mul(cor, .84), 40), [d.line((x, 0, x+w*.02, h), fill=mul(cor, .62), width=14) for x in np.arange(w*.06, w, w*.125)], d.rectangle((0, h*.90, w, h*.94), fill='#f2b62a')); a = s.peca('capa', cor, 26, 40, 5., f=f, tam=(1024, 1024), esp=.006); b = [s.peca('capb%d' % l, '#f2b62a', 5, 18, 2.) for l in (0, 1)]
        def m(p, G):
            v = G['pn']; w = [(.150, .012), (.215, .016), (.275, .020), (.330, .024), (.375, .022)]; P = []
            for i in range(5): u = i/4; P.append(s.L(0, .098+.050*u, .452)+V((0, 0, -comp*u))+(s.Q@V((0, .10*u, 0)))+v*(4.2*u**1.5)+V((0, 0, .9*v.length*u*u)))
            a.mover(P, w, s.Q@V((1, 0, 0)).cross(V((0, 0, 1))), .97); [b[i].mover([s.L(l*.118, -.062, .420), s.L(l*.120, -.080, .420)], [(.032, .032), (.026, .026)], s.Q@V((0, 0, 1)), .92) for i, l in enumerate((-1, 1))]
        return m
    return cria
def oculos_escuros():
    """dois vidros largos e pretos, haste fina"""
    def cria(s):
        C = s.cb
        for l in (-1, 1):
            b = _dir(l*20.5, -4)*R*1.050; d = _dir(l*13, -4); q = d.cross(V((0, 0, 1))).normalized(); s.peca('osv%d' % l, '#12121c', 6, 30, 3.0, pai=C, esp=.0030).mover([b-d*.004, b+d*.010, b+d*.013], [(.0440, .0340), (.0440, .0340), (.0415, .0315)], (0, 0, 1), .97); h = b+d*.0150; s.peca('osh%d' % l, '#dfe8ff', 6, 8, 2., pai=C, tr=False).mover([h-q*.020+V((0, 0, .004)), h-q*.010+V((0, 0, .015)), h+q*.002+V((0, 0, .018))], [(.0010, .0012), (.0034, .0016), (.0010, .0012)], d, .9)
            s.peca('ost%d' % l, '#12121c', 14, 8, 2.6, pai=C, esp=.0022).mover([_dir(l*a, -3)*R*1.06 for a in (38, 56, 74, 92)], [(.0032, .0052)]*2, (0, 0, 1), 1)
        s.peca('osn', '#12121c', 10, 8, 2.4, pai=C, esp=.0022).mover([_dir(-6, -2)*R*1.075, _dir(0, 1)*R*1.085, _dir(6, -2)*R*1.075], [(.0040, .0048)]*2, (0, 0, 1), 1); return lambda p, G: None
    return cria
def bobes(cor='#e2483a'):
    """lenço amarrado: faixa na testa e nó com duas pontas em cima"""
    def cria(s):
        C = s.cb; f = lambda d, w, h: [oval(d, x, y, 17, 17, fill='#fff1d8') for i, x in enumerate(np.arange(34, w, 78)) for y in np.arange(30+39*(i % 2), h, 78)]; s.peca('lca', cor, 40, 14, 3., f=f, tam=(256, 1024), pai=C).mover([_dir(a, mix(-10, 45, (.5+.5*math.cos(math.radians(a)))))*R*1.150 for a in np.linspace(-180, 180, 33)], [(.010, .036)]*2, (0, .35, 1), 1); s.peca('lcno', cor, 6, 14, 2.4, pai=C).mover([_dir(13, 47)*R*1.17, _dir(21, 48)*R*1.17], [(.022, .018)]*2, (0, 0, 1), .8)
        for k, (a, e, da) in enumerate(((17, 52, -18), (19, 50, 20))): s.peca('lcp%d' % k, cor, 12, 14, 2.6, pai=C).mover([_dir(a, e)*R*1.19, _dir(a+da*.6, e+9)*R*1.36, _dir(a+da*1.2, e+13)*R*1.52], [(.012, .008), (.026, .010), (.008, .004)], (0, -1, .3), .8)
        return lambda p, G: None
    return cria
class Enluvada(Morador):
    """luva inteira: os dedos também são de borracha"""
    def _dedos(s): p, s.pele = s.pele, s.rp['luva']; super()._dedos(); s.pele = p
def nina(): return Enluvada('nina', pele='#c27d52', sombra='#cfc4c4', cabelo='#b8451c', risco='#7a3a20', iris='#1f9a86', cab=dict(semente=4, alto=(.02, 0), ondas=(8, .05), franja=.50, bico=0), penteado=abacaxi, rosto_=dict(cilios=1, sardas=True, labio='#a8503e'), extra=None, graxa=[(-.44, -.20, .12)], cinto='#2b2731', bota='#e2483a', biqueira='#f6efe0', cano=.205, kit=[bobes(), cinto_ferramentas('#5a4632', ('bolsaE',))], roupa=dict(tronco='#3f74c4', manga='#3f74c4', calca='#3f74c4', punho='#ffd23a', punho_liso=1, luva='#ffd23a', detalhe='#f6efe0'), arte=dict(tronco=faxina(), manga=manga_luva(), calca=calca_carga(None, '#f6efe0', remenda='#ffc928')))
def valente(): return Morador('valente', pele='#edb98e', sombra='#d6ccc6', cabelo='#e8a41c', risco='#a8701c', iris='#2f7ad0', cab=dict(semente=6, alto=(.05, 0), ondas=(8, .04), franja=.46, bico=0), penteado=juba, rosto_=dict(), extra=None, cinto='#c0283c', bota='#e0a424', biqueira='#fff0b0', cano=.170, kit=[ombreira('E', '#f2b62a', 3, None, .040, False, 1.12), ombreira('D', '#f2b62a', 3, None, .040, False, 1.12), joelheira('#f2b62a', 'ED', None), capa()], roupa=dict(tronco='#f2b62a', manga='#c0283c', calca='#f4ead8', punho='#f2b62a', punho_liso=1, luva='#c0283c', detalhe='#fff0b0'), arte=dict(tronco=couraca(), manga=manga_ouro(), calca=calca_ouro()))
def terno(): return Morador('terno', pele='#d8a27c', sombra='#cbbfc4', cabelo='#3a3c4c', risco='#6a6e84', iris='#5a5a6a', cab=dict(semente=2, alto=(-.02, 0), ondas=(6, .02), franja=.44, bico=0), penteado=gomalina, rosto_=dict(), extra=None, cinto='#14141c', bota='#17161f', biqueira='#2c2a38', cano=.090, kit=[oculos_escuros()], roupa=dict(tronco='#2a3358', manga='#2a3358', calca='#2a3358', punho='#f8f5ee', punho_liso=1, detalhe='#2a2a38'), arte=dict(tronco=paleto(), manga=manga_terno(), calca=calca_terno()))
