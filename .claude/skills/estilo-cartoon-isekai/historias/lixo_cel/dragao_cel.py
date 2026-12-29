"""DRAGÃO em desenho: três tons chapados por peça, escama riscada só na sombra, barriga clara em placas, contorno escuro grosso. Esqueleto e movimento: dragao.py (modelo "European Dragon", de Nonexistent 101, CC BY 4.0)."""
from mata import *; import dragao as DR; OS = DR.OS
LUZD = V((-.62, -.52, .80)).normalized()   # de onde a luz vem: igual à da mata e à dos bonecos
class Dragao(DR.Dragao):
    def _tinta(s):
        m = super()._tinta(); m.name = 'drag_tinta_cel'; e = next(n for n in m.node_tree.nodes if n.type == 'EMISSION'); e.inputs[0].default_value = srgb('#241026'); return m
    def _mat(s, m):
        im = next(n.image for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and any(l.to_socket.name == 'Base Color' for l in n.outputs[0].links)); k = No('dragc_'+m.name); t = k.t.nodes.new('ShaderNodeTexImage'); t.image = im; k.t.links.new(k.n('ShaderNodeTexCoord').outputs['UV'], t.inputs[0])
        if m.name == 'Material.001': # olho âmbar aceso, como o dos bichos da referência
            e = k.n('ShaderNodeEmission', {0: srgb('#ffd23c'), 1: 1.25}); x = k.n('ShaderNodeMixShader', {0: 0., 1: e.outputs[0], 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}); s.val.setdefault('olho', []).append((e.inputs[1], x.inputs[0])); return k.fim(x.outputs[0])
        nor = k.n('ShaderNodeNewGeometry').outputs['Normal']; l = k.n('ShaderNodeVectorMath', {0: nor, 1: tuple(LUZD)}, operation='DOT_PRODUCT').outputs['Value']; am = k.n('ShaderNodeRGB', label='ambiente'); am.outputs[0].default_value = (1, 1, 1, 1); s.val.setdefault('luz', []).append(am.outputs[0])
        fg = k.n('ShaderNodeValue', label='fogo'); fg.outputs[0].default_value = 0.; s.val.setdefault('fogo', []).append(fg.outputs[0])
        def tons(claro, meio, escuro, l=l): return k.rampa(k.conta('ADD', k.conta('MULTIPLY', l, .5), .5), [(0., srgb(escuro)), (.50, srgb(meio)), (.735, srgb(claro))], 'CONSTANT')
        def fecha(c):
            c = k.mistura(1., c, am.outputs[0], 'MULTIPLY'); q = k.n('ShaderNodeVectorMath', {0: nor, 1: tuple(V((.35, -.9, -.05)).normalized())}, operation='DOT_PRODUCT').outputs['Value']; c = k.mistura(k.conta('MULTIPLY', fg.outputs[0], k.conta('GREATER_THAN', q, .38)), c, k.mistura(1., c, (3.0, 1.55, .75, 1), 'MULTIPLY')); return k.n('ShaderNodeEmission', {0: c}).outputs[0]
        if m.name != 'Low_Poly_Bake': return k.fim(s._some(k, fecha(tons('#f4e6c4', '#d6b98c', '#8e6a6a'))))   # chifre, dente e garra
        sep = k.n('ShaderNodeSeparateColor', {0: t.outputs[0]}).outputs; y = k.n('ShaderNodeRGBToBW', {0: t.outputs[0]}).outputs[0]; ve = k.conta('GREATER_THAN', k.conta('SUBTRACT', sep[1], sep[0]), .009)
        g_ = k.n('ShaderNodeTexCoord').outputs['Generated']; gx = k.n('ShaderNodeVectorMath', {0: g_, 1: (24., 60., 36.)}, operation='MULTIPLY').outputs[0]; bo = k.n('ShaderNodeTexVoronoi', {'Vector': gx, 'Scale': 1.}, feature='DISTANCE_TO_EDGE').outputs[0]; cel = k.n('ShaderNodeSeparateColor', {0: k.n('ShaderNodeTexVoronoi', {'Vector': gx, 'Scale': 1.}).outputs[1]}).outputs[0]
        pele = tons('#b8324a', '#842448', '#47183e'); asa = k.conta('GREATER_THAN', k.n('ShaderNodeAttribute', attribute_name='membrana').outputs['Fac'], .5); pele = k.mistura(k.conta('MULTIPLY', k.conta('GREATER_THAN', y, .060), k.conta('SUBTRACT', 1., asa)), pele, tons('#d4543e', '#a03444', '#5a1e42')); pele = k.mistura(k.conta('LESS_THAN', y, .005), pele, tons('#6e2044', '#501a40', '#301034')); pele = k.mistura(asa, pele, tons('#d8603c', '#a83a44', '#621f44'))
        risco = k.conta('MULTIPLY', k.conta('LESS_THAN', bo, .042), k.conta('MULTIPLY', k.conta('GREATER_THAN', cel, .60), k.conta('SUBTRACT', 1., k.conta('MAXIMUM', ve, asa)))); pele = k.mistura(k.conta('MULTIPLY', risco, .70), pele, srgb('#34102c')); brilha = k.conta('MULTIPLY', k.conta('LESS_THAN', cel, .12), k.conta('MULTIPLY', k.conta('GREATER_THAN', bo, .16), k.conta('SUBTRACT', 1., asa))); pele = k.mistura(k.conta('MULTIPLY', brilha, .28), pele, srgb('#ff8a72'))
        ouro = tons('#f0c078', '#cc8a56', '#7e4450'); fx = k.conta('LESS_THAN', k.conta('PINGPONG', k.conta('MULTIPLY', k.n('ShaderNodeSeparateXYZ', {0: g_}).outputs[1], 1.), .009), .0016); ouro = k.mistura(k.conta('MULTIPLY', fx, .55), ouro, srgb('#5e2a38'))
        c = k.mistura(k.conta('MULTIPLY', ve, k.conta('SUBTRACT', 1., asa)), pele, ouro); viva = k.n('ShaderNodeValue', label='viva'); viva.outputs[0].default_value = 0.; s.val['viva'] = viva.outputs[0]; lv = k.conta('MULTIPLY', k.conta('LESS_THAN', bo, .10), k.conta('MULTIPLY', k.conta('GREATER_THAN', k.n('ShaderNodeTexNoise', {'Vector': gx, 'Scale': .22, 'Detail': 1.}).outputs[0], .55), viva.outputs[0])); c = k.mistura(k.conta('MINIMUM', lv, 1.), c, srgb('#ffb340')); return k.fim(s._some(k, fecha(c)))
    def _marca_asa(s):
        super()._marca_asa()
        for o in s.m: # pele esticada da asa: presa nas dobras, longe do corpo
            g = {v.index for v in o.vertex_groups if 'Wing' in v.name and 'Base' not in v.name}
            if g and 'membrana' not in o.data.attributes: a = o.data.attributes.new('membrana', 'FLOAT', 'POINT'); a.data.foreach_set('value', [min(1., sum(q.weight for q in v.groups if q.group in g)*1.25) for v in o.data.vertices])
        for o in s.m:
            for m in o.modifiers:
                if m.name == 'tinta': m.thickness = .011
    def pose(s, *a, **q):
        super().pose(*a, **q)
        for luz_, nada in s.val['olho']: luz_.default_value = 1.25*(q.get('olhos', 1.))
        return s
    def luz(s, cor='#e6def0', fogo=0.):
        for v in s.val['luz']: v.default_value = srgb(cor)
        for v in s.val['fogo']: v.default_value = fogo
