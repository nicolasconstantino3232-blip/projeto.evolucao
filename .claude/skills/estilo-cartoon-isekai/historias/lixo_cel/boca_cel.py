"""BOCA DO DRAGÃO POR DENTRO, em desenho: mesma forma de lixo_lendario/boca_dragao.py, com tinta chapada de três tons, ruga riscada e contorno. Escovao = escova de dente do tamanho de um remo."""
from pecas_cel import *; import boca_dragao as bd, bmesh
def _pinta(nome, cor, sombra, fundo, luz, luzd=(-.35, .80, .50), corte=(.05, .50), risco=None, esc=7., perto=(1.6, 4.4), brilho=None):
    """três tons pela direção da luz que entra pela boca; quanto mais para dentro da garganta, mais escuro. risco = cor da ruga desenhada"""
    s = No(nome); g = s.n('ShaderNodeNewGeometry'); d = tuple(V(luzd).normalized()); l = s.n('ShaderNodeVectorMath', {0: g.outputs['Normal'], 1: d}, operation='DOT_PRODUCT').outputs['Value']; po = g.outputs['Position']; no = s.n('ShaderNodeTexNoise', {'Vector': po, 'Scale': 3.4, 'Detail': 2.}).outputs[0]; l = s.conta('ADD', l, s.conta('MULTIPLY', s.conta('SUBTRACT', no, .5), .55))
    st = lambda a: s.n('ShaderNodeMapRange', {0: l, 1: a-.012, 2: a+.012}).outputs[0]; c = s.mistura(st(corte[0]), srgb(sombra), srgb(cor)); c = s.mistura(st(corte[1]), c, srgb(luz))
    if risco: n = s.n('ShaderNodeTexNoise', {'Vector': po, 'Scale': esc, 'Detail': 1.5, 'Distortion': 1.1}).outputs[0]; n2 = s.n('ShaderNodeTexNoise', {'Vector': po, 'Scale': esc*.4, 'Detail': 1.}).outputs[0]; r = s.conta('LESS_THAN', s.conta('ABSOLUTE', s.conta('SUBTRACT', n, .5)), s.n('ShaderNodeMapRange', {0: n2, 1: .42, 2: .62, 3: 0., 4: .012}).outputs[0]); c = s.mistura(r, c, srgb(risco))
    if brilho: c = s.mistura(s.conta('GREATER_THAN', s.conta('ADD', s.n('ShaderNodeVectorMath', {0: g.outputs['Normal'], 1: tuple(V((-.30, -.30, .92)).normalized())}, operation='DOT_PRODUCT').outputs['Value'], s.conta('MULTIPLY', s.conta('SUBTRACT', no, .5), .20)), brilho[1]), c, srgb(brilho[0]))
    y = s.n('ShaderNodeSeparateXYZ', {0: po}).outputs[1]; c = s.mistura(s.n('ShaderNodeMapRange', {0: y, 1: perto[0], 2: perto[1], 3: .86, 4: 0.}).outputs[0], c, srgb(fundo)); return s.fim(s.n('ShaderNodeEmission', {0: c}).outputs[0])
def tintas():
    if 'bd_ceu' in bpy.data.materials: return
    _pinta('bd_gengiva', '#c8485a', '#7e2348', '#2a0d24', '#ee7f7c', risco='#6a1c3c', esc=9., brilho=('#ffd2c4', .965)); _pinta('bd_ceu', '#8e2a4a', '#571a3c', '#1c0a1c', '#b8405a', risco='#451434', esc=6.); _pinta('bd_lingua', '#d85a6c', '#96305a', '#2e0e28', '#f48a88', risco='#8a2a52', esc=11., brilho=('#ffd8cc', .955))
    s = No('bd_dente'); a = s.n('ShaderNodeAttribute', attribute_name='alto').outputs['Fac']; g = s.n('ShaderNodeNewGeometry'); po = g.outputs['Position']; no = s.n('ShaderNodeTexNoise', {'Vector': po, 'Scale': 9., 'Detail': 2.}).outputs[0]; l = s.n('ShaderNodeVectorMath', {0: g.outputs['Normal'], 1: tuple(V((-.62, .62, .30)).normalized())}, operation='DOT_PRODUCT').outputs['Value']; li = s.n('ShaderNodeValue'); li.name = 'limpo'; li.outputs[0].default_value = 0.; lp = s.conta('MULTIPLY', s.n('ShaderNodeAttribute', attribute_name='escova').outputs['Fac'], li.outputs[0])
    an = s.conta('ADD', a, s.conta('MULTIPLY', s.conta('SUBTRACT', no, .5), .55)); suj = s.rampa(an, [(0., srgb('#a8722e')), (.17, srgb('#a8722e')), (.18, srgb('#d3a552')), (.40, srgb('#d3a552')), (.41, srgb('#f0dca6')), (1., srgb('#f0dca6'))]); limpo = s.rampa(an, [(0., srgb('#f6e6c0')), (.12, srgb('#f6e6c0')), (.13, srgb('#fffaf0')), (1., srgb('#fffaf0'))])
    fr = s.conta('GREATER_THAN', s.conta('ADD', lp, s.conta('MULTIPLY', s.conta('SUBTRACT', no, .5), .8)), s.conta('ADD', .50, s.conta('MULTIPLY', a, 0.))); c = s.mistura(fr, suj, limpo); c = s.mistura(s.n('ShaderNodeMapRange', {0: l, 1: -.02, 2: .02}).outputs[0], s.mistura(1., c, srgb('#a58cb8'), 'MULTIPLY'), c)
    es = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: po, 1: (1, 1, .07)}, operation='MULTIPLY').outputs[0], 'Scale': 52., 'Detail': 1.}).outputs[0]; c = s.mistura(s.conta('MULTIPLY', s.conta('LESS_THAN', s.conta('ABSOLUTE', s.conta('SUBTRACT', es, .5)), .006), s.conta('LESS_THAN', a, .7)), c, s.mistura(1., c, srgb('#c8a47c'), 'MULTIPLY'))   # risquinho no comprimento
    y = s.n('ShaderNodeSeparateXYZ', {0: po}).outputs[1]; c = s.mistura(s.n('ShaderNodeMapRange', {0: y, 1: 2.0, 2: 4.2, 3: .62, 4: 0.}).outputs[0], c, srgb('#3a1a3c')); s.fim(s.n('ShaderNodeEmission', {0: c}).outputs[0])
    s = No('bd_baba'); fa = s.n('ShaderNodeLayerWeight', {'Blend': .35}).outputs['Facing']; s.fim(s.n('ShaderNodeMixShader', {0: s.n('ShaderNodeMapRange', {0: fa, 1: .50, 2: .56, 3: .30, 4: .92}).outputs[0], 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: s.n('ShaderNodeEmission', {0: srgb('#e6f2ff')}).outputs[0]}).outputs[0])
class Boca(bd.Boca):
    def __init__(s, *a, **k):
        tintas(); super().__init__(*a, **k)
        for o in s.o:
            n = o.name.split('.')[0]
            if n in ('bd_ceu', 'bd_chao', 'bd_bochecha', 'bd_baba'): continue
            b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); tracar(o, TR(), .007 if n == 'bd_dente' else .009)
class Escovao:
    """cerdas na origem apontando para +x, cabo subindo em z até COMP. poe(base, ponta, lado): lado = para onde a cerda aponta"""
    COMP = .84
    def __init__(s):
        s.raiz = bpy.data.objects.new('escovao', None); bpy.context.scene.collection.objects.link(s.raiz); az, br, cl = tinta2('es_cabo', '#26b3b8', '#8a86c0'), tinta2('es_branco', '#f6f2ea', '#a9a0cc'), tinta2('es_cerda', '#7fd8e6', '#8a86c0'); C = s.COMP
        tubo_('es_cabo', [(-.070, 0, -.10), (-.074, 0, .06), (-.060, 0, .17), (-.022, 0, .28), (-.010, 0, .50), (-.004, 0, C-.03), (0, 0, C)], [.022, .028, .020, .014, .017, .021, .024, .014], az, 14, 26, .006, s.raiz, .75); tubo_('es_faixa', [(-.0095, 0, .60), (-.0065, 0, .72)], [.0215, .0225], br, 14, 3, .004, s.raiz, .80); vs, fs = [], []; g = np.random.default_rng(2); s.k = []
        for i in range(8):
            for j in range(4):
                z, y = -.085+i*.0235, (j-1.5)*.0135; b = len(vs); h = .058+.008*math.cos(i*1.9)+g.normal(0, .003); vs += [(x, y+a*r, z+c*r) for x, r in ((-.052, .0066), (-.052+h*.7, .0074), (-.052+h, .0082)) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; fs += [(b+k*4+q, b+k*4+(q+1) % 4, b+k*4+4+(q+1) % 4, b+k*4+4+q) for k in range(2) for q in range(4)]+[(b+8, b+9, b+10, b+11)]
        s.v0 = np.array(vs, float); s.cer = malha('es_cerda', vs, fs, br, liso=False, pai=s.raiz); s.cer.data.materials.append(cl); s.cer.data.polygons.foreach_set('material_index', [1 if (f//9)//4 in (2, 3, 6) else 0 for f in range(len(fs))]); tracar(s.cer, TR(), .0035)
    def poe(s, base, ponta, lado=(1, 0, 0), amassa=0., arrasta=0.):
        """amassa 0..1 = cerda encostada; arrasta = cerda dobrando contra o sentido do movimento"""
        z = (V(ponta)-V(base)).normalized(); x = V(lado); x = (x-z*x.dot(z)).normalized(); s.raiz.matrix_world = Matrix.Translation(V(base))@Matrix((x, z.cross(x), z)).transposed().to_4x4(); v = s.v0.copy(); k = np.clip((v[:, 0]+.052)/.06, 0, 1)**1.5; v[:, 0] -= k*.018*amassa; v[:, 2] += k*arrasta*.030; v[:, 1] *= 1+.25*k*amassa; s.cer.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); s.cer.data.update()
