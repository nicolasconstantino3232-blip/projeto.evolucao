"""PLANOS DA PARTE 2: a baba, a barra de sabão, o portão trancado e o zero. Tempos em dublagem.PARTE2. As duas explicações dentro da gota são sabao2d.py."""
from planos import *; import mata as MT_; from base import esferas
VERDE = lambda: tinta2('baba_cel', '#b6d83c', '#6f9a26')
def vira_z(z, x=(1, 0, 0)):
    """matriz 3x3 com o eixo z dado"""
    z = V(z).normalized(); x = V(x); x = (x-z*x.dot(z)).normalized(); return Matrix((x, z.cross(x), z)).transposed()
class Baba:
    """bolota de baba com dois brilhos; poe(p, amassa, estica): p = ponto de apoio, amassa > 0 achata"""
    def __init__(s, r=.10, semente=1):
        g = np.random.default_rng(semente); s.raiz = raiz('baba'); L = [((0, 0, r*.80), r)]+[((math.cos(a)*r*.62, math.sin(a)*r*.62, r*g.uniform(.42, .70)), r*g.uniform(.46, .64)) for a in np.linspace(0, 6.283, 6, endpoint=False)]; s.o = esferas([(V(p), q) for p, q in L], r*.11, 5, 'baba', VERDE()); s.o.parent = s.raiz; tracar(s.o, TR(), .0065)
        br = tinta2('baba_brilho', '#f4ffc8', '#f4ffc8'); s.b = [malha('baba_b', [(math.cos(a)*r*w, 0, math.sin(a)*r*h) for a in np.linspace(0, 6.283, 14, endpoint=False)], [tuple(range(14))], br, liso=False, pai=s.raiz) for w, h in ((.20, .10), (.07, .05))]; s.r = r
    def poe(s, p, am=0., R=None, cam=None):
        E = Matrix.Diagonal((1+.55*am, 1+.55*am, 1-.52*am, 1)); s.raiz.matrix_world = Matrix.Translation(V(p))@(R or Matrix.Identity(3)).to_4x4()@E
        if cam is not None: # brilho sempre virado para a câmera
            c = V(p)+V((0, 0, s.r*.80*(1-.52*am))); d = (V(cam)-c).normalized(); M = vira_z(V((0, 0, 1)), V((-d.y, d.x, 0))); dn = V((0, 0, 1)); u = (dn-d*dn.dot(d)).normalized(); l = u.cross(d)*-1
            for o, a, b in zip(s.b, (-.42, -.70), (.46, .18)): n = (d+u*b+l*a).normalized(); q = c+V((n.x*(1+.55*am), n.y*(1+.55*am), n.z*(1-.52*am)))*s.r*1.10; X = (l-n*l.dot(n)).normalized(); o.matrix_world = Matrix.Translation(q+d*.004)@Matrix((X, n, n.cross(X)*-1)).transposed().to_4x4()
class Fio:
    """fio de baba entre dois pontos: grosso nas pontas, fino no meio, com barriga"""
    def __init__(s, n=14, l=8): s.n, s.l = n, l; s.o = malha('baba_fio', [(0, 0, 0)]*(n*l), [(i*l+j, i*l+(j+1) % l, (i+1)*l+(j+1) % l, (i+1)*l+j) for i in range(n-1) for j in range(l)], VERDE()); tracar(s.o, TR(), .0045)
    def poe(s, a, b, ra=.02, rb=.03, meio=.35, cai=0.):
        a, b = V(a), V(b); d = b-a; M = vira_z(d if d.length > 1e-4 else (0, 0, 1), (.7, .7, .1)); vs = []
        for i in range(s.n): u = i/(s.n-1); r = ((1-u)*ra+u*rb)*(1-(1-meio)*math.sin(math.pi*u)**.7); c = a.lerp(b, u)-V((0, 0, cai*math.sin(math.pi*u))); vs += [c+M@V((math.cos(q)*r, math.sin(q)*r, 0)) for q in np.linspace(0, 6.283, s.l, endpoint=False)]
        s.o.data.vertices.foreach_set('co', np.array(vs, np.float32).ravel()); s.o.data.update()
class Balde:
    """balde de zinco: boca para +z, fundo na origem"""
    def __init__(s, agua=False):
        s.raiz = raiz('balde'); zi, az = tinta2('balde_zinco', '#b9c4d8', '#6f749c'), tinta2('balde_aro', '#7d86aa', '#565a86'); tubo_('balde', [(0, 0, 0), (0, 0, .26)], [.105, .150], zi, 26, 5, .0065, s.raiz)
        for z, r in ((.075, .121), (.205, .144), (.262, .156)): tubo_('balde_aro', [(math.cos(a)*r, math.sin(a)*r, z) for a in np.linspace(0, 6.283, 30)], [.0068, .0068] if z < .25 else [.0095, .0095], az, 8, 30, .003, s.raiz)
        s.boca = {}
        for a_ in (True, False): s.boca[a_] = malha('balde_boca', [(math.cos(a)*.140, math.sin(a)*.140, .2625) for a in np.linspace(0, 6.283, 28, endpoint=False)], [tuple(range(28))], tinta2('balde_agua' if a_ else 'balde_dentro', '#66c4f2' if a_ else '#4a4c78', '#66c4f2' if a_ else '#4a4c78'), liso=False, pai=s.raiz)
        s.cheio(agua); tubo_('balde_alca', [(-.156, 0, .25), (-.162, -.06, .16), (-.09, -.155, .10), (.09, -.155, .10), (.162, -.06, .16), (.156, 0, .25)], [.0055, .0055], az, 7, 26, .003, s.raiz)
    def cheio(s, a): s.boca[True].hide_render = not a; s.boca[False].hide_render = a
    def poe(s, p, z=(0, 0, 1), x=(1, 0, 0)): s.raiz.matrix_world = Matrix.Translation(V(p))@vira_z(z, x).to_4x4()
class BarraSabao:
    """sabonete na origem, comprido em x"""
    def __init__(s): s.raiz = raiz('sabao'); m = tinta2('sabao_cel', '#ff9cc4', '#c8609a'); tubo_('sabao', [(-.095, 0, 0), (-.088, 0, 0), (-.070, 0, 0), (0, 0, 0), (.070, 0, 0), (.088, 0, 0), (.095, 0, 0)], [.028, .044, .054, .058, .054, .044, .028], m, 22, 24, .0065, s.raiz, .62); tubo_('sabao_f', [(-.055, -.030, .034), (.030, -.030, .034)], [.0045, .0045], tinta2('sabao_brilho', '#ffe6f0', '#ffe6f0'), 6, 3, 0, s.raiz)
    def poe(s, p, x=(1, 0, 0), face=(0, -1, 0)): X = V(x).normalized(); y = -V(face); y = (y-X*y.dot(X)).normalized(); s.raiz.matrix_world = Matrix.Translation(V(p))@Matrix((X, y, X.cross(y))).transposed().to_4x4()
def some(o, sim=True): [setattr(x, 'hide_render', sim) for x in [o]+list(o.children_recursive)]
mao_ = lambda h, i: h.maos[i][0].matrix_world.to_3x3().normalized()
# ---------------------------------------------------------------- 1. a baba: 0 a 3,3 s · "O pior é a baba. Água não tira,"
class PlanoBaba(Plano):
    """a baba escorre do beiço e cai na luva; ela olha; joga água com o balde, a água vai e a baba fica"""
    n = 99; chaves = 1; CAI = 24; BATE = 37; JOGA = 68
    def monta(s):
        D = s.D = dragao_cel.Dragao(); D.luz(); s.BI = bicho_morto(D, s.n); s.BI.assa(s.n+4); s.BI.pose(0, **G7); bpy.context.view_layer.update(); b, na, _ = D.ponta(); s.LI = Lingua(D); s.na = na; NI = s.NI = nina(); luz_gente(); b_, j = s.BATE, s.JOGA; P = V((na.x-.98, na.y-.17, 0)); GI = 62.; h = s.F = Folha(NI, lugar=tuple(P), giro=GI); fr = V((math.sin(GI*G), -math.cos(GI*G), 0)); la = V((-fr.y, fr.x, 0)); s.P = P
        h.pes('E', ((P-la*.12+fr*.02).xy[:], GI-14)); h.pes('D', ((P+la*.12-fr*.03).xy[:], GI+18)); s.beico = na+V((-.20, -.03, -.43))
        h.col('quad', (0, (0, 0, -.02)), (b_-1, (.0, 0, -.018)), (b_+3, (.005, -.03, -.070), 'd'), (b_+11, (0, 0, -.026), 's'), (j-10, (0, .01, -.02)), (j, (.02, 0, -.03), 's'), (s.n, (.01, 0, -.02)))
        h.col('tronco', (0, (8, 0, 4)), (b_-1, (7, 0, 4)), (b_+3, (17, -5, 0), 'd'), (b_+12, (9, -2, 2), 's'), (j-12, (4, 2, -4), 's'), (j, (9, -4, 6), 's'), (s.n, (8, -3, 5)))
        h.col('cab', (0, (6, 0, 10)), (16, (4, 0, 8)), (b_+4, (24, 0, 4), 'd'), (b_+13, (20, 2, 0), 's'), (b_+22, (6, 4, -34), 's'), (j-6, (8, 3, -28)), (j+4, (20, 2, 0), 's'), (j+18, (20, 2, -2)), (j+25, (5, 5, -40), 's'), (s.n, (5, 5, -40)))
        h.col('brE', (0, (30, 14, -10, 60)), (b_-10, (40, 10, -10, 48), 's'), (b_-2, (42, 10, -10, 46)), (b_+2, (26, 10, -10, 40), 'a'), (b_+7, (54, 10, -10, 52), 'd'), (b_+14, (50, 10, -10, 56), 's'), (j, (54, 10, -10, 50), 's'), (j+6, (46, 10, -10, 50)), (s.n, (52, 10, -10, 54), 's')); h.col('muE', (0, (-14, 0, 165)), (b_, (-10, 0, 165)), (b_+4, (-26, 0, 165), 'd'), (b_+14, (-14, 0, 165), 's')); h.col('deE', (0, 'solta'), (b_, .15), (b_+5, .42), (s.n, .36))
        h.col('brD', (0, (4, 16, 8, 22)), (b_+4, (0, 18, 8, 16), 'd'), (b_+12, (6, 16, 8, 26)), (j-10, (40, 30, 0, 70), 's'), (j-2, (96, 14, 22, 62), 's'), (j+18, (94, 14, 24, 60)), (s.n+3, (30, 26, 0, 50), 's')); h.col('muD', (0, (0, 0, 0))); h.col('deD', (0, 'cabo'), (j-18, 'cabo'), (j-10, .6), (s.n, .7))
        h.rosto((-99, dict(boca='traco', sono=.42)), (b_-8, dict(boca='traco', sono=.30, sobry=.15)), (b_+1, dict(boca='torta', sono=.30, sobry=-.1)), (b_+20, dict(boca='traco', sono=.48)), (j+3, dict(boca='traco', sono=.25, sobry=.3, py=.4)), (j+22, dict(boca='torta', sono=.52))); h.pisca(9, b_+3, b_+19, j+21); h.assa(s.n+4)
        s.BA = Baba(.088); s.f1, s.f2, s.f3 = Fio(), Fio(), Fio(); s.BD = Balde(True)
        c = (na.x-.52, na.y-.20); s.C = girando((0, (na.x-.24, na.y-.2), 1.05, -12, .86, (na.x-.20, na.y-.10, 1.12), 24), (b_-5, (na.x-.32, na.y-.2), 1.45, -10, .96, (na.x-.36, na.y-.12, 1.04), 24, 's'), (b_+12, c, 2.45, -3, 1.30, (na.x-.70, na.y-.2, 1.22), 24, 's'), (j, c, 2.75, 6, 1.42, (na.x-.72, na.y-.2, 1.26), 24., 's'), (s.n, c, 2.55, 20, 1.40, (na.x-.74, na.y-.2, 1.28), 24.))
    def folha(s): return [('nina', s.F)]
    def poe(s, f):
        s.F.pose(f); s.BI.pose(f, **G7); bpy.context.view_layer.update(); c, b = s.CAI, s.BATE; cam = s.camera(f)[0]; m = palma(s.NI, 0); s.m = m; bo = s.beico
        if f < b: # incha no beiço, o fio estica, solta
            u = max(0, (f-c)/(b-c)); inc = min(1, .35+f/c*.65); alvo = V((m.x, m.y, m.z)); p = bo+V((.004*math.sin(f*.7), 0, -.03-.10*inc**2)); p = p.lerp(alvo, u*u) if f > c else p; s.BA.poe(p-V((0, 0, .0)), -.35*inc-.25*u, None, cam); s.f1.poe(bo+V((0, .02, .03)), p+V((0, 0, .10+.05*u)), .045*(1-.4*u), .030*(1-.5*u), max(.12, .8-.75*inc-.2*u)); some(s.f1.o, False)
        else:
            t = f-b; am = .36*math.exp(-t/4.5)*math.cos(t*.75)+.14; s.BA.poe(m+V((0, 0, -.012)), am, None, cam); q = max(0, 1-t/3.); s.f1.poe(bo+V((0, .02, .03)), bo+V((0, .01, -.05-.10*q)), .030, .012, .7); some(s.f1.o, t > 40)
        # pingos que escorrem da mão e balançam, sem cair
        for i, (fi, dx) in enumerate(((s.f2, -.045), (s.f3, .04))): t = f-b-3-3*i; k = min(1, max(0, t/16)); some(fi.o, t <= 0); a = m+V((dx, .01-.02*i, -.02)); t > 0 and fi.poe(a, a+V((.010*math.sin(f*.33+i), .006*math.sin(f*.27+i), -.05-(.13+.05*i)*k-.012*math.sin(f*.4+i))), .020, .017, .40)
        # balde na mão direita: vem de baixo, vira e despeja
        j = s.JOGA; md = palma(s.NI, 1); u = sua_((f-(j-9))/7)*(1-sua_((f-(j+20))/8)); cc = m-md; cc.z = 0; cc = cc.normalized(); z = V((0, 0, 1)).lerp(cc*1.05+V((0, 0, -.42)), u); pe = sua_((f-(j-20))/11)*(1-sua_((f-(j+22))/8)); z = z.normalized(); s.BD.poe(md+V((0, 0, -.37))*(1-pe)+(-z*.13-V((0, 0, .02)))*pe, z, cc.cross(V((0, 0, 1)))); s.BD.cheio(f < j+16); s.boca = s.BD.raiz.matrix_world@V((0, 0, .262)); s.bocab = s.boca-V((0, 0, .11*u))
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(mao=s.m, balde=s.bocab, baba=s.m+V((0, 0, .05)), beico=s.beico, chao=(s.m.x, s.m.y, .01), cab=s.NI.cb.matrix_world.translation)
# ---------------------------------------------------------------- 3. "Eca. Só sai com sabão.": 6,03 a 8,10 s
class PlanoEca(Plano):
    """peito para cima: ela puxa a baba, o fio estica e arrebenta; a mão desce e volta com o sabonete, que brilha"""
    n = 62; chaves = 1; PUXA = 16; MOSTRA = 32
    def monta(s):
        D = s.D = dragao_cel.Dragao(); D.luz(); s.BI = bicho_morto(D, s.n); s.BI.assa(s.n+4); s.BI.pose(0, **G7); bpy.context.view_layer.update(); b, na, _ = D.ponta(); s.LI = Lingua(D); NI = s.NI = nina(); luz_gente(); a_, m_ = s.PUXA, s.MOSTRA; P = V((na.x-.98, na.y-.17, 0)); GI = 22.; h = s.F = Folha(NI, lugar=tuple(P), giro=GI); fr = V((math.sin(GI*G), -math.cos(GI*G), 0)); la = V((-fr.y, fr.x, 0)); s.P = P
        h.pes('E', ((P-la*.12).xy[:], GI-14)); h.pes('D', ((P+la*.12).xy[:], GI+16))
        h.col('quad', (0, (0, 0, -.02)), (a_, (-.01, .02, -.012), 's'), (a_+6, (0, 0, -.03), 'd'), (m_, (0, 0, -.022)), (m_+7, (.01, -.02, -.012), 's'), (s.n, (.01, -.02, -.016)))
        h.col('tronco', (0, (7, 0, -6)), (a_, (-3, -4, -10), 's'), (a_+5, (5, 0, -4), 'd'), (m_, (6, 3, 4)), (m_+8, (-2, -3, 10), 's'), (s.n, (-1, -3, 9)))
        h.col('cab', (0, (16, 0, -8)), (a_-4, (10, 6, -6)), (a_, (-4, 12, -2), 's'), (a_+7, (8, 4, -6), 'd'), (m_+2, (6, 0, 6)), (m_+10, (-2, -7, -4), 's'), (s.n, (-1, -7, -4)))
        h.col('brE', (0, (52, 16, -10, 74)), (a_, (46, 18, -10, 70)), (a_+4, (40, 18, -10, 76), 'd'), (s.n, (34, 20, -8, 80))); h.col('muE', (0, (-10, 0, 165)), (s.n, (-10, 0, 165))); h.col('deE', (0, .30), (s.n, .40))
        h.col('brD', (0, (50, 4, 30, 78)), (a_, (66, 56, 6, 84), 's'), (a_+4, (72, 62, 4, 88), 'd'), (a_+12, (6, 26, 6, 40), 's'), (m_-3, (4, 22, 6, 44)), (m_+6, (50, 48, 0, 118), 's'), (m_+10, (46, 47, 0, 116), 's'), (s.n, (47, 47, 0, 116))); h.col('muD', (0, (10, 0, 0)), (m_-2, (0, 0, 0)), (m_+6, (-20, 0, -20), 's'), (s.n, (-20, 0, -20))); h.col('deD', (0, 'garra'), (a_+4, .5), (a_+7, 'aberta'), (m_-4, .4), (m_, .66), (s.n, .66))
        h.rosto((-99, dict(boca='torta', sono=.36, sobry=-.15, py=.5)), (a_-2, dict(boca='torta', sono=.55, sobry=-.3)), (a_+8, dict(boca='traco', sono=.45)), (m_+4, dict(boca='traco', sono=.30, sobry=.25, px=.5)), (m_+12, dict(boca='traco', sono=.42, sobry=.1))); h.pisca(a_+7, m_+9); h.fala(DB.bocas('nina', DB.PARTE2, s.T0, s.n, 'fala')); h.assa(s.n+4)
        s.BA = Baba(.088); s.f1, s.f2, s.f3 = Fio(), Fio(), Fio(); s.SB = BarraSabao(); c = (P.x+.05, P.y-.1); s.C = girando((0, c, 2.25, 24, 1.46, (P.x+.02, P.y, 1.34), 25), (m_, c, 2.0, 12, 1.42, (P.x+.04, P.y, 1.36), 25, 's'), (s.n, c, 1.80, 0, 1.42, (P.x+.06, P.y, 1.38), 25, 's'))
    T0 = 6.03
    def folha(s): return [('nina', s.F)]
    def poe(s, f):
        s.F.pose(f); s.BI.pose(f, **G7); bpy.context.view_layer.update(); cam = s.camera(f)[0]; m, md = palma(s.NI, 0), palma(s.NI, 1); s.m, s.md = m, md; a_ = s.PUXA+3; t = f-a_; tre = .10*math.exp(-max(0, t)/5)*math.cos(t*.9) if t >= 0 else -.10*sua_(f/a_); s.BA.poe(m+V((0, 0, -.012)), .12+tre, None, cam)
        for i, (fi, dx) in enumerate(((s.f2, -.045), (s.f3, .04))): a = m+V((dx, .01-.02*i, -.02)); fi.poe(a, a+V((.010*math.sin(f*.33+i), .006*math.sin(f*.27+i), -.18-.05*i-.012*math.sin(f*.4+i))), .020, .017, .40)
        to = m+V((0, 0, .13))
        if t < 0: s.f1.poe(to, md, .045, .022, max(.10, .8-.9*(md-to).length/.45), .01); some(s.f1.o, False)
        elif t < 6: k = 1-t/6; s.f1.poe(to, to.lerp(s.arre, k*.55), .040, .008*k+.002, .5); some(s.f1.o, False)
        else: some(s.f1.o)
        if t < 0: s.arre = V(md)
        M = mao_(s.NI, 1); s.sab = md+V((0, 0, .055)); d = (V(cam)-s.sab).normalized(); g_ = .35*math.exp(-max(0, f-s.MOSTRA-6)/5)*math.sin((f-s.MOSTRA)*.8); s.SB.poe(s.sab, V((-d.y, d.x, .18+g_)), d); some(s.SB.raiz, f < s.MOSTRA-6)
    arre = V((0, 0, 1))
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(mao=s.m, sabao=s.sab, cab=s.NI.cb.matrix_world.translation)
# ---------------------------------------------------------------- 5. o portão: 14,43 a 22,1 s · "Ela tava quase acabando, quando o Valente trancou o portão." "Tem alguém aí?" "Eu! Aqui!" "Ninguém."
PY = -4.6   # o portão por onde se sai fica do lado da câmera: o bicho olha para ele
class Grade:
    """portão de barras que desce; sobe(a) = metros acima do chão"""
    def __init__(s, y=PY, vao=1.35, alt=2.35):
        s.raiz = raiz('grade'); fe = tinta2('grade_ferro', '#7a78a6', '#5b5488'); pt = tinta2('grade_ponta', '#a9a4cc', '#5c5688')
        for x in np.linspace(-vao+.10, vao-.10, 6): h = alt+math.sqrt(max(0, 1.5**2-x*x))+.1; tubo_('grade_b', [(x, y, .10), (x, y, h)], [.033, .033], fe, 9, 3, .009, s.raiz); tubo_('grade_p', [(x, y, .13), (x, y, .10), (x, y, .015)], [.050, .046, .006], pt, 9, 4, .008, s.raiz)
        for z in (.55, 1.95, 2.75): w = vao if z < alt else math.sqrt(max(.01, 1.62**2-(z-alt)**2)); tubo_('grade_t', [(-w, y-.02, z), (w, y-.02, z)], [.040, .040], fe, 9, 3, .009, s.raiz, .8); [tubo_('grade_r', [(x, y-.075, z), (x, y-.05, z)], [.018, .022], pt, 8, 2, .004, s.raiz) for x in np.linspace(-vao+.10, vao-.10, 6) if abs(x) < w]
    def sobe(s, a): s.raiz.location = (0, 0, a)
def portal(p):
    """arco de pedra e muros do portão de saída: pintados no passe do cenário; nos outros passes viram recorte, para tapar quem está atrás"""
    antes = set(bpy.data.objects); g = np.random.default_rng(21); L, n = MT_.arco(PY, g)
    if p.A is not None:
        MT_.arco_pedras(PY, g); MT_.pedras('muro', MT_.muro((1.75, PY, 0), (1, -.04), 4.6, 3.4, g)+MT_.muro((-1.75, PY, 0), (-1, -.06), 4.6, 3.0, g), 3); MT_.hera(g, [((x, PY-.32, z), c) for x, z, c in ((-1.9, 3.3, 1.5), (1.7, 3.9, .9), (.3, 4.05, .5), (-3.2, 2.6, 1.4), (3.2, 3.2, 1.6))])
        for o in set(bpy.data.objects)-antes: o['cenario'] = 1
    else:
        m = tinta2('recorte', '#000000', '#000000')
        for c, t, a in L[:-n]: b = [V(c)+V((x*t[0]/2, y*t[1]/2, z*t[2]/2)) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]; o = malha('recorte', b, [(0, 1, 3, 2)[::-1], (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6)[::-1], (0, 2, 6, 4)[::-1], (1, 3, 7, 5)], m, liso=False); o.is_holdout = True
        for l in (-1, 1): b = [(l*x, PY+y, z) for z in (0, 3.) for y in (-.22, .22) for x in (2.0, 6.3)]; o = malha('recorte', b, [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)], m, liso=False); o.is_holdout = True
class PlanoTranca(Plano):
    """plano só: começa na Nina esfregando o focinho, a câmera recua por baixo do arco e mostra o Valente de costas para tudo, no celular, soltando a corrente. o portão cai. ele olha, não vê, vai embora"""
    n = 124; chaves = 1; SOLTA = 78; CLANG = 88; T0 = 14.43; roda = (0, -2.4, 9.4)
    def monta(s):
        portal(s.p); D = s.D = dragao_cel.Dragao(); D.luz(); s.BI = bicho_morto(D, s.n); s.BI.assa(s.n+4); s.BI.pose(0, **G7); bpy.context.view_layer.update(); b, na, _ = D.ponta(); s.LI = Lingua(D); NI = s.NI = nina(); luz_gente(); k, c = s.SOLTA, s.CLANG; P = V((na.x-.80, na.y-.62, 0)); GI = 128.; h = s.F = Folha(NI, lugar=tuple(P), giro=GI); s.P = P; q = lambda *a: Rz(GI*G)@V(a)
        vz = 104   # quando ela ouve e vira para o portão
        h.pes('E', ((P+q(-.13, .02, 0)).xy[:], GI-14), (vz, vz+8, (P+V((.16, -.10, 0))).xy[:], 14., .07)); h.pes('D', ((P+q(.13, -.02, 0)).xy[:], GI+14), (vz+7, vz+15, (P+V((-.16, -.08, 0))).xy[:], -14., .07)); h.col('giro', (0, (GI,)), (vz, (GI,)), (vz+15, (0.,), 's')); h.col('lugar', (0, tuple(P)), (vz, tuple(P)), (vz+14, tuple(P+V((0, -.08, 0))), 's'))
        for i in range(8): # esfrega em círculo, com o corpo
            f = i*13; h.col('brD', (f, (92, 4, 20, 40)), (f+6.5, (74, -8, 24, 56))); h.col('quad', (f, (.012, -.02, -.016)), (f+6.5, (-.012, 0, -.040))); h.col('tronco', (f, (9, 0, 12)), (f+6.5, (15, 0, -4))); h.col('cab', (f+1, (4, 3, 0)), (f+7.5, (9, -3, 2)))
        h.col('cab', (vz+1, (2, 0, -50), 's'), (vz+13, (-6, 0, 0), 's'), (s.n+4, (-6, 0, 0))); h.col('tronco', (vz+14, (3, 0, 0), 's'), (s.n+4, (12, 0, 0), 's')); h.col('quad', (vz+14, (0, 0, -.05), 's'), (s.n+4, (0, 0, -.05))); h.col('brD', (vz+12, (30, 24, 0, 60), 's')); h.col('brE', (0, (10, 14, 6, 30)), (vz+12, (30, 24, 0, 60), 's')); h.col('deD', (0, .55), (vz+12, 'aberta')); h.col('deE', (0, 'solta'), (vz+12, 'aberta'))
        h.rosto((-99, dict(boca='traco', sono=.42)), (vz+8, dict(boca='o', sono=.1, sobry=.4)), (vz+14, dict(boca='grito', sono=.1, sobry=.35))); h.pisca(30, 70); h.assa(s.n+4)
        VA = s.VA = valente(); luz_gente(); Q = V((1.02, PY-1.05, 0)); GV = 24.; g = s.G_ = Folha(VA, lugar=tuple(Q), giro=GV); s.Q = Q; w = lambda *a: (Q+Rz(GV*G)@V(a)).xy[:]; e0, d0 = 400, 500
        g.pes('E', (w(-.13, .0, 0), GV-14)); g.pes('D', (w(.13, .02, 0), GV+16)); fi = s.n+4
        g.col('quad', (0, (0, 0, -.02)), (40, (.02, 0, -.03)), (k-6, (0, 0, -.02)), (k+2, (0, 0, -.05), 'a'), (c, (0, 0, -.018)), (c+3, (0, .02, -.08), 'd'), (c+12, (0, 0, -.02), 's'), (fi, (0, 0, -.02)))
        g.col('tronco', (0, (-3, 0, 0)), (40, (-4, 2, 2)), (k-6, (-2, -4, 8), 's'), (k+2, (6, 5, -6), 'a'), (c+3, (12, 0, 0), 'd'), (c+13, (-3, 0, 0), 's'), (c+26, (-2, 2, -26), 's'), (fi, (-2, 2, -28)))
        g.col('cab', (0, (12, 0, -10)), (k+2, (12, 3, -10)), (c+3, (-8, 0, 6), 'd'), (c+13, (-4, 0, -4), 's'), (c+24, (-2, 3, -50), 's'), (fi, (-2, 3, -52)))
        g.col('brD', (0, (150, 26, 0, 40)), (k-6, (158, 28, 0, 30), 's'), (k+2, (96, 24, 0, 62), 'a'), (k+7, (30, 24, 0, 40), 'd'), (c+3, (44, 44, 0, 60), 'd'), (c+14, (10, 16, 0, 30), 's'), (fi, (8, 16, 0, 28))); g.col('deD', (0, 'cabo'), (k+1, 'cabo'), (k+5, 'aberta'), (fi, 'solta')); g.col('muD', (0, (0, 0, 0)))
        g.col('brE', (0, (62, 10, 30, 80)), (c, (62, 10, 30, 80)), (c+4, (46, 24, 14, 74), 'd'), (c+16, (52, 12, 26, 80), 's'), (fi, (48, 12, 24, 78))); g.col('muE', (0, (-24, 0, 20))); g.col('deE', (0, .62)); g.col('vento', (0, (0, .06, 0)), (c+4, (.02, .18, .04), 'd'), (c+20, (0, .06, 0), 's'), (fi, (0, .06, 0)))
        g.rosto((-99, dict(boca='riso', sobry=.3, py=.5)), (c+1, dict(boca='o', sobry=.45, olho=1.1)), (c+16, dict(boca='traco', sobry=.25)), (c+26, dict(boca='traco', sobry=.35, px=-.5))); g.pisca(30, c+13, c+24); g.assa(fi); h.assa(fi)
        s.CE = Celular(); s.GR = Grade(); s.PA = tubo_('pano', [(0, 0, -.05), (0, 0, 0), (0, 0, .02)], [.075, .070, .040], tinta2('pano_cel', '#f4f0e6', '#a9a0cc'), 14, 6, .005, None, .55); g_ = tinta2('corrente', '#d9c27a', '#8a6a5a'); s.CO = raiz('corrente'); [tubo_('elo', [(math.cos(a)*.026*(1 if i % 2 else .35), math.sin(a)*0+(.026*math.cos(a)*(.35 if i % 2 else 1)), -.075*i+math.sin(a)*.045) for a in np.linspace(0, 6.283, 13)], [.0095, .0095], g_, 6, 14, .004, s.CO) for i in range(26)]
        s.C = girando((0, (P.x-.1, P.y), 1.75, -34, 1.30, (P.x+.10, P.y, 1.28), 24), (30, (P.x-.1, P.y-.4), 2.7, -12, 1.34, (P.x+.02, P.y, 1.22), 23, 's'), (70, (.42, PY), 4.75, 4, 1.46, (.50, PY+1.2, 1.32), 21, 's'), (c, (.42, PY), 4.60, -2, 1.46, (.50, PY+1.0, 1.32), 21, 'c'), (s.n+4, (.60, PY), 3.85, -14, 1.50, (.78, PY, 1.34), 22, 's'))
    def folha(s): return [('nina', s.F), ('valente', s.G_)]
    def alto(s, f):
        k, c = s.SOLTA+2, s.CLANG; t = f-c
        return 2.55 if f < k else 2.55*(1-((f-k)/(c-k))**2) if t < 0 else .055*abs(math.sin(t*1.1))*math.exp(-t/3.2)
    def poe(s, f):
        s.F.pose(f); s.G_.pose(f); s.BI.pose(f, **G7); s.GR.sobe(s.alto(f)); bpy.context.view_layer.update(); m = palma(s.NI, 1); M = s.NI.maos[1][0].matrix_world.to_3x3().normalized(); s.PA.matrix_world = Matrix.Translation(m)@M.to_4x4(); s.PA.hide_render = f >= 112; a = s.VA.maos[0][0].matrix_world; c = a@V((0, 0, .072)); r = s.VA.cb.matrix_world.translation; s.CE.poe(c+V((0, 0, .050)), (0, 0, 1), (V(r)-c).normalized())
        md = palma(s.VA, 1); an = V((1.74, PY-.42, 2.75)); k = s.SOLTA+4; t = f-k; pe = md if t < 0 else an+V((.05*math.sin(t*.35)*math.exp(-t/16), 0, -1.35-.1*math.exp(-t/6))); s.CO.matrix_world = Matrix.Translation(an)@vira_z(an-pe).to_4x4()
        for i, o in enumerate(s.CO.children): o.hide_render = .075*i > (an-pe).length+(.18 if t < 0 else .0)
        s.fo = m
    def camera(s, f): de, pa, le, ro = v_giro(s.C.em(f), f); t = f-s.CLANG; a = .06*math.exp(-t/4.) if t >= 0 else 0; return de, pa+V((a*math.sin(t*2.4), 0, a*math.cos(t*2.9))), le, ro+a*.4*math.sin(t*2.1)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, valente=s.VA.cb.matrix_world.translation, pe=(0, PY, .02), pano=s.fo, grade=(0, PY, 1.3+s.alto(f)))
# ---------------------------------------------------------------- 6. "Tem alguém aí?" "Eu! Aqui!" "Ninguém.": 18,57 a 22,3 s
class PlanoNinguem(Plano):
    """por dentro da grade: a Nina pula e abana os braços a um palmo dele, e ele procura por cima da cabeça dela, dá de ombros e sai"""
    n = 112; chaves = 1; T0 = 18.56; roda = (0, -2.4, 9.4)
    def monta(s):
        portal(s.p); s.GR = Grade(); NI = s.NI = nina(); P = s.P = V((-.20, PY+.62, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=46.); h.col('giro', (0, (46.,)), (74, (46.,)), (90, (12.,), 's'), (s.n+4, (12.,))); fi = s.n+4; J = (36, 54)
        h.pes('E', ((P.x-.09, P.y-.10), 32), (76, 84, (P.x-.13, P.y-.02), -4., .07)); h.pes('D', ((P.x+.10, P.y+.10), 62), (84, 92, (P.x+.13, P.y+.03), 26., .07)); pu = [i*9 for i in range(14)]
        q = [(0, (0, 0, -.03))]; a = [(0, 0.)]; l = [(0, tuple(P))]; tr = [(0, (4, 0, 0))]
        for j in J: q += [(j-6, (0, 0, -.03)), (j-2, (0, .02, -.15), 's'), (j+1, (0, 0, .02), 'a'), (j+10, (0, 0, .0)), (j+13, (0, .02, -.13), 'a')]; a += [(j, 0.), (j+2, 1.), (j+9, 1.), (j+11, 0.)]; l += [(j, tuple(P)), (j+5.5, tuple(P+V((0, 0, .26))), 'd'), (j+11, tuple(P), 'a')]; tr += [(j-2, (14, 0, 0), 's'), (j+3, (-5, 0, 0), 'a'), (j+13, (9, 0, 0), 's')]
        h.col('quad', *q, (76, (0, 0, -.03), 's'), (86, (0, 0, -.03)), (97, (0, .02, -.07), 's'), (fi, (0, .02, -.07))); h.col('ar', *a, (fi, 0.)); h.col('lugar', *l, (fi, tuple(P))); h.col('tronco', *tr, (80, (3, 0, 0), 's'), (97, (13, 0, 4), 's'), (fi, (14, 0, 4))); h.col('voE', (0, (-.13, .10, .10, 34))); h.col('voD', (0, (.13, .16, .16, 46)))
        h.col('brD', *[(p, (170 if i % 2 else 152, 40 if i % 2 else 6, 0, 22), 's') for i, p in enumerate(pu) if p < 78], (90, (74, 6, 0, 40), 's'), (fi, (72, 6, 0, 42))); h.col('brE', *[(p+3, (152 if i % 2 else 170, 6 if i % 2 else 40, 0, 22), 's') for i, p in enumerate(pu) if p < 76], (92, (74, 6, 0, 40), 's'), (fi, (72, 6, 0, 42))); h.col('deD', (0, 'aberta'), (82, 'aberta'), (92, 'cabo')); h.col('deE', (0, 'aberta'), (84, 'aberta'), (94, 'cabo'))
        h.col('cab', (0, (-12, 0, 0)), *[(p+1, (-12, 5 if i % 2 else -5, 24 if 30 < p < 74 else 10), 's') for i, p in enumerate(pu) if p < 78], (86, (-10, 6, 0), 's'), (99, (14, 3, 4), 's'), (fi, (15, 3, 4))); h.rosto((-99, dict(boca='o', sobry=.35, sono=.05)), (72, dict(boca='o', sobry=.45, sono=0.)), (92, dict(boca='traco', sobry=-.05, sono=.5))); h.pisca(28, 84, 97); h.fala(DB.bocas('nina', DB.PARTE2, s.T0, s.n, 'grito', 'fala')); h.assa(fi)
        VA = s.VA = valente(); luz_gente(); Q = s.Q = V((.16, PY-.50, 0)); g = s.G_ = Folha(VA, lugar=tuple(Q), giro=180.); sai = 88
        g.pes('E', ((Q.x+.14, Q.y+.02), 192), (sai, sai+9, (Q.x+.30, Q.y-.28), 262., .08), (sai+18, sai+28, (Q.x+.95, Q.y-.44), 268., .09)); g.pes('D', ((Q.x-.14, Q.y+.04), 166), (sai+8, sai+18, (Q.x+.62, Q.y-.14), 268., .10)); g.col('giro', (0, (180.,)), (sai-1, (180.,)), (sai+14, (262.,), 's'), (fi, (266.,))); g.col('lugar', (0, tuple(Q)), (sai, tuple(Q)), (sai+28, tuple(Q+V((.80, -.34, 0))), 'c'))
        g.col('quad', (0, (0, -.05, -.05)), (34, (.03, -.05, -.05)), (62, (-.03, -.05, -.05)), (70, (0, 0, -.03), 's'), (77, (0, 0, .0), 's'), (84, (0, 0, -.03), 's'), (fi, (0, 0, -.03))); g.col('tronco', (0, (12, 0, 8)), (12, (14, 0, 12), 's'), (34, (14, 3, 14)), (56, (14, -3, -14), 's'), (66, (13, -3, -14)), (75, (-6, 0, 0), 's'), (84, (-2, 0, 0), 's'), (fi, (4, 0, 0)))
        g.col('cab', (0, (-14, 4, 12)), (12, (-16, 6, 18), 's'), (34, (-17, 6, 20)), (56, (-16, -7, -22), 's'), (66, (-15, -7, -24)), (75, (-10, 8, 0), 's'), (85, (-6, 2, 0), 's'), (sai+10, (-4, 0, 20), 's'), (fi, (-2, 0, 0)))
        g.col('brD', (0, (142, 44, 30, 128)), (56, (138, 44, 30, 128)), (66, (137, 44, 30, 128)), (75, (34, 42, -52, 100), 's'), (84, (30, 40, -50, 98)), (sai+6, (10, 14, 0, 30), 's'), (fi, (30, 12, 0, 40))); g.col('muD', (0, (-6, 0, 0)), (66, (-6, 0, 0)), (75, (0, 0, 60), 's'), (86, (0, 0, 50)), (sai+6, (0, 0, 0), 's')); g.col('deD', (0, 'aberta'), (sai, 'aberta'), (sai+8, 'solta'))
        g.col('brE', (0, (30, 16, 10, 74)), (66, (30, 16, 10, 74)), (75, (36, 36, -30, 98), 's'), (84, (34, 34, -30, 96)), (sai+10, (62, 10, 30, 80), 's'), (fi, (62, 10, 30, 80))); g.col('muE', (0, (-10, 0, 20))); g.col('deE', (0, .62)); g.col('vento', (0, (0, .05, 0)), (sai, (0, .05, 0)), (sai+12, (-.04, .05, 0), 's'), (fi, (0, .05, 0)))
        g.rosto((-99, dict(boca='traco', sobry=.3, px=.4, py=-.45)), (40, dict(boca='traco', sobry=.2, px=0., py=-.5)), (50, dict(boca='torta', sobry=.2, px=-.5, py=-.45)), (68, dict(boca='traco', sobry=.4, py=-.2)), (92, dict(boca='riso', sobry=.3))); g.pisca(16, 48, 69, 90); g.fala(DB.bocas('valente', DB.PARTE2, s.T0, s.n)); g.assa(fi); s.CE = Celular()
        c = (-.02, PY+.06); s.C = girando((0, c, 3.30, 128, 1.52, (-.02, PY+.06, 1.30), 24), (58, c, 3.05, 146, 1.56, (-.02, PY+.06, 1.34), 24, 's'), (86, c, 2.95, 154, 1.54, (-.02, PY+.08, 1.32), 24, 'c'), (fi, c, 2.45, 162, 1.50, (-.10, PY+.20, 1.30), 24, 's'))
    def folha(s): return [('nina', s.F), ('valente', s.G_)]
    def poe(s, f): s.F.pose(f); s.G_.pose(f); s.GR.sobe(0.); bpy.context.view_layer.update(); a = s.VA.maos[0][0].matrix_world; c = a@V((0, 0, .072)); r = s.VA.cb.matrix_world.translation; s.CE.poe(c+V((0, 0, .050)), (0, 0, 1), (V(r)-c).normalized())
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, valente=s.VA.cb.matrix_world.translation, mE=palma(s.NI, 0), mD=palma(s.NI, 1))
# ---------------------------------------------------------------- 7. "Zero." "…Oi.": 22,3 a 25,8 s
class PlanoZero(Plano):
    """de fora da grade: a Nina agarrada nas barras, de frente; atrás dela os olhos acendem, as brasas sobem e a cabeça do bicho vai subindo até tapar o céu. ela só mexe os olhos, vira e cumprimenta"""
    n = 108; chaves = 1; T0 = 22.3; ZERO = 14; ACENDE = 20; roda = (0, -2.4, 9.4); cor_brasa = '#ff7a22'; brasa = tuple(range(20, 108)); FRENTE = 4.6
    def monta(s):
        portal(s.p); s.GR = Grade(); a_ = s.ACENDE; fi = s.n+4; D = s.D = dragao_cel.Dragao(); D.luz(); B = s.BI = FolhaBicho(D, pos=(POSB[0]-.55, POSB[1]-s.FRENTE, POSB[2]), giro=-2., parado=40., fixo=FIXO); [B.col(k, (0, (v, 0, 0))) for k, v in PRANCHA.items()]; B.col('asaE', (0, (22, 30, 0))).col('asaD', (0, (22, -30, 0))); [B.col(k, (0, v)) for k, v in RABO.items()]
        B.col('olhos', (0, 0.), (a_, 0., 'h'), (a_+2, .5), (a_+4, .15), (a_+7, 1., 's'), (fi, 1.)); [B.col(k, (a_+4+i*2, (PRANCHA[k], 0, 0), 'h')) for i, k in enumerate(('p0', 'p1', 'p2', 'p3', 'cab', 'queixo'))]; onda(B, a_+8, 32, p0=20, p1=12, p2=2, p3=-20, cab=-40, queixo=6); onda(B, 74, 14, p0=32, p1=20, p2=4, p3=-26, cab=-52, queixo=10); onda(B, 90, 12, p0=36, p1=22, p2=4, p3=-26, cab=-50, queixo=32)
        B.col('asaE', (a_+12, (22, 30, 0)), (a_+34, (-10, -10, 0), 's'), (fi, (-12, -14, 0))).col('asaD', (a_+12, (22, -30, 0)), (a_+34, (-10, 10, 0), 's'), (fi, (-12, 14, 0))); B.assa(fi)
        NI = s.NI = nina(); luz_gente(); P = s.P = V((0, PY+.50, 0)); h = s.F = Folha(NI, lugar=tuple(P), giro=0.); h.pes('E', ((P.x-.13, P.y+.02), -12)); h.pes('D', ((P.x+.13, P.y), 14))
        h.col('quad', (0, (0, 0, -.05)), (12, (0, 0, -.04)), (a_+30, (0, 0, -.03), 's'), (62, (0, -.02, -.05), 's'), (fi, (0, -.02, -.05))); h.col('tronco', (0, (8, 0, 0)), (14, (6, 2, 0)), (a_+30, (3, 0, 0), 's'), (74, (1, -2, 10), 's'), (fi, (1, -2, 10)))
        h.col('cab', (0, (14, 4, 6)), (10, (10, 5, 4)), (a_+14, (2, 2, 0), 's'), (a_+32, (-2, 0, 0), 's'), (60, (-2, 0, 2)), (76, (-14, 6, 52), 's'), (fi, (-15, 6, 54))); br = lambda l: (70, 22, 10, 40)
        h.col('brE', (0, br(0)), (fi, br(0))); h.col('brD', (0, br(1)), (62, br(1)), (76, (42, 50, -34, 106), 's'), (82, (44, 60, -40, 112), 's'), (88, (42, 46, -30, 102), 's'), (94, (43, 56, -36, 108), 's'), (fi, (43, 54, -35, 107))); h.col('deE', (0, 'cabo')); h.col('deD', (0, 'cabo'), (66, 'cabo'), (76, 'aberta')); h.col('vento', (0, (0, 0, 0)), (54, (0, 0, 0)), (60, (0, -.16, .02), 'd'), (76, (0, -.03, 0), 's'), (fi, (0, -.02, 0)))
        h.rosto((-99, dict(boca='traco', sono=.55)), (a_+12, dict(boca='traco', sono=.35)), (44, dict(boca='traco', sono=.12, sobry=.1)), (58, dict(boca='traco', sono=0., sobry=.45, px=.7)), (72, dict(boca='traco', sono=.05, sobry=.4))); h.pisca(7, 31, 70); h.fala(DB.bocas('nina', DB.PARTE2, s.T0, s.n, 'fala')); h.assa(fi)
        c = (0, PY+.4); s.C = girando((0, c, 2.5, -24, 1.34, (0, PY+.5, 1.36), 26), (a_, c, 2.4, -16, 1.24, (0, PY+.5, 1.44), 26, 's'), (60, c, 2.75, 2, .95, (.02, PY+.5, 1.82), 26, 's'), (fi, c, 2.55, 16, .92, (.04, PY+.5, 1.88), 26, 's'))
    def folha(s): return [('nina', s.F)]
    def poe(s, f): s.F.pose(f); s.BI.pose(f, **G7); s.GR.sobe(0.); bpy.context.view_layer.update(); s.b, s.na, _ = s.D.ponta()
    def camera(s, f): return v_giro(s.C.em(f), f)
    def marca(s, f): return dict(nina=s.NI.cb.matrix_world.translation, boca=s.b, nariz=s.na, mE=palma(s.NI, 0), mD=palma(s.NI, 1))
    def luz_brasa(s, f): return V((.2, PY+3.2, .7)), 60*sua_((f-s.ACENDE)/18)
sua_ = lambda x: (lambda q: q*q*(3-2*q))(max(0., min(1., x)))
P2 = dict(baba=PlanoBaba, eca=PlanoEca, tranca=PlanoTranca, ninguem=PlanoNinguem, zero=PlanoZero)
