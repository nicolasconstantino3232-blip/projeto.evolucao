"""PLANOS DA PARTE 4: a bolha, o escorregão, o relógio que zera e nada volta, 'Limpei.', os dois poderes, o preço de cada um e a escolha. Falas em dublagem.PARTE4. Os poderes (chama e asas de luz) são desenhados na montagem."""
from parte3_planos import *; from planos import *; from planos import bicho_morto, PRANCHA
class Asas:
    """asas de brasa nas costas: membrana recortada com três dedos. bate(M, a) = matriz das costas e abertura em graus"""
    def __init__(s):
        me, os_ = tinta2('asa_mem', '#5fb4ff', '#3a5cd0'), tinta2('asa_osso', '#e6f5ff', '#8fb8f0'); s.L = []; W_ = (.40, .50); D_ = ((1.30, .42), (1.06, -.26), (.62, -.56)); B_ = [(0, .02), W_, D_[0], (.96, .08), D_[1], (.62, -.12), D_[2], (.30, -.22), (.03, -.30)]
        for l in (1, -1):
            r_ = raiz('asa_nina'); o = malha('asa_mem', [(l*x, .02*math.sin(x*3), z) for x, z in B_], [tuple(range(len(B_)))[::l]], me, liso=False, pai=r_); tubo_('asa_borda', [(l*x, .02*math.sin(x*3), z) for x, z in B_+B_[:1]], [.011, .011], TR(), 6, 60, 0., r_); tubo_('asa_osso', [(0, 0, .02), (l*.2, -.01, .30), (l*W_[0], -.01, W_[1])], [.045, .030], os_, 9, 10, .008, r_)
            for x, z in D_: tubo_('asa_osso', [(l*W_[0], -.01, W_[1]), (l*(W_[0]*.45+x*.55), -.01, W_[1]*.45+z*.55+.06), (l*x, -.01, z)], [.028, .008], os_, 8, 10, .006, r_)
            s.L.append((l, r_))
    def poe(s, M, a, k=1.): [(some(r_, k < .04), setattr(r_, 'matrix_world', M@Matrix.Translation((l*.05, 0, 0))@Matrix.Rotation(l*a*G, 4, 'Z')@Matrix.Rotation(-l*a*.35*G, 4, 'Y')@Matrix.Scale(max(.04, k), 4))) for l, r_ in s.L]
def costas(h, giro, incl=0.): p = h.cb.matrix_world.translation; f_ = V((math.sin(giro), -math.cos(giro), 0)); return Matrix.Translation(p-V((0, 0, .47))-f_*.13)@Matrix.Rotation(giro, 4, 'Z')@Matrix.Rotation(incl, 4, 'X')
def dorme(D, n): B = bicho_morto(D, n); B.C['queixo'] = [(0, (4., 0, 0), 'c')]; [B.col(k, *[(f, (PRANCHA[k]+(a if (f//34) % 2 else 0), 0, 0), 's') for f in range(0, n+40, 34)]) for k, a in (('p1', 1.4), ('cab', -1.6))]; B.assa(n+4); return B
# ---------------------------------------------------------------- 1. "Ele puxou o fogo. E saiu bolha.": 0 a 4,3 s
class PlanoBolha(Plano):
    """o peito enche, a garganta acende… e sai bolha. o balde pula longe"""
    n = 129; T0 = 0.; roda = RODA3; SAI = 88; cor_brasa = '#ff7a22'
    def monta(s):
        t = s.SAI; fi = s.n+4; corpo_bicho(s, (POSB[0]+.1, 8.9, POSB[2]), [(0, (.62, 3.7, 2.1), (0, 10), 40, -.2, -3), (14, (.60, 4.1, 2.6), (4, 14), 40, 0, -6, 's'), (52, (.60, 4.6, 3.35), (2, 12), 40, .35, -14, 's'), (t-6, (.60, 4.7, 3.45), (0, 14), 40, .38, -15), (t+2, (.62, 3.7, 2.35), (0, -8), 60, -.25, 4, 'a'), (t+16, (.62, 3.75, 2.4), (4, -6), 56, -.2, 3, 's'), (t+30, (.66, 4.0, 2.6), (-14, -4), 40, -.1, 0, 's'), (fi, (.66, 4.0, 2.6), (-16, -8), 36, -.1, 0)], asas=[(0, 10, 10, 'c'), (52, -14, -16, 's'), (t-6, -16, -18), (t+4, 20, 20, 'a'), (fi, 8, 8, 's')], olhos=[(0, 1.), (t+4, 1.), (t+12, 1.3, 's'), (fi, 1.3)])
        NI = s.NI = nina(); luz_gente(); P = s.P = V((-.55, 1.15, 0)); gi = olha_para(P, (.6, 4.2, 0)); f_ = V((math.sin(gi*G), -math.cos(gi*G), 0)); la = V((-f_.y, f_.x, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=gi); h.pes('E', ((P-la*.13).xy[:], gi-16)); h.pes('D', ((P+la*.13-f_*.10).xy[:], gi+18))
        h.col('quad', (0, (0, 0, -.03)), (50, (0, .06, -.14), 's'), (t-2, (0, .08, -.20)), (t+16, (0, 0, -.03), 's'), (fi, (0, 0, -.015))); h.col('tronco', (0, (0, 0, 0)), (50, (14, 0, 0), 's'), (t-2, (18, 0, 0)), (t+18, (-3, 0, 0), 's'), (fi, (-3, 0, 0))); h.col('cab', (0, (-14, 0, 0)), (50, (-24, 0, 0), 's'), (t, (-22, 0, 0)), (t+20, (-14, 9, 0), 's'), (fi, (-13, 10, 0)))
        for c, l in (('E', 0), ('D', 1)): h.col('br'+c, (0, (20, 50, -44, 96)), (46+l, (20, 50, -44, 96)), (54+l, (112, 30, 26, 108), 's'), (t+2, (118, 32, 28, 110)), (t+20+3*l, (10, 14, 0, 28), 's'), (fi, (10, 14, 0, 28))); h.col('de'+c, (0, .8), (48, .8), (54, 'aberta'), (t+8, 'aberta'), (t+20, 'solta'))
        h.rosto((-99, dict(boca='torta', sono=.4)), (46, dict(boca='o', sono=0., sobry=.4)), (t+12, dict(boca='traco', sono=.35, sobry=(-.1, .5)))); h.pisca(20, 60, t+14); h.assa(fi); s.BD = Balde(False); s.ES = Espuma3(.20, 18, 5)
        s.C = girando((0, (.2, 2.2), 4.3, 30, 1.05, (.10, 3.0, 1.70), 20), (52, (.2, 2.2), 4.7, 16, .75, (.12, 3.1, 1.95), 20, 's'), (t, (.2, 2.2), 4.6, 6, .85, (.12, 3.0, 1.85), 20), (fi, (.2, 2.2), 4.7, -10, 1.0, (.10, 3.0, 1.75), 20, 's'))
    def folha(s): return [('nina', s.F)]
    def brasa_(s, f): return max(0, min(1, (f-14)/40))*(1-max(0, min(1, (f-s.SAI)/10)))
    def poe(s, f):
        s.fq = f; s.F.pose(f); s.BI.pose(f, **G7); luz_de_fogo(s, .4*s.brasa_(f)); bpy.context.view_layer.update(); s.b, s.na, _ = s.D.ponta(); q = s.b.lerp(s.na, .5); t = f-s.SAI; Z = V((.1, 1, .3)).normalized()
        if t < 0: s.pb = q-Z*.10; s.BD.poe(s.pb, Z)
        else: k = t/30; o = getattr(s, 'p0', None) or V((.60, 3.55, 2.35)); p = V((o.x-1.5*k, o.y-5.2*k, max(.16, o.z+.9*k-4.9*k*k))); s.BD.poe(p, V((math.sin(t*.42), .4, math.cos(t*.42))))
        s.BD.cheio(False); s.ES.poe(Matrix.Translation(s.b.lerp(s.na, .30)+V((0, .16, 0)))@Matrix.Rotation(1.7, 4, 'X'), 1.1*max(0, 1-t/5) if t > 0 else 1.1)
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(boca=s.b, nariz=s.na, nina=s.NI.cb.matrix_world.translation, balde=s.BD.raiz.matrix_world.translation, peito=(.8, 5.6, 1.7))
# ---------------------------------------------------------------- 2. "Escorregou na própria baba.": 4,3 a 8,1 s
class PlanoEscorrega(Plano):
    """dá um passo, a pata esquerda foge, a direita foge atrás, o peito cai e o queixo bate no chão; o olho apaga"""
    n = 114; T0 = 4.3; roda = RODA3; P1, P2_, CAI = 16, 27, 42
    def monta(s):
        t = s.CAI; fi = s.n+4; a, b = s.P1, s.P2_; L = lambda f, x, y, z, rx, rz, m='c': (f, x, y, z, rx, rz, m)
        corpo_bicho(s, (POSB[0], 8.8, POSB[2]), [(0, (.7, 4.3, 2.8), (-12, -8), 30, 0, 0), (10, (.9, 4.0, 2.7), (6, -12), 24, -.15, 0, 's'), (a+4, (.4, 4.2, 2.9), (-18, 8), 44, -.2, 2, 'd'), (b+4, (1.3, 4.1, 2.7), (22, 10), 50, -.35, 2, 'd'), (t, (.90, 3.35, .55), (0, -4), 34, (-.75, -.60), 3, 'a'), (t+4, (.90, 3.10, .74), (0, 6), 22, (-.95, -.48), 2, 'd'), (t+9, (.90, 2.95, .52), (0, -2), 6, (-1.08, -.64), 2, 'a'), (t+22, (.92, 2.85, .52), (2, -2), 3, (-1.15, -.64), 2, 's'), (fi, (.92, 2.85, .52), (2, -2), 2, (-1.15, -.64), 2)],
            asas=[(0, 6, 6, 'c'), (a+5, -16, 10, 's'), (b+5, 26, 26, 's'), (t, 34, 34, 'a'), (t+12, 22, 28, 's'), (t+34, 20, 34, 's'), (fi, 20, 34)], olhos=[(0, 1.2), (t, 1.3), (t+4, .3, 'd'), (t+12, .75, 's'), (t+34, .55), (t+46, 0., 's'), (fi, 0.)], patas=[L(0, 0, 0, 0, 0, 0), L(b, 0, 0, 0, 0, 0), L(b+7, -.45, -.75, .16, -10, 14, 'a'), L(t+2, -.85, -1.15, .05, -8, 30, 's'), L(t+16, -.90, -1.35, 0, 0, 34, 's'), L(fi, -.90, -1.35, 0, 0, 34)])
        s.p2 = Coluna([(f, v, m) for f, v, m in ((0, (0, 0, 0, 0, 0), 'c'), (4, (0, 0, 0, 0, 0), 'c'), (10, (.05, -.35, .30, -16, 0), 's'), (a-2, (.05, -.55, 0, 0, 0), 'a'), (a+6, (.55, -1.25, .10, -10, -20), 'd'), (t+2, (.95, -1.45, .05, 0, -32), 's'), (t+16, (1.0, -1.62, 0, 0, -36), 's'), (fi, (1.0, -1.62, 0, 0, -36), 'c'))]); B = s.BI; v0 = B.crava
        def crava(d, M, W):
            q = s.p2.em(s.fq); g = B.guarda[0]
            if np.abs(q).max() > 1e-4: o, c, p, cot, G_ = g; h = G_[p].translation; X = Matrix.Translation(h+V(q[:3]))@(Matrix.Rotation(q[4]*G, 4, 'Z')@Matrix.Rotation(q[3]*G, 4, 'X'))@Matrix.Translation(-h); B.guarda[0] = (o, c, p, cot+V((.35, .3, .5))*min(1, max(0, q[2])), {n: X@m for n, m in G_.items()}); v0(d, M, W); B.guarda[0] = g
            else: v0(d, M, W)
        B.crava = crava
        NI = s.NI = nina(); luz_gente(); P = s.P = V((-.60, 1.55, 0)); gi = olha_para(P, (.7, 3.6, 0)); f_ = V((math.sin(gi*G), -math.cos(gi*G), 0)); la = V((-f_.y, f_.x, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=gi); h.pes('E', ((P-la*.13).xy[:], gi-16)); h.pes('D', ((P+la*.13-f_*.06).xy[:], gi+18), (b, b+9, (P+la*.13-f_*.40).xy[:], gi+18, .10))
        h.col('quad', (0, (0, 0, -.015)), (b, (0, 0, -.03)), (b+10, (0, .16, -.10), 's'), (t, (0, .18, -.12)), (t+3, (0, .18, -.20), 'd'), (t+16, (0, .16, -.10), 's'), (fi, (0, .15, -.09))); h.col('tronco', (0, (-3, 0, 0)), (b+10, (-14, 0, 0), 's'), (t+3, (4, 0, 0), 'd'), (t+20, (2, 0, 0), 's'), (fi, (3, 0, 0))); h.col('cab', (0, (-13, 10, 0)), (b, (-14, 4, 0)), (t, (0, 0, 0), 's'), (t+4, (8, 0, 0), 'd'), (t+24, (4, 8, 0), 's'), (fi, (4, 8, 0)))
        for c, l in (('E', 0), ('D', 1)): h.col('br'+c, (0, (10, 14, 0, 28)), (b, (10, 14, 0, 28)), (b+8+l, (60, 60, 0, 60), 's'), (t, (64, 64, 0, 56)), (t+22+l, (14, 16, 0, 30), 's'), (fi, (12, 16, 0, 28))); h.col('de'+c, (0, 'solta'), (b, 'solta'), (b+8, 'aberta'), (t+14, 'aberta'), (t+22, 'solta'))
        h.rosto((-99, dict(boca='traco', sono=.35, sobry=(-.1, .5))), (b, dict(boca='o', sono=0., sobry=.4)), (t+18, dict(boca='traco', sono=.35, sobry=.1))); h.pisca(12, t+2, t+30); h.assa(fi)
        s.C = girando((0, (.3, 2.2), 4.7, -10, 1.0, (.20, 3.0, 1.70), 20), (b, (.3, 2.2), 4.6, 4, .80, (.22, 2.9, 1.50), 20), (t, (.3, 2.1), 4.3, 14, .62, (.25, 2.6, 1.10), 20, 's'), (fi, (.3, 2.1), 4.0, 34, .75, (.25, 2.5, .98), 20, 's'))
    def folha(s): return [('nina', s.F)]
    def poe(s, f): s.fq = f; s.F.pose(f); s.BI.pose(f, **G7); luz_de_fogo(s, 0.); bpy.context.view_layer.update(); s.b, s.na, _ = s.D.ponta()
    def camera(s, f): de, pa, le, ro = v_giro(s.C.em(f), f); t = f-s.CAI; a = .11*math.exp(-t/5.) if t >= 0 else 0; return de, pa+V((a*math.sin(t*2.4), 0, a*math.cos(t*2.9))), le, ro+a*.4*math.sin(t*2.1)
    def marca(s, f): A_ = s.D.arm; M = A_.matrix_world; return dict(boca=s.b, nariz=s.na, nina=s.NI.cb.matrix_world.translation, pataD=M@A_.pose.bones[PATA_D[2]].head, pataE=M@A_.pose.bones[PATA_E[2]].head, peito=(.9, 5.0, 1.0), golpe=s.b)
# ---------------------------------------------------------------- 3. "E pela primeira vez na história, o chefão não voltou.": 8,1 a 13,1 s
class PlanoNaoVoltou(Plano):
    """o relógio desce até zero. ela, encolhida atrás do balde, abre um olho. nada. a mata clareia"""
    n = 150; T0 = 8.1; roda = RODA3; ZERO = 74
    def monta(s):
        z = s.ZERO; fi = s.n+4; D = s.D = dragao_cel.Dragao(); D.luz(); s.BI = dorme(D, s.n); s.BI.pose(0, **G7); bpy.context.view_layer.update(); s.b, s.na, _ = D.ponta(); NI = s.NI = nina(); luz_gente(); P = s.P = V((-.55, .55, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=8.); h.pes('E', ((P.x-.15, P.y), -18)); h.pes('D', ((P.x+.15, P.y+.03), 24))
        h.col('quad', (0, (0, .10, -.40)), (z+6, (0, .10, -.41)), (z+34, (0, .08, -.34), 's'), (112, (0, .08, -.34)), (134, (0, 0, -.03), 's'), (fi, (0, 0, -.015))); h.col('tronco', (0, (34, 0, 0)), (z+6, (38, 0, 0)), (z+34, (26, 0, 8), 's'), (112, (24, 0, 12)), (134, (0, 0, 14), 's'), (fi, (-2, 0, 14)))
        h.col('cab', (0, (-10, 0, 0)), (20, (-8, 0, 22), 's'), (34, (-8, 0, 24)), (46, (-4, 0, 0), 's'), (z-6, (6, 0, 0), 's'), (z+4, (14, 0, 0)), (z+20, (6, 0, 14), 's'), (z+38, (-14, 5, 52), 's'), (112, (-14, 5, 54)), (128, (-10, 0, 30), 's'), (fi, (-24, 0, 24), 's'))
        for c, l in (('E', 0), ('D', 1)): h.col('br'+c, (0, (74, 6, 14, 84)), (z-4, (80, 6, 14, 92)), (z+30, (72, 8, 14, 80), 's'), (112, (70, 8, 14, 80)), (130+l, (10, 14, 0, 26), 's'), (fi, (10, 14, 0, 26))); h.col('de'+c, (0, .7), (112, .7), (122, 'solta'))
        h.rosto((-99, dict(boca='traco', sono=.05, sobry=.3)), (z-8, dict(boca='dentes', sono=.95, sobry=-.1)), (z+16, dict(boca='traco', sono=.5, sobry=(.4, -.1), px=.4)), (z+30, dict(boca='o', sono=.05, sobry=.5, px=.6)), (124, dict(boca='traco', sono=.1, sobry=.5, py=.4)), (142, dict(boca='riso', sono=.35, sobry=.3, py=.4))); h.pisca(14, 40, z+24, 118); h.assa(fi); s.BD = Balde(False)
        s.C = girando((0, (P.x, P.y), 3.2, 30, .70, (-.38, 1.0, 1.15), 22), (z, (P.x, P.y), 2.5, 14, .85, (-.25, .9, 1.02), 24), (112, (P.x, P.y), 2.8, -6, .75, (-.10, 1.1, 1.22), 23, 's'), (fi, (P.x, P.y), 3.4, -20, .55, (.10, 1.5, 1.60), 22, 's'))
    def folha(s): return [('nina', s.F)]
    def poe(s, f): s.F.pose(f); s.BI.pose(f, **G7); bpy.context.view_layer.update(); m = (palma(s.NI, 0)+palma(s.NI, 1))/2; k = sua_((f-118)/10); s.BD.poe(m.lerp(V((s.P.x+.02, s.P.y-.42, 0)), max(k, 0))-V((0, 0, .16*(1-k)+0*k)), (0, 0, 1)); s.BD.cheio(False)
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, boca=s.b, nariz=s.na, balde=s.BD.raiz.matrix_world.translation, lombo=(1.2, 7.2, 3.0))
# ---------------------------------------------------------------- 4. "Ela não matou o dragão." "Limpei.": 13,1 a 16,8 s
class PlanoLimpei(Plano):
    """bate uma luva na outra, olha para o bicho limpo dormindo, olha para nós"""
    n = 111; T0 = 13.1; roda = RODA3
    def monta(s):
        fi = s.n+4; D = s.D = dragao_cel.Dragao(); D.luz(); s.BI = dorme(D, s.n); s.BI.pose(0, **G7); bpy.context.view_layer.update(); s.b, s.na, _ = D.ponta(); NI = s.NI = nina(); luz_gente(); P = s.P = V((-.30, 1.75, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=4.); h.pes('E', ((P.x-.14, P.y), -14)); h.pes('D', ((P.x+.13, P.y+.04), 24)); b = (10, 18, 26)
        h.col('quad', (0, (.02, 0, -.02)), (34, (.02, 0, -.02)), (44, (-.03, 0, -.03), 's'), (66, (-.03, 0, -.02)), (74, (0, 0, -.035), 's'), (82, (0, 0, -.012), 's'), (fi, (0, 0, -.015))); h.col('tronco', (0, (6, 0, 0)), (28, (6, 0, 0)), (44, (0, 0, 24), 's'), (60, (0, 0, 24)), (74, (0, 0, 0), 's'), (84, (-4, 0, 0), 's'), (fi, (-4, 0, 0))); h.col('cab', (0, (12, 0, 0)), (28, (12, 0, 0)), (42, (-2, 4, 48), 's'), (60, (-2, 5, 48)), (72, (4, 0, 0), 's'), (80, (-4, -6, 0), 's'), (fi, (-4, -7, 0)))
        bE, bD = [(0, (40, 6, 20, 78))], [(0, (40, 6, 20, 78))]
        for i, q in enumerate(b): u = 1 if i % 2 else -1; bE += [(q-4, (46+7*u, 24, 10, 70), 's'), (q, (42+4*u, 0, 24, 76), 'a')]; bD += [(q-4, (46-7*u, 24, 10, 70), 's'), (q, (42-4*u, 0, 24, 76), 'a')]
        h.col('brE', *bE, (40, (10, 16, 0, 26), 's'), (fi, (10, 16, 0, 26))); h.col('brD', *bD, (42, (22, 52, -46, 98), 's'), (fi, (22, 52, -46, 98))); h.col('deE', (0, 'aberta'), (34, 'aberta'), (42, 'solta')); h.col('deD', (0, 'aberta'), (34, 'aberta'), (42, .8)); s.bt = b
        h.rosto((-99, dict(boca='traco', sono=.45)), (38, dict(boca='torta', sono=.45, px=.5)), (68, dict(boca='traco', sono=.45, sobry=.1)), (98, dict(boca='torta', sono=.5, sobry=(-.1, .5)))); h.pisca(32, 64, 100); h.fala(DB.bocas('nina', DB.PARTE4, s.T0, s.n, 'fala', 'torta')); h.assa(fi)
        s.C = girando((0, (P.x, P.y), 2.75, -30, 1.10, (.05, 2.0, 1.18), 23), (44, (P.x, P.y), 2.6, -12, 1.15, (.10, 2.0, 1.20), 23), (74, (P.x, P.y), 2.1, 4, 1.28, (-.12, 1.8, 1.32), 24, 's'), (fi, (P.x, P.y), 1.75, 14, 1.32, (-.20, 1.8, 1.38), 25, 's'))
    def folha(s): return [('nina', s.F)]
    def poe(s, f): s.F.pose(f); s.BI.pose(f, **G7); bpy.context.view_layer.update()
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, mao=(palma(s.NI, 0)+palma(s.NI, 1))/2, boca=s.b, nariz=s.na)
# ---------------------------------------------------------------- 5. os dois poderes: 16,8 a 23,0 s
class PlanoPoderes(Plano):
    """do peito do bicho saem duas luzes; dão a volta nela e param uma em cada mão"""
    n = 186; T0 = 16.8; roda = RODA3; cor_brasa = '#ffb050'; brasa = tuple(range(20, 186)); SAI = 22; CHEGA = 84
    def monta(s):
        a, c = s.SAI, s.CHEGA; fi = s.n+4; D = s.D = dragao_cel.Dragao(); D.luz(); s.BI = dorme(D, s.n); s.BI.pose(0, **G7); bpy.context.view_layer.update(); s.b, s.na, _ = D.ponta(); NI = s.NI = nina(); luz_gente(); P = s.P = V((-.10, .95, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=0.); h.pes('E', ((P.x-.15, P.y), -16)); h.pes('D', ((P.x+.15, P.y+.02), 18))
        h.col('quad', (0, (0, 0, -.015)), (a+10, (0, .02, -.03), 's'), (c, (0, 0, -.03)), (c+6, (0, 0, -.055), 'd'), (c+18, (0, 0, -.02), 's'), (128, (-.03, 0, -.02), 's'), (156, (.03, 0, -.02), 's'), (fi, (0, 0, -.02), 's')); h.col('tronco', (0, (0, 0, 14)), (a+14, (-4, 0, 26), 's'), (52, (-6, 0, 10)), (c-8, (-4, 0, -14), 's'), (c+4, (0, 0, 0), 's'), (128, (2, 0, -10), 's'), (156, (2, 0, 10), 's'), (fi, (0, 0, 0), 's'))
        h.col('cab', (0, (0, 0, 30)), (a+12, (-12, 0, 58), 's'), (50, (-26, 0, 10), 's'), (68, (-14, 0, -40), 's'), (c+4, (0, 0, -20), 's'), (108, (4, 0, 26), 's'), (128, (6, 0, -32), 's'), (142, (6, 0, -32)), (156, (6, 0, 32), 's'), (168, (6, 0, 32)), (fi, (0, -6, 0), 's'))
        for q, l in (('E', 0), ('D', 1)): h.col('br'+q, (0, (8, 14, 0, 24)), (56, (12, 16, 0, 30)), (c-4+2*l, (34, 38, 0, 88), 's'), (c+5+2*l, (28, 38, 0, 84), 'd'), (c+16, (36, 40, 0, 90), 's'), (128, (30 if l else 44, 42, 0, 90), 's'), (156, (44 if l else 30, 42, 0, 90), 's'), (fi, (38, 42, 0, 92), 's')); h.col('mu'+q, (0, (0, 0, 0)), (56, (0, 0, 0)), (c, (0, 0, 80 if q == 'E' else -80), 's')); h.col('de'+q, (0, 'solta'), (56, 'solta'), (c-2, 'aberta'))
        h.rosto((-99, dict(boca='traco', sono=.35, px=.4)), (a+8, dict(boca='o', sono=.05, sobry=.45, px=.5)), (c+8, dict(boca='traco', sono=.1, sobry=.4, px=-.4)), (106, dict(boca='traco', sono=.15, sobry=.3, px=.4)), (126, dict(boca='traco', sono=.3, sobry=(.3, -.2), px=-.6)), (154, dict(boca='traco', sono=.3, sobry=(-.2, .3), px=.6)), (172, dict(boca='torta', sono=.4))); h.pisca(14, 66, 104, 150, 170); h.assa(fi)
        s.C = girando((0, (P.x, P.y), 3.5, -26, 1.0, (.25, 1.8, 1.50), 23), (50, (P.x, P.y), 3.3, 8, .95, (.10, 1.4, 1.55), 23), (c+6, (P.x, P.y), 2.75, 22, 1.10, (-.05, 1.1, 1.32), 24, 's'), (130, (P.x, P.y), 2.55, 2, 1.15, (-.10, 1.0, 1.32), 24), (fi, (P.x, P.y), 2.7, -16, 1.10, (-.10, 1.0, 1.32), 24))
    def folha(s): return [('nina', s.F)]
    def orbes(s, f):
        """onde estão as duas luzes (fogo na mão direita dela, asas na esquerda)"""
        a, c = s.SAI, s.CHEGA; u = max(0., min(1., (f-a)/(c-a))); e = u*u*(3-2*u); R = []
        for i, l in ((1, -1), (0, 1)): m = palma(s.NI, i)+V((0, -.02, .20+.015*math.sin(f*.13+i*2))); o = V((.9, 4.6, 1.3)); an = l*(1-e)*3.6+(-PI/2 if 0 else 0); g = o.lerp(m, e)+V((math.sin(PI*e)*l*1.15*math.cos((1-e)*2.2), -math.sin(PI*e)*.35, math.sin(PI*min(1, e*1.15))*1.05 if e < .87 else math.sin(PI*min(1, e*1.15))*1.05)); R.append(g if u < 1 else m)
        return R
    def poe(s, f): s.F.pose(f); s.BI.pose(f, **G7); bpy.context.view_layer.update(); s.o = s.orbes(f)
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, fogo=s.o[0], asas=s.o[1], nariz=s.na, boca=s.b)
    def luz_brasa(s, f): return s.o[0].lerp(s.o[1], .3)+V((0, -.05, .05)), 26.*min(1, max(0, (f-s.SAI)/8))
# ---------------------------------------------------------------- 6. o preço do fogo: 23,0 a 26,95 s
class PlanoLadoA(Plano):
    """a mão em chamas encosta na grade, o ferro derrete e escorre; atrás dela o saco com tudo o que juntou pega fogo"""
    n = 119; T0 = 23.0; roda = RODA3; cor_brasa = '#ff7a22'; brasa = tuple(range(0, 119)); PEGA = 66
    def monta(s):
        portal(s.p); s.D = None; NI = s.NI = nina(); luz_gente(); s.GR = Grade(); fi = s.n+4; g = s.PEGA; P = s.P = V((-.15, PY+.62, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=0.); h.pes('E', ((P.x-.12, P.y-.02), -14), (g+6, g+14, (P.x-.20, P.y+.05), -60, .06)); h.pes('D', ((P.x+.14, P.y+.16), 26), (g+2, g+10, (P.x+.16, P.y+.12), -20, .06))
        h.col('quad', (0, (0, 0, -.03)), (10, (0, -.03, -.05), 's'), (g-4, (0, -.02, -.05)), (g+10, (0, .06, -.06), 's'), (fi, (0, .06, -.05))); h.col('tronco', (0, (4, 0, -6)), (10, (10, 0, -16), 's'), (g-4, (9, 0, -14)), (g+12, (0, 0, 46), 's'), (fi, (4, 0, 50))); h.col('cab', (0, (0, 0, 0)), (12, (4, -5, 6), 's'), (g-4, (2, -5, 6)), (g+10, (-4, 0, 62), 's'), (fi, (2, 0, 64)))
        h.col('brD', (0, (40, 20, 0, 80)), (10, (92, 4, 8, 14), 's'), (g-2, (90, 4, 8, 16)), (g+14, (120, 50, 20, 96), 's'), (fi, (124, 48, 20, 100))); h.col('brE', (0, (10, 16, 0, 30)), (g, (14, 18, 0, 34)), (g+13, (118, 50, 20, 98), 's'), (fi, (122, 48, 20, 102))); [h.col(k, (0, 'aberta' if k == 'deD' else 'solta'), (g, 'aberta')) for k in ('deE', 'deD')]
        h.rosto((-99, dict(boca='torta', sono=.4)), (g+3, dict(boca='o', sono=0., sobry=.4, px=.5)), (g+14, dict(boca='grito', sono=0., sobry=.5, olho=1.15, px=.4))); h.pisca(20, 48, g+2); h.assa(fi); s.SA = Saco(); s.BD = Balde(False); s.L = V((.30, PY+2.0, 0))
        c = (.10, PY+1.1); s.C = girando((0, c, 3.4, 132, 1.10, (0, PY+.75, 1.25), 23), (g-6, c, 3.4, 118, 1.0, (.08, PY+.95, 1.15), 23), (g+20, c, 3.7, 112, .90, (.12, PY+1.25, 1.05), 22, 's'), (fi, c, 3.7, 120, .90, (.12, PY+1.25, 1.05), 22))
    def folha(s): return [('nina', s.F)]
    def desce(s, f): return max(0., min(1., (f-26)/62.))**1.4
    def poe(s, f): s.F.pose(f); s.GR.sobe(-2.6*s.desce(f)); L = s.L; s.SA.poe(L+V((0, 0, .44)), (0, 0, 1)); s.BD.poe(L+V((.42, .22, 0)), (0, 0, 1)); s.BD.cheio(False); bpy.context.view_layer.update(); s.m = palma(s.NI, 1)
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, mao=s.m, saco=s.L+V((0, 0, .25)), **{f'b{i}': (x, PY, max(.02, 2.9-2.9*s.desce(f)*1.05)) for i, x in enumerate(np.linspace(-1.25, 1.25, 6))})
    def luz_brasa(s, f): u = max(0, min(1, (f-s.PEGA)/8)); return V((-.05, PY+.35, .8)).lerp(s.L+V((-.1, -.2, .9)), u*.7), 40.*(.9+.1*math.sin(f*1.2))*(1+.6*u)
# ---------------------------------------------------------------- 7. o preço das asas: 26,95 a 30,95 s
class PlanoLadoB(Plano):
    """do lado de fora: ela sobe por cima do muro de asas abertas; o Valente, que dava entrevista, vira a cabeça; os celulares sobem"""
    n = 120; T0 = 26.95; roda = (0, -5.2, 7.5); VE = 66
    def monta(s):
        portal(s.p); s.D = None; fi = s.n+4; v = s.VE; VA = s.VA = valente(); Q = V((.52, PY-1.55, 0)); q = s.G_ = Folha(VA, lugar=tuple(Q), giro=10.); q.pes('E', ((Q.x-.14, Q.y), -8)); q.pes('D', ((Q.x+.14, Q.y+.03), 24), (v+6, v+15, (Q.x+.10, Q.y+.16), 80, .06))
        q.col('quad', (0, (0, 0, -.015)), (v, (0, 0, -.02)), (v+12, (0, .05, -.05), 's'), (fi, (0, .04, -.04))); q.col('tronco', (0, (-4, 0, 0)), (30, (-5, 4, -8), 's'), (v, (-4, 0, 0)), (v+14, (-10, 0, 44), 's'), (fi, (-12, 0, 46))); q.col('cab', (0, (-4, 5, 0)), (30, (-6, -6, -6), 's'), (v-2, (-4, 5, 0), 's'), (v+10, (-30, 0, 60), 's'), (fi, (-34, 0, 62)))
        q.col('brE', (0, (22, 50, -46, 98)), (fi, (22, 50, -46, 98))); q.col('brD', (0, (60, 30, -10, 92)), (24, (74, 36, -10, 70), 's'), (44, (58, 28, -10, 94), 's'), (v, (66, 34, -10, 80), 's'), (v+16, (20, 20, 0, 30), 's'), (fi, (18, 20, 0, 28))); q.col('deE', (0, .8)); q.col('deD', (0, 'aberta')); q.rosto((-99, dict(boca='riso', sobry=.35)), (v, dict(boca='traco', sobry=.2)), (v+8, dict(boca='o', sobry=.6, sono=0., olho=1.15, py=-.5))); q.fala([(i, ('fala', 'riso', 'o', 'riso')[(i//4) % 4] if i < v-3 else None) for i in range(6, v+1, 4)]); q.pisca(18, 50, v+2); q.assa(fi)
        NI = s.NI = nina(); luz_gente(); h = s.F = Folha(NI, lugar=(-.35, PY+.30, 1.6), giro=-8.); h.pes('E', ((-.47, PY+.3), 0)); h.pes('D', ((-.23, PY+.3), 0)); h.col('ar', (0, 1.)); h.col('voE', (0, (-.07, .10, -.02, 30)), (fi, (-.07, .10, -.02, 30))); h.col('voD', (0, (.08, -.14, .10, -10)), (fi, (.08, -.14, .10, -10)))
        z = lambda f: (0, .9, 2.3, 3.3, 3.65, 3.75, 3.8)[f]; h.col('lugar', (0, (-.35, PY+.35, 1.5)), (18, (-.35, PY+.30, 2.3)), (40, (-.38, PY+.05, 3.55)), (62, (-.42, PY-.15, 4.10), 's'), (90, (-.45, PY-.25, 4.05)), (fi, (-.50, PY-.40, 4.30), 's')); h.col('giro', (0, (-8.,)), (fi, (6.,))); h.col('tronco', (0, (10, 0, 0)), (50, (4, 0, 0)), (v+20, (12, 0, 6), 's'), (fi, (12, 0, 6))); h.col('cab', (0, (-24, 0, 0)), (48, (-14, 0, 0)), (v+8, (10, 0, 16), 's'), (fi, (18, 0, 18)))
        for c, l in (('E', 0), ('D', 1)): h.col('br'+c, (0, (30, 40, 0, 40)), (20, (10, 70, 0, 20), 's'), (62, (6, 62, 0, 24)), (v+20, (40, 60, 0, 60), 's'), (fi, (44, 60, 0, 62))); h.col('de'+c, (0, 'aberta'))
        h.rosto((-99, dict(boca='riso', sono=.1, sobry=.4)), (v+10, dict(boca='traco', sono=0., sobry=.4, py=.6)), (v+30, dict(boca='dentes', sono=0., sobry=.5, py=.6))); h.pisca(30, v+8); h.assa(fi); s.AS = Asas()
        c = (.05, PY-1.2); s.C = girando((0, c, 4.4, -24, .90, (.12, PY-.5, 2.05), 20), (60, c, 4.4, -6, .75, (.05, PY-.5, 2.90), 21), (v+16, c, 4.7, 6, .70, (.05, PY-.6, 2.85), 21, 's'), (fi, c, 4.5, 16, .75, (.05, PY-.6, 2.95), 21))
    def folha(s): return [('nina', s.F), ('valente', s.G_)]
    def poe(s, f): s.F.pose(f); s.G_.pose(f); bpy.context.view_layer.update(); s.AS.poe(costas(s.NI, float(s.F.Y[f]['giro']), -.12), 18+34*math.sin(f*.40))
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, valente=s.VA.cb.matrix_world.translation)
# ---------------------------------------------------------------- 8. a escolha: 30,95 a 37,6 s
class PlanoEscolha(Plano):
    """ela mostra uma mão, mostra a outra, e estende as duas para quem assiste"""
    n = 200; T0 = 30.95; roda = RODA3; cor_brasa = '#ffb050'; brasa = tuple(range(0, 200)); F1, A1 = 30, 50
    def monta(s):
        fi = s.n+4; a, b = s.F1, s.A1; D = s.D = dragao_cel.Dragao(); D.luz(); s.BI = dorme(D, s.n); s.BI.pose(0, **G7); bpy.context.view_layer.update(); s.b, s.na, _ = D.ponta(); NI = s.NI = nina(); luz_gente(); P = s.P = V((-.10, .95, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=0.); h.pes('E', ((P.x-.15, P.y), -16)); h.pes('D', ((P.x+.15, P.y+.02), 18))
        h.col('quad', (0, (0, 0, -.02)), (a, (.04, 0, -.03), 's'), (b, (-.04, 0, -.03), 's'), (76, (0, -.02, -.02), 's'), (120, (.02, -.02, -.02), 's'), (160, (-.02, -.02, -.02), 's'), (fi, (0, -.02, -.02), 's')); h.col('tronco', (0, (0, 0, 0)), (a, (3, -4, 12), 's'), (b, (3, 4, -12), 's'), (78, (6, 0, 0), 's'), (120, (6, 0, 4), 's'), (160, (6, 0, -4), 's'), (fi, (6, 0, 0), 's')); h.col('cab', (0, (0, -6, 0)), (a-4, (0, 0, 0), 's'), (a+6, (2, 6, -14), 's'), (b+6, (2, -6, 14), 's'), (78, (-2, -7, 0), 's'), (120, (-2, 5, 0), 's'), (160, (-2, -6, 0), 's'), (fi, (-2, -6, 0)))
        h.col('brD', (0, (38, 42, 0, 92)), (a-2, (38, 42, 0, 92)), (a+5, (76, 36, 0, 60), 's'), (b-2, (74, 36, 0, 62)), (b+8, (40, 44, 0, 92), 's'), (78, (62, 40, 0, 72), 's'), (104, (62, 40, 0, 72)), (118, (74, 36, 0, 58), 's'), (142, (50, 42, 0, 84), 's'), (166, (74, 36, 0, 58), 's'), (fi, (62, 40, 0, 72), 's')); h.col('brE', (0, (38, 42, 0, 92)), (b-4, (36, 44, 0, 94)), (b+4, (76, 36, 0, 60), 's'), (78, (62, 40, 0, 72), 's'), (104, (62, 40, 0, 72)), (118, (50, 42, 0, 84), 's'), (142, (74, 36, 0, 58), 's'), (166, (50, 42, 0, 84), 's'), (fi, (62, 40, 0, 72), 's'))
        [h.col('mu'+q, (0, (0, 0, 80 if q == 'E' else -80))) for q in 'ED']; [h.col('de'+q, (0, 'aberta')) for q in 'ED']; h.rosto((-99, dict(boca='traco', sono=.4)), (20, dict(boca='torta', sono=.35, sobry=(-.1, .4))), (66, dict(boca='torta', sono=.4, sobry=(-.1, .5)))); h.pisca(16, 44, 72, 116, 158); h.fala(DB.bocas('nina', DB.PARTE4, s.T0, s.n, 'fala', 'torta')); h.assa(fi)
        s.C = girando((0, (P.x, P.y), 2.7, -14, 1.15, (-.10, 1.0, 1.42), 24), (64, (P.x, P.y), 2.5, 6, 1.18, (-.10, 1.0, 1.42), 24), (fi, (P.x, P.y), 2.75, -8, 1.10, (-.10, 1.0, 1.46), 24))
    def folha(s): return [('nina', s.F)]
    orbes = PlanoPoderes.orbes; SAI, CHEGA = -99, -50; poe = PlanoPoderes.poe
    def camera(s, f): return v_giro(s.C.em(f), f)
    marca = PlanoPoderes.marca
    def luz_brasa(s, f): return s.o[0].lerp(s.o[1], .3)+V((0, -.05, .05)), 26.
P4 = dict(bolha=PlanoBolha, escorrega=PlanoEscorrega, naovoltou=PlanoNaoVoltou, limpei=PlanoLimpei, poderes=PlanoPoderes, ladoa=PlanoLadoA, ladob=PlanoLadoB, escolha=PlanoEscolha)
