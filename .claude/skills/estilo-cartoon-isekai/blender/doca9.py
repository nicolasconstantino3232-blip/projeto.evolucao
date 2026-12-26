"""DOCA 9: cidade de sucata em um porto seco, debaixo de um teto de chapas remendadas. Um lugar só: qualquer câmera mostra a mesma cidade.
python doca9.py <saida.png> [largura]   ·   em outra cena: import doca9 as d9; d9.cidade(); d9.ar('noite')
Medidas em metros. Praça das docas: x de -16 a 16, y de -10 a 74. Guindaste em y=34, lança até y=-6, altura 27. Teto (Casca) a 80 m."""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import floresta as fl, cenarios as ce; from texturas import lista
BAIXO = []; RND = np.random.default_rng
def com_nevoa(s, sh, forca=1.):
    """névoa com altura: embaixo a luz da rua, em cima a cor do teto"""
    d = s.n('ShaderNodeCameraData').outputs['View Distance']; a, z = s.n('ShaderNodeValue', label='ini'), s.n('ShaderNodeValue', label='fim'); c, b = s.n('ShaderNodeRGB', label='cor'), s.n('ShaderNodeRGB', label='baixa'); h = s.n('ShaderNodeValue', label='topo'); h.outputs[0].default_value = 40.
    f = s.conta('POWER', s.n('ShaderNodeMapRange', {0: d, 1: a.outputs[0], 2: z.outputs[0], 3: 0., 4: .96*forca}).outputs[0], .75); al = s.n('ShaderNodeSeparateXYZ', {0: s.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]
    cc = s.mistura(s.conta('POWER', s.n('ShaderNodeMapRange', {0: al, 1: 0., 2: h.outputs[0]}).outputs[0], .6), b.outputs[0], c.outputs[0]); fl.NEVOA.append((c.outputs[0], a.outputs[0], z.outputs[0])); BAIXO.append((b.outputs[0], h.outputs[0]))
    lp = s.n('ShaderNodeLightPath'); lp = s.conta('MAXIMUM', lp.outputs['Is Camera Ray'], lp.outputs['Is Glossy Ray']); return s.n('ShaderNodeMixShader', {0: s.conta('MULTIPLY', f, lp), 1: sh, 2: s.n('ShaderNodeEmission', {0: cc}).outputs[0]}).outputs[0]
fl.com_nevoa = com_nevoa
def nevoa(cor, baixa, ini, fim, topo=40.):
    fl.nevoa(cor, ini, fim)
    for b, h in BAIXO: b.default_value = srgb(baixa); h.default_value = topo
# ---------- materiais ----------
MT = {}
PAL = ('#c4553a', '#3f7f86', '#d6a043', '#74905c', '#8d929c', '#b06a3c', '#3f5f86', '#bdb49e', '#7c4440', '#4f8f7c', '#cf7a34')
def metal(nome, tex, escala=2., tons=None, gasto=.52, brilho=.10, claro=1.):
    """chapa pintada e comida pela ferrugem; cada peça repetida sai com um tom"""
    s = No(nome); oi = s.n('ShaderNodeObjectInfo').outputs['Random']; p = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeTexCoord').outputs['Object'], 1: s.n('ShaderNodeCombineXYZ', {'X': s.conta('MULTIPLY', oi, 37.), 'Z': s.conta('MULTIPLY', oi, 19.)}).outputs[0]}, operation='ADD').outputs[0]
    img = lambda g, q, e: s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeVectorMath', {0: p, 1: (1/e,)*3}, operation='MULTIPLY').outputs[0]}, image=bpy.data.images.load(next(x for x in lista(g) if q in x), check_existing=True), projection='BOX', projection_blend=.1).outputs[0]
    t = img(*tex, escala); vc = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; bw = s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeRGBToBW', {0: t}).outputs[0], 1: .05, 2: .55, 3: .80*claro, 4: 1.75*claro}).outputs[0]
    if tons: k = len(tons); c = s.rampa(oi, [(i/k, srgb(h)) for i, h in enumerate(tons)], 'CONSTANT'); c = s.mistura(1., c, bw, 'MULTIPLY')
    else: c = t
    c = s.mistura(1., c, vc, 'MULTIPLY'); n = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: (1.5, 1.5, .5)}, operation='MULTIPLY').outputs[0], 'Scale': 1., 'Detail': 7., 'Roughness': .65}).outputs[0]
    c = s.mistura(s.rampa(n, [(gasto, (0, 0, 0)), (gasto+.05, (1, 1, 1))]), c, s.mistura(1., img('carro_metal', 'rusty_metal_03', 1.7), (.95, .72, .58, 1), 'MULTIPLY')); c = s.mistura(s.rampa(n, [(gasto-.035, (0, 0, 0)), (gasto, (.55, .55, .55)), (gasto+.02, (0, 0, 0))]), c, (.02, .012, .012, 1))
    sh = s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': s.n('ShaderNodeBump', {'Height': bw, 'Strength': .25, 'Distance': .02}).outputs[0]}).outputs[0]
    if brilho: sh = s.n('ShaderNodeMixShader', {0: brilho, 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, .95, .9, 1), 'Roughness': .34}).outputs[0]}).outputs[0]
    return s.fim(fl.com_nevoa(s, sh))
def janela():
    """vidro aceso: âmbar, creme, verde-água ou apagado, sorteado por peça e por janela"""
    s = No('janela'); oi = s.n('ShaderNodeObjectInfo').outputs['Random']; v = s.n('ShaderNodeSeparateColor', {0: s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]}).outputs[0]; r = s.conta('FRACT', s.conta('ADD', s.conta('MULTIPLY', oi, 7.31), s.conta('MULTIPLY', v, 3.77)))
    c = s.rampa(r, [(0., srgb('#ffb04a')), (.24, srgb('#ffcf7a')), (.42, srgb('#ff8a34')), (.55, srgb('#ffe9b8')), (.62, srgb('#6fe0d0')), (.67, srgb('#2a2433'))], 'CONSTANT'); s.m.cycles.emission_sampling = 'NONE'
    return s.fim(fl.com_nevoa(s, s.n('ShaderNodeEmission', {0: c, 1: s.conta('MULTIPLY', 1.7, s.n('ShaderNodeRGBToBW', {0: s.rampa(r, [(0., (1, 1, 1)), (.67, (.03, .03, .03))], 'CONSTANT')}).outputs[0])}).outputs[0], .55))
def aceso(nome, cor, f=3., nev=.45): m = ce.aceso(nome, cor, f, nev); m.cycles.emission_sampling = 'NONE'; return m
def materiais():
    MT.clear(); fl.NEVOA.clear(); BAIXO.clear()
    MT.update(lata=metal('lata', ('metal_pintado', 'PaintedMetal004'), 2.2, PAL, .56, .14), cont=metal('cont', ('metal_pintado', 'PaintedMetal009'), 3., ('#b8482f', '#2f6f7c', '#d09a34', '#4a7a54', '#8a8f9a', '#a85a2c', '#2f4f7a'), .57, .10), zinco=metal('zinco', ('carro_metal', 'rusty_corrugated'), 1.6, None, .60, .08), chapa=metal('chapa', ('metal_chapa', 'MetalPlates006'), 1.6, ('#a89c8c', '#8c7a6a', '#7a8288', '#9a6a4a', '#b0a898', '#6f7c78', '#a8744c'), .54, .10), ferro=metal('ferro', ('carro_metal', 'rusty_metal_03'), 1.4, None, .9, .06), breu=ce.liso('breu_', '#0b0a10'), borr=ce.liso('borr_', '#15131a'), jan=janela(), farol=aceso('farol_', '#fff0c8', 5.), verm=aceso('verm_', '#ff3a24', 6.), lamp=aceso('lamp_d', '#ffc070', 7.), pano=ce.liso('pano_', '#ffffff'))
# ---------- peças ----------
class Bloco:
    """uma malha com vários materiais; frente para -y, base em z=0"""
    def __init__(s): s.v, s.f, s.c, s.m, s.k = [], [], [], [], []
    def poe(s, m, P, F, cor=1.):
        b = len(s.v); s.v += [tuple(p) for p in P]; s.f += [tuple(b+i for i in q) for q in F]; cor = (cor,)*3 if not hasattr(cor, '__len__') else cor[:3]; s.c += [(*cor, 1)]*len(P)
        if m not in s.k: s.k.append(m)
        s.m += [s.k.index(m)]*len(F)
    def caixa(s, m, a, b, cor=1., giro=None, eixo=None):
        P = [V((x, y, z)) for z in (a[2], b[2]) for y in (a[1], b[1]) for x in (a[0], b[0])]
        if giro: e = V(eixo) if eixo else (V(a)+V(b))/2; R = Euler(giro).to_matrix(); P = [e+R@(p-e) for p in P]
        s.poe(m, P, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], cor)
    def rolo(s, m, a, b, r, n=10, cor=1., r2=None):
        a, b = V(a), V(b); t = (b-a).normalized(); u = t.orthogonal().normalized(); w = t.cross(u); r2 = r if r2 is None else r2; P = [q+(u*math.cos(i/n*6.2832)+w*math.sin(i/n*6.2832))*k for q, k in ((a, r), (b, r2)) for i in range(n)]
        s.poe(m, P, [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n))[::-1], tuple(range(n, 2*n))], cor)
    def perfil(s, m, P, y0, y1, cor=1., recuo=None):
        """polígono x-z esticado em y"""
        n = len(P); Q = [(x, y0+(recuo[i] if recuo else 0), z) for i, (x, z) in enumerate(P)]+[(x, y1-(recuo[i] if recuo else 0), z) for i, (x, z) in enumerate(P)]; s.poe(m, Q, [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)], cor)
    def me(s, nome):
        m = bpy.data.meshes.new(nome); m.from_pydata(s.v, [], s.f); a = m.attributes.new('cor', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.asarray(s.c, np.float32).ravel()); [m.materials.append(MT[k]) for k in s.k]; m.polygons.foreach_set('material_index', s.m); m.update(); return m
    def obj(s, nome, p=(0, 0, 0), giro=(0, 0, 0)): return por(s.me(nome), p, giro)
def por(me, p, giro=(0, 0, 0), e=1.):
    o = bpy.data.objects.new(me.name, me); o.location = p; o.rotation_euler = giro if hasattr(giro, '__len__') else (0, 0, giro); o.scale = e if hasattr(e, '__len__') else (e,)*3; bpy.context.scene.collection.objects.link(o); return o
def vidro(b, g, x0, x1, z0, z1, y=-.02, grade=True):
    b.caixa('breu', (x0-.06, y+.005, z0-.06), (x1+.06, y+.05, z1+.06)); b.poe('jan', [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(0, 1, 2, 3)], g.random())
    if grade: xm = (x0+x1)/2; b.caixa('ferro', (xm-.02, y-.02, z0), (xm+.02, y, z1), .5); b.caixa('ferro', (x0-.07, y-.05, z0-.10), (x1+.07, y+.02, z0-.04), .8)
def m_carro(g):
    b = Bloco(); P = [(-1.62, .20), (-1.68, .50), (-1.52, .68), (-.80, .77), (-.36, 1.20), (.70, 1.22), (1.10, .82), (1.60, .74), (1.68, .48), (1.62, .20)]; b.perfil('lata', P, 0, 1.5, recuo=[.04, 0, .03, .04, .16, .16, .04, .03, 0, .04])
    for y, l in ((-.004, 1),):
        for q in ([(-.70, .80), (-.02, .80), (-.02, 1.12), (-.36, 1.12)], [(.05, .80), (.96, .80), (.66, 1.13), (.05, 1.13)]): b.poe('jan', [(x, y+.05+.10*(z-.8)/.33, z) for x, z in q], [(0, 1, 2, 3)], g.random())
        [b.caixa('breu', (x-.010, y-.004, .28), (x+.010, y+.03, .78)) for x in (-.74, .02, .98)]; [b.caixa('ferro', (x, y-.02, .66), (x+.14, y+.02, .69), 1.6) for x in (-.20, .74)]; b.caixa('ferro', (-1.60, y-.025, .28), (1.60, y+.01, .34), 1.2)
        for x in (-1.0, 1.02):
            b.rolo('breu', (x, y-.006, .27), (x, y+.05, .27), .33, 18)
            if g.random() < .6: b.rolo('borr', (x, y-.05, .27), (x, y+.05, .27), .26, 16, 1.4); b.rolo('ferro', (x, y-.06, .27), (x, y, .27), .14, 12, 1.1)
    b.caixa('farol' if g.random() < .5 else 'ferro', (-1.70, .10, .46), (-1.62, .36, .60)); b.caixa('verm' if g.random() < .3 else 'ferro', (1.62, .10, .50), (1.695, .36, .62)); return b.me('carro')
def m_onibus(g, L=8.):
    b = Bloco(); h = 2.7; P = [(-L/2, .3), (-L/2-.06, 1.2), (-L/2+.10, h-.12), (-L/2+.35, h), (L/2-.25, h), (L/2, h-.2), (L/2, .3)]; b.perfil('lata', P, 0, 2.4); b.caixa('zinco', (-L/2, -.02, .95), (L/2, .0, 1.18), (1.5, 1.3, 1.1)); n = int(L/1.05)
    for i in range(n):
        x = -L/2+.45+i*(L-.8)/n; b.caixa('breu', (x-.05, -.012, 1.36), (x+.90, .02, 2.34)); b.poe('jan', [(x, -.02, 1.42), (x+.85, -.02, 1.42), (x+.85, -.02, 2.28), (x, -.02, 2.28)], [(0, 1, 2, 3)], g.random())
    [b.rolo('breu', (x, -.01, .42), (x, .1, .42), .50, 18) for x in (-L/2+1.5, L/2-1.7)]; [b.rolo('borr', (x, -.05, .40), (x, .1, .40), .40, 16, 1.4) for x in (-L/2+1.5, L/2-1.7)]; [b.caixa('farol', (-L/2-.09, y, .62), (-L/2-.02, y+.26, .84)) for y in (.2, 1.9)]; b.caixa('breu', (-L/2-.075, .15, 1.22), (-L/2+.02, 2.25, 2.42)); [b.poe('jan', [(-L/2-.085, y0, 1.30), (-L/2-.085, y0, 2.34), (-L/2-.085, y0+.98, 2.34), (-L/2-.085, y0+.98, 1.30)], [(0, 1, 2, 3)], .05) for y0 in (.20, 1.22)]; b.caixa('ferro', (-L/2-.12, 0, .30), (-L/2+.05, 2.4, .56), 1.4); b.caixa('lamp', (-L/2-.03, .5, 2.50), (-L/2+.02, 1.9, 2.62)); return b.me('onibus')
def onda_(b, m, x0, x1, z0, z1, y, fundo=.055, passo=.28, cor=1.):
    n = max(2, int((x1-x0)/passo)); P = []; [P.extend([(x0+(x1-x0)*i/n+d, y+(fundo if (i+k) % 2 else 0), z) for z in (z0, z1)]) for i in range(n+1) for k, d in ((0, 0),)]; Q = []
    for i in range(n): a, c = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n; y0 = y+(fundo if i % 2 else 0); y1 = y+(fundo if (i+1) % 2 else 0); q = (c-a)*.32; Q += [((a, y0), (c-q, y0)), ((c-q, y0), (c, y1))]
    for (xa, ya), (xb, yb) in Q: b.poe(m, [(xa, ya, z0), (xb, yb, z0), (xb, yb, z1), (xa, ya, z1)], [(0, 1, 2, 3)], cor)
def m_cont(g, tipo=0, L=6.):
    b = Bloco(); h = 2.5; b.caixa('cont', (-L/2, .08, 0), (L/2, 2.4, h)); onda_(b, 'cont', -L/2+.12, L/2-.12, .14, h-.12, .01); [b.caixa('cont', (-L/2, -.02, z), (L/2, .1, z+.14), .8) for z in (0, h-.14)]; [b.caixa('cont', (x, -.02, 0), (x+.14, .1, h), .8) for x in (-L/2, L/2-.14)]
    if tipo == 1: # casa: janela larga, porta e toldo
        vidro(b, g, -2.2, -.7, .95, 1.85); vidro(b, g, .1, .9, 1.0, 1.8); b.caixa('zinco', (1.45, -.05, .1), (2.35, .0, 2.0), .9); b.caixa('zinco', (-2.5, -.75, 2.02), (1.1, .02, 2.06), 1.1, (.22, 0, 0), (0, 0, 2.05))
    if tipo == 2: # corte de maçarico com luz dentro
        b.caixa('breu', (-1.6, -.03, .15), (1.7, .02, 2.1)); b.poe('jan', [(-1.45, -.035, .2), (1.55, -.035, .2), (1.55, -.035, 1.95), (-1.45, -.035, 2.0)], [(0, 1, 2, 3)], g.random()); [b.caixa('breu', (x, -.045, .2), (x+g.uniform(.2, .5), -.037, g.uniform(.6, 1.3))) for x in g.uniform(-1.4, 1.2, 5)]; b.caixa('ferro', (-1.5, -.9, .08), (1.6, .0, .14), 1.2)
    return b.me('cont%d' % tipo)
def m_porta(g):
    b = Bloco(); h = 2.5; b.caixa('cont', (-1.2, .06, 0), (1.2, 6., h)); [onda_(b, 'cont', x0, x1, .16, h-.16, .02, .04, .22) for x0, x1 in ((-1.06, -.03), (.03, 1.06))]; [b.caixa('cont', *q, .75) for q in (((-1.2, -.03, 0), (1.2, .08, .15)), ((-1.2, -.03, h-.15), (1.2, .08, h)), ((-1.2, -.03, 0), (-1.06, .08, h)), ((1.06, -.03, 0), (1.2, .08, h)))]; [b.rolo('ferro', (x, -.05, .1), (x, -.05, h-.1), .025, 8, 1.8) for x in (-.80, -.28, .28, .80)]; [b.caixa('ferro', (x-.02, -.08, 1.0), (x+.26, -.05, 1.06), 1.8) for x in (-.80, .28)]; return b.me('contp')
def m_barraco(g):
    b = Bloco(); w, h = g.uniform(2.6, 4.6), g.uniform(2.2, 2.8); b.caixa('breu', (-w/2, .05, 0), (w/2, 2.6, h))
    for i in range(int(w*3.4)):
        a, c = g.uniform(.7, 1.5), g.uniform(.8, 1.9); x, z = g.uniform(-w/2, w/2-a*.7), g.uniform(-.1, h-c*.7); b.caixa(('zinco', 'chapa', 'lata', 'zinco')[g.integers(4)], (x, -.02-i*.006, z), (x+a, .0-i*.006, z+c), g.uniform(.6, 1.2), (0, g.normal(0, .035), 0))
    y = -.05-int(w*3.4)*.006; x = g.uniform(-w/2+.3, 0); vidro(b, g, x, x+g.uniform(.7, 1.2), .9, g.uniform(1.5, 1.9), y); x2 = w/2-.95; b.caixa('zinco', (x2, y-.02, 0), (x2+.75, y+.02, 1.85), .55)
    if g.random() < .6: vidro(b, g, x2-.9, x2-.4, 1.2, 1.7, y, False)
    b.caixa('zinco', (-w/2-.3, y-g.uniform(.5, 1.), h-.02), (w/2+.3, 2.6, h+.03), 1., (g.uniform(-.06, .10), g.normal(0, .03), 0)); q = g.uniform(-w/2+.4, w/2-.4); b.rolo('ferro', (q, .5, h), (q, .5, h+g.uniform(.5, 1.2)), .07, 8); return b.me('barraco')
def m_tanque(g):
    b = Bloco(); r = 1.2; b.rolo('lata', (-2.5, r, r+.2), (2.5, r, r+.2), r, 22); [b.rolo('ferro', (x-.06, r, r+.2), (x+.06, r, r+.2), r+.04, 22) for x in (-1.9, -.6, .7, 1.9)]; [b.caixa('ferro', (x-.2, .3, 0), (x+.2, 2.1, .5)) for x in (-1.7, 1.7)]; b.rolo('breu', (-.0, .02, 1.5), (0, .2, 1.5), .42, 16); b.rolo('jan', (0, -.0, 1.5), (0, .12, 1.5), .34, 16, g.random()); return b.me('tanque')
def m_varanda(g, w=4.):
    b = Bloco(); d = 1.1; b.caixa('zinco', (-w/2, -d, -.05), (w/2, .1, 0), 1.); [b.rolo('ferro', (x, -d+.03, 0), (x, -d+.03, .95), .022, 6) for x in np.linspace(-w/2+.03, w/2-.03, 6)]; [b.rolo('ferro', (-w/2, -d+.03, z), (w/2, -d+.03, z), .018, 6) for z in (.5, .95)]; [b.rolo('ferro', (x, 0, -1.), (x, -d+.1, -.05), .03, 6) for x in (-w/2+.2, w/2-.2)]
    for x in np.arange(-w/2+.2, w/2-.4, .5): # roupa na grade
        if g.random() < .55: q = g.uniform(.4, .8); b.caixa('pano', (x, -d-.0, .95-q), (x+g.uniform(.28, .46), -d+.02, .96), [srgb(c)[:3] for c in ('#c84a3a', '#e8d8b0', '#4a8a94', '#d89a3a', '#8a8a9c')][g.integers(5)], (g.normal(0, .05), 0, 0))
    return b.me('varanda')
def m_bagulho(g):
    b = Bloco(); k = g.integers(4)
    if k == 0: b.caixa('chapa', (-.45, -.42, 0), (.45, 0, .62)); b.rolo('breu', (-.1, -.43, .31), (-.1, -.40, .31), .24, 14)   # ar condicionado
    if k == 1: b.rolo('lata', (0, -.6, 0), (0, -.6, 1.3), .5, 16); b.rolo('lata', (0, -.6, 1.3), (0, -.6, 1.55), .5, 16, .9, .12)   # caixa d'água
    if k == 2: b.rolo('chapa', (0, -.15, .5), (.10, -.42, .62), .12, 18, 1.2, .55); b.rolo('ferro', (0, 0, .4), (.12, -.62, .72), .02, 6)   # parabólica
    if k == 3: [b.rolo('ferro', (x, -.12, -2.), (x, -.12, 2.6), .06+.03*i, 8) for i, x in enumerate((-.2, 0, .24))]
    return b.me('bagulho')
def m_antena(g):
    b = Bloco(); h = g.uniform(3, 7); b.rolo('ferro', (0, 0, 0), (0, 0, h), .05, 6); [b.rolo('ferro', (-q, 0, h*z), (q, 0, h*z), .02, 5) for z, q in ((.95, .5), (.86, .8), (.77, .6), (.6, .4))]; b.rolo('verm', (0, 0, h), (0, 0, h+.16), .10, 8); return b.me('antena')
def m_solta(g):
    b = Bloco(); a, c = g.uniform(1., 2.4), g.uniform(.9, 1.8); m = ('zinco', 'chapa', 'lata')[g.integers(3)]; b.caixa(m, (-a/2, -.03, -c/2), (a/2, 0, c/2)); [b.rolo('ferro', (x, -.045, z), (x, -.02, z), .025, 6, 1.6) for x in (-a/2+.08, a/2-.08) for z in (-c/2+.08, c/2-.08)]; return b.me('solta')
KIT = {}
def kit():
    g = RND(9); KIT.clear(); KIT.update(carro=[m_carro(g) for _ in range(5)], onibus=[m_onibus(g) for _ in range(3)], cont=[m_cont(g, t) for t in (0, 1, 2, 1)], porta=[m_porta(g)], barraco=[m_barraco(g) for _ in range(9)], tanque=[m_tanque(g) for _ in range(2)], varanda=[m_varanda(g, w) for w in (3., 4., 5.)], bag=[m_bagulho(g) for _ in range(14)], ant=[m_antena(g) for _ in range(5)], solta=[m_solta(g) for _ in range(8)])
TAM = dict(carro=(3.3, 1.22), onibus=(8.1, 2.72), cont=(6.05, 2.52), porta=(2.42, 2.52), barraco=(3.6, 2.5), tanque=(5., 2.7))
def fachada(g, p, ang, w, h, z0=0., cheio=1.):
    """parede de moradias empilhadas. p = canto esquerdo no chão, ang = para onde ela olha (0 = -y)"""
    R = Matrix.Rotation(ang, 3, 'Z'); L = lambda x, y, z: V(p)+R@V((x, y, z)); z = z0; P = lambda k, x, y, z, j=0.: por(KIT[k][g.integers(len(KIT[k]))], L(x, y, z), (0, g.normal(0, .012+j), ang+g.normal(0, .035+j)))
    while z < h-1.:
        k = g.choice(['carro', 'cont', 'barraco', 'onibus', 'tanque', 'porta'], p=[.34, .24, .22, .09, .04, .07]); a, alt = TAM[k]
        if a > w+1.5: k = 'carro'; a, alt = TAM[k]
        n = max(1, round(w/a)); e = w/n
        for i in range(n): P(k, (i+.5)*e+g.normal(0, .08), g.uniform(-.35, .25), z)
        if cheio > .4:
            if k in ('cont', 'barraco', 'onibus') and g.random() < .5*cheio: P('varanda', g.uniform(2, max(2.1, w-2)), -.05, z+.02)
            [P('bag', g.uniform(.5, w-.5), -.2, z+g.uniform(0, .6)) for _ in range(int(g.random() < .55*cheio)+int(g.random() < .3*cheio))]
        z += alt+.02
    [P('solta', g.uniform(.3, w-.3), g.uniform(-.42, -.05), g.uniform(z0+.4, h), .05) for _ in range(int(w*(h-z0)*.055*cheio))]; return z
def torre(g, x, y, ang, w, h, prof=7., lados='F', cheio=1.):
    """bloco de moradias. ang = para onde a frente olha. lados: F frente, E esquerda, D direita, T trás"""
    R = Matrix.Rotation(ang, 3, 'Z'); q = lambda a, b: V((x, y, 0))+R@V((a, b, 0)); b = Bloco(); b.caixa('breu', (-w/2+.25, .5, 0), (w/2-.25, prof-.5, h-.6)); [b.caixa('ferro', (sx*w/2-.14, yy-.14, 0), (sx*w/2+.14, yy+.14, h+g.uniform(0, 2.5)), .7) for sx in (-1, 1) for yy in (-.1, prof)]; o = b.obj('nucleo', (x, y, 0), (0, 0, ang)); t = h
    if 'F' in lados: t = fachada(g, q(-w/2, 0), ang, w, h, 0, cheio)
    if 'E' in lados: fachada(g, q(-w/2, prof), ang-math.pi/2, prof, h, 0, cheio)
    if 'D' in lados: fachada(g, q(w/2, 0), ang+math.pi/2, prof, h, 0, cheio)
    if 'T' in lados: fachada(g, q(w/2, prof), ang+math.pi, w, h, 0, cheio)
    for _ in range(1+int(g.random()*2.5*cheio)): k = g.choice(['barraco', 'ant', 'bag', 'carro']); por(KIT[k][g.integers(len(KIT[k]))], q(g.uniform(-w/2+1.5, w/2-1.5), g.uniform(.5, prof-2.5)), ang+g.normal(0, .3)).location.z = t-.1
    return t
def cabo(b, a, c, q, r=.03, n=14, m='borr', cor=1.):
    a, c = V(a), V(c); P = [a.lerp(c, i/n)-V((0, 0, q*4*(i/n)*(1-i/n))) for i in range(n+1)]; [b.rolo(m, u, v, r, 5, cor) for u, v in zip(P, P[1:])]; return P
def guindaste(x=0., y0=34., cor_m='lata', e=1., giro=0., detalhe=True):
    """pórtico de porto: quatro pernas, lança de treliça até y=-6 e cavalete com tirantes"""
    b = Bloco(); T = lambda a, c, r=.35, m='lata', cor=(1.15, .62, .42): b.rolo(m, a, c, r, 8, cor); H = 27.
    for sx in (-1, 1):
        for dy in (-7, 7): T((sx*11, dy, 0), (sx*8, dy*.8, H), .62); b.caixa('ferro', (sx*11-1.1, dy-1.4, 0), (sx*11+1.1, dy+1.4, 1.1))
        T((sx*10.3, -6.7, 6.5), (sx*10.3, 6.7, 6.5), .4); T((sx*10.2, -6.6, 7), (sx*8.6, 5.9, 22), .26); T((sx*8, -5.6, H), (sx*2.2, -5.6, 45), .42); T((sx*8, 5.6, H), (sx*2.2, -5.6, 45), .3)
    for dy in (-6.2, 6.2): T((-8, dy*.9, H), (8, dy*.9, H), .6); T((-10.2, dy, 6.5), (10.2, dy, 6.5), .4)
    for sx in (-1, 1): # lança
        b.caixa('lata', (sx*1.7-.28, -40, H-.1), (sx*1.7+.28, 22, H+.85), (1.15, .62, .42)); b.rolo('lata', (sx*1.7, -40, H+2.), (sx*1.7, 22, H+2.), .07, 6, (1.4, 1.1, .5)); [T((sx*1.7, yy, H+.8), (sx*1.7, yy, H+2.), .05, cor=(1.4, 1.1, .5)) for yy in np.arange(-40, 22.1, 2)]
        [b.rolo('ferro', (sx*2.1, -5.6, 44.5), (sx*1.7, yy, H+.8), .09, 6) for yy in (-38, -22, 17)]
    [b.caixa('ferro', (-1.7, yy-.10, H+.1), (1.7, yy+.10, H+.3), .9) for yy in np.arange(-40, 22, 1.0)]; [b.rolo('ferro', (-1.6, yy, H+.2), (1.6, yy+2, H+.2), .06, 5) for yy in np.arange(-40, 21, 2)]; b.caixa('chapa', (-.75, -40, H+.34), (.75, 22, H+.40), .9)   # passarela no meio
    b.caixa('chapa', (-2.8, 8, H+.9), (2.8, 18, H+5.), .9); [b.caixa('jan', (-2.85, yy, H+2.4), (-2.8, yy+1.5, H+3.6), g_) for yy, g_ in ((9, .1), (12, .2), (15, .05))]
    b.rolo('verm', (1.7, -40, H+2.05), (1.7, -40, H+2.3), .10, 10)
    for p in ((-2.2, -5.6, 45.4), (2.2, -5.6, 45.4), (-8, -5.6, H+1), (8, -5.6, H+1)): b.rolo('verm', p, (p[0], p[1], p[2]+.4), .28, 10)
    [b.rolo('lamp', (sx*6.5, -5.8, H-1.2), (sx*6.5, -5.8, H-.8), .42, 10) for sx in (-1, 1)]; return b.obj('guindaste', (x, y0, 0), (0, 0, giro)) if e == 1. else por(b.me('guindaste'), (x, y0, 0), (0, 0, giro), e)
def navio(x, y, giro, e=1.):
    """cargueiro encalhado que virou bairro: casco enorme, vigias acesas, proa por cima das casas"""
    b = Bloco(); g = RND(4); S = [(-60, 13, 0), (-40, 14, 0), (30, 14, 0), (48, 10, .5), (58, 4.5, 2.), (64, .4, 5.)]; Z = [0, 6, 14, 24]; K = [.55, .86, .97, 1.]; vs = []
    for sx, w, lev in S:
        for z, k in zip(Z, K): px = sx+(z/24)**1.4*7*(sx > 45); vs += [(px, -w*k, max(z, lev)), (px, w*k, max(z, lev))]
    n = 8; fs = []
    for i in range(len(S)-1):
        for j in range(3): a = i*n+j*2; fs += [(a, a+n, a+n+2, a+2), (a+1, a+3, a+n+3, a+n+1)]
        a = i*n; fs += [(a, a+1, a+n+1, a+n), (a+6, a+n+6, a+n+7, a+7)]
    fs += [(0, 2, 4, 6, 7, 5, 3, 1)]; b.poe('ferro', vs, fs, (1.1, .75, .65)); b.poe('lata', [(px*1., -w*1.003-.05, z) for px, w in ((-60, 13), (-40, 14), (30, 14)) for z in (13.5, 24)], [(0, 2, 3, 1), (2, 4, 5, 3)], (.5, .5, .6))
    [(b.rolo('breu', (px, -14.02, z), (px, -13.6, z), .55, 14), b.poe('jan', [(px+.42*math.cos(a), -14.06, z+.42*math.sin(a)) for a in np.arange(10)*.628], [tuple(range(10))], g.random())) for px in np.arange(-56, 30, 3.1) for z in (9., 12.2, 17.5, 20.6) if g.random() < .8]
    b.caixa('chapa', (-56, -11, 24), (-38, 11, 44), (1.25, 1.2, 1.1)); [b.poe('jan', [(px, -11.05, z), (px+1.3, -11.05, z), (px+1.3, -11.05, z+1.), (px, -11.05, z+1.)], [(0, 1, 2, 3)], g.random()) for px in np.arange(-55, -40, 2.2) for z in np.arange(26, 43, 3.)]; b.rolo('lata', (-47, 0, 44), (-47, 0, 56), 2.6, 20, (1.1, .5, .4)); [b.rolo('verm', (px, 0, z), (px, 0, z+.6), .4, 10) for px, z in ((-47, 56), (66, 26))]; [b.rolo('ferro', (px, 0, 24), (px, 0, 40), .5, 8) for px in (-20, 5, 28)]
    o = por(b.me('navio'), (x, y, -2), (0, .05, giro), e); return o
def teto(furo=(0., -24., 7.), claro=1.):
    """A CASCA: abóbada de chapas remendadas vista por dentro, com cavernas, lâmpadas e cabos"""
    g = RND(5); zt = lambda x, y: 80-.0042*x*x-.0006*max(0, y-60)**2; b = Bloco()
    for i, x in enumerate(np.arange(-112, 112, 4.6)):
        for j, y in enumerate(np.arange(-62, 215, 3.6)):
            if (x+2.3-furo[0])**2+(y+1.8-furo[1])**2 < furo[2]**2: continue
            w, l = g.uniform(4.6, 5.8), g.uniform(3.6, 4.7); cx, cy = x+2.3, y+1.8; z = zt(cx, cy)+g.uniform(0, .25); sl = -.0084*cx; a = g.normal(0, .05); u, v = V((math.cos(a), math.sin(a), sl)), V((-math.sin(a), math.cos(a), 0)); c = V((cx, cy, z)); q = (.62, .8, 1.05, .9, .5)[g.integers(5)]*claro
            P = [c-u*w/2-v*l/2, c+u*w/2-v*l/2, c+u*w/2+v*l/2, c-u*w/2+v*l/2]; b.poe(('chapa', 'zinco', 'ferro', 'chapa')[g.integers(4)], P, [(3, 2, 1, 0)], (q, q*g.uniform(.85, 1.), q*g.uniform(.75, 1.)))
    for y in np.arange(-55, 210, 15): # arco de treliça
        X = np.linspace(-108, 108, 37); A, C = [V((x, y, zt(x, y)-.5)) for x in X], [V((x, y, zt(x, y)-3.2)) for x in X]; [(b.rolo('ferro', p, q, .28, 6, .8), b.rolo('ferro', r, s, .28, 6, .8), b.rolo('ferro', p if i % 2 else r, s if i % 2 else q, .14, 5, .7)) for i, (p, q, r, s) in enumerate(zip(A, A[1:], C, C[1:]))]
        for x in np.arange(-70, 71, 20): z = zt(x, y)-3.2; q = g.uniform(3, 9); b.rolo('borr', (x, y, z), (x, y, z-q), .05, 5); b.rolo('lamp', (x, y, z-q-.5), (x, y, z-q), .45, 8, 1., .2)
    for x in (-60, -30, 0, 30, 60): Y = np.linspace(-60, 212, 30); [b.rolo('ferro', (x, p, zt(x, p)-1.8), (x, q, zt(x, q)-1.8), .3, 6, .75) for p, q in zip(Y, Y[1:])]
    o = b.obj('casca'); o.visible_shadow = False
    for x, y in ((-52, 52), (52, 52), (-56, 128), (56, 128)): # coluna que segura o céu
        b = Bloco(); z = zt(x, y); [b.rolo('ferro', (x+math.cos(a)*3.2, y+math.sin(a)*3.2, 0), (x+math.cos(a)*(3.2), y+math.sin(a)*3.2, z), .5, 7) for a in np.arange(6)*1.047]; [b.rolo('chapa', (x, y, h), (x, y, h+1.2), 3.9, 18, .9) for h in np.arange(4, z, 11)]; [b.rolo('verm', (x-4, y-2, h), (x-4, y-2, h+.5), .35, 8) for h in np.arange(20, z, 22)]; [b.rolo('ferro', (x, y, z-14), (x+math.cos(a)*16, y+math.sin(a)*16, zt(x+math.cos(a)*16, y+math.sin(a)*16)-2), .5, 6) for a in np.arange(6)*1.047]; b.obj('coluna')
    return zt
def chao():
    """pátio do porto: concreto molhado, trilhos, faixas gastas"""
    g = RND(8); s = No('patio'); p = s.n('ShaderNodeNewGeometry').outputs['Position']; im = bpy.data.images.load(lista('asfalto')[1], check_existing=True); t = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeVectorMath', {0: p, 1: (.25, .25, .25)}, operation='MULTIPLY').outputs[0]}, image=im).outputs[0]; n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': .35, 'Detail': 6.}).outputs[0]; po = s.n('ShaderNodeRGBToBW', {0: s.rampa(n, [(.47, (0, 0, 0)), (.53, (1, 1, 1))])}).outputs[0]
    sh = s.n('ShaderNodeMixShader', {0: s.conta('ADD', .10, s.conta('MULTIPLY', po, .62)), 1: s.n('ShaderNodeBsdfDiffuse', {0: s.mistura(1., t, srgb('#b09684'), 'MULTIPLY')}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.9, .9, .95, 1), 'Roughness': s.conta('SUBTRACT', .34, s.conta('MULTIPLY', po, .27))}).outputs[0]}).outputs[0]; ce.malha('patio', [(-130, -70, 0), (130, -70, 0), (130, 220, 0), (-130, 220, 0)], [(0, 1, 2, 3)], s.fim(fl.com_nevoa(s, sh)))
    b = Bloco(); [b.caixa('ferro', (x-.10, -60, 0), (x+.10, 78, .10), 1.3) for x in (-11.4, -10.6, 10.6, 11.4)]; [b.caixa('zinco', (x, y, .004), (x+w, y+l, .03), g.uniform(.5, 1.)) for x, y, w, l in zip(g.uniform(-9, 8, 46), g.uniform(-40, 70, 46), g.uniform(1, 3.4, 46), g.uniform(1, 3, 46))]; b.obj('trilho')
LUZES = []
def cidade(perto=True, tudo=True):
    """monta tudo. perto=False deixa a primeira fila sem enfeite (vista do alto)"""
    g = RND(21); materiais(); kit(); chao(); guindaste(); ch = 1. if perto else .55
    for l in (-1, 1): # ang: a frente das torres de x>0 olha para -x
        an = -l*math.pi/2 if False else (-math.pi/2 if l > 0 else math.pi/2)
        for i, y in enumerate(np.arange(-38, 74, 10.4)): torre(g, l*17., y+g.uniform(-.4, .4), an, g.uniform(9, 9.8), g.uniform(11, 19)+(4 if i % 3 == 0 else 0), 7., 'FTED' if perto else 'FE', ch)
        for y in np.arange(-36, 80, 11.2): torre(g, l*(30+g.uniform(0, 1)), y, an, 10., g.uniform(24, 38), 8., 'FED', .75*ch)
        for y in np.arange(-34, 90, 13.): torre(g, l*(46+g.uniform(0, 3)), y, an, 12., g.uniform(38, 54), 9., 'FE', .3)
        for y in np.arange(-34, 110, 17.): torre(g, l*(66+g.uniform(0, 4)), y, an, 16., g.uniform(50, 60), 10., 'F', .2)
    if tudo:
        for y, h0, h1, st, xm in ((80, 14, 24, 10.5, 46), (97, 28, 42, 12, 62), (118, 38, 54, 13.5, 78), (146, 48, 64, 16, 88), (180, 56, 72, 18, 92)):
            for x in np.arange(-xm, xm+1, st):
                if y in (80, 97, 118) and -2 < x < 32: h0_, h1_ = 8, 13
                else: h0_, h1_ = h0, h1
                torre(g, x+g.uniform(-1, 1), y+g.uniform(-2, 2), 0., st*.93, g.uniform(h0_, h1_), 9., 'F', .45 if y < 90 else .22)
        navio(38, 132, math.radians(-118), 1.); guindaste(-34, 112, e=1.15, giro=.5); guindaste(52, 96, e=1.05, giro=-.6)
    b = Bloco() # passarelas e fios entre as torres
    for _ in range(26 if perto else 12):
        l = g.choice([-1, 1]); y = g.uniform(-30, 72); z = g.uniform(6, 17); b.caixa('zinco', (min(l*24, l*30), y-.6, z), (max(l*24, l*30), y+.6, z+.08)); [b.rolo('ferro', (l*24, y+k, z+1), (l*30, y+k, z+1), .03, 5) for k in (-.6, .6)]
    for _ in range(90 if perto else 40): l = g.choice([-1, 1]); y = g.uniform(-34, 74); cabo(b, (l*g.uniform(17, 24), y, g.uniform(9, 18)), (l*g.uniform(30, 31), y+g.uniform(-6, 6), g.uniform(12, 26)), g.uniform(.5, 2.), .035, 10)
    for _ in range(9): # varal de lâmpadas por cima da praça
        y = g.uniform(-12, 70); P = cabo(b, (-17, y, g.uniform(9, 15)), (17, y+g.uniform(-5, 5), g.uniform(9, 15)), g.uniform(2, 3.6), .03, 16); [b.rolo('lamp', q-V((0, 0, .24)), q-V((0, 0, .06)), .075, 8) for q in P[1:-1]]
    b.obj('fiacao'); LUZES.clear()
    for x, y, z, c, e in ((-12, 6, 9, '#ffa04a', 5200), (12, 16, 9, '#ffb060', 5200), (-12, 44, 10, '#ff9440', 7000), (12, 58, 10, '#ffa854', 7000), (0, 78, 12, '#ffb868', 12000), (27, 10, 9, '#ff9a48', 2600), (27, 40, 10, '#5fd8d0', 2400), (-27, 20, 10, '#ff8a3c', 2600), (-27, 55, 11, '#ff7a90', 2400), (-42, 30, 24, '#ffa050', 9000), (42, 40, 24, '#ffa050', 9000), (-30, 108, 26, '#ff9a4a', 26000), (30, 100, 18, '#ffb060', 24000), (0, 140, 40, '#ff8a40', 40000)): ce.sc = bpy.context.scene; LUZES.append(ce.luz((x, y, z), c, e*2.2, 1.2))
    return teto() if tudo else None
AR = dict(noite=dict(amb='#23405e', famb=.8, lua='#6fa8d8', fl=.55, nev=('#173550', '#a8623c', 26, 330, 70)))
def ar(modo='noite', cam=None):
    c = AR[modo]; sc = bpy.context.scene; w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = srgb(c['amb']); b.inputs[1].default_value = c['famb']; nevoa(*c['nev'])
    l = bpy.data.lights.new('lua', 'SUN'); l.energy = c['fl']; l.color = srgb(c['lua'])[:3]; l.angle = .2; o = bpy.data.objects.new('lua', l); o.rotation_euler = (math.radians(38), math.radians(24), 0); sc.collection.objects.link(o); return o
def camera(larg=540, am=14):
    sc = bpy.context.scene; ce.sc = sc; cd = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cd); sc.collection.objects.link(o); sc.camera = o; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.clip_end = 500; cd.clip_start = .03
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = larg, round(larg*16/9); sc.view_settings.view_transform = 'Standard'; k = sc.cycles; k.samples = am; k.use_denoising = True; k.max_bounces = 3; k.diffuse_bounces = 1; k.glossy_bounces = 2; k.transparent_max_bounces = 12; k.caustics_reflective = k.caustics_refractive = False; k.sample_clamp_indirect = 3.; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('NUCLEOS', 4)); return o
def mira(o, de, para, lente, rola=0.): o.location = de; o.rotation_euler = ((V(para)-V(de)).to_track_quat('-Z', 'Y').to_matrix()@Matrix.Rotation(rola, 3, 'Z')).to_euler(); o.data.lens = lente
if __name__ == '__main__':
    t = time.time(); limpar(); o = camera(int(sys.argv[2]) if len(sys.argv) > 2 else 360, int(os.environ.get('AM', 10))); cidade(os.environ.get('PERTO', '0') == '1'); ar(); V_ = eval(os.environ.get('CAM', '((1.2, -30, 73), (0, 22, 40), 15)')); mira(o, *V_)
    print('monta', round(time.time()-t), 'objetos', len(bpy.data.objects), flush=True); t = time.time(); bpy.context.scene.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True); print('render', round(time.time()-t))
