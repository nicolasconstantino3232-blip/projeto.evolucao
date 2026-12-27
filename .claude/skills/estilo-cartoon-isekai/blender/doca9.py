"""DOCA 9: cidade de sucata em um porto seco, debaixo de um teto de chapas remendadas. Um lugar só: qualquer câmera mostra a mesma cidade.
python doca9.py <saida.png> [largura]   ·   em outra cena: import doca9 as d9; d9.cidade(); d9.ar('noite')
Medidas em metros. Praça das docas: x de -16 a 16, y de -10 a 74. Guindaste em y=34, lança até y=-6, altura 27. Teto (Casca) a 80 m."""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import floresta as fl, cenarios as ce; from texturas import lista
FRIO = srgb('#1f3a58'); BAIXO = []; RND = np.random.default_rng
def com_nevoa(s, sh, forca=1.):
    """névoa com altura: embaixo a luz da rua, em cima a cor do teto"""
    d = s.n('ShaderNodeCameraData').outputs['View Distance']; a, z = s.n('ShaderNodeValue', label='ini'), s.n('ShaderNodeValue', label='fim'); c, b = s.n('ShaderNodeRGB', label='cor'), s.n('ShaderNodeRGB', label='baixa'); h = s.n('ShaderNodeValue', label='topo'); h.outputs[0].default_value = 40.
    f = s.conta('POWER', s.n('ShaderNodeMapRange', {0: d, 1: a.outputs[0], 2: z.outputs[0], 3: 0., 4: .96*forca}).outputs[0], .75); po = s.n('ShaderNodeSeparateXYZ', {0: s.n('ShaderNodeNewGeometry').outputs['Position']}).outputs; al = po[2]; de = s.conta('MULTIPLY', s.n('ShaderNodeMapRange', {0: po[1], 1: -84., 2: -44.}).outputs[0], s.n('ShaderNodeMapRange', {0: s.conta('ABSOLUTE', po[0]), 1: 96., 2: 140., 3: 1., 4: 0.}).outputs[0])   # quente só dentro da cidade; lá fora, noite azul
    cc = s.mistura(s.conta('POWER', s.n('ShaderNodeMapRange', {0: al, 1: 0., 2: h.outputs[0]}).outputs[0], .6), s.mistura(de, FRIO, b.outputs[0]), c.outputs[0]); fl.NEVOA.append((c.outputs[0], a.outputs[0], z.outputs[0])); BAIXO.append((b.outputs[0], h.outputs[0]))
    lp = s.n('ShaderNodeLightPath'); lp = s.conta('MAXIMUM', lp.outputs['Is Camera Ray'], lp.outputs['Is Glossy Ray']); return s.n('ShaderNodeMixShader', {0: s.conta('MULTIPLY', f, lp), 1: sh, 2: s.n('ShaderNodeEmission', {0: cc}).outputs[0]}).outputs[0]
fl.com_nevoa = com_nevoa
def nevoa(cor, baixa, ini, fim, topo=40.):
    fl.nevoa(cor, ini, fim)
    for b, h in BAIXO: b.default_value = srgb(baixa); h.default_value = topo
# ---------- materiais ----------
MT = {}
PAL = ('#c4553a', '#3f7f86', '#d6a043', '#74905c', '#8d929c', '#b06a3c', '#3f5f86', '#bdb49e', '#7c4440', '#4f8f7c', '#cf7a34')
PBR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'texturas', 'pbr'); SUJEIRA = [True]
def _img(nome, cor=True):
    i = bpy.data.images.load(os.path.join(PBR, nome+'.jpg'), check_existing=True)
    if not cor: i.colorspace_settings.name = 'Non-Color'
    return i
def peca(s):
    """coordenada, sorteio e eixo da peça. Solta: vêm do objeto. Fundida (funde()): vêm dos atributos oc, orr e ox"""
    ax = s.n('ShaderNodeAttribute', attribute_name='ox').outputs['Vector']; fu = s.n('ShaderNodeVectorMath', {0: ax}, operation='LENGTH').outputs['Value']; vm = lambda f_, a, b: s.n('ShaderNodeMix', {0: f_, 4: a, 5: b}, data_type='VECTOR').outputs[1]
    oi = s.n('ShaderNodeMix', {0: fu, 2: s.n('ShaderNodeObjectInfo').outputs['Random'], 3: s.n('ShaderNodeAttribute', attribute_name='orr').outputs['Fac']}).outputs[0]; return oi, vm(fu, s.n('ShaderNodeTexCoord').outputs['Object'], s.n('ShaderNodeAttribute', attribute_name='oc').outputs['Vector']), ax, fu, vm
def metal(nome, tex, escala=2., tons=None, gasto=0., brilho=.16, claro=1., relevo=.55, descasca=False, giro=None):
    """METAL DE SUCATA em alta: cor, relevo e brilho vindos de foto 2K (texturas/pbr). descasca=True: a tinta ganha o tom da peça e a ferrugem da foto aparece onde ela caiu. Por cima: escorrido de chuva, manchas grandes e sujeira nas frestas"""
    s = No(nome); oi, ob, *_ = peca(s); p = s.n('ShaderNodeVectorMath', {0: ob, 1: s.n('ShaderNodeCombineXYZ', {'X': s.conta('MULTIPLY', oi, 37.), 'Y': s.conta('MULTIPLY', oi, 11.), 'Z': s.conta('MULTIPLY', oi, 19.)}).outputs[0]}, operation='ADD').outputs[0]
    uv = s.n('ShaderNodeVectorMath', {0: p, 1: (1/escala,)*3}, operation='MULTIPLY').outputs[0]; img = lambda q, c=True, v=None: s.n('ShaderNodeTexImage', {0: v or uv}, image=_img(q, c), projection='BOX', projection_blend=.12).outputs[0]
    t = img(tex+'_cor'); alt = s.n('ShaderNodeRGBToBW', {0: img(tex+'_alt', False)}).outputs[0]; rug = s.n('ShaderNodeRGBToBW', {0: img(tex+'_rug', False)}).outputs[0]; vc = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]
    tom = s.rampa(oi, [(i/len(tons), srgb(h)) for i, h in enumerate(tons)], 'CONSTANT') if tons else None; cl = lambda c, k: s.mistura(1., c, (k, k, k, 1), 'MULTIPLY')
    if descasca: # a foto é amarela sobre ferrugem: o verde separa tinta de ferrugem
        sep = s.n('ShaderNodeSeparateColor', {0: t}); m = s.n('ShaderNodeMapRange', {0: sep.outputs[1], 1: .12, 2: .26}).outputs[0]; v = s.n('ShaderNodeMapRange', {0: sep.outputs[1], 1: .15, 2: .75, 3: .62*claro, 4: 1.22*claro}).outputs[0]; c = s.mistura(m, cl(t, 1.15), s.mistura(1., tom, v, 'MULTIPLY'))
    else:
        c = cl(t, claro)
        if tons: c = s.mistura(.62, c, s.mistura(1., tom, s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeRGBToBW', {0: t}).outputs[0], 1: .02, 2: .40, 3: .30*claro, 4: 1.35*claro}).outputs[0], 'MULTIPLY'))
    c = s.mistura(1., c, vc, 'MULTIPLY'); es = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: (3.4, 3.4, .32)}, operation='MULTIPLY').outputs[0], 'Scale': 1., 'Detail': 4.}).outputs[0]; ma = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': .45, 'Detail': 3.}).outputs[0]
    c = s.mistura(1., c, s.rampa(es, [(.36, (.34, .27, .25)), (.50, (1, 1, 1))]), 'MULTIPLY'); c = s.mistura(1., c, s.rampa(ma, [(.32, (.62, .60, .66)), (.62, (1.12, 1.08, 1.02))]), 'MULTIPLY')
    if SUJEIRA[0]: c = s.mistura(1., c, s.rampa(s.n('ShaderNodeAmbientOcclusion', {'Distance': .55}, samples=2).outputs[1], [(.15, (.22, .18, .20)), (.75, (1, 1, 1))]), 'MULTIPLY')
    n = s.n('ShaderNodeBump', {'Height': alt, 'Strength': relevo, 'Distance': .035*escala/2}).outputs[0]; sh = s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': n}).outputs[0]; rg_ = s.n('ShaderNodeMapRange', {0: rug, 1: .1, 2: .9, 3: .20, 4: .62}).outputs[0]
    sh = s.n('ShaderNodeMixShader', {0: s.n('ShaderNodeMapRange', {0: rug, 1: .15, 2: .85, 3: brilho*2.1, 4: brilho*.45}).outputs[0], 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {0: s.mistura(.45, (1, .95, .90, 1), c), 'Roughness': rg_, 'Normal': n}).outputs[0]}).outputs[0]; return s.fim(fl.com_nevoa(s, sh))
def janela():
    """vidro aceso COM CÔMODO DENTRO: o raio de visão entra no vidro e acha parede do fundo, laterais, teto, estante e gente. A janela muda conforme a câmera passa"""
    s = No('janela'); K = s.conta; oi, ob_, ax, fu, vm = peca(s); v = s.n('ShaderNodeSeparateColor', {0: s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]}).outputs[0]; r = K('FRACT', K('ADD', K('MULTIPLY', oi, 7.31), K('MULTIPLY', v, 3.77))); r2 = K('FRACT', K('MULTIPLY', r, 17.7))
    c = s.rampa(r, [(0., srgb('#ffb04a')), (.24, srgb('#ffcf7a')), (.42, srgb('#ff8a34')), (.55, srgb('#ffe9b8')), (.62, srgb('#6fe0d0')), (.67, srgb('#2a2433'))], 'CONSTANT'); s.m.cycles.emission_sampling = 'NONE'; aceso_ = s.n('ShaderNodeRGBToBW', {0: s.rampa(r, [(0., (1, 1, 1)), (.67, (.05, .05, .05))], 'CONSTANT')}).outputs[0]
    ay = s.n('ShaderNodeVectorMath', {0: (0, 0, 1), 1: ax}, operation='CROSS_PRODUCT').outputs[0]; dt = lambda a, b: s.n('ShaderNodeVectorMath', {0: a, 1: b}, operation='DOT_PRODUCT').outputs['Value']; loc_ = lambda q: s.n('ShaderNodeCombineXYZ', {'X': dt(q, ax), 'Y': dt(q, ay), 'Z': dt(q, (0, 0, 1))}).outputs[0]; inc = s.n('ShaderNodeNewGeometry').outputs['Incoming']
    P = s.n('ShaderNodeSeparateXYZ', {0: vm(fu, ob_, loc_(ob_))}); D = s.n('ShaderNodeSeparateXYZ', {0: vm(fu, s.n('ShaderNodeVectorTransform', {0: inc}, vector_type='VECTOR', convert_from='WORLD', convert_to='OBJECT').outputs[0], loc_(inc))}); dx, dy, dz = (K('MULTIPLY', D.outputs[i], -1.) for i in range(3)); ady = K('MAXIMUM', K('ABSOLUTE', dy), .06); W, H, PR = 1.9, 2.5, 1.25; px = K('ADD', P.outputs[0], K('MULTIPLY', r2, W)); pz = P.outputs[2]
    def lado(p, d, w): d_ = s.n('ShaderNodeMapRange', {0: K('ABSOLUTE', d), 1: 0., 2: 1., 3: .001, 4: 1.}).outputs[0]; q = K('FLOORED_MODULO', p, w); return K('DIVIDE', s.n('ShaderNodeMix', {0: K('GREATER_THAN', d, 0.), 2: q, 3: K('SUBTRACT', w, q)}).outputs[0], d_)
    tx, tz, ty = lado(px, dx, W), lado(pz, dz, H), K('DIVIDE', PR, ady); t = K('MINIMUM', ty, K('MINIMUM', tx, tz)); hx_, hz_, hy_ = K('ADD', px, K('MULTIPLY', dx, t)), K('FLOORED_MODULO', K('ADD', pz, K('MULTIPLY', dz, t)), H), K('MULTIPLY', ady, t)
    fundo, late = K('LESS_THAN', K('ABSOLUTE', K('SUBTRACT', t, ty)), .001), K('LESS_THAN', K('ABSOLUTE', K('SUBTRACT', t, tx)), .001); br = K('ADD', K('MULTIPLY', fundo, .95), K('ADD', K('MULTIPLY', late, .52), K('MULTIPLY', K('SUBTRACT', 1., K('MAXIMUM', fundo, late)), .34)))
    br = K('MULTIPLY', br, s.n('ShaderNodeMapRange', {0: hz_, 1: .2, 2: 2.3, 3: .55, 4: 1.35}).outputs[0]) # teto mais claro: a lâmpada fica no alto
    est = K('MAXIMUM', K('LESS_THAN', K('FRACT', K('DIVIDE', hz_, .43)), .10), K('LESS_THAN', s.n('ShaderNodeTexWhiteNoise', {0: s.n('ShaderNodeCombineXYZ', {'X': K('FLOOR', K('DIVIDE', hx_, .13)), 'Y': K('FLOOR', K('DIVIDE', hz_, .43)), 'Z': oi}).outputs[0]}, noise_dimensions='3D').outputs[0], K('MULTIPLY', K('LESS_THAN', K('FRACT', K('DIVIDE', hz_, .43)), .62), .55))); br = K('MULTIPLY', br, K('SUBTRACT', 1., K('MULTIPLY', K('MULTIPLY', fundo, est), .55)))
    tp = K('DIVIDE', .55, ady); gx, gz = K('SUBTRACT', K('FLOORED_MODULO', K('ADD', px, K('MULTIPLY', dx, tp)), W), K('ADD', .45, K('MULTIPLY', K('FRACT', K('MULTIPLY', r, 53.)), 1.))), K('ADD', pz, K('MULTIPLY', dz, tp)); q2 = lambda a, b: K('ADD', K('POWER', K('DIVIDE', gx, a), 2.), K('POWER', K('DIVIDE', K('SUBTRACT', gz, b[0]), b[1]), 2.)); gente = K('MULTIPLY', K('MAXIMUM', K('LESS_THAN', q2(.15, (1.56, .17)), 1.), K('LESS_THAN', q2(.25, (.85, .60)), 1.)), K('GREATER_THAN', K('FRACT', K('MULTIPLY', r, 91.)), .52)); br = K('MULTIPLY', br, K('SUBTRACT', 1., K('MULTIPLY', gente, .80)))
    return s.fim(fl.com_nevoa(s, s.n('ShaderNodeEmission', {0: c, 1: K('MULTIPLY', K('MULTIPLY', br, 1.75), aceso_)}).outputs[0], .55))
def aceso(nome, cor, f=3., nev=.45): m = ce.aceso(nome, cor, f, nev); m.cycles.emission_sampling = 'NONE'; return m
def pano_mat():
    s = No('pano_'); p = peca(s)[1]; h = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeVectorMath', {0: p, 1: (2.2,)*3}, operation='MULTIPLY').outputs[0]}, image=_img('rough_linen_alt', False), projection='BOX', projection_blend=.1).outputs[0]; v = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 2.6, 'Detail': 4.}).outputs[0]; c = s.mistura(1., s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], s.rampa(v, [(.3, (.55, .50, .50)), (.6, (1.05, 1.02, 1.)) ]), 'MULTIPLY'); return s.fim(fl.com_nevoa(s, s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': s.n('ShaderNodeBump', {'Height': h, 'Strength': .5, 'Distance': .01}).outputs[0]}).outputs[0]))
def materiais():
    MT.clear(); fl.NEVOA.clear(); BAIXO.clear()
    MT.update(lata=metal('lata', 'paintedmetal009', 2.6, PAL, brilho=.20, descasca=True), cont=metal('cont', 'paintedmetal009', 4.6, ('#b8482f', '#2f6f7c', '#d09a34', '#4a7a54', '#8a8f9a', '#a85a2c', '#2f4f7a'), brilho=.15, descasca=True, relevo=.45), zinco=metal('zinco', 'worn_corrugated_iron', 2.2, None, brilho=.20, claro=1.5, relevo=.8), chapa=metal('chapa', 'metalplates013', 2.8, ('#a89c8c', '#8c7a6a', '#7a8288', '#9a6a4a', '#b0a898', '#6f7c78', '#a8744c'), brilho=.22, claro=1.25, relevo=.7), ferro=metal('ferro', 'rusty_metal_04', 2.2, None, brilho=.13, claro=1.45), grade=metal('grade', 'metalwalkway014', 1.1, None, brilho=.18, claro=1.1, relevo=1.), faixa=metal('faixa', 'paintedmetal016', 1.5, None, brilho=.16, claro=1.1), faixao=metal('faixao', 'paintedmetal016', 9., None, brilho=.16, claro=1.05), bronze=metal('bronze', 'rust007', 1.6, None, brilho=.12, claro=1.1), casco=metal('casco', 'rusty_metal_04', 17., None, brilho=.10, claro=1.5), tinta=ce.pinta('tinta_chao', ('#4a4038', '#9a7a3c', '#d8aa4a', '#e8bc58'), 1.1, relevo=.1), breu=ce.liso('breu_', '#0b0a10'), borr=ce.liso('borr_', '#15131a'), jan=janela(), farol=aceso('farol_', '#fff0c8', 5.), verm=aceso('verm_', '#ff3a24', 6.), lamp=aceso('lamp_d', '#ffc070', 7.), pano=pano_mat())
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
FIXO = []
def funde(nome='cidade_fixa', objs=None):
    """junta tudo que não se mexe em UMA malha. Milhares de objetos fazem o Cycles refazer a cena inteira a cada quadro em que algo anda (5 s); fundidos, 1 s. Guarda oc (posição dentro da peça), ox (eixo x da peça) e orr (sorteio) para as texturas não mudarem"""
    bpy.context.view_layer.update(); mats = {m.name for m in MT.values()}; mex = {a.name for t in ANIMA for a in t if isinstance(a, bpy.types.Object)}; g = RND(4); L = [o for o in (objs or bpy.context.scene.objects) if o.type == 'MESH' and o.name not in mex and o.data.materials and all(m and m.name in mats for m in o.data.materials) and o.visible_shadow]
    slots = [m.name for m in MT.values()]; C = {}; CO, OC, OX, OR, CR, LV, LT, MI = [[] for _ in range(8)]; base = 0
    for o in L:
        m = o.data
        if m.name not in C:
            nv, nl, np_ = len(m.vertices), len(m.loops), len(m.polygons); co = np.empty(nv*3, np.float32); m.vertices.foreach_get('co', co); lv = np.empty(nl, np.int32); m.loops.foreach_get('vertex_index', lv); lt = np.empty(np_, np.int32); m.polygons.foreach_get('loop_total', lt); mi = np.empty(np_, np.int32); m.polygons.foreach_get('material_index', mi); cr = np.ones(nv*4, np.float32); 'cor' in m.attributes and m.attributes['cor'].data.foreach_get('color', cr); C[m.name] = (co.reshape(-1, 3), lv, lt, np.array([slots.index(x.name) for x in m.materials], np.int32)[mi], cr.reshape(-1, 4))
        co, lv, lt, mi, cr = C[m.name]; M_ = np.array(o.matrix_world, np.float32); q = co@M_[:3, :3].T; ax = M_[:3, 0]/np.linalg.norm(M_[:3, 0]); n = len(co); CO.append(q+M_[:3, 3]); OC.append(q); OX.append(np.broadcast_to(ax, (n, 3))); OR.append(np.full(n, g.random(), np.float32)); CR.append(cr); LV.append(lv+base); LT.append(lt); MI.append(mi); base += n
    CO, LV, LT = np.concatenate(CO), np.concatenate(LV), np.concatenate(LT); m = bpy.data.meshes.new(nome); m.vertices.add(len(CO)); m.vertices.foreach_set('co', CO.ravel()); m.loops.add(len(LV)); m.loops.foreach_set('vertex_index', LV); m.polygons.add(len(LT)); m.polygons.foreach_set('loop_start', np.concatenate([[0], np.cumsum(LT)[:-1]]).astype(np.int32)); m.polygons.foreach_set('material_index', np.concatenate(MI))
    for n_, t_, c_, d_ in (('oc', 'FLOAT_VECTOR', 'vector', OC), ('ox', 'FLOAT_VECTOR', 'vector', OX), ('orr', 'FLOAT', 'value', OR), ('cor', 'FLOAT_COLOR', 'color', CR)): m.attributes.new(n_, t_, 'POINT').data.foreach_set(c_, np.concatenate(d_).ravel())
    [m.materials.append(MT[k]) for k in MT]; m.update(calc_edges=True); m.polygons.foreach_set('use_smooth', [False]*len(LT)); bpy.data.batch_remove(L); o = por(m, (0, 0, 0)); FIXO.append(o); return o
def bate(a, b):
    """a linha de a até b cruza alguma parede da cidade?"""
    a, b = V(a), V(b); d = b-a; L = d.length; return any(o.ray_cast(a, d/L, distance=L)[0] for o in FIXO) if L > 1e-5 else False
def dentro(p):
    """p está dentro de um sólido? raio em 3 sentidos que acerta a face por trás"""
    n = 0
    for d in ((0, 0, 1), (1, .02, .01), (-.02, 1, .01)):
        H = [h for h in (o.ray_cast(V(p), V(d).normalized(), distance=30) for o in FIXO) if h[0]]
        if H: h = min(H, key=lambda h: (h[1]-V(p)).length); n += h[2].dot(V(d)) > .05
    return n >= 2
def cabe(p, r=.30, h0=.22, h1=1.78):
    """cabe uma pessoa em pé em p?"""
    p = V(p); return not any(bate(p+V((x, y, z)), p+V((-x, -y, z))) for z in (h0, .7, 1.2, h1) for x, y in ((r, r), (r, -r), (r, 0), (0, r))) and not bate(p+V((0, 0, h0)), p+V((0, 0, h1))) and not dentro(p+V((0, 0, 1.)))
def cabe_caixa(p, R, m, M):
    """cabe a caixa m..M (cantos no eixo da peça, giro R) em p?"""
    C = [V(p)+R@V((x, y, z)) for x in (m[0], (m[0]+M[0])/2, M[0]) for y in (m[1], (m[1]+M[1])/2, M[1]) for z in (m[2], M[2])]; k = lambda i, j, h: C[i*6+j*2+h]; return not any(bate(a, b) for a, b in [(k(i, j, 0), k(i, j, 1)) for i in range(3) for j in range(3)]+[(k(0, j, h), k(2, j, h)) for j in range(3) for h in (0, 1)]+[(k(i, 0, h), k(i, 2, h)) for i in range(3) for h in (0, 1)]+[(k(0, 0, 0), k(2, 2, 1)), (k(2, 0, 0), k(0, 2, 1))]) and not dentro((V(C[0])+V(C[-1]))/2)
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
    fs += [(0, 2, 4, 6, 7, 5, 3, 1)]; b.poe('casco', vs, fs, (1.1, .75, .65)); b.poe('casco', [(px*1., -w*1.003-.05, z) for px, w in ((-60, 13), (-40, 14), (30, 14)) for z in (13.5, 24)], [(0, 2, 3, 1), (2, 4, 5, 3)], (.45, .62, .9))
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
    g = RND(8); s = No('patio'); p = s.n('ShaderNodeNewGeometry').outputs['Position']; img = lambda q, e, c=True: s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeVectorMath', {0: p, 1: (1/e,)*3}, operation='MULTIPLY').outputs[0]}, image=_img(q, c)).outputs[0]; n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': .35, 'Detail': 6.}).outputs[0]; q_ = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': .11, 'Detail': 4.}).outputs[0]
    lu = s.n('ShaderNodeRGBToBW', {0: s.rampa(q_, [(.36, (0, 0, 0)), (.68, (1, 1, 1))])}).outputs[0]; t = s.mistura(lu, s.mistura(1., img('concrete042c_cor', 5.2), (1.12, 1.02, .95, 1), 'MULTIPLY'), s.mistura(1., img('asphalt025c_cor', 3.1), (1.9, 1.72, 1.62, 1), 'MULTIPLY')); alt = s.n('ShaderNodeRGBToBW', {0: s.mistura(lu, img('concrete042c_alt', 5.2, False), img('asphalt025c_alt', 3.1, False))}).outputs[0]
    po = s.n('ShaderNodeRGBToBW', {0: s.rampa(s.conta('SUBTRACT', n, s.conta('MULTIPLY', alt, .035)), [(.535, (0, 0, 0)), (.60, (1, 1, 1))])}).outputs[0]; nb = s.n('ShaderNodeBump', {'Height': alt, 'Strength': .75, 'Distance': .05}).outputs[0]; on = s.n('ShaderNodeBump', {'Height': s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 5., 'Detail': 2.}).outputs[0], 'Strength': .05, 'Distance': .03}).outputs[0]; t = s.mistura(s.conta('MULTIPLY', po, .72), t, s.mistura(1., t, (.46, .43, .48, 1), 'MULTIPLY'))
    sh = s.n('ShaderNodeMixShader', {0: s.conta('ADD', .10, s.conta('MULTIPLY', po, .58)), 1: s.n('ShaderNodeBsdfDiffuse', {0: t, 'Normal': nb}).outputs[0], 2: s.n('ShaderNodeMixShader', {0: po, 1: s.n('ShaderNodeBsdfGlossy', {0: (.9, .9, .95, 1), 'Roughness': .38, 'Normal': nb}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.92, .92, .97, 1), 'Roughness': .06, 'Normal': on}).outputs[0]}).outputs[0]}).outputs[0]; ce.malha('patio', [(-130, -70, 0), (130, -70, 0), (130, 220, 0), (-130, 220, 0)], [(0, 1, 2, 3)], s.fim(fl.com_nevoa(s, sh)))
    b = Bloco(); [b.caixa('ferro', (x-.10, -60, 0), (x+.10, 78, .10), 1.3) for x in (-11.4, -10.6, 10.6, 11.4)]; [b.caixa('zinco', (x, y, .004), (x+w, y+l, .031+.0004*k), g.uniform(.5, 1.)) for k, x, y, w, l in zip(range(46), g.uniform(-9, 8, 46), g.uniform(-40, 70, 46), g.uniform(1, 3.4, 46), g.uniform(1, 3, 46))]; b.obj('trilho')
LUZES = []; ANIMA = []
CORES_CONT = [tuple(np.array(srgb(h)[:3])*2.1) for h in ('#c8583a', '#4f8f9c', '#d8a848', '#6a9a6a', '#9a9aa4', '#8a5a94')]
def porto():
    """AS DOCAS DE CARREGAMENTO, na boca da cidade: DOCA 9 pintado no pátio, faixas, pilhas de contêineres, carretas com farol aceso, barracas de toldo listrado e refletores. É o que enche a vista do alto"""
    g = RND(91); b = Bloco(); sc = bpy.context.scene
    for t, y, e in (('DOCA', -44.5, 7.6), ('9', -60.5, 17.)):
        cu = bpy.data.curves.new('pintura_chao', 'FONT'); cu.body = t; cu.size = e; cu.align_x = 'CENTER'
        try: cu.font = bpy.data.fonts.load('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', check_existing=True)
        except RuntimeError: pass
        cu.materials.append(MT['tinta']); o = bpy.data.objects.new('pintura_chao', cu); o.location = (0, y, .052); sc.collection.objects.link(o)
    for y in np.arange(-66, 72, 4.): # faixas da pista e vagas
        for x in (-8.7, 8.7): b.caixa('tinta', (x-.13, y, .012), (x+.13, y+2.5, .03))
    for l in (-1, 1): [b.caixa('tinta', (l*11.2-2.4, y, .012), (l*11.2+2.4, y+.2, .03)) for y in np.arange(-66, -30, 3.2)]
    def pilha(x, y, a, n):
        for k in range(n): c = CORES_CONT[g.integers(6)]; d = g.normal(0, .12); b.caixa('cont' if g.random() < .75 else 'lata', (x-1.25+d, y-3.05, k*2.6+.02), (x+1.25+d, y+3.05, k*2.6+2.55), c, (0, 0, a+g.normal(0, .015))); [b.caixa('ferro', (x+d+q-.05, y-3.11, k*2.6+.15), (x+d+q+.05, y-3.04, k*2.6+2.4), 1.2) for q in (-.55, .55)]
        if g.random() < .30: b.rolo('verm' if g.random() < .5 else 'farol', (x, y, n*2.6), (x, y, n*2.6+.5), .24, 7)
    for l in (-1, 1):
        for x in np.arange(17.5, 104, 3.05):
            for y in (-63, -56.6, -50.2, -43.8):
                rua = 26 < x < 29.5 or 46 < x < 50 or 70 < x < 75
                if not rua and g.random() < (.86 if y < -45 else .5) and not (y > -46 and x > 13 and g.random() < .5): pilha(l*x, y+g.normal(0, .12), 0, int(g.integers(1, 5)))
        for y in (-62, -53, -38.5): # carreta com cabine, farol e lanterna
            x = l*11.4; c = CORES_CONT[g.integers(6)]; b.caixa('cont', (x-1.3, y-4.6, 1.2), (x+1.3, y+4.2, 4.0), c); b.caixa('ferro', (x-1.2, y-6.8, .7), (x+1.2, y+4.3, 1.15), .8); b.caixa('lata', (x-1.25, y-6.9, .9), (x+1.25, y-4.9, 3.5), CORES_CONT[g.integers(6)]); b.caixa('jan', (x-1.05, y-6.95, 2.2), (x+1.05, y-6.88, 3.2), .1); [b.rolo('farol', (x+q, y-7.02, 1.35), (x+q, y-6.9, 1.35), .2, 9) for q in (-.85, .85)]; [b.rolo('verm', (x+q, y+4.25, 1.5), (x+q, y+4.36, 1.5), .16, 7) for q in (-1., 1.)]; [b.rolo('breu', (x+q, y+w, .5), (x+q*1.22, y+w, .5), .5, 12) for q in (-1.05, 1.05) for w in (-6, -3.4, 2., 3.3)]
        for y in np.arange(-64, -36, 9.): # refletor alto
            x = l*15.; b.rolo('ferro', (x, y, 0), (x, y, 11), .13, 6); b.caixa('ferro', (x-1.1, y-.2, 10.8), (x+1.1, y+.2, 11.5)); [b.rolo('farol', (x+q-l*.05, y, 10.72), (x+q-l*.05, y, 10.85), .28, 8) for q in (-.7, 0, .7)]
        [ce.luz((l*13.6, y, 10.), c, 5200, .5) for y, c in ((-59.5, '#ffd8a0'), (-41.5, '#ffc070'))]; [ce.luz((l*x, -54, 14.), c, 11000, 1.) for x, c in ((28, '#ffa850'), (48, '#58c0e0'), (73, '#ff9444'))]
    for _ in range(46): # barracas: toldo listrado visto de cima
        x, y = g.uniform(-13.4, 13.4), g.uniform(-33, 74)
        if abs(x) < 3.6 or (x > 1 and -24 < y < 6) or (x > 4 and 6 < y < 36): continue
        w, d = g.uniform(1.3, 2.1), g.uniform(1.1, 1.6); z = g.uniform(2.35, 2.8); c1 = srgb(('#d84a34', '#e8a83a', '#3f98a4', '#6fa052', '#9a5a9a', '#e87a30')[g.integers(6)])[:3]; n = 8
        for k in range(n): a0, a1 = x-w+2*w*k/n, x-w+2*w*(k+1)/n; b.poe('pano', [(a0, y-d, z), (a1, y-d, z), (a1, y, z+.7), (a0, y, z+.7), (a1, y+d, z), (a0, y+d, z), (a0, y-d, z-.28), (a1, y-d, z-.28)], [(0, 1, 2, 3), (3, 2, 4, 5), (6, 7, 1, 0)], c1 if k % 2 else (.90, .84, .70))
        [b.rolo('ferro', (x+p*w*.94, y+q*d*.94, 0), (x+p*w*.94, y+q*d*.94, z), .035, 5) for p in (-1, 1) for q in (-1, 1)]; b.caixa('chapa', (x-w*.85, y-d*.7, .1), (x+w*.85, y-d*.15, .95), (1.1, .9, .7)); b.rolo('lamp', (x, y-.1, z+.02), (x, y-.1, z+.24), .11, 7); [b.caixa('pano', (x+q-.14, y-d*.6, .95), (x+q+.14, y-d*.3, 1.2), CORES_CONT[g.integers(6)]) for q in np.linspace(-w*.6, w*.6, 4)]
    b.obj('porto')
def bola(b, m, c, r, cor=1., n=9, ac=1.):
    c = V(c); P = [c+V((0, 0, r*ac))]+[c+V((math.cos(j/n*6.2832)*math.sin(t)*r, math.sin(j/n*6.2832)*math.sin(t)*r, math.cos(t)*r*ac)) for t in (.62, 1.25, 1.9, 2.55) for j in range(n)]+[c-V((0, 0, r*ac))]; k = len(P)-1
    b.poe(m, P, [(0, 1+j, 1+(j+1) % n) for j in range(n)]+[(1+i*n+j, 1+(i+1)*n+j, 1+(i+1)*n+(j+1) % n, 1+i*n+(j+1) % n) for i in range(3) for j in range(n)]+[(1+3*n+j, k, 1+3*n+(j+1) % n) for j in range(n)], cor)
def m_gente(g, pose=0):
    """morador de longe: cabeça, cabelo, casaco, calça e bota; olha para -y. poses: 0 parado, 1 acenando, 2 debruçado, 3 carregando caixa, 4 andando"""
    b = Bloco(); R_ = lambda *L: srgb(L[g.integers(len(L))])[:3]; pele, cab, cas, cal = R_('#f0c49a', '#c98a5a', '#8a5636', '#e0a878'), R_('#241a20', '#5a3220', '#c8a050', '#8a8a92', '#7a2a24'), R_('#c84a3a', '#2f6f7c', '#d09a34', '#5a7a44', '#7a4a7a', '#d8d0b8', '#3a4a6a'), R_('#2a3048', '#4a3a30', '#3a3a3e', '#5a5044'); inc = .38 if pose == 2 else 0.; h = lambda z: -inc*max(0, z-.9)*1.0
    for sx in (-1, 1): k = .22*sx if pose == 4 else 0; b.rolo('pano', (sx*.10, k*1., .10), (sx*.09, h(.9), .88), .075, 8, cal, .10); b.caixa('pano', (sx*.10-.07, k-.17, 0), (sx*.10+.07, k+.09, .12), (.10, .08, .09))
    b.rolo('pano', (0, h(.82), .80), (0, h(1.45), 1.45), .20, 10, cas, .15); b.rolo('pano', (0, h(1.40), 1.40), (0, h(1.52), 1.52), .13, 9, R_('#e23a28', '#e8d8b0', '#3f7f86')); bola(b, 'pano', (0, h(1.7)-.01, 1.70), .19, pele, 10, 1.08); bola(b, 'pano', (0, h(1.76)+.05, 1.77), .205, cab, 10, 1.); om = [V((sx*.19, h(1.4), 1.40)) for sx in (-1, 1)]
    mk = {0: ((-.27, -.04, .82), (.27, -.04, .82)), 1: ((-.27, -.04, .82), (.44, -.16, 1.98)), 2: ((-.24, -.62, 1.02), (.24, -.62, 1.02)), 3: ((-.20, -.42, 1.10), (.20, -.42, 1.10)), 4: ((-.25, -.26, .92), (.25, .22, .92))}[pose]
    for o, m_ in zip(om, mk): m_ = V(m_); q = (o+m_)/2+V((0, .10, -.04)); b.rolo('pano', o, q, .062, 7, cas, .055); b.rolo('pano', q, m_, .055, 7, cas, .045); bola(b, 'pano', m_, .062, pele, 7)
    [(bola(b, 'pano', (sx*.068, h(1.7)-.165, 1.715), .046, (.95, .95, .95), 7), bola(b, 'pano', (sx*.066, h(1.7)-.203, 1.715), .020, (.05, .03, .06), 6)) for sx in (-1, 1)]; b.caixa('pano', (-.045, h(1.7)-.192, 1.605), (.045, h(1.7)-.170, 1.625), (.25, .06, .06)); bola(b, 'pano', (0, h(1.7)-.195, 1.665), .030, tuple(k*.86 for k in pele), 6)
    q = np.random.default_rng(int(abs(cas[0]+cab[1]+pele[2])*1e6)+pose*7+len(b.v)); Q_ = lambda *L: srgb(L[q.integers(len(L))])[:3]; k = q.random(); hq = h(1.05)   # roupa da cidade: colete refletivo, poncho de lona, avental, mochila de lata e chapéu de sucata (sorteio próprio, não muda o resto da cidade)
    if k < .42: [b.rolo('pano', (0, h(z), z), (0, h(z+.07), z+.07), .213-.030*(z-.8), 10, (1., .97, .74), .210-.030*(z-.8)) for z in (1.00, 1.22)]
    elif k < .68: b.rolo('pano', (0, h(1.02), 1.02), (0, h(1.47), 1.47), .315, 11, Q_('#5a7a5c', '#8a5a3a', '#4c6f78', '#a8562a'), .15); b.rolo('pano', (0, h(1.08), 1.08), (0, h(1.12), 1.12), .305, 11, Q_('#e8b52c', '#e8d8b0'), .290)
    elif k < .86: b.caixa('pano', (-.13, hq-.215, .62), (.13, hq-.150, 1.36), Q_('#6e4630', '#4f6e58', '#5a4632'))
    b.rolo('pano', (0, h(.88), .87), (0, h(.95), .94), .212, 10, (.10, .06, .05), .208); [b.rolo('pano', (sx*.10, (.22*sx if pose == 4 else 0), .10), (sx*.10, (.18*sx if pose == 4 else 0), .32), .092, 8, (.16, .09, .06)) for sx in (-1, 1)]
    if q.random() < .40: b.caixa('lata', (-.15, h(1.2)+.17, .98), (.15, h(1.2)+.33, 1.40), (1.1, .9, .6))
    z = 1.80; k = q.random(); y = h(1.8)+.02
    if k < .26: b.rolo('pano', (0, y-.03, z), (0, y-.03, z+.025), .27, 12, Q_('#e8b52c', '#d85a2c', '#e6e4d6')); bola(b, 'pano', (0, y, z+.04), .215, Q_('#e8b52c', '#d85a2c'), 10, .82)
    elif k < .46: b.rolo('pano', (0, y, z+.01), (0, y, z+.20), .36, 14, Q_('#a87a4a', '#8a4a3a', '#c8b27a'), .03)
    elif k < .60: [bola(b, 'zinco', (sx*.075, y-.215, z+.05), .052, 1.6, 7) for sx in (-1, 1)]; b.rolo('pano', (0, y, z+.02), (0, y, z+.07), .222, 12, (.10, .06, .08))
    if pose == 3: b.caixa('lata', (-.24, -.72, .96), (.24, -.34, 1.26), (1.2, 1.1, .9))
    if g.random() < .35: b.rolo('pano', (0, h(1.86), 1.86), (0, h(1.94), 1.95), .21, 10, R_('#d09a34', '#c84a3a', '#3a4a6a'), .16)
    return b.me('gente%d' % pose)
def m_cao(g=None): return None
def vida(g, perto=True):
    """o que faz a cidade parecer habitada: gente, letreiros, canos, bondinhos, elevadores, ventiladores, toldos, chaminés e bandeirinhas. Devolve nada; anima_cidade(t) mexe tudo"""
    ce.sc = bpy.context.scene; ANIMA.clear()
    W_ = ('SOPA', 'PEÇAS', 'ÁGUA', 'RÁDIO', 'OFICINA', 'FERRO', 'HOTEL', 'BANHO', 'SOLDA', 'CARGA', 'PÃO', 'MOTOR', 'DOCA 9', 'CHÁ', 'CINE', 'FIOS'); C_ = ('#ff4a6a', '#3cd8ff', '#ffb03c', '#6aff9a', '#c86aff', '#ff7a2a')
    for i in range(34):
        l = -1 if i % 2 else 1; y = -26+i*3.05+g.uniform(-1, 1); vt = g.random() < .55; t = W_[(i*5+3) % 16]; e = 1.9 if vt else 3.0; al = e*len(t)*.62 if vt else e*.36; z = g.uniform(4.5, 13); fr2 = i % 5 == 4; x = l*(15.2 if not fr2 else 28.6); z += 9*fr2; ce.letreiro(t, (x, y, z), 1.05 if vt else e, al if vt else 1.05, C_[(i*3+1) % 6], vira=(0. if vt else (-math.pi/2 if l > 0 else math.pi/2)), vertical=vt, luzes=130 if i % 4 == 0 else 0.)
    b = Bloco()
    for _ in range(64): # canos que sobem e dobram na frente das torres
        l = g.choice([-1, 1]); x = l*g.choice([16.2, 16.5, 29.4]); y = g.uniform(-36, 74); z0, z1 = g.uniform(0, 5), g.uniform(9, 24); r = g.uniform(.07, .24); m = ('bronze', 'ferro', 'zinco', 'lata')[g.integers(4)]; y2 = y+g.uniform(-5, 5); b.rolo(m, (x, y, z0), (x, y, z1), r, 10); b.rolo(m, (x, y, z1), (x, y2, z1), r, 10); b.rolo(m, (x, y2, z1), (x, y2, z1+g.uniform(2, 7)), r, 10); [b.rolo('ferro', (x, y, z-.12), (x, y, z+.12), r*1.35, 10, 1.3) for z in np.arange(z0+1, z1, 2.7)]; bola(b, m, (x, y, z1), r*1.15); bola(b, m, (x, y2, z1), r*1.15)
    for _ in range(26): # chaminés de fábrica
        l = g.choice([-1, 1]); x, y, h, r = l*g.uniform(24, 62), g.uniform(-30, 100), g.uniform(30, 58), g.uniform(.6, 1.5); b.rolo('chapa', (x, y, 0), (x, y, h), r, 14, .9, r*.8); [b.rolo('verm' if k == 0 else 'faixa', (x, y, h-1.2-k*7), (x, y, h-.9-k*7+.5*(k > 0)), r*.9+.08, 14) for k in range(3)]
    for _ in range(40): # toldos e lonas
        l = g.choice([-1, 1]); y, z = g.uniform(-34, 72), g.uniform(2.6, 14); w, d = g.uniform(2.2, 4.6), g.uniform(1.2, 2.2); c1 = srgb(('#c84a3a', '#d89a3a', '#4a8a94', '#7a9a5a', '#8a5a8a')[g.integers(5)])[:3]; x0 = l*16.4; n = int(w/.42)
        for k in range(n): a0, a1 = y+k*.42, y+(k+1)*.42; P = [(x0, a0, z), (x0, a1, z), (x0-l*d, a1, z-.55), (x0-l*d, a0, z-.55), (x0-l*d, a1, z-.80), (x0-l*d, a0, z-.80)]; b.poe('pano', P, [(0, 1, 2, 3), (3, 2, 4, 5)], c1 if k % 2 else (.82, .76, .62))
    for _ in range(30): # bandeirinhas e panos atravessando a rua
        y, z = g.uniform(-24, 70), g.uniform(8, 17); P = cabo(b, (-16.6, y, z), (16.6, y+g.uniform(-6, 6), z+g.uniform(-3, 3)), g.uniform(1.4, 3.), .025, 26); cs = [srgb(h)[:3] for h in ('#c84a3a', '#e8c86a', '#4a8a94', '#e8e0c8', '#d8763a')]
        for i, p in enumerate(P[1:-1]):
            if g.random() < .8: q = g.uniform(.35, .75); w = g.uniform(.16, .30); b.poe('pano', [p+V((-w, 0, 0)), p+V((w, 0, 0)), p+V((w*.9, .06, -q)), p+V((0, .1, -q*(1.25 if i % 2 else .8))), p+V((-w*.9, .06, -q))], [(0, 1, 2, 3, 4)], cs[i % 5])
    for l in (-1, 1): # postes da praça e becos acesos: é o que desenha a cidade vista do alto
        for i, y in enumerate(np.arange(-34, 78, 8.)): x = l*(12.6 if i % 2 else 13.6); b.rolo('ferro', (x, y, 0), (x, y, 5.2), .07, 6); b.rolo('ferro', (x, y, 5.2), (x-l*1.1, y, 5.5), .05, 5); b.rolo('lamp', (x-l*1.1, y, 5.18), (x-l*1.1, y, 5.44), .24, 9)
        [ce.luz((l*11.6, y, 5.), '#ffb868', 1500, .3) for y in np.arange(-30, 78, 16.)]; [ce.luz((l*26.6, y, 6.), c, 3600, .6) for y, c in zip(np.arange(-32, 80, 16.), ('#ff9a40', '#ff6a3a', '#ffb050', '#40c8d8', '#ff9a40', '#ff70a0', '#ffa84a'))]; [ce.luz((l*40.5, y, 9.), c, 9000, .8) for y, c in zip(np.arange(-28, 90, 24.), ('#ffa048', '#ff7a38', '#58c0e0', '#ffb050', '#ff8a40'))]; [ce.luz((l*58., y, 12.), '#ff9444', 16000, 1.) for y in np.arange(-26, 100, 34.)]
    for _ in range(230): l = g.choice([-1, 1]); f = g.integers(4); x, z = ((19.5, 17), (33.5, 33), (50, 47), (71, 56))[f]; y = g.uniform(-38, 88); z += g.uniform(-3, 3); b.rolo('ferro', (l*x, y, z-6), (l*x, y, z+1.), .05, 5); b.rolo(('lamp', 'lamp', 'farol', 'verm')[g.integers(4)], (l*x, y, z+1.), (l*x, y, z+1.3), .22, 7)
    b.obj('vida')
MERCADO_ = (-1., 16., -15., 4.)   # aqui entram as barracas do episódio: nenhum passante de longe cruza
def vida2(g):
    """o que se mexe. Cada um só entra onde CABE: a posição é sorteada até não encostar em parede nenhuma"""
    G = [[m_gente(g, p) for _ in range(5)] for p in range(5)]; PI = math.pi; conta = {}
    def nota(k): conta[k] = conta.get(k, 0)+1
    for _ in range(420): # gente nas sacadas e passarelas
        if conta.get('gente', 0) >= 120: break
        l = g.choice([-1, 1]); fr = g.random() < .6; x0 = 16.4 if fr else 29.6; y = g.uniform(-34, 74); z = g.choice([2.6, 5.1, 7.6, 10.2, 12.8, 15.3]) if fr else g.uniform(4, 26); p = [0, 1, 2, 2, 0][g.integers(5)]; an = -PI/2 if l > 0 else PI/2
        for q in (0, .15, .3, .45):
            P = V((l*(x0-q), y, z))
            if cabe(P): por(KIT['varanda'][0], P-V((l*.10, 0, .02)), an, .8); o = por(G[p][g.integers(5)], P, an+g.normal(0, .3), g.uniform(.92, 1.04)); ANIMA.append(('gente', o, P, g.uniform(0, 6), p)); nota('gente'); break
    for _ in range(900): # quem passa na rua: ida e volta num trecho livre
        if conta.get('anda', 0) >= 60: break
        P = V((g.uniform(-13, 13), g.uniform(-30, 72), .035)); d = g.uniform(0, 6.28); D = V((math.sin(d), -math.cos(d), 0)); a = 5.
        while a > 1.5 and not all(cabe(P+D*u) for u in np.arange(-a, a+.1, .45)): a -= 1.2
        fora_ = all(not (MERCADO_[0]-.5 < q.x < MERCADO_[1] and MERCADO_[2]-.5 < q.y < MERCADO_[3]) for q in (P+D*u for u in np.arange(-a-.4, a+.5, .4))) and all((P+D*u-V((b_[2]+V((math.sin(b_[6]), -math.cos(b_[6]), 0))*w))).length > .8 for b_ in ANIMA if b_[0] == 'anda' for u in np.arange(-a, a+.1, .7) for w in np.arange(-b_[5], b_[5]+.1, .7))
        if a > 1.5 and fora_: o = por(G[(0, 3, 4, 4, 4)[g.integers(5)]][g.integers(5)], P, d, g.uniform(.92, 1.04)); ANIMA.append(('anda', o, P, g.uniform(0, 20), g.uniform(.55, .95), a, d)); nota('anda')
    M = Bloco(); LI = ((-12.6, 25.5, 24.), (12.6, 27.5, 25.5), (-13.2, 32., 31.), (13.4, 34.5, 33.), (-22., 40., 39.), (22., 43., 41.5), (-37., 47., 46.))   # os bondes seguem a rua, pelo vão entre as torres: nunca atravessam prédio
    for i, (x, za, zc) in enumerate(LI):
        A, C = V((x, -34, za+3)), V((x*.985, 77, zc+3)); b = Bloco(); cabo(b, A, C, .9, .05, 24); b.obj('cabo_bonde'); [(M.rolo('ferro', (q.x, q.y, 0), (q.x, q.y, q.z+.8), .26, 8, .9, .16), M.caixa('ferro', (q.x-1.1, q.y-.12, q.z), (q.x+1.1, q.y+.12, q.z+.22)), M.rolo('verm', (q.x, q.y, q.z+.8), (q.x, q.y, q.z+1.15), .2, 8)) for q in (A, C)]
        o = por(KIT['onibus' if i % 3 == 0 else 'carro'][i % 3], (0, 0, -300), 0, .72 if i % 3 == 0 else 1.); ANIMA.append(('bonde', o, A, C, i*.37, 26+i % 3*4, por(m_gancho(), (0, 0, -300)))); nota('bonde')
    M.obj('mastro_bonde')
    for i in range(60): # elevadores: trilho preso na parede por braços
        if conta.get('sobe', 0) >= 9: break
        l = -1 if i % 2 else 1; f2 = conta.get('sobe', 0) >= 6; y, h = g.uniform(-26, 68), 24 if f2 else 12
        for x in ((28.6, 28.2, 27.8) if f2 else (15.4, 15., 14.6, 14.2)):
            if all(cabe_caixa((l*x, y, z), Matrix.Identity(3), (-.85, -.95, 0), (.85, .95, 2.3)) for z in np.arange(.1, h+.1, 1.7)):
                b = Bloco(); [b.rolo('ferro', (l*x, y+k, 0), (l*x, y+k, h+2.4), .06, 6) for k in (-.8, .8)]; [b.rolo('ferro', (l*x, y+k, z), (l*(x+1.7), y+k, z), .035, 5) for k in (-.8, .8) for z in np.arange(2.5, h+2.4, 3.)]; b.obj('trilho_elev'); e = Bloco(); e.caixa('faixa', (-.7, -.7, 0), (.7, .7, .12)); e.caixa('faixa', (-.7, -.7, 2.0), (.7, .7, 2.1)); [e.rolo('ferro', (a, c, 0), (a, c, 2.), .04, 6) for a in (-.66, .66) for c in (-.66, .66)]; e.rolo('lamp', (0, 0, 1.92), (0, 0, 1.99), .12, 8); o = e.obj('elevador', (l*x, y, .1)); p = por(G[0][i % 5], (l*x, y, .22), -l*PI/2, .94); ANIMA.append(('sobe', o, h-1.2, i*.29, 11+i % 4, p)); nota('sobe'); break
    for i in range(260): # ventiladores de parede
        if conta.get('gira', 0) >= 24: break
        l = g.choice([-1, 1]); r = g.uniform(.5, 1.1); fr = g.random() < .66; y, z = g.uniform(-34, 72), g.uniform(3, 15 if fr else 26); an = -PI/2 if l > 0 else PI/2; R = Matrix.Rotation(an, 3, 'Z')
        for q in (0, .15, .3, .45, .6):
            P = V((l*((16.3 if fr else 29.4)-q), y, z))
            if cabe_caixa(P, R, (-r, -.16, -r), (r, -.02, r)):
                b = Bloco(); b.rolo('ferro', (0, .02, 0), (0, .45, 0), r*1.12, 20, .8); b.rolo('breu', (0, .0, 0), (0, .03, 0), r, 20); b.obj('caixa_vent', P, (0, 0, an)); b = Bloco(); [b.poe('zinco', [(math.cos(a)*.10, -.04, math.sin(a)*.10), (math.cos(a-.16)*r*.9, -.09, math.sin(a-.16)*r*.9), (math.cos(a+.30)*r*.9, -.01, math.sin(a+.30)*r*.9)], [(0, 1, 2)], 1.3) for a in np.arange(5)*1.2566]; b.rolo('ferro', (0, -.12, 0), (0, 0, 0), .14*r, 8); o = b.obj('pas', P); o.rotation_euler = (0, 0, an); ANIMA.append(('gira', o, g.uniform(3, 9)*g.choice([-1, 1]), g.uniform(0, 6))); nota('gira'); break
    ga = m_gaivota()
    for i in range(26): o = por(ga, (0, 0, -300), 0, 1.15); ANIMA.append(('ave', o, g.uniform(-7, 7), g.uniform(-6, 6), g.uniform(-3, 3), g.uniform(0, 6)))
    print('vida', conta, flush=True)
def prova_vida():
    """última peneira, triângulo por triângulo: roda o vaivém inteiro de cada coisa que se mexe e tira a que encosta em parede. O morador da sacada primeiro tenta dar um passo para o lado"""
    from mathutils.bvhtree import BVHTree as BT
    def arv(L): vs, fs = [], []; [(fs.extend(tuple(len(vs)+i for i in p.vertices) for p in o.data.polygons), vs.extend(o.matrix_world@v.co for v in o.data.vertices)) for o in L if o]; return BT.FromPolygons(vs, fs)
    bpy.context.view_layer.update(); A = arv(FIXO); faces = {}; fora = []; mudou = 0
    def toca(o, dz=.07):
        m = o.data
        if m.name not in faces: faces[m.name] = ([v.co.copy() for v in m.vertices], [tuple(p.vertices) for p in m.polygons])
        V_, F_ = faces[m.name]; M_ = Matrix.LocRotScale(o.location, o.rotation_euler, o.scale); return len(BT.FromPolygons([M_@c+V((0, 0, dz)) for c in V_], F_).overlap(A))
    for a in list(ANIMA):
        k, o = a[0], a[1]
        if k == 'ave': continue
        P = {'gente': np.arange(0, 14, .35), 'anda': np.arange(0, 4*a[5]/a[4], .28/a[4]) if k == 'anda' else 0, 'bonde': np.arange(0, 2*a[5], .7) if k == 'bonde' else 0, 'sobe': np.arange(0, 2*a[4], .5) if k == 'sobe' else 0, 'gira': (0., .13, .26, .39)}[k]; guarda = ANIMA[:]; ANIMA[:] = [a]
        def ruim():
            for t_ in P:
                anima_cidade(float(t_))
                if toca(o, .07 if k in ('gente', 'anda') else 0.) or (k == 'bonde' and toca(a[6], 0.)): return True
            return False
        ok = not ruim()
        if not ok and k == 'gente':
            p0 = a[2].copy(); l = 1 if p0.x > 0 else -1
            for dx, dy in ((.12, 0), (.22, 0), (.12, .5), (.12, -.5), (.32, 0), (.22, .9), (.22, -.9), (-.12, 0)):
                a[2].x, a[2].y = p0.x+l*dx, p0.y+dy; o.location = a[2]
                if not ruim(): ok = True; mudou += 1; break
        ANIMA[:] = guarda
        if not ok: fora.append(a)
    [ANIMA.remove(a) for a in fora]; conta = {}; [conta.__setitem__(a[0], conta.get(a[0], 0)+1) for a in fora]; bpy.data.batch_remove([a[1] for a in fora]+[a[6] for a in fora if a[0] == 'bonde']); print('prova: mudou', mudou, 'tirou', conta, flush=True)
def m_gaivota():
    """gaivota do porto: corpo em gota, bico amarelo, cauda em leque, asa em M com ponta preta e penas recortadas. Cabeça para -y; anima_cidade bate a asa pela escala"""
    b = Bloco(); R_ = [(-.255, .004, .004), (-.225, .012, .0), (-.205, .030, .004), (-.165, .044, .008), (-.115, .040, .004), (-.03, .062, 0), (.07, .058, 0), (.16, .034, .004), (.23, .012, .006)]; n = 10; br, ci, pt = (.95, .97, 1.05), (.50, .55, .68), (.05, .05, .08)
    P = [(math.cos(j/n*6.2832)*r, y, z+math.sin(j/n*6.2832)*r*.62) for y, r, z in R_ for j in range(n)]; [b.poe('pano', P[i*n:(i+2)*n], [(j, (j+1) % n, n+(j+1) % n, n+j) for j in range(n)], (1.1, .72, .16) if i < 2 else br) for i in range(len(R_)-1)]
    b.poe('pano', [(0, .15, .01), (-.055, .33, .012), (-.02, .345, .014), (.02, .345, .014), (.055, .33, .012)], [(0, 1, 2), (0, 2, 3), (0, 3, 4)], br)
    for l in (-1, 1):
        z = lambda x: .012+.055*math.sin(min(1, x/.34)*1.57)+.045*max(0, x-.34)/.36; bo = [(.03, -.085), (.12, -.115), (.24, -.155), (.34, -.150), (.46, -.085), (.58, .005), (.71, .125)]; fu = [(.03, .085), (.12, .105), (.23, .085), (.32, .060), (.43, .075), (.54, .105), (.71, .125)]
        for i in range(6): p, q, r, t = bo[i], bo[i+1], fu[i+1], fu[i]; m = ((r[0]+t[0])/2, (r[1]+t[1])/2+.028); Q = [(l*x, y, z(x)) for x, y in (p, q, r, m, t)]; b.poe('pano', Q, [(0, 1, 2, 3, 4)], pt if i >= 5 else tuple(k*(1.-.10*i) for k in ci) if i < 4 else (.34, .37, .47))
    [b.rolo('pano', (sx*.036, -.185, .012), (sx*.043, -.185, .014), .008, 6, (.03, .03, .05)) for sx in (-1, 1)]
    return b.me('gaivota')
def fora():
    """o que o drone vê antes de entrar: mar seco rachado, navios tombados, pátio de contêineres, estrada de lâmpadas até a boca da cidade, poças que brilham verde e as costas da Casca com antenas, tanques e frestas de luz. Devolve os objetos"""
    sc = bpy.context.scene; ce.sc = sc; a0 = set(sc.objects); g = RND(77); zt = lambda x, y: 80-.0042*x*x-.0006*max(0, y-60)**2
    ma = ce.pinta('mar_seco', ('#2a3646', '#344050', '#424d5a', '#585e68'), .16, relevo=.6); alt = lambda x, y: (-3. if abs(x) < 128 and -68 < y < 218 else -.4+3.2*math.sin(x*.021+y*.013)*math.sin(y*.017+1)+1.1*math.sin(x*.07-y*.053)); ce.terreno(alt, ma, (-700, 700), (-620, 640), (170, 170))
    ve = aceso('acido', '#7dff6a', 2.2); [ce.malha('poca_acida', [(x+math.cos(a)*q*(1+.25*math.sin(a*3+x)), y+math.sin(a)*q*.7*(1+.2*math.sin(a*2+y)), alt(x, y)+1.6) for a in np.arange(18)/18*6.2832], [tuple(range(18))], ve) for x, y, q in ((-62, -104, 9), (70, -118, 12), (-128, -150, 15), (24, -176, 8), (150, -96, 14), (-30, -236, 13))]; [ce.luz((x, y, 7), '#6aff6a', 16000, 3.) for x, y in ((-62, -104), (70, -118), (24, -176))]
    for x, y, a, k in ((-104, -122, .5, 1.25), (98, -152, 2.2, 1.1), (-178, -60, 1.2, 1.35), (170, -60, -.6, 1.4), (6, -262, 1.9, 1.2)): navio(x, y, a, k)
    guindaste(-74, -74, e=1.25, giro=2.4); guindaste(82, -78, e=1.15, giro=-2.1)
    b = Bloco()
    for x in (-9, 9): # estrada de lâmpadas que aponta para a cidade
        for y in np.arange(-360, -62, 13.): z = alt(x, y); b.rolo('ferro', (x, y, z-1), (x, y, z+7), .16, 6); b.rolo('farol', (x*.86, y, z+6.7), (x*.86, y, z+7.1), .42, 8)
    for _ in range(420): # pátio de contêineres
        x, y = g.choice([-1, 1])*g.uniform(17, 210), g.uniform(-250, -72); x, y = round(x/3.1)*3.1, round(y/13.5)*13.5; n = int(g.integers(1, 5)); z = alt(x, y)-.6; a = g.normal(0, .02) if g.random() < .85 else g.uniform(0, 3); [b.caixa('cont' if g.random() < .7 else 'lata', (x-1.25, y-6, z+k*2.6), (x+1.25, y+6, z+2.55+k*2.6), [tuple(np.array(srgb(h)[:3])*2.1) for h in ('#c8583a', '#4f8f9c', '#d8a848', '#6a9a6a', '#9a9aa4', '#8a5a94')][g.integers(6)], (0, 0, a)) for k in range(n)]
        if g.random() < .16: b.rolo('farol' if g.random() < .6 else 'verm', (x, y, z+n*2.6), (x, y, z+n*2.6+.7), .32, 7)
    for _ in range(520): # costas do teto
        x, y = g.uniform(-94, 94), g.uniform(-58, 150); z = zt(x, y)+.2; k = g.random(); e = g.uniform(.7, 1.7)
        if k < .26: b.caixa(('lata', 'cont', 'zinco', 'chapa')[g.integers(4)], (x-2.4*e, y-1.8*e, z-.6), (x+2.4*e, y+1.8*e, z+g.uniform(.4, 2.4)*e), g.uniform(.9, 1.6), (0, .0084*x, g.uniform(0, 3)))
        elif k < .40: b.rolo('ferro', (x, y, z-.5), (x, y, z+8*e), .13, 5); [b.rolo('ferro', (x-w, y, z+h*e), (x+w, y, z+h*e), .07, 4) for w, h in ((1.3, 6), (.9, 7))]; b.rolo('verm', (x, y, z+8*e), (x, y, z+8*e+.5), .30, 6)
        elif k < .52: b.rolo(('lata', 'cont')[g.integers(2)], (x, y, z-.4), (x, y, z+3.4*e), 1.6*e, 12, g.uniform(.9, 1.4))
        elif k < .62: b.rolo('chapa', (x, y, z-.4), (x, y, z+6*e), .8, 10, 1.2); b.rolo('faixa', (x, y, z+5*e), (x, y, z+5.6*e), .9, 10)
        else: w = g.uniform(1.5, 6); b.caixa(('farol', 'jan', 'lamp', 'lamp')[g.integers(4)], (x-w, y-.14, z+.05), (x+w, y+.14, z+.26), 1., (0, .0084*x, g.uniform(-.25, .25)))
    for x in np.arange(-100, 101, 8.): b.caixa('faixao' if int(x) % 3 == 0 else 'chapa', (x-4.2, -63.2, zt(x, -62)-2.6), (x+4.2, -62.4, zt(x, -62)+1.2), g.uniform(.9, 1.4), (0, .0084*x, 0)); b.rolo('verm', (x, -63.4, zt(x, 0)+1.3), (x, -63.4, zt(x, 0)+2.), .34, 7); b.rolo('farol', (x+4, -63.3, zt(x, 0)-1.), (x+4, -63.7, zt(x, 0)-1.), .6, 9)
    b.obj('fora'); [ce.luz(p, c, e, 4.) for p, c, e in (((-50, -80, 66), '#ffc890', 60000), ((50, -80, 66), '#ffc890', 60000), ((0, -150, 60), '#7fa8e8', 90000), ((0, -96, 26), '#ffb070', 16000), ((0, 30, 130), '#8fb4f0', 120000))]
    return [o for o in sc.objects if o not in a0]
def m_gancho(): b = Bloco(); [b.rolo('ferro', (k, 0, 0), (0, 0, 1.6), .05, 6) for k in (-.9, .9)]; b.rolo('ferro', (0, -.12, 1.62), (0, .12, 1.62), .22, 12); return b.me('gancho')
def anima_cidade(t, aves=None):
    """t em segundos. aves = (ponto, direção, velocidade): o bando passa por ali em t=0"""
    for a in ANIMA:
        k, o = a[0], a[1]
        if k == 'gente': o.location.z = a[2].z+.03*abs(math.sin(t*2.3+a[3])); o.rotation_euler.y = .05*math.sin(t*1.7+a[3])+(.10*math.sin(t*9+a[3]) if a[4] == 1 else 0)
        elif k == 'anda': # vai, dá meia-volta e volta: nunca some nem pula de lugar
            am, d = a[5], a[6]; q = (t*a[4]+a[3]) % (4*am); u = q-am if q < 2*am else 3*am-q; vo = q >= 2*am; vi = min(1., (q-2*am if vo else q)/.35); o.location = a[2]+V((math.sin(d), -math.cos(d), 0))*u+V((0, 0, .05*abs(math.sin(t*7*a[4]+a[3])))); o.rotation_euler = (0, .06*math.sin(t*7*a[4]+a[3]), d+math.pi*(vo+vi-1))
        elif k == 'bonde': # segue o cabo e balança em torno dele
            u = ((t/a[5]+a[4]) % 2.); u = u if u < 1 else 2-u; u = .03+.94*(.5-.5*math.cos(u*math.pi)); p = a[2].lerp(a[3], u)-V((0, 0, 3.6*u*(1-u))); sw = .035*math.sin(t*1.3+a[4]*9); alt = 2.0 if o.scale.x < .9 else 1.25; an = math.atan2(a[3].y-a[2].y, a[3].x-a[2].x); R = Matrix.Rotation(an, 3, 'Z'); o.location = p+R@V((0, -.75-sw*(1.6+alt)*-1, -1.6-alt)); o.rotation_euler = (sw, 0, an); a[6].location = p+R@V((0, sw*1.6, -1.6)); a[6].rotation_euler = (sw*.5, 0, an)
        elif k == 'sobe': u = ((t/a[4]+a[3]) % 2.); u = u if u < 1 else 2-u; u = u*u*(3-2*u); o.location.z = .1+u*a[2]; a[5].location.z = o.location.z+.12
        elif k == 'gira': e = o.rotation_euler; o.rotation_mode = 'XYZ'; e.x, e.y = 0, a[3]+t*a[2]
        elif k == 'ave' and aves: p, d, v = V(aves[0]), V(aves[1]).normalized(), aves[2]; lat = d.cross(V((0, 0, 1))); o.location = p+d*(v*t+a[2])+lat*(a[3]+.6*math.sin(t*1.1+a[5]))+V((0, 0, a[4]+.5*math.sin(t*1.7+a[5]))); o.rotation_euler = (0, 0, math.atan2(-d.x, d.y)+math.pi); o.scale = (.62*(.55+.45*abs(math.cos(t*8+a[5]))), .60, .55+1.4*math.sin(t*8+a[5]))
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
    b.obj('fiacao'); LUZES.clear(); FIXO.clear(); vida(RND(77), perto); porto(); funde(); vida2(RND(78)); prova_vida()
    for x, y, z, c, e in ((-12, 6, 9, '#ffa04a', 5200), (12, 16, 9, '#ffb060', 5200), (-12, 44, 10, '#ff9440', 7000), (12, 58, 10, '#ffa854', 7000), (0, 78, 12, '#ffb868', 12000), (27, 10, 9, '#ff9a48', 2600), (27, 40, 10, '#5fd8d0', 2400), (-27, 20, 10, '#ff8a3c', 2600), (-27, 55, 11, '#ff7a90', 2400), (-42, 30, 24, '#ffa050', 9000), (42, 40, 24, '#ffa050', 9000), (-30, 108, 26, '#ff9a4a', 26000), (30, 100, 18, '#ffb060', 24000), (0, 140, 40, '#ff8a40', 40000)): ce.sc = bpy.context.scene; LUZES.append(ce.luz((x, y, z), c, e*2.2, 1.2))
    t_ = teto() if tudo else None; leve(); return t_
def leve():
    """a névoa mistura um emissor em todo material, e o Cycles passava a tratar 1,6 milhão de triângulos como lâmpadas: 9 s a mais por quadro. Aqui nada disso conta como lâmpada (quem ilumina são as luzes de verdade). Chame antes do primeiro render"""
    for m in bpy.data.materials: m.cycles.emission_sampling = 'NONE'
AR = dict(noite=dict(amb='#23405e', famb=.8, lua='#6fa8d8', fl=.55, nev=('#173550', '#a8623c', 26, 330, 70)), alto=dict(amb='#2c5078', famb=.9, lua='#8fc0f4', fl=2.0, nev=('#1e4270', '#a05a38', 80, 900, 58)))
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
