"""Peças comuns: malha a partir de listas, tubo quadrado que dobra, material de desenho com volume, traço."""
import bpy, numpy as np, math
from mathutils import Vector, Matrix, Euler
V = Vector
lim = lambda x, a=0., b=1.: max(a, min(b, x))
suave = lambda t: (lambda t: t*t*(3-2*t))(lim(t))
rampa = lambda f, a, b: lim((f-a)/(b-a))
mix = lambda a, b, t: a+(b-a)*t
def srgb(h, a=1.):
    c = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]; return (*[x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in c], a)
def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def malha(nome, vs, fs, mat=None, uv=None, liso=True, cor=None, pai=None):
    m = bpy.data.meshes.new(nome); m.from_pydata([tuple(v) for v in vs], [], fs)
    if uv is not None:
        l = m.uv_layers.new(name='uv'); idx = np.empty(len(m.loops), int); m.loops.foreach_get('vertex_index', idx); l.data.foreach_set('uv', np.asarray(uv, dtype=np.float32)[idx].ravel())
    if cor is not None:
        a = m.attributes.new('cor', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.asarray(cor, dtype=np.float32).ravel())
    if liso: m.polygons.foreach_set('use_smooth', [True]*len(m.polygons))
    m.update(); o = bpy.data.objects.new(nome, m); bpy.context.scene.collection.objects.link(o)
    if mat: m.materials.append(mat)
    if pai: o.parent = pai
    return o
class No:
    """atalho para montar materiais"""
    def __init__(s, nome):
        s.m = bpy.data.materials.new(nome); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear(); s.saida = s.t.nodes.new('ShaderNodeOutputMaterial')
    def n(s, tipo, _in={}, **kw):
        x = s.t.nodes.new(tipo)
        for k, v in kw.items(): setattr(x, k, v)
        for k, v in _in.items():
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, x.inputs[k])
            else: x.inputs[k].default_value = v
        return x
    def conta(s, op, a, b=0., **k): return s.n('ShaderNodeMath', {0: a, 1: b}, operation=op, **k).outputs[0]
    def mistura(s, f, a, b, modo='MIX'):
        x = s.t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = modo; E = x.inputs
        for sk, v in ((E[0], f), (E[6], a), (E[7], b)):
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sk)
            else: sk.default_value = v
        return x.outputs[2]
    def rampa(s, f, pts, modo='LINEAR'):
        x = s.n('ShaderNodeValToRGB', {0: f}); r = x.color_ramp; r.interpolation = modo
        while len(r.elements) < len(pts): r.elements.new(.5)
        for e, (p, c) in zip(r.elements, pts): e.position = p; e.color = c if len(c) == 4 else (*c, 1)
        return x.outputs[0]
    def fim(s, sh): s.t.links.new(sh, s.saida.inputs[0]); return s.m
LUZ = {'dir': (-.45, -.8, .42), 'fogo': (.9, -.2, -.1), 'cor': '#ffffff', 'fogo_f': 0.}
_pol = []   # nós que mudam por plano: direção e cor da luz do desenho
def desenho(nome, cor, img=None, sombra='#8d6a86', escuro=None, suave_borda=0., alfa=False):
    """MATERIAL DO PERSONAGEM: cor quase chapada, sombra em degrau duro (desenhada), rima de luz do fogo; só 30% reage à luz real."""
    s = No(nome)
    if img is not None: tx = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=img, extension='EXTEND'); base = tx.outputs[0]
    else: base = s.n('ShaderNodeRGB'); base.outputs[0].default_value = srgb(cor); base = base.outputs[0]
    nor = s.n('ShaderNodeNewGeometry').outputs['Normal']
    d = s.n('ShaderNodeCombineXYZ', dict(zip('XYZ', V(LUZ['dir']).normalized()))); g = s.n('ShaderNodeCombineXYZ', dict(zip('XYZ', V(LUZ['fogo']).normalized())))
    lum = s.n('ShaderNodeVectorMath', {0: nor, 1: d.outputs[0]}, operation='DOT_PRODUCT').outputs['Value']; q = s.n('ShaderNodeVectorMath', {0: nor, 1: g.outputs[0]}, operation='DOT_PRODUCT').outputs['Value']
    deg = s.rampa(lum, [(.0, srgb(sombra)), (.20, srgb(sombra)), (.235, (1, 1, 1))]) if not suave_borda else s.rampa(lum, [(.0, srgb(sombra)), (.62, (1, 1, 1))])
    c = s.mistura(1., base, deg, 'MULTIPLY'); tinta = s.n('ShaderNodeRGB', label='ambiente'); tinta.outputs[0].default_value = srgb(LUZ['cor']); c = s.mistura(1., c, tinta.outputs[0], 'MULTIPLY')
    ff = s.n('ShaderNodeValue', label='fogo'); ff.outputs[0].default_value = LUZ['fogo_f']; rq = s.rampa(q, [(.3, (0, 0, 0)), (.36, (1, 1, 1))] if not suave_borda else [(.0, (0, 0, 0)), (.9, (1, 1, 1))])
    c = s.mistura(s.conta('MULTIPLY', ff.outputs[0], s.n('ShaderNodeRGBToBW', {0: rq}).outputs[0]), c, s.mistura(1., base, srgb('#ffae62'), 'MULTIPLY')); c = s.mistura(ff.outputs[0], c, s.mistura(1., c, srgb('#ffe2c0'), 'MULTIPLY'))
    e = s.n('ShaderNodeEmission', {0: c, 1: .74}); b = s.n('ShaderNodeBsdfDiffuse', {0: c}); sh = s.n('ShaderNodeAddShader', {0: e.outputs[0], 1: s.n('ShaderNodeMixShader', {0: .3, 1: s.n('ShaderNodeBsdfDiffuse', {0: (0, 0, 0, 1)}).outputs[0], 2: b.outputs[0]}).outputs[0]}).outputs[0]
    if alfa: sh = s.n('ShaderNodeMixShader', {0: tx.outputs[1], 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: sh}).outputs[0]
    _pol.append((tinta.outputs[0], ff.outputs[0], d.inputs, g.inputs)); return s.fim(sh)
def iluminar(cor=None, fogo=None, dir=None, fdir=None):
    for t, ff, d, g in _pol:
        if cor: t.default_value = srgb(cor)
        if fogo is not None: ff.default_value = fogo
        for alvo, x in ((d, dir), (g, fdir)):
            if x:
                for i, v in enumerate(V(x).normalized()): alvo[i].default_value = v
def tinta(nome='traco', cor='#2a1633'):
    s = No(nome); return s.fim(s.n('ShaderNodeMixShader', {0: s.n('ShaderNodeNewGeometry').outputs['Backfacing'], 1: s.n('ShaderNodeEmission', {0: srgb(cor)}).outputs[0], 2: s.n('ShaderNodeBsdfTransparent').outputs[0]}).outputs[0])
def tracar(o, mt, esp=.007):
    """casco invertido: o traço em volta do desenho"""
    o.data.materials.append(mt); m = o.modifiers.new('traco', 'SOLIDIFY'); m.thickness = esp; m.offset = 1; m.use_flip_normals = True; m.use_rim = False; m.material_offset = len(o.data.materials)-1; return o
def spline(P, n):
    P = [V(p) for p in P]; Q = [P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; r = []
    for i in range(n+1):
        u = i/n*(len(P)-1); k = min(int(u), len(P)-2); t = u-k; a, b, c, d = Q[k:k+4]; r.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return r
class Tabua:
    """TUBO DE SEÇÃO QUASE QUADRADA que dobra: braço, perna, tronco. raios = [(largura, espessura), ...]. frente = para onde olha a face larga."""
    def __init__(s, nome, mat, mt, seg=26, lados=28, quina=4.2, esp=.007, pai=None):
        s.S, s.L, s.q = seg, lados, quina; n = (seg+1)*lados+2; f = [(i*lados+j, (i+1)*lados+j, (i+1)*lados+(j+1) % lados, i*lados+(j+1) % lados) for i in range(seg) for j in range(lados)]
        f += [(n-2, j, (j+1) % lados) for j in range(lados)]+[(n-1, seg*lados+(j+1) % lados, seg*lados+j) for j in range(lados)]
        uv = [(j/lados, i/seg) for i in range(seg+1) for j in range(lados)]+[(.5, 0), (.5, 1)]; s.o = malha(nome, [(0, 0, 0)]*n, f, mat, uv, pai=pai); mt and tracar(s.o, mt, esp)
        t = (np.arange(lados)+.5)/lados*2*np.pi; e = 2/quina; s.vg = None; s.dob = set(); s.o['lados'], s.o['seg'], s.o['quina'] = lados, seg, quina
        if mt: s.vg = s.o.vertex_groups.new(name='traco'); s.vg.add(list(range(n)), 1., 'REPLACE'); s.o.modifiers['traco'].vertex_group = 'traco'
        s.cx = np.sign(np.cos(t))*np.abs(np.cos(t))**e; s.cy = np.sign(np.sin(t))*np.abs(np.sin(t))**e
    def mover(s, P, raios, frente=(0, -1, 0), ponta=.5, eixo=None):
        # eixo = direção da dobra (cotovelo, joelho). Com ele a peça não vira do avesso quando aponta para 'frente'
        c = spline(P, s.S); vs = []; dob = []; fr = V(frente)
        for i, p in enumerate(c):
            t = (c[min(i+1, s.S)]-c[max(i-1, 0)]).normalized(); b = t.cross(fr) if eixo is None else eixo-t*eixo.dot(t); b = b.normalized() if b.length > 1e-4 else V((1, 0, 0)); a = b.cross(t).normalized()
            u = i/s.S*(len(raios)-1); k = min(int(u), len(raios)-2); w = suave(u-k); rx, ry = [mix(raios[k][z], raios[k+1][z], w) for z in (0, 1)]; d = min(i, s.S-i)/max(2., s.S/11); e = mix(ponta, 1, math.sqrt(1-(1-min(1, d))**2)); O = np.outer(s.cx*rx*e, b)+np.outer(s.cy*ry*e, a)
            if 0 < i < s.S: # por dentro da dobra a peça não se atravessa: vira um vinco limpo
                q = (c[i+1]-p).normalized()-(p-c[i-1]).normalized(); ds = ((c[i+1]-p).length+(p-c[i-1]).length)/2; q = np.array(q)/max(ds, 1e-6); kq = np.linalg.norm(q)
                if kq > 2: n = q/kq; al = O@n; mx = .72/kq; O -= np.outer(np.maximum(0, al-mx), n); dob += (np.nonzero(al > mx*.45)[0]+i*s.L).tolist()
            vs += (O+np.array(p)).tolist()
        vs += [c[0], c[-1]]; dob = set(dob)
        if s.vg and dob != s.dob: # sem traço dentro da dobra
            s.vg.add(list(s.dob-dob), 1., 'REPLACE'); s.vg.add(list(dob-s.dob), 0., 'REPLACE'); s.dob = dob
        s.o.data.vertices.foreach_set('co', np.array(vs, dtype=np.float32).ravel()); s.o.data.update(); return s
def dobra(a, j, c, r=.085, n=7):
    """caminho a-j-c com a quina arredondada: cotovelo e joelho redondos"""
    r1 = min(r, (j-a).length*.45); r2 = min(r, (c-j).length*.45); p = j+(a-j).normalized()*r1; q = j+(c-j).normalized()*r2; arco = [p*(1-t)**2+j*2*t*(1-t)+q*t*t for t in [i/(n-1) for i in range(n)]]; return [a, a.lerp(p, .33), a.lerp(p, .67)]+arco+[q.lerp(c, .33), q.lerp(c, .67), c]
def junta(a, c, l1, l2, polo):
    d = c-a; D = min(d.length, (l1+l2)*.9995); d.normalize(); c = a+d*D; x = (l1*l1-l2*l2+D*D)/(2*D); h = math.sqrt(max(0, l1*l1-x*x)); p = V(polo); p = (p-d*p.dot(d)).normalized(); return a+d*x+p*h, c
def esferas(L, voxel=.016, liso=4, nome='massa', mat=None):
    """junta bolas numa massa só, com ondas na silhueta (cabelo)"""
    import bmesh; bm = bmesh.new()
    for p, r in L: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r, matrix=Matrix.Translation(p))
    m = bpy.data.meshes.new(nome); bm.to_mesh(m); o = bpy.data.objects.new(nome, m); bpy.context.scene.collection.objects.link(o); x = o.modifiers.new('r', 'REMESH'); x.mode = 'VOXEL'; x.voxel_size = voxel; y = o.modifiers.new('s', 'SMOOTH'); y.iterations = liso
    dg = bpy.context.evaluated_depsgraph_get(); n = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = n; n.polygons.foreach_set('use_smooth', [True]*len(n.polygons)); n.materials.clear(); mat and n.materials.append(mat); return o
