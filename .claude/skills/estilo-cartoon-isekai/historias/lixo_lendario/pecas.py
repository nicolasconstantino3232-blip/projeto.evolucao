"""OBJETOS DE CENA de Lixo Lendário: vassoura (velha e lendária), espadas, cacos, saco, sucata, celular, maleta, drone, moedas. Cada um é um Empty; poe(obj, base, topo) alinha o eixo Z."""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, '..', '..', 'blender'))
from base import *; import cenarios as ce, floresta as fl; from masmorra import caixa; PI = math.pi
def grupo(nome, f):
    """roda f() e prende tudo que nasceu num Empty"""
    antes = set(bpy.data.objects); f(); e = bpy.data.objects.new(nome, None); bpy.context.scene.collection.objects.link(e)
    for o in [o for o in bpy.data.objects if o not in antes and o != e]:
        if o.parent is None: o.parent = e
    return e
def poe(o, a, b=None, rola=0.):
    a = V(a); o.location = a
    if b is not None: o.rotation_euler = ((V(b)-a).to_track_quat('Z', 'Y').to_matrix()@Matrix.Rotation(rola, 3, 'Z')).to_euler()
    return o
def some(o, sim=True): [setattr(x, 'hide_render', sim) for x in [o]+list(o.children_recursive)]
P = lambda n, a, e=4., ar='#fff0c0', **k: ce.pinta(n, a, e, aresta=ar, relevo=.2, **k)
MT = {}
import cinema as cin
def mats():
    MT.update(aco=P('aco_', ('#5a6078', '#8a92a8', '#b8c0d0', '#e4e8f0'), 5., '#ffffff'), ouro=P('ouro_', ('#8a4a18', '#d88a24', '#f8c040', '#ffe890'), 5.), cabo=P('cabo_', ('#5a3018', '#8a5428', '#b87a3c', '#d8a060'), 3., '#f0c890', estica=(1, 1, .15)), couro=P('couro_', ('#3a1c18', '#6a3422', '#8a4a2c'), 6., '#c08050'), palha=P('palha_', ('#a86a20', '#d8982c', '#f4c450', '#ffe08a'), 9., '#fff4c0', estica=(1, 1, .1)), rubro=P('rubro_', ('#7a1828', '#b82838', '#e04848'), 5., '#ffa090'), saco=P('saco_', ('#1c1a2c', '#2e2a44', '#454060'), 3., '#9a94c8'), ferrug=P('ferrug_', ('#4a2a24', '#7a4028', '#a8623a', '#8a8078'), 6., '#e0b080'), preto=ce.liso_('preto_', '#17161f'), caco=cin.cristal('caco_', '#46c8ff', 2.0), caco2=cin.cristal('caco2_', '#d8f6ff', 2.6), nota=P('nota_', ('#2a6a3c', '#48924c', '#7ab86a'), 9., '#c8e8a0'), cinta=ce.liso_('cinta_', '#f4ead0'))
def lasca(m, a, b, r, nome='lasca', chato=.35): # cristal comprido de duas pontas
    a, b = V(a), V(b); d = (b-a).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); c = a+(b-a)*.42; v = [a]+[c+(u*math.cos(k*PI/2)+w*math.sin(k*PI/2)*chato)*r for k in range(4)]+[b]; return ce.malha(nome, v, [(0, 1+k, 1+(k+1) % 4) for k in range(4)]+[(5, 1+(k+1) % 4, 1+k) for k in range(4)], m)
def vassoura():
    """base (cerdas) em z = 0, ponta do cabo em 1,42"""
    def f():
        ce.tubo('cabo', [V((0, 0, .30)), V((.004, 0, .8)), V((0, 0, 1.42))], [.0165, .0155, .0165], MT['cabo'], 10, 12); ce.torno('aro', 0, 0, [(.26, .040), (.30, .050), (.36, .040), (.41, .022)], MT['rubro'], 1, 18, .0, .0); g = np.random.default_rng(2)
        for i in range(120): a = g.uniform(0, 6.28); r = math.sqrt(g.random()); x, y = math.cos(a)*r, math.sin(a)*r; ce.tubo('palha', [V((x*.036, y*.026, .30)), V((x*.085, y*.035, .15)), V((x*.150+g.normal(0, .006), y*.048, g.uniform(-.012, .012)))], [.0065, .0060, .0035], MT['palha'], 5, 4)
        for z in (.215, .185): ce.tubo('fio', [V((math.cos(a)*.078, math.sin(a)*.036, z)) for a in np.linspace(0, 6.283, 17)], [.0045, .0045], MT['rubro'], 5, 16)
    return grupo('vassoura', f)
def lendaria():
    """a mesma vassoura com os cacos encaixados: lâmina de cristal nas cerdas e guarda de espada no cabo"""
    def f():
        vassoura(); g = np.random.default_rng(5)
        for i, x in enumerate(np.linspace(-.125, .125, 6)): lasca(MT['caco' if i % 2 else 'caco2'], (x*.55, 0, .30), (x*1.35, 0, -.20-.05*math.cos(x*14)), .036)
        for l in (-1, 1): lasca(MT['caco'], (l*.02, 0, .40), (l*.26, 0, .54), .036); lasca(MT['caco2'], (l*.02, 0, .37), (l*.17, 0, .28), .024)
        ce.torno('gema', 0, 0, [(.405, .004), (.44, .036), (.475, .036), (.51, .004)], MT['caco2'], 3, 6, .0, .0, False); ce.tubo('veio', [V((math.cos(t*9)*.021, math.sin(t*9)*.021, .52+t*.86)) for t in np.linspace(0, 1, 40)], [.0045, .0035], MT['caco'], 5, 60)
    return grupo('lendaria', f)
def escova():
    """escovão de cabo: cerdas olham para +X, cabo desce em -Z; origem no meio da cabeça"""
    def f():
        ce.tubo('ecabo', [V((.004, 0, -.36)), V((.0, 0, -.22)), V((-.006, 0, -.10)), V((0, 0, -.04))], [.013, .0165, .0135, .017], MT['cabo'], 10, 14); K = ce.Monte(); caixa(K, MT['rubro'], (-.014, -.036, -.075), (.016, .036, .075), 1.); K.fim(.010); g = np.random.default_rng(6)
        for y in np.linspace(-.027, .027, 6):
            for z in np.linspace(-.064, .064, 13): a, b = g.normal(0, .007, 2); ce.tubo('cerda', [V((.012, y, z)), V((.036, y+a*.5, z+b*.5)), V((.060+g.uniform(-.004, .006), y+a, z+b))], [.0044, .0040, .0028], MT['palha'], 5, 3)
    return grupo('escova', f)
def balde():
    """balde de zinco amassado, aros, alça de arame com pega de madeira; boca para +Z, base em z = 0"""
    def f():
        ce.torno('balde', 0, 0, [(.004, .002), (.004, .105), (.02, .112), (.10, .128), (.20, .146), (.285, .160), (.300, .168), (.292, .172), (.286, .160), (.20, .140), (.10, .122), (.016, .104), (.014, .002)], MT['aco'], 5, 40, .012, .0); [ce.torno('baldea', 0, 0, [(z-.008, r), (z, r+.006), (z+.008, r)], MT['aco'], 2, 40, .0, .0) for z, r in ((.075, .124), (.205, .149))]
        ce.tubo('alca_b', [V((-.168, 0, .27)), V((-.17, -.06, .20)), V((-.08, -.165, .11)), V((.08, -.165, .11)), V((.17, -.06, .20)), V((.168, 0, .27))], [.0050]*6, MT['aco'], 7, 30); ce.tubo('pega_b', [V((-.05, -.172, .108)), V((.05, -.172, .108))], [.013, .013], MT['cabo'], 9, 6)
    return grupo('balde', f)
def fita():
    """fita prateada: [faixa enrolada (unidade, cresce em Z), rolo, tira esticada de 1 m em +Z]"""
    m = P('fita_', ('#6a6e74', '#9aa0a8', '#c4cad0', '#e6eaee'), 6., '#ffffff')
    a = grupo('faixa', lambda: ce.torno('fx', 0, 0, [(0, .020), (.0, .027)]+[(z, .027+.0025*(k % 2)) for k, z in enumerate(np.linspace(.02, .98, 9))]+[(1., .027), (1., .020)], m, 3, 22, .0, .0))
    b = grupo('rolo', lambda: ce.torno('rl', 0, 0, [(-.020, .030), (-.020, .052), (.020, .052), (.020, .030), (-.020, .030)], m, 4, 28, .0, .0))
    c = grupo('tira', lambda: ce.malha('tr', [(x, .003*math.sin(z*9), z) for z in np.linspace(0, 1, 9) for x in (-.020, .020)], [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(8)], m)); return a, b, c
def _lamina(K, m, z0, z1, la, qb=None): # losango achatado; qb = quebra dentada
    z = [z0, z1-.12 if qb is None else z1]; v = []
    for q in z: v += [(-la, 0, q), (0, -la*.22, q), (la, 0, q), (0, la*.22, q)]
    if qb: v[4], v[5], v[6], v[7] = (-la, 0, z1-.02), (-.01, -la*.22, z1+.05), (la, 0, z1-.10), (.012, la*.22, z1-.01)
    f = [(k, (k+1) % 4, 4+(k+1) % 4, 4+k) for k in range(4)]
    if qb is None: v.append((0, 0, z1)); f += [(4+k, 4+(k+1) % 4, 8) for k in range(4)]
    else: f.append((4, 5, 6, 7))
    return ce.malha('lamina', v, f, m)
def espada(ouro=True, quebrada=False, L=.98):
    def f():
        a, b = (MT['ouro'], MT['aco']) if ouro else (MT['ferrug'], MT['aco']); _lamina(None, b, .06, .52 if quebrada else L, .042, quebrada or None); K = ce.Monte(); caixa(K, a, *(((-.15, -.022, .03), (.15, .022, .075)) if not quebrada else ((-.045, -.026, .022), (.045, .026, .082))), 1.); K.fim(.008)
        if quebrada: # guarda curva com ponta redonda e couro enrolado no cabo
            for l in (-1, 1): ce.tubo('guarda', [V((l*.03, 0, .050)), V((l*.09, 0, .046)), V((l*.135, 0, .062)), V((l*.158, 0, .092))], [.019, .014, .014, .022], a, 10, 16)
            for k in range(6): z = .012-k*.031; ce.tubo('volta', [V((math.cos(q)*.021, math.sin(q)*.021, z+q*.0022)) for q in np.linspace(0, 6.283, 18)], [.006, .006], MT['cabo'], 6, 18)
        ce.tubo('punho', [V((0, 0, .03)), V((0, 0, -.17))], [.018, .016], MT['couro'], 9, 6); ce.torno('pomo', 0, 0, [(-.225, .006), (-.20, .030), (-.17, .026), (-.16, .012)], a, 2, 12, .0, .0)
        if ouro: ce.torno('gema', 0, -.024, [(.035, .002), (.052, .018), (.070, .002)], MT['rubro'], 2, 10, .0, .0)
    return grupo('espada', f)
def cacos():
    """os dois pedaços que se puxam"""
    return [grupo('caco%d' % l, lambda l=l: (lasca(MT['caco'], (0, 0, 0), (l*.05, 0, .30), .050), lasca(MT['caco2'], (l*.03, 0, .05), (l*.10, 0, .20), .026))) for l in (-1, 1)]
def saco(cheio=True):
    def f():
        ce.torno('saco', 0, 0, [(0, .22), (.05, .34), (.20, .42), (.40, .38), (.56, .24), (.64, .12), (.70, .085), (.76, .12), (.86, .20), (.84, .16), (.74, .06)], MT['saco'], 7, 60, .10, .07, True)
        if cheio: ce.tubo('cabo2', [V((.02, .04, .55)), V((.20, .06, 1.12))], [.014, .012], MT['cabo'], 8, 6)
        ce.tubo('fita', [V((math.cos(a)*.098, math.sin(a)*.098, .70+.012*math.sin(a*2))) for a in np.linspace(0, 6.283, 20)], [.013, .013], MT['rubro'], 6, 20)
    return grupo('saco', f)
def escudo(m='ferrug'):
    """escudo de cavaleiro: topo reto, ponta embaixo, faixa cruzada, aro e rebites; deitado de frente para cima"""
    L = lambda v: .30*(1-max(0, (v-.30)/.70)**2.1); Z = lambda u, v: .03+.10*(1-u*u)*(1-.55*v); P = lambda u, v, d=0.: (u*L(v), .36-.80*v+.03*(1-v)*(1-u*u), Z(u, v)+d)
    def folha(nome, mt, us, vs, d=0.): n = len(us); return ce.malha(nome, [P(u, v, d) for v in vs for u in us], [(j*n+i, (j+1)*n+i, (j+1)*n+i+1, j*n+i+1) for j in range(len(vs)-1) for i in range(n-1)], mt)
    def f():
        A = np.linspace; folha('escudo', MT[m], A(-1, 1, 15), A(0, .985, 18)); folha('faixa', MT['ouro'], A(-.17, .17, 5), A(0, .93, 16), .010); folha('faixa2', MT['ouro'], A(-1, 1, 15), A(.27, .40, 4), .010); b = [P(-1, v) for v in A(0, .985, 16)]+[P(1, v) for v in A(.985, 0, 16)]+[P(u, 0) for u in A(1, -1, 9)[1:]]
        ce.tubo('aro_e', [V(p) for p in b], [.024]*len(b), MT['aco'], 8, len(b)*2); ce.torno('umbigo', 0, .36-.80*.335, [(Z(0, .33), .085), (Z(0, .33)+.03, .075), (Z(0, .33)+.055, .03), (Z(0, .33)+.06, .002)], MT['aco'], 4, 18, .0, .0)
    return grupo('escudo', f)
def elmo():
    """elmo fechado de cavaleiro: fenda dos olhos, espinha dourada, furos de respirar e penacho"""
    def f():
        ce.torno('elmo', 0, 0, [(0, .150), (.03, .166), (.15, .170), (.24, .150), (.285, .085), (.300, .004)], MT['aco'], 4, 28, .0, .0); ce.torno('elmo_b', 0, 0, [(0, .158), (.0, .176), (.035, .178), (.04, .168)], MT['ouro'], 4, 28, .0, .0); K = ce.Monte(); tr = MT.get('treva') or MT.setdefault('treva', ce.liso_('treva_', '#0c0812'))
        for l in (-1, 1): R_ = Matrix.Rotation(l*.42, 4, 'Z'); K.poe(tr, [tuple(R_@V((x, y, z))) for z in (.150, .178) for y in (-.182, -.15) for x in (-.062, .062)], [(0, 1, 5, 4), (0, 4, 6, 2), (1, 3, 7, 5), (4, 5, 7, 6), (0, 2, 3, 1)]); [K.poe(tr, [tuple(Matrix.Rotation(l*(.22+.18*k), 4, 'Z')@V((x, -.178, z))) for x, z in ((-.011, .06+.03*(k % 2)), (.011, .06+.03*(k % 2)), (.011, .085+.03*(k % 2)), (-.011, .085+.03*(k % 2)))], [(0, 1, 2, 3)]) for k in range(4)]
        caixa(K, MT['ouro'], (-.013, -.186, .01), (.013, -.155, .24), 1.); K.fim(.004); ce.tubo('penacho', [V((0, -.02, .29)), V((0, .03, .42)), V((0, .16, .44)), V((0, .27, .30)), V((0, .31, .12))], [.018, .050, .062, .050, .010], MT['rubro'], 10, 26)
    return grupo('elmo', f)
def moedas(pts, r=.045):
    v0 = [(math.cos(a)*r, math.sin(a)*r, z) for z in (-r*.14, r*.14) for a in np.arange(12)*PI/6]; f0 = [(i, (i+1) % 12, 12+(i+1) % 12, 12+i) for i in range(12)]+[tuple(range(11, -1, -1)), tuple(range(12, 24))]; v, f = [], []
    for p, rot in pts: k = len(v); M = Euler(rot).to_matrix(); v += [tuple(V(p)+M@V(q)) for q in v0]; f += [tuple(i+k for i in q) for q in f0]
    return ce.malha('moedas', v, f, MT['ouro'])
def sucata(g, zona, n=46):
    """restos da batalha espalhados: espada partida, escudo, elmo, flecha, moeda"""
    M = [espada(False, True) for _ in range(3)]+[espada(False, False), escudo(), escudo('rubro'), elmo()]; [some(m) for m in M]; X0, X1, Y0, Y1 = zona
    def copia(e, p, r):
        for o in e.children_recursive:
            if o.type == 'MESH': c = bpy.data.objects.new('sucata', o.data); bpy.context.scene.collection.objects.link(c); c.matrix_world = Matrix.Translation(p)@Euler(r).to_matrix().to_4x4()@o.matrix_basis; c.hide_render = False
    for i in range(n):
        x, y = g.uniform(X0, X1), g.uniform(Y0, Y1)
        if math.hypot(x, y-5.5) < 1.: continue
        k = int(g.integers(len(M))); r = (PI/2+g.normal(0, .1), 0, g.uniform(0, 6.28)) if k < 4 else (g.normal(0, .06), g.normal(0, .06), g.uniform(0, 6.28)) if k < 6 else (-.95+g.normal(0, .1), 0, g.uniform(-1.0, 1.0)); copia(M[k], V((x, y, .05 if k < 4 else .02 if k < 6 else .175)), r)
    moedas([((g.uniform(X0, X1), g.uniform(Y0, Y1), .01), (g.normal(0, .2), g.normal(0, .2), 0)) for _ in range(150)])
def celular(tela):
    from modelo import pil_img
    def f():
        K = ce.Monte(); caixa(K, MT['preto'], (-.052, -.008, -.105), (.052, .008, .105), 1.); caixa(K, MT['cinta'], (.012, .008, .060), (.042, .011, .092), 1.); caixa(K, MT['preto'], (.017, .010, .065), (.037, .013, .087), 1.); K.fim(.006); s = No('tela_'); t = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=pil_img('tela_', tela)); ce.malha('tela', [(-.047, -.0092, -.098), (.047, -.0092, -.098), (.047, -.0092, .098), (-.047, -.0092, .098)], [(0, 1, 2, 3)], s.fim(s.n('ShaderNodeEmission', {0: t.outputs[0], 1: 1.05}).outputs[0]), [(0, 0), (1, 0), (1, 1), (0, 1)])
    return grupo('celular', f)
def maleta(fechada=False):
    def f():
        if fechada: # a mesma maleta, fechada: costura no meio, cantos e fechos dourados, alça
            K = ce.Monte(); c = MT['couro']; caixa(K, c, (-.26, -.17, 0), (.26, .17, .064), 1.); caixa(K, c, (-.26, -.17, .070), (.26, .17, .135), 1.); caixa(K, MT['rubro'], (-.255, -.165, .060), (.255, .165, .074), 1.)
            [caixa(K, MT['ouro'], (x, -.178, .035), (x+.05, -.166, .100), 1.) for x in (-.18, .13)]; [caixa(K, MT['ouro'], (sx*.265-.022, sy*.175-.022, -.004), (sx*.265+.022, sy*.175+.022, .139), 1.) for sx in (-1, 1) for sy in (-1, 1)]; K.fim(.006)
            ce.tubo('alca', [V((-.07, -.17, .067)), V((-.06, -.215, .067)), V((.06, -.215, .067)), V((.07, -.17, .067))], [.012, .012], c, 6, 16); return
        K = ce.Monte(); c = MT['couro']; caixa(K, c, (-.26, -.17, 0), (.26, .17, .025), 1.); [caixa(K, c, a, b, 1.) for a, b in (((-.26, -.17, 0), (-.24, .17, .10)), ((.24, -.17, 0), (.26, .17, .10)), ((-.26, -.17, 0), (.26, -.15, .10)), ((-.26, .15, 0), (.26, .17, .10)))]; caixa(K, c, (-.26, .16, .10), (.26, .20, .42), 1.); caixa(K, MT['rubro'], (-.24, .155, .12), (.24, .162, .40), 1.)
        for i in range(4):
            for j in range(2): x, y = -.225+i*.114, -.145+j*.148; caixa(K, MT['nota'], (x, y, .02), (x+.104, y+.138, .105+.012*((i+j) % 2)), 1.); caixa(K, MT['cinta'], (x+.036, y-.001, .02), (x+.068, y+.139, .108+.012*((i+j) % 2)), 1.)
        [caixa(K, MT['ouro'], (x, -.178, .03), (x+.05, -.168, .075), 1.) for x in (-.18, .13)]; K.fim(.004)
    return grupo('maleta', f)
def drone():
    def f():
        ce.torno('dr', 0, 0, [(-.07, .02), (-.05, .08), (0, .11), (.05, .08), (.07, .02)], MT['aco'], 1, 22, .0, .0); ce.torno('dl', 0, 0, [(-.012, .114), (.012, .114)], MT['rubro'], 1, 22, .0, .0); o = ce.torno('lente', 0, 0, [(0, .05), (.03, .05), (.04, .035)], MT['preto'], 1, 18, .0, .0); o.location = (0, .09, -.01); o.rotation_euler = (-PI/2, 0, 0); q = ce.torno('luzinha', 0, 0, [(0, .012), (.012, .012), (.018, .004)], ce.aceso('rec_', '#ff3030', 5.), 1, 10, .0, .0); q.location = (.05, .085, .04); q.rotation_euler = (-PI/2, 0, 0)
        for x in (-.15, .15): ce.tubo('br', [V((0, 0, .03)), V((x, 0, .07))], [.012, .008], MT['aco'], 6, 4); h = ce.torno('he', 0, 0, [(0, .085), (.004, .085)], ce.liso_('helice_', '#c8d0e0'), 1, 20, .0, .0); h.location = (x, 0, .085)
    return grupo('drone', f)
