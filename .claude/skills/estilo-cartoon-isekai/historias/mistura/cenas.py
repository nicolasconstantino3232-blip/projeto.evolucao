"""CENAS DO REFEITÓRIO. Ritmo medido nos vídeos de referência: gesto de 4 a 6 quadros que passa um pouco do ponto, pose segurada enquanto fala (só boca, piscada, dedos e um respiro), câmera que desliza macio e nunca corre na piada.
python cenas.py <cena> rascunho|mede|pontos|fundo|gente <pasta>   (env LISTA, PARTE=i/n, NUCLEOS, LARG, AM)"""
import refeitorio as RF, falas as FL; import palco; from palco import *; import turma as TU; from pecas_cel import tubo_, TR, tinta2
D = dict; LY = RF.LUGAR_Y; Z = RF.TAMPO; X = .54; QZ = -.30
def senta(h, x, giro=0., y=LY):
    """pessoa na cadeira: quadril no assento, pés no chão embaixo da mesa"""
    F = Folha(h, lugar=(x, y, 0), giro=giro); F.pes('E', ((x-.12, y-.30), -8+giro*.3)); F.pes('D', ((x+.12, y-.28), 8+giro*.3)); F.k0['quad'] = (0, 0, QZ); return F
MESA_E, MESA_D = (34, 16, 34, 62), (34, 16, 34, 62)   # antebraço apoiado no tampo
def esconde(o, v): o.hide_render = v; [esconde(q, v) for q in o.children]
class Copo:
    """copo de vidro grosso; nivel 0..1 e a cor do que tem dentro. origem no fundo, boca em +z"""
    COMP = .17
    def __init__(s, cor='#ffa93a', nome='copo'):
        s.raiz = bpy.data.objects.new(nome, None); bpy.context.scene.collection.objects.link(s.raiz); s.raiz.rotation_mode = 'QUATERNION'; vi = tinta2('vidro_copo', '#d4eef4', '#9cc4d4'); s.suco = tubo_(nome+'_s', [(0, 0, .014), (0, 0, .118)], [.040, .049], tinta2(nome+'_cor', cor, '#d8823a' if cor == '#ffa93a' else '#bf9040'), 20, 4, .0, s.raiz); tubo_(nome+'_f', [(0, 0, 0), (0, 0, .016)], [.043, .045], vi, 20, 2, .004, s.raiz)
        n = 24; vs = [(math.cos(a)*r, math.sin(a)*r, z) for r, z in ((.043, .014), (.056, s.COMP), (.051, s.COMP), (.040, .016)) for a in np.linspace(0, 6.283, n, endpoint=False)]; o = malha(nome+'_v', vs, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(3) for j in range(n)], None, pai=s.raiz)
        q = No(nome+'_vm'); lw = q.n('ShaderNodeLayerWeight', {0: .5}).outputs[1]; k = q.rampa(lw, [(0., (.16, .16, .16)), (.62, (.30, .30, .30)), (.72, (.75, .75, .75))], 'CONSTANT'); o.data.materials.append(q.fim(q.n('ShaderNodeMixShader', {0: k, 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: srgb('#e4f6fa')}).outputs[0]}).outputs[0]))
        tubo_(nome+'_a', [(math.cos(a)*.0535, math.sin(a)*.0535, s.COMP) for a in np.linspace(0, 6.283, 30)], [.0045, .0045], vi, 6, 30, .0025, s.raiz)
    def poe(s, a, b): d = (V(b)-V(a)).normalized(); s.raiz.location = a; s.raiz.rotation_quaternion = d.to_track_quat('Z', 'Y')
class Pao:
    """pão francês meio carvão: corpo no eixo z local, comprimento COMP; a ponta queimada vai se desfazendo (resta 1 → .45)"""
    COMP = .24
    def __init__(s, queimado=True):
        s.raiz = bpy.data.objects.new('pao', None); bpy.context.scene.collection.objects.link(s.raiz); s.raiz.rotation_mode = 'QUATERNION'; PF = lambda a, b, n=9: [.056*math.sin(math.pi*min(.985, max(.02, mix(a, b, i/(n-1)))))**.42 for i in range(n)]; ca, cr, pt = tinta2('pao_casca', '#d99a4a', '#a8662e'), tinta2('pao_corte', '#f6dca0', '#d0a868'), tinta2('pao_carvao', '#3a2c34', '#1e161e'); tubo_('pao_c', [(0, 0, 0), (0, 0, .13)], PF(0, .54), ca, 32, 20, .006, s.raiz, .86); s.q = tubo_('pao_q', [(0, 0, .125), (0, 0, .24)], PF(.52, 1), pt, 32, 20, .006, s.raiz, .86)
        s.m = malha('pao_miolo', [(math.cos(a)*.053*(1+.05*math.sin(a*5)), math.sin(a)*.046*(1+.05*math.sin(a*5)), .1335+.004*math.sin(a*4)) for a in np.linspace(0, 6.283, 40, endpoint=False)], [tuple(range(40))], cr, liso=False, pai=s.raiz)
        for z in (.045, .085): tubo_('pao_r', [(-.030, -.0375, z-.010), (-.012, -.0455, z-.004), (.012, -.0455, z+.004), (.030, -.0375, z+.010)], [.002, .0075, .0075, .002], cr, 10, 12, .0, s.raiz, .5)
    def poe(s, a, b, resta=1.): d = (V(b)-V(a)).normalized(); s.raiz.location = a; s.raiz.rotation_quaternion = d.to_track_quat('Z', 'Y'); s.q.scale = (1, 1, 1); s.q.location = (0, 0, 0); s.q.scale.z = resta; s.q.location.z = .125*(1-resta); s.q.hide_render = resta < .06
PEGA = V((0, .058, 0))   # a mão fica do lado da câmera e o objeto atrás dos dedos: senão o copo tapa a mão e ninguém segura nada
def dedos(F, c, *K): F.col('de'+c, *K)
class Cena(Plano):
    patio = False; roda = None; luz_firme = True
    def fecha(s, *L): # [(nome de quem fala, folha)]
        s.F = L
        for q, f in L:
            g_ = q == 'maya' and s.nome != 'cadeira'; b = FL.bocas(q, s.nome, larga='grito' if g_ else 'riso'); b = [(a, 'grito' if g_ and m == 'o' else m) for a, m in b]; b and f.fala(b); f.assa(s.n)
    def folha(s): return list(s.F)
    def poe(s, f): [F.pose(f) for _, F in s.F]; s.extra(f)
    def extra(s, f): pass
    def marca(s, f): s.poe(f); return s.pontos(f)
    def pontos(s, f): return {}
    def cam(s, f, *K): # K = [(quadro, de, para, lente)] com chegada macia
        q = Coluna([(k[0], (*k[1], *k[2], k[3]), 's' if len(k) < 5 else k[4]) for k in K]).em(f); u = f/30; return V(q[:3])+V((.006*math.sin(u*1.7), 0, .005*math.sin(u*2.3+1))), V(q[3:6]), float(q[6])
def respira(F, n, dt=0., q=(0, 0, QZ), t=(0, 0, 0), f0=0):
    """respiro de quem está sentado: pouco e lento, para a pose segurada não congelar"""
    P = [(f, (q[0], q[1], q[2]+(.0045 if i % 2 else 0.))) for i, f in enumerate(range(int(f0+dt), n+40, 22))]; return P
class Cadeira(Cena):
    """Ravi chega entre as mesas, para atrás da única cadeira vazia; Maya e Gael nem se olham, até ele falar"""
    n, nome = 153, 'cadeira'
    def monta(s):
        ma, ga, ra = TU.maya(), TU.gael(), TU.ravi(); luz_gente(); s.co, s.pa = Copo(), Pao()
        M = senta(ma, -X, -14.); M.col('quad', *respira(M, s.n)); M.col('tronco', (0, (4, -3, -10)), (30, (5, -3, -12)), (102, (5, -3, -12)), (108, (1, 0, 4), 's'), (114, (3, -1, 8))); M.col('cab', (0, (4, 4, -30)), (46, (5, 5, -34)), (100, (5, 5, -34)), (106, (-10, -2, 26), 's'), (113, (-8, -3, 32))); M.col('brE', (0, MESA_E), (60, (36, 16, 34, 60)), (112, (34, 18, 32, 62))); M.col('brD', (0, (58, 12, 40, 118)), (40, (58, 12, 40, 116)), (100, (58, 12, 40, 118)), (107, (36, 14, 36, 66), 's'))
        dedos(M, 'E', (0, .35), *[(20+i*9, (.35+.35*(i % 2),)*4+(.3,)) for i in range(9)], (110, .3)); dedos(M, 'D', (0, 'punho'), (100, 'punho'), (107, .35)); M.rosto((-99, D(boca='traco', sobr=.9, sobry=-.4, sono=.45)), (103, D(boca='traco', olho=1.05, sobr=.7, sobry=-.1, sono=.15, px=.7, py=-.5))).pisca(28, 72, 126)
        Gf = senta(ga, X, 14.); Gf.col('quad', *respira(Gf, s.n, 8)); Gf.col('tronco', (0, (8, 5, 10)), (102, (9, 5, 12)), (110, (4, 1, -4), 's'), (117, (5, 2, -7))); Gf.col('cab', (0, (6, -8, 30)), (50, (7, -9, 34)), (102, (7, -9, 34)), (108, (-8, 3, -26), 's'), (115, (-6, 4, -31))); Gf.col('brD', (0, MESA_D), (70, (36, 16, 34, 60))); Gf.col('brE', (0, (56, 14, 40, 120)), (104, (56, 14, 40, 120)), (111, (36, 14, 36, 66), 's')); dedos(Gf, 'E', (0, .55), (104, .55), (111, .3)); dedos(Gf, 'D', (0, .3)); Gf.rosto((-99, D(boca='traco', sono=.65, sobry=(-.1, .5))), (106, D(boca='traco', sono=.40, sobry=(.2, .8), px=-.7, py=-.5))).pisca(12, 60, 98, 131)
        R = s.R = Folha(ra, lugar=(0, 3.1, 0), giro=0.); T, C0, L_, n = 14, 4, .46, 4; y0 = 3.1; pe = {'E': [((-.075, y0+.20), -8)], 'D': [((.075, y0-.20), 8)]}; y = y0-.20; ct = [C0+T*i for i in range(n)]
        for i, c_ in enumerate(ct): c = 'ED'[i % 2]; y -= L_; pe[c].append((c_-T-1.5, c_+3.5, ((-.075 if c == 'E' else .075), y), -8 if c == 'E' else 8, .075))
        f = ct[-1]; yf = y+.05; pe['E'].append((f+3, f+16, (-.10, yf), -16, .06)); s.yf = yf; R.pes('E', *pe['E']); R.pes('D', *pe['D']); R.col('lugar', (C0-T, (0, y0+.20, 0)), *[(c_, (0, y0-L_*(i+1)+.20, 0), 'l' if i else 'c') for i, c_ in enumerate(ct[:-1])], (f+12, (0, yf+.02, 0), 'd')); q, t, bE, bD = [], [], [], []
        for i, c_ in enumerate([C0-T]+ct): k = 1 if (i-1) % 2 == 0 else -1; q += [(c_, (0, 0, -.018)), (c_+3, (-k*.012, 0, -.032)), (c_+7.5, (-k*.016, 0, -.004)), (c_+11, (-k*.008, 0, .003))]; t += [(c_, (3, 0, -7*k)), (c_+7, (4, 1.5*k, 0))]; bE += [(c_+1, (-20*k, 9, 6, 22)), (c_+8, (0, 9, 8, 24))]; bD += [(c_+1, (20*k, 9, 6, 22)), (c_+8, (0, 9, 8, 24))]
        cx = lambda K, m: [k for k in K if k[0] < m]; q = cx(q, f+4)+[(f+8, (0, 0, -.026)), (f+16, (0, 0, -.004)), (f+26, (0, 0, -.012)), (104, (0, 0, -.012)), (109, (0, .02, -.03), 's'), (150, (0, .02, -.026))]; t = cx(t, f+4)+[(f+8, (7, 0, 0)), (f+16, (0, 0, 0)), (96, (2, 0, 0)), (102, (12, 0, 0), 's'), (136, (12, 0, 0)), (143, (-3, 0, 0), 's')]
        R.col('quad', *q).col('tronco', *t).col('cab', (0, (2, 0, -14)), (22, (2, 0, 16)), (40, (4, 0, -4)), (62, (8, 0, -20)), (78, (8, 0, 20)), (92, (4, 0, 0)), (101, (2, 9, -6), 's'), (134, (2, 9, -4)), (142, (-6, 0, 0), 's')); R.col('brE', *cx(bE, f+3), (f+10, (8, 10, 8, 26)), (92, (8, 10, 8, 26)), (98, (-4, 12, 8, 34)), (105, (50, 26, 14, 58), 's'), (109, (45, 24, 14, 62)), (134, (45, 24, 14, 60)), (143, (42, 14, 38, 124), 's')); R.col('brD', *cx(bD, f+3), (f+10, (8, 10, 8, 26)), (66, (8, 10, 8, 26)), (74, (74, 46, -8, 142), 's'), (92, (72, 46, -8, 144)), (100, (12, 14, 10, 40), 's'), (136, (12, 14, 10, 40)), (145, (42, 14, 38, 122), 's')); dedos(R, 'E', (0, 'solta'), (98, 'solta'), (104, 'aberta', 's'), (134, .10), (142, .7)); dedos(R, 'D', (0, 'solta'), (72, .4), *[(76+i*4, .3+.25*(i % 2)) for i in range(5)], (100, 'solta'), (143, .7))
        R.rosto((-99, D(boca='sorriso', sobry=.3)), (58, D(boca='torta', olho=1.05, sobr=-.3, sobry=.6, px=-.6, py=.5)), (76, D(boca='torta', olho=1.05, sobr=-.3, sobry=.6, px=.6, py=.5)), (96, D(boca='riso', sobr=-.6, sobry=.8, suor=True)), (141, D(boca='dentes', olho=1.2, sobr=-.9, sobry=.8, suor=True))).pisca(18, 50, 90, 120); s.fecha(('maya', M), ('gael', Gf), ('ravi', R))
    def extra(s, f): s.co.poe((-X+.20, .30, Z+.022), (-X+.20, .30, Z+.2)); s.pa.poe((X-.27, .22, Z+.07), (X-.05, .24, Z+.07))
    def camera(s, f): return s.cam(f, (-20, (.42, -3.0, 1.85), (0, .9, .98), 28.), (92, (.06, -2.55, 1.62), (0, .9, 1.0), 29.5, 's'), (152, (-.06, -2.38, 1.54), (0, .9, 1.03), 30., 's'))
class Suco(Cena):
    """Maya bebe, trava, afasta o copo e vira: sai areia"""
    n, nome = 80, 'suco'
    def monta(s):
        ma = TU.maya(); luz_gente(); s.co = Copo('#e8c46a'); F = senta(ma, -X, 0.); q = [(0, (0, 0, QZ)), (10, (0, 0, QZ)), (14, (0, .035, QZ-.012), 's'), (19, (0, .02, QZ)), (24, (0, -.03, QZ+.012), 's')]+respira(F, s.n, f0=34, q=(0, -.025, QZ+.008)); F.col('quad', *q); F.col('tronco', (0, (-3, 0, 4)), (10, (-4, 0, 4)), (14, (-9, 0, 0), 's'), (20, (-6, 0, 0)), (25, (13, 0, 8), 's'), (29, (10, 0, 6)), (52, (10, 0, 6)), (57, (15, 2, 10), 's'), (62, (12, 1, 8)), (80, (12, 1, 8)))
        F.col('cab', (0, (-12, 0, 4)), (10, (-13, 0, 4)), (13, (6, 0, 0), 's'), (20, (3, 0, 2)), (25, (-5, -4, 2), 's'), (40, (-3, -3, 4)), (46, (2, 3, 16), 's'), (53, (-6, -3, 26), 's'), (80, (-5, -3, 27)))
        m = lambda f, b, d, md='s': (f, 'mundo', V(b)-PEGA, V(b)-PEGA+V(d).normalized()*Copo.COMP, md); x = -X
        F.vara(m(-9, (x+.045, .30, 1.045), (-.10, .38, .62)), m(9, (x+.045, .30, 1.05), (-.10, .42, .58)), m(14, (x+.10, .19, .98), (0, .12, 1)), m(20, (x+.11, .18, .985), (0, .08, 1)), m(26, (x+.20, .14, 1.02), (-.55, -.10, .62)), m(31, (x+.21, .14, 1.02), (-1., -.12, -.22)), m(52, (x+.21, .14, 1.02), (-1., -.12, -.36)), m(58, (x+.21, .12, .97), (-.2, -.1, 1)), m(64, (x+.21, .13, Z+.022), (0, 0, 1), 'a'), m(80, (x+.21, .13, Z+.022), (0, 0, 1))); F.prende('D', -40, 9999, .075)
        F.col('brD', (0, (60, 14, 26, 90))); F.col('brE', (0, MESA_E), (10, MESA_E), (15, (30, 34, 14, 70), 's'), (21, (32, 24, 22, 66)), (26, (62, 40, 10, 74), 's'), (30, (58, 38, 12, 78)), (52, (58, 38, 12, 80)), (57, (70, 44, 6, 60), 's'), (63, (40, 18, 30, 60), 'a')); dedos(F, 'E', (0, .3), (12, .3), (15, 'aberta'), (21, .3), (26, 'aberta'), (36, .15), (44, .05), (57, .0), (62, .1)); F.col('muE', (0, (0, 0, 0)), (22, (0, 0, 0)), (27, (-18, 0, -30), 's'), (55, (-16, 0, -30)), (62, (0, 0, 0), 's'))
        F.rosto((-99, D(boca='o', modo='feliz')), (10, D(boca='traco', olho=1.25, sobry=.9, sono=0.)), (21, D(boca='dentes', sobr=1.1, sobry=-.5, sono=.1)), (52, D(boca='dentes', sobr=1.2, sobry=-.6, sono=.15, px=.8))).pisca(17); s.fecha(('maya', F)); s.M = F
    def extra(s, f): s.co.poe(*[q+PEGA for q in s.M.vr]); u = sua_((f-28)/16); s.co.suco.scale = (1, 1, 1-.86*u)
    def pontos(s, f): a, b = [q+PEGA for q in s.M.vr]; return D(boca=b+(V((0, 0, -.03))), base=a, tampo=(b.x-.02, b.y, Z+.004), rosto=(-X, LY-.25, 1.2))
    def camera(s, f): return s.cam(f, (-10, (-X+.22, -1.30, 1.22), (-X+.03, .5, 1.05), 40.), (22, (-X+.18, -1.22, 1.20), (-X+.03, .5, 1.06), 41.), (30, (-X+.12, -1.02, 1.17), (-X+.04, .5, 1.06), 41.), (90, (-X+.02, -.98, 1.15), (-X+.05, .5, 1.06), 42.))
sua_ = lambda u: (lambda v: v*v*(3-2*v))(max(0., min(1., u)))
class PaoCena(Cena):
    """Gael ergue o pão com calma e aperta: a metade queimada vira pó"""
    n, nome = 64, 'pao'
    def monta(s):
        ga = TU.gael(); luz_gente(); s.pa = Pao(); F = senta(ga, X, 0.); F.col('quad', *respira(F, s.n)); F.col('tronco', (0, (8, 5, -6)), (8, (5, 3, -4), 's'), (30, (5, 3, -4)), (36, (7, 4, -6), 's'), (64, (7, 4, -6))); F.col('cab', (0, (6, -8, -4)), (9, (0, -8, 6), 's'), (28, (0, -8, 8)), (35, (6, -10, 2), 's'), (46, (4, -9, 0)), (51, (-2, -4, -26), 's'), (64, (-2, -4, -28)))
        m = lambda f, b, d, md='s': (f, 'mundo', V(b)-PEGA*.8, V(b)-PEGA*.8+V(d).normalized()*Pao.COMP, md); x = X; F.vara(m(-9, (x-.17, .20, Z+.08), (.3, -.05, .12)), m(1, (x-.17, .20, Z+.08), (.3, -.05, .12)), m(9, (x-.205, .17, 1.01), (.10, -.10, 1)), m(14, (x-.20, .17, .985), (.06, -.12, 1)), m(30, (x-.20, .17, .985), (.06, -.12, 1)), m(36, (x-.205, .165, .97), (.02, -.14, 1)), m(64, (x-.205, .165, .97), (.02, -.14, 1))); F.prende('E', -40, 9999, .055); F.col('brE', (0, (50, 12, 24, 80)))
        F.col('brD', (0, (12, 16, 10, 34)), (20, (14, 16, 10, 36)), (28, (12, 16, 10, 34)), (34, (56, 26, 16, 78), 's'), (39, (52, 24, 18, 82)), (64, (52, 24, 18, 84))); dedos(F, 'D', (0, .3), (28, .3), (34, 'aberta', 's'), (42, .12), (64, .2)); F.col('muD', (0, (0, 0, 0)), (28, (0, 0, 0)), (35, (-14, 0, 34), 's'), (64, (-14, 0, 34)))
        F.rosto((-99, D(boca='traco', sono=.30, sobr=.5, sobry=(-.3, .4), px=-.6, py=.1)), (30, D(boca='torta', sono=.28, sobr=.6, sobry=(-.3, .5))), (50, D(boca='torta', sono=.22, sobry=(-.2, .9), px=-.8))).pisca(5, 44); s.fecha(('gael', F)); s.G = F
    def extra(s, f): s.pa.poe(*[q+PEGA*.8 for q in s.G.vr], 1-.97*sua_((f-31)/14))
    def pontos(s, f): a, b = [q+PEGA*.8 for q in s.G.vr]; k = 1-.97*sua_((f-31)/14); return D(ponta=a.lerp(b, (.125+.115*k)/.24), base=a, tampo=(a.x+.01, a.y-.02, Z+.004))
    def camera(s, f): return s.cam(f, (-10, (X-.30, -1.22, 1.17), (X-.07, .5, 1.03), 39.), (74, (X-.14, -1.08, 1.14), (X-.06, .5, 1.04), 40.))
class Briga(Cena):
    """os dois se debruçam por cima do Ravi, que vai sumindo no meio: brasa de um lado, areia do outro"""
    n, nome = 96, 'briga'
    def monta(s):
        ma, ga, ra = TU.maya(), TU.gael(), TU.ravi(); luz_gente(); s.co, s.pa = Copo('#e8c46a'), Pao(); s.co.suco.scale.z = .14
        M = senta(ma, -X-.03, 38.); M.col('quad', (0, (0, 0, QZ)), (2, (0, 0, QZ)), (7, (.02, -.09, QZ+.05), 's'), (12, (.01, -.07, QZ+.04)), (34, (.01, -.07, QZ+.045)), (60, (.01, -.07, QZ+.04)), (66, (.03, -.10, QZ+.06), 's'), (96, (.03, -.10, QZ+.055))); M.col('tronco', (0, (4, 0, 6)), (2, (0, 0, 2)), (7, (22, 0, 16), 's'), (12, (18, 0, 12)), (60, (18, 0, 12)), (66, (21, 0, 14), 's'), (96, (20, 0, 14))); M.col('cab', (0, (0, 0, 18)), (7, (-4, 5, 26), 's'), (12, (-2, 4, 24)), (60, (-2, 4, 24)), (66, (4, 7, 26), 's'), (96, (4, 7, 26)))
        M.col('brD', (0, MESA_D), (2, (20, 24, 14, 104)), (7, (88, -6, 4, 8), 's'), (11, (84, -6, 4, 16)), (20, (85, -6, 4, 15)), (58, (84, -6, 4, 18)), (66, MESA_D, 's'), (96, MESA_D)); M.col('brE', (0, MESA_E), (8, (30, 26, 20, 58), 's'), (60, (30, 26, 20, 58)), (68, (52, 10, 16, 116), 's'), (73, (48, 10, 16, 112)), (96, (48, 10, 16, 114))); dedos(M, 'D', (0, .3), (3, .8), (6, 'aponta'), (58, 'aponta'), (64, .3)); dedos(M, 'E', (0, .3), (8, .1), (60, .1), (66, 'punho')); M.rosto((-99, D(boca='dentes', sobr=1.2, sobry=-.6, sono=.12, px=.6)), (62, D(boca='dentes', sobr=1.3, sobry=-.8, sono=.2, px=.7))).pisca(40)
        Gf = senta(ga, X+.03, -38.); Gf.col('quad', (0, (0, 0, QZ)), (30, (0, .02, QZ)), (38, (-.02, -.06, QZ+.03), 's'), (62, (-.02, -.06, QZ+.03)), (68, (-.03, -.10, QZ+.05), 's'), (96, (-.03, -.10, QZ+.045))); Gf.col('tronco', (0, (4, 0, -6)), (6, (-6, 0, -4), 's'), (30, (-4, 0, -4)), (38, (15, 0, -12), 's'), (62, (14, 0, -12)), (68, (19, 0, -14), 's'), (96, (18, 0, -14))); Gf.col('cab', (0, (0, 0, -18)), (6, (-9, -4, -20), 's'), (30, (-8, -5, -20)), (38, (0, -10, -24), 's'), (62, (0, -10, -24)), (68, (3, -6, -26), 's'), (96, (3, -6, -26)))
        Gf.col('brE', (0, MESA_E), (30, MESA_E), (37, (58, 24, 10, 92), 's'), (42, (54, 22, 12, 98)), (62, (54, 22, 12, 98)), (69, MESA_E, 's'), (96, MESA_E)); Gf.col('brD', (0, MESA_D), (8, (32, 24, 22, 58)), (62, (32, 24, 22, 58)), (70, (52, 10, 16, 112), 's'), (75, (48, 10, 16, 108)), (96, (48, 10, 16, 110))); dedos(Gf, 'E', (0, .3), (30, .3), (36, 'aberta', 's'), (48, .15), (62, .1), (68, .3)); dedos(Gf, 'D', (0, .3), (64, .3), (70, 'garra')); Gf.col('muE', (0, (0, 0, 0)), (30, (0, 0, 0)), (38, (-20, 0, -30), 's'), (62, (-18, 0, -30)), (69, (0, 0, 0), 's'))
        Gf.rosto((-99, D(boca='traco', sono=.22, sobr=.4, sobry=(-.1, .7), px=-.6)), (31, D(boca='torta', sono=.25, sobry=(-.1, .8), px=-.6)), (64, D(boca='torta', sono=.2, sobr=.8, sobry=-.3, px=-.7))).pisca(24, 56)
        R = senta(ra, 0, 0., LY+.05); R.col('quad', (0, (0, 0, QZ+.02)), (6, (0, .05, QZ-.02), 's'), (36, (0, .05, QZ-.03)), (62, (0, .05, QZ-.03)), (72, (0, .06, QZ-.10), 's'), (96, (0, .06, QZ-.115))); R.col('tronco', (0, (4, 0, 0)), (6, (-7, 0, 0), 's'), (36, (-6, 0, 0)), (66, (-5, 0, 0)), (74, (3, 0, 0), 's')); R.col('cab', (0, (0, 0, -10)), (6, (6, 0, -30), 's'), (30, (5, 0, -28)), (36, (6, 0, 28), 's'), (60, (5, 0, 26)), (68, (12, 0, 0), 's'), (96, (12, 0, 0))); [R.col('br'+c, (0, (30, 14, 34, 90)), (6, (42, 14, 34, 122), 's'), (66, (42, 14, 34, 122)), (74, (44, 10, 36, 122), 's')) for c in 'ED']; [dedos(R, c, (0, .3), (5, .1), (12, .35), (66, .35), (74, .75)) for c in 'ED']
        R.rosto((-99, D(boca='dentes', olho=1.2, sobr=-.8, sobry=.7, suor=True, px=-.8)), (33, D(boca='dentes', olho=1.2, sobr=-.8, sobry=.7, suor=True, px=.8)), (65, D(boca='triste', olho=1.25, sobr=-1., sobry=.8, suor=True))).pisca(18, 50, 84); s.fecha(('maya', M), ('gael', Gf), ('ravi', R)); s.M, s.G = M, Gf
    def extra(s, f): s.co.poe((-.30, .10, Z+.004), (-.30, .10, Z+.2)); s.pa.poe((.14, .02, Z+.050), (.30, .045, Z+.050), .03)
    def pontos(s, f): W = lambda F, c: V(F.Y[f]['pos'])+Rz(F.Y[f]['giro'])@V(F.Y[f]['mao'+c]); return D(maoM=W(s.M, 'E'), maoG=W(s.G, 'D'), po=(.345, .06, Z+.004), meio=(0, .25, 1.0))
    def camera(s, f): return s.cam(f, (-10, (.20, -2.35, 1.42), (0, .5, .98), 32.5), (58, (.0, -2.10, 1.34), (0, .5, .99), 33.), (100, (-.05, -1.82, 1.24), (0, .5, .98), 31.5))
class Regra(Cena):
    """a câmera sobe da mesa vazia para o quadro na parede; uma brasa e um grão de areia se cruzam no ar"""
    n, nome = 134, 'regra'
    def monta(s): s.F = ()
    def poe(s, f): pass
    def pontos(s, f): return D(meio=(0, 5.2, 2.35))
    def camera(s, f): return s.cam(f, (0, (0, .4, 1.25), (0, 8, 1.35), 33.), (40, (0, 1.3, 1.75), (0, 11.5, 2.32), 37., 's'), (144, (0, 1.95, 1.95), (0, 11.5, 2.36), 38., 's'))
CENAS = dict(cadeira=Cadeira, suco=Suco, pao=PaoCena, briga=Briga, regra=Regra)
def recorte(): # o que fica na frente da gente vira buraco no passe dela
    O = RF.mesa_principal(); K = RF.Bloco('cadeiras', 1., .010, 2); [RF.cadeira(K, x, LY+.06) for x in (-X, 0, X)]; O.append(K.fim()); return O
if __name__ == '__main__':
    n, q, pa = sys.argv[1:4]; P = CENAS[n]; ren = q in ('gente', 'rascunho'); palco.monta = lambda cam, patio=False, roda=None: RF.monta(cam)
    if ren and n != 'regra':
        m0 = P.monta
        def m1(s): m0(s); s.rec = recorte(); [o.__setitem__('cenario', 1) for o in s.rec]
        P.monta = m1; b0 = palco.Palco.saida
        def b1(s, *a, **k): b0(s, *a, **k); [setattr(o, 'is_holdout', q == 'gente') for o in s.pl.rec]
        palco.Palco.saida = b1
    if q == 'fundo' and n != 'regra':
        c0, m2 = palco.Palco.saida, palco.Palco.mira
        def c1(s, *a, **k): c0(s, *a, **k); [(setattr(o, 'hide_render', False), setattr(o, 'visible_camera', False)) for o in s.gente if len(o.data.materials) and not o.name.startswith(('copo_v', 'copo_a'))]
        def m3(s, f, folga=1.): s.pl.poe(f); m2(s, f, folga)
        palco.Palco.saida, palco.Palco.mira = c1, m3
    roda(P, q, pa, [int(x) for x in (sys.argv[4:7] or (0, 9999, 1))])
