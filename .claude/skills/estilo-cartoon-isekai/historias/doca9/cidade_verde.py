"""O OUTRO LADO DO TETO: a cidade grande, vazia, que o mato tomou. O Téo põe a cabeça para fora do buraco e vê isto.
python cidade_verde.py <pasta> servidor   (atende <pasta>/fila/*: "destino a b passo largura amostras", relendo a parte de baixo deste arquivo)   ·   python cidade_verde.py <pasta> <a> <b> [passo] [largura] [amostras]
Chão da cidade em z = 0; o teto de Doca 9 fica em z = Z0, com o buraco na origem. A câmera olha para +y: rio (a avenida alagada), viaduto partido, prédio que tombou no vizinho e o mar, que voltou, com o mesmo farol do porto de antes."""
import sys, os, time, json, math, traceback; PA = sys.argv[1]; SERV = sys.argv[2] == 'servidor'; ARGS = sys.argv[2:]; AQ = os.path.dirname(os.path.abspath(__file__)); AT = open(os.path.join(AQ, 'antes.py')).read()
exec(compile(AT[AT.index("sys.argv = ['quadros.py'"):AT.index('valor(\'ferru\');')], 'antes', 'exec'), globals()); exec(compile(AT[AT.index('from PIL import ImageFilter'):AT.index('DIA = (')], 'ceu', 'exec'), globals())
Z0 = 82.; VERDES = ('#1d4a24', '#2f6a2c', '#4f8a34', '#7fae40', '#b9cc58'); LIN = lambda h: np.array(srgb(h)[:3]); g = RND(8); NV = ('#a9c3dc', '#e2eef4', '#fffdf6')
sc.world = ceu('fora', '#1a6cc0', '#6cbcea', '#fbefd0', '#b4d6da', (-1.95, .56), '#fff2c8', .02, nuv=[(a, e_, t, NV) for a, e_, t in ((-.27, .235, 46), (.20, .30, 66), (.36, .16, 40), (-.02, .125, 26), (.09, .075, 17), (-.10, .50, 74), (.34, .55, 84), (-.42, .44, 70), (.62, .30, 80), (-.75, .22, 90), (-.17, .070, 14), (.27, .062, 18), (1.2, .30, 90), (2.6, .35, 120), (-2.7, .30, 110), (3.0, .5, 130))]); print('céu', round(time.time()-t0), flush=True)
# ---------- materiais ----------
def velho(nome, tex, esc, tons, musgo=.5, claro=1., alt_musgo=60.):
    """parede, laje ou chapa de oitenta anos: foto de verdade, escorrido de chuva e musgo que toma o que olha para cima e o que está perto do chão"""
    s = No(nome); ob = s.n('ShaderNodeTexCoord').outputs['Object']; ge = s.n('ShaderNodeNewGeometry'); no = lambda e, d, w=(1, 1, 1): s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: ob, 1: w}, operation='MULTIPLY').outputs[0], 'Scale': e, 'Detail': d}).outputs[0]
    uv = s.n('ShaderNodeVectorMath', {0: ob, 1: (1/esc,)*3}, operation='MULTIPLY').outputs[0]; t = s.n('ShaderNodeTexImage', {0: uv}, image=d9._img(tex+'_cor'), projection='BOX', projection_blend=.12).outputs[0]; al = s.n('ShaderNodeRGBToBW', {0: s.n('ShaderNodeTexImage', {0: uv}, image=d9._img(tex+'_alt', False), projection='BOX', projection_blend=.12).outputs[0]}).outputs[0]
    n1, n2, n3 = no(.055, 5.), no(.55, 5.), no(.9, 4., (1., 1., .05)); tom = s.rampa(s.n('ShaderNodeObjectInfo').outputs['Random'], [(i/len(tons), LINc(h)) for i, h in enumerate(tons)], 'CONSTANT'); c = s.mistura(1., t, tom, 'MULTIPLY'); c = s.mistura(1., c, s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY'); c = s.mistura(1., c, (claro,)*3+(1,), 'MULTIPLY')
    c = s.mistura(1., c, s.rampa(n3, [(.30, (.34, .33, .30)), (.52, (1, 1, 1)), (.75, (1.12, 1.08, 1.))]), 'MULTIPLY'); up = s.n('ShaderNodeSeparateXYZ', {0: ge.outputs['Normal']}).outputs[2]; z = s.n('ShaderNodeSeparateXYZ', {0: ge.outputs['Position']}).outputs[2]
    q = s.conta('ADD', s.conta('ADD', s.conta('MULTIPLY', n1, .75), s.conta('MULTIPLY', n2, .45)), s.conta('MULTIPLY', s.conta('MAXIMUM', up, 0.), .30)); q = s.conta('ADD', q, s.n('ShaderNodeMapRange', {0: z, 1: 0., 2: alt_musgo, 3: .16, 4: 0.}).outputs[0]); m = s.n('ShaderNodeMapRange', {0: q, 1: .98-.55*musgo, 2: 1.06-.55*musgo}).outputs[0]
    vd = s.rampa(s.conta('ADD', s.conta('MULTIPLY', n2, .7), s.conta('MULTIPLY', no(3., 4.), .35)), [(.30, LINc('#26401f')), (.48, LINc('#46702c')), (.60, LINc('#739a3a')), (.74, LINc('#a8bb52'))]); c = s.mistura(m, c, vd); bu = s.n('ShaderNodeBump', {'Height': s.conta('ADD', al, s.conta('MULTIPLY', m, s.conta('ADD', n2, .3))), 'Strength': .6, 'Distance': .12}).outputs[0]
    return s.fim(com_nevoa(s, s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': bu}).outputs[0]))
def queda_dagua():
    """água que cai: riscos compridos que descem com o tempo, vão vazado entre eles"""
    s = No('queda'); valor('queda_t'); uv = s.n('ShaderNodeSeparateXYZ', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}); t = usa(s, 'queda_t'); no = lambda a, b_, v: s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeCombineXYZ', {'X': s.conta('MULTIPLY', uv.outputs[0], a), 'Y': s.conta('ADD', s.conta('MULTIPLY', uv.outputs[1], b_), s.conta('MULTIPLY', t, v))}).outputs[0], 'Scale': 1., 'Detail': 3.}).outputs[0]; n1, n2 = no(9., 3., .9), no(24., 7., 2.1); q = s.conta('ADD', s.conta('MULTIPLY', n1, .6), s.conta('MULTIPLY', n2, .4)); c = s.rampa(q, [(.38, LINc('#6fb4c4')), (.50, LINc('#cfeaec')), (.60, LINc('#ffffff'))]); bo = s.conta('MULTIPLY', s.conta('PINGPONG', uv.outputs[0], .5), 5.); al = s.conta('MULTIPLY', s.n('ShaderNodeMapRange', {0: q, 1: .34, 2: .50}).outputs[0], s.conta('MINIMUM', bo, 1.))
    return s.fim(com_nevoa(s, s.n('ShaderNodeMixShader', {0: al, 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 1: s.n('ShaderNodeEmission', {0: c, 1: .30}).outputs[0]}).outputs[0]}).outputs[0]))
LINc = lambda h: (*srgb(h)[:3], 1)
def folha(nome, transl=.42, brilho=.05, mancha=.10):
    """folha viva: cor da malha, manchas grandes de tom (mata nenhuma é de um verde só), luz que atravessa"""
    s = No(nome); c = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; p = s.n('ShaderNodeNewGeometry').outputs['Position']; n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': mancha, 'Detail': 3.}).outputs[0]; r_ = s.n('ShaderNodeObjectInfo').outputs['Random']
    c = s.mistura(1., c, s.rampa(s.conta('ADD', n, s.conta('MULTIPLY', s.conta('SUBTRACT', r_, .5), .34)), [(.28, (.55, .78, .72, 1)), (.45, (.95, 1., .85, 1)), (.60, (1.25, 1.12, .70, 1)), (.76, (1.65, 1.30, .60, 1))]), 'MULTIPLY')
    sh = s.n('ShaderNodeMixShader', {0: transl, 1: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 2: s.n('ShaderNodeBsdfTranslucent', {0: c}).outputs[0]}).outputs[0]; sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeEmission', {0: c, 1: brilho}).outputs[0]}).outputs[0]; return s.fim(com_nevoa(s, sh))
def vidro_velho():
    """vidro sujo que ainda espelha o céu; o tom muda de janela para janela"""
    s = No('vidro_velho'); vc = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; ob = s.n('ShaderNodeTexCoord').outputs['Object']; n = s.n('ShaderNodeTexNoise', {'Vector': ob, 'Scale': .7, 'Detail': 4.}).outputs[0]; c = s.mistura(1., s.rampa(n, [(.35, LINc('#1f4450')), (.60, LINc('#3f7078')), (.75, LINc('#7f9a80'))]), vc, 'MULTIPLY'); f = s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeFresnel', {'IOR': 1.5}).outputs[0], 1: .02, 2: .5, 3: .24, 4: .80}).outputs[0]
    return s.fim(com_nevoa(s, s.n('ShaderNodeMixShader', {0: f, 1: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.92, .96, 1, 1), 'Roughness': .08}).outputs[0]}).outputs[0]))
def agua():
    """rio limpo: espelho do céu e dos prédios, fundo verde, risco de vento"""
    s = No('agua'); p = s.n('ShaderNodeNewGeometry').outputs['Position']; no = lambda e, w: s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: w}, operation='MULTIPLY').outputs[0], 'Scale': e, 'Detail': 3.}).outputs[0]; a, b_ = no(.5, (1., .35, 1.)), no(.035, (1., .5, 1.)); bu = s.n('ShaderNodeBump', {'Height': a, 'Strength': .22, 'Distance': .5}).outputs[0]
    c = s.rampa(b_, [(.35, LINc('#0f3f46')), (.55, LINc('#1f6a66')), (.70, LINc('#4a9a80'))]); f = s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeFresnel', {'IOR': 1.33, 'Normal': bu}).outputs[0], 1: 0., 2: .5, 3: .30, 4: .90}).outputs[0]
    return s.fim(com_nevoa(s, s.n('ShaderNodeMixShader', {0: f, 1: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.96, .99, 1, 1), 'Roughness': .05, 'Normal': bu}).outputs[0]}).outputs[0]))
valor('ferru'); MT.update(novo=pintado('novo'), pedra=ce.pinta('pedra_cais', ('#6e6a72', '#8f8a8c', '#aea69e', '#c4bcae'), .7, relevo=.5), muro_a=velho('muro_a', 'concrete042c', 9., ('#d8cfba', '#c8c8be', '#e2d0ac', '#b9c2bc'), .50, 2.6), muro_b=velho('muro_b', 'concrete042c', 7., ('#c88a66', '#d8a67c', '#b87a60', '#cfae8c'), .48, 2.6), laje=velho('laje', 'concrete042c', 6., ('#8f8c82', '#a19a8a'), .80, 1.3), asf=velho('asf', 'asphalt025c', 7., ('#b8b4a8',), .12, 2.4), sujo=velho('sujo', 'concrete042c', 5., ('#39382f', '#2f322d'), .40, 1.), vidrov=vidro_velho(), agua=agua(), oco=ce.liso('oco', '#141a18'), acov=velho('acov', 'rusty_metal_04', 4., ('#c89a7a', '#a88468'), .46, 1.3),
          t1=velho('t1', 'worn_corrugated_iron', 1.8, ('#b8b4a8', '#c89a78', '#8fa09a'), -.02, 2.1, .01), t2=velho('t2', 'rusty_painted_metal', 2.2, ('#c8b49a', '#a8b0a0', '#c07a5a'), -.04, 2.0, .01), t3=velho('t3', 'corrugatedsteel007a', 1.7, ('#a8a89c', '#7f98a0', '#b88a6a'), -.02, 2.1, .01), t4=velho('t4', 'metal_plate_02', 1.6, ('#a09a90', '#8a8076'), -.06, 1.9, .01), relva=ce.pinta('relva_', ('#2f5a26', '#4c7f30', '#7ba43e', '#a9bd52'), .10, relevo=.4), folha=folha('folha_c'), folhap=folha('folha_p', .40, .06, 1.2), cascav=ce.pinta('cascav', ('#3a2a22', '#5a4434', '#6f5c44', '#5f7038'), 1.2, relevo=.5), queda=queda_dagua())
# ---------- plantas: um molde, milhares de cópias ----------
def folhagem(nome, P, R, T, C, mat):
    """muitas folhas numa malha só (6 pontos, dobradas no meio). P (n,3), R (n,3,3), T (n,), C (n,3)"""
    L = np.array([(0, -1, 0), (.42, -.25, .10), (.36, .45, .12), (0, 1.05, -.06), (-.36, .45, .12), (-.42, -.25, .10)])*.5; n = len(P); v = np.einsum('nij,kj->nki', R, L)*np.asarray(T)[:, None, None]+np.asarray(P)[:, None]; f = (np.arange(n)[:, None, None]*6+np.array([[0, 1, 2, 3], [0, 3, 4, 5]])).reshape(-1, 4); so = np.array([.78, .92, 1.05, 1.2, 1.05, .92]); c = (np.asarray(C)[:, None]*so[None, :, None]).reshape(-1, 3)
    me = bpy.data.meshes.new(nome); me.vertices.add(n*6); me.vertices.foreach_set('co', v.astype(np.float32).ravel()); me.loops.add(n*8); me.loops.foreach_set('vertex_index', f.astype(np.int32).ravel()); me.polygons.add(n*2); me.polygons.foreach_set('loop_start', np.arange(n*2, dtype=np.int32)*4); me.polygons.foreach_set('loop_total', np.full(n*2, 4, np.int32)); a = me.attributes.new('cor', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.hstack([c, np.ones((len(c), 1))]).astype(np.float32).ravel()); me.materials.append(mat); me.update(calc_edges=True); me.validate(); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o); return o
def gira(g, n, eixo=None, aba=.6):
    """n matrizes de rotação; eixo = para onde a face da folha olha (n,3)"""
    z = g.normal(size=(n, 3)) if eixo is None else np.asarray(eixo)+g.normal(0, aba, (n, 3)); z /= np.linalg.norm(z, axis=1, keepdims=True); a = g.normal(size=(n, 3)); x = np.cross(a, z); x /= np.linalg.norm(x, axis=1, keepdims=True); return np.stack([x, np.cross(z, x), z], -1)
PAL = np.array([LIN(c) for c in VERDES]); cor_f = lambda g, u: PAL[np.clip((u*4+g.normal(0, .6, len(u))).round().astype(int), 0, 4)]*g.uniform(.75, 1.2, (len(u), 1))
def m_tufo(k): # moita de hera: cúpula de folhas, mais clara na ponta
    g = RND(100+k); n = 85; a = g.uniform(0, 2*PI, n); q = np.sqrt(g.random(n)); h = np.sqrt(np.clip(1-q*q, 0, 1))*g.uniform(.55, 1., n)*.45; P = np.stack([np.cos(a)*q, np.sin(a)*q, h], -1); return folhagem('tufo%d' % k, P, gira(g, n, P*np.array((.6, .6, 1.8))+np.array((0, 0, .3)), .45), g.uniform(.26, .46, n), cor_f(g, .25+.55*h/.45*g.uniform(.6, 1.1, n)), MT['folha'])
def m_arvore(k):
    """árvore de 10 m: tronco que se abre em galhos e copa em nuvens; devolve [madeira, folhas]"""
    g = RND(200+k); b = B(); H = 10.; tr = [V((0, 0, -.6)), V((g.normal(0, .12), g.normal(0, .12), 1.6)), V((g.normal(0, .35), g.normal(0, .35), 3.6))]; [b.rolo('cascav', u, v, r0, 9, 1., r1) for u, v, r0, r1 in ((tr[0], tr[1], .42, .28), (tr[1], tr[2], .28, .21))]; bo = []
    for i in range(6+k % 3): a = i*2.4+g.uniform(-.4, .4); e_ = g.uniform(1.6, 3.5); z = g.uniform(4.6, 8.8); f_ = V((math.cos(a)*e_*(1.15-(z-4.6)/7), math.sin(a)*e_*(1.15-(z-4.6)/7), z)); m = tr[2].lerp(f_, .5)+V((0, 0, -.3)); b.rolo('cascav', tr[2]-V((0, 0, .3)), m, .15, 6, 1., .10); b.rolo('cascav', m, f_, .10, 6, 1., .04); bo.append((f_, g.uniform(1.3, 2.1)))
    bo.append((V((0, 0, 8.6)), 1.9)); P, C, N_ = [], [], []
    for c, r_ in bo: n = 330; v = g.normal(size=(n, 3)); v /= np.linalg.norm(v, axis=1, keepdims=True); q = r_*g.uniform(.66, 1.06, (n, 1)); p = np.array(c)+v*q*np.array((1.15, 1.15, .74)); P.append(p); N_.append(v+np.array((0, 0, .5))); C.append(np.clip(.30+.36*v[:, 2]+.05*(p[:, 2]-7), 0, 1))
    P, N_, C = np.vstack(P), np.vstack(N_), np.hstack(C); return [b.obj('madeira%d' % k), folhagem('copa%d' % k, P, gira(g, len(P), N_, .5), g.uniform(.42, .74, len(P)), cor_f(g, C), MT['folha'])]
def m_capim(k): g = RND(300+k); o = ce.mato(g, [(0, 0, 1.)], ('#3f6f2c', '#6c9a38', '#a4b84a', '#d2cc6a'), .42, 30, .010, .5, z=0., nome='capim%d' % k); return o
def m_flor(k):
    g = RND(400+k); b = B(); c = (hx('#fff6dc'), hx('#ffcf4a'), hx('#f08aa8'), hx('#b8a0f0'))[k]
    for _ in range(5): p = V((g.normal(0, .10), g.normal(0, .10), g.uniform(.16, .34))); b.rolo('verde', (p.x*.4, p.y*.4, 0), p, .0045, 4, .8); R_ = Euler((g.normal(0, .4), g.normal(0, .4), g.uniform(0, 6))).to_matrix(); r_ = g.uniform(.030, .046); b.poe('petala', [p+R_@V((0, 0, .006))]+[p+R_@V((math.cos(a)*r_*q, math.sin(a)*r_*q, .012*(q > .8))) for i in range(10) for a, q in ((i*PI/5, 1. if i % 2 == 0 else .45),)], [(0, 1+i, 1+(i+1) % 10) for i in range(10)], c); d9.bola(b, 'petala', p+R_@V((0, 0, .008)), .010, hx('#e8a020') if k != 1 else hx('#9a5a1c'), 6)
    return b.obj('flor%d' % k)
MT['verde'] = ce.liso('talo_v', '#5f8a34'); MT['petala'] = folha('petala', .30, .16, .01); MOLDE = {}
def molde(nome, L): MOLDE[nome] = [x if isinstance(x, list) else [x] for x in L]; [setattr(o, 'location', (0, 0, 0)) for L_ in MOLDE[nome] for o in L_]
molde('tufo', [m_tufo(k) for k in range(5)]); molde('arvore', [m_arvore(k) for k in range(5)]); molde('capim', [m_capim(k) for k in range(5)]); molde('flor', [m_flor(k) for k in range(4)])
def semeia(tipo, P, N_, T, g, nome=None):
    """espalha cópias do molde: cada triângulo minúsculo vira uma planta (eixo z do molde = N_, tamanho = T)"""
    P, N_, T = np.asarray(P, float).reshape(-1, 3), np.asarray(N_, float).reshape(-1, 3), np.asarray(T, float).ravel(); N_ = N_/np.linalg.norm(N_, axis=1, keepdims=True); L = MOLDE[tipo]; k = g.integers(0, len(L), len(P))
    for j, filhos in enumerate(L):
        m = k == j; n = int(m.sum())
        if not n: continue
        R_ = gira(g, n, N_[m], 1e-6); r_ = T[m]/1.13975; vs = np.concatenate([P[m][:, None]+(R_[:, :, 0]*math.cos(a)+R_[:, :, 1]*math.sin(a))[:, None]*r_[:, None, None] for a in (0, 2*PI/3, 4*PI/3)], 1).reshape(-1, 3); me = bpy.data.meshes.new('semente'); me.from_pydata(vs.tolist(), [], np.arange(n*3).reshape(-1, 3).tolist()); o = bpy.data.objects.new((nome or tipo)+'_%d' % j, me); sc.collection.objects.link(o); o.instance_type = 'FACES'; o.use_instance_faces_scale = True; o.show_instancer_for_render = False; o.show_instancer_for_viewport = False
        for f_ in filhos: q = bpy.data.objects.new(f_.name, f_.data); sc.collection.objects.link(q); q.parent = o
    return len(P)
HERA = [[], [], []]; ARVS = [[], [], []]
def planta(D_, P, N_, T): [x.append(np.asarray(y, float).reshape(-1, 3) if i < 2 else np.asarray(y, float).ravel()) for i, (x, y) in enumerate(zip(D_, (P, N_, T)))]
# ---------- prédio abandonado ----------
def torre(cx, cy, w, d, h, sem, est=0, vira=0., tomba=0., verde=1., ruina=.5, vao=3.5, pe=3.7, faces='FDE', perto=False):
    """arranha-céu com janela funda de verdade: pilar, peitoril, vidro inteiro, quebrado ou sumido, andar comido no alto com laje e pilar à mostra. est 0 = concreto, 1 = pele de vidro, 2 = tijolo com cornija"""
    g = RND(sem); b = B(); x0, x1, y0, y1 = -w/2, w/2, -d/2, d/2; pa = ('muro_a', 'acov', 'muro_b')[est]; M_ = Matrix.Translation((cx, cy, 0))@Matrix.Rotation(vira, 4, 'Z')@Matrix.Rotation(tomba, 4, 'Y'); A = int(h/pe); hp, hn, ht = [], [], []; fd = {'F': ((x0, y0), (1, 0), (0, -1), w), 'D': ((x1, y0), (0, 1), (1, 0), d), 'E': ((x0, y1), (0, -1), (-1, 0), d), 'T': ((x1, y1), (-1, 0), (0, 1), w)}; menor = A; fa = g.uniform(0, 6, 4); q0 = g.uniform(.86, 1.10)
    for F in faces:
        (ox, oy), (ux, uy), (nx, ny), L = fd[F]; n = max(2, round(L/vao)); vw = L/n; P_ = lambda u, z, r_: (ox+ux*u-nx*r_, oy+uy*u-ny*r_, z); Q_ = lambda m, u0, u1, z0, z1, r_, c=1.: b.poe(m, [P_(u0, z0, r_), P_(u1, z0, r_), P_(u1, z1, r_), P_(u0, z1, r_)], [(0, 1, 2, 3)], c)
        def funda(u0, u1, z0, z1, r_, c=.62): b.poe(pa if est != 1 else 'sujo', [P_(u0, z0, 0), P_(u1, z0, 0), P_(u1, z1, 0), P_(u0, z1, 0), P_(u0, z0, r_), P_(u1, z0, r_), P_(u1, z1, r_), P_(u0, z1, r_)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], c)
        tp = [max(2, A-int(max(0, ruina*(3.2+5*math.sin(ox*.07+i*.55+fa[0])+4*math.sin(oy*.05+i*1.3+fa[1])+g.uniform(-1.5, 2.5))))) for i in range(n)]; menor = min(menor, *tp); pw, sp, rc = ((.17, .32, .55), (.035, .22, .10), (.24, .36, .40))[est]
        for i in range(n):
            u = i*vw
            for k in range(tp[i]):
                z = k*pe; c = q0*(1.-.10*(k % 2)*(est == 2))*g.uniform(.95, 1.05); somiu = g.random() < .025+.10*ruina*(k/A)**3; a_, b_ = u+vw*pw, u+vw*(1-pw); zs = z+pe*sp
                if somiu and k: funda(u, u+vw, z, z+pe, 3., .5); Q_('oco', u, u+vw, z, z+pe, 3., 1.); Q_('laje', u, u+vw, z-.16, z+.18, -.04, .9); continue
                Q_(pa, u, a_, z, z+pe, 0, c); Q_(pa, b_, u+vw, z, z+pe, 0, c); Q_(pa if est != 1 else 'vidrov', a_, b_, z, zs, 0, c*.95 if est != 1 else .55); Q_(pa, a_, b_, z+pe*.93, z+pe, 0, c); funda(a_, b_, zs, z+pe*.93, rc); s_ = g.random(); qb = .30+.25*ruina
                if s_ > qb: Q_('vidrov', a_, b_, zs, z+pe*.93, rc, g.uniform(.6, 1.35))
                elif s_ > qb*.45: # vidro quebrado: caco preso no caixilho
                    Q_('oco', a_, b_, zs, z+pe*.93, rc+.9); m_ = g.uniform(.3, .7); b.poe('vidrov', [P_(a_, zs, rc), P_(b_, zs, rc), P_(b_, zs+pe*g.uniform(.05, .3), rc), P_(a_+(b_-a_)*m_, zs+pe*g.uniform(.02, .12), rc), P_(a_, zs+pe*g.uniform(.1, .45), rc)], [(0, 1, 2, 3, 4)], 1.)
                else: Q_('oco', a_, b_, zs, z+pe*.93, rc+.9)
                if est != 1 and vw > 2.6: Q_('sujo', (a_+b_)/2-.05, (a_+b_)/2+.05, zs, z+pe*.93, rc-.04, 1.)
                if est == 2 and k % 6 == 5: b.poe('laje', [P_(u, z+pe-.2, 0), P_(u+vw, z+pe-.2, 0), P_(u+vw, z+pe-.2, -.45), P_(u, z+pe-.2, -.45), P_(u, z+pe+.15, 0), P_(u+vw, z+pe+.15, 0), P_(u+vw, z+pe+.15, -.45), P_(u, z+pe+.15, -.45)], [(3, 2, 6, 7), (4, 7, 6, 5), (0, 1, 2, 3), (0, 3, 7, 4), (1, 5, 6, 2)], 1.1)
                if g.random() < .10*verde: hp.append(P_((a_+b_)/2, zs+.1, rc*.3)); hn.append((nx*.8, ny*.8, .7)); ht.append(g.uniform(.7, 1.3))
            for k in range(tp[i], min(A, tp[i]+int(g.integers(0, 4)))): # esqueleto do que caiu
                z = k*pe; ca, cb_ = P_(u+vw*.1, z, .1), P_(u+vw*.1+.55, z+pe, .65); b.caixa(pa, tuple(min(p, q) for p, q in zip(ca, cb_)), tuple(max(p, q) for p, q in zip(ca, cb_)), q0*.9); ca, cb_ = P_(u, z-.18, 0), P_(u+vw, z+.16, min(7., w*.3)*g.uniform(.5, 1)); b.caixa('laje', tuple(min(p, q) for p, q in zip(ca, cb_)), tuple(max(p, q) for p, q in zip(ca, cb_)), .9)
        # hera: cortina que cai do alto e a que sobe do chão
        nv = max(3, int(L*h/300*verde*(1.5 if perto else 1))); pa_ = .62 if perto else .85
        for _ in range(nv):
            sobe = g.random() < .42; u0 = g.uniform(0, L); i = min(n-1, int(u0/vw)); zt = tp[i]*pe; comp = min(zt, g.exponential(.30)*h+9) if not sobe else zt*g.uniform(.14, .62); la = g.uniform(1.2, 3.6)*(1.5 if sobe else 1); zi = 0 if sobe else zt if g.random() < .7 else zt*g.uniform(.4, .95); onda_ = g.uniform(0, 6); m = int(comp*la/(pa_**2)*.75)
            v = g.random(m)**(1.25 if sobe else 1.05); x_ = u0+g.normal(0, 1, m)*la*.5*(1-.72*v)+1.1*np.sin(v*6+onda_)*v; ok = (x_ > -.2) & (x_ < L+.2); v, x_ = v[ok], x_[ok]; z_ = zi+comp*v if sobe else zi-comp*v; ok = (z_ > 0); v, x_, z_ = v[ok], x_[ok], z_[ok]; r_ = -g.uniform(.05, .45, len(v)); hp += [P_(a, z, q) for a, z, q in zip(x_, z_, r_)]; hn += [(nx+g.normal(0, .25), ny+g.normal(0, .25), .35) for _ in v]; ht += list(g.uniform(.75, 1.35, len(v))*(pa_*1.35)*(1.15-.45*v))
    zt = menor*pe; b.caixa('sujo', (x0+4.2, y0+4.2, 0), (x1-4.2, y1-(4.2 if 'T' in faces else .3), zt-.3), .5); b.caixa('laje', (x0+.02, y0+.02, zt-.35), (x1-.02, y1, zt+.02), 1.); [b.caixa(pa, a, c, q0*.8) for a, c in (((x0+w*.55, y0+d*.4, zt), (x0+w*.85, y0+d*.75, zt+4.5)), ((x0+w*.15, y0+d*.55, zt), (x0+w*.3, y0+d*.7, zt+2.6)))]
    o = b.obj('torre'); o.matrix_world = M_; m = max(5, int(w*d/26*verde)); ap = np.stack([g.uniform(x0+1, x1-1, m), g.uniform(y0+.8, y1-2, m), np.full(m, zt)], -1); at = g.uniform(.35, .95, m); Rn = np.array(M_.to_3x3()); W_ = lambda X: np.asarray(X, float)@Rn.T+np.array(M_.translation)
    planta(ARVS, W_(ap), np.tile((0, 0, 1.), (m, 1)), at); t_ = max(8, int(w*d/5)); hp += [(g.uniform(x0, x1), g.uniform(y0, y1), zt) for _ in range(t_)]; hn += [(0, 0, 1)]*t_; ht += list(g.uniform(.9, 1.9, t_)); planta(HERA, W_(hp), np.asarray(hn, float)@Rn.T, ht); return o
RIO = lambda y: 7.+9.*math.sin(y*.0052+.5)   # meio da avenida alagada
TORRES = [ # cx, cy, larg, fundo, alt, semente, estilo, vira, tomba, verde, ruína, perto
    (-37, 92, 30, 30, 116, 11, 0, .06, 0., 1.35, .55, True), (45, 84, 28, 28, 101, 12, 2, -.10, .0, 1.3, .6, True), (-29, 158, 26, 30, 137, 13, 1, .0, 0., .9, .5, False), (52, 146, 30, 30, 142, 14, 0, -.05, 0., 1.1, .5, False),
    (47, 214, 24, 26, 152, 15, 1, .0, -.235, .9, .45, False), (-25, 226, 30, 30, 121, 16, 2, .08, 0., 1.1, .5, False), (-70, 152, 30, 28, 92, 17, 2, .1, 0., 1.2, .6, False), (88, 152, 30, 30, 84, 18, 0, -.1, 0., 1.2, .6, False),
    (-72, 205, 34, 30, 168, 19, 0, .0, 0., .8, .4, False), (92, 214, 34, 30, 120, 20, 2, .0, 0., 1., .5, False), (58, 285, 30, 30, 176, 21, 0, -.05, 0., .8, .45, False), (-44, 296, 32, 30, 150, 22, 1, .05, 0., .8, .4, False)]
[torre(*t[:6], est=t[6], vira=t[7], tomba=t[8], verde=t[9], ruina=t[10], perto=t[11], faces='FDET') for t in TORRES]; g = RND(31)
for y in np.arange(345, 900, 44.): # a cidade que continua até sumir no ar
    for x in np.arange(-y*.42-20, y*.42+21, 41.):
        x_ = x+g.uniform(-9, 9); y_ = y+g.uniform(-12, 12)
        if abs(x_-RIO(y_)) > 32: torre(x_, y_, g.uniform(20, 34), g.uniform(20, 30), max(16, g.normal(74, 34)*(1.25 if abs(x_) < 160 else .9)), int(g.integers(1e6)), int(g.integers(3)), g.uniform(-.15, .15), 0., .55, g.uniform(.3, .8), 5.4, 5.2, 'FD' if x_ < 0 else 'FE')
print('torres', round(time.time()-t0), flush=True)
# ---------- chão, rio, mar e o farol de antes ----------
def solo(x, y): m = abs(x-RIO(y))-15.5; return -1.6+2.6*suave_(m/7)+.5*math.sin(x*.11+y*.07)*min(1, max(0, m/10))+.4*math.sin(x*.31-y*.23)*min(1, max(0, m/10))
suave_ = lambda u: (lambda v: v*v*(3-2*v))(max(0., min(1., u))); solo_ = solo
def margem(x, y): return RIO(y)-15.5-x   # metros para dentro da margem esquerda
def zona(x, y): d = margem(x, y); return suave_((y-50)/14)*suave_((126-y)/14)*suave_((d+3)/3)
def solo(x, y): w = zona(x, y); return solo_(x, y) if w <= 0 else (1-w)*solo_(x, y)+w*(float(np.interp(margem(x, y), (-3, 0, 2.6, 4.2, 6, 10, 14, 40), (-1.6, -.95, -.52, -.30, -.12, .22, .42, .46)))+.035*math.sin(x*.9+y*.4))
ce.terreno(solo, MT['relva'], (-420, 420), (-60, 960), (300, 360), nome='chao_c'); ce.malha('rio', [(-460, -70, -.35), (460, -70, -.35), (460, 975, -.35), (-460, 975, -.35)], [(0, 1, 2, 3)], MT['agua']); ce.malha('mar_c', [(-3000, 940, -.6), (3000, 940, -.6), (3000, 6000, -.6), (-3000, 6000, -.6)], [(0, 1, 2, 3)], MT['agua'])
b = B(); FX, FY = 13., 1240.; [b.rolo('novo', (FX, FY, z), (FX, FY, z+9), 8.4-z*.085, 18, hx('#c8503c' if i % 2 else '#efe8d8'), 8.4-(z+9)*.085) for i, z in enumerate(np.arange(0, 63, 9.))]; b.rolo('ferro', (FX, FY, 63), (FX, FY, 71), 4., 14, 1.); b.rolo('novo', (FX, FY, 71), (FX, FY, 77), 5., 14, hx('#c8503c'), .4); b.rolo('pedra', (FX, FY, -6), (FX, FY, 2.), 24, 20, 1., 16); b.obj('farol_c'); poe_ = [ce.terreno(lambda x, y: -14+120*math.exp(-((x-420)/330)**2-((y-1900)/200)**2)+88*math.exp(-((x+360)/360)**2-((y-1950)/200)**2), MT['relva'], (-1500, 1500), (1500, 2300), (80, 40), nome='serra')]
n = 5200; x = g.uniform(-330, 330, n); y = 40+880*g.random(n)**1.35; ok = np.array([abs(a-RIO(b_))-15.5 > 3.5 and not any(abs(a-t[0]) < t[2]*.62 and abs(b_-t[1]) < t[3]*.62 for t in TORRES) for a, b_ in zip(x, y)]); x, y = x[ok], y[ok]; planta(ARVS, [(a, b_, solo(a, b_)-.1) for a, b_ in zip(x, y)], np.tile((0, 0, 1.), (len(x), 1))+g.normal(0, .05, (len(x), 3)), g.uniform(.6, 1.6, len(x)))
n = 5200; y = 40+560*g.random(n)**1.3; la = g.choice([-1, 1], n); x = np.array([RIO(q) for q in y])+la*(15.5+g.exponential(5., n)+2.2); planta(HERA, [(a, b_, solo(a, b_)) for a, b_ in zip(x, y)], np.tile((0, 0, 1.), (n, 1)), g.uniform(1.1, 3.2, n))
# ---------- viaduto partido, com carro parado na beira ----------
def pista(P0, P1, larg, zq, sem, ponta=0.):
    """trecho de viaduto: tabuleiro, mureta, pilares e hera pendurada; ponta = quanto a última laje caiu"""
    g = RND(sem); P0, P1 = V(P0), V(P1); d = (P1-P0); L = d.length; d.normalize(); s_ = V((-d.y, d.x, 0)).normalized(); n = int(L/6); b = B(); Q_ = lambda u, w_, z: P0+d*u+s_*w_+V((0, 0, z))
    for i in range(n):
        u0, u1 = i*L/n, (i+1)*L/n-.06; cai = -ponta*max(0, i-n+3)**1.6; b.poe('asf', [Q_(u0, -larg/2, cai), Q_(u1, -larg/2, cai-ponta*.5*(i > n-3)), Q_(u1, larg/2, cai-ponta*.5*(i > n-3)), Q_(u0, larg/2, cai)], [(0, 1, 2, 3)], 2.3); b.poe('muro_a', [Q_(u, w_, z+cai) for u in (u0, u1) for w_, z in ((-larg/2, -.02), (-larg/2-.35, .0), (-larg/2-.35, -1.5), (-larg*.3, -2.6), (larg*.3, -2.6), (larg/2+.35, -1.5), (larg/2+.35, 0), (larg/2, -.02))], [(j, j+1, j+9, j+8) for j in range(7)], 1.9)
        for l in (-1, 1): g.random() < .86 and b.poe('muro_a', [Q_(u, l*(larg/2+q), z+cai) for u in (u0+.1, u1-.1) for q, z in ((-.05, 0), (-.05, 1.), (.28, 1.), (.28, 0))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (0, 3, 2, 1), (4, 5, 6, 7)], g.uniform(1.9, 2.4))
        if i % 5 == 2: p = Q_((u0+u1)/2, 0, 0); b.rolo('muro_a', (p.x, p.y, -3), (p.x, p.y, p.z-2.5), 1.35, 14, 1.6); b.caixa('muro_a', (p.x-larg*.32, p.y-1.2, p.z-4.), (p.x+larg*.32, p.y+1.2, p.z-2.4), 1.7)
    [b.rolo('ferro', Q_(L-.2, w_, -ponta*3**1.6-.3), Q_(L+g.uniform(.6, 2.2), w_+g.normal(0, .3), -ponta*3**1.6-.4-g.uniform(.3, 1.8)), .05, 5, 1.2) for w_ in np.linspace(-larg*.45, larg*.45, 16)]; b.obj('pista'); hp, hn, ht = [], [], []
    for l in (-1, 1):
        for _ in range(int(L*.62)): # franja de hera
            u = g.uniform(0, L); h_ = g.exponential(3.2)+.8; m = int(h_*3.4)+1; i = u/L*n; ca = -ponta*max(0, i-n+3)**1.6
            for v in g.random(m): hp.append(tuple(Q_(u+g.normal(0, .5*(1-v*.5)), l*(larg/2+.45+g.uniform(0, .3)), .9-h_*v+ca))); hn.append(tuple(s_*l+V((g.normal(0, .3), g.normal(0, .3), .3)))); ht.append(g.uniform(.5, .95)*(1.1-.4*v))
    for _ in range(int(L*larg*.075)): u = g.uniform(0, L*.96); hp.append(tuple(Q_(u, (g.random()**.4*g.choice([-1, 1]))*larg*.48, -ponta*max(0, u/L*n-n+3)**1.6))); hn.append((0, 0, 1)); ht.append(g.uniform(.35, .8))
    planta(HERA, hp, hn, ht); m = int(L*.16); planta(ARVS, [tuple(Q_(g.uniform(2, L*.9), g.choice([-1, 1])*larg*g.uniform(.25, .42), -.1)) for _ in range(m)], [(0, 0, 1)]*m, g.uniform(.22, .5, m)); return Q_, d
QA_, dA = pista((-96, 112, 63), (-6.5, 118, 61), 13, 0, 51, .50); QB_, dB = pista((104, 115, 60), (24.5, 119.5, 61), 13, 0, 52, .70); carros = []
for Q_, d_, L in ((QA_, dA, ((62, -3., .2, 0, 0), (74, 2.4, -.3, 1, 0), (82.5, -2.2, .1, 2, .16), (50, 3., .5, 3, 0), (40, -3, 0, 4, 0))), (QB_, dB, ((60., 2.8, .3, 1, 0), (48, -2.4, -.2, 3, 0), (66.5, -2., .12, 4, .24)))): [carros.append(d9.por(d9.KIT['carro'][m], Q_(u, w_, -.02-(1.3 if q else 0)), (0, q, math.atan2(d_.y, d_.x)+a), 1.35)) for u, w_, a, m, q in L]
for _ in range(60): y = g.uniform(120, 420); l = g.choice([-1, 1]); x = RIO(y)+l*g.uniform(11, 21); d9.por(d9.KIT['carro'][int(g.integers(len(d9.KIT['carro'])))], (x, y, solo(x, y)+g.uniform(-.3, .1)), (g.normal(0, .08), g.normal(0, .08), g.uniform(0, 6)), 1.15)
# cachoeira: a água da chuva ainda desce pelo prédio partido
CX, CY, CZ = 40.5, 130.4, 96.; nz_, nx_ = 40, 6
b = B(); b.caixa('oco', (CX-3.6, CY-.10, CZ-.3), (CX+4.4, CY+.3, CZ+6.4)); b.caixa('laje', (CX-4.4, CY-2.6, CZ-.9), (CX+5.2, CY+.4, CZ-.15), 1.1); b.caixa('laje', (CX-4.8, CY-1.0, CZ+6.2), (CX+5.6, CY+.4, CZ+6.9), 1.1); [b.caixa('muro_a', (x_, CY-.6, CZ-.3), (x_+.8, CY+.3, CZ+6.4), .9) for x_ in (CX-4.2, CX+4.2)]; [b.rolo('acov', (x_, CY-.3, CZ+6.4), (x_+g.normal(0, .5), CY-1.6, CZ+6.2-g.uniform(.6, 2.)), .07, 5, 1.2) for x_ in np.arange(CX-3.8, CX+5, .9)]; b.obj('boca_da_queda'); m = 60; planta(HERA, np.stack([CX+g.choice([-1, 1], m)*g.uniform(3.2, 5.8, m), CY-g.uniform(.3, 1.2, m), CZ-g.exponential(4., m)+1], -1), np.tile((0, -1, .3), (m, 1)), g.uniform(.7, 1.3, m))
for k_, (dx, la, rec) in enumerate(((0, 3.6, 0), (.5, 2.4, .5), (-.6, 1.5, 1.0))): vs = [(CX+dx+(i/nx_-.5)*la*(1+.5*(j/nz_)), CY-rec-3.2*(j/nz_)**.5-.25*math.sin(i/nx_*PI), CZ*(1-(j/nz_)**1.35)) for j in range(nz_+1) for i in range(nx_+1)]; ce.malha('cachoeira', vs, [(j*(nx_+1)+i, j*(nx_+1)+i+1, (j+1)*(nx_+1)+i+1, (j+1)*(nx_+1)+i) for j in range(nz_) for i in range(nx_)], MT['queda'], [(i/nx_+k_*.37*0, (1-j/nz_)*4+k_*1.3) for j in range(nz_+1) for i in range(nx_+1)])
def limpa_zona(D_): # tira do caminho dos bichos o que a sorte plantou ali (some debaixo do chão: assim o acaso do resto da cidade não muda)
    P, N_, T = (np.concatenate(x) for x in D_); m = np.array([zona(p[0], p[1]) > .15 and margem(p[0], p[1]) < 19.5 and p[2] < 3.2 for p in P]); P[m] = (0, 0, -90); return P, N_, T
print('chão', round(time.time()-t0), 'hera', semeia('tufo', *limpa_zona(HERA), g, 'hera'), 'árvores', semeia('arvore', *limpa_zona(ARVS), g), flush=True)
# ---------- o teto de Doca 9 visto de cima: remendo de chapa que o mato cobriu ----------
def teto_z(x, y): return Z0-.012*x*x*.35-.05*max(0, y)*.6-.02*max(0, -y-1)**1.2
b = B(); g = RND(12); n = 30; an = np.sort((np.arange(n)+g.uniform(-.36, .36, n))/n*2*PI); ra = .52*(1+.12*np.sin(an*2+.6)+.11*np.sin(an*3+2)+.16*np.where(np.arange(n) % 2, 1, -.5)*g.uniform(.1, 1.2, n)); RB = [(math.cos(a)*q, math.sin(a)*q) for a, q in zip(an, ra)]; BEIRA = 3.0; g = RND(14); pz = {}
for i, x in enumerate(np.arange(-15, 15, 2.05)):
    for j, y in enumerate(np.arange(-8.4, 4., 1.9)):
        w_, h_ = g.uniform(2.05, 2.55), g.uniform(2.0, 2.5)
        if x < .95 and x+w_ > -.95 and y < .95 and y+h_ > -.95: continue
        cy_ = y+h_/2; t_ = ('t1', 't2', 't3', 't4', 't1')[int(g.integers(5))]; z = teto_z(x+w_/2, cy_)+.018*((i+2*j) % 4)-.05; ax = -.03 if cy_ < 2 else -g.uniform(.1, .34); b.caixa(t_, (x, y, z-.03), (x+w_, y+h_, z), g.uniform(.8, 1.12), (ax, g.normal(0, .012), g.normal(0, .02))); cy_ < 2 and [b.rolo('acov', (x+k, y+q, z-.02), (x+k, y+q, z+.035), .042, 8, 1.3) for k in (.2, w_-.3) for q in (.2, h_-.3)]
z = Z0-.005; quad_ = lambda a, L: (lambda c, s, k: (c*k, s*k))(math.cos(a), math.sin(a), L/max(abs(math.cos(a)), abs(math.sin(a)))); P = [(x, y, z+.10+.05*math.sin(i*1.9)) for i, (x, y) in enumerate(RB)]+[(x*1.24, y*1.24, z+.008) for x, y in RB]+[(*quad_(a, 1.28), z) for a in an]; b.poe('t4', P, [(k*n+i, (k+1)*n+i, (k+1)*n+(i+1) % n, k*n+(i+1) % n) for k in (0, 1) for i in range(n)], 1.); b.poe('breu', [(x, y, z+.10+.05*math.sin(i*1.9)) for i, (x, y) in enumerate(RB)]+[(x*1.02, y*1.02, z-1.6) for x, y in RB], [(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)], 1.)
[b.rolo('acov', (x, y, Z0-.01), (x, y, Z0+.045), .036, 8, 1.4) for a in range(16) for x, y in (quad_(a/16*2*PI+.1, 1.17),)]; [b.caixa('acov', (x-.07, -9, teto_z(x, 0)-.02), (x+.07, 3.3+g.uniform(-.5, .4), teto_z(x, 0)+.07), 1.) for x in (-5.2, -2.45, 2.7, 6.4)]
[b.rolo('acov', (x, 3.0+g.uniform(-.3, .3), teto_z(x, 3)-.1), (x+g.normal(0, .3), 4.4+g.uniform(0, .8), teto_z(x, 3)-g.uniform(.0, .7)), .035, 6, 1.2) for x in np.arange(-7, 8, 1.25)]; b.obj('teto_c')
def livre(x, y, r=.80): return math.hypot(x, y) > r and not (abs(x+.15) < .75 and -3.2 < y < 0) and not (abs(x+.37) < 1.7 and 1.15 < y < 2.35)
def salpica(n, x, y, junto=(), forca=1.):
    """mato em manchas: nasce nas frestas e em volta dos pontos em `junto`, não espalhado por igual"""
    L = []
    while len(L) < n:
        a, c = g.uniform(*x), g.uniform(*y); q = .03+.45*max(0, math.sin(a*1.7+1.1)*math.sin(c*1.9+.4))+1.1*max([0.]+[math.exp(-((a-u)**2+(c-v)**2)/r_**2) for u, v, r_ in junto])+.35*(c > 2.2)
        if g.random() < q*forca and livre(a, c): L.append((a, c, teto_z(a, c)+.02))
    return np.array(L)
MANCHA = ((-1.75, .7, .45), (1.75, 1.0, .5), (-2.6, -1., .7), (2.3, -.7, .6), (.2, 2.9, .55), (-1.4, 2.8, .7), (1.9, 2.7, .7), (-.92, .35, .22), (.95, .25, .22)); p = salpica(560, (-6, 6), (-3.4, 3.4), MANCHA, .62); semeia('capim', p, np.tile((0, 0, 1.), (len(p), 1))+g.normal(0, .12, (len(p), 3)), g.uniform(.35, .95, len(p)), g); p = salpica(120, (-4.6, 4.6), (-2.6, 3.3), MANCHA, .7); semeia('flor', p, np.tile((0, 0, 1.), (len(p), 1))+g.normal(0, .15, (len(p), 3)), g.uniform(.45, .85, len(p)), g)
p = salpica(300, (-7, 7), (-3., 3.4), MANCHA, .7); mt_ = MOLDE['tufo']; semeia('tufo', p, np.tile((0, 0, 1.), (len(p), 1))+g.normal(0, .2, (len(p), 3)), g.uniform(.14, .34, len(p)), g, 'trevo')
im = Image.new('RGBA', (1500, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.text((750, 230), 'DOCA 9', font=ce.fonte(330), fill='#efe4cc', anchor='mm'); px = np.asarray(im).copy(); q_ = RND(2); ru = np.asarray(Image.fromarray((q_.random((34, 110))*255).astype('uint8')).resize((1500, 460), Image.BICUBIC)); px[..., 3] = (px[..., 3]*(ru > 84)).astype('uint8'); decalque('doca9_teto', Image.fromarray(px), [(-1.92, 1.42, teto_z(0, 1.4)+.085), (1.18, 1.42, teto_z(0, 1.4)+.085), (1.18, 2.40, teto_z(0, 2.4)+.085), (-1.92, 2.40, teto_z(0, 2.4)+.085)]); print('teto', round(time.time()-t0), flush=True)
# ---------- os bichos que voltaram ----------
def apaga(m, cor): t = m.node_tree; d = t.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = LINc(cor); t.links.new(d.outputs[0], next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL').inputs[0])
[apaga(MT[k], c) for k, c in (('farol', '#8a9488'), ('verm', '#6a2a22'), ('lamp', '#8a8674'), ('jan', '#4a5a58')) if k in MT]   # farol nenhum fica aceso oitenta anos
import manada as MN; g = RND(77); a_ = vl.aovs.add(); a_.name = 'mexe'; a_.type = 'COLOR'; CHAO_ = bpy.data.objects['chao_c']; bpy.context.view_layer.update()
def piso(x, y): ok, p, *_ = CHAO_.ray_cast((x, y, 60), (0, 0, -1)); return p.z if ok else solo(x, y)
import cavalo_real as CR; CAV = [CR.Cavalo3D(p, i, k) for i, (p, k) in enumerate((('alazao', 1.03), ('tordilho', 1.), ('baio', 1.02), ('pampa', .98), ('preto', 1.04), ('palomino', .99), ('baio', .97), ('alazao', .70)))]; print('cavalos', round(time.time()-t0), flush=True)
import bichos3d as B3; CER = [B3.Cervo3D('macho', 0), B3.Cervo3D('femea', 1), B3.Cervo3D('filhote', 2), B3.Cervo3D('femea', 3)]; CAP = [B3.Capivara3D(0), B3.Capivara3D(1, .94)]+[B3.Capivara3D(i, k) for i, k in ((2, .50), (3, .46), (4, .52))]; ZR = -.35; AGUA = MN.Respingos(ZR); print('bichos', round(time.time()-t0), flush=True)
SOLTOS = CAV+CER+CAP; [b_.mostra(False) for b_ in SOLTOS]; AGUA.mostra(False)
def sorteia(n, dens): # pontos na praia e na rua: dens(margem, x, y) diz a chance
    L = []
    while len(L) < n:
        y = 54+66*g.random()**1.25; d = g.uniform(3.4, 19.5); x = RIO(y)-15.5-d
        if g.random() < dens(d, x, y): L.append((x, y, piso(x, y)-.02))
    return np.array(L)
TR = lambda x, y: math.exp(-((margem(x, y)-11.2-.9*math.sin(y*.12))/1.25)**2)   # trilha gasta por onde os cervos passam
man = lambda x, y: .5+.5*math.sin(x*.8+1.3*math.sin(y*.35))*math.sin(y*.55+.7*math.sin(x*.6))
p = sorteia(15000, lambda d, x, y: (.10+.90*man(x, y)**1.5)*suave_((d-4.6-1.3*(y < 77))/1.6)*(1-.93*TR(x, y))); semeia('capim', p, np.tile((0, 0, 1.), (len(p), 1))+g.normal(0, .12, (len(p), 3)), g.uniform(.45, 1.25, len(p)), g, 'mato'); p = sorteia(1500, lambda d, x, y: man(x+2, y)**3*suave_((d-6)/2)*(1-TR(x, y))); semeia('flor', p, np.tile((0, 0, 1.), (len(p), 1))+g.normal(0, .15, (len(p), 3)), g.uniform(.5, .95, len(p)), g, 'florzinha'); p = sorteia(420, lambda d, x, y: man(x-1, y+3)**4*suave_((d-7)/2)*(1-min(1, 1.6*TR(x, y)))); semeia('tufo', p, np.tile((0, 0, 1.), (len(p), 1))+g.normal(0, .2, (len(p), 3)), g.uniform(.35, .85, len(p)), g, 'moita')
p = np.array([(a, c_, piso(a, c_)-.02) for a, c_ in zip(-9.6+g.normal(0, 1.5, 900), 73.4+g.normal(0, 1.5, 900)) if math.hypot(a+9.1, c_-71.1) > .9]); semeia('capim', p, np.tile((0, 0, 1.), (len(p), 1))+g.normal(0, .15, (len(p), 3)), g.uniform(.3, .75, len(p)), g, 'mato_perto')
q_ = np.stack([RIO(67.)-15.5-g.uniform(6.6, 12., 2600), g.uniform(62.5, 74., 2600)], 1); p = np.array([(a, c_, piso(a, c_)-.02) for a, c_ in q_]); semeia('capim', p, np.tile((0, 0, 1.), (len(p), 1))+g.normal(0, .13, (len(p), 3)), g.uniform(.45, 1., len(p)), g, 'mato_beira')
b = B() # lajes de asfalto que a grama partiu, e pedra de rio na beira
for _ in range(120):
    y = g.uniform(56, 118); d = g.uniform(8.5, 18); x = RIO(y)-15.5-d; w_ = g.uniform(.7, 1.9); h_ = g.uniform(.7, 1.9); z = piso(x, y)+.015; an = np.sort(g.uniform(0, 2*PI, 7)); P = [(x+math.cos(a)*w_*.6, y+math.sin(a)*h_*.6) for a in an]; b.poe('asf', [(u, v, piso(u, v)+.022) for u, v in P]+[(u, v, piso(u, v)-.2) for u, v in P], [tuple(range(7))]+[(i, (i+1) % 7, (i+1) % 7+7, i+7) for i in range(7)], g.uniform(1., 1.5))
from mathutils import noise as nz_m
def seixo(b, x, y, r_, c): # pedra rolada: esfera amassada, lisa, meio enterrada
    o = V((g.uniform(0, 50), g.uniform(0, 50), 0)); e_ = V((1, g.uniform(.65, 1.), g.uniform(.45, .7))); a = g.uniform(0, 6); m, q = 9, 14; P = []
    for i in range(m+1):
        for j in range(q): t_, f_ = PI*i/m, 2*PI*j/q; v = V((math.sin(t_)*math.cos(f_), math.sin(t_)*math.sin(f_), math.cos(t_))); v = v*(1+.30*nz_m.noise(v*1.1+o)+.10*nz_m.noise(v*2.7+o)); P.append(V((x, y, piso(x, y)+r_*.12))+Matrix.Rotation(a, 3, 'Z')@V((v.x*e_.x, v.y*e_.y, v.z*e_.z))*r_)
    b.poe('pedra', P, [(i*q+j, (i+1)*q+j, (i+1)*q+(j+1) % q, i*q+(j+1) % q) for i in range(m) for j in range(q)], c)
n_ = 0
while n_ < 240:
    y = g.uniform(56, 118); d = 3.3+g.exponential(1.3); r_ = g.uniform(.04, .17)*(1 if g.random() < .9 else 2.2)
    if y < 77 and (abs(d-5.3) < .75+r_ or (y < 67.5 and d < 6.5)): continue
    seixo(b, RIO(y)-15.5-d, y, r_, g.uniform(.7, 1.2)); n_ += 1
b.obj('chao_da_rua'); X_ = np.linspace(1.6, 8.8, 40); Y_ = np.linspace(54, 122, 200) # faixa de areia molhada na beira
MT['areia_r'] = ce.pinta('areia_r', ('#5f5140', '#7f6c50', '#a18c68', '#bba67e'), .9, relevo=.35); ce.malha('areia', [(RIO(y)-15.5-d-.5*math.sin(y*.9)-.3*math.sin(y*2.3+1), y, piso(RIO(y)-15.5-d-.5*math.sin(y*.9)-.3*math.sin(y*2.3+1), y)+.03-.13*max(0, (d-7.6)/1.2)) for y in Y_ for d in X_], [(j*40+i, j*40+i+1, (j+1)*40+i+1, (j+1)*40+i) for j in range(199) for i in range(39)], MT['areia_r']); hp, hn, ht = [], [], []
for x, y, a, m in ((-18.9, 86.5, 1.40, 0), (-18.6, 75.5, 1.15, 2), (-17.6, 105.5, 2.0, 3), (-17.2, 97., 1.0, 1), (-12.2, 63.0, .9, 4)): # carros parados há oitenta anos: roda afundada, hera por cima
    d9.por(d9.KIT['carro'][m % len(d9.KIT['carro'])], (x, y, piso(x, y)-.22), (g.normal(0, .03), g.normal(0, .04), a), 1.2)
    for _ in range(150): u, v = g.uniform(-2.2, 2.2), g.uniform(-.95, .95); h_ = (1.15 if abs(u) < 1.0 else .78)*(1 if abs(v) < .7 else g.random()); q = V((x, y, 0))+Matrix.Rotation(a, 3, 'Z')@V((u, v, 0)); hp.append((q.x, q.y, piso(x, y)+h_-.12)); hn.append((v*.6, 0, 1)); ht.append(g.uniform(.22, .5)*(1 if g.random() < .55 else .01))
semeia('tufo', hp, hn, ht, g, 'hera_carro'); print('praia', round(time.time()-t0), flush=True)
[setattr(o, 'hide_render', True) for L_ in MOLDE.values() for M_ in L_ for o in M_]; AVE = [d9.por(d9.m_gaivota(), (0, 0, 0), 0, 1.) for _ in range(16)]
# ---------- o Téo ----------
teo = RO.teo_doca(); E9.enferruja(teo, .42); E9.liga_na_luz(); E9.luz_unica(); [setattr(o, 'pass_index', 1) for o in teo.raiz.children_recursive]; IDV = {teo.nome: 1}; SOL = ce.luz((0, 0, 0), '#ffe9bc', 5., tipo='SUN'); SOL.data.angle = .012; CHEIA = ce.luz((0, 0, 0), '#9fd0f0', 1., tipo='SUN'); CHEIA.data.angle = .6; CHEIA.data.use_shadow = False; d9.leve(); print('mundo', round(time.time()-t0), 'objetos', len(sc.objects), flush=True)
# ==== daqui para baixo é relido a cada pedido do servidor ====
CENAS = [('espia', 0, 150), ('cara', 150, 240), ('longe', 240, 336), ('manada', 336, 462), ('galope', 462, 612), ('cervos', 612, 738), ('capivaras', 738, 828), ('escolha', 828, 936)]; LONGE = (0, 0, -400); EF = []; EXTRA = {}; VEL = {}; E1 = open(os.path.join(AQ, 'ep1.py')).read(); exec(compile(AT[AT.index('lim = lambda x: max('):AT.index('def limpa(')], 'antes', 'exec'), globals()); exec(compile(T_[T_.index('def em('):T_.index('EF = []')], 'q', 'exec'), globals())
def base(t, az=-2.72, el=.56):
    CENA_[0] = next(c for c, a, b_ in CENAS if a <= sc.frame_current < b_)
    poe_valor('ferru', .45); poe_valor('queda_t', t)
    d9.nevoa('#a9d3ea', '#dcebc4', 70, 2300, 150.); forca_ceu(.95, 1.); aponta(SOL, az if CENA_[0] in VIVOS and CENA_[0] != 'longe' else -1.95, el, 6.2, '#ffe2a8'); aponta(CHEIA, .6, .7, .9, '#9fd0ff')
    for i, o in enumerate(AVE): h_ = RND(700+i); v = V((2.2, .9, .12)); o.location = V((-17+h_.uniform(-8, 8), 58+h_.uniform(-10, 18), 91+h_.uniform(-4, 9)))+v*t*1.6+V((0, 0, .5*math.sin(t+i))); b_ = math.sin(t*(5.5+h_.random())+i*1.7); o.scale = (2.1, 2.1, 2.1*(1.2+2.4*b_)); o.rotation_euler = (0, .2*math.sin(t+i), math.atan2(v.x, -v.y))
    [b_.mostra(False) for b_ in SOLTOS if b_ not in VIVOS.get(CENA_[0], ())]; AGUA.mostra(CENA_[0] in ('longe', 'manada', 'galope', 'capivaras'))
VIVOS = dict(longe=CAV, manada=CAV, galope=CAV, cervos=CER, capivaras=CAP+CAV[:4]); CENA_ = ['']; EL = math.hypot
def bando(L, y0, v=8.3): # manada que vem do mar para Doca 9 pelo raso do rio: L = (qual, lado, atrás, fase)
    return CR.Tropa([(CAV[i], la, at, fa) for i, la, at, fa in L], lambda d: (RIO(y0-d), y0-d), v, ZR-.13, ZR)
def corre(M, t, fo=1.25, dt=1/30, vapor=.0):
    d = M.v*t; M.quadro(d, M.v*dt); E_ = M.pisadas(d); AGUA.poe(0, [(-h, p, fr, k*fo, s_) for h, p, fr, k, s_ in E_], dt)
    if vapor:
        for i in range(len(M.L)): p, fr = M.onde(i, d); [ef('rolo_vapor', (p[0]-fr[0]*(1.6+1.5*k), p[1]-fr[1]*(1.6+1.5*k), ZR+.35+.25*k), .9+.6*k, vapor*(1-.4*k), i*3+k) for k in range(2)]
def passeia(b_, cam_, t, v, fa=0., dt=1/30, modo='cervo', **k): # anda por um caminho com pata cravada; cam_(s) -> (x, y)
    A = MN.PASSADA[modo]*b_.esc; F = getattr(MN, 'ANDA_'+modo, None) or MN.andar
    def P(t):
        s_ = v*t; p, q = V((*cam_(s_), 0)), V((*cam_(s_+.12), 0)); fr = (q-p).normalized(); z = piso(p.x, p.y); no = V((-fr.y, fr.x, 0)); D_ = F(s_/A+fa, **{c_: (x_(t) if callable(x_) else x_) for c_, x_ in k.items() if c_ in ('pesc', 'cab')})
        for c_, x_ in k.items(): D_[c_] = x_(t) if callable(x_) else x_
        for c_, pe in D_['pes'].items(): q4 = b_.D['frente' if c_[0] == 'f' else 'tras'][4][0]; xl = b_.D['xf' if c_[0] == 'f' else 'xt']*(-1 if c_[1] == 'e' else 1); w_ = p+fr*((q4+pe['u'])*b_.esc)-no*(xl*b_.esc); pe['chao'] = (piso(w_.x, w_.y)-z)/b_.esc
        return dict(pos=(p.x, p.y, z), giro=math.atan2(fr.x, -fr.y), **D_)
    b_.vive(P(t-dt), P(t)); b_.mostra(True); return V(P(t)['pos'])
def anda3d(b_, cam_, t, v, fa=0., dt=1/30, **k): # o mesmo para os bichos de artista: cada pata procura o chão dela
    def P(t):
        s_ = v*t; p, q = V((*cam_(s_), 0)), V((*cam_(s_+.12), 0)); fr = (q-p).normalized(); z = piso(p.x, p.y); no = V((-fr.y, fr.x, 0)); D_ = dict(fi=s_/b_.passada+fa, f=t, **{c_: (x_(t) if callable(x_) else x_) for c_, x_ in k.items()}); D_['chao'] = {}
        for c_, (x_, y_) in b_.pes(D_).items(): w_ = p-fr*y_+no*x_; D_['chao'][c_] = piso(w_.x, w_.y)-z
        return dict(pos=(p.x, p.y, z), giro=math.atan2(fr.x, -fr.y), **D_)
    b_.vive(P(t-dt), P(t)); b_.mostra(True); return V(P(t)['pos'])
def longe(t, T, f, novo): # a mesma tomada de espia, sem corte: a câmera passa por cima dele e mergulha até a manada na avenida alagada
    t5 = t+5.; base(t5); s_ = e(t, 0, 3.3); em(teo, (.02, .06, Z0-1.00), PI-.30, maoEw=(.46, .30, Z0+.15), maoD=(.15, -.27, 1.60), cotE=(-1, .4, -.7), cotD=(1, .1, -.1), dedosE=.45, dedosD=.12, queixo=-.10-.04*math.sin(t5*1.1)+.24*e(t, .1, .9), olhar=.12*math.sin(t5*.7)-.10, cabeca=.03*math.sin(t5*1.3), rosto=dict(boca='o', olho=1.15, sobry=.7), pano=(.13+.04*math.sin(t5*3.1), .10, .06+.03*math.sin(t5*4.3)))
    M = bando(LONGE_, 262.); corre(M, t+.6, .15+.95*e(t, .1, 1.6)); p, fr = M.onde(2, 8.3*(t+.6)); AGUA.mostra(t > .3); d0 = V((-.72, -2.45, Z0+2.30)); d1 = V((-.20, -1.55, Z0+2.45)); de = d0.lerp(d1, s_); r0 = (V((1.1, 20, Z0-1.6))-d0).normalized(); r1 = (V((p[0], p[1]+4, 11))-d1).normalized()
    mira(de, de+r0.lerp(r1, s_).normalized()*30, 19.5*(105/19.5)**e(t, .0, 3.6), 0., '#fff0d4', (-.72, -.10, .70), .62); EXTRA['ganho'] = 1.; EXTRA['raios'] = .9-.4*s_; [ef('rolo_vapor', (CX+3*math.sin(t5*.5+i*2), CY-4, 4+i*3.2), 5.5+i*.6, .30, i) for i in range(4)]; ef('polen', 1., t5)
LONGE_ = ((0, 0., 0., .0), (1, 2.6, 2.2, .37), (2, -2.4, 3.4, .71), (3, 4.6, 5.0, .15), (4, .6, 6.2, .52), (5, -4.4, 7.3, .88), (6, 2.6, 9.6, .29), (7, -1.2, 8.4, .6))
def manada(t, T, f, novo): # câmera no raso, recuando; a manada chega e passa dos dois lados
    base(t, -3.0); corre(bando(MAN_, 121.5), t, 1.35, vapor=.16); y = 97.5-3.4*t; de = V((RIO(y)+.1, y, ZR+mix(.62, .95, e(t, 1., 4.)))); mira(de, de+V((.0, 10, mix(1.55, 1.15, e(t, 0, 4)))), 25., .02*math.sin(t*2.3), '#fff0d4', (-.72, -.10, .70), .62); EXTRA['raios'] = .7; ef('polen', .5, t)
MAN_ = ((0, -1.75, 0., .0), (4, 1.95, 1.3, .37), (1, -3.9, 2.7, .71), (3, 4.2, 3.7, .15), (5, -1.9, 5.3, .52), (2, 1.8, 6.1, .88), (6, 4.6, 8.3, .29), (7, -3.7, 6.9, .6))
def galope(t, T, f, novo): # travelling ao lado, do casco na água até a cabeça de quem lidera; o tempo corre a 3/4
    k = .78; base(t, -3.0); M = bando(GAL_, 179.); corre(M, t*k, 1.35, k/30, .12); p, fr = M.onde(0, M.v*t*k); p = V((p[0], p[1], ZR)); u = e(t, .2, 4.6)
    de = p+v3((-6.5, 2.2, .50), (-4.9, -6.2, 1.45), u); al = p+v3((1.0, -.15, 1.60), (.7, .5, 1.85), u); mira(de, al, mix(25, 27, u), 0., '#fff0d4', (-.72, -.10, .70), .62); EXTRA['raios'] = .5; ef('polen', .4, t)
GAL_ = ((5, 0., 0., .0), (4, 2.3, 1.6, .37), (0, 4.4, -.4, .71), (1, .3, 4.3, .22), (3, 2.7, 5.9, .52), (2, 5.0, 4.0, .88), (7, 6.4, 2.2, .3), (6, 1.0, 8.8, .6))
def cervos(t, T, f, novo): # família de cervos na rua que virou mato
    base(t); c_ = lambda la, y0: (lambda s_: (RIO(y0-s_)-15.5-11.2-.9*math.sin((y0-s_)*.12)+la, y0-s_)); olha = e(t, 1.8, 2.9)
    anda3d(CER[0], c_(0., 80.3), t+1, .74, 0., vira=lambda t_: .75*e(t_-1, 1.8, 2.9), pesc=lambda t_: -.16+.20*e(t_-1, 1.5, 2.6), orelha=lambda t_: e(t_-1, 1.7, 2.3)*math.sin(t_*2.1)); anda3d(CER[1], c_(2.5, 84.0), t+1, .70, .4, vira=lambda t_: -.25*math.sin(t_*.8), pesc=lambda t_: -.30+.12*math.sin(t_*.9)); anda3d(CER[2], c_(1.35, 81.7), t+1, .73, .2, vira=lambda t_: .35*math.sin(t_*1.3), pesc=-.05); anda3d(CER[3], c_(-1.9, 85.4), t+1, .71, .7, vira=.1, pesc=-.22)
    de = V((-8.7, 71.0, piso(-8.7, 71.0)+.62)).lerp(V((-9.0, 69.7, piso(-9.0, 69.7)+1.0)), e(t, 0, 4.4)); mira(de, V((-14.05, 80.6, 1.80)).lerp(V((-14.10, 79.2, 1.72)), e(t, 0, 4.4)), 36., 0., '#fff0d4', (-.72, -.10, .70), .62); EXTRA['raios'] = .9; EXTRA['foco'] = (9., .35); ef('polen', 1., t)
def capivaras(t, T, f, novo): # fila de capivaras na beira, vista de lado: de frente o olho dela some (ele fica na lateral da cabeça)
    base(t, 2.55, 1.02); corre(bando(LONGE_[:4], 168.), t, 1.6); c_ = lambda la, y0: (lambda s_: (RIO(y0-s_)-15.5-5.3+la, y0-s_))
    for i, (b_, la, y0, v, fa) in enumerate(((CAP[0], 0., 68.2, .40, 0.), (CAP[2], .78, 68.75, .40, .3), (CAP[3], .10, 69.42, .40, .8), (CAP[4], .42, 70.02, .40, .55), (CAP[1], -.55, 71.0, .40, .4))): anda3d(b_, c_(la, y0), t+1, v, fa, vira=lambda t_, i=i: .22+.20*math.sin(t_*.9+i*2), pesc=lambda t_, i=i: -.30+.08*math.sin(t_*1.1+i))
    y = 68.2-.40*(t+1); y_ = y-.24; k = e(t, 0, 3.); xb = lambda q: RIO(q)-15.5-5.3; de = V((xb(y_)+2.72-.12*k, y_-1.50+.12*k, ZR+.70)); mira(de, V((xb(y_)+.05, y_+.42, ZR+1.22)), 19.2, 0., '#fff0d4', (.55, -.45, .70), .66); EXTRA['raios'] = .5; EXTRA['foco'] = (3.4, .25); ef('polen', .8, t)
def espia(t, T, f, novo): # a câmera sobe por trás dele e mostra a cidade
    base(t); s_ = e(t, .2, 3.6); giro = PI-.30; em(teo, (.02, .06, Z0-1.00), giro, maoEw=(.46, .30, Z0+.15), maoD=(.15, -.27, 1.60), cotE=(-1, .4, -.7), cotD=(1, .1, -.1), dedosE=.45, dedosD=.12, queixo=-.10-.04*math.sin(t*1.1), olhar=.12*math.sin(t*.7)-.10, cabeca=.03*math.sin(t*1.3), rosto=dict(boca='o', olho=1.15, sobry=.7), pano=(.13+.04*math.sin(t*3.1), .10, .06+.03*math.sin(t*4.3)))
    mira(V((-.62, -1.75, Z0+1.05)).lerp(V((-.72, -2.45, Z0+2.30)), s_), V((.55, 9, Z0+.35)).lerp(V((1.1, 20, Z0-1.6)), s_), 19.5, 0., '#fff0d4', (-.72, -.10, .70), .62); EXTRA['ganho'] = 1.; EXTRA['raios'] = .9; [ef('rolo_vapor', (CX+3*math.sin(t*.5+i*2), CY-4, 4+i*3.2), 5.5+i*.6, .30, i) for i in range(4)]; ef('polen', 1., t)
def cara(t, T, f, novo): # a cabeça sai do buraco, olho apertado e fôlego preso (lá fora o ar mata); aí ele abre os olhos
    base(t); giro = PI-.12; sai = e(t, .10, .85); abre = e(t, 1.25, 1.45); ve = e(t, 1.95, 2.2)*(1-e(t, 2.65, 2.9)); em(teo, (.02, .06, Z0-1.62+.62*sai+.02*math.sin(sai*PI)), giro, maoEw=(.45, .34, Z0+.15), maoDw=(-.45, .36, Z0+.15), cotE=(-1, .3, -.5), cotD=(1, .3, -.5), dedosE=.45, dedosD=.45, queixo=.16*(1-abre)-.12*abre-.10*ve, olhar=(.06-.40*ve)*abre, cabeca=.04*(1-abre), rosto=dict(boca='traco' if t < 1.30 else 'o', olho=.10+1.12*abre, sobr=-.5*(1-abre), sobry=-.25+1.10*abre), pano=(-.13-.04*math.sin(t*3.1), -.10, .06+.03*math.sin(t*4.3))); F_ = V((.02, .06, Z0+.42)); mira(F_+V((.45, 1.75, .02)), F_+V((-.02, 0, .02)), 24., .02, '#fff0d4', (.6, .3, .7), .70); EXTRA['foco'] = (1.8, .5); EXTRA['raios'] = .5; ef('polen', .7, t)
def escolha(t, T, f, novo): # ele se encanta, ouve a batida vindo do buraco, olha para trás, lê o aviso no ar e encara quem assiste; o último quadro congela
    base(t); G_ = PI-.12; sus = e(t, 1.0, 1.12); tras = e(t, 1.40, 1.85)*(1-e(t, 2.15, 2.55)); le = e(t, 2.2, 2.6)*(1-e(t, 3.0, 3.35)); cam_ = e(t, 2.95, 3.35)
    em(teo, (.02, .06, Z0-1.00-.05*sus*(1-e(t, 1.12, 1.6))), G_, maoEw=(.45, .34, Z0+.15), maoDw=(-.45, .36, Z0+.15), cotE=(-1, .3, -.5), cotD=(1, .3, -.5), dedosE=.45+.5*sus, dedosD=.45+.5*sus, queixo=-.10+.05*math.sin(t*1.3)*(1-sus)+.30*tras-.16*le+.08*cam_, olhar=.16*math.sin(t*1.6)*(1-sus)+.95*tras+(-.20+.12*math.sin((t-2.6)*7))*le-.26*cam_, cabeca=.05*math.sin(t*1.1)-.10*tras+.10*cam_, rosto=dict(boca='sorriso' if t < 1.0 else ('o' if t < 3.05 else 'dentes'), olho=1.12+.18*sus-.10*le, sobr=-.55*e(t, 2.95, 3.15), sobry=.55+.45*sus), pano=(-.13-.04*math.sin(t*3.1), -.10, .06+.03*math.sin(t*4.3)))
    F_ = V((.02, .06, Z0+.42)); s_ = e(t, 0, 3.6); de = (F_+V((.80, 2.55, .34))).lerp(F_+V((.58, 2.15, .26)), s_); mira(de, F_+V((-.02, 0, -.30)), 24., .015, '#fff0d4', (.6, .3, .7), .70); EXTRA['foco'] = (de-F_).length, .4; EXTRA['raios'] = .5; ef('polen', .7, t)
FN = {k: globals()[k] for k, *_ in CENAS}
exec(compile(AT[AT.index('def ponto(p)'):AT.index('# ==== fim da parte relida')], 'antes', 'exec'), globals())
# ==== fim da parte relida ====
if SERV:
    os.makedirs(PA+'/fila', exist_ok=True); print('pronto', flush=True)
    while True:
        L = sorted(x for x in os.listdir(PA+'/fila') if not x.endswith('.t'))
        if 'sair' in L: break
        if not L: time.sleep(.3); continue
        try: p_ = open(PA+'/fila/'+L[0]).read().split(); os.remove(PA+'/fila/'+L[0])
        except (FileNotFoundError, IndexError): continue
        try: x_ = open(os.path.join(AQ, 'cidade_verde.py')).read(); exec(compile(x_[x_.index('\n# ==== daqui'):x_.index('\n# ==== fim da')], 'verde', 'exec'), globals()); roda(p_[0], *[int(x) for x in p_[1:]]); print('FEITO', p_[1:], flush=True)
        except Exception: traceback.print_exc(); sys.stderr.flush(); print('ERRO', flush=True)
else: roda(PA, *[int(x) for x in ARGS])
