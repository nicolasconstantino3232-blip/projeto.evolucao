"""OS PLANOS DA ABERTURA, um por imagem do narrador. Cada gesto é desenhado em desenho.py; quadros contados do começo do plano."""
from palco import *; PI = math.pi; import boca_cel as BC, dublagem as DB
def cam(*K): return Coluna([(k[0], (*k[1], *k[2], k[3]), k[4] if len(k) > 4 else 'c') for k in K])
def v3(q): return V(q[:3]), V(q[3:6]), float(q[6])
def girando(*K):
    """câmera que dá a volta. chave = (quadro, centro xy, raio, graus, altura, alvo xyz, lente[, modo]); 0 grau = de frente (lado -y), + = câmera vai para a direita. a volta é na curva, não na reta"""
    return Coluna([(k[0], (*k[1], k[2], k[3], k[4], *k[5], k[6]), k[7] if len(k) > 7 else 'c') for k in K])
def v_giro(q, f=0., mao=1.):
    """lugar na curva + balanço de quem segura a câmera + inclinação leve para o lado da curva"""
    a = float(q[3])*G; w = lambda k, p: mao*(math.sin(f*k+p)+.5*math.sin(f*k*2.3+p*1.7)); de = V((q[0]+q[2]*math.sin(a), q[1]-q[2]*math.cos(a), q[4])); return de+V((.011*w(.11, 0), 0, .010*w(.13, 1.))), V(q[5:8])+V((.014*w(.12, 2.), 0, .012*w(.10, .6))), float(q[8]), .010*w(.09, 1.4)
palma = lambda h, i: h.maos[i][0].matrix_world@V((0, 0, .062))   # meio da mão: 0 = E, 1 = D
# ---------------------------------------------------------------- 1. dentro da boca: 0,0 a 3,1 s · "Essa é a Nina, escovando o dente de um dragão."
class DentroDaBoca(Plano):
    n = 93; chaves = 1
    def monta(s):
        s.B = BC.Boca(4.6, z0=.20, z1=1.96); s.B.escovado('cima', 6); [setattr(o, 'hide_render', True) for o in s.B.o if o.name.startswith('bd_baba')]; s.NI = nina(); luz_gente(); s.ES = BC.Escovao(); C_ = BC.Escovao.COMP; h = s.F = Folha(s.NI, lugar=(-.17, 5.24, 0), giro=6.)
        s.C = girando((0, (-.02, 5.0), 1.46, 9, 1.30, (.03, 5.0, 1.50), 23), (46, (-.02, 5.1), 1.92, -2, 1.42, (.03, 5.2, 1.40), 23., 's'), (70, (-.02, 5.2), 2.78, -5, 1.26, (.0, 5.2, 1.22), 18.5, 's'), (92, (-.02, 5.2), 2.98, 3, 1.10, (.0, 5.2, 1.20), 18., 'd'))
        # a escova: (base, por onde o cabo passa). o dente vai de z 1,92 (gengiva) a 1,26 (ponta)
        def k(f, b, t, m='c'): b, t = V(b), V(t); return (f, 'mundo', b, b+(t-b).normalized()*C_, m)
        alto, baixo = ((.126, 4.55, 1.61), (-.17, 4.83, 1.21)), ((.158, 4.57, 1.37), (-.15, 4.82, 1.06)); va = [k(-20, *alto), k(0, *alto)]; q, t, cb, X = [(-20, (.0, 0, -.02))], [(-20, (10, 2, -8))], [(-20, (-4, 6, -10))], []
        f = 0
        for i, (d, u) in enumerate(((6, 8), (6, 7), (5, 7))): # três escovadas largas: desce com o peso do corpo, sobe mais devagar
            z = .02*i; va += [k(f+d, (baixo[0][0], baixo[0][1], baixo[0][2]-z), baixo[1], 's'), k(f+d+u, (alto[0][0], alto[0][1], alto[0][2]-.03*i), alto[1], 's')]; q += [(f+d-1, (.012, 0, -.075)), (f+d+u-1, (-.004, 0, -.018))]; t += [(f+d, (17, 4, -13)), (f+d+u, (8, 1, -6))]; cb += [(f+d+2, (4, 4, -12)), (f+d+u+1, (-5, 7, -9))]; X.append(f+d//2); f += d+u
        for i in range(3): va += [k(f+3, (.166, 4.57, 1.33), (-.14, 4.82, 1.04), 'c'), k(f+6, (.150, 4.57, 1.44), (-.14, 4.82, 1.12), 'c')]; t += [(f+3, (15, 4, -12)), (f+6, (13, 3, -10))]; X.append(f+2); f += 6   # três curtinhas, de capricho, na ponta
        s.fim = f   # 57
        # afasta a escova, chega o rosto perto do dente, confere, e bate com o nó do dedo: toc
        va += [k(f+9, (-.42, 4.80, 1.56), (-.42, 4.90, 1.02), 's'), k(f+22, (-.45, 4.86, 1.52), (-.44, 4.93, 1.00), 's'), k(f+36, (-.45, 4.86, 1.53), (-.44, 4.93, 1.00), 's')]
        q += [(f+8, (-.005, 0, -.02)), (f+15, (.05, .0, -.045), 's'), (f+27, (.045, 0, -.04)), (f+34, (.0, 0, -.015), 's')]; t += [(f+7, (6, 0, 2)), (f+15, (21, 9, 6), 's'), (f+26, (19, 8, 5)), (f+33, (5, 0, 0), 's')]; cb += [(f+8, (0, 2, -16)), (f+15, (-6, 13, -26), 's'), (f+25, (-5, 12, -25)), (f+31, (4, 0, -6), 's')]
        h.col('quad', *q).col('tronco', *t).col('cab', *cb).vara(*va); h.prende('E', -40, 999, .40); h.prende('D', -40, f+2, .60, folga=6)
        h.col('brE', (0, (70, 8, 30, 70))); h.col('brD', (0, (60, 4, 30, 80)), (f+4, (52, 10, 24, 74)), (f+12, (74, 10, 6, 84), 's'), (f+15, (92, 4, 4, 58), 's'), (f+17, (99, 3, 4, 46), 'a'), (f+20, (90, 5, 4, 60), 'd'), (f+22, (99, 3, 4, 46), 'a'), (f+26, (88, 6, 6, 66), 'd'), (f+36, (40, 10, 20, 96), 's')); h.col('deE', (0, 'cabo')); h.col('deD', (0, 'cabo'), (f+3, 'cabo'), (f+9, .5), (f+14, 'punho'), (f+27, 'punho'), (f+34, .45))
        h.pes('E', ((-.27, 5.20), -6.)); h.pes('D', ((-.05, 5.32), 22.)); b_ = dict(boca='traco', sono=.42); h.rosto((-99, dict(b_, px=.5, py=.4)), (40, dict(boca='torta', sono=.30, px=.5, py=.2, sobr=.2)), (f+9, dict(boca='traco', sono=.12, px=.9, py=.2, sobry=.35)), (f+27, dict(boca='traco', sono=.46, px=0., py=0.))); h.pisca(22, f+5, f+28); s.toques = (f+17, f+22); s.escova = X; h.assa(s.n+4)
    def folha(s): return [('nina', s.F)]
    def limpo(s, f): return min(1.15, max(0., (f-2)/s.fim*1.05))
    def poe(s, f):
        s.F.pose(f); b, p = s.F.vr; b1 = s.F.Y[max(0, f-1)]['_vara'][0]; perto = max(0., 1-abs(b.x-.142)/.14); s.ES.poe(b, p, (1, -.10, 0), perto, max(-1, min(1, -(b.z-b1.z)*9))*perto); s.B.limpa(s.limpo(f))
    def camera(s, f): return v_giro(s.C.em(f), f, .5)
    def marca(s, f): b, p = s.F.vr; return dict(escova=b, mao=palma(s.NI, 1), cab=s.NI.cb.matrix_world.translation, dente=(.142, 4.60, 1.55), ponta=(.142, 4.60, 1.27))
# ---------------------------------------------------------------- 2. o bicho inteiro: 3,1 a 5,25 s · "Calma. Ele tá morto."
import prova_cena as PC
def abre_pata(fx, lado, graus):
    """gira o braço inteiro em volta do ombro, de pé: a pata anda para o lado e continua na mesma altura do chão"""
    from mathutils import Euler; Z = Matrix.Rotation(graus*G, 3, 'Z'); r = dict(fx)
    for k, v in fx.items():
        if '.'+lado not in k: continue
        X = Euler(v).to_matrix(); r[k] = tuple((Z@X if 'upper_arm' in k else Z@X@Z.transposed()).to_euler())
    return r
G7 = dict(esc=7.5); FIXO = abre_pata({k: tuple(math.radians(x) for x in v) for k, v in PC.PATA.items()}, 'R', -22.); POSB = (.95, 9.6, -1.64)
AGACHA = {'DEF-thigh.L_0112': (-72, 0, 8), 'DEF-shin.L_0114': (79, 0, 0), 'DEF-foot.L_0116': (-54, 0, 0), 'DEF-toe.L_0118': (44, 0, 0), 'DEF-thigh.R_0132': (-72, 0, -8), 'DEF-shin.R_0134': (79, 0, 0), 'DEF-foot.R_0136': (-42, 0, 0), 'DEF-toe.R_0138': (33, 0, 0)}; FIXO.update({k: tuple(math.radians(x) for x in v) for k, v in AGACHA.items()}); RABO = dict(r0=(17, 0, 0), r3=(-2, 0, 0), r6=(-19, 0, 0))   # patas de trás dobradas e rabo deitado, calculados para pisar no chão com o corpo nessa altura   # dragão do tamanho certo para caber gente na boca
PRANCHA = dict(p0=98, p1=26, p2=-22, p3=-62, cab=-94, queixo=36)   # pescoço esticado, queixo no chão
class Lingua:
    """língua de bicho morto: sai da boca, dobra no lábio e deita no chão"""
    def __init__(s, d, lado=-1):
        a, b, c = d.queixo(.35), d.queixo(.62), d.queixo(.86); f = (c-a); f.z = 0; f.normalize(); l = f.cross(V((0, 0, 1)))*lado; z0 = .05; P = [a+V((0, 0, .10)), b+V((0, 0, .12)), c+V((0, 0, .11)), c+f*.16+l*.05+V((0, 0, .02)), V((*(c+f*.30+l*.14).xy, z0)), V((*(c+f*.52+l*.30).xy, z0)), V((*(c+f*.62+l*.52).xy, z0))]
        s.o = tubo_('lingua', P, [.13, .15, .15, .14, .15, .13, .04], tinta2('lingua', '#e2687a', '#9a5a86'), 14, 34, .010, None, .30)
def bicho_morto(D, fim):
    B = FolhaBicho(D, pos=POSB, giro=-2., parado=40., fixo=FIXO); [B.col(k, (0, (v, 0, 0))) for k, v in PRANCHA.items()]; B.col('olhos', (0, 0.)); B.col('asaE', (0, (22, 30, 0))).col('asaD', (0, (22, -30, 0))).col('r0', (0, RABO['r0'])).col('r3', (0, (-2, 0, 14))).col('r6', (0, RABO['r6'])); return B
class BichoMorto(Plano):
    n = 64
    def monta(s):
        D = s.D = dragao_cel.Dragao(); D.luz(); B = s.BI = bicho_morto(D, s.n); T1, T2 = 36, 45
        for t, e in ((T1, 1.), (T2, .7)): # a cabeça mole leva a pancada, afunda e volta balançando
            for k, a in (('cab', 5), ('queixo', -5), ('p3', 2)): v = PRANCHA[k]; B.col(k, (t, (v, 0, 0)), (t+2, (v+a*e, 0, a*.4*e), 'D'), (t+5, (v-a*.35*e, 0, -a*.2*e), 's'))
        [B.col(k, (T2+10, (PRANCHA[k], 0, 0), 's')) for k in ('cab', 'queixo', 'p3')]; B.assa(s.n+4); B.pose(0, **G7); bpy.context.view_layer.update(); b, na, _ = D.ponta(); s.LI = Lingua(D); s.na = na; print('nariz', na[:], 'boca', b[:], 'queixo', D.queixo()[:], flush=True)
        s.NI = nina(); luz_gente(); s.ES = BC.Escovao(); C_ = BC.Escovao.COMP; P = V((na.x-.98, na.y-.10, 0)); GI = 66.; s.P = P; h = s.F = Folha(s.NI, lugar=tuple(P), giro=GI); s.T1, s.T2 = T1, T2; fr = V((math.sin(GI*G), -math.cos(GI*G), 0)); la = V((-fr.y, fr.x, 0))
        at = lambda a, l, z: P+fr*a+la*l+V((0, 0, z))
        def k(f, b, t, m='c'): return (f, 'mundo', V(b), V(b)+(V(t)-V(b)).normalized()*C_, m)
        topo = na+V((-.03, -.02, .09)); desc = (at(.80, .06, 1.22), at(.45, .0, 1.12)); alto = (V((topo.x-.34, topo.y-.06, topo.z+.52)), at(.20, .0, 1.26)); bate = (topo, at(.24, -.02, 1.20))
        h.vara(k(-20, *desc), k(8, *desc), k(22, at(.66, .02, 1.38), at(.30, -.02, 1.12), 's'), k(T1-6, *alto, 's'), k(T1-3, V(alto[0])+V((-.03, 0, .03)), alto[1], 's'), k(T1, *bate, 'A'), k(T1+5, V((topo.x-.16, topo.y-.03, topo.z+.27)), at(.22, 0, 1.24), 'd'), k(T2, *bate, 'A'), k(T2+6, V((topo.x-.22, topo.y-.05, topo.z+.24)), at(.22, 0, 1.20), 'd'), k(s.n, at(.42, -.22, 1.42), at(.26, -.06, 1.04), 's'))
        h.prende('D', -40, 999, .62)
        h.col('quad', (-20, (0, 0, -.02)), (T1-5, (-.01, 0, -.006), 's'), (T1+2, (.02, -.05, -.05)), (T1+6, (.005, -.03, -.032)), (T2+2, (.02, -.05, -.045)), (T2+11, (0, 0, -.012), 's')); h.col('tronco', (-20, (6, 0, 4)), (10, (3, 0, -6), 's'), (T1-5, (-5, -3, -14), 's'), (T1+1, (15, 2, 9)), (T1+6, (8, 0, 1)), (T2+1, (15, 2, 8)), (T2+11, (2, 0, -10), 's'))
        h.col('cab', (-20, (6, 0, 6)), (3, (4, 0, 4)), (10, (0, 4, -52), 's'), (T1-6, (-2, 4, -50)), (T1, (4, 2, -44)), (T2+2, (4, 3, -46)), (T2+10, (2, 7, -58), 's')); h.col('brE', (-20, (10, 10, 8, 26)), (8, (6, 12, 8, 24)), (16, (28, 16, 6, 74), 's'), (T1-4, (22, 14, 6, 66)), (T1, (4, 16, 6, 40)), (T2+4, (10, 14, 8, 40)), (T2+13, (26, 30, -34, 92), 's')); h.col('muE', (0, (0, 0, 0)), (T2+4, (0, 0, 0)), (T2+13, (-28, 0, 40), 's')); h.col('deE', (0, .35), (12, .25), (16, 'aberta'), (T1-2, .4), (T2+4, .5), (T2+12, 'aberta')); h.col('deD', (0, 'cabo'))
        g = GI; h.pes('E', ((P+la*-.10+fr*-.02).xy[:], g-14)); h.pes('D', ((P+la*.10+fr*.05).xy[:], g+16)); h.rosto((-99, dict(boca='traco', sono=.40)), (6, dict(boca='traco', sono=.30, sobry=.15)), (T1-1, dict(boca='torta', sono=.34)), (T2+6, dict(boca='traco', sono=.48))); h.pisca(9, T1, T2+3); h.fala(DB.bocas('nina', DB.ABERTURA, 93/30, s.n, 'fala')); h.assa(s.n+4)
        ce_ = (na.x-.45, na.y+.3); s.C = girando((0, ce_, 2.30, -30, .72, (na.x-.42, na.y+.2, 1.08), 24), (32, ce_, 5.2, -8, 1.70, (na.x-.42, na.y+1.2, 1.74), 22., 's'), (s.n, ce_, 5.7, 14, 2.55, (na.x-.36, na.y+1.2, 1.66), 22., 'd'))
    def folha(s): return [('nina', s.F)]
    def poe(s, f): s.F.pose(f); s.ES.poe(*s.F.vr, (0, 0, -1)); s.BI.pose(f, **G7)
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): _, na, _ = s.D.ponta(); return dict(nariz=na, topo=na+V((-.03, -.02, .09)), corpo=(1.2, 7.6, 2.6))
# ---------------------------------------------------------------- 3. o olho: 5,25 a 6,9 s · "Por mais um minuto."
class Olho(Plano):
    """bem de perto no olho fechado: a pálpebra treme, abre uma fresta, procura, e fecha. é a pista de que ele volta"""
    n = 50; chaves = 1
    def monta(s):
        D = s.D = dragao_cel.Dragao(); D.luz(); B = s.BI = bicho_morto(D, s.n); s.OL = V((.71, 4.43, 1.50))
        B.col('olhos', (0, 0.), (13, 0., 'h'), (15, .16), (17, .04), (19, .10), (21, .42, 's'), (30, .38), (35, 0., 'a'), (s.n, 0.)); c = PRANCHA['cab']; q = PRANCHA['queixo']; B.col('cab', (12, (c, 0, 0)), (15, (c-1.0, 0, .8)), (18, (c+.3, 0, -.3)), (23, (c-2.4, 0, 1.2), 's'), (31, (c-2.2, 0, 1.2)), (39, (c, 0, 0), 's')); B.col('queixo', (12, (q, 0, 0)), (22, (q-2.5, 0, 0)), (34, (q, 0, 0), 's')); B.assa(s.n+4)
        import olho_cel; [setattr(o, 'hide_render', True) for o in D.m if len(o.data.vertices) == 514]; B.pose(0, **G7); bpy.context.view_layer.update(); s.OC = olho_cel.OlhoCel(D, s.OL+V((-.035, .0, .005)), (-.80, -.56, .10)); s.A = Coluna([(*k, 'c')[:3] for k in [(0, (0., 0., 0., 1., 0.)), (12, (0., 0., 0., 1., 0.), 'h'), (14, (.05, 0., 0., 1., .6)), (16, (0., 0., 0., 1., 1.)), (18, (.06, 0, 0, .9, .4)), (22, (.50, -.05, 0., .75, 0.), 's'), (25, (.52, -.05, 0, .55, 0)), (28, (.52, .30, -.04, .50, 0), 's'), (33, (.50, .32, -.04, .50, 0)), (38, (0., .32, -.04, .6, .8), 'a'), (43, (0., 0, 0, 1., 0.), 's')]])
        o = s.OL; s.C = girando((0, (o.x, o.y), 1.95, -72, o.z+.42, (o.x-.03, o.y+.05, o.z+.05), 32), (s.n, (o.x, o.y), 1.02, -36, o.z+.10, (o.x-.03, o.y+.05, o.z+.02), 35, 's'))
    def poe(s, f): s.BI.pose(f, **G7); a = s.A.em(f); s.OC.abre(*[float(x) for x in a])
    def camera(s, f): return v_giro(s.C.em(f), f, .5)
    def marca(s, f): return dict(olho=s.OL)
# ---------------------------------------------------------------- 4. o golpe em três cortes: 6,9 a 9,25 s · "Masmorra é assim: o herói mata o chefão,"
from movimento import corre, VEL_CORRIDA; from espada_cel import Espada
VIVO = dict(p0=6, p1=8, p2=2, p3=-14, cab=-26, queixo=8)   # pescoço em pé, encarando
def bicho_vivo(D, pos=POSB, giro=-2., **m): B = FolhaBicho(D, pos=pos, giro=giro, parado=40., fixo=FIXO); [B.col(k, (0, (v, 0, 0))) for k, v in dict(VIVO, **m).items()]; B.col('olhos', (0, 1.)); B.col('asaE', (0, (4, 4, 0))).col('asaD', (0, (4, -4, 0))); [B.col(k, (0, v)) for k, v in RABO.items()]; return B
def onda(B, f, dur, **K):
    """gesto do pescoço em corrente: a base sai primeiro, a cabeça chega por último. K = osso: graus (ou trio)"""
    for j, k in enumerate(('p0', 'p1', 'p2', 'p3', 'cab', 'queixo')):
        if k in K: v = K[k]; v = v if hasattr(v, '__len__') else (v, 0, 0); m = K.get('modo', 's'); at = j*.9; B.col(k, (f+at, B.C[k][-1][1] if hasattr(B, 'C') and k in B.C else (0, 0, 0)), (f+dur+at, v, m))
    return B
class GolpeCorre(Plano):
    """de trás do herói: ele pequeno, correndo; o bicho enorme abre a boca"""
    n = 26
    def monta(s):
        D = s.D = dragao_cel.Dragao(); D.luz(); B = s.BI = bicho_vivo(D); onda(B, 0, 9, p0=-6, p1=2, p2=-4, p3=-22, cab=-52, queixo=20); onda(B, 11, 7, p0=26, p1=14, p2=2, p3=-20, cab=-34, queixo=52); B.col('asaE', (9, (-6, -8, 0), 's'), (18, (12, 14, 0), 'd')).col('asaD', (9, (-6, 8, 0), 's'), (18, (12, -14, 0), 'd')); B.assa(s.n+4)
        s.VA = valente(); luz_gente(); s.ES = Espada(); s.y0 = -1.75
    def poe(s, f):
        s.BI.pose(f, **G7); k = corre(f+3); y = s.y0+f*VEL_CORRIDA; k.update(pos=(-.42+.012*f, y, k.get('pos', (0, 0, 0))[2]+.02), giro=PI-.06, rosto=dict(boca='grito'), pano=(.012*math.sin(f*.63-.8), .205+.010*math.sin(f*1.26-1.2), .020+.010*math.sin(f*1.26-.4))); s.VA.pose(**k); bpy.context.view_layer.update(); m = s.VA.maos[0][0].matrix_world; c = m@V((0, 0, .060)); d = V((.62, .34+.06*math.sin(f*.63), .52+.06*math.sin(f*1.26))).normalized(); s.ES.poe(c-d*.10, c+d, (-.25, -1, .55))
    def camera(s, f): y = s.y0+f*VEL_CORRIDA; u = f/s.n; e = u*u*(3-2*u); return V((-1.75+2.35*e, y-2.55-.15*e, .34+.42*e)), V((.05+.30*e, y+3.6, 1.62+.25*u)), 19.5, .07*math.sin(PI*u)
    def marca(s, f): b, na, _ = s.D.ponta(); return dict(boca=b, nariz=na, heroi=(-.42+.012*f, s.y0+f*VEL_CORRIDA, 0.), corpo=(1.0, 8.4, 2.2))
class GolpeSalto(Plano):
    """de lado e de baixo: ele cruza a tela na diagonal, a espada desce no 'mata'"""
    n = 22; HIT = 18
    def monta(s):
        H_ = s.HIT; D = s.D = dragao_cel.Dragao(); D.luz(); B = s.BI = bicho_vivo(D, p0=22, p1=12, p2=2, p3=-20, cab=-36, queixo=46); onda(B, 0, 13, p0=44, p1=20, p2=2, p3=-26, cab=-34, queixo=56); [B.col(k, (H_, v)) for k, v in (('p0', (46, 0, 0)), ('p1', (21, 0, 0)), ('cab', (-34, 0, 0)))]; [B.col(k, (H_+4, v, 'D')) for k, v in (('p0', (60, 0, -10)), ('p1', (30, 0, -10)), ('cab', (-20, 0, -26)))]; B.assa(s.n+4)
        VA = s.VA = valente(); luz_gente(); s.ES = Espada(); h = s.F = Folha(VA, lugar=(-2.4, 2.9, .2), giro=74.); C_ = Espada.COMP
        h.col('lugar', (-4, (-2.45, 2.75, .10)), (H_, (-.48, 3.05, 1.56), 'd'), (s.n, (-.24, 3.10, 1.41), 'c')); h.col('ar', (0, 1.)); h.pes('E', ((-2.4, 2.9), 100)); h.pes('D', ((-2.4, 2.8), 100))
        h.col('tronco', (-4, (-6, 0, 0)), (10, (-24, -4, -10), 's'), (H_, (36, 4, 12), 'a'), (s.n, (48, 5, 16), 'd')); h.col('cab', (-4, (-6, 0, -20)), (10, (6, 0, -34)), (H_, (-18, 0, -40)), (s.n, (-22, 0, -40))); h.col('voE', (-4, (-.10, .10, .10, 40)), (9, (-.11, .34, .34, 62), 's'), (H_, (-.12, .44, .20, 66)), (s.n, (-.12, .46, .16, 60))); h.col('voD', (-4, (.10, -.10, .16, 10)), (9, (.11, -.16, .46, 24), 's'), (H_, (.12, .10, .22, 40)), (s.n, (.12, .20, .14, 44)))
        def e(f, b, t, m='c'): b, t = V(b), V(t); return (f, 'corpo', b, b+(t-b).normalized()*C_, m)
        h.vara(e(-4, (0, -.10, .66), (.05, .70, 1.25)), e(10, (0, .02, .70), (.06, .95, .98), 's'), e(H_-3, (0, -.13, .64), (.02, -.03, 1.8), 'a'), e(H_, (0, -.29, .45), (0, -1.45, .38), 'l'), e(s.n, (0, -.26, .25), (0, -.72, -.85), 'd')); h.prende('D', -9, 99, .175); h.prende('E', -9, 99, .075); h.col('poE', (0, (-.85, .1, -.3))).col('poD', (0, (.85, .1, -.3))); h.col('vento', (0, (-.9, .15, .12))); h.rosto((-99, dict(boca='grito', sobry=-.3))); h.assa(s.n+4)
        s.C = girando((0, (-.10, 3.2), 5.6, -40, .42, (-.95, 3.5, 1.72), 25), (H_, (-.10, 3.2), 5.10, 2, 1.34, (.12, 3.4, 2.02), 25.5, 'c'), (s.n, (-.10, 3.2), 4.95, 12, 1.40, (.20, 3.4, 1.92), 25.5, 'c'))
    def folha(s): return [('valente', s.F)]
    def poe(s, f): s.F.pose(f); g, p = s.F.vr; s.ES.poe(g, p, (.17, -1, 0)); s.BI.pose(f, **G7)
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): _, na, _ = s.D.ponta(); g, p = s.F.vr; return dict(nariz=na, cabo=g, ponta=p, heroi=s.VA.cb.matrix_world.translation, golpe=g+(p-g)*.80, chao=(-.2, 3.4, 0))
    luzg = None; brasa = tuple(range(18, 22)); cor_brasa = '#ffd27a'
    def luz_brasa(s, f): g, p = s.F.vr; s.luzg = s.luzg or g+(p-g)*.8+V((0, -.35, .1)); return s.luzg, 260.*(1., .8, .5, .28)[min(3, f-18)]
class GolpeCai(Plano):
    """ele pousa de costas para o bicho; a cabeça desaba atrás, levanta poeira, e ele já está sorrindo para a câmera"""
    n = 23; BAQUE = 11
    def monta(s):
        q = s.BAQUE; D = s.D = dragao_cel.Dragao(); D.luz(); B = s.BI = bicho_vivo(D, p0=52, p1=24, p2=-4, p3=-34, cab=-50, queixo=30)
        for j, k in enumerate(('p0', 'p1', 'p2', 'p3', 'cab', 'queixo')): v = PRANCHA[k]; B.col(k, (q-1+(j == 5), (v, 0, 0), 'a'), (q+3, (v-(5 if j in (0, 4) else 0), 0, 0), 'd'), (q+7, (v, 0, 0), 'a'))
        B.col('olhos', (3, 1.), (9, 0.)); B.col('asaE', (2, (-10, -12, 0)), (q+3, (22, 30, 0), 'a')).col('asaD', (2, (-10, 12, 0)), (q+4, (22, -30, 0), 'a')); B.assa(s.n+4)
        VA = s.VA = valente(); luz_gente(); s.ES = Espada(); P = (-.62, .55, 0); h = s.F = Folha(VA, lugar=P, giro=14.); C_ = Espada.COMP; h.col('lugar', (-3, (-.50, 1.10, 1.15)), (4, P, 'a')); h.col('ar', (0, 1.), (3, 1.), (4, 0., 'l')); h.pes('E', ((-.92, .40), -8)); h.pes('D', ((-.36, .72), 40)); h.col('voE', (0, (-.26, .02, .16, 20)), (4, (-.30, -.12, 0, 0))); h.col('voD', (0, (.24, .20, .22, 40)), (4, (.26, .18, 0, 0)))
        h.col('quad', (0, (0, 0, -.06)), (4, (0, -.02, -.16)), (7, (.0, -.03, -.40), 'd'), (12, (0, -.02, -.34)), (s.n, (0, 0, -.07), 's')); h.col('tronco', (0, (8, 0, 6)), (4, (18, 0, 6)), (8, (38, 3, 4), 'd'), (13, (32, 2, 4)), (s.n, (-3, 0, -8), 's')); h.col('cab', (0, (0, 0, 0)), (8, (16, 0, 0)), (13, (-14, 0, -6)), (s.n, (4, 3, -4), 's'))
        def e(f, b, t, m='c'): b, t = V(b), V(t); return (f, 'corpo', b, b+(t-b).normalized()*C_, m)
        h.vara(e(-3, (.34, .10, .92), (.9, .7, .5)), e(4, (.44, .08, .62), (1.3, .55, .50)), e(9, (.46, .10, .46), (1.35, .50, .62), 'd'), e(14, (.44, .06, .56), (1.3, .35, .80)), e(s.n, (.33, -.10, .70), (.50, .55, 1.62), 's')); h.prende('D', -9, 99, .10); h.col('brE', (0, (-20, 40, 0, 40)), (4, (10, 40, 0, 30)), (8, (52, 12, 6, 34), 'd'), (13, (46, 14, 8, 40)), (s.n, (-8, 34, -30, 92), 's')); h.col('deE', (0, .3), (6, 'aberta'), (14, .5), (20, 'punho')); h.col('vento', (0, (-.30, .20, .16)), (8, (-.10, .14, .04)), (q+1, (-.12, .14, .04)), (q+4, (-.42, .10, .10), 'a'), (s.n, (-.20, .12, .04), 's')); h.rosto((-99, dict(boca='grito', sobry=-.3)), (6, dict(boca='traco', sobry=-.35)), (15, dict(boca='riso', sobry=.3))); h.assa(s.n+4)
        s.C = girando((0, (-.40, 1.2), 5.0, 24, .40, (-.02, 1.45, 1.46), 21), (11, (-.40, 1.2), 4.45, 11, .54, (-.20, 1.8, 1.26), 21.), (s.n, (-.40, 1.2), 3.90, -2, .78, (-.24, 2.0, 1.32), 21., 's'))
    def folha(s): return [('valente', s.F)]
    def poe(s, f): s.F.pose(f); g, p = s.F.vr; s.ES.poe(g, p, (-.3, -1, .2)); s.BI.pose(f, **G7)
    def camera(s, f): de, pa, le, ro = v_giro(s.C.em(f), f); t = f-s.BAQUE; a = .055*math.exp(-t/3.5) if t >= 0 else 0; return de, pa+V((a*math.sin(t*2.4), 0, a*math.cos(t*2.9))), le, ro+a*.5*math.sin(t*2.1)
    def marca(s, f): b, na, _ = s.D.ponta(); return dict(boca=b, nariz=na, queixo=s.D.queixo(), pes=(-.62, .55, 0), cab=s.VA.cb.matrix_world.translation)
    def frente(s): return [s.VA.raiz, s.ES.raiz]   # quem fica na frente da poeira do bicho
# ---------------------------------------------------------------- 5. prêmio e entrevista: 9,25 a 11,4 s · "pega o prêmio e vai dar entrevista."
from objetos_cel import *
class Premio(Plano):
    """peito para cima, bicho caído atrás. o saco cai na mão, os microfones brotam da borda, e a Nina passa ao fundo com a vassoura"""
    n = 65; chaves = 1
    def monta(s):
        D = s.D = dragao_cel.Dragao(); D.luz(); s.BI = bicho_morto(D, s.n); s.BI.assa(s.n+4); s.BI.pose(0, **G7); VA = s.VA = valente(); luz_gente(); P = (-.40, .55, 0); h = s.F = Folha(VA, lugar=P, giro=6.); h.pes('E', ((-.52, .50), -14)); h.pes('D', ((-.28, .60), 24)); q = 10; m = 34   # q = o saco bate na mão; m = microfones
        h.col('quad', (0, (0, 0, -.02)), (q, (.01, 0, -.012)), (q+3, (.012, 0, -.045), 'd'), (q+9, (0, 0, -.015), 's'), (m-4, (-.02, 0, -.012)), (m+4, (.03, 0, -.022), 's'), (s.n, (.025, 0, -.018))); h.col('tronco', (0, (-4, 0, 6)), (q, (-7, 0, 10)), (q+3, (0, 4, 8), 'd'), (q+10, (-5, 0, 4), 's'), (m-5, (-3, 0, 8)), (m+4, (-9, -4, -14), 's'), (s.n-14, (-9, -4, -13)), (s.n-6, (-6, -6, -10), 's'))
        h.col('cab', (0, (-16, 4, 10)), (q-1, (-18, 4, 14)), (q+4, (6, 2, 12), 'd'), (q+12, (0, 6, 2), 's'), (m-3, (0, 0, 10)), (m+5, (-6, -9, 4), 's'), (s.n-15, (-5, -10, 5)), (s.n-6, (-4, 9, -8), 's')); h.C['cab'] = [(k[0], (k[1][0], k[1][1], k[1][2]+max(0., 1-k[0]/s.n)*20), *k[2:]) for k in h.C['cab']]; h.C['tronco'] = [(k[0], (k[1][0], k[1][1], k[1][2]+max(0., 1-k[0]/s.n)*9), *k[2:]) for k in h.C['tronco']]; h.col('brD', (0, (62, 30, 10, 70)), (q-1, (74, 26, 14, 62), 's'), (q+2, (58, 24, 14, 66), 'd'), (q+7, (70, 24, 14, 74), 's'), (q+13, (62, 24, 14, 72)), (m-3, (58, 26, 14, 76)), (m+6, (46, 54, 10, 84), 's')); h.col('muD', (0, (-46, 0, 60)), (s.n, (-46, 0, 60))); h.col('deD', (0, 'aberta'), (q-1, 'aberta'), (q+2, .62), (s.n, .62))
        h.col('brE', (0, (-6, 26, -10, 84)), (q+4, (-6, 30, -14, 88)), (m-6, (-8, 28, -12, 88)), (m-1, (66, 28, -26, 92), 's'), (m+4, (82, 26, 0, 84), 's'), (m+9, (80, 26, -13, 88), 's'), (m+14, (82, 26, 0, 84), 's'), (m+19, (80, 26, -13, 88), 's'), (m+24, (82, 26, -1, 84), 's'), (s.n, (81, 26, -8, 86))); h.col('deE', (0, 'punho'), (m-6, .8), (m, 'aberta'), (s.n, 'aberta')); h.col('muE', (0, (0, 0, 0)), (m-3, (0, 0, 0)), (m+3, (-6, 0, 16), 's'), (m+8, (4, 0, -16), 's'), (m+13, (-6, 0, 16), 's'), (m+18, (4, 0, -16), 's'), (m+23, (-6, 0, 14), 's'), (s.n, (0, 0, 0))); h.col('vento', (0, (.05, .12, .0)), (30, (-.04, .16, .02)), (s.n, (.05, .12, 0))); h.rosto((-99, dict(boca='o', sobry=.3, py=.8)), (q+1, dict(boca='riso', sobry=.35)), (m-8, dict(boca='traco', sobry=.2, px=.8)), (m+2, dict(boca='riso', sobry=.4)), (s.n-13, dict(boca='fala', sobry=.3)), (s.n-9, dict(boca='riso', sobry=.35)), (s.n-6, dict(boca='fala', sobry=.3))); h.pisca(q+12, m-1); h.fala(DB.bocas('valente', DB.ABERTURA, 518/30, s.n)); h.assa(s.n+4)
        s.SA = Saco(); s.MO = Moedas(26, (-.40, .75, 2.3), (.42, .38), f0=-4, dur=22); s.MI = [Microfone('#e8483e', '#3a4a8a'), Microfone('#3aa0e8', '#8a3a5a', '#8a5a3c'), Microfone('#58b848', '#d0a03a')]; s.q, s.m = q, m; s.MP = [((-.80, -.10, .62), (-.60, .02, 1.02), (.30, .10, 1), 0), ((.12, -.18, .55), (-.12, -.02, .98), (-.42, .12, 1), 3), ((-.46, -.42, .40), (-.40, -.20, .90), (-.05, .25, 1), 7)]
        NI = s.NI = nina(); luz_gente(); s.VS = Vassoura(); T = 13; x0, y0 = 1.30, 2.35; g = s.G = Folha(NI, lugar=(x0, y0, 0), giro=-82.); pe = {'E': [((x0+.16, y0-.07), -92.)], 'D': [((x0-.16, y0+.07), -72.)]}; x = x0-.16; C0 = 26; L_ = .34
        cont = [C0+T*i for i in range(4)]
        for i, c_ in enumerate(cont): c = 'ED'[i % 2]; x -= L_; pe[c].append((c_-T-1.5, c_+3.5, (x, y0+(-.07 if c == 'E' else .07)), -92. if c == 'E' else -72., .07))
        g.pes('E', *pe['E']); g.pes('D', *pe['D']); g.col('lugar', (C0-T, (x0, y0, 0)), *[(c_, (x0-L_*(i+1), y0, 0), 'l' if i else 'c') for i, c_ in enumerate(cont)])
        for i, c_ in enumerate([C0-T]+cont): k = 1 if (i-1) % 2 == 0 else -1; g.col('quad', (c_, (0, 0, -.018)), (c_+3, (-k*.013, 0, -.032)), (c_+7, (-k*.016, 0, -.004))).col('tronco', (c_, (4, 0, -8*k)), (c_+3, (6, 2*k, -6*k)), (c_+7, (4, 1.5*k, 0))).col('brE', (c_, (-22*k, 9, 6, 20)), (c_+7, (0, 10, 8, 22)))
        g.col('cab', (0, (4, 0, 0)), (40, (4, 0, 6)), (52, (2, 0, 46), 's')); g.vara((-20, 'corpo', (.205, .480, .730), (.125, -.310, .098))); g.prende('D', -40, 999, 1.0); g.col('deD', (0, 'cabo')); g.rosto((-99, dict(boca='traco', sono=.45))); g.assa(s.n+4)
        s.C = girando((0, (-.40, .55), 2.90, 29, .80, (-.30, .75, 1.36), 27), (34, (-.40, .55), 2.45, 12, 1.10, (-.28, .75, 1.30), 27, 's'), (s.n, (-.40, .55), 2.16, 0, 1.24, (-.27, .75, 1.25), 27, 's'))
    def folha(s): return [('valente', s.F), ('nina ao fundo', s.G)]
    def poe(s, f):
        s.F.pose(f); s.G.pose(f); s.VS.poe(*s.G.vr, (0, 0), giro=0.); s.BI.pose(f, **G7); s.MO.poe(f); bpy.context.view_layer.update(); m = s.VA.maos[1][0].matrix_world; c = m@V((0, 0, .062)); q = s.q
        if f < q: t = (q-f)/30; s.SA.poe(c+V((.05*t, .05*t, .10+1.1*t+4.9*2*t*t*1.2)), (.25*math.sin(f*.5), .1, 1))
        else: t = f-q; am = math.exp(-t/7); s.SA.poe(c+V((0, -.01, -.03)), (.22*am*math.sin(t*.85), .12*am*math.cos(t*.85), 1), (.15, -1, 0))
        for i, (o, (a, b, z, at)) in enumerate(zip(s.MI, s.MP)):
            ag = float(s.C.em(f)[3]-2.)*G; vira = lambda p: V((-.40, .55, 0))+Rz(ag)@(V(p)-V((-.40, .55, 0))); a, b, z = vira(a), vira(b), Rz(ag)@V(z); u = (f-s.m-at)/9.; [setattr(x, 'hide_render', u <= 0) for x in o.raiz.children_recursive]; u = 0 if u < 0 else 1-(1-min(1, u))**3*math.cos(min(1, u)*4.2) if u < 1 else 1.; v = V(a).lerp(V(b), u); t = f*.16+i*2; o.poe(v+V((.010*math.sin(t), .006*math.sin(t*1.3), .010*math.cos(t*1.1)))*u+V((0, 0, -.30*(1-u))), V(z)+V((.05*math.sin(t*.9), 0, 0)))
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(dict(cab=s.VA.cb.matrix_world.translation, saco=s.SA.raiz.matrix_world@V((0, 0, -.17)), mao=palma(s.VA, 1), nina=s.NI.cb.matrix_world.translation), **{'mic%d' % i: m.raiz.matrix_world.translation for i, m in enumerate(s.MI)})
# ---------------------------------------------------------------- 6. a volta: 11,4 a 13,05 s · "Só que o chefão volta."
class Volta(Plano):
    """as brasas do chão se juntam, o corpo se refaz de baixo para cima, os olhos acendem, e ele ruge na palavra volta"""
    n = 50; RUGE = 27
    def monta(s):
        r = s.RUGE; D = s.D = dragao_cel.Dragao(); D.luz(); B = s.BI = bicho_vivo(D, p0=70, p1=30, p2=0, p3=-40, cab=-40, queixo=4); onda(B, 6, 12, p0=34, p1=18, p2=2, p3=-22, cab=-20, queixo=4); onda(B, 19, 6, p0=-8, p1=-2, p2=-8, p3=-18, cab=-46, queixo=10); onda(B, r-1, 4, p0=34, p1=18, p2=2, p3=-24, cab=-36, queixo=58, modo='d')
        for t in range(r+6, s.n+4, 3): k = 1 if (t//3) % 2 else -1; B.col('cab', (t, (-36+1.6*k, 1.2*k, 2.2*k))); B.col('queixo', (t, (58+2.5*k, 0, 0)))
        B.col('olhos', (0, 1.)); B.col('asaE', (18, (4, 4, 0)), (25, (-12, -14, 0), 's'), (r+5, (16, 20, 0), 'd')).col('asaD', (18, (4, -4, 0)), (25, (-12, 14, 0), 's'), (r+5, (16, -20, 0), 'd')); B.col('some', (0, 1.), (4, 1.), (21, 0.)); B.assa(s.n+4)
        s.C = girando((0, (.75, 6.0), 6.2, -44, .36, (.72, 5.4, 1.25), 21), (r-3, (.75, 6.0), 7.0, -4, .52, (.72, 4.4, 1.85), 21, 's'), (r+3, (.75, 6.0), 7.8, 3, .60, (.74, 4.4, 1.98), 21, 'd'), (s.n, (.75, 6.0), 7.6, 20, .70, (.74, 4.4, 1.98), 21))
    def poe(s, f): s.BI.pose(f, **G7)
    def camera(s, f): de, pa, le, ro = v_giro(s.C.em(f), f); t = f-s.RUGE-1; a = .045*math.exp(-t/9.) if t >= 0 else 0; return de, pa+V((a*math.sin(t*2.6), 0, a*math.cos(t*3.1))), le, ro+a*.5*math.sin(t*2.2)
    def marca(s, f): b, na, _ = s.D.ponta(); return dict(boca=b, nariz=na, peito=(.85, 7.4, 1.1), chaoE=(-.9, 6.2, 0), chaoD=(2.7, 6.2, 0))
    brasa = tuple(range(0, 50)); cor_brasa = '#ff7a22'
    def luz_brasa(s, f):
        r = s.RUGE; tre = 1+.12*math.sin(f*2.1)+.07*math.sin(f*3.7)
        if f < 24: return V((.85, 6.1, .55+.03*f)), 520*tre*min(1, (f+3)/12)*min(1, (25-f)/6)
        return s.D.ponta()[0]+V((0, -.6, -.1)), 620*tre*max(0, min(1, (f-r+1)/4))
# ---------------------------------------------------------------- 7. todo dia, na mesma hora: 13,05 a 15,1 s · o mesmo golpe três vezes, cada vez com menos vontade
class Dia2(GolpeSalto):
    def monta(s): super().monta(); s.F.ro = [(-1e9, {}), (-99, dict(boca='o', sono=.75, sobry=.2))]; s.F.assa(s.n+4)
class Dia3(GolpeSalto):
    """golpeia com uma mão e se filma com a outra"""
    def monta(s):
        super().monta(); h = s.F; h.pr = [p for p in h.pr if p[0] == 'D']; h.col('brE', (0, (84, 22, 10, 26)), (12, (92, 26, 10, 18)), (s.n, (88, 24, 10, 22))); h.col('muE', (0, (-30, 0, 0))); h.col('deE', (0, .7)); h.col('cab', (-3, (-4, 0, 8)), (1, (-6, -4, -12)), (6, (-6, -5, -14)), (14, (-8, -5, -14)), (17, (-10, -5, -14))); h.C['cab'] = [k for k in h.C['cab'] if k[0] in (-3, 1, 6, 14, 17)]; h.ro = [(-1e9, {}), (-99, dict(boca='riso', sobry=.4))]; h.assa(s.n+4); s.CE = Celular()
    def poe(s, f): super().poe(f); bpy.context.view_layer.update(); m = s.VA.maos[0][0].matrix_world; c = m@V((0, 0, .075)); r = s.VA.cb.matrix_world.translation; s.CE.poe(c+V((0, 0, .055)), (0, 0, 1), (V(r)-c).normalized())
# ---------------------------------------------------------------- 8. alguém tem que limpar: 15,1 a 19,3 s · "E alguém tem que limpar tudo... antes."
class Limpa(Plano):
    """ela varre as moedas e escamas; o Valente cruza a frente olhando o celular e deixa pegada no chão limpo; ela para, olha a pegada, olha para nós. no 'antes', o olho do bicho abre atrás dela"""
    n = 128; chaves = 1; ABRE = 88
    def monta(s):
        import olho_cel; D = s.D = dragao_cel.Dragao(); D.luz(); s.BI = bicho_morto(D, s.n); s.BI.assa(s.n+4); s.BI.pose(0, **G7); bpy.context.view_layer.update(); [setattr(o, 'hide_render', True) for o in D.m if len(o.data.vertices) == 514]; OL = V((.71, 4.43, 1.50)); s.OC = olho_cel.OlhoCel(D, OL+V((-.02, -.06, .04)), (-.52, -.85, .06), 1.15); a_ = s.ABRE
        s.A = Coluna([(*k, 'c')[:3] for k in [(0, (0., 0., 0., 1., 0.)), (a_-6, (0., 0., 0., 1., 0.), 'h'), (a_-3, (.06, 0, 0, 1., .4)), (a_, (0., 0, 0, 1., .8)), (a_+7, (.95, .25, 0, .8, 0.), 's'), (a_+14, (.95, .25, 0, .45, 0)), (a_+20, (.90, -.30, -.10, .42, 0), 's'), (s.n, (.88, -.30, -.10, .40, 0))]])
        s.LI = Lingua(D); NI = s.NI = nina(); luz_gente(); s.VS = Vassoura(); P = V((-.62, 1.35, 0)); GI = 30.; s.P, s.GI = P, GI; loc = lambda x, y, z=0.: P+Rz(GI*G)@V((x, y, 0))+V((0, 0, z)); CO = Vassoura.COMP
        def m(q, b, t, md): b, t = loc(*b), loc(*t); return (q, 'mundo', b, b+(t-b).normalized()*CO, md)
        h = s.F = Folha(NI, lugar=tuple(P), giro=GI); d = 27; q, t, cb, va = [], [], [], [m(-24, (-.02, -.70, .20), (.10, -.36, 1.05), 'c')]
        for i in range(2): # as mesmas varridas da prova, já aprovadas no medidor
            b = -4+i*d; va += [m(b+6, (-.47, -.40, .09), (.07, -.29, 1.02), 's'), m(b+9, (-.49, -.43, .0), (.07, -.29, 1.02), 'a'), m(b+13, (-.06, -.76, .0), (.08, -.36, 1.05), 'c'), m(b+17, (.50, -.68, .0), (.02, -.40, 1.05), 'c'), m(b+21, (.68, -.54, .17), (-.02, -.37, 1.05), 'd')]+([m(b+d, (-.02, -.70, .20), (.10, -.36, 1.05), 's')] if i == 0 else [])
            q += [(b+7, (-.075, .010, -.065)), (b+13, (-.005, -.020, -.085)), (b+19, (.075, .0, -.055))]+([(b+d-1, (0, 0, -.040))] if i == 0 else []); t += [(b+6, (21, -5, -24)), (b+12, (25, -1, -3)), (b+18, (21, 7, 32))]+([(b+d-1, (15, 0, 0))] if i == 0 else []); cb += [(b+8, (19, 3, -26)), (b+14, (24, 0, 2)), (b+21, (19, -3, 27))]
        f = b+21   # 44: a vassoura fica no ar; a bota dele passa no chão limpo
        va += [m(f+10, (.52, -.62, .0), (.06, -.38, 1.04), 's'), m(f+26, (.50, -.62, .0), (.06, -.38, 1.04), 's'), m(f+44, (.26, -.62, .0), (.10, -.34, 1.05), 's')]
        q += [(f+8, (.030, 0, -.030)), (f+26, (.024, 0, -.024)), (f+44, (0, 0, -.012), 's')]; t += [(f+8, (11, 3, 16)), (f+26, (12, 3, 14)), (f+42, (3, 0, 0), 's')]; cb += [(f+7, (4, 2, 24), 's'), (f+20, (3, 0, -20), 's'), (f+27, (14, 0, -24), 's'), (f+34, (15, 0, -24)), (f+46, (3, 0, -GI+3), 's'), (s.n, (3, 0, -GI+3))]
        h.col('quad', *q).col('tronco', *t).col('cab', *cb).vara(*va); h.prende('D', -40, 999, 1.04); h.prende('E', -40, 999, .74); h.col('brE', (0, (44, 0, 40, 40))); h.col('brD', (0, (38, 8, 55, 82))); h.pes('E', ((loc(-.19, -.07).x, loc(-.19, -.07).y), GI-16)); h.pes('D', ((loc(.18, .09).x, loc(.18, .09).y), GI+24)); h.rosto((-99, dict(boca='traco', sono=.42, py=-.6)), (f+5, dict(boca='traco', sono=.20, px=.4, sobry=.3)), (f+22, dict(boca='traco', sono=.10, py=-.9, sobry=.35)), (f+38, dict(boca='traco', sono=.46)), (a_+16, dict(boca='traco', sono=.40, px=.75, sobr=.1)), (a_+30, dict(boca='traco', sono=.52))); h.pisca(12, f+13, f+37, a_+27); h.assa(s.n+4); s.f = f
        # o Valente cruza a frente, da direita para a esquerda, sorrindo para o celular
        VA = s.VA = valente(); luz_gente(); T = 12; x0, y0 = 1.75, .42; C0 = 22; L_ = .50; g = s.G_ = Folha(VA, lugar=(x0, y0, 0), giro=-88.); pe = {'E': [((x0+.24, y0-.075), -98.)], 'D': [((x0-.24, y0+.075), -78.)]}; x = x0-.24; cont = [C0+T*i for i in range(10)]; s.pg = []
        for i, c_ in enumerate(cont): c = 'ED'[i % 2]; x -= L_; yy = y0+(-.075 if c == 'E' else .075); an = -98. if c == 'E' else -78.; pe[c].append((c_-T-1.5, c_+3.5, (x, yy), an, .075)); s.pg.append((c_+13, pegada('peg', x, yy, an*G, 1 if c == 'D' else -1)))
        g.pes('E', *pe['E']); g.pes('D', *pe['D']); g.col('lugar', (C0-T, (x0, y0, 0)), *[(c_, (x0-L_*(i+1), y0, 0), 'l' if i else 'c') for i, c_ in enumerate(cont)])
        for i, c_ in enumerate([C0-T]+cont): k = 1 if (i-1) % 2 == 0 else -1; g.col('quad', (c_, (0, 0, -.022)), (c_+3, (-k*.013, 0, -.040)), (c_+6.5, (-k*.018, 0, .0)), (c_+9, (-k*.010, 0, .008))).col('tronco', (c_, (-3, 0, -9*k)), (c_+3, (-1, 2*k, -7*k)), (c_+6.5, (-4, 1.5*k, 0))).col('brD', (c_, (26*k, 12, 6, 22)), (c_+6.5, (0, 14, 8, 26)))
        g.col('cab', (0, (6, 0, 20))); g.col('brE', (0, (62, 6, 26, 72))); g.col('muE', (0, (-24, 0, 20))); g.col('deE', (0, .62)); g.col('vento', (0, (.07, 0, .0))); g.rosto((-99, dict(boca='riso', sobry=.35, py=-.3))); g.assa(s.n+4); s.CE = Celular(); s.MO = Moedas(14, (0, 0, 0), (.1, .1), semente=9); r_ = np.random.default_rng(6); Bv = [h.Y[i]['_vara'][0] for i in range(s.n+3)]; s.tab = []
        for i in range(14): # cada moeda no caminho da palha: a vassoura empurra, ela escorrega, gira e para
            j = 5+r_.integers(0, 14); p = V((Bv[j].x+r_.normal(0, .07), Bv[j].y+r_.normal(0, .05))); v = V((0., 0.)); a_g = r_.uniform(0, 6.28); L = []
            for f_ in range(s.n+2):
                b0, b1 = Bv[f_], Bv[f_+1]; dv = V((b1.x-b0.x, b1.y-b0.y)); d_ = p-V((b0.x, b0.y)); v = dv*r_.uniform(.92, 1.12) if b0.z < .035 and d_.length < .15 and dv.length > .012 and d_.dot(dv) > -.004 else v*.72; p = p+v; a_g += v.length*5; L.append((p.x, p.y, a_g, i))
            s.tab.append(L)
        s.C = girando((0, (-.20, 1.4), 4.1, 28, .62, (-.24, 1.6, 1.14), 25), (f+36, (-.20, 1.4), 3.65, 6, 1.10, (-.12, 1.6, 1.13), 25, 's'), (s.n, (-.20, 1.4), 2.88, -9, 1.32, (-.14, 1.7, 1.37), 26, 's'))
    def folha(s): return [('nina', s.F), ('valente', s.G_)]
    def poe(s, f):
        s.F.pose(f); Y = s.F.Y; b0, b1 = Y[max(0, f-1)]['_vara'][0], Y[f+1]['_vara'][0]; v = (b1-b0)/2; ve = V((-v.x, -v.y))*.62*(1. if s.F.vr[0].z < .03 else 0.); ve = ve*min(1, .10/max(ve.length, 1e-6)); s.VS.poe(*s.F.vr, tuple(ve), giro=-.30); s.BI.pose(f, **G7); bpy.context.view_layer.update(); s.OC.abre(*[float(x) for x in s.A.em(f)]); s.G_.pose(f); [setattr(o, 'matrix_world', Matrix.Translation((L[f][0], L[f][1], .012+.0012*L[f][3]))@Matrix.Rotation(L[f][2], 4, 'Z')@Matrix.Rotation(PI/2, 4, 'X')) for o, L in zip(s.MO.o, s.tab)]; bpy.context.view_layer.update(); m = s.VA.maos[0][0].matrix_world; c = m@V((0, 0, .072)); r = s.VA.cb.matrix_world.translation; s.CE.poe(c+V((0, 0, .050)), (0, 0, 1), (V(r)-c).normalized())
        for t0, o in s.pg: o.hide_render = f < t0-10   # aparece embaixo da bota, enquanto ela ainda pisa
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): b, p = s.F.vr; return dict(vassoura=b, olho=(.69, 4.37, 1.54), cab=s.NI.cb.matrix_world.translation, valente=s.VA.cb.matrix_world.translation, nariz=s.D.ponta()[1], tela=s.CE.raiz.matrix_world.translation)
PLANOS = dict(limpa=Limpa, boca=DentroDaBoca, morto=BichoMorto, olho=Olho, corre=GolpeCorre, salto=GolpeSalto, cai=GolpeCai, premio=Premio, volta=Volta, dia2=Dia2, dia3=Dia3)
import luta_cel; PLANOS['luta'] = luta_cel.Luta   # no fim: luta_cel usa tudo que está acima
