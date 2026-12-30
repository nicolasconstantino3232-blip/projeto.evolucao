"""OS PLANOS DA ABERTURA, um por imagem do narrador. Cada gesto é desenhado em desenho.py; quadros contados do começo do plano."""
from palco import *; import boca_cel as BC
def cam(*K): return Coluna([(k[0], (*k[1], *k[2], k[3]), k[4] if len(k) > 4 else 'c') for k in K])
def v3(q): return V(q[:3]), V(q[3:6]), float(q[6])
# ---------------------------------------------------------------- 1. dentro da boca: 0,0 a 3,1 s · "Essa é a Nina, escovando o dente de um dragão."
class DentroDaBoca(Plano):
    n = 93; chaves = 8
    def monta(s):
        s.B = BC.Boca(4.6, z0=.20, z1=1.96); s.B.escovado('cima', 6); [setattr(o, 'hide_render', True) for i, o in enumerate(o for o in s.B.o if o.name.startswith('bd_baba')) if i in (0, 3, 4)]; s.NI = nina(); luz_gente(); s.ES = BC.Escovao(); C_ = BC.Escovao.COMP; h = s.F = Folha(s.NI, lugar=(-.17, 5.24, 0), giro=6.)
        s.C = cam((0, (.05, 3.34, 1.46), (.06, 5.2, 1.43), 24), (46, (.03, 3.16, 1.42), (.04, 5.2, 1.40), 23.), (70, (-.01, 2.42, 1.22), (.0, 5.2, 1.22), 18.5, 's'), (92, (-.02, 2.30, 1.20), (.0, 5.2, 1.20), 18., 's'))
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
    def camera(s, f): return v3(s.C.em(f))
# ---------------------------------------------------------------- 2. o bicho inteiro: 3,1 a 5,25 s · "Calma. Ele tá morto."
import prova_cena as PC
def abre_pata(fx, lado, graus):
    """gira o braço inteiro em volta do ombro, de pé: a pata anda para o lado e continua na mesma altura do chão"""
    from mathutils import Euler; Z = Matrix.Rotation(graus*G, 3, 'Z'); r = dict(fx)
    for k, v in fx.items():
        if '.'+lado not in k: continue
        X = Euler(v).to_matrix(); r[k] = tuple((Z@X if 'upper_arm' in k else Z@X@Z.transposed()).to_euler())
    return r
G7 = dict(esc=7.5); FIXO = abre_pata({k: tuple(math.radians(x) for x in v) for k, v in PC.PATA.items()}, 'R', -22.); POSB = (.95, 9.6, -1.64)   # dragão do tamanho certo para caber gente na boca
PRANCHA = dict(p0=98, p1=26, p2=-22, p3=-62, cab=-94, queixo=36)   # pescoço esticado, queixo no chão
class Lingua:
    """língua de bicho morto: sai da boca, dobra no lábio e deita no chão"""
    def __init__(s, d, lado=-1):
        a, b, c = d.queixo(.35), d.queixo(.62), d.queixo(.86); f = (c-a); f.z = 0; f.normalize(); l = f.cross(V((0, 0, 1)))*lado; z0 = .05; P = [a+V((0, 0, .10)), b+V((0, 0, .12)), c+V((0, 0, .11)), c+f*.16+l*.05+V((0, 0, .02)), V((*(c+f*.30+l*.14).xy, z0)), V((*(c+f*.52+l*.30).xy, z0)), V((*(c+f*.62+l*.52).xy, z0))]
        s.o = tubo_('lingua', P, [.13, .15, .15, .14, .15, .13, .04], tinta2('lingua', '#e2687a', '#9a5a86'), 14, 34, .010, None, .30)
def bicho_morto(D, fim):
    B = FolhaBicho(D, pos=POSB, giro=-2., parado=40., fixo=FIXO); [B.col(k, (0, (v, 0, 0))) for k, v in PRANCHA.items()]; B.col('olhos', (0, 0.)); B.col('asaE', (0, (22, 30, 0))).col('asaD', (0, (22, -30, 0))).col('r3', (0, (0, 0, 14))); return B
class BichoMorto(Plano):
    n = 64; chaves = 6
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
        g = GI; h.pes('E', ((P+la*-.10+fr*-.02).xy[:], g-14)); h.pes('D', ((P+la*.10+fr*.05).xy[:], g+16)); h.rosto((-99, dict(boca='traco', sono=.40)), (6, dict(boca='traco', sono=.30, sobry=.15)), (T1-1, dict(boca='torta', sono=.34)), (T2+6, dict(boca='traco', sono=.48))); h.pisca(9, T1, T2+3); h.assa(s.n+4)
        s.C = cam((0, (P.x-.10, P.y-2.05, 1.30), (na.x-.42, na.y+.4, 1.05), 24), (30, (P.x-.35, P.y-4.9, 1.50), (na.x-.42, na.y+1.2, 1.80), 22., 's'), (s.n, (P.x-.45, P.y-5.15, 1.53), (na.x-.42, na.y+1.2, 1.84), 22., 'd'))
    def folha(s): return [('nina', s.F)]
    def poe(s, f): s.F.pose(f); s.ES.poe(*s.F.vr, (0, 0, -1)); s.BI.pose(f, **G7)
    def camera(s, f): return v3(s.C.em(f))
# ---------------------------------------------------------------- 3. o olho: 5,25 a 6,9 s · "Por mais um minuto."
class Olho(Plano):
    """bem de perto no olho fechado: a pálpebra treme, abre uma fresta, procura, e fecha. é a pista de que ele volta"""
    n = 50; chaves = 6
    def monta(s):
        D = s.D = dragao_cel.Dragao(); D.luz(); B = s.BI = bicho_morto(D, s.n); s.OL = V((.71, 4.43, 1.50))
        B.col('olhos', (0, 0.), (13, 0., 'h'), (15, .16), (17, .04), (19, .10), (21, .42, 's'), (30, .38), (35, 0., 'a'), (s.n, 0.)); c = PRANCHA['cab']; q = PRANCHA['queixo']; B.col('cab', (12, (c, 0, 0)), (15, (c-1.0, 0, .8)), (18, (c+.3, 0, -.3)), (23, (c-2.4, 0, 1.2), 's'), (31, (c-2.2, 0, 1.2)), (39, (c, 0, 0), 's')); B.col('queixo', (12, (q, 0, 0)), (22, (q-2.5, 0, 0)), (34, (q, 0, 0), 's')); B.assa(s.n+4)
        import olho_cel; [setattr(o, 'hide_render', True) for o in D.m if len(o.data.vertices) == 514]; B.pose(0, **G7); bpy.context.view_layer.update(); s.OC = olho_cel.OlhoCel(D, s.OL+V((-.035, .0, .005)), (-.80, -.56, .10)); s.A = Coluna([(*k, 'c')[:3] for k in [(0, (0., 0., 0., 1., 0.)), (12, (0., 0., 0., 1., 0.), 'h'), (14, (.05, 0., 0., 1., .6)), (16, (0., 0., 0., 1., 1.)), (18, (.06, 0, 0, .9, .4)), (22, (.50, -.05, 0., .75, 0.), 's'), (25, (.52, -.05, 0, .55, 0)), (28, (.52, .30, -.04, .50, 0), 's'), (33, (.50, .32, -.04, .50, 0)), (38, (0., .32, -.04, .6, .8), 'a'), (43, (0., 0, 0, 1., 0.), 's')]])
        o = s.OL; s.C = cam((0, (o.x-.98, o.y-.92, o.z+.22), (o.x-.03, o.y+.05, o.z+.035), 34), (s.n, (o.x-.80, o.y-.77, o.z+.17), (o.x-.03, o.y+.05, o.z+.025), 35, 'd'))
    def poe(s, f): s.BI.pose(f, **G7); a = s.A.em(f); s.OC.abre(*[float(x) for x in a])
    def camera(s, f): return v3(s.C.em(f))
PLANOS = dict(boca=DentroDaBoca, morto=BichoMorto, olho=Olho)
