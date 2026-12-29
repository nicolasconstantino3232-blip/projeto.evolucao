"""CENA DE PROVA do episódio 1 refeito: o zero e a primeira patada. Funções p_<nome>(t) montam o quadro; DUR = segundos de cada uma.
Precisa do palco pronto (filme.py até as cenas) e de figurino.veste()/cenario()."""
from movimento import mist
import bmesh, gesto, figurino, materia as mt; from gesto import Ator, Fera
POSE = {k: {n: tuple(v) for n, v in o.items()} for k, o in __import__('json').load(open(AQ0+'/poses_dragao.json')).items()}; ZERO3 = (0, 0, 0)
def mais(o, **k): return {**o, **{n: tuple(a+b for a, b in zip(o.get(n, ZERO3), v)) for n, v in k.items()}}
def _emissivo(nome, forca=14.):
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); c = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; m = s.fim(s.n('ShaderNodeEmission', {0: c, 1: forca}).outputs[0]); m.cycles.emission_sampling = 'NONE'; return m
class Brasas:
    """fagulhas de verdade no 3D: cada uma é uma lasca acesa, esticada na direção em que voa. põe(P, V, tam, cor)"""
    F = [(0, 1, 2), (0, 2, 3), (0, 3, 1), (4, 2, 1), (4, 3, 2), (4, 1, 3)]
    def __init__(s, nome, n, forca=14.):
        s.n = n; f = (np.arange(n)[:, None, None]*5+np.array(s.F)[None]).reshape(-1, 3); me = bpy.data.meshes.new(nome); me.vertices.add(n*5); me.loops.add(len(f)*3); me.polygons.add(len(f)); me.loops.foreach_set('vertex_index', f.ravel()); me.polygons.foreach_set('loop_start', np.arange(len(f))*3); s.c = me.attributes.new('cor', 'FLOAT_COLOR', 'POINT'); me.update(); s.me = me; s.o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(s.o); me.materials.append(_emissivo(nome, forca)); s.o.visible_shadow = False; s.o.visible_diffuse = False
    def poe(s, P, Ve, tam, cor, rastro=.009, longo=.10):
        n = s.n; v = np.linalg.norm(Ve, axis=1, keepdims=True); d = np.where(v > 1e-4, Ve/np.maximum(v, 1e-4), (0, 0, 1.)); a = np.cross(d, (0.31, .77, .55)); a /= np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1e-6); b = np.cross(d, a); t = tam[:, None]; L = t*1.1+np.minimum(v*rastro, longo)*(t > 0); an = [0, 2.094, 4.189]
        X = np.stack([P+d*L]+[P+(a*math.cos(k)+b*math.sin(k))*t for k in an]+[P-d*L], 1).astype(np.float32); s.me.vertices.foreach_set('co', X.ravel()); C = np.ones((n, 5, 4), np.float32); C[..., :3] = cor[:, None]; s.me.attributes['cor'].data.foreach_set('color', C.ravel()); s.me.update(); s.o.hide_render = False
def _m_sabao():
    """espuma: bolha clara, brilho de sabão na borda"""
    if 'sabao_m' in bpy.data.materials: return bpy.data.materials['sabao_m']
    s = No('sabao_m'); fa = s.n('ShaderNodeLayerWeight', {'Blend': .35}).outputs['Facing']; c = s.rampa(fa, [(0., srgb('#f4f8fb')), (.55, srgb('#d6e8f4')), (.80, srgb('#e6d2f0')), (1., srgb('#fff4dc'))]); return s.fim(s.n('ShaderNodeBsdfPrincipled', {'Base Color': c, 'Roughness': .12, 'Specular IOR Level': .7, 'Subsurface Weight': .0, 'Emission Color': c, 'Emission Strength': .05}).outputs[0])
class Espuma:
    """bolhas redondas: gota que voa e espuma que fica no chão"""
    def __init__(s, nome, n):
        s.n = n; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.); s.b = np.array([v.co[:] for v in bm.verts]); f = np.array([[v.index for v in q.verts] for q in bm.faces]); bm.free(); s.k = len(s.b); me = bpy.data.meshes.new(nome); F = (np.arange(n)[:, None, None]*s.k+f[None]).reshape(-1, 3); me.vertices.add(n*s.k); me.loops.add(len(F)*3); me.polygons.add(len(F)); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.foreach_set('loop_start', np.arange(len(F))*3); me.update(); me.polygons.foreach_set('use_smooth', [True]*len(F)); s.me = me; s.o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(s.o); me.materials.append(_m_sabao())
    def poe(s, P, raio, Ve=None, estica=.012):
        b = s.b[None]*raio[:, None, None]
        if Ve is not None: v = np.linalg.norm(Ve, axis=1, keepdims=True); d = Ve/np.maximum(v, 1e-6); b = b+d[:, None]*((b*d[:, None]).sum(-1, keepdims=True)*np.minimum(v*estica/np.maximum(raio[:, None], 1e-4), 2.2)[:, None])
        s.me.vertices.foreach_set('co', (b+P[:, None]).astype(np.float32).ravel()); s.me.update(); s.o.hide_render = False
def rastro(n, xs, ys, ts, larg=.13, seme=21):
    """espuma que fica no chão por onde os joelhos passaram: cachos de bolha dos dois lados do trilho"""
    g = np.random.default_rng(seme); u = np.sort(g.random(n)); q = np.interp(u, np.linspace(0, 1, len(ts)), ts); x = np.interp(q, ts, xs)+g.choice([-.155, .155], n)+g.normal(0, larg*.30, n)+.05*np.sin(np.interp(q, ts, ys)*9); y = np.interp(q, ts, ys)+.10+g.normal(0, .05, n); R_ = .004+.020*g.random(n)**2.6; return dict(p=np.stack([x, y, R_*.35], 1), r=R_, n=q+g.uniform(0, .08, n))
def poe_rastro(nome, t, z): k = np.clip((t-z['n'])/.10, 0, 1); k = k*(1+.35*np.sin(PI*k)); uma(nome, lambda: Espuma(nome, len(z['r']))).poe(z['p'], z['r']*k)
QUENTE = lambda k: np.stack([1.*np.ones_like(k), .055+.36*k**1.7, .006+.17*k**4], 1)   # brasa é laranja; só a mais quente chega no amarelo
def superficie(n, semente=3):
    """n pontos na pele do dragão, já na pose"""
    dg = bpy.context.evaluated_depsgraph_get(); o = max(DG.m, key=lambda x: len(x.data.vertices)); h = o.modifiers.get('tinta'); h and setattr(h, 'show_viewport', False); bpy.context.view_layer.update(); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); me = e.to_mesh(); q = np.empty(len(me.vertices)*3, np.float32); me.vertices.foreach_get('co', q); M_ = np.array(o.matrix_world); q = q.reshape(-1, 3)@M_[:3, :3].T+M_[:3, 3]; e.to_mesh_clear(); h and setattr(h, 'show_viewport', True); return q[np.random.default_rng(semente).integers(0, len(q), n)]
_P = {}
def uma(k, f):
    if k not in _P: _P[k] = f()
    return _P[k]
SUSTO = dict(boca='traco', sobr=-.35, sobry=.55, olho=1.12)
def vassoura2(h, u=(.44, .74), solta=()): # duas mãos no cabo; quem está em 'solta' fica com a própria chave
    def g(t, a, p, pos, gi):
        b, c = a.vara; d = (c-b).normalized(); G = gesto.Rz(-gi)
        for m, k in zip('ED', u):
            w = 1. if m not in solta else solta[m](t); q = G@(b+d*1.42*k-pos); p['mao'+m] = tuple(V(p['mao'+m]).lerp(q, w)); w > .5 and p.__setitem__('dedos'+m, tuple(mix(x, y, (w-.5)*2) for x, y in zip(p['dedos'+m], MA['punho'] if hasattr(MA['punho'], '__len__') else (MA['punho'],)*5)))
        bota(VA, b, b+d); return {}
    return g
# ---------- efeitos em 3D ----------
def _m_entulho():
    """pedra quebrada: a textura anda junto com cada pedaço"""
    if 'entulho' in bpy.data.materials: return bpy.data.materials['entulho']
    s = No('entulho'); b = s.n('ShaderNodeAttribute', attribute_name='base').outputs['Vector']; n1 = s.n('ShaderNodeTexNoise', {'Vector': b, 'Scale': 9., 'Detail': 5., 'Roughness': .65}).outputs[0]; c = s.rampa(n1, [(.30, srgb('#4c463e')), (.5, srgb('#7d7365')), (.72, srgb('#a39884'))]); return s.fim(s.n('ShaderNodeBsdfPrincipled', {'Base Color': c, 'Roughness': .88, 'Normal': s.n('ShaderNodeBump', {'Height': n1, 'Distance': .03, 'Strength': .8}).outputs[0]}).outputs[0])
class Pedras:
    """entulho com física: voa, bate no chão, quica, rola e para"""
    def __init__(s, nome, n, onde, raio, v0, sobe, tam, seme=5, T=3., mat=None):
        g = np.random.default_rng(seme); s.n = n; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.); b = np.array([v.co[:] for v in bm.verts]); f = np.array([[v.index for v in q.verts] for q in bm.faces]); bm.free(); s.k = len(b); s.tam = tam*g.uniform(.25, 1., n)**1.6
        s.b = b[None]*g.uniform(.62, 1.15, (n, s.k, 1))*g.uniform(.6, 1.2, (n, 1, 3)); me = bpy.data.meshes.new(nome); F = (np.arange(n)[:, None, None]*s.k+f[None]).reshape(-1, 3); me.vertices.add(n*s.k); me.loops.add(len(F)*3); me.polygons.add(len(F)); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.foreach_set('loop_start', np.arange(len(F))*3); me.attributes.new('base', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', ((s.b*s.tam[:, None, None]+np.arange(n)[:, None, None]*.37)).astype(np.float32).ravel()); me.update(); s.me = me; s.o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(s.o); me.materials.append(mat or _m_entulho())
        an = g.uniform(0, 2*PI, n); r = raio*np.sqrt(g.random(n)); p = np.stack([onde[0]+np.cos(an)*r, onde[1]+np.sin(an)*r, np.full(n, onde[2])-s.tam*1.1], 1); lento = (1-s.tam/tam*.55)[:, None]; v = (np.stack([np.cos(an), np.sin(an), 0*an], 1)*g.uniform(.3, 1., (n, 1))*v0+np.array([0, 0, 1.])*g.uniform(.35, 1., (n, 1))*sobe)*lento; s.ax = g.normal(0, 1, (n, 3)); s.ax /= np.linalg.norm(s.ax, axis=1, keepdims=True); w = g.uniform(5, 16, n); a = np.zeros(n); s.P, s.A = [p.copy()], [a.copy()]
        for _ in range(int(T*120)):
            v[:, 2] -= 9.8/120; p = p+v/120; a = a+w/120; e = s.tam*.55; h = (p[:, 2] < e) & (v[:, 2] < 0); p[:, 2] = np.where(h, e, p[:, 2]); q = h; v[q, 2] *= -.30; v[q, :2] *= .62; w = np.where(q, w*.55, w); v[q & (np.abs(v[:, 2]) < .35), 2] = 0; s.P.append(p.copy()); s.A.append(a.copy())
    def poe(s, t):
        s.o.hide_render = bool(t < 0)
        if t < 0: return
        i = min(len(s.P)-1, int(t*120)); p, a = s.P[i], s.A[i][:, None, None]; x = s.ax[:, None]; b = s.b*s.tam[:, None, None]; R = b*np.cos(a)+np.cross(np.broadcast_to(x, b.shape), b)*np.sin(a)+x*(b*x).sum(-1, keepdims=True)*(1-np.cos(a)); s.me.vertices.foreach_set('co', (R+p[:, None]).astype(np.float32).ravel()); s.me.update()
def _m_bafo(nome, cor, brilho=0.):
    """bola de poeira ou fumaça: some na borda, ruído rasga o contorno, recebe a luz e a cor de quem está perto"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); a = s.n('ShaderNodeVertexColor', layer_name='cor'); fa = s.n('ShaderNodeLayerWeight', {'Blend': .5}).outputs['Facing']; tc = s.n('ShaderNodeTexCoord').outputs['Object']; no_ = s.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 3.4, 'Detail': 5., 'Roughness': .62}).outputs[0]; e = s.conta('SUBTRACT', s.conta('SUBTRACT', 1., fa), s.conta('MULTIPLY', s.conta('SUBTRACT', 1., no_), .72)); al = s.conta('MULTIPLY', s.n('ShaderNodeMapRange', {0: e, 1: .02, 2: .62}, interpolation_type='SMOOTHSTEP').outputs[0], a.outputs[1])
    d = s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeBsdfDiffuse', {0: srgb(cor)}).outputs[0], 1: s.n('ShaderNodeBsdfTranslucent', {0: srgb(cor)}).outputs[0]}).outputs[0]; m = s.fim(s.n('ShaderNodeMixShader', {0: al, 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: d}).outputs[0]); return m
class Bafo:
    """nuvem de poeira: bolas moles que nascem, abrem, freiam no ar e somem"""
    def __init__(s, nome, n, cor='#a89c8c'):
        s.n = n; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.); b = np.array([v.co[:] for v in bm.verts]); f = np.array([[v.index for v in q.verts] for q in bm.faces]); bm.free(); s.k = len(b); s.b = b; me = bpy.data.meshes.new(nome); F = (np.arange(n)[:, None, None]*s.k+f[None]).reshape(-1, 3); me.vertices.add(n*s.k); me.loops.add(len(F)*3); me.polygons.add(len(F)); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.foreach_set('loop_start', np.arange(len(F))*3); me.attributes.new('cor', 'FLOAT_COLOR', 'POINT'); me.update(); me.polygons.foreach_set('use_smooth', [True]*len(F)); s.me = me; s.o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(s.o); me.materials.append(_m_bafo('bafo_'+nome, cor)); s.o.visible_shadow = False
    def poe(s, P, raio, alfa):
        s.o.hide_render = bool(alfa.max() < .01); X = P[:, None]+s.b[None]*(raio*(alfa > .003))[:, None, None]; s.me.vertices.foreach_set('co', X.astype(np.float32).ravel()); C = np.ones((s.n, s.k, 4), np.float32); C[..., 3] = alfa[:, None]; s.me.attributes['cor'].data.foreach_set('color', C.ravel()); s.me.update()
def poeira(t, z):
    """z = dict(p, v, r0, r1, vida, nasce, a); cada valor pode ser um só ou um por bola"""
    um = np.ones(len(z['p'])); d = np.maximum((t-z['nasce'])*um, 0); u = np.clip(d/(z['vida']*um), 0, 1); P = z['p']+z['v']*((1-np.exp(-3.2*d))/3.2)[:, None]; P = P+np.stack([0*d, 0*d, .16*d], 1); return P, z['r0']*um+(z['r1']-z['r0'])*um*(1-np.exp(-4.*u)), np.where(d > 0, np.minimum(1, d/.05)*(1-u)**1.4*z['a'], 0.)
def m_fogo(nome='jato'):
    """labareda em volume: núcleo quase branco, miolo laranja, borda vermelha rasgada pelo ruído que corre com o sopro. Eixo +X do objeto, 0 a 1"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome)
    def v(n, x): k = s.n('ShaderNodeValue'); k.name = n; k.outputs[0].default_value = x; return k.outputs[0]
    tc = s.n('ShaderNodeTexCoord').outputs['Object']; X = s.n('ShaderNodeSeparateXYZ', {0: tc}).outputs; te, com, ab = v('tempo', 0.), v('ponta', 5.), v('abre', .13)
    des = s.n('ShaderNodeCombineXYZ', {0: s.conta('MULTIPLY', te, -9.5), 2: s.conta('MULTIPLY', te, -.8)}).outputs[0]; q = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeVectorMath', {0: tc, 1: des}, operation='ADD').outputs[0], 1: (.62, 1.25, 1.25)}, operation='MULTIPLY').outputs[0]; wa = s.n('ShaderNodeTexNoise', {'Vector': q, 'Scale': 1.5, 'Detail': 1.}).outputs[1]; q2 = s.n('ShaderNodeVectorMath', {0: q, 1: s.n('ShaderNodeVectorMath', {0: wa, 1: (.9, .9, .9)}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0]; no_ = s.n('ShaderNodeTexNoise', {'Vector': q2, 'Scale': 2.5, 'Detail': 3.5, 'Roughness': .60}).outputs[0]
    larg = s.conta('ADD', .10, s.conta('MULTIPLY', X[0], ab)); r = s.conta('SQRT', s.conta('ADD', s.conta('MULTIPLY', X[1], X[1]), s.conta('MULTIPLY', X[2], X[2]))); rr = s.conta('DIVIDE', r, larg); fim_ = s.n('ShaderNodeMapRange', {0: X[0], 1: s.conta('MULTIPLY', com, .72), 2: com, 3: 0., 4: 1.}).outputs[0]
    c = s.conta('SUBTRACT', s.conta('ADD', 1.02, s.conta('MULTIPLY', s.conta('SUBTRACT', no_, .5), 3.5)), s.conta('ADD', rr, s.conta('MULTIPLY', fim_, 1.3))); d = s.n('ShaderNodeMapRange', {0: c, 1: 0., 2: .85}, interpolation_type='SMOOTHSTEP').outputs[0]; cor = s.rampa(d, [(0., srgb('#5e0c02')), (.18, srgb('#c42806')), (.42, srgb('#ff6410')), (.72, srgb('#ffa42c')), (1., srgb('#ffe08a'))]); f = s.conta('MULTIPLY', s.conta('POWER', d, 1.5), 23.); em = s.n('ShaderNodeEmission', {0: cor, 1: f}); ab_ = s.n('ShaderNodeVolumeAbsorption', {0: (.25, .10, .04, 1), 1: s.conta('MULTIPLY', d, 26.)}); s.t.links.new(s.n('ShaderNodeAddShader', {0: em.outputs[0], 1: ab_.outputs[0]}).outputs[0], s.saida.inputs['Volume']); return s.m
def jato(de, para, comp, abre, t, liga=1.):
    """sopro de fogo de um ponto a outro, com luz própria ao longo dele"""
    if 'jato' not in _P: bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.); me = bpy.data.meshes.new('jato_o'); bm.to_mesh(me); bm.free(); me.materials.append(m_fogo()); o = bpy.data.objects.new('jato_o', me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; _P['jato'] = (o, np.array([v.co[:] for v in me.vertices]))
    o, q = _P['jato']; o.hide_render = bool(liga < .02); L_ = max(.2, comp*liga); R_ = 1.9*(.10+abre*L_); o.data.vertices.foreach_set('co', np.stack([(q[:, 0]+.5)*L_, q[:, 1]*2*R_, q[:, 2]*2*R_], 1).astype(np.float32).ravel()); o.data.update(); d = (V(para)-V(de)).normalized(); o.location = de; o.rotation_euler = d.to_track_quat('X', 'Z').to_euler(); n = m_fogo().node_tree.nodes; n['tempo'].outputs[0].default_value = t; n['ponta'].outputs[0].default_value = L_; n['abre'].outputs[0].default_value = abre
    for i, u in enumerate((.12, .40, .70)): lz('jato%d' % i, '#ff8a3a', (300, 420, 420)[i]*liga*(.88+.12*math.sin(t*31+i*2)), tuple(V(de)+d*L_*u+V((0, 0, .10))), (.12, .28, .40)[i])
def so(luz, quem):
    """bandeira de estúdio: a luz só pega em quem foi escolhido, não mancha o chão"""
    o = ms._L['x_'+luz]; n = 'so_'+quem
    if n not in bpy.data.collections: c = bpy.data.collections.new(n); [c.objects.link(q) for q in (DG.m if quem == 'dragao' else [o for o in bpy.data.objects if o.name.startswith(('bd_dente', 'gota_dente', 'gota_respingo'))] if quem == 'dentes' else [GENTE[quem].raiz, *GENTE[quem].raiz.children_recursive] if quem in GENTE else [NI.raiz, *NI.raiz.children_recursive])]
    o.light_linking.receiver_collection = bpy.data.collections[n]
def seco(*luzes):
    """lâmpada escondida não pode aparecer refletida na poça como uma bola acesa"""
    for n in luzes: o = ms._L.get('x_'+n); o and setattr(o, 'visible_glossy', False)
# ---------- A: o zero ----------
def _zero():
    a = Ator(NI, (-.26, 2.30, 0), .06, quadril=(0, 0, .85), inclina=.04, maoE=(-.12, -.24, 1.02), maoD=(.10, -.24, 1.10), dedosE=.95, dedosD=.95, cotE=(-1, .3, -.5), cotD=(1, .3, -.5), peE=(-.105, .03, 0), peD=(.115, -.05, 0), vb=(.31, -.22, .42), vt=(-.45, -.25, 1.60)); a.folego = 1.7; W = {'D': lambda t: 1-A.e(t, 2.72, 2.92)}; a.guia = vassoura2(NI, (.36, .60), W)
    a.em(.25, olhar=.0, cabeca=0., torce=0.).em(.50, olhar=-.62, torce=-.14, cabeca=.08, queixo=-.10).em(.80, olhar=-.58).em(1.02, olhar=.60, torce=.16, cabeca=-.07, queixo=-.08, quadril=(.02, 0, .835)).em(1.30, olhar=.52)
    a.em(1.52, olhar=.0, queixo=.05, torce=0., inclina=.13, quadril=(0, .03, .79), vb=(.28, -.17, .38), vt=(-.46, -.20, 1.57), cabeca=0.).em(2.30, olhar=-.03, queixo=.03, quadril=(0, .02, .785))
    a.em(2.50, vt=(-.62, -.20, 1.46), vb=(.27, -.17, .38), cabeca=-.20, tomba=-.07, olhar=-.12, quadril=(-.05, .01, .775), torce=-.05, inclina=.10).em(2.80, cabeca=-.15, olhar=-.02).em(3.12, vt=(-.56, -.20, 1.51), olhar=.36, cabeca=-.05, queixo=.0, quadril=(-.045, .0, .80), torce=.05).em(4.2, olhar=.46)
    a.em(2.72, maoD=(.10, -.26, 1.10)).em(3.02, maoD=(.27, -.27, 1.24), punhoD=(-.25, 0), palmaD=2.6, cotD=(1, .3, -.8), dedosD=(.15, .12, .15, .22, .1), abreD=.9)
    for i, (t, d) in enumerate(((3.20, .62), (3.36, .08), (3.52, .62), (3.68, .10))): a.em(t, dedosD=(d, d, d*1.05, d*1.1, .15))
    for t, k in ((.36, .5), (.90, .7), (1.36, 1.3)): a.empurra(t, quadril=(0, 0, -.28*k), inclina=.5*k, queixo=.5*k)   # susto a cada tocha
    a.empurra(2.42, pano=(-1.5, .25, .10)).empurra(2.62, pano=(-.8, .1, .05)); a.pisca(.62, 1.40, 2.46, 2.60)
    a.cara(0, **SUSTO).cara(.44, **{**SUSTO, 'px': -.6}).cara(.95, **{**SUSTO, 'px': .7}).cara(1.40, boca='dentes', sobr=-.4, sobry=.6, olho=1.2).cara(1.95, **{**SUSTO, 'px': .85, 'olho': 1.2}).cara(2.42, boca='dentes', sobr=-.45, sobry=.3, olho=.35).cara(2.68, boca='dentes', sobr=-.45, sobry=.65, olho=1.25, px=.75).cara(3.05, boca='sorriso', sobr=-.45, sobry=.7, olho=1.15, px=.55); return a.roda(4.0)
def _zero_fera():
    P0 = mais(POSE['espreita'], queixo=(.10, 0, 0)); f = Fera(DG, (.72, 7.45, 0), 0., **P0); f.K['olhos'] = [(-9., VT_(0.)), (2.38, VT_(0.)), (2.50, VT_(1.))]; f.K['some'] = [(-9., VT_(.94)), (1.35, VT_(.94)), (2.45, VT_(0.))]; f.K['bate'] = [(-9., VT_((.0, 14.)))]
    f.em(2.42, **P0).em(2.95, **mais(POSE['chega'], queixo=(.34, 0, 0), cab=(-.05, 0, .06))).em(3.45, **mais(POSE['chega'], queixo=(.16, 0, 0), cab=(.06, .10, .02), p3=(.04, 0, 0))).em(4.4, **mais(POSE['chega'], queixo=(.24, 0, 0), cab=(.0, .14, .05))).em(2.42, pos=(.72, 7.45, 0)).em(3.1, pos=(.50, 7.20, 0)); return f.roda(4.0)
VT_ = gesto.VT
def _enxame(n=8500):
    g = np.random.default_rng(11); uma('zf', _zero_fera).pose(2.4, some=0.); X = superficie(n); c = np.array([.85, 6.4, 0.]); an = g.uniform(0, 2*PI, n); ra = np.sqrt(g.uniform(.05, 1, n))*3.3; S = np.stack([c[0]+np.cos(an)*ra, c[1]-.9+np.sin(an)*ra*1.15, np.full(n, .02)], 1); d = np.linalg.norm((X-c)*(1, 1, .7), axis=1); t1 = 1.40+.98*np.clip(d/d.max(), 0, 1)+g.normal(0, .07, n); t0 = t1-g.uniform(.75, 1.35, n); return dict(X=X, S=S, t0=t0, t1=t1, c=c, fa=g.uniform(0, 6.28, (n, 3)), tam=(.0019+.0036*g.random(n)**2.2)*np.where(g.random(n) < .035, 1.9, 1.), q=g.random(n)**1.6)
def enxame(t):
    z = uma('enx', _enxame)
    def onde(t):
        u = np.clip((t-z['t0'])/(z['t1']-z['t0']), 0, 1.)[:, None]; e = u*u*(3-2*u); p = z['S']*(1-e)+z['X']*e; p[:, 2] += (np.sin(PI*u[:, 0])*.55*(1+z['q'])); r = p-z['c']; a = (1-e[:, 0])**1.3*2.6; ca, sa = np.cos(a), np.sin(a); p = np.stack([z['c'][0]+r[:, 0]*ca-r[:, 1]*sa, z['c'][1]+r[:, 0]*sa+r[:, 1]*ca, p[:, 2]], 1); w = (1-e)*.16; return p+w*np.sin(z['fa']+t*np.array((5.1, 4.3, 6.2)))
    P = onde(t); Ve = (P-onde(t-1/60))*60; vi = (t > z['t0']-.10)*np.clip((t-z['t0']+.10)/.25, 0, 1); fim = np.clip(1-(t-z['t1'])/.30, 0, 1); k = np.clip(.35+.5*z['q']+.35*np.sin(t*17+z['fa'][:, 0]), .05, 1)*vi*fim; return P, Ve, z['tam']*np.sqrt(vi*fim), QUENTE(k)*np.minimum(1, k+.15)[:, None]
def _solto(n=520):
    g = np.random.default_rng(4); return dict(p=np.stack([g.uniform(-3, 3, n), g.uniform(.8, 9, n), g.uniform(0, 4.6, n)], 1), v=np.stack([g.normal(0, .10, n), g.normal(-.05, .10, n), g.uniform(.10, .55, n)], 1), fa=g.uniform(0, 6.28, (n, 3)), tam=g.uniform(.0018, .0058, n), q=g.random(n))
def soltas(t, k=1., z0='sol'): # brasa que sobra no ar, com vida própria
    z = uma(z0, _solto); f = lambda t: (lambda p: np.stack([p[:, 0], p[:, 1], p[:, 2] % 4.6], 1))(z['p']+z['v']*t+.10*np.sin(z['fa']+t*np.array((1.7, 1.3, 2.1)))); P = f(t); Ve = (P-f(t-1/60))*60; Ve[np.abs(Ve[:, 2]) > 5] = 0; c = np.clip(.45+.5*np.sin(t*9*(.5+z['q'])+z['fa'][:, 1]), .05, 1); return P, Ve, z['tam']*k, QUENTE(c)*c[:, None]
def p_zero(t):
    a, f = uma('za', _zero), uma('zf', _zero_fera); mortas = ((19.5, .28), (13.5, .36), (7.5, .86), (1.5, 1.34)); ac = lambda y: 1-A.e(t, *next(((b, b+.07) for y0, b in mortas if abs(y-y0) < 1.5), (9, 9.1))); k = A.e(t, 1.30, 1.50); breu(k, ac); a.pose(t, dict(boca=bc_('oi', t)) if t > 3.02 else None); f.pose(t); DG.mostra(t > 1.30); g = A.e(t, 1.30, 2.35); viva = g*(1.05-.77*A.e(t, 2.35, 3.1)); DG.val['viva'].default_value = viva; c = DG.ponta('cab', (0, -.35, .12))
    P, Ve, T_, C = enxame(t); uma('B1', lambda: Brasas('brasa_a', len(P), 3.4)).poe(P, Ve, T_, C); uma('B2', lambda: Brasas('brasa_b', 520, 3.4)).poe(*soltas(t, .35+.65*g))
    fl = .86+.10*math.sin(t*23)+.06*math.sin(t*41); lz('en1', '#ff8432', 520*g*fl*(1-.45*A.e(t, 2.3, 2.9)), (1.0, 5.2, 1.3), .55); lz('en2', '#ff9a48', 34*g*fl, (1.9, 3.9, 1.1), .30); nz = DG.ponta('cab', (0, -.55, 0)); vv = A.e(t, 2.1, 2.7); lz('cara_f', '#ffb27a', 120*vv, tuple(nz+V((-.75, -1.15, .25))), .30); lz('cara_c', '#7fb4f0', 260*vv, tuple(nz+V((1.3, 1.2, 1.5))), .35); ol = A.e(t, 2.40, 2.52); lz('olho', '#ffb648', 20*ol, tuple(c+V((-.30, -.60, .10))), .06); lz('frio', '#8fb8e8', mix(55, 34, k), (-2.1, 1.1, 2.5), .7); lz('rosto', '#ffd9b4', mix(60, 52, k), (.55, .55, 1.75), .35); so('rosto', 'nina'); so('cara_f', 'dragao'); so('cara_c', 'dragao'); seco('en1', 'en2', 'olho')
    cam_(t, (0, (.0, .50, 1.36), (-.10, 2.45, 1.33), 25, .0), (2.3, (.08, .52, 1.40), (-.01, 2.45, 1.40), 23, .01), (3.9, (.10, .62, 1.42), (.02, 2.45, 1.42), 23.5, -.01), mao_=.7, treme=.0025*g*(1-A.e(t, 2.4, 2.7))+.010*max(0, 1-abs(t-2.45)/.12)); return dict(foco=NI)
BOCAS = dict(oi=[(3.06, 'o'), (3.22, 'fala'), (3.36, 'sorriso')], sabao=[(1.27, 'riso'), (1.62, 'fala'), (1.75, 'traco'), (1.80, 'o'), (2.02, 'sorriso')])   # boca no tempo da voz gravada
def bc_(k, t): return next((b for a, b in reversed(BOCAS[k]) if t >= a), 'sorriso')
def breu(k, ac=lambda y: 1.):
    """tochas morrem uma a uma; sobra o azul frio que desce do teto. k = 0 aceso, 1 breu"""
    for q_, x_ in (('frente', 99.), ('gelo', 0.)): [setattr(v, 'default_value', x_) for v in DG.val.get(q_, [])]   # toda cena começa com o dragão inteiro; quem o desfaz muda depois do breu
    ms.luz('escuro' if k > .5 else 'fogo'); hx = lambda a, c: '#%02x%02x%02x' % tuple(round(mix(int(a[i:i+2], 16), int(c[i:i+2], 16), k)) for i in (1, 3, 5)); b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = srgb(hx('#4c6478', '#28405c')); b.inputs[1].default_value = mix(.26, .15, k); d9.nevoa(hx('#26323c', '#0b141e'), hx('#38404a', '#101c28'), 9, 64, 10.); ms._L['lua'].data.energy = mix(520, 210, k); bpy.context.scene.world.node_tree.nodes['vista'].inputs[1].default_value = mix(.30, .10, k)
    [setattr(n.inputs['Strength'], 'default_value', .11) for n in bpy.data.materials['vitral'].node_tree.nodes if n.type == 'EMISSION' and k > .5]
    for i, o in enumerate(ms.O['luzes']): f = ac(o.location.y)*(.92+.08*math.sin(o.location.y*7+k)); o.data.energy = 420*f; ms.O['chamas'][2*i].hide_render = ms.O['chamas'][2*i+1].hide_render = f < .05
def vara_na_mao(h, c, d, u=.45):
    """vassoura presa ao punho: d = direção do cabo (do pelo para a ponta) no espaço do corpo, já com a cambalhota"""
    d = (h.raiz.matrix_world.to_3x3()@V(d)).normalized(); g_ = h.maos['ED'.index(c)][0].matrix_world@V((0, 0, .062)); bota(VA, g_-d*1.42*u, g_-d*(1.42*u-1.)); return g_
def esparrama(n, onde, raio, forca, sobe, r0, r1, vida, a, seme=7, nasce=0.):
    g = np.random.default_rng(seme); an = g.uniform(0, 2*PI, n); q = np.sqrt(g.random(n)); d = np.stack([np.cos(an), np.sin(an), 0*an], 1); return dict(p=np.array(onde)+d*(q*raio)[:, None]+(0, 0, .06), v=d*(g.uniform(.35, 1, n)*forca)[:, None]+np.stack([0*an, 0*an, g.uniform(.1, 1, n)*sobe], 1), r0=r0*g.uniform(.7, 1.3, n), r1=r1*g.uniform(.6, 1.3, n), vida=vida*g.uniform(.7, 1.2, n), nasce=nasce+g.uniform(0, .06, n), a=a)
def faisca(t, z): # estilhaço aceso: sai rápido, cai e apaga
    d = np.maximum(t-z['n'], 0)[:, None]; k = 2.2; q = (1-np.exp(-k*d))/k; P = z['p']+z['v']*q; P[:, 2] = np.maximum(P[:, 2]-3.6*d[:, 0]**2, .015); Ve = z['v']*np.exp(-k*d); Ve[:, 2] -= 7.2*d[:, 0]; u = np.clip(d[:, 0]/z['vida'], 0, 1); k_ = np.where((t > z['n']) & (u < 1), 1-u, 0.); Ve[P[:, 2] < .02] *= .2; return P, Ve, z['tam']*np.sqrt(k_), QUENTE(np.clip(k_*1.1, 0, 1))
def jorro(n, onde, forca, sobe, nasce=0., dura=.02, tam=.006, vida=.9, seme=3, dire=(0, 0, 0)):
    g = np.random.default_rng(seme); an = g.uniform(0, 2*PI, n); return dict(p=np.array(onde)*np.ones((n, 3))+g.normal(0, .05, (n, 3)), v=np.stack([np.cos(an)*forca, np.sin(an)*forca, np.ones(n)*sobe], 1)*g.uniform(.15, 1, (n, 1))+np.array(dire), n=nasce+g.uniform(0, dura, n), vida=vida*g.uniform(.4, 1.2, n), tam=tam*g.uniform(.35, 1.2, n))
# ---------- B: a patada ----------
HIT = .98; ALVO = (-.23, 2.52, 0.)
def _patada():
    a = Ator(NI, (-.22, 2.62, 0), 2.95, quadril=(0, .02, .80), inclina=.10, maoE=(-.16, -.30, 1.08), maoD=(.22, -.26, .92), cotE=(-1, .2, -.4), cotD=(1, .2, -.4), dedosE=.95, dedosD=.95, peE=(-.15, -.05, 0), peD=(.16, .10, 0)); a.folego = 1.8
    a.em(.10, queixo=-.14, inclina=.02).em(.42, lugar=(-.16, 2.40, 0), quadril=(0, .05, .76), queixo=-.34, inclina=-.10, maoE=(-.25, -.36, 1.30), maoD=(.28, -.30, 1.08), dedosE=.25, abreE=.8)
    a.passo('E', .12, .30, (-.05, 2.26), 3.1).passo('D', .30, .46, (-.34, 2.24), 2.8)
    a.em(.42, vira=2.95).em(.64, vira=3.6, lugar=(-.22, 2.34, 0), quadril=(-.03, .02, .55), inclina=.42, torce=-.35, queixo=-.30, maoE=(-.30, .14, .78), maoD=(.24, .10, .70), olhar=-.3, dedosE=.4).em(.40, solto=0.).em(.70, solto=0.).em(.78, solto=1.)
    # mergulho: o corpo estica e voa de lado
    a.em(.70, rola=0., vira=4.6).em(.84, vira=5.15, lugar=(-.72, 2.02, .16), quadril=(0, 0, .84), inclina=-.06, torce=0., queixo=-.45, olhar=0., maoE=(-.24, -.18, 1.58), maoD=(.34, -.18, 1.50), cotE=(-1, 0, 0), cotD=(1, 0, 0), peE=(-.10, .10, -.80), peD=(.11, .0, -.76), bicoE=.9, bicoD=.9, dedosE=.2, dedosD=.95, rola=1.05).em(.98, lugar=(-1.10, 1.80, -.30), rola=1.75, queixo=.25, maoE=(-.42, -.30, 1.28), maoD=(.50, -.30, 1.24)).em(1.04, maoE=(-.44, -.38, 1.04), maoD=(.50, -.38, 1.00))
    # cambalhota: vira bola, queixo no peito, joelho no queixo
    T_ = dict(quadril=(0, 0, .84), inclina=1.30, queixo=1.05, maoE=(-.27, -.50, .62), maoD=(.33, -.50, .60), peE=(-.10, -.30, -.30), peD=(.10, -.28, -.27), bicoE=.3, bicoD=.3, cotE=(-1, .2, -.2), cotD=(1, .2, -.2)); a.em(1.10, lugar=(-1.30, 1.70, -.40), rola=2.75, vira=5.15, **T_).em(1.32, rola=4.65, lugar=(-1.55, 1.56, -.42), **T_).em(1.30, solto=1.).em(1.47, solto=1.).em(1.56, solto=0.)
    # sai agachada, pé derrapando, mão no chão
    a.em(1.54, rola=6.283, lugar=(-1.76, 1.44, 0), quadril=(0, .06, .40), inclina=.62, queixo=-.10, vira=5.6).em(1.80, vira=7.15, lugar=(-1.88, 1.38, 0), quadril=(.02, .06, .36), inclina=.52, torce=.12, queixo=-.42, olhar=.0, maoE=(-.34, -.32, .07), maoD=(.34, .10, .52), dedosE=(.05,)*5, abreE=1., cotE=(-1, .3, .2), cotD=(1, .6, .1), tomba=.06).em(2.4, quadril=(.02, .05, .39), inclina=.46, queixo=-.40, vira=7.25, olhar=.25)
    a.passo('E', 1.44, 1.57, (-1.84, 1.34), 4.6, .05).passo('D', 1.40, 1.55, (-1.56, 1.64), 4.9, .05).passo('E', 1.62, 1.80, (-1.96, 1.20), 6.7, .05).passo('D', 1.70, 1.92, (-1.90, 1.64), 7.5, .07); a.encosta = (1.02, 1.52); a.empurra(HIT, inclina=0.); a.pisca(1.60)
    a.cara(-1, boca='dentes', sobr=-.45, sobry=.7, olho=1.25).cara(.60, boca='dentes', sobr=.2, sobry=.2, olho=1.1).cara(.80, boca='grito', sobr=-.4, sobry=.5, olho=1.1).cara(1.02, boca='dentes', sobr=-.3, olho=.3).cara(1.56, boca='dentes', sobr=.45, sobry=.1, olho=1.1); return a.roda(2.5)
def vara_mergulho(t):
    """na cambalhota a vassoura fica deitada ao longo do eixo do giro, para fora do corpo: não corta a cabeça nem o chão"""
    a, b = A.e(t, .60, .84), A.e(t, 1.44, 1.72); d = V((.25, -.55, .75)).lerp(V((1., -.06, .05)), a).lerp(V((.86, .30, .42)), b); vara_na_mao(NI, 'D', tuple(d), mix(mix(.45, .12, a), .24, b))
def _patada_fera():
    I = mais(POSE['chega'], queixo=(.2, 0, 0)); E1 = mais(POSE['ergue'], queixo=(.75, 0, 0)); G = POSE['golpe']; f = Fera(DG, (.80, 7.2, 0), 0., **mais(E1, c0=(.25, 0, 0), c1=(.35, 0, 0), braD=(1.1, 0, .5), queixo=(-.4, 0, 0)))
    f.K['bate'] = [(-9., VT_((.15, 10.))), (.0, VT_((.35, 10.))), (.42, VT_((1., 14.))), (.74, VT_((1., 16.))), (HIT, VT_((.80, 34.))), (1.5, VT_((.55, 26.))), (2.5, VT_((.60, 22.)))]
    f.em(-.2, pos=(.74, 7.15, 0)).em(.42, pos=(.44, 6.78, 0), giro=.05, **E1).em(.76, pos=(.42, 6.95, .04), giro=.05, **mais(E1, braD=(-.16, 0, -.10), c0=(-.08, 0, 0), cab=(.06, 0, 0), queixo=(-.35, 0, 0))).em(HIT, pos=(.34, 5.42, 0), giro=.02, **mais(G, queixo=(.30, 0, 0)))
    f.em(1.28, pos=(.34, 5.40, 0), **mais(G, queixo=(.12, 0, 0), braD=(.03, 0, 0))).em(1.62, **mais(G, c0=(-.12, 0, -.06), p0=(.12, 0, -.25), p1=(.05, 0, -.30), p2=(0, 0, -.25), cab=(-.10, 0, -.25), queixo=(.45, 0, 0), braD=(.45, 0, 0), antD=(-.35, 0, 0)), giro=-.14).em(2.4, pos=(.30, 5.55, 0), **mais(G, c0=(-.16, 0, -.08), p0=(.10, 0, -.30), p1=(.05, 0, -.34), p2=(0, 0, -.30), cab=(-.12, 0, -.28), queixo=(.65, 0, 0), braD=(.75, 0, .05), antD=(-.55, 0, 0)), giro=-.20); f.empurra(HIT, c0=(1.2, 0, 0), p1=(2.0, 0, 0), p3=(2.2, 0, 0), cab=(3.0, 0, 0), r3=(1.5, 0, 0)); return f.roda(2.5)
def p_patada(t):
    a, f = uma('ba', _patada), uma('bf', _patada_fera); breu(1., lambda y: 0.); a.pose(t); f.pose(t); DG.mostra(True); vara_mergulho(t); go = A.e(t, 1.65, 2.35); DG.val['viva'].default_value = .30+.45*A.e(t, .2, .6)*(1-A.e(t, HIT+.1, 1.6))+.5*go; lz('goela', '#ff8a3a', 420*go*(.9+.1*math.sin(t*37)), tuple(DG.ponta('queixo', (0, -.30, .10))), .10); d = t-HIT; im = math.exp(-max(0, d)/.16) if d >= 0 else 0.; p = V(ALVO)
    uma('B2', lambda: Brasas('brasa_b', 520, 3.4)).poe(*soltas(t+3.9)); uma('B3', lambda: Brasas('brasa_c', 420, 6.)).poe(*faisca(t, uma('fx', lambda: jorro(420, (*ALVO[:2], .08), 6.5, 6.5, HIT, .03, .0075, .75))))
    uma('Pd', lambda: Pedras('entulho_a', 90, (*ALVO[:2], .02), .42, 3.6, 5.6, .20)).poe(d); uma('Bf', lambda: Bafo('po_a', 34)).poe(*poeira(t, uma('pz', lambda: esparrama(34, ALVO, .35, 5.2, 1.7, .09, .62, 1.5, .34, nasce=HIT))))
    fl = .9+.07*math.sin(t*23)+.05*math.sin(t*41); lz('en1', '#ff8432', 420*fl, (1.6, 5.4, 2.6), .6); lz('contra', '#7fb0ea', 620, (1.4, 8.5, 5.4), .9); lz('frio', '#8fb8e8', 420, (-2.6, -1.4, 3.4), .8); lz('rosto', '#ffd0a0', 300, (1.4, -.6, 2.2), .5); so('rosto', 'nina'); lz('hit', '#ffb060', 520*im, (p.x, p.y, .35), .15); seco('en1', 'hit', 'goela')
    c0 = ((-.50, -.55, .62), (-.06, 4.0, 1.70)); q = NI.raiz.location; cam_(t, (0, *c0, 17, .03), (.62, (-.42, -.35, .58), (-.06, 4.0, 1.62), 17.5, .05), (HIT-.04, (-.05, -1.05, .60), (-1.02, 2.55, 1.14), 15.8, -.06), (1.55, (.42, -1.35, .80), (-1.22, 1.9, .98), 17, -.03), (2.5, (.30, -1.0, .84), (-1.24, 1.9, 1.05), 17.5, .02), mao_=1.6, treme=.006+.075*im); return dict(foco=NI)
# ---------- C: por baixo do fogo ----------
Y0 = -2.75; TC = .72; VC = VEL_CORRIDA*30   # m/s
def _yc(t): # corre, cai de joelhos e escorrega no sabão perdendo velocidade aos poucos
    if t < TC: return Y0+VC*t
    d = t-TC; return Y0+VC*TC+VC*(d-.12*d*d)
def _sabao():
    S0 = dict(quadril=(0, .02, .30), inclina=-.62, queixo=.40, olhar=.72, torce=.22, maoE=(-.46, .30, .34), maoD=(.40, .16, .40), cotE=(-1, .2, -.3), cotD=(1, .3, -.2), peE=(-.15, .44, .05), peD=(.16, .42, .05), bicoE=1.35, bicoD=1.35, dedosE=(.1,)*5, abreE=1., dedosD=.95, solto=1.); a = Ator(NI, (-.10, 0, 0), PI, **{**S0, 'peE': (-.15, .44, .05-.30), 'peD': (.16, .42, .05-.30)}); a.K['solto'] = [(-9., VT_(1.))]; a.folego = 1.6
    p = lambda o: {**o, **{k: (v[0], v[1], v[2]+.86-o['quadril'][2]) for k, v in o.items() if k in ('maoE', 'maoD')}, 'peE': tuple(x-y for x, y in zip(o['peE'], o['quadril'])), 'peD': tuple(x-y for x, y in zip(o['peD'], o['quadril']))}; o = {k: v for k, v in S0.items() if k != 'solto'}
    a.K = {**a.K, **{k: [(-9., VT_(v) if not k.startswith('dedos') else VT_((v,)*5 if not hasattr(v, '__len__') else v))] for k, v in p(o).items()}}
    a.em(TC, **p({**o, 'inclina': -.30, 'quadril': (0, -.02, .42)})).em(TC+.26, **p({**o, 'inclina': -1.02, 'quadril': (0, .06, .29), 'queixo': .62, 'maoE': (-.52, .44, .16), 'maoD': (.42, .30, .26)})).em(TC+.62, **p({**o, 'inclina': -1.12, 'quadril': (0, .07, .28), 'queixo': .66, 'maoE': (-.50, .52, .10), 'maoD': (.44, .36, .22)})).em(TC+1.05, **p({**o, 'inclina': -.98, 'queixo': .55, 'maoE': (-.54, .40, .22)})).em(TC+1.45, **p({**o, 'inclina': -.50, 'queixo': .30, 'quadril': (0, .0, .34)}))
    a.empurra(TC+.10, queixo=1.6, inclina=.9); a.cara(-1, boca='dentes', sobr=.4, olho=1.05).cara(TC, boca='dentes', sobr=.2, sobry=.3, olho=1.2).cara(TC+.95, boca='riso', sobr=.3, olho=1.1); return a.roda(2.4)
def _sabao_fera():
    P = mais(POSE['sopro'], queixo=(.66, 0, 0), p0=(.08, 0, 0), p1=(.08, 0, 0), p3=(-.24, 0, 0), cab=(-.86, 0, 0)); f = Fera(DG, (.10, 7.6, 0), 0., **mais(P, p0=(-.35, 0, 0), p2=(-.2, 0, 0), queixo=(-.4, 0, 0))); f.K['bate'] = [(-9., VT_((.55, 14.))), (.45, VT_((.75, 17.))), (1.2, VT_((.62, 13.))), (2.4, VT_((.7, 16.)))]
    f.em(.0, **mais(P, p0=(-.30, 0, 0), p2=(-.18, 0, 0), queixo=(-.2, 0, 0))).em(.30, **mais(P, p0=(-.34, 0, 0), p2=(-.24, 0, 0), queixo=(-.35, 0, 0))).em(.70, **P).em(1.10, **mais(P, p2=(.05, 0, .03))).em(1.70, **mais(P, p1=(.10, 0, .05), p2=(.12, 0, .05), cab=(.08, 0, 0))).em(2.4, **mais(P, p0=(.10, 0, 0), p1=(.20, 0, .05), p2=(.24, 0, .05), p3=(.38, 0, 0), cab=(.70, 0, 0))); return f.roda(2.4)
def lento(t, a=.86, b=1.26, k=.42):
    """câmera lenta entre a e b (tempo da ação), com entrada e saída macias"""
    T = uma('lento', lambda: np.concatenate([[0], np.cumsum([1/(1-(1-k)*A.e(x, a-.10, a+.02)*(1-A.e(x, b-.02, b+.12))) for x in np.arange(0, 4, .004)])*.004])); return float(np.interp(t, T, np.arange(len(T))*.004))
def p_sabao(t):
    t = lento(t)
    a, f = uma('ca', _sabao), uma('cf', _sabao_fera); breu(1., lambda y: 0.); f.pose(t); DG.mostra(True); y = _yc(t); X_ = -.10; w = A.e(t, TC-.05, TC+.11); q = a.pose(t).pq
    if w < 1: # corrida aprovada, inteira; só no fim ela vira a queda de joelhos
        k = corre(t*30); z = k.get('pos', ZERO3)[2]
        if w <= 0: k.update(pos=(X_, y, z), giro=PI, rosto=dict(boca='dentes', sobr=.4, olho=1.05)); NI.pose(**k)
        else: m = {c: (mist(k[c], v, w) if c in k and c not in ('rosto', 'pos', 'giro', 'aponta') else v) for c, v in q.items()}; m.update(pos=(X_, y, z*(1-w)), giro=PI); NI.pose(**m)
    else: NI.pose(**{**q, 'pos': (X_, y, 0), 'giro': PI})
    bpy.context.view_layer.update(); vara_na_mao(NI, 'D', mx_((.10, -.72, .30), (.25, -.90, .42), w), mix(.45, .31, w)); b, bd = DG.boca(.16); li = A.e(t, .72, 1.08); jato(tuple(b), (-.10, -2.6, 1.70), 9.0, .050, t, li)
    uma('B2', lambda: Brasas('brasa_b', 520, 3.4)).poe(*soltas(t+7)); n = 700; g = np.random.default_rng(8); nas = np.sort(g.uniform(TC+.06, 2.3, n)); Y_ = np.array([_yc(x) for x in nas]); z = uma('esp', lambda: dict(p=np.stack([X_+g.choice([-.15, .15], n)+g.normal(0, .03, n), Y_-.05, np.full(n, .03)], 1), v=np.stack([g.normal(0, 1.1, n), g.uniform(.4, 3.4, n), g.uniform(.4, 2.6, n)], 1), n=nas, vida=g.uniform(.25, .75, n), tam=g.uniform(.003, .010, n)))
    P, Ve, T_, _ = faisca(t, z); uma('B4', lambda: Espuma('gota', n)).poe(P, T_*.9, Ve); poe_rastro('gota_c', t, uma('rc', lambda: (lambda q: rastro(1500, [X_]*len(q), [_yc(v) for v in q], q))(np.linspace(TC+.10, 2.3, 60)))); fb = b.lerp(V((-.1, -1.6, 1.1)), .6); uma('B3', lambda: Brasas('brasa_c', 420, 6.)).poe(*faisca(t, uma('fz', lambda: jorro(420, (-.10, 1.2, 1.35), 1.1, 1.3, .80, .9, .006, .7, 9, (0, -5.5, .2)))))
    lz('en1', '#ff8432', 260, (1.7, 7.2, 2.6), .6); seco('en1', 'jato0', 'jato1', 'jato2'); lz('contra', '#7fb0ea', 210, (2.6, 6.5, 4.6), .9); lz('frio', '#8fb8e8', 230, (-3.2, y-.8, 2.6), .8); lz('rosto', '#ffcf9c', 120+110*w, (-1.7, y+1.5, 1.3), .4); so('rosto', 'nina')
    v = min(1, t/.5); cam_(t, (0, (-2.55, Y0+1.0, .62), (.0, Y0+.42, .86), 23, .02), (TC, (-2.50, _yc(TC)+.45, .55), (.0, _yc(TC)+.10, .84), 24, -.03), (TC+.55, (-2.35, _yc(TC+.55)+.05, .46), (.0, _yc(TC+.55)-.08, .82), 24, -.05), (1.75, (-2.55, _yc(1.75)-.45, .46), (.0, _yc(1.75)-.05, .98), 21, .0), (2.3, (-2.75, _yc(2.3)-.9, .50), (.0, _yc(2.3)+.0, 1.05), 20, .02), mao_=1.4, treme=.005+.010*li); return dict(foco=NI)
# ---------- D: sai do outro lado ----------
def _saida():
    a = Ator(NI, (-.70, 8.75, 0), PI+.05, quadril=(0, .06, .30), inclina=-.55, queixo=.35, maoE=(-.52, .26, .30), maoD=(.42, .14, .42), cotE=(-1, .3, -.2), cotD=(1, .3, -.2), peE=(-.15, .44, .05), peD=(.16, .42, .05), dedosE=(.1,)*5, abreE=1., dedosD=.95); a.folego = 1.7
    a.em(.0, lugar=(-.70, 8.9, 0)).em(.30, lugar=(-.80, 10.0, 0), inclina=-.30, vira=PI+.10).em(.62, lugar=(-.92, 10.62, 0), inclina=.30, queixo=-.12, quadril=(0, .02, .36), vira=PI-.12, maoE=(-.42, -.20, .60), dedosE=.5)
    a.em(.80, quadril=(.0, .02, .40), inclina=.42, torce=.15, maoE=(-.30, -.12, .66), maoD=(.38, -.24, .84)).em(.98, maoD=(.33, -.50, 1.04)).em(1.10, lugar=(-.92, 10.66, 0), quadril=(.05, .0, .875), inclina=-.08, torce=-.22, queixo=.02, maoE=(-.23, -.05, 1.00), punhoE=(.3, 0), dedosE=.9, maoD=(.36, -.50, 1.12), tomba=.06, vira=PI-.20).em(1.34, quadril=(.055, .0, .855), inclina=.02, torce=-.15, maoD=(.40, -.34, 1.10)).em(1.55, maoD=(.40, -.20, 1.02), queixo=-.05, cabeca=.10).em(2.2, maoD=(.40, -.20, 1.01), cabeca=.12)
    for c, l in (('E', -1), ('D', 1)): # joelhos escorregam junto com o corpo até ele parar; depois um pé de cada vez
        for k in range(13): u = k*.05; y = float(np.interp(u, (0, .30, .62), (8.9, 10.0, 10.62))); x = float(np.interp(u, (0, .30, .62), (-.70, -.80, -.92))); a.pp[c].append((u-.05, u, (x-l*.155, y-.44, .05), PI, 0.))
    a.passo('D', .66, .84, (-1.06, 10.80), PI-.3, .10).passo('E', .84, 1.02, (-.74, 10.62), PI+.25, .10); a.em(.0, bicoE=1.35, bicoD=1.35)
    a.cara(-1, boca='dentes', sobr=.1, sobry=.4, olho=1.2).cara(.62, boca='dentes', sobr=.3, olho=.9).cara(1.05, boca='sorriso', sobr=.35, olho=.9).cara(1.27, boca='riso', sobr=.3, olho=.95); a.pisca(.72, 2.12); return a.roda(2.6)
def _saida_fera():
    """procura embaixo dela mesma, não acha, e a cabeça volta por cima do ombro até dar de cara com a Nina"""
    V0 = mais(POSE['sopro'], queixo=(.35, 0, 0)); A_ = dict(c0=(.23, 0, 0), c1=(-.30, 0, 0), p0=(-.40, 0, .50), p1=(.13, 0, .50), p2=(.60, 0, -.10), p3=(.50, 0, -.10), cab=(.14, 0, .50), queixo=(.12, 0, 0)); Z = dict(c0=(.35, 0, 0), c1=(-.37, 0, 0), p0=(-.10, 0, .56), p1=(.02, -.41, .56), p2=(-.11, -.41, .56), p3=(-.27, .36, .56), cab=(-.12, -.02, .72), queixo=(.10, 0, 0)); f = Fera(DG, (.25, 7.4, 0), 0., **V0); f.K['bate'] = [(-9., VT_((.6, 14.))), (1., VT_((.45, 12.))), (2.4, VT_((.40, 15.)))]
    f.em(.10, **V0).em(.40, **mais(V0, p1=(.15, 0, .10), cab=(.15, 0, .20))).em(.80, giro=.20, **A_).em(1.22, giro=.35, **Z).em(1.62, **mais(Z, cab=(.0, .26, .0))).em(2.4, giro=.37, **mais(Z, cab=(.02, .30, .02), queixo=(.12, 0, 0))); f.em(.10, giro=0.); return f.roda(2.6)
def p_saida(t):
    a, f = uma('da', _saida), uma('df', _saida_fera); breu(1., lambda y: 0.); f.pose(t); DG.mostra(True); a.pose(t, dict(boca=bc_('sabao', t)) if t >= 1.27 else None); DG.val['viva'].default_value = .34; q = NI.raiz.location.copy(); g = A.e(t, .90, 1.44); an = mix(-.25, -2*PI+.06, g); w = A.e(t, .74, .98); d = V((.25, -.90, .42)).lerp(V((math.sin(an), .0, math.cos(an))), w); vara_na_mao(NI, 'D', tuple(d), .5)
    'pecas_chao' in globals() and pecas_chao(t)
    n = 520; gn = np.random.default_rng(12); nas = np.sort(gn.uniform(-.25, .60, n)); Yk = np.interp(nas, (-.25, 0, .30, .62), (7.9, 8.9, 10.0, 10.62)); Xk = np.interp(nas, (0, .30, .62), (-.70, -.80, -.92)); z = uma('esd', lambda: dict(p=np.stack([Xk+gn.choice([-.16, .16], n), Yk+.10, np.full(n, .03)], 1), v=np.stack([gn.normal(0, 1.5, n), gn.uniform(-.4, 2.8, n), gn.uniform(.5, 2.7, n)], 1), n=nas, vida=gn.uniform(.25, .75, n), tam=gn.uniform(.003, .010, n))); P, Ve, T_, _ = faisca(t, z); uma('B5', lambda: Espuma('gota_d', n)).poe(P, T_*.9, Ve); poe_rastro('gota_e', t, uma('rd', lambda: rastro(1700, np.interp(np.linspace(-.6, .62, 60), (0, .30, .62), (-.70, -.80, -.92)), np.interp(np.linspace(-.6, .62, 60), (-.6, -.25, 0, .30, .62), (6.6, 7.9, 8.9, 10.0, 10.62)), np.linspace(-.6, .62, 60)))); uma('B2', lambda: Brasas('brasa_b', 520, 3.4)).poe(*soltas(t+10))
    lz('en1', '#ff8432', 105, (1.9, 7.6, 1.6), .6); lz('contra', '#ff9a50', 90, (-2.2, 8.4, 1.8), .5); lz('frio', '#9cc4f4', 520, (1.8, 13.2, 3.4), .9); lz('rosto', '#ffe0c0', 190, (-1.9, 12.8, 1.9), .4); so('rosto', 'nina'); nz = DG.ponta('cab', (0, 0, 0)); lz('cara_f', '#ffc890', 420*A.e(t, .75, 1.25), tuple(nz+V((-1.3, 2.3, .3))), .35); so('cara_f', 'dragao'); seco('en1', 'contra')
    cam_(t, (0, (-.95, 12.9, .52), (-.55, 9.2, .95), 21, .03), (.60, (-1.05, 12.65, .60), (-.75, 9.4, 1.02), 22, -.02), (1.2, (-1.14, 12.60, .92), (-.90, 9.8, 1.24), 22.5, .0), (2.5, (-1.12, 12.42, 1.04), (-.90, 9.8, 1.31), 23.5, .01), mao_=1.1, treme=.004); return dict(foco=NI)
DUR = dict(zero=3.8, patada=2.4, sabao=2.55, saida=2.35)
