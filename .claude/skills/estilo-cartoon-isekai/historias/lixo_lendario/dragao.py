"""DRAGÃO DA MASMORRA. Modelo, esqueleto e 5 movimentos: "European Dragon", de Nonexistent 101 (Sketchfab, CC BY 4.0). Daqui: cor nova, contorno, olhos acesos, mandíbula, dissolver em brasa.
d = Dragao(); d.pose(pos, giro, acao='Idle Stand', quadro=40, mist=(outra ação, quadro, peso 0..1), asas=('Fly', 30) ou None, osso={'queixo': (.5, 0, 0)}, some=0..1, olhos=0..1)   ·   frente = -Y, rx positivo abaixa"""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, '..', '..', 'blender'))
from base import *; import floresta as fl, cenarios as ce
OS = dict(p0='DEF-neck_08', p1='DEF-neck.001_09', p2='DEF-neck.002_010', p3='DEF-neck.003_011', cab='DEF-neck.004_012', queixo='DEF-Bone_014', c0='DEF-Spine.003_05', c1='DEF-Spine.004_06', c2='DEF-Spine.005_07', bacia='DEF-Spine_02', asaE='DEF-Wing_Base.L_081', asaD='DEF-Wing_Base.R_097', dobE='DEF-Wing_Fold_1.L_082', dobD='DEF-Wing_Fold_1.R_098', braE='DEF-upper_arm.L_040', braD='DEF-upper_arm.R_061', antE='DEF-forearm.L_042', antD='DEF-forearm.R_063', r0='DEF-tail_0151', r3='DEF-tail.003_0154', r6='DEF-tail.006_0157')
class Dragao:
    def __init__(s, esc=4.4):
        antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(AQ, '..', '..', 'assets', 'bichos', 'dragao.glb')); novos = [o for o in bpy.data.objects if o not in antes]; s.arm = next(o for o in novos if o.type == 'ARMATURE'); s.esc = esc
        for o in list(novos):
            if o.type == 'MESH' and o.name.startswith('Icosphere'): novos.remove(o); bpy.data.objects.remove(o)
        s.arm.animation_data and [setattr(t, 'mute', True) for t in s.arm.animation_data.nla_tracks]
        s.raiz = bpy.data.objects.new('dragao', None); bpy.context.scene.collection.objects.link(s.raiz); [setattr(o, 'parent', s.raiz) for o in novos if o.parent is None]; s.m = [o for o in novos if o.type == 'MESH']; s.val = {}
        for o in s.m:
            for i, m in enumerate(o.data.materials): o.data.materials[i] = s._mat(m)
            if len(o.data.vertices) > 5000: o.data.materials.append(s._tinta()); k = o.modifiers.new('tinta', 'SOLIDIFY'); k.thickness = .0052; k.offset = 1.; k.use_flip_normals = True; k.material_offset = 1; k.use_rim = False
        s.cache = {}
    def _some(s, k, sh): # k = No; mistura pele → brasa → nada
        v = k.n('ShaderNodeValue', label='some'); s.val.setdefault('some', []).append(v.outputs[0]); v.outputs[0].default_value = 0.
        n = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeNewGeometry').outputs['Position'], 'Scale': 2.6, 'Detail': 6., 'Roughness': .65}).outputs[0]; lim_ = k.conta('SUBTRACT', k.conta('MULTIPLY', v.outputs[0], 1.0), .0); a = k.conta('SUBTRACT', k.n('ShaderNodeMapRange', {0: n, 1: .28, 2: .72}).outputs[0], lim_)
        be = k.n('ShaderNodeMapRange', {0: a, 1: .004, 2: .050, 3: 1., 4: 0.}).outputs[0]; be = k.conta('MULTIPLY', be, k.conta('GREATER_THAN', v.outputs[0], .005)); g = k.n('ShaderNodeEmission', {0: k.rampa(a, [(.0, srgb('#ffd880')), (.02, srgb('#ff8a28')), (.05, srgb('#d8281c'))]), 1: 2.6}).outputs[0]
        sh = k.n('ShaderNodeMixShader', {0: be, 1: sh, 2: g}).outputs[0]; return k.n('ShaderNodeMixShader', {0: k.conta('MULTIPLY', k.conta('LESS_THAN', a, 0.), k.conta('GREATER_THAN', v.outputs[0], .005)), 1: sh, 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}).outputs[0]
    def _tinta(s):
        k = No('drag_tinta'); g = k.n('ShaderNodeNewGeometry'); sh = k.n('ShaderNodeMixShader', {0: g.outputs['Backfacing'], 1: k.n('ShaderNodeEmission', {0: srgb('#1c0a18'), 1: 1.}).outputs[0], 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}).outputs[0]
        v = k.n('ShaderNodeValue', label='some'); s.val.setdefault('some', []).append(v.outputs[0]); return k.fim(k.n('ShaderNodeMixShader', {0: k.conta('GREATER_THAN', v.outputs[0], .03), 1: sh, 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}).outputs[0])
    def _mat(s, m):
        im = next(n.image for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and any(l.to_socket.name == 'Base Color' for l in n.outputs[0].links)); no = 'drag_'+m.name; k = No(no); t = k.t.nodes.new('ShaderNodeTexImage'); t.image = im; k.t.links.new(k.n('ShaderNodeTexCoord').outputs['UV'], t.inputs[0])
        if m.name == 'Material.001': # olho: âmbar aceso com fenda
            e = k.n('ShaderNodeEmission', {0: srgb('#ffc832'), 1: 6.}); x = k.n('ShaderNodeMixShader', {0: 0., 1: e.outputs[0], 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}); s.val.setdefault('olho', []).append((e.inputs[1], x.inputs[0])); return k.fim(x.outputs[0])   # são dois materiais, um por olho
        sep = k.n('ShaderNodeSeparateColor', {0: t.outputs[0]}).outputs
        if m.name != 'Low_Poly_Bake': c = k.mistura(1., t.outputs[0], (1.7, 1.55, 1.25, 1), 'MULTIPLY'); return k.fim(s._some(k, k.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]))
        y = k.n('ShaderNodeRGBToBW', {0: t.outputs[0]}).outputs[0]; pele = k.rampa(y, [(.002, srgb('#5a1226')), (.012, srgb('#b02a32')), (.040, srgb('#ee5a34')), (.11, srgb('#ffc060'))]); ouro = k.rampa(y, [(.004, srgb('#7a2e20')), (.022, srgb('#d87a30')), (.065, srgb('#ffc850')), (.16, srgb('#fff2b8'))]); ve = k.n('ShaderNodeMapRange', {0: k.conta('SUBTRACT', sep[1], sep[0]), 1: .002, 2: .016}).outputs[0]; c = k.mistura(ve, pele, ouro)   # o que era verde (chifre e asa) vira ouro e brasa
        ao = k.n('ShaderNodeAmbientOcclusion', {'Distance': .5}, samples=2).outputs[1]; c = k.mistura(1., c, k.rampa(ao, [(.2, (.34, .22, .40)), (.8, (1, 1, 1))]), 'MULTIPLY'); d = k.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]; d = k.n('ShaderNodeMixShader', {0: k.conta('MULTIPLY', ve, .35), 1: d, 2: k.n('ShaderNodeBsdfTranslucent', {0: c}).outputs[0]}).outputs[0]
        f = k.n('ShaderNodeLayerWeight', {0: .30}).outputs[1]; d = k.n('ShaderNodeMixShader', {0: k.conta('MULTIPLY', f, .22), 1: d, 2: k.n('ShaderNodeBsdfGlossy', {0: (1, .85, .7, 1), 'Roughness': .35}).outputs[0]}).outputs[0]; em = k.n('ShaderNodeEmission', {0: k.mistura(1., c, (.62, .55, .95, 1), 'MULTIPLY'), 1: .34}); s.val['viva'] = em.inputs[1]; d = k.n('ShaderNodeAddShader', {0: d, 1: em.outputs[0]}).outputs[0]
        return k.fim(fl.com_nevoa(k, s._some(k, d)))
    def _le(s, acao, q): # matriz de cada osso no quadro pedido
        if (acao, q) not in s.cache:
            A = next(a for a in bpy.data.actions if acao in a.name); s.arm.animation_data_create(); s.arm.animation_data.action = A; s.arm.animation_data.action_slot = A.slots[0]; bpy.context.scene.frame_set(int(q), subframe=q % 1); bpy.context.view_layer.update(); s.cache[(acao, q)] = {b.name: b.matrix_basis.copy() for b in s.arm.pose.bones}; s.arm.animation_data.action = None
        return s.cache[(acao, q)]
    def pose(s, pos=(0, 0, 0), giro=0., acao='Idle Stand', quadro=40, mist=None, asas=None, osso={}, some=0., olhos=1., esc=None, tomba=0.):
        q_ = lambda x: round(x*4)/4; B = dict(s._le(acao, q_(quadro))); mist and mist[2] > .001 and B.update({n: B[n].lerp(m, mist[2]) for n, m in s._le(mist[0], q_(mist[1])).items()})
        if asas: k_ = asas[2] if len(asas) > 2 else 1.; k_ > .001 and B.update({n: B[n].lerp(m, k_) for n, m in s._le(asas[0], q_(asas[1])).items() if 'Wing' in n or 'Shoulder' in n})   # terceiro valor = quanto a asa obedece
        for b in s.arm.pose.bones: b.matrix_basis = B[b.name]
        e = esc or s.esc; s.raiz.scale = (e,)*3; s.raiz.location = (0, 0, 0); s.raiz.rotation_euler = (0, 0, 0); up = bpy.context.view_layer.update; up(); W = s.arm.matrix_world; R0 = W.to_3x3().normalized()
        for n, r in osso.items(): # gira no mundo, com o dragão de frente para -Y
            b = s.arm.pose.bones[OS.get(n, n)]; M = b.matrix.copy(); h = M.translation.copy(); Ra = R0.inverted()@Euler(r).to_matrix()@R0; b.matrix = Matrix.Translation(h)@Ra.to_4x4()@Matrix.Translation(-h)@M; up()
        s.raiz.location = pos; s.raiz.rotation_euler = (0, tomba, giro); [setattr(v, 'default_value', some) for v in s.val['some']]; 
        for luz_, nada in s.val['olho']: luz_.default_value = 7.*olhos; nada.default_value = 1. if olhos < .03 and some > .05 else 0.   # corpo virando brasa e olho apagado: o olho some junto, não fica boiando
        up(); return s
    def ponta(s, n, d=(0, 0, 0)): b = s.arm.pose.bones[OS.get(n, n)]; return s.arm.matrix_world@(b.matrix.translation)+Matrix.Rotation(s.raiz.rotation_euler.z, 3, 'Z')@(V(d)*s.esc/4.4)
    def mostra(s, sim): [setattr(o, 'hide_render', not sim) for o in s.m]
if __name__ == '__main__':
    import doca9 as d9, masmorra as ms, time; t = time.time(); limpar(); W = int(sys.argv[2]); o = d9.camera(W, 8); ms.monta(); ms.luz('fogo'); d = Dragao(); P = [dict(asas=('Fly', 20), osso=dict(p0=(-.25, 0, 0), p2=(-.2, 0, 0), cab=(-.1, 0, 0), queixo=(.62, 0, 0))), dict(acao='Idle Sit', quadro=20), dict(acao='Run', quadro=6, osso=dict(queixo=(.6, 0, 0)), some=.45)]
    for i, p in enumerate(P):
        d.pose(pos=(0, 8, 0), giro=.25, **p); d9.mira(o, (1.2, -2.2, 1.3), (0, 8, 2.6), 22); print(i, 'cabeça', [round(x, 2) for x in d.ponta('cab')], round(time.time()-t, 1), flush=True); bpy.context.scene.render.filepath = f'{sys.argv[1]}_{i}.png'; bpy.ops.render.render(write_still=True)
