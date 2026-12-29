"""BOCA DO DRAGÃO POR DENTRO: gengiva, céu da boca com dobras, língua, dentes, bochecha e fio de baba. Usa Blender puro; a câmera fica na garganta olhando para fora.
b = Boca(yo) monta com a abertura em y = yo, olhando para +Y. b.dente['cima', i] = (base, ponta, raio). b.mostra(bool)"""
from base import *; import bmesh, numpy as np, math
PI = math.pi
def _malha(nome, V_, F, mat, liso=True):
    me = bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float, v)) for v in V_], [], F); me.update(); me.polygons.foreach_set('use_smooth', [liso]*len(F)); me.materials.append(mat); o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); return o
def _loft(A, fecha=True, tampa=False):
    """A = (aneis, pontos, 3)"""
    n, m = A.shape[:2]; F = [(i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j) for i in range(n-1) for j in range(m if fecha else m-1)]
    if tampa: F += [tuple(range(m))[::-1], tuple((n-1)*m+j for j in range(m))]
    return A.reshape(-1, 3), F
def m_carne(nome, cores, molha=.9, rugas=(9., .5), veia=.35, papila=False):
    """mucosa molhada: a luz entra na carne, veia por baixo, prega fina, película de baba por cima"""
    if nome in bpy.data.materials: return bpy.data.materials[nome]
    s = No(nome); tc = s.n('ShaderNodeTexCoord').outputs['Object']; n1 = s.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 4.2, 'Detail': 6., 'Roughness': .62}).outputs[0]; n2 = s.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 46., 'Detail': 3.}).outputs[0]; mu = s.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': rugas[0], 'Detail': 5., 'Roughness': .7, 'Distortion': 1.2}).outputs[0]
    ve = s.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 5.5, 'Detail': 3., 'Distortion': 2.6}).outputs[0]; vv = s.n('ShaderNodeMapRange', {0: s.conta('ABSOLUTE', s.conta('SUBTRACT', ve, .5)), 1: .0, 2: .022, 3: veia, 4: 0.}).outputs[0]
    c = s.rampa(n1, [(.28, srgb(cores[0])), (.5, srgb(cores[1])), (.74, srgb(cores[2]))]); c = s.mistura(vv, c, srgb('#5a1a3a')); ao = s.n('ShaderNodeAmbientOcclusion', {'Distance': .16}); ao.samples = 4; c = s.mistura(1., c, s.rampa(ao.outputs['AO'], [(.25, (.22, .12, .14)), (.85, (1, 1, 1))]), 'MULTIPLY')
    if papila: vo = s.n('ShaderNodeTexVoronoi', {'Vector': s.n('ShaderNodeVectorMath', {0: tc, 1: (1, .8, 1)}, operation='MULTIPLY').outputs[0], 'Scale': 44.}).outputs[0]; pa = s.n('ShaderNodeMapRange', {0: vo, 1: .0, 2: .55, 3: 1., 4: 0.}, interpolation_type='SMOOTHSTEP').outputs[0]; mu = s.conta('ADD', s.conta('MULTIPLY', mu, .5), s.conta('MULTIPLY', pa, .95)); c = s.mistura(s.conta('MULTIPLY', pa, .34), c, srgb('#a8505c'))   # papilas
    h = s.conta('ADD', s.conta('MULTIPLY', mu, rugas[1]), s.conta('MULTIPLY', n2, .16)); N = s.n('ShaderNodeBump', {'Height': h, 'Strength': .75, 'Distance': .030}).outputs[0]; N2 = s.n('ShaderNodeBump', {'Height': h, 'Strength': .28, 'Distance': .030}).outputs[0]
    return s.fim(s.n('ShaderNodeBsdfPrincipled', {'Base Color': c, 'Roughness': .46, 'Normal': N, 'Subsurface Weight': .30, 'Subsurface Radius': (.09, .025, .016), 'Subsurface Scale': .35, 'Specular IOR Level': .22 if papila else .5, 'Coat Weight': molha*(.30 if papila else 1.), 'Coat Roughness': .22 if papila else .10, 'Coat Normal': N if papila else N2}).outputs[0])
def m_dente():
    """marfim velho: estria no comprimento, tártaro na raiz, ponta mais clara e fina"""
    if 'bd_dente' in bpy.data.materials: return bpy.data.materials['bd_dente']
    s = No('bd_dente'); a = s.n('ShaderNodeAttribute', attribute_name='alto').outputs['Fac']; tc = s.n('ShaderNodeTexCoord').outputs['Object']; es = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: tc, 1: (1, 1, .10)}, operation='MULTIPLY').outputs[0], 'Scale': 60., 'Detail': 4., 'Roughness': .6}).outputs[0]; su = s.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 7., 'Detail': 6., 'Roughness': .7}).outputs[0]
    c = s.rampa(a, [(0., srgb('#5e3c1c')), (.12, srgb('#a47a3e')), (.38, srgb('#dcc08a')), (.80, srgb('#f0e2be')), (1., srgb('#f8f0d8'))]); c = s.mistura(s.n('ShaderNodeMapRange', {0: s.conta('SUBTRACT', su, s.conta('MULTIPLY', a, .22)), 1: .44, 2: .62, 3: 0., 4: .75}).outputs[0], c, srgb('#7a5424')); c = s.mistura(s.conta('MULTIPLY', es, .38), c, srgb('#a8854e'))
    li = s.n('ShaderNodeValue'); li.name = 'limpo'; li.outputs[0].default_value = 0.; at = s.n('ShaderNodeAttribute', attribute_name='escova').outputs['Fac']; lp = s.conta('MULTIPLY', at, li.outputs[0]); c = s.mistura(lp, c, srgb('#fffaf0'))   # o dente escovado clareia
    N = s.n('ShaderNodeBump', {'Height': s.conta('ADD', es, s.conta('MULTIPLY', su, .6)), 'Strength': .32, 'Distance': .012}).outputs[0]
    return s.fim(s.n('ShaderNodeBsdfPrincipled', {'Base Color': c, 'Roughness': s.conta('SUBTRACT', .34, s.conta('MULTIPLY', lp, .20)), 'Normal': N, 'Subsurface Weight': .12, 'Subsurface Radius': (.05, .035, .02), 'Subsurface Scale': .3, 'Coat Weight': .55, 'Coat Roughness': .08}).outputs[0])
def m_baba():
    if 'bd_baba' in bpy.data.materials: return bpy.data.materials['bd_baba']
    s = No('bd_baba'); fa = s.n('ShaderNodeLayerWeight', {'Blend': .30}).outputs['Fresnel']; return s.fim(s.n('ShaderNodeMixShader', {0: s.conta('ADD', .10, s.conta('MULTIPLY', fa, .85)), 1: s.n('ShaderNodeBsdfTransparent', {0: (.93, .95, .92, 1)}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .06}).outputs[0]}).outputs[0])
class Boca:
    """larg = meia largura, fundo = profundidade do arco, z0 e z1 = altura das gengivas de baixo e de cima"""
    def __init__(s, yo=4.6, larg=.80, fundo=1.45, z0=.50, z1=2.04):
        s.yo, s.w, s.f, s.z0, s.z1 = yo, larg, fundo, z0, z1; s.o = []; s.dente = {}; g = np.random.default_rng(4); car = m_carne('bd_gengiva', ('#1e0c12', '#5c1e28', '#93424a')); ceu = m_carne('bd_ceu', ('#1a0910', '#4a1822', '#762e38'), .8, (6., .9)); lin = m_carne('bd_lingua', ('#16040a', '#3e0c18', '#641c28'), 1., (70., .55), .10, True)
        arco = lambda a, r=1.: np.stack([larg*r*np.sin(a), yo-fundo*(1-np.cos(a))*1.0, 0*a], -1)
        A = np.linspace(-1.98, 1.98, 150); cr = np.linspace(0, 2*PI, 22, endpoint=False)
        for lado, z, sg in (('cima', z1, -1), ('baixo', z0, 1)):
            nd = 11 if lado == 'cima' else 12; L = arco(A); T = np.gradient(L, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); fo = np.stack([T[:, 1], -T[:, 0], 0*A], -1); on = .5+.5*np.cos((A/1.98)*nd*PI); rh, rv = .115+.012*on, .125+.030*on   # a gengiva sobe entre um dente e outro
            P = L[:, None]+fo[:, None]*(np.cos(cr)[None]*rh[:, None])[..., None]+np.array([0, 0, 1.])*(np.sin(cr)[None]*rv[:, None])[..., None]; P[..., 2] += z+.02*np.sin(A*3)[:, None]; s.o.append(_malha('bd_gengiva_'+lado, *_loft(P), car))
            for i, a in enumerate(np.linspace(-1.74, 1.74, nd)):
                if lado == 'cima' and abs(a) < .05: continue   # falta o dente do meio: abre espaço para o rosto
                q = arco(np.array([a]))[0]; k = abs(a); can = .30 < k < .62 if lado == 'cima' else .34 < k < .60; co = (.66 if can else .20+.07*g.random()+.10*(k > .62)*(1-.45*(k-.62)))*(1. if lado == 'cima' else .74); ra = (.128 if can else .064+.016*g.random())*(1. if lado == 'cima' else .92); fo_ = np.array([math.sin(a), math.cos(a)*.6, 0]); fo_ /= np.linalg.norm(fo_)
                s._dente(lado, i, q+np.array([0, 0, z+sg*.035]), sg, co, ra, fo_, a, g)
        # céu da boca: abóbada com pregas de lado a lado
        U, W_ = np.meshgrid(np.linspace(-1, 1, 60), np.linspace(0, 1, 90)); y = yo+.02-W_*(fundo*2.2); me = larg*np.sqrt(np.clip(1-((y-(yo-fundo))/fundo).clip(0, 1)**2, .02, 1)); X = U*me*1.0; Z = z1+.02+.34*(1-np.abs(U)**2.2)*np.minimum(1, W_*3.5+.12)+.030*np.sin(W_*46+2.2*np.abs(U)*2)*(1-np.abs(U)**3)*np.minimum(1, W_*5); s.o.append(_malha('bd_ceu', *_loft(np.stack([X, y, Z], -1), False), ceu))
        # chão da boca
        Z = z0-.02-.05*(1-np.abs(U)**2.4)*np.minimum(1, W_*4); s.o.append(_malha('bd_chao', *_loft(np.stack([X, y, Z], -1), False), ceu))
        # língua: grossa, sulco no meio, ponta que cai para o lado
        W2 = np.linspace(0, 1, 70); C = np.linspace(0, 2*PI, 34, endpoint=False); An = []
        for u in W2:
            y = yo-.02-u*(fundo*2.0); l = .40*min(1, (u/.16+.02)**.5)*(1+.18*u); h = .125*min(1, (u/.12+.03)**.5)*(1+.35*u); cx = .16*math.exp(-u*5); cz = z0+.02+.05*math.sin(u*5+1)-.02*u; r = np.stack([cx+np.cos(C)*l, 0*C+y, cz+np.sin(C)*h*(1+.0*C)], -1); r[:, 2] -= .055*np.exp(-((r[:, 0]-cx)/.055)**2)*(np.sin(C) > 0); r[:, 2] += .035*np.abs(np.cos(C))**2*(np.sin(C) > -.2); An.append(r)
        s.o.append(_malha('bd_lingua', *_loft(np.array(An), True, True), lin))
        # bochechas: pele esticada entre as duas gengivas, com cordões
        for l in (-1, 1):
            a = np.linspace(1.30, 2.02, 46); v = np.linspace(0, 1, 60); AA, VV = np.meshgrid(a, v); B = arco(AA*l); rec = .16*np.sin(VV*PI)**.7; B[..., 0] -= l*(rec*.55-.04)-l*.016*np.sin(AA*42+3*np.sin(VV*4)); B[..., 1] -= rec*.75+.05*(1-np.sin(VV*PI)); B[..., 2] = z0+(z1-z0)*VV; s.o.append(_malha('bd_bochecha', *_loft(B, False), ceu))
        # baba: fio pendurado, mais grosso nas pontas, com gota
        bb = m_baba()
        s.o += s._babas(bb)
    def _babas(s, bb):
        R = []; yo, z0, z1 = s.yo, s.z0, s.z1; C = np.linspace(0, 2*PI, 9, endpoint=False)
        for a, b, r in (((-.33, yo-.16, z1-.56), (-.46, yo-.24, z0+.34), .0062), ((.62, yo-.62, z1-.14), (.67, yo-.70, z0+.17), .0060), ((-.71, yo-.92, z1-.12), (-.67, yo-1.0, z0+.18), .0074), ((.14, yo-.02, z1-.19), (.15, yo-.02, z1-.58), .0050), ((-.12, yo-.03, z1-.18), (-.125, yo-.03, z1-.44), .0044)):
            t = np.linspace(0, 1, 44); solta = abs(b[2]-a[2]) < .6; P = np.array(a)[None]*(1-t[:, None])+np.array(b)[None]*t[:, None]; P[:, 0] += .02*np.sin(t*PI); q = r*(.55+1.9*np.exp(-t*9)+(0 if solta else 1.7*np.exp(-(1-t)*9))+(3.2*np.exp(-((t-.96)/.030)**2) if solta else 2.0*np.exp(-((t-.46)/.035)**2))); R.append(_malha('bd_baba', *_loft(P[:, None]+np.stack([np.cos(C), np.sin(C), 0*C], -1)[None]*q[:, None, None], True, True), bb))
        return R
    def _dente(s, lado, i, base, sg, co, ra, fo, a, g):
        n, m = 26, 20; t = np.linspace(0, 1, n); C = np.linspace(0, 2*PI, m, endpoint=False); ta = np.array([-fo[1], fo[0], 0]); r = ra*np.clip(1-t**1.55, 0, 1)**.80*(1+.10*np.exp(-((t-.10)/.07)**2)); ax = base[None]+np.array([0, 0, sg])[None]*(co*t)[:, None]+fo[None]*(co*.16*np.sin(t*PI*.9)-co*.22*t**2)[:, None]+ta[None]*(co*.05*g.normal()*t)[:, None]
        P = ax[:, None]+(ta[None, None]*np.cos(C)[None, :, None]*1.05+fo[None, None]*np.sin(C)[None, :, None]*.88)*r[:, None, None]; o = _malha('bd_dente', *_loft(P, True, True), m_dente()); at = o.data.attributes.new('alto', 'FLOAT', 'POINT'); at.data.foreach_set('value', np.repeat(t, m).astype(np.float32)); s.o.append(o); s.dente[lado, i] = (V(base), V(ax[-1]), ra, o)
    def escovado(s, lado, i):
        o = s.dente[lado, i][3]; at = o.data.attributes.new('escova', 'FLOAT', 'POINT'); at.data.foreach_set('value', [1.]*len(o.data.vertices)); return s.dente[lado, i]
    def limpa(s, k): m_dente().node_tree.nodes['limpo'].outputs[0].default_value = k
    def mostra(s, sim=True, dy=0.): [(setattr(o, 'hide_render', not sim), setattr(o, 'location', (0, dy, 0))) for o in s.o]   # dy: a boca inteira avança, quem está na frente fica no lugar
