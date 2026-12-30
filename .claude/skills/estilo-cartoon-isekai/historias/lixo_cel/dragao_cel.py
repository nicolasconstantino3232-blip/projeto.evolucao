"""DRAGÃO PINTADO: dorso vinho com escamas em fileira, flanco carmim que esquenta, barriga de placas cor de osso, patas que escurecem até a garra, asa em degradê com ossos e veias, chifre que clareia na ponta.
A pintura segue o mapa do corpo (pele_dragao.py): nada de mancha sorteada. Sombra de corte firme com borda de pincel, dobra escura pintada, luz fria de contorno do lado da sombra.
Esqueleto e movimento: dragao.py (modelo "European Dragon", de Nonexistent 101, CC BY 4.0)."""
from mata import *; import dragao as DR, pele_dragao as pd; OS = DR.OS
LUZD = V((-.62, -.52, .80)).normalized()   # de onde a luz vem: igual à da mata e à dos bonecos
def azulejo_escama(n=6, m=12, W=1536):
    """escamas de peixe que emendam nas bordas. R = risco, G = luz na beira de cima de cada uma, B = tom sorteado de cada escama"""
    if 'escamas_cel' in bpy.data.images: return bpy.data.images['escamas_cel']
    Q = 2; w = W*Q; g = np.random.default_rng(4); im = Image.new('RGB', (w, w), (0, 0, 128)); d = ImageDraw.Draw(im); cx, cy = w/n, w/m; tom = g.integers(60, 200, (m, n))
    for j in list(range(-2, m+2))[::-1]: # de baixo para cima: a de cima cobre a raiz da debaixo
        for i in range(-1, n+1):
            x0 = (i+.5*(j % 2))*cx; y0 = j*cy; t = int(tom[j % m, i % n]); P = []
            for k in range(41): u = k/40*2-1; P.append((x0+cx/2+u*cx*.52, y0+cy*2.02*(1-abs(u)**2.3)**.62))
            pol = [(x0+cx/2-cx*.52, y0-cy*.2)]+P+[(x0+cx/2+cx*.52, y0-cy*.2)]; d.polygon(pol, fill=(0, 0, t)); L = [(x*1., y-cy*.17) for x, y in P[7:34]]; d.line(L, fill=(0, 200, t), width=int(cy*.13), joint='curve'); d.line(P, fill=(255, 0, t), width=int(cy*.115), joint='curve')
    im = im.resize((W, W), Image.LANCZOS); return pil_img('escamas_cel', im)
class Dragao(DR.Dragao):
    def __init__(s, *a, **k):
        super().__init__(*a, **k); c = max(s.m, key=lambda o: len(o.data.vertices)); pd.marca(c, s.arm)
        for m in c.modifiers:
            if m.name == 'tinta': m.thickness = .012
        # peito, barriga e lado do corpo lisos: os calombos do modelo viravam risco quebrado no desenho
        pd.alisa(c)
    def _tinta(s):
        m = super()._tinta(); m.name = 'drag_tinta_cel'; e = next(n for n in m.node_tree.nodes if n.type == 'EMISSION'); e.inputs[0].default_value = srgb('#2a0f28'); return m
    def _mat(s, m):
        im = next(n.image for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and any(l.to_socket.name == 'Base Color' for l in n.outputs[0].links)); base = m.name.split('.0')[0] if m.name.startswith('Low') else m.name; k = No('dragc_'+m.name); C = k.conta; mul = lambda a, b: C('MULTIPLY', a, b); soma = lambda a, b: C('ADD', a, b); inv = lambda a: C('SUBTRACT', 1., a)
        at = lambda n: k.n('ShaderNodeAttribute', attribute_name=n).outputs['Fac']; passo = lambda v, a, b, x=0., y=1.: k.n('ShaderNodeMapRange', {0: v, 1: a, 2: b, 3: x, 4: y}, interpolation_type='SMOOTHSTEP').outputs[0]
        if base.startswith('Material.001') or base.startswith('Material.004'): # olho: âmbar aceso, borda laranja, fenda em pé
            g = k.n('ShaderNodeSeparateXYZ', {0: k.n('ShaderNodeTexCoord').outputs['Generated']}).outputs; fe = passo(C('ABSOLUTE', C('SUBTRACT', g[1], .5)), .05, .08, 1., 0.); q = k.n('ShaderNodeVectorMath', {0: k.n('ShaderNodeTexCoord').outputs['Generated'], 1: (.5, .5, .5)}, operation='SUBTRACT').outputs[0]; ra = passo(C('ABSOLUTE', C('SUBTRACT', g[1], .5)), .12, .42); c = k.mistura(ra, srgb('#ffe45c'), srgb('#ff8a1e')); c = k.mistura(fe, c, srgb('#2a0a18')); pv = k.n('ShaderNodeValue', label='palpebra'); pv.outputs[0].default_value = 0.; s.val.setdefault('palpebra', []).append(pv.outputs[0]); up_ = C('SUBTRACT', C('ADD', g[2], C('MULTIPLY', pv.outputs[0], 1.16)), 1.08); c = k.mistura(passo(up_, -.09, -.05), c, srgb('#2a0a18')); c = k.mistura(passo(up_, 0., .03), c, srgb('#8e2436')); e = k.n('ShaderNodeEmission', {0: c, 1: 1.}); x = k.n('ShaderNodeMixShader', {0: 0., 1: e.outputs[0], 2: k.n('ShaderNodeBsdfTransparent').outputs[0]}); s.val.setdefault('olho', []).append((e.inputs[1], x.inputs[0])); return k.fim(x.outputs[0])
        ge = k.n('ShaderNodeNewGeometry').outputs; nor = ge['Normal']; dirl = k.n('ShaderNodeCombineXYZ', dict(zip('XYZ', LUZD)), label='luz_dir'); s.val.setdefault('dir', []).append(dirl); l = k.n('ShaderNodeVectorMath', {0: nor, 1: dirl.outputs[0]}, operation='DOT_PRODUCT').outputs['Value']; l = soma(mul(l, .5), .5); ve = k.n('ShaderNodeTexCoord').outputs['Generated']
        am = k.n('ShaderNodeRGB', label='ambiente'); am.outputs[0].default_value = (1, 1, 1, 1); s.val.setdefault('luz', []).append(am.outputs[0]); fg = k.n('ShaderNodeValue', label='fogo'); fg.outputs[0].default_value = 0.; s.val.setdefault('fogo', []).append(fg.outputs[0]); fa = k.n('ShaderNodeLayerWeight', {'Blend': .5}).outputs['Facing']
        lt = soma(mul(C('ABSOLUTE', C('SUBTRACT', mul(l, 2.), 1.)), .30), .62); l0 = l
        def acaba(c, oco=1., sombra='#8a5f9e', corte=.52, rug=1., l=l0, frio=1.):
            """luz de desenho: sombra de borda firme com tremor de pincel, dobra escura, luz quente em cima, contorno frio na sombra"""
            br = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeVectorMath', {0: ve, 1: (16., 44., 28.)}, operation='MULTIPLY').outputs[0], 'Scale': 1., 'Detail': 4., 'Roughness': .6}).outputs[0]; v = soma(soma(l, mul(C('SUBTRACT', br, .5), .16*rug)), mul(C('SUBTRACT', oco, 1.), .30)); li = passo(v, corte-.012, corte+.012); meio = passo(v, corte-.17, corte-.15); esc = k.mistura(1., c, srgb(sombra), 'MULTIPLY'); mais = k.mistura(1., esc, srgb('#a48ac0'), 'MULTIPLY'); r = k.mistura(meio, mais, esc); r = k.mistura(li, r, c)
            r = k.mistura(mul(passo(v, .80, .97), .30), r, k.mistura(1., c, (1.42, 1.26, 1.10, 1), 'MULTIPLY')); r = k.mistura(mul(inv(oco), .75), r, k.mistura(1., r, srgb('#6a3a72'), 'MULTIPLY')); fr = k.n('ShaderNodeCombineXYZ', {'X': .78, 'Y': .10, 'Z': .30}, label='luz_fria'); s.val.setdefault('fria', []).append(fr); q = k.n('ShaderNodeVectorMath', {0: nor, 1: fr.outputs[0]}, operation='DOT_PRODUCT').outputs['Value']; r = k.mistura(mul(mul(passo(fa, .70, .75), passo(q, .34, .46)), mul(.48, frio)), r, srgb('#9c92f2'))
            r = k.mistura(1., r, am.outputs[0], 'MULTIPLY'); q = k.n('ShaderNodeVectorMath', {0: nor, 1: tuple(V((.35, -.9, -.05)).normalized())}, operation='DOT_PRODUCT').outputs['Value']; r = k.mistura(mul(fg.outputs[0], passo(q, .34, .40)), r, k.mistura(1., r, (3.0, 1.55, .75, 1), 'MULTIPLY')); return k.n('ShaderNodeEmission', {0: r}).outputs[0]
        if not base.startswith('Low_Poly_Bake'): return k.fim(s._some(k, acaba(k.mistura(0., srgb('#fff0d0'), srgb('#fff0d0')), 1., '#a07a8c', .46, .3)))   # dente
        t = k.t.nodes.new('ShaderNodeTexImage'); t.image = im; k.t.links.new(k.n('ShaderNodeTexCoord').outputs['UV'], t.inputs[0]); R_, G_, B_ = k.n('ShaderNodeSeparateColor', {0: t.outputs[0]}).outputs[:3]
        esp, volta, arco, tronco, pata, dedo, asa, borda, cab, lo, oco = (at(q) for q in ('esp', 'volta', 'arco', 'tronco', 'pata', 'dedo', 'asa', 'borda', 'cabeca', 'longe_olho', 'oco')); memb = passo(asa, .45, .55)
        vz = k.n('ShaderNodeRGBToBW', {0: t.outputs[0]}).outputs[0]; razao = lambda a, b: C('DIVIDE', C('SUBTRACT', a, b), C('MAXIMUM', a, .0005)); chifre = mul(mul(passo(razao(G_, B_), .02, .09), passo(vz, .030, .050)), inv(memb)); goela = mul(passo(razao(R_, mul(G_, 3.)), .15, .45), mul(passo(cab, .1, .3), inv(memb)))
        # corpo: do dorso ao flanco, da cabeça ao rabo, do ombro à garra
        c = k.rampa(volta, [(0., srgb('#7c1f48')), (.16, srgb('#a42848')), (.40, srgb('#c23447')), (.66, srgb('#d6503f')), (1., srgb('#e67f4c'))]); c = k.mistura(mul(passo(esp, 13.5, 2.), .62), c, srgb('#6a2260')); c = k.mistura(mul(passo(pata, .28, 1.), .85), c, srgb('#5c1c4a')); c = k.mistura(mul(cab, mul(passo(volta, .10, .55), .40)), c, srgb('#e2603f'))
        # escama no corpo todo: no tronco segue a espinha; na perna e na cabeça desce em fileiras, menores
        esc_ = lambda uv, box=False: (lambda te: (setattr(te, 'image', azulejo_escama()), setattr(te.image.colorspace_settings, 'name', 'Non-Color'), setattr(te, 'extension', 'REPEAT'), setattr(te, 'interpolation', 'Cubic'), box and (setattr(te, 'projection', 'BOX'), setattr(te, 'projection_blend', .22)), k.t.links.new(uv, te.inputs[0]), k.n('ShaderNodeSeparateColor', {0: te.outputs[0]}).outputs[:3])[-1])(k.t.nodes.new('ShaderNodeTexImage'))
        rest = lambda f: k.n('ShaderNodeVectorMath', {0: ve, 1: (11.64*f, 20.63*f, 11.18*f)}, operation='MULTIPLY').outputs[0]; ilha = soma(.62, mul(.38, passo(k.n('ShaderNodeTexNoise', {'Vector': ve, 'Scale': 7., 'Detail': 2.}).outputs[0], .40, .56))); tr_ = passo(tronco, .45, .80)
        o1 = mul(mul(tr_, passo(volta, .735, .70)), inv(chifre)); o3 = mul(mul(passo(cab, .3, .7), mul(inv(chifre), inv(goela))), mul(.8, passo(lo, .26, .46))); o2 = mul(mul(mul(inv(tr_), inv(memb)), mul(inv(chifre), inv(passo(cab, .3, .7)))), passo(pata, .97, .80))
        for onde, (er, eg, eb) in ((o1, esc_(k.n('ShaderNodeCombineXYZ', {'X': mul(arco, 1/2.0), 'Y': mul(esp, 1/2.45)}).outputs[0])), (o2, esc_(rest(1/1.6), True)), (o3, esc_(rest(1/.92), True))):
            c = k.mistura(mul(onde, mul(C('ABSOLUTE', C('SUBTRACT', eb, .5)), .80)), c, k.mistura(passo(eb, .49, .51), srgb('#5a1846'), srgb('#f47a52'))); c = k.mistura(mul(onde, mul(eg, mul(ilha, .70))), c, srgb('#ff9c6a')); c = k.mistura(mul(onde, mul(er, ilha)), c, srgb('#4a1238')); riscos = er if onde is o1 else riscos
        # placas da barriga: largas, claras em cima, com risco entre uma e outra
        fx = C('FRACT', mul(esp, 2.5)); lim_ = soma(.735, mul(C('ABSOLUTE', C('SUBTRACT', fx, .5)), -.05)); pl = mul(mul(passo(volta, C('SUBTRACT', lim_, .008), soma(lim_, .008)), tr_), inv(chifre)); pc_ = k.rampa(fx, [(0., srgb('#a8624c')), (.20, srgb('#d99a5e')), (.60, srgb('#f2c67e')), (.92, srgb('#ffe2a4'))]); pc_ = k.mistura(mul(C('MAXIMUM', passo(fx, .055, .03), passo(fx, .965, .985)), .9), pc_, srgb('#6e2a3e')); be = mul(mul(C('SUBTRACT', passo(volta, C('SUBTRACT', lim_, .030), C('SUBTRACT', lim_, .012)), passo(volta, C('SUBTRACT', lim_, .008), soma(lim_, .008))), tr_), .85); c = k.mistura(be, c, srgb('#5a1838')); c = k.mistura(pl, c, pc_)
        # rosto: máscara escura no olho, focinho quente
        lo2 = soma(lo, mul(C('SUBTRACT', eb, .5), .42)); c = k.mistura(mul(mul(cab, inv(chifre)), mul(passo(lo2, .60, .56), .55)), c, k.mistura(1., c, srgb('#8a3a66'), 'MULTIPLY')); c = k.mistura(mul(mul(cab, inv(chifre)), passo(lo2, .40, .36)), c, srgb('#3c0f36')); c = k.mistura(mul(mul(cab, mul(er, passo(lo, .55, .45))), .8), c, srgb('#c2305a')); pv = k.n('ShaderNodeValue', label='palpebra'); pv.outputs[0].default_value = 0.; s.val.setdefault('palpebra', []).append(pv.outputs[0]); c = k.mistura(mul(mul(cab, passo(lo, .150, .115)), inv(pv.outputs[0])), c, srgb('#ff9a2a')); c = k.mistura(goela, c, k.rampa(volta, [(0., srgb('#5a0f2c')), (1., srgb('#c2405a'))]))
        # asa: vinho perto do braço, laranja e ouro na beira; ossos escuros e veias finas da textura do modelo
        me = k.rampa(borda, [(.02, srgb('#6e1c50')), (.22, srgb('#a42c50')), (.50, srgb('#dc5a44')), (.78, srgb('#f59a4c')), (1., srgb('#ffc868'))]); me = k.mistura(mul(passo(vz, .16, .045), .55), me, srgb('#8e2450')); me = k.mistura(passo(lt, .62, .86), k.mistura(1., me, srgb('#a98ab8'), 'MULTIPLY'), me); me = k.mistura(mul(passo(dedo, .42, .16), .80), me, srgb('#7a1c48')); me = k.mistura(mul(C('SUBTRACT', passo(dedo, .50, .44), passo(dedo, .42, .36)), .55), me, srgb('#451036')); c = k.mistura(memb, c, me)
        fio = k.n('ShaderNodeTexNoise', {'Vector': k.n('ShaderNodeVectorMath', {0: ve, 1: (90., 14., 90.)}, operation='MULTIPLY').outputs[0], 'Scale': 1., 'Detail': 3.}).outputs[0]; ch = k.mistura(mul(cab, passo(lo, 1.9, .55)), srgb('#fff0cc'), srgb('#c08a66')); ch = k.mistura(mul(passo(fio, .56, .58), .22), ch, srgb('#a8765c')); c = k.mistura(chifre, c, ch)
        viva = k.n('ShaderNodeValue', label='viva'); viva.outputs[0].default_value = 0.; s.val['viva'] = viva.outputs[0]; c = k.mistura(mul(mul(o1, riscos), viva.outputs[0]), c, srgb('#ffb340'))
        return k.fim(s._some(k, acaba(c, soma(mul(oco, inv(memb)), memb), l=soma(mul(l, inv(memb)), mul(lt, memb)), frio=inv(mul(memb, .85)))))   # a pele da asa deixa a luz passar: acende dos dois lados
    def _marca_asa(s): super()._marca_asa()
    def pose(s, *a, **q):
        super().pose(*a, **q)
        ab = q.get('olhos', 1.); [setattr(p_, 'default_value', 1.-min(1., ab)) for p_ in s.val['palpebra']]   # olho fecha com pálpebra, não apaga
        so = float(np.ravel(q.get('some', 0.))[0]); u = min(1., max(0., (so-.18)/.14)) # ao renascer, o olho só acende quando já tem rosto em volta
        for luz_, nada in s.val['olho']: luz_.default_value = 1.05; nada.default_value = u*u*(3-2*u)
        for o in s.m: o.hide_render = so > .80
        return s
    def ponta(s): # (meio da boca, na ponta; alto do focinho, entre as narinas; eixos da cabeça), medidos na malha: a cabeça passa bem do osso
        m = lambda n: s.arm.matrix_world@s.arm.pose.bones[OS[n]].matrix; e = s.raiz.scale.x/4.4; w = lambda M, p: M.translation+M.to_3x3().normalized()@V(p)*e; c = m('cab'); return (w(c, (0, 1.08, .08))+w(m('queixo'), (0, .82, .22)))/2, w(c, (.01, .97, -.115)), c.to_3x3().normalized()
    def queixo(s, y=.82): m = s.arm.matrix_world@s.arm.pose.bones[OS['queixo']].matrix; return m.translation+m.to_3x3().normalized()@V((0, y, .22*y/.82))*s.raiz.scale.x/4.4   # ponto ao longo do queixo
    def luz(s, cor='#ece4f2', fogo=0., vira=0.):
        """vira = giro da luz em volta do eixo de pé (a luz acompanha a câmera quando o plano olha para o outro lado)"""
        for v in s.val['luz']: v.default_value = srgb(cor)
        for v in s.val['fogo']: v.default_value = fogo
        R_ = Matrix.Rotation(vira, 3, 'Z')
        for n, d in (('dir', LUZD), ('fria', V((.78, .10, .30)))):
            for no in s.val[n]: [setattr(no.inputs[i], 'default_value', x) for i, x in enumerate(R_@V(d))]
