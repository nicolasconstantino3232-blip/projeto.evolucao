"""OLHO DE DRAGÃO PARA CLOSE: globo com íris âmbar e pupila em fenda, pálpebra de cima e de baixo que correm sobre o globo, dobra e escamas miúdas em volta. Vai preso no osso da cabeça."""
from pecas_cel import *; from mathutils import Euler; PI = math.pi
R_ = .150; ESC_ = (1.42, .80, 1.0)   # largo, pouco saltado
def _globo():
    s = No('olho_globo'); X = s.n('ShaderNodeSeparateXYZ', {0: s.n('ShaderNodeTexCoord').outputs['Object']}).outputs; vx, vz, pu = [s.n('ShaderNodeValue') for _ in range(3)]; vx.name, vz.name, pu.name = 'olha_x', 'olha_z', 'pupila'; pu.outputs[0].default_value = 1.; vx.outputs[0].default_value = vz.outputs[0].default_value = 0.
    x = s.conta('DIVIDE', s.conta('SUBTRACT', X[0], vx.outputs[0]), R_); z = s.conta('DIVIDE', s.conta('SUBTRACT', X[2], vz.outputs[0]), R_); r = s.conta('SQRT', s.conta('ADD', s.conta('MULTIPLY', x, x), s.conta('MULTIPLY', z, z)))
    raio = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeCombineXYZ', {0: s.conta('MULTIPLY', s.conta('ARCTAN2', z, x), 3.2), 1: s.conta('MULTIPLY', r, .8)}).outputs[0], 'Scale': 4.2, 'Detail': 2.}).outputs[0]
    c = s.rampa(s.conta('ADD', r, s.conta('MULTIPLY', s.conta('SUBTRACT', raio, .5), .34)), [(0., srgb('#fff0a0')), (.30, srgb('#ffd84a')), (.31, srgb('#ffb62c')), (.52, srgb('#ff9a1e')), (.53, srgb('#e0641a')), (.70, srgb('#c24418')), (.71, srgb('#4a1424')), (.80, srgb('#4a1424'))]); c = s.mistura(s.conta('GREATER_THAN', r, .80), c, srgb('#f3d9a8'))
    f = s.conta('LESS_THAN', s.conta('ADD', s.conta('MULTIPLY', s.conta('DIVIDE', x, s.conta('MULTIPLY', pu.outputs[0], .135)), s.conta('DIVIDE', x, s.conta('MULTIPLY', pu.outputs[0], .135))), s.conta('MULTIPLY', s.conta('DIVIDE', z, .60), s.conta('DIVIDE', z, .60))), 1.); c = s.mistura(f, c, srgb('#1a0614'))
    so = s.n('ShaderNodeValue'); so.name = 'sombra'; so.outputs[0].default_value = .5; c = s.mistura(s.conta('GREATER_THAN', s.conta('DIVIDE', X[2], R_), so.outputs[0]), c, s.mistura(1., c, srgb('#a8608a'), 'MULTIPLY'))   # sombra da pálpebra em cima do olho
    for px, pz, q in ((-.26, .22, .125), (.20, -.26, .05)): dx, dz = s.conta('SUBTRACT', s.conta('DIVIDE', X[0], R_), px), s.conta('SUBTRACT', s.conta('DIVIDE', X[2], R_), pz); c = s.mistura(s.conta('LESS_THAN', s.conta('ADD', s.conta('MULTIPLY', dx, dx), s.conta('MULTIPLY', dz, dz)), q*q), c, (1, 1, 1, 1))
    return s.fim(s.n('ShaderNodeEmission', {0: c}).outputs[0])
def _palpebra(nome, cor, sombra, risco):
    s = No(nome); a = s.n('ShaderNodeAttribute', attribute_name='uvp').outputs['Vector']; X = s.n('ShaderNodeSeparateXYZ', {0: a}).outputs; g = s.n('ShaderNodeNewGeometry'); l = s.n('ShaderNodeVectorMath', {0: g.outputs['Normal'], 1: tuple(V((-.35, -.45, .82)).normalized())}, operation='DOT_PRODUCT').outputs['Value']; c = s.mistura(s.n('ShaderNodeMapRange', {0: l, 1: .30, 2: .33}).outputs[0], srgb(sombra), srgb(cor))
    vo = s.n('ShaderNodeTexVoronoi', {'Vector': s.n('ShaderNodeVectorMath', {0: a, 1: (7.5, 3.0, 0)}, operation='MULTIPLY').outputs[0], 'Randomness': .55}, feature='DISTANCE_TO_EDGE', voronoi_dimensions='2D').outputs[0]; c = s.mistura(s.conta('MULTIPLY', s.conta('LESS_THAN', vo, .050), s.conta('GREATER_THAN', X[1], .20)), c, srgb(risco))   # escama miúda, só longe da borda
    for d, w in ((.115, .012), (.185, .009)): c = s.mistura(s.conta('LESS_THAN', s.conta('ABSOLUTE', s.conta('SUBTRACT', X[1], s.conta('ADD', d, s.conta('MULTIPLY', s.conta('POWER', s.conta('SUBTRACT', X[0], .5), 2.), -.22)))), w), c, srgb(risco))   # as duas dobras
    c = s.mistura(s.conta('LESS_THAN', X[1], .038), c, srgb('#e0707a')); return s.fim(s.n('ShaderNodeEmission', {0: c}).outputs[0])
class OlhoCel:
    def __init__(s, D, centro, fora, tam=1.):
        """centro = ponto do olho no mundo com o dragão já posado; fora = para onde ele olha"""
        s.D = D; s.raiz = bpy.data.objects.new('olho_cel', None); bpy.context.scene.collection.objects.link(s.raiz); y = V(fora).normalized(); x = y.cross(V((0, 0, 1))).normalized(); z = x.cross(y); W = Matrix.Translation(V(centro))@Matrix((x, y, z)).transposed().to_4x4()@Matrix.Diagonal((*(V(ESC_)*tam), 1)); s.L = s._cab().inverted()@W
        N, K = 40, 24; ps = [(R_*math.cos(a), R_*math.sin(a)*math.cos(b), R_*math.sin(a)*math.sin(b)) for a in np.linspace(.02, PI-.02, N) for b in np.linspace(-PI*.62, PI*.62, K)]; fs = [(i*K+j, (i+1)*K+j, (i+1)*K+j+1, i*K+j+1) for i in range(N-1) for j in range(K-1)]; s.g = malha('olho_globo', ps, fs, _globo(), pai=s.raiz); s.no = bpy.data.materials['olho_globo'].node_tree.nodes; s.N, s.K = N, K; s.p = []
        for nome, sinal, m in (('pal_cima', 1, _palpebra('pal_cima', '#84204a', '#551646', '#d0385c')), ('pal_baixo', -1, _palpebra('pal_baixo', '#741c44', '#4a1440', '#36102e'))):
            o = malha(nome, ps, fs, m, pai=s.raiz); u = o.data.attributes.new('uvp', 'FLOAT_VECTOR', 'POINT'); u.data.foreach_set('vector', np.array([(i/(N-1), j/(K-1), 0) for i in range(N) for j in range(K)], np.float32).ravel()); tracar(o, TR(), .0052); s.p.append((o, sinal))
        s.abre(0.)
    def _cab(s): return s.D.arm.matrix_world@s.D.arm.pose.bones[dragao_cel.OS['cab']].matrix
    def abre(s, a, x=0., z=0., pupila=1., aperta=0.):
        """a 0..1 = quanto abriu; aperta = força da pálpebra fechada (enruga); x, z = para onde a pupila foi"""
        s.raiz.matrix_world = s._cab()@s.L; t = np.linspace(.02, PI-.02, s.N); arco = np.sin(t)**.7; ec, eb = (-9+a*60-aperta*3), (-9-a*36+aperta*3)
        for o, si in s.p:
            e = np.radians((ec if si > 0 else eb)*arco+(-9)*(1-arco)); fim = np.radians(118.*si); j = np.linspace(0, 1, s.K); b = e[:, None]+(fim-e[:, None])*j[None]; gor = R_*(1.055+.055*np.exp(-((j-.05)/.07)**2)+.05*np.sin(np.clip(j*2.2, 0, 1)*PI))[None]; T = t[:, None]*np.ones_like(b); v = np.stack([gor*np.cos(T), gor*np.sin(T)*np.cos(b), gor*np.sin(T)*np.sin(b)], -1); si < 0 and v.__setitem__((..., slice(None)), v)
            o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); o.data.update()
        D_ = dict(olha_x=x*R_, olha_z=z*R_, pupila=pupila, sombra=math.sin(math.radians(ec))-.16)
        for k, v in D_.items(): s.no[k].outputs[0].default_value = v
import dragao_cel
