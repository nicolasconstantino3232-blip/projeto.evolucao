"""AS 18 TÉCNICAS DE CINEMA, juntas, para QUALQUER cena da skill. O que é de cena mora aqui; o que é de lente e filme mora em efeitos/quadro_cinema.py.
 1 modelos 3D ........ elenco, povo, bichos/dragão de artista          10 reflexo planar ... poca() e asfalto molhado
 2 ruído procedural .. pintura.pele / cenarios.pinta                   11 refração da água . agua() (índice 1,33, ondas, fundo visível)
 3 mapa de normais ... normais(s, nome, coord, N)                      12 dispersão da luz . pele (pintura.gente) e cristal() (arco-íris)
 4 bump mapping ...... cenarios.pinta(relevo) + altura_rosto           13 partículas ....... quadro_cinema: poeira, brasa, faísca com profundidade
 5 rugosidade ........ rugoso(s, nome, coord) e pintura.mundo(verniz)  14 luz volumétrica .. feixe() + quadro_cinema.ar_iluminado (integral exata por lâmpada)
 6 céu HDRI .......... ceu_hdri()                                      15 instâncias ....... doca9.por / floresta.folhas / povo
 7 luzes práticas .... pratica(): toda lâmpada visível ilumina         16 prof. de campo ... foco(cam, alvo, abertura)
 8 sombras suaves .... suaves()                                        17 desfoque de mov. . quadro_cinema.movimento
 9 oclusão ........... tinta/parede (AO na cor) + contato no quadro    18 bloom + cor ...... quadro_cinema.revela"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import floresta as fl; TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'texturas'); PI = math.pi
def _im(nome, dado=True):
    i = bpy.data.images.load(os.path.join(TEX, nome), check_existing=True)
    if dado: i.colorspace_settings.name = 'Non-Color'
    return i
# ---------- 3 e 5: normais e rugosidade projetadas em caixa (sem UV) ----------
def normais(s, nome, p, forca=1., N=None):
    """mapa de normais em objeto sem UV: acha o eixo dominante da face e inclina a normal na direção certa. p = coordenada já dividida pelo tamanho do ladrilho"""
    vm = lambda op, a, b=None, **k: s.n('ShaderNodeVectorMath', {0: a, **({1: b} if b is not None else {}), **k}, operation=op).outputs[0]; N = N or s.n('ShaderNodeNewGeometry').outputs['Normal']; c = s.n('ShaderNodeTexImage', {0: p}, image=_im(f'pbr/{nome}_nor.jpg'), projection='BOX', projection_blend=.12).outputs[0]
    x, y, _ = s.n('ShaderNodeSeparateXYZ', {0: vm('SUBTRACT', vm('MULTIPLY', c, (2, 2, 2)), (1, 1, 1))}).outputs; nz = s.conta('GREATER_THAN', s.conta('ABSOLUTE', s.n('ShaderNodeSeparateXYZ', {0: N}).outputs[2]), .7); mv = lambda a, b: s.n('ShaderNodeMix', {0: nz, 4: a, 5: b}, data_type='VECTOR').outputs[1]
    T = mv(vm('NORMALIZE', vm('CROSS_PRODUCT', (0, 0, 1), N)), (0, -1, 0)); B = mv((0, 0, 1), (1, 0, 0)); return vm('NORMALIZE', vm('ADD', N, vm('ADD', s.n('ShaderNodeVectorMath', {0: T, 3: s.conta('MULTIPLY', x, forca)}, operation='SCALE').outputs[0], s.n('ShaderNodeVectorMath', {0: B, 3: s.conta('MULTIPLY', y, forca)}, operation='SCALE').outputs[0])))
def rugoso(s, nome, p, mi=.18, ma=.85): return s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeTexImage', {0: p}, image=_im(f'pbr/{nome}_rug.jpg'), projection='BOX', projection_blend=.12).outputs[0], 1: .15, 2: .95, 3: mi, 4: ma}).outputs[0]
# ---------- 6: céu ----------
def ceu_hdri(arq='ceu_em_brasa', azim=.02, sobe=.10, u_sol=.668, luz=1., vista=1., satura=1.35, calor=(1.12, .96, .92)):
    """céu fotografado em 360º: ilumina, aparece no reflexo e no fundo. azim = para onde fica o sol (0 = +y). Nós: Background (ambiente fixo do interior), hdri (luz do céu), vista (o que a câmera vê)"""
    w = bpy.data.worlds.new('ceu_hdri'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear(); s = No.__new__(No); s.m, s.t = w, t; a = -(u_sol-.5)*2*PI-PI/2+azim
    d = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeTexCoord').outputs['Generated'], 1: (0, 0, -sobe)}, operation='ADD').outputs[0]; d = s.n('ShaderNodeMapping', {0: d, 2: (0, 0, a)}, vector_type='POINT').outputs[0]; i = bpy.data.images.load(os.path.join(TEX, 'hdri', arq+'.exr'), check_existing=True); c = s.n('ShaderNodeTexEnvironment', {0: d}, image=i).outputs[0]
    c = s.n('ShaderNodeHueSaturation', {1: satura, 'Color': c}).outputs[0]; c = s.mistura(1., c, (*calor, 1), 'MULTIPLY'); lp = s.n('ShaderNodeLightPath'); bg = lambda n, cor, f: (lambda x: (setattr(x, 'name', n), x)[1])(s.n('ShaderNodeBackground', {0: cor, 1: f}))
    fixo, hd, vi = bg('Background', (0, 0, 0, 1), 0.), bg('hdri', c, luz), bg('vista', c, vista); som = s.n('ShaderNodeAddShader', {0: fixo.outputs[0], 1: hd.outputs[0]}).outputs[0]; o = s.n('ShaderNodeOutputWorld'); t.links.new(s.n('ShaderNodeMixShader', {0: s.conta('MAXIMUM', lp.outputs['Is Camera Ray'], lp.outputs['Is Glossy Ray']), 1: som, 2: vi.outputs[0]}).outputs[0], o.inputs[0]); w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 512; return w
# ---------- 7 e 8: luz ----------
def pratica(p, cor, w, r=.12, para=None, abre=None):
    """lâmpada de verdade no lugar onde a cena mostra uma lâmpada; a sombra sai macia e da cor dela"""
    t = 'SPOT' if abre else 'POINT'; l = bpy.data.lights.new('pratica', t); l.color = srgb(cor)[:3]; l.energy = w; l.shadow_soft_size = r; o = bpy.data.objects.new('pratica', l); o.location = p; bpy.context.scene.collection.objects.link(o)
    if abre: l.spot_size = abre; l.spot_blend = .7; o.rotation_euler = (V(para)-V(p)).to_track_quat('-Z', 'Y').to_euler()
    return o
def suaves(sol=.030, minimo=.10):
    """nenhuma sombra cortada a faca: sol com disco maior e lâmpadas com raio mínimo"""
    for l in bpy.data.lights:
        if l.type == 'SUN': l.angle = max(l.angle, sol)
        elif l.type in ('POINT', 'SPOT'): l.shadow_soft_size = max(l.shadow_soft_size, minimo)
# ---------- 10, 11 e 12: água e cristal ----------
def agua(nome='agua_c', cor='#f2f6fa', onda=5., alt=.30, nevoa=True):
    """lâmina de água: reflete como espelho nas bordas, e no meio entorta o que está no fundo (refração 1,33)"""
    s = No(nome); p = s.n('ShaderNodeNewGeometry').outputs['Position']; h = s.conta('ADD', s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': onda, 'Detail': 3.}).outputs[0], s.conta('MULTIPLY', s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': onda*4.}).outputs[0], .3)); n = s.n('ShaderNodeBump', {'Height': h, 'Strength': alt, 'Distance': .02}).outputs[0]
    f = s.n('ShaderNodeFresnel', {0: 1.33, 'Normal': n}).outputs[0]; a = s.n('ShaderNodeMixShader', {0: s.conta('MINIMUM', s.conta('ADD', .26, s.conta('MULTIPLY', f, 2.4)), 1.), 1: s.n('ShaderNodeBsdfRefraction', {0: srgb(cor), 'Roughness': .0, 'IOR': 1.33, 'Normal': n}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .015, 'Normal': n}).outputs[0]}).outputs[0]
    # a borda some aos poucos: água → pedra molhada, escura → pedra seca (cor do vértice: 1 no miolo, 0 na beira)
    at = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; at = s.n('ShaderNodeSeparateColor', {0: at}).outputs[0]; ru = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 9., 'Detail': 4.}).outputs[0]; k = s.conta('ADD', at, s.conta('MULTIPLY', s.conta('SUBTRACT', ru, .5), .5)); u = s.n('ShaderNodeMapRange', {0: k, 1: .02, 2: .42}, interpolation_type='SMOOTHSTEP').outputs[0]; w = s.n('ShaderNodeMapRange', {0: k, 1: .40, 2: .56}, interpolation_type='SMOOTHSTEP').outputs[0]
    a = s.n('ShaderNodeMixShader', {0: w, 1: s.n('ShaderNodeBsdfTransparent', {0: s.mistura(u, (1, 1, 1, 1), (.46, .46, .52, 1))}).outputs[0], 2: a}).outputs[0]
    lp = s.n('ShaderNodeLightPath'); sh = s.n('ShaderNodeMixShader', {0: s.conta('MAXIMUM', lp.outputs['Is Shadow Ray'], lp.outputs['Is Diffuse Ray']), 1: a, 2: s.n('ShaderNodeBsdfTransparent', {0: srgb(cor)}).outputs[0]}).outputs[0]; return s.fim(fl.com_nevoa(s, sh) if nevoa and fl.NEVOA else sh)
def poca(g, x, y, r, z=.016, mt=None, ax=1., n=46):
    """poça de borda irregular, 1,5 cm acima do chão"""
    f = [g.uniform(0, 2*PI) for _ in range(4)]; P = []
    for i in range(n): a = 2*PI*i/n; q = r*(1+.22*math.sin(2*a+f[0])+.13*math.sin(3*a+f[1])+.07*math.sin(5*a+f[2])+.04*math.sin(9*a+f[3])); P.append((x+math.cos(a)*q*ax, y+math.sin(a)*q, z))
    import cenarios as ce; Q = [(x+(a-x)*q, y+(b-y)*q, z) for q in (.60, 1.12) for a, b, z in P]; return ce.malha('poca', Q, [tuple(range(n))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)], mt or bpy.data.materials.get('agua_c') or agua(), cor=[(1, 1, 1, 1)]*n+[(0, 0, 0, 1)]*n)
def cristal(nome, cor='#58c8ff', brilho=1.4, abre=.05):
    """cristal que separa as cores: vermelho, verde e azul dobram em ângulos diferentes e a borda vira arco-íris"""
    s = No(nome); n = s.n('ShaderNodeNewGeometry').outputs['Normal']; R_ = [s.n('ShaderNodeBsdfRefraction', {0: c, 'Roughness': .02, 'IOR': 1.45+k*abre, 'Normal': n}).outputs[0] for k, c in ((-1, (1, 0, 0, 1)), (0, (0, 1, 0, 1)), (1, (0, 0, 1, 1)))]; a = s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeAddShader', {0: R_[0], 1: R_[1]}).outputs[0], 1: R_[2]}).outputs[0]
    f = s.n('ShaderNodeLayerWeight', {0: .35}); v = s.n('ShaderNodeMixShader', {0: s.conta('ADD', .10, s.conta('MULTIPLY', f.outputs[0], .8)), 1: a, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .04}).outputs[0]}).outputs[0]; e = s.n('ShaderNodeEmission', {0: s.mistura(f.outputs[1], srgb(cor), (1, 1, 1, 1)), 1: brilho}).outputs[0]; return s.fim(s.n('ShaderNodeMixShader', {0: .42, 1: v, 2: e}).outputs[0])
# ---------- 14: feixe com volume ----------
def feixe(a, b, r0, r1, cor, forca=.25, lados=28, nome='feixe'):
    """cone de luz no ar, mais denso no miolo, com poeira andando dentro; some nas pontas"""
    a, b = V(a), V(b); d = (b-a).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); v = [c+(u*math.cos(k*2*PI/lados)+w*math.sin(k*2*PI/lados))*q for c, q in ((a, r0), (b, r1)) for k in range(lados)]; import cenarios as ce
    s = No(nome+'_m'); g = s.n('ShaderNodeNewGeometry'); p = g.outputs['Position']; L = (b-a).length; t = s.conta('DIVIDE', s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeVectorMath', {0: p, 1: tuple(a)}, operation='SUBTRACT').outputs[0], 1: tuple(d)}, operation='DOT_PRODUCT').outputs['Value'], L)
    f = s.n('ShaderNodeLayerWeight', {0: .5}).outputs[1]; m = s.conta('POWER', s.conta('SUBTRACT', 1., f), 2.2); n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 1.1, 'Detail': 3.}).outputs[0]; k = s.conta('MULTIPLY', s.conta('MULTIPLY', m, s.conta('ADD', .45, n)), s.rampa(t, [(0., (0, 0, 0)), (.06, (1, 1, 1)), (.55, (.5, .5, .5)), (1., (0, 0, 0))])); lp = s.n('ShaderNodeLightPath').outputs['Is Camera Ray']
    e = s.n('ShaderNodeEmission', {0: srgb(cor), 1: s.conta('MULTIPLY', s.conta('MULTIPLY', k, lp), forca)}).outputs[0]; o = ce.malha(nome, v, [(k_, (k_+1) % lados, lados+(k_+1) % lados, lados+k_) for k_ in range(lados)], s.fim(s.n('ShaderNodeAddShader', {0: e, 1: s.n('ShaderNodeBsdfTransparent').outputs[0]}).outputs[0])); o.visible_shadow = False; return o
# ---------- 16: lente ----------
def foco(cam, alvo, abertura=2.8, laminas=7):
    """desfoque de lente de verdade: alvo = ponto nítido; abertura menor = fundo mais macio"""
    d = cam.data.dof; d.use_dof = abertura is not None
    if abertura: d.focus_distance = (cam.matrix_world.inverted()@V(alvo)).z*-1; d.aperture_fstop = abertura; d.aperture_blades = laminas; d.aperture_ratio = 1.15
def qualidade(cam_ok=True):
    k = bpy.context.scene.cycles; k.max_bounces = 6; k.diffuse_bounces = 2; k.glossy_bounces = 3; k.transmission_bounces = 4; k.transparent_max_bounces = 16; k.sample_clamp_indirect = 3.
def tres_luzes(luz, p, de, lado=1, cor='#ffb868', contra='#6a90ff', forca=1., f_contra=1., enche='#8a7ce0'):
    """luz de retrato: principal de lado (modela o rosto), preenchimento frio e fraco do outro lado, contraluz por trás (recorta do fundo). luz(nome, cor, energia, de, tamanho) cria ou move a lâmpada; p = rosto, de = câmera, lado = +1 principal à direita da tela"""
    p, de = V(p), V(de); d = de-p; d.z = 0; k = max(.75, min(2.2, d.length/1.6)); d = d.normalized() if d.length > .01 else V((0, -1, 0)); r = V((-d.y, d.x, 0))*lado; q = lambda a, b, c: p+(d*a+r*b+V((0, 0, c)))*k
    luz('3a', cor, 175*forca*k*k, q(.95, 1.35, .85), .16); luz('3b', enche, 34*forca*k*k, q(1.2, -1.5, .15), .7); luz('3c', contra, 150*f_contra*k*k, q(-1.35, -1.15, .95), .14)
