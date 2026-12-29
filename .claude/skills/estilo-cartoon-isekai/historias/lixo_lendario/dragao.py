"""DRAGÃO DA MASMORRA. Modelo, esqueleto e 5 movimentos: "European Dragon", de Nonexistent 101 (Sketchfab, CC BY 4.0). Daqui: cor nova, contorno, olhos acesos, mandíbula, dissolver em brasa.
d = Dragao(); d.pose(pos, giro, acao='Idle Stand', quadro=40, mist=(outra ação, quadro, peso 0..1), asas=('Fly', 30) ou None, osso={'queixo': (.5, 0, 0)}, some=0..1, olhos=0..1)   ·   frente = -Y, rx positivo abaixa"""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, '..', '..', 'blender'))
from base import *; import floresta as fl, cenarios as ce
OS = dict(p0='DEF-neck_08', p1='DEF-neck.001_09', p2='DEF-neck.002_010', p3='DEF-neck.003_011', cab='DEF-neck.004_012', queixo='DEF-Bone_014', c0='DEF-Spine.003_05', c1='DEF-Spine.004_06', c2='DEF-Spine.005_07', bacia='DEF-Spine_02', asaE='DEF-Wing_Base.L_081', asaD='DEF-Wing_Base.R_097', dobE='DEF-Wing_Fold_1.L_082', dobD='DEF-Wing_Fold_1.R_098', braE='DEF-upper_arm.L_040', braD='DEF-upper_arm.R_061', antE='DEF-forearm.L_042', antD='DEF-forearm.R_063', r0='DEF-tail_0151', r3='DEF-tail.003_0154', r6='DEF-tail.006_0157')
ESCALA = (22., 58., 34.)   # escamas por comprimento do corpo em cada eixo
class Dragao:
    def __init__(s, esc=4.4):
        antes = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(AQ, '..', '..', 'assets', 'bichos', 'dragao.glb')); novos = [o for o in bpy.data.objects if o not in antes]; s.arm = next(o for o in novos if o.type == 'ARMATURE'); s.esc = esc
        for o in list(novos):
            if o.type == 'MESH' and o.name.startswith('Icosphere'): novos.remove(o); bpy.data.objects.remove(o)
        s.arm.animation_data and [setattr(t, 'mute', True) for t in s.arm.animation_data.nla_tracks]
        s.raiz = bpy.data.objects.new('dragao', None); bpy.context.scene.collection.objects.link(s.raiz); [setattr(o, 'parent', s.raiz) for o in novos if o.parent is None]; s.m = [o for o in novos if o.type == 'MESH']; s.val = {}
        for o in s.m:
            for i, m in enumerate(o.data.materials): o.data.materials[i] = s._mat(m)
            if len(o.data.vertices) > 5000: o.data.materials.append(s._tinta()); k = o.modifiers.new('tinta', 'SOLIDIFY'); k.thickness = .0026; k.offset = 1.; k.use_flip_normals = True; k.material_offset = 1; k.use_rim = False
        s.cache = {}
    def _some(s, k, sh): # k = No; mistura pele → brasa → nada. val['frente'] = Y do mundo por onde a luz já passou (99 = nada); val['gelo'] = 1 troca a brasa por luz azul
        v = k.n('ShaderNodeValue', label='some'); s.val.setdefault('some', []).append(v.outputs[0]); v.outputs[0].default_value = 0.
        n = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeNewGeometry').outputs['Position'], 'Scale': 2.6, 'Detail': 6., 'Roughness': .65}).outputs[0]; fr = k.n('ShaderNodeValue', label='frente'); fr.outputs[0].default_value = 99.; s.val.setdefault('frente', []).append(fr.outputs[0]); az = k.n('ShaderNodeValue', label='gelo'); az.outputs[0].default_value = 0.; s.val.setdefault('gelo', []).append(az.outputs[0]); av = k.n('ShaderNodeMapRange', {0: k.conta('SUBTRACT', k.n('ShaderNodeSeparateXYZ', {0: k.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[1], fr.outputs[0]), 1: 0., 2: 1.8, 3: 0., 4: 1.05}).outputs[0]; tot = k.conta('MAXIMUM', v.outputs[0], av); lim_ = tot; a = k.conta('SUBTRACT', k.n('ShaderNodeMapRange', {0: n, 1: .28, 2: .72}).outputs[0], lim_)
        be = k.n('ShaderNodeMapRange', {0: a, 1: .004, 2: .050, 3: 1., 4: 0.}).outputs[0]; be = k.conta('MULTIPLY', be, k.conta('GREATER_THAN', tot, .005)); g = k.n('ShaderNodeEmission', {0: k.mistura(az.outputs[0], k.rampa(a, [(.0, srgb('#ffb45a')), (.018, srgb('#ff6e1c')), (.05, srgb('#b81c10'))]), k.rampa(a, [(.0, srgb('#f4fcff')), (.018, srgb('#8adcff')), (.05, srgb('#2a86e0'))])), 1: 1.7}).outputs[0]
        sh = k.n('ShaderNodeMixShader', {0: be, 1: sh, 2: g}).outputs[0]; return k.n('ShaderNodeMixShader', {0: k.conta('MULTIPLY', k.conta('LESS_THAN', a, 0.), k.conta('GREATER_THAN', tot, .005)), 1: sh, 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}).outputs[0]
    def _tinta(s):
        k = No('drag_tinta'); g = k.n('ShaderNodeNewGeometry'); sh = k.n('ShaderNodeMixShader', {0: g.outputs['Backfacing'], 1: k.n('ShaderNodeEmission', {0: srgb('#1c0a18'), 1: 1.}).outputs[0], 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}).outputs[0]
        v = k.n('ShaderNodeValue', label='some'); s.val.setdefault('some', []).append(v.outputs[0]); fr = k.n('ShaderNodeValue', label='frente'); fr.outputs[0].default_value = 99.; s.val.setdefault('frente', []).append(fr.outputs[0]); return k.fim(k.n('ShaderNodeMixShader', {0: k.conta('GREATER_THAN', k.conta('MAXIMUM', v.outputs[0], k.conta('SUBTRACT', k.n('ShaderNodeSeparateXYZ', {0: k.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[1], fr.outputs[0])), .03), 1: sh, 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}).outputs[0])
    def _mat(s, m):
        im = next(n.image for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and any(l.to_socket.name == 'Base Color' for l in n.outputs[0].links)); no = 'drag_'+m.name; k = No(no); t = k.t.nodes.new('ShaderNodeTexImage'); t.image = im; k.t.links.new(k.n('ShaderNodeTexCoord').outputs['UV'], t.inputs[0])
        if m.name == 'Material.001': # olho: âmbar aceso com fenda
            e = k.n('ShaderNodeEmission', {0: srgb('#ffc832'), 1: 6.}); x = k.n('ShaderNodeMixShader', {0: 0., 1: e.outputs[0], 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}); s.val.setdefault('olho', []).append((e.inputs[1], x.inputs[0])); return k.fim(x.outputs[0])   # são dois materiais, um por olho
        sep = k.n('ShaderNodeSeparateColor', {0: t.outputs[0]}).outputs
        if m.name != 'Low_Poly_Bake': c = k.mistura(1., t.outputs[0], (1.7, 1.55, 1.25, 1), 'MULTIPLY'); return k.fim(s._some(k, k.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]))
        # couro de dragão: placas de escama com vão escuro, dorso quase preto, barriga cor de osso, asa que a luz atravessa
        y = k.n('ShaderNodeRGBToBW', {0: t.outputs[0]}).outputs[0]; ve = k.n('ShaderNodeMapRange', {0: k.conta('SUBTRACT', sep[1], sep[0]), 1: .002, 2: .016}).outputs[0]; g_ = k.n('ShaderNodeTexCoord').outputs['Generated']; gx = k.n('ShaderNodeVectorMath', {0: g_, 1: ESCALA}, operation='MULTIPLY').outputs[0]; tor = k.n('ShaderNodeVectorMath', {0: gx, 1: k.n('ShaderNodeVectorMath', {0: k.n('ShaderNodeTexNoise', {'Vector': gx, 'Scale': 1.1, 'Detail': 2.}).outputs[1], 3: .55}, operation='SCALE').outputs[0]}, operation='ADD').outputs[0]
        vo = k.n('ShaderNodeTexVoronoi', {'Vector': tor, 'Scale': 1.}, feature='F1'); d1, cel = vo.outputs[0], vo.outputs[1]; bo = k.n('ShaderNodeTexVoronoi', {'Vector': tor, 'Scale': 1.}, feature='DISTANCE_TO_EDGE').outputs[0]; pl = k.n('ShaderNodeMapRange', {0: bo, 1: 0., 2: .20}, interpolation_type='SMOOTHSTEP').outputs[0]; fi = k.n('ShaderNodeTexNoise', {'Vector': gx, 'Scale': 6., 'Detail': 4., 'Roughness': .7}).outputs[0]; cx = k.n('ShaderNodeSeparateColor', {0: cel}).outputs[0]
        pele = k.rampa(y, [(.002, srgb('#1a0a0c')), (.012, srgb('#4a1414')), (.040, srgb('#8e2a1a')), (.11, srgb('#c87a42'))]); pele = k.mistura(1., pele, k.rampa(cx, [(0., (.62, .60, .62)), (1., (1.35, 1.22, 1.10))]), 'MULTIPLY'); ouro = k.rampa(y, [(.004, srgb('#33180e')), (.022, srgb('#7a4420')), (.065, srgb('#b98848')), (.16, srgb('#e0cc9a'))]); c = k.mistura(ve, pele, ouro); c = k.mistura(k.conta('MULTIPLY', k.conta('SUBTRACT', 1., pl), k.conta('SUBTRACT', .85, k.conta('MULTIPLY', ve, .7))), c, k.mistura(1., c, (.16, .12, .13, 1), 'MULTIPLY'))
        h = k.conta('ADD', k.conta('MULTIPLY', pl, k.conta('SUBTRACT', 1., k.conta('MULTIPLY', ve, .75))), k.conta('MULTIPLY', fi, .28)); N = k.n('ShaderNodeBump', {'Height': h, 'Strength': 1., 'Distance': .030}).outputs[0]; ru = k.conta('ADD', .34, k.conta('MULTIPLY', fi, .30)); p_ = k.n('ShaderNodeBsdfPrincipled', {'Base Color': c, 'Roughness': ru, 'Normal': N, 'Specular IOR Level': .55, 'Coat Weight': .18, 'Coat Roughness': .22}).outputs[0]; d = k.n('ShaderNodeMixShader', {0: k.conta('MULTIPLY', ve, .30), 1: p_, 2: k.n('ShaderNodeBsdfTranslucent', {0: k.mistura(1., c, (1.6, .9, .6, 1), 'MULTIPLY')}).outputs[0]}).outputs[0]
        lava = k.conta('MULTIPLY', k.conta('MULTIPLY', k.conta('SUBTRACT', 1., k.n('ShaderNodeMapRange', {0: bo, 1: 0., 2: .062}).outputs[0]), k.conta('SUBTRACT', 1., k.conta('MULTIPLY', k.n('ShaderNodeAttribute', attribute_name='asa').outputs['Fac'], .90))), k.n('ShaderNodeMapRange', {0: k.n('ShaderNodeTexNoise', {'Vector': gx, 'Scale': .30, 'Detail': 2.}).outputs[0], 1: .49, 2: .62}).outputs[0]); em = k.n('ShaderNodeEmission', {0: k.rampa(lava, [(0., srgb('#a01c08')), (.6, srgb('#ff6a1c')), (1., srgb('#ffc45a'))]), 1: 0.}); viva = k.n('ShaderNodeValue', label='viva'); viva.outputs[0].default_value = .0; k.t.links.new(k.conta('MULTIPLY', lava, viva.outputs[0]), em.inputs[1]); s.val['viva'] = viva.outputs[0]; d = k.n('ShaderNodeAddShader', {0: d, 1: em.outputs[0]}).outputs[0]   # brasa entre as escamas: s.val['viva'] = 0 apagado, 3 furioso
        return k.fim(fl.com_nevoa(k, s._some(k, d)))
    def _le(s, acao, q): # matriz de cada osso no quadro pedido
        if (acao, q) not in s.cache:
            A = next(a for a in bpy.data.actions if acao in a.name); s.arm.animation_data_create(); s.arm.animation_data.action = A; s.arm.animation_data.action_slot = A.slots[0]; bpy.context.scene.frame_set(int(q), subframe=q % 1); bpy.context.view_layer.update(); s.cache[(acao, q)] = {b.name: b.matrix_basis.copy() for b in s.arm.pose.bones}; s.arm.animation_data.action = None
        return s.cache[(acao, q)]
    def _ossos(s):
        """esqueleto em conta pura: posar custa uma atualização só, e dá para procurar pose sem o Blender redesenhar o bicho"""
        bs = s.arm.data.bones; s.rest = {b.name: b.matrix_local.copy() for b in bs}; s.pai = {b.name: b.parent.name if b.parent else None for b in bs}; s.rel = {b.name: b.parent.matrix_local.inverted()@b.matrix_local for b in bs if b.parent}; s.ordem = []
        def desce(b): s.ordem.append(b.name); [desce(c) for c in b.children]
        [desce(b) for b in bs if not b.parent]; s.sub = {b.name: [b.name]+[c.name for c in b.children_recursive] for b in bs}; s.raiz.location = (0, 0, 0); s.raiz.rotation_euler = (0, 0, 0); bpy.context.view_layer.update(); s.W0 = s.arm.matrix_world.copy(); s.R0 = s.W0.to_3x3().normalized()
    def fk(s, B, osso):
        if not hasattr(s, 'rest'): s._ossos(); s._marca_asa()
        M = {}
        for n in s.ordem: p = s.pai[n]; M[n] = (s.rest[n] if p is None else M[p]@s.rel[n])@B[n]
        for n, r in osso.items(): # gira no mundo, com o dragão de frente para -Y; quem vem depois na corrente vai junto
            n = OS.get(n, n); h = M[n].translation.copy(); X = Matrix.Translation(h)@(s.R0.inverted()@Euler(r).to_matrix()@s.R0).to_4x4()@Matrix.Translation(-h)
            for c in s.sub[n]: M[c] = X@M[c]
        return M
    def pose(s, pos=(0, 0, 0), giro=0., acao='Idle Stand', quadro=40, mist=None, asas=None, osso={}, some=0., olhos=1., esc=None, tomba=0., crava=None):
        q_ = lambda x: round(x*4)/4; B = dict(s._le(acao, q_(quadro))); mist and mist[2] > .001 and B.update({n: B[n].lerp(m, mist[2]) for n, m in s._le(mist[0], q_(mist[1])).items()})
        if asas: k_ = asas[2] if len(asas) > 2 else 1.; k_ > .001 and B.update({n: B[n].lerp(m, k_) for n, m in s._le(asas[0], q_(asas[1])).items() if 'Wing' in n or 'Shoulder' in n})   # terceiro valor = quanto a asa obedece
        e = esc or s.esc; s.raiz.scale = (e,)*3; M = s.fk(B, osso)
        if crava: crava(s, M, Matrix.Translation(V(pos))@Euler((0, tomba, giro)).to_matrix().to_4x4()@s.W0)   # pata que não sai do lugar
        for b in s.arm.pose.bones: p = s.pai[b.name]; b.matrix_basis = (s.rest[b.name] if p is None else M[p]@s.rel[b.name]).inverted()@M[b.name]
        up = bpy.context.view_layer.update
        s.raiz.location = pos; s.raiz.rotation_euler = (0, tomba, giro); [setattr(v, 'default_value', some) for v in s.val['some']]; 
        for luz_, nada in s.val['olho']: luz_.default_value = 7.*olhos; nada.default_value = 1. if olhos < .03 and some > .05 else 0.   # corpo virando brasa e olho apagado: o olho some junto, não fica boiando
        up(); return s
    def _marca_asa(s):
        """quanto cada vértice é asa (peso dos ossos da asa): a brasa corre só no corpo"""
        for o in s.m:
            g = {v.index: (1. if 'Wing' in v.name else .80 if 'neck.004' in v.name else 1.09) for v in o.vertex_groups if 'Wing' in v.name or 'neck.004' in v.name or 'DEF-Bone' in v.name}   # no focinho quase não há brasa: teia de lava na cara esconde olho e boca
            if g and 'asa' not in o.data.attributes: a = o.data.attributes.new('asa', 'FLOAT', 'POINT'); a.data.foreach_set('value', [min(1., sum(q.weight*g[q.group] for q in v.groups if q.group in g)) for v in o.data.vertices])
    def ponta(s, n, d=(0, 0, 0)): b = s.arm.pose.bones[OS.get(n, n)]; return s.arm.matrix_world@(b.matrix.translation)+Matrix.Rotation(s.raiz.rotation_euler.z, 3, 'Z')@(V(d)*s.esc/4.4)
    def boca(s, k=.16): # (ponto de onde sai o sopro, direção): no meio entre o céu da boca e o queixo, seguindo os ossos de verdade
        M = [s.arm.matrix_world@s.arm.pose.bones[OS[n]].matrix for n in ('cab', 'queixo')]; e = [(m.to_3x3()@V((0, 1, 0))).normalized() for m in M]; d = (e[0]+e[1]).normalized(); return M[1].translation+d*k*s.esc/4.4, d
    def mostra(s, sim): [setattr(o, 'hide_render', not sim) for o in s.m]
if __name__ == '__main__':
    import doca9 as d9, masmorra as ms, time; t = time.time(); limpar(); W = int(sys.argv[2]); o = d9.camera(W, 8); ms.monta(); ms.luz('fogo'); d = Dragao(); P = [dict(asas=('Fly', 20), osso=dict(p0=(-.25, 0, 0), p2=(-.2, 0, 0), cab=(-.1, 0, 0), queixo=(.62, 0, 0))), dict(acao='Idle Sit', quadro=20), dict(acao='Run', quadro=6, osso=dict(queixo=(.6, 0, 0)), some=.45)]
    for i, p in enumerate(P):
        d.pose(pos=(0, 8, 0), giro=.25, **p); d9.mira(o, (1.2, -2.2, 1.3), (0, 8, 2.6), 22); print(i, 'cabeça', [round(x, 2) for x in d.ponta('cab')], round(time.time()-t, 1), flush=True); bpy.context.scene.render.filepath = f'{sys.argv[1]}_{i}.png'; bpy.ops.render.render(write_still=True)
