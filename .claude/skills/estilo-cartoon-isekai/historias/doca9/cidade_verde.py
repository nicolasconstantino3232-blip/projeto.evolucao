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
    g = RND(sem); b = B(); x0, x1, y0, y1 = -w/2, w/2, -d/2, d/2; pa = ('muro_a', 'acov', 'muro_b')[est]; M_ = Matrix.Translation((cx, cy, 0))@Matrix.Rotation(vira, 4, 'Z')@Matrix.Rotation(tomba, 4, 'Y'); A = int(h/pe); hp, hn, ht = [], [], []; fd = {'F': ((x0, y0), (1, 0), (0, -1), w), 'D': ((x1, y0), (0, 1), (1, 0), d), 'E': ((x0, y1), (0, -1), (-1, 0), d)}; menor = A; fa = g.uniform(0, 6, 4); q0 = g.uniform(.86, 1.10)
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
    zt = menor*pe; b.caixa('sujo', (x0+4.2, y0+4.2, 0), (x1-4.2, y1-.3, zt-.3), .5); b.caixa('laje', (x0+.02, y0+.02, zt-.35), (x1-.02, y1, zt+.02), 1.); [b.caixa(pa, a, c, q0*.8) for a, c in (((x0+w*.55, y0+d*.4, zt), (x0+w*.85, y0+d*.75, zt+4.5)), ((x0+w*.15, y0+d*.55, zt), (x0+w*.3, y0+d*.7, zt+2.6)))]
    o = b.obj('torre'); o.matrix_world = M_; m = max(5, int(w*d/26*verde)); ap = np.stack([g.uniform(x0+1, x1-1, m), g.uniform(y0+.8, y1-2, m), np.full(m, zt)], -1); at = g.uniform(.35, .95, m); Rn = np.array(M_.to_3x3()); W_ = lambda X: np.asarray(X, float)@Rn.T+np.array(M_.translation)
    planta(ARVS, W_(ap), np.tile((0, 0, 1.), (m, 1)), at); t_ = max(8, int(w*d/5)); hp += [(g.uniform(x0, x1), g.uniform(y0, y1), zt) for _ in range(t_)]; hn += [(0, 0, 1)]*t_; ht += list(g.uniform(.9, 1.9, t_)); planta(HERA, W_(hp), np.asarray(hn, float)@Rn.T, ht); return o
RIO = lambda y: 7.+9.*math.sin(y*.0052+.5)   # meio da avenida alagada
TORRES = [ # cx, cy, larg, fundo, alt, semente, estilo, vira, tomba, verde, ruína, perto
    (-37, 92, 30, 30, 116, 11, 0, .06, 0., 1.35, .55, True), (45, 84, 28, 28, 101, 12, 2, -.10, .0, 1.3, .6, True), (-29, 158, 26, 30, 137, 13, 1, .0, 0., .9, .5, False), (52, 146, 30, 30, 142, 14, 0, -.05, 0., 1.1, .5, False),
    (47, 214, 24, 26, 152, 15, 1, .0, -.235, .9, .45, False), (-25, 226, 30, 30, 121, 16, 2, .08, 0., 1.1, .5, False), (-70, 152, 30, 28, 92, 17, 2, .1, 0., 1.2, .6, False), (88, 152, 30, 30, 84, 18, 0, -.1, 0., 1.2, .6, False),
    (-72, 205, 34, 30, 168, 19, 0, .0, 0., .8, .4, False), (92, 214, 34, 30, 120, 20, 2, .0, 0., 1., .5, False), (58, 285, 30, 30, 176, 21, 0, -.05, 0., .8, .45, False), (-44, 296, 32, 30, 150, 22, 1, .05, 0., .8, .4, False)]
[torre(*t[:6], est=t[6], vira=t[7], tomba=t[8], verde=t[9], ruina=t[10], perto=t[11]) for t in TORRES]; g = RND(31)
for y in np.arange(345, 900, 44.): # a cidade que continua até sumir no ar
    for x in np.arange(-y*.42-20, y*.42+21, 41.):
        x_ = x+g.uniform(-9, 9); y_ = y+g.uniform(-12, 12)
        if abs(x_-RIO(y_)) > 32: torre(x_, y_, g.uniform(20, 34), g.uniform(20, 30), max(16, g.normal(74, 34)*(1.25 if abs(x_) < 160 else .9)), int(g.integers(1e6)), int(g.integers(3)), g.uniform(-.15, .15), 0., .55, g.uniform(.3, .8), 5.4, 5.2, 'FD' if x_ < 0 else 'FE')
print('torres', round(time.time()-t0), flush=True)
# ---------- chão, rio, mar e o farol de antes ----------
def solo(x, y): m = abs(x-RIO(y))-15.5; return -1.6+2.6*suave_(m/7)+.5*math.sin(x*.11+y*.07)*min(1, max(0, m/10))+.4*math.sin(x*.31-y*.23)*min(1, max(0, m/10))
suave_ = lambda u: (lambda v: v*v*(3-2*v))(max(0., min(1., u)))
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
print('chão', round(time.time()-t0), 'hera', semeia('tufo', *[np.concatenate(x) for x in HERA], g, 'hera'), 'árvores', semeia('arvore', *[np.concatenate(x) for x in ARVS], g), flush=True)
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
[setattr(o, 'hide_render', True) for L_ in MOLDE.values() for M_ in L_ for o in M_]; AVE = [d9.por(d9.m_gaivota(), (0, 0, 0), 0, 1.) for _ in range(16)]
# ---------- o Téo ----------
teo = RO.teo_doca(); E9.enferruja(teo, .42); E9.liga_na_luz(); E9.luz_unica(); [setattr(o, 'pass_index', 1) for o in teo.raiz.children_recursive]; IDV = {teo.nome: 1}; SOL = ce.luz((0, 0, 0), '#ffe9bc', 5., tipo='SUN'); SOL.data.angle = .012; CHEIA = ce.luz((0, 0, 0), '#9fd0f0', 1., tipo='SUN'); CHEIA.data.angle = .6; CHEIA.data.use_shadow = False; d9.leve(); print('mundo', round(time.time()-t0), 'objetos', len(sc.objects), flush=True)
# ==== daqui para baixo é relido a cada pedido do servidor ====
CENAS = [('espia', 0, 150), ('cara', 150, 240)]; LONGE = (0, 0, -400); EF = []; EXTRA = {}; VEL = {}; E1 = open(os.path.join(AQ, 'ep1.py')).read(); exec(compile(AT[AT.index('lim = lambda x: max('):AT.index('def limpa(')], 'antes', 'exec'), globals()); exec(compile(T_[T_.index('def em('):T_.index('EF = []')], 'q', 'exec'), globals())
def base(t):
    poe_valor('ferru', .45); poe_valor('queda_t', t)
    d9.nevoa('#a9d3ea', '#dcebc4', 70, 2300, 150.); forca_ceu(.95, 1.); aponta(SOL, -1.95, .56, 6.2, '#ffe2a8'); aponta(CHEIA, .6, .7, .9, '#9fd0ff')
    for i, o in enumerate(AVE): h_ = RND(700+i); v = V((2.2, .9, .12)); o.location = V((-17+h_.uniform(-8, 8), 58+h_.uniform(-10, 18), 91+h_.uniform(-4, 9)))+v*t*1.6+V((0, 0, .5*math.sin(t+i))); b_ = math.sin(t*(5.5+h_.random())+i*1.7); o.scale = (2.1, 2.1, 2.1*(1.2+2.4*b_)); o.rotation_euler = (0, .2*math.sin(t+i), math.atan2(v.x, -v.y))
def espia(t, T, f, novo): # a câmera sobe por trás dele e mostra a cidade
    base(t); s_ = e(t, .2, 3.6); giro = PI-.30; em(teo, (.02, .06, Z0-1.00), giro, maoEw=(.46, .30, Z0+.15), maoD=(.15, -.27, 1.60), cotE=(-1, .4, -.7), cotD=(1, .1, -.1), dedosE=.45, dedosD=.12, queixo=-.10-.04*math.sin(t*1.1), olhar=.12*math.sin(t*.7)-.10, cabeca=.03*math.sin(t*1.3), rosto=dict(boca='o', olho=1.15, sobry=.7), pano=(.13+.04*math.sin(t*3.1), .10, .06+.03*math.sin(t*4.3)))
    mira(V((-.62, -1.75, Z0+1.05)).lerp(V((-.72, -2.45, Z0+2.30)), s_), V((.55, 9, Z0+.35)).lerp(V((1.1, 20, Z0-1.6)), s_), 19.5, 0., '#fff0d4', (-.72, -.10, .70), .62); EXTRA['ganho'] = 1.; EXTRA['raios'] = .9; [ef('rolo_vapor', (CX+3*math.sin(t*.5+i*2), CY-4, 4+i*3.2), 5.5+i*.6, .30, i) for i in range(4)]; ef('polen', 1., t)
def cara(t, T, f, novo): # o rosto dele, com a cidade atrás da câmera
    base(t); giro = PI-.12; em(teo, (.02, .06, Z0-1.00), giro, maoEw=(.45, .34, Z0+.15), maoDw=(-.45, .36, Z0+.15), cotE=(-1, .3, -.5), cotD=(1, .3, -.5), dedosE=.45, dedosD=.45, queixo=-.12, olhar=.10*math.sin(t*.7), rosto=dict(boca='o', olho=1.22, sobry=.85), pano=(-.13-.04*math.sin(t*3.1), -.10, .06+.03*math.sin(t*4.3))); F_ = V((.02, .06, Z0+.42)); mira(F_+V((.45, 1.75, .02)), F_+V((-.02, 0, .02)), 24., .02, '#fff0d4', (.6, .3, .7), .70); EXTRA['foco'] = (1.8, .5); EXTRA['raios'] = .5; ef('polen', .7, t)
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
