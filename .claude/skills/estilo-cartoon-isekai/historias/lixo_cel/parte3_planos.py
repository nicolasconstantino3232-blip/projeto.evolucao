"""PLANOS DA PARTE 3: o sopro de gordura, o guarda em cima do muro, a água que não podia, a bola de fogo, a ideia, a arrancada e o balde na boca. Falas em dublagem.PARTE3. As duas explicações (óleo e tampa) são oleo2d.py."""
from parte2_planos import *; import pescoco as PE; from luta_cel import PATA_E, PATA_D, PE_E, PE_D, neutro, mistura_cor
RODA3 = (0, -1.2, 8.6); FOGO_CH = V((-2.40, -3.05, 0)); MURO = V((-3.15, PY-.44, 1.80))   # poça de gordura em chamas perto do muro; pé do guarda na escada
def corpo_bicho(s, PO, BOCA, asas=(), rabo=(), olhos=(), patas=None, giro=-2., fim=None):
    """dragão guiado pela boca: BOCA = [(quadro, boca xyz, (giro, sobe), queixo, corpo para a frente, peito, chegada)]. patas = lista (f, x, y, z, rx, rz, m) da pata direita"""
    D = s.D = dragao_cel.Dragao(); D.luz(); PO = V(PO); B = s.BI = FolhaBicho(D, pos=tuple(PO), giro=giro, parado=40., fixo=FIXO); P = PE.Pescoco(D, tuple(PO), giro, 7.5, FIXO); base = neutro(); pior = 0
    for f, p, r, q, dy, c1, m in [(*b, 'c')[:7] for b in BOCA]:
        dy, dz = dy if hasattr(dy, '__len__') else (dy, 0.); po = PO+V((0, dy, dz)); a, e, g = P.alvo(p, r, base*.35+neutro()*.65, extra=dict(c1=(c1, 0, 0)), pos=tuple(po)); base = a; pior = max(pior, e); [B.col(k, (f, (a[2*i], 0, a[2*i+1]), m)) for i, k in enumerate(PE.OSS)]; B.col('pos', (f, tuple(po), m)); B.col('c1', (f, (c1, 0, 0), m)); B.col('queixo', (f, (q, 0, 0), m))
    print('pescoço: pior erro', round(pior, 3), flush=True); B.col('olhos', *(olhos or [(0, 1.)]))
    for l, k in (('E', 1), ('D', -1)): B.col('asa'+l, *[(f, (a, k*b, 0), m) for f, a, b, m in [(*q, 'c')[:4] for q in (asas or [(0, 4, 4)])]])
    for k, v in RABO.items(): B.col(k, (0, v))
    rabo and B.col('r0', *rabo); B.assa((fim or s.n)+4); D.esc = G7['esc']; B.planta([PATA_E, PATA_D, PE_E, PE_D]); s.fq = 0.
    if patas:
        s.pt = Coluna([(p[0], p[1:6], p[6] if len(p) > 6 else 'c') for p in patas]); velho = B.crava
        def crava(d, M, W):
            q = s.pt.em(s.fq); o, c, p, cot, G_ = B.guarda[1]
            if np.abs(q).max() > 1e-4: h = G_[p].translation; X = Matrix.Translation(h+V(q[:3]))@(Matrix.Rotation(q[4]*G, 4, 'Z')@Matrix.Rotation(q[3]*G, 4, 'X'))@Matrix.Translation(-h); g = B.guarda[1]; B.guarda[1] = (o, c, p, cot+V((-.35, .3, .5))*min(1, q[2]), {n: X@m for n, m in G_.items()}); velho(d, M, W); B.guarda[1] = g
            else: velho(d, M, W)
        B.crava = crava
    return B
def luz_de_fogo(s, k): s.D and s.D.luz(fogo=.45*k, cor=mistura_cor('#ece4f2', '#ffd0a0', .5*k)); luz_gente(mistura_cor('#e6def0', '#ffb070', .70*k))
def olha_para(P, Q): d = V(Q)-V(P); return math.degrees(math.atan2(d.x, -d.y))
class Espuma3:
    """monte de espuma: bolas brancas com sombra lilás. poe(M, k) k = tamanho 0..1.2"""
    def __init__(s, r=.13, n=16, semente=2):
        g = np.random.default_rng(semente); s.raiz = raiz('espuma'); L = []
        for i in range(n): a = i*2.399; q = r*math.sqrt(i/n); L.append(((math.cos(a)*q, math.sin(a)*q, (r*r-q*q)**.5*.9*g.uniform(.6, 1.15)), g.uniform(.040, .064)*r/.13))
        s.o = esferas([(V(p), q) for p, q in L], r*.10, 4, 'espuma', tinta2('espuma_cel', '#ffffff', '#c3b4ea')); s.o.parent = s.raiz; tracar(s.o, TR(), .0055)
    def poe(s, M, k=1.): some(s.o, k < .03); s.raiz.matrix_world = M@Matrix.Scale(max(.03, k), 4)
# ---------------------------------------------------------------- 1. o sopro: 0 a 5,1 s · "Dragão não cospe fogo. Cospe gordura pegando fogo."
class PlanoSopro(Plano):
    """ele puxa o ar, ela percebe tarde; a labareda passa em câmera lenta por cima dela, pingando gordura acesa. ela, agachada, olha para o pingo que queima no chão"""
    n = 154; T0 = 0.; roda = RODA3; cor_brasa = '#ff7a22'; brasa = tuple(range(36, 154)); SOPRA = 38; ACABA = 136; PINGO = 92
    def monta(s):
        a, z = s.SOPRA, s.ACABA; fi = s.n+4
        corpo_bicho(s, (POSB[0]-.2, 8.6, POSB[2]), [(0, (.55, 4.4, 3.0), (-6, -14), 8, 0, 0, 'c'), (16, (.55, 4.9, 3.35), (-6, 6), 14, .2, -8, 's'), (a-6, (.55, 5.1, 3.5), (-6, 10), 18, .25, -12, 's'), (a+4, (.50, 3.7, 2.62), (-8, -10), 52, -.35, 5, 'a'), (a+50, (.48, 3.6, 2.55), (-9, -11), 54, -.42, 5), (z, (.46, 3.6, 2.5), (-9, -12), 50, -.42, 5), (z+12, (.46, 3.9, 2.4), (-8, -16), 10, -.25, 0, 's'), (fi, (.46, 3.9, 2.4), (-8, -16), 10, -.25, 0)], asas=[(0, 0, 0, 'c'), (26, -12, -14, 's'), (a+4, 18, 18, 'a'), (z, 22, 20, 'c'), (fi, 10, 10, 's')])
        NI = s.NI = nina(); luz_gente(); P = s.P = V((.22, -.55, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=8.); h.pes('E', ((P.x-.13, P.y), -14)); h.pes('D', ((P.x+.14, P.y+.03), 18)); e = a-8
        h.col('quad', (0, (0, 0, -.02)), (20, (0, 0, -.03)), (e, (0, 0, -.015), 's'), (e+9, (0, .10, -.40), 'd'), (e+20, (0, .09, -.37), 's'), (s.PINGO-8, (0, .09, -.38)), (s.PINGO+12, (-.02, .09, -.35), 's'), (fi, (-.02, .09, -.34)))
        h.col('tronco', (0, (4, 0, 14)), (18, (4, 0, 18)), (e, (0, 0, 10), 's'), (e+9, (46, 0, 0), 'd'), (e+22, (40, 0, 0), 's'), (s.PINGO-6, (40, 0, 0)), (s.PINGO+12, (28, -6, -8), 's'), (fi, (26, -7, -9)))
        h.col('cab', (0, (-10, 4, 62)), (16, (-16, 4, 66), 's'), (e-2, (-8, 0, 30), 's'), (e+9, (10, 0, 0), 'd'), (e+24, (2, 0, 0), 's'), (74, (-26, -4, 6), 's'), (s.PINGO, (-24, -4, 4)), (s.PINGO+13, (4, 5, -44), 's'), (z, (6, 5, -46)), (fi, (0, 3, -30), 's'))
        for l, c in ((0, 'E'), (1, 'D')): h.col('br'+c, (0, (10, 14, 0, 24)), (e-1+l, (20, 30, 0, 50), 's'), (e+9+l, (164, 40, 30, 112), 'd'), (e+22, (158, 42, 30, 110), 's'), (s.PINGO-2, (158, 42, 30, 110)), (s.PINGO+14, (118, 46, 30, 122) if c == 'E' else (70, 30, 10, 108), 's'), (fi, (114, 46, 30, 120) if c == 'E' else (66, 30, 10, 106))); h.col('de'+c, (0, 'solta'), (e+6, 'solta'), (e+12, .55), (fi, .55))
        h.col('vento', (0, (0, 0, 0)), (a, (0, 0, 0)), (a+6, (0, -.17, .04), 'd'), (z-4, (0, -.15, .04)), (z+10, (0, -.03, 0), 's'), (fi, (0, 0, 0)))
        h.rosto((-99, dict(boca='traco', sono=.3, px=.4)), (18, dict(boca='o', sono=0., sobry=.4)), (e, dict(boca='grito', sono=0., sobry=.5, olho=1.15)), (e+24, dict(boca='traco', sono=.1, sobry=.3)), (72, dict(boca='traco', sono=.15, sobry=.4, py=.4)), (s.PINGO+8, dict(boca='torta', sono=.45, sobry=(-.2, .5), px=-.5, py=-.4)), (z+6, dict(boca='traco', sono=.5))); h.pisca(12, e+18, 86, s.PINGO+30); h.assa(fi)
        s.C = girando((0, (.4, 0), 4.3, -34, 1.15, (.45, 2.0, 1.95), 23), (a-4, (.4, 0), 4.0, -26, .95, (.42, 1.6, 1.80), 23, 's'), (a+22, (P.x, P.y), 3.05, -12, .62, (.28, P.y+.8, 1.35), 23, 's'), (s.PINGO, (P.x, P.y), 2.65, 6, .55, (.20, P.y+.3, 1.14), 24), (fi, (P.x, P.y), 2.35, 20, .66, (.10, P.y, .88), 25, 's'))
    def folha(s): return [('nina', s.F)]
    def frente(s): return [s.NI.raiz]   # a labareda nasce atrás dela
    def fogo(s, f): return max(0., min(1., (f-s.SOPRA)/6., (s.ACABA+8-f)/10.))*(.92+.08*math.sin(f*.9))
    def poe(s, f): s.fq = f; s.F.pose(f); s.BI.pose(f, **G7); bpy.context.view_layer.update(); s.b, s.na, _ = s.D.ponta(); luz_de_fogo(s, s.fogo(f))
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(boca=s.b, nariz=s.na, nina=s.NI.cb.matrix_world.translation, pe=s.P)
    def luz_brasa(s, f): return V((s.P.x+.1, s.P.y+.9, 2.25)), 150.*s.fogo(f)+30*min(1, max(0, (f-s.PINGO)/6))
# ---------------------------------------------------------------- 2. o guarda: 5,1 a 10,35 s · "O guarda tentou ajudar." "Calma, moça! Eu ajudo!" "Toma!"
def cena_muro(s, giro_n=None):
    """cenário comum: portal, guarda atrás do muro, Nina de costas, poça acesa entre os dois"""
    portal(s.p); s.D = None; s.GU = guarda(); s.NI = nina(); luz_gente(); s.GR = Grade(); s.P = V((-1.30, -1.60, 0))
class PlanoGuarda(Plano):
    """ele surge atrás do muro, procura, acha a moça, se anima, mostra o balde e joga"""
    n = 158; T0 = 5.12; roda = RODA3; cor_brasa = '#ff7a22'; brasa = tuple(range(0, 158)); JOGA = 140
    def monta(s):
        cena_muro(s); fi = s.n+4; j = s.JOGA; Q = MURO; g = s.G_ = Folha(s.GU, lugar=tuple(Q), giro=150.); g.pes('E', ((Q.x+.1, Q.y), 150)); g.pes('D', ((Q.x-.1, Q.y), 150)); g.col('ar', (0, 1.)); g.col('voE', (0, (-.1, 0, 0, 0))); g.col('voD', (0, (.1, 0, 0, 0)))
        re_ = V((Q.x+1.9, Q.y+2.6, 0)).normalized()*.34   # um passo atrás: abaixado, balde e mãos não podem furar o muro
        dz = lambda f, z, m='c', k=0.: (f, tuple(Q+re_*k+V((0, 0, z))), m)
        g.col('lugar', dz(0, -1.05), dz(6, -1.05), dz(15, .07, 'd'), dz(21, -.02, 's'), dz(27, 0, 's'), dz(96, 0), dz(100, -.04, 's', 1.), dz(106, -.46, 's', 1.), dz(109, -.46, 'c', 1.), dz(117, .10, 'd', 1.), dz(125, 0, 's'), dz(fi, 0)); g.col('giro', (0, (178.,)), (26, (180.,)), (40, (152.,), 's'), (110, (152.,)), (j-10, (172.,), 's'), (j+2, (140.,), 'a'), (fi, (146.,)))
        g.col('tronco', (0, (4, 0, 0)), (26, (6, 0, -14), 's'), (38, (10, 0, 12), 's'), (52, (4, 0, 0), 's'), (66, (12, -4, 0), 's'), (84, (6, 4, 0)), (106, (24, 0, 0), 's'), (120, (-4, 0, 0), 's'), (j-6, (-12, 0, -34), 's'), (j+3, (26, 0, 30), 'a'), (j+13, (18, 0, 16), 's'), (fi, (16, 0, 14)))
        g.col('cab', (0, (0, 0, 0)), (22, (4, 0, 24), 's'), (32, (6, 0, -30), 's'), (42, (14, 4, 0), 's'), (56, (10, -6, 0), 's'), (70, (12, 6, 0), 's'), (84, (10, -4, 0), 's'), (106, (20, 0, 0)), (120, (6, 0, 0), 's'), (j-6, (6, 0, 28), 's'), (j+4, (4, 0, -20), 'a'), (fi, (8, 0, -8), 's'))
        g.col('brE', (0, (70, 20, 0, 70)), (46, (64, 20, 0, 80)), (56, (110, 44, -10, 70), 's'), (62, (108, 60, -10, 62), 's'), (68, (110, 38, -10, 74), 's'), (74, (108, 60, -10, 62), 's'), (82, (70, 30, 0, 80), 's'), (99, (24, 14, 0, 70), 's'), (106, (10, 8, 10, 74), 's'), (120, (24, 6, 14, 78), 's'), (j-6, (50, 30, 30, 66), 's'), (j+2, (104, 0, 14, 12), 'a'), (j+13, (92, 6, 10, 22), 's'), (fi, (88, 6, 10, 26)))
        g.col('brD', (0, (130, 40, 30, 120)), (26, (134, 42, 30, 122)), (42, (130, 42, 30, 122)), (56, (60, 24, 0, 74), 's'), (90, (54, 20, 0, 70)), (99, (24, 14, 0, 70), 's'), (106, (10, 8, 10, 74), 's'), (120, (24, 6, 14, 78), 's'), (j-6, (44, 48, -10, 70), 's'), (j+2, (106, 0, 14, 14), 'a'), (j+13, (92, 6, 10, 24), 's'), (fi, (88, 6, 10, 28))); g.col('deE', (0, 'solta'), (48, 'aberta'), (100, 'aberta'), (108, .75)); g.col('deD', (0, 'aberta'), (44, 'aberta'), (54, .5), (100, .5), (108, .75))
        g.rosto((-99, dict(boca='traco', sobry=.1)), (22, dict(boca='traco', sobry=.3, px=.4)), (30, dict(boca='o', sobry=.3, px=-.5)), (40, dict(boca='o', sobry=.6, py=-.4)), (50, dict(boca='riso', sobry=.5, py=-.4)), (104, dict(boca='riso', sobry=.3, py=-.5)), (118, dict(boca='riso', sobry=.6, py=-.3)), (j-8, dict(boca='dentes', sobry=-.2)), (j+8, dict(boca='riso', sobry=.6, py=-.3))); g.pisca(20, 36, 78, 116); g.fala(DB.bocas('guarda', DB.PARTE3, s.T0, s.n)); g.assa(fi)
        P = s.P; gi = olha_para(P, MURO); h = s.F = Folha(s.NI, lugar=tuple(P), giro=gi); f_ = V((math.sin(gi*G), -math.cos(gi*G), 0)); la = V((-f_.y, f_.x, 0)); h.pes('E', ((P-la*.12).xy[:], gi-14)); h.pes('D', ((P+la*.12-f_*.04).xy[:], gi+16))
        h.col('quad', (0, (0, .06, -.26)), (14, (0, .05, -.22)), (32, (0, 0, -.03), 's'), (110, (0, 0, -.02)), (126, (0, 0, -.04), 's'), (j-4, (0, .02, -.08), 's'), (j+6, (0, -.03, -.03), 'a'), (fi, (0, -.03, -.03))); h.col('tronco', (0, (30, 0, 0)), (14, (26, 0, 0)), (32, (2, 0, 0), 's'), (110, (0, 0, 0)), (128, (4, 0, -8), 's'), (j+4, (12, 0, 10), 'a'), (fi, (12, 0, 10)))
        h.col('cab', (0, (0, 0, 0)), (16, (-10, 0, 0)), (32, (-14, 0, 0), 's'), (60, (-15, 6, 0), 's'), (100, (-14, 5, 0)), (124, (-16, -2, 8), 's'), (fi, (-16, 0, 0))); h.col('brE', (0, (90, 40, 20, 110)), (16, (80, 40, 20, 110)), (34, (8, 16, 0, 24), 's'), (120, (8, 16, 0, 24)), (j-6, (60, 40, 0, 60), 's'), (j+4, (128, 34, 0, 18), 'a'), (fi, (126, 34, 0, 18))); h.col('brD', (0, (90, 40, 20, 110)), (16, (80, 40, 20, 110)), (36, (8, 16, 0, 26), 's'), (122, (8, 16, 0, 26)), (j-5, (70, 30, 0, 60), 's'), (j+5, (132, 20, 0, 14), 'a'), (fi, (130, 20, 0, 14))); [h.col(k, (0, 'solta'), (j-10, 'solta'), (j, 'aberta')) for k in ('deE', 'deD')]
        h.rosto((-99, dict(boca='traco'))); h.assa(fi); s.BD = Balde(True)
        c = (-1.9, -2.6); s.C = girando((0, c, 4.3, 158, 1.45, (-2.25, PY, 1.85), 23), (28, c, 4.1, 160, 1.45, (-2.35, PY, 1.95), 24, 's'), (54, c, 3.3, 170, 1.55, (-2.95, PY, 2.55), 33, 's'), (100, c, 3.1, 176, 1.55, (-3.0, PY, 2.60), 34), (j-8, c, 3.8, 178, 1.45, (-2.55, PY, 2.05), 24, 's'), (fi, c, 4.1, 182, 1.35, (-2.40, PY, 1.80), 23, 's'))
    def folha(s): return [('nina', s.F), ('guarda', s.G_)]
    def poe(s, f):
        s.F.pose(f); s.G_.pose(f); s.GR.sobe(0.); bpy.context.view_layer.update(); j = s.JOGA; a, b = palma(s.GU, 0), palma(s.GU, 1); m = (a+b)/2; fr = V((math.sin(s.G_.Y[f]['giro']), -math.cos(s.G_.Y[f]['giro']), 0)); u = sua_((f-(j-4))/6); x = (b-a); x.z = 0; z = (V((0, 0, 1))*(1-u)+(fr*1.1+V((0, 0, -.25)))*u).normalized(); s.BD.poe(m-z*.15+fr*.02, z, x); s.BD.cheio(f < j+1); s.boca = s.BD.raiz.matrix_world@V((0, 0, .27)); some(s.BD.raiz, f < 107); s.BD.cheio(f < j+1) if f >= 107 else None
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(balde=s.boca, guarda=s.GU.cb.matrix_world.translation, nina=s.NI.cb.matrix_world.translation, fogo=FOGO_CH, muro=(MURO.x, PY, 2.7))
    def luz_brasa(s, f): return FOGO_CH+V((0, .1, .55)), 60.*(.9+.1*math.sin(f*1.1)+.06*math.sin(f*2.3))
# ---------------------------------------------------------------- 3. "Água não!" "Nunca faz isso.": 10,35 a 13,0 s
class PlanoAguaNao(Plano):
    """câmera lenta: a água voa por cima da lente em direção ao fogo; ela tenta segurar no ar e não alcança"""
    n = 80; T0 = 10.35; roda = RODA3; cor_brasa = '#ff7a22'; brasa = tuple(range(0, 80))
    def monta(s):
        fi = s.n+4; corpo_bicho(s, (POSB[0], 9.0, POSB[2]), [(0, (.9, 4.6, 2.7), (-10, -16), 8, 0, 0, 'c'), (fi, (.7, 4.5, 2.5), (-14, -20), 14, 0, 0, 'c')]); NI = s.NI = nina(); luz_gente(); P = s.P = V((-1.30, -1.60, 0)); gi = olha_para(P, FOGO_CH)+6; f_ = V((math.sin(gi*G), -math.cos(gi*G), 0)); la = V((-f_.y, f_.x, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=gi)
        h.pes('E', ((P-la*.13-f_*.10).xy[:], gi-20)); h.pes('D', ((P+la*.13+f_*.02).xy[:], gi+8), (4, 26, (P+la*.10+f_*.42).xy[:], gi+2, .10)); h.col('lugar', (0, tuple(P)), (4, tuple(P)), (28, tuple(P+f_*.24), 's'), (fi, tuple(P+f_*.27)))
        h.col('quad', (0, (0, 0, -.03)), (28, (0, -.04, -.13), 's'), (fi, (0, -.05, -.15))); h.col('tronco', (0, (10, 0, 6)), (28, (24, 0, 22), 's'), (fi, (27, 0, 25))); h.col('cab', (0, (-14, 0, 0)), (28, (-22, 0, -8), 's'), (fi, (-20, 0, -8)))
        h.col('brE', (0, (120, 30, 0, 30)), (28, (104, 58, 0, 10), 's'), (fi, (100, 60, 0, 8))); h.col('brD', (0, (110, 30, 0, 40)), (28, (-24, 40, 0, 40), 's'), (fi, (-28, 42, 0, 42))); h.col('deE', (0, 'aberta')); h.col('deD', (0, 'aberta')); h.col('vento', (0, (0, 0, 0)), (24, (f_*-.16)[:], 's'), (fi, (f_*-.12)[:])); h.rosto((-99, dict(boca='grito', sono=0., sobry=.55, olho=1.15)), (46, dict(boca='o', sono=0., sobry=.6, olho=1.2))); h.pisca(60); h.fala(DB.bocas('nina', DB.PARTE3, s.T0, s.n, 'grito', 'grito')); h.assa(fi)
        s.C = girando((0, (-1.5, -1.8), 2.45, -20, .85, (-1.55, -1.7, 1.28), 20), (30, (-1.5, -1.8), 2.3, -6, .72, (-1.58, -1.7, 1.20), 20, 's'), (fi, (-1.5, -1.8), 2.15, 8, .66, (-1.62, -1.7, 1.16), 20))
    def folha(s): return [('nina', s.F)]
    def poe(s, f): s.F.pose(f); s.BI.pose(f, **G7); luz_de_fogo(s, .55); bpy.context.view_layer.update(); s.b, s.na, _ = s.D.ponta()
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, mE=palma(s.NI, 0), fogo=FOGO_CH)
    luz_brasa = PlanoGuarda.luz_brasa
# ---------------------------------------------------------------- 5. a bola de fogo e "Ih…": 18,1 a 21,1 s
class PlanoBola(Plano):
    """a bola de fogo engole a tela; quando a fumaça abre, o guarda está preto, com o balde na mão, e vai descendo devagar atrás do muro"""
    n = 90; T0 = 18.1; roda = RODA3; cor_brasa = '#ff7a22'; brasa = tuple(range(0, 90)); IH = 55
    def monta(s):
        cena_muro(s); fi = s.n+4; Q = MURO; g = s.G_ = Folha(s.GU, lugar=tuple(Q), giro=150.); g.pes('E', ((Q.x+.1, Q.y), 150)); g.pes('D', ((Q.x-.1, Q.y), 150)); g.col('ar', (0, 1.)); g.col('voE', (0, (-.1, 0, 0, 0))); g.col('voD', (0, (.1, 0, 0, 0))); dz = lambda f, z, m='c': (f, tuple(Q+V((0, 0, z))), m)
        g.col('lugar', dz(0, 0), dz(66, 0), dz(fi, -.95, 's')); g.col('giro', (0, (150.,)), (fi, (152.,))); g.col('tronco', (0, (16, 0, 14)), (5, (-16, 0, 0), 'd'), (22, (2, 0, 0), 's'), (fi, (2, 0, 0))); g.col('cab', (0, (8, 0, -8)), (5, (-14, 0, 0), 'd'), (24, (4, 0, 0), 's'), (s.IH-4, (4, 0, 0)), (s.IH+6, (8, 9, 0), 's'), (fi, (8, 9, 0)))
        for c in 'ED': g.col('br'+c, (0, (88, 6, 10, 26)), (5, (120, 40, 0, 40), 'd'), (22, (20, 10, 14, 70), 's'), (fi, (18, 10, 14, 70))); g.col('de'+c, (0, .75))
        g.rosto((-99, dict(boca='riso', sobry=.6)), (3, dict(boca='grito', sobry=.6, olho=1.2)), (12, dict(boca='traco', sobry=.45, sono=0., fuligem=1.))); g.pisca(33, 38, 49, 74); g.fala([(i, m) for i, m in DB.bocas('guarda', DB.PARTE3, s.T0, s.n, 'o', 'traco')]); g.assa(fi); s.BD = Balde(False)
        P = s.P; gi = olha_para(P, MURO); f_ = V((math.sin(gi*G), -math.cos(gi*G), 0)); la = V((-f_.y, f_.x, 0)); h = s.F = Folha(s.NI, lugar=tuple(P+f_*.2), giro=gi); h.pes('E', ((P-la*.13).xy[:], gi-20)); h.pes('D', ((P+la*.12+f_*.36).xy[:], gi+6), (5, 14, (P+la*.13).xy[:], gi+16, .05)); h.col('lugar', (0, tuple(P+f_*.2)), (12, tuple(P-f_*.02), 'd'), (fi, tuple(P-f_*.02)))
        h.col('quad', (0, (0, -.04, -.14)), (9, (0, .10, -.40), 'd'), (32, (0, .08, -.36)), (48, (0, 0, -.04), 's'), (fi, (0, 0, -.02))); h.col('tronco', (0, (24, 0, 22)), (9, (46, 0, 0), 'd'), (32, (40, 0, 0)), (48, (4, 0, 0), 's'), (fi, (0, 0, 0))); h.col('cab', (0, (-20, 0, 0)), (9, (12, 0, 0), 'd'), (32, (-6, 0, 0)), (50, (-14, 0, 0), 's'), (66, (-13, 8, 0), 's'), (fi, (-12, 8, 0)))
        for c in 'ED': h.col('br'+c, (0, (110, 26, 0, 10) if c == 'E' else (-24, 40, 0, 40)), (9, (142, 34, 30, 128), 'd'), (32, (136, 36, 30, 126)), (49, (10, 16, 0, 24), 's'), (fi, (10, 16, 0, 24))); h.col('de'+c, (0, 'aberta'), (12, .5), (44, .5), (52, 'solta'))
        h.rosto((-99, dict(boca='traco'))); h.assa(fi); c = (-2.4, -2.9); s.C = girando((0, c, 3.4, 160, 1.3, (-2.65, PY, 2.2), 28), (30, c, 3.1, 164, 1.4, (-2.85, PY, 2.45), 31), (s.IH, c, 2.3, 176, 1.75, (-3.08, PY, 2.80), 42, 's'), (fi, c, 2.1, 182, 1.80, (-3.08, PY, 2.76), 42))
    def folha(s): return [('nina', s.F), ('guarda', s.G_)]
    def forca(s, f): return max(0., min(1., f/3.+.3))*math.exp(-max(0, f-12)/9.)
    def poe(s, f):
        s.F.pose(f); s.G_.pose(f); s.GR.sobe(0.); k = s.forca(f); luz_gente(mistura_cor('#e6def0', '#ffc080', .8*k)); bpy.context.view_layer.update(); a, b = palma(s.GU, 0), palma(s.GU, 1); m = (a+b)/2; x = b-a; x.z = 0; s.BD.poe(m-V((0, 0, .15)), (0, 0, 1), x); s.BD.cheio(False)
    def camera(s, f): de, pa, le, ro = v_giro(s.C.em(f), f); a = .10*math.exp(-f/6.); return de, pa+V((a*math.sin(f*2.4), 0, a*math.cos(f*2.9))), le, ro+a*.4*math.sin(f*2.1)
    def marca(s, f): return dict(guarda=s.GU.cb.matrix_world.translation, nina=s.NI.cb.matrix_world.translation, fogo=FOGO_CH, muro=(MURO.x, PY, 2.7))
    def luz_brasa(s, f): return FOGO_CH+V((0, .1, 1.1)), 900.*s.forca(f)+25*(.9+.1*math.sin(f*1.3))
# ---------------------------------------------------------------- 7. a ideia: 26,4 a 30,2 s · "E o que é que ela tem de sobra?" "Espuma."
class PlanoIdeia(Plano):
    """ela espia o bicho, olha para o balde cheio de espuma, olha para o bicho, e o canto da boca sobe"""
    n = 114; T0 = 26.4; roda = RODA3; OLHA = 30; SORRI = 66; FALA = 83
    def monta(s):
        fi = s.n+4; o, r = s.OLHA, s.SORRI; corpo_bicho(s, (POSB[0]+.1, 8.0, POSB[2]), [(0, (1.15, 3.9, 2.5), (-22, -14), 6, 0, 0, 'c'), (30, (.75, 3.9, 2.7), (-10, -12), 8, 0, -2, 's'), (64, (1.2, 4.0, 2.55), (-24, -14), 6, 0, 0, 's'), (92, (1.05, 4.0, 2.75), (-18, -8), 16, .1, -5, 's'), (fi, (1.05, 4.1, 2.8), (-18, -6), 18, .1, -6)], asas=[(0, 4, 4, 'c'), (60, -4, -6, 's'), (fi, 4, 4, 's')])
        NI = s.NI = nina(); luz_gente(); P = s.P = V((.10, -.55, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=-6.); h.pes('E', ((P.x-.13, P.y), -18)); h.pes('D', ((P.x+.13, P.y+.02), 14))
        h.col('quad', (0, (0, .02, -.10)), (o, (0, .01, -.07), 's'), (r, (0, 0, -.04), 's'), (s.FALA+8, (0, 0, -.015), 's'), (fi, (0, -.01, -.03))); h.col('tronco', (0, (8, 0, 20)), (o-6, (8, 0, 18)), (o+8, (14, 4, -4), 's'), (52, (14, 4, -4)), (r, (6, 0, 14), 's'), (s.FALA-4, (4, 0, 0), 's'), (fi, (8, 0, -2)))
        h.col('cab', (0, (-8, 4, 56)), (o-6, (-9, 4, 54)), (o+8, (24, 5, -20), 's'), (50, (25, 5, -20)), (r-6, (-8, 4, 52), 's'), (r+4, (-8, 4, 52)), (s.FALA-3, (0, -3, 0), 's'), (s.FALA+12, (-2, -7, 4), 's'), (fi, (-2, -7, 4)))
        h.col('brE', (0, (34, 14, 0, 62)), (o, (40, 12, 0, 74), 's'), (o+10, (52, 8, 0, 84), 's'), (r, (48, 10, 0, 80)), (s.FALA, (54, 8, 0, 88), 's'), (fi, (54, 8, 0, 90))); h.col('deE', (0, .95)); h.col('brD', (0, (6, 18, 0, 30)), (r, (6, 18, 0, 30)), (s.FALA+2, (30, 40, -30, 96), 's'), (fi, (30, 42, -30, 98))); h.col('deD', (0, 'solta'), (r, 'solta'), (s.FALA, 'punho'))
        h.rosto((-99, dict(boca='traco', sono=.2, sobry=.2, px=.6)), (o, dict(boca='traco', sono=.35, py=-.6)), (44, dict(boca='traco', sono=.15, sobry=(.1, .5), py=-.6)), (r-8, dict(boca='traco', sono=.2, sobry=.2, px=.7)), (r+6, dict(boca='torta', sono=.45, sobry=(-.1, .4), px=.3)), (s.FALA+26, dict(boca='torta', sono=.5, sobry=(-.1, .5)))); h.pisca(10, o+2, 47, r-3, s.FALA-4); h.fala(DB.bocas('nina', DB.PARTE3, s.T0, s.n, 'riso', 'torta')); h.assa(fi); s.BD = Balde(False); s.ES = Espuma3(.145)
        s.C = girando((0, (P.x, P.y), 2.15, -30, 1.30, (.22, P.y, 1.28), 25), (o+10, (P.x, P.y), 1.95, -20, 1.38, (.10, P.y, 1.18), 25, 's'), (r, (P.x, P.y), 1.85, -4, 1.32, (.20, P.y, 1.30), 25, 's'), (fi, (P.x, P.y), 1.45, 14, 1.34, (.12, P.y, 1.36), 26, 's'))
    def folha(s): return [('nina', s.F)]
    def poe(s, f): s.fq = f; s.F.pose(f); s.BI.pose(f, **G7); luz_de_fogo(s, 0.); bpy.context.view_layer.update(); m = palma(s.NI, 0); b = m+V((0, 0, -.37)); s.BD.poe(b, (.02*math.sin(f*.2), 0, 1)); s.BD.cheio(False); s.ES.poe(s.BD.raiz.matrix_world@Matrix.Translation((0, 0, .235)), 1+.02*math.sin(f*.25)); s.b, s.na, _ = s.D.ponta(); s.bd = b+V((0, 0, .30))
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(balde=s.bd, nina=s.NI.cb.matrix_world.translation, boca=s.b)
# ---------------------------------------------------------------- 8. arranca: 30,2 a 31,5 s
class PlanoArranca(Plano):
    """a corrida aprovada, com o balde balançando na mão; a câmera corre junto, de frente para trás"""
    n = 40; T0 = 30.2; roda = RODA3
    def monta(s):
        fi = s.n+4; corpo_bicho(s, (POSB[0]+.1, 8.8, POSB[2]), [(0, (.9, 4.4, 2.6), (-8, -12), 10, 0, 0, 'c'), (14, (.9, 4.9, 3.2), (-6, 4), 14, .2, -8, 's'), (30, (.8, 4.2, 2.7), (-6, -14), 48, -.2, 2, 'a'), (fi, (.8, 4.1, 2.6), (-6, -14), 50, -.2, 2)], asas=[(0, 4, 4, 'c'), (14, -10, -12, 's'), (30, 16, 16, 'a')]); s.NI = nina(); luz_gente(); s.BD = Balde(False); s.ES = Espuma3(.145); s.y0 = -4.05
    def poe(s, f):
        s.fq = f; s.BI.pose(f, **G7); k = corre(f+3); y = s.y0+f*VEL_CORRIDA*.86; k.update(pos=(.30+.012*f, y, k.get('pos', (0, 0, 0))[2]+.02), giro=PI-.05, rosto=dict(boca='dentes', sono=.1, sobr=.4), pano=(.010*math.sin(f*.63-.8), .10+.010*math.sin(f*1.26-1.2), .015)); s.NI.pose(**k); bpy.context.view_layer.update(); m = palma(s.NI, 1); a = f*.63; b = V((.10*math.sin(a), -.22+.20*math.sin(a+.6), -1)).normalized(); s.BD.poe(m+b*.37, -b, (1, 0, 0)); s.BD.cheio(False); s.ES.poe(s.BD.raiz.matrix_world@Matrix.Translation((0, 0, .235)), 1+.05*math.sin(f*1.26)); s.bd = m+b*.10; s.b, s.na, _ = s.D.ponta()
    def camera(s, f): y = s.y0+f*VEL_CORRIDA*.86; u = f/s.n; e = u*u*(3-2*u); a = (118-92*e)*G; q = 2.45+.25*e; return V((.30+q*math.sin(a), y+.10*(1-e)-q*math.cos(a), .75+.45*e)), V((.30+.18*e, y+.10+.85*e, 1.0+.45*e)), 22., .05*math.sin(PI*u)
    def marca(s, f): y = s.y0+f*VEL_CORRIDA*.86; return dict(nina=s.NI.cb.matrix_world.translation, balde=s.bd, pe=(.30, y, 0), boca=s.b)
# ---------------------------------------------------------------- 9. por baixo da patada, balde na boca: 31,5 a 35,2 s
class PlanoEnfia(Plano):
    """ela escorrega de costas por baixo da pata, levanta dentro do bote e enfia o balde na boca dele; a câmera dá meia volta em torno dos dois"""
    n = 112; T0 = 31.53; roda = RODA3; PATA = 14; SOBE = 32; ENFIA = 45
    def monta(s):
        fi = s.n+4; t = s.ENFIA; BO = s.BO = V((.62, 3.05, 1.22)); L = lambda f, x, y, z, rx, rz, m='c': (f, x, y, z, rx, rz, m)
        corpo_bicho(s, (POSB[0]+.1, 8.9, POSB[2]), [(0, (.8, 4.2, 2.7), (-6, -14), 46, -.1, 0, 'c'), (16, (.75, 4.5, 2.9), (-8, -10), 30, 0, -4, 's'), (28, (.70, 4.3, 2.6), (-8, -16), 40, -.1, -2, 's'), (t, tuple(BO), (-6, -6), 46, -.55, 6, 'a'), (t+3, (.62, 3.18, 1.30), (-6, 2), 44, -.50, 5, 'd'), (t+12, (.60, 3.35, 1.62), (-4, 8), 40, -.4, 2, 's'), (t+22, (.75, 3.5, 1.9), (8, 4), 40, -.35, 0, 's'), (t+31, (.45, 3.5, 1.95), (-16, 6), 40, -.35, 0, 's'), (t+42, (.62, 3.6, 2.1), (0, 10), 40, -.3, -3, 's'), (fi, (.62, 3.6, 2.15), (0, 12), 40, -.3, -3)],
            asas=[(0, 6, 6, 'c'), (18, -8, -10, 's'), (t, 16, 16, 'a'), (t+6, 30, 30, 'D'), (t+20, 8, 8, 's'), (t+30, 24, 24, 's'), (fi, 12, 12, 's')], olhos=[(0, 1.), (t, 1.), (t+3, 1.25, 'D'), (fi, 1.2)], patas=[L(0, -.9, .1, 1.7, -30, 22), L(6, -1.05, -.4, 1.75, -22, 26, 's'), (12, -.5, -1.7, 1.30, 0, 4), (16, .6, -2.0, 1.22, 6, -30), (22, 1.7, -1.3, 1.1, 4, -48, 'd'), (32, .7, -.3, .7, -8, -18, 's'), (40, 0, 0, 0, 0, 0, 'a')])
        NI = s.NI = nina(); luz_gente(); h = s.F = Folha(NI, lugar=(.45, 0, 0), giro=180.); a = s.SOBE; X = .55; Y1 = BO.y-.62; h.pes('E', ((X+.13, Y1+.06), 180+10)); h.pes('D', ((X-.13, Y1-.10), 180-16)); h.col('ar', (0, 1.), (a-5, 1.), (a+1, 0., 's'), (fi, 0.)); h.col('voE', (0, (-.10, -.66, .07, 14)), (a-6, (-.10, -.62, .07, 10)), (a, (-.13, -.06, .02, 0), 's')); h.col('voD', (0, (.12, -.24, .05, 46)), (a-6, (.12, -.24, .05, 46)), (a, (.13, .10, .02, 10), 's'))
        h.col('lugar', (0, (.48, -.55, 0)), (8, (.50, .80, 0)), (16, (.52, 1.65, 0)), (24, (.54, 2.13, 0)), (a, (X, Y1, 0)), (t-3, (X, Y1, 0)), (t+4, (X, Y1+.05, 0)), (fi, (X, Y1+.03, 0))); h.col('quad', (0, (0, .20, -.66)), (12, (0, .22, -.70)), (22, (0, .20, -.66)), (a+1, (0, .06, -.34), 's'), (t-5, (0, .06, -.26), 's'), (t+1, (0, -.10, -.03), 'a'), (t+14, (0, -.04, -.05), 's'), (t+36, (0, 0, -.015), 's'), (fi, (0, 0, -.015)))
        h.col('tronco', (0, (-34, 0, 10)), (12, (-44, 0, 12)), (22, (-34, 0, 8)), (a+1, (20, 0, -14), 's'), (t-5, (10, 0, -26), 's'), (t+1, (22, 0, 24), 'a'), (t+14, (12, 0, 14), 's'), (t+36, (-3, 0, 0), 's'), (fi, (-4, 0, 0))); h.col('cab', (0, (10, 0, 0)), (12, (8, 0, 0)), (24, (-2, 0, 0)), (a+4, (-26, 0, 0), 's'), (t+2, (-20, 0, -8)), (t+16, (-14, 0, -4), 's'), (t+38, (-14, 8, 0), 's'), (fi, (-14, 8, 0)))
        h.col('brD', (0, (62, 14, 0, 26)), (12, (52, 10, 0, 22)), (24, (44, 16, 0, 40)), (a+4, (20, 30, 0, 84), 's'), (t-4, (26, 34, 0, 92), 's'), (t+1, (112, 4, 10, 10), 'a'), (t+14, (108, 6, 10, 20), 's'), (t+24, (100, 8, 10, 24)), (t+36, (20, 50, -44, 96), 's'), (fi, (20, 50, -44, 96))); h.col('brE', (0, (40, 40, 0, 30)), (12, (-30, 46, 0, 30)), (a+4, (30, 20, 20, 84), 's'), (t-4, (40, 14, 30, 92), 's'), (t+1, (108, 2, 16, 14), 'a'), (t+14, (104, 4, 16, 24), 's'), (t+24, (98, 6, 14, 26)), (t+38, (20, 50, -44, 96), 's'), (fi, (20, 50, -44, 96)))
        h.col('deD', (0, .95), (t+22, .95), (t+34, .8)); h.col('deE', (0, 'aberta'), (a, .6), (t+22, .6), (t+34, .8)); h.rosto((-99, dict(boca='dentes', sono=.1, sobr=.4)), (a, dict(boca='grito', sono=0., sobr=.5)), (t+8, dict(boca='dentes', sono=.15, sobr=.3)), (t+34, dict(boca='torta', sono=.5))); h.pisca(a-3, t+20, t+44); h.assa(fi); s.BD = Balde(False); s.ES = Espuma3(.145); s.E2 = Espuma3(.20, 18, 5)
        c = (.62, 2.3); s.C = girando((0, (.5, .5), 3.3, 62, .55, (.55, .45, 1.0), 21), (14, (.5, 1.4), 3.2, 74, .60, (.58, 1.45, 1.05), 21), (a, c, 3.1, 90, .85, (.62, 2.85, 1.25), 20, 's'), (t, c, 2.9, 98, 1.05, (.62, 2.95, 1.28), 20, 's'), (t+24, c, 3.1, 78, 1.15, (.62, 3.05, 1.45), 20), (fi, c, 3.7, 38, 1.05, (.62, 3.1, 1.60), 21, 's'))
    def folha(s): return [('nina', s.F)]
    def poe(s, f):
        s.fq = f; s.F.pose(f); s.BI.pose(f, **G7); luz_de_fogo(s, 0.); bpy.context.view_layer.update(); s.b, s.na, ax = s.D.ponta(); t = s.ENFIA; m = palma(s.NI, 1); u = sua_((f-(t-6))/6); z = V((0, -.15, 1)).lerp(V((0, 1, .10)), u).normalized(); p = m+V((0, 0, -.33))*(1-u)-z*.02*u+V((0, .02, .02))*u
        if f >= t: # preso nos dentes: acompanha a cabeça
            q = s.b.lerp(s.na, .50); Z = V((.22, 1, .05+.25*min(1, (f-t)/20.))).normalized(); w = sua_((f-t)/3); s.mi = q; p = p.lerp(q-Z*.10, w); z = z.lerp(Z, w).normalized()
        f in (44, 48, 66) and print('BOCA', f, s.b[:], s.na[:], 'balde', p[:], 'mao', m[:], flush=True)
        s.BD.poe(p, z, (1, 0, 0)); s.BD.cheio(False); M = s.BD.raiz.matrix_world; s.ES.poe(M@Matrix.Translation((0, 0, .235)), 1. if f < t else max(0, 1-(f-t)/4)); k = sua_((f-t-3)/14); s.E2.poe(Matrix.Translation(s.b.lerp(s.na, .30)+V((.02, .16, -.02)))@Matrix.Rotation(1.7, 4, 'X'), 1.2*k*(1+.05*math.sin(f*.7))); s.bd = M@V((0, 0, .2))
    def camera(s, f): de, pa, le, ro = v_giro(s.C.em(f), f); t = f-s.ENFIA; a = .08*math.exp(-t/4.) if t >= 0 else 0; return de, pa+V((a*math.sin(t*2.4), 0, a*math.cos(t*2.9))), le, ro+a*.4*math.sin(t*2.1)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, balde=s.bd, boca=s.b, nariz=s.na, pe=s.F.Y[f]['pos'], golpe=s.bd, pata=[v for v in s.D.arm.matrix_world@s.D.arm.pose.bones[PATA_D[2]].head], bumbum=V(s.F.Y[f]['pos'])+V((0, .1, .05)))
P3 = dict(sopro=PlanoSopro, guarda=PlanoGuarda, aguanao=PlanoAguaNao, bola=PlanoBola, ideia=PlanoIdeia, arranca=PlanoArranca, enfia=PlanoEnfia)
