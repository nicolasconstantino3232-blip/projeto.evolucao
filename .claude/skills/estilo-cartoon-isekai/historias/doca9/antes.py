"""ANTES DE TUDO: o prólogo da série, sem carregar a cidade. python antes.py <pasta> <a> <b> [passo] [largura] [amostras]  ·  python antes.py <pasta> servidor (atende <pasta>/fila/*, relendo este arquivo)
porto (o mar que existia) → noite (nove clarões) → seco (o mar ferveu) → obra (a cidade sobe e o céu fecha, e a criança do cachecol envelhece).
O cachecol vermelho passa por todas as épocas e chega ao Téo: é a pista de quem assiste de novo."""
import sys, os, time, json, math, traceback; PA = sys.argv[1]; SERV = sys.argv[2] == 'servidor'; ARGS = sys.argv[2:]; AQ = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['quadros.py', PA, '1', 'rapido']; T_ = open(os.path.join(AQ, 'quadros.py')).read(); exec(compile(T_[:T_.index('# ---------- mundo ----------')], 'quadros', 'exec'), globals()); import floresta as fl
def com_nevoa(s, sh, forca=1.):
    """névoa de duas cores (perto da água e no alto) que muda de cena para cena"""
    d = s.n('ShaderNodeCameraData').outputs['View Distance']; a, z = s.n('ShaderNodeValue', label='ini'), s.n('ShaderNodeValue', label='fim'); c, b = s.n('ShaderNodeRGB', label='cor'), s.n('ShaderNodeRGB', label='baixa'); h = s.n('ShaderNodeValue', label='topo'); h.outputs[0].default_value = 40.
    f = s.conta('POWER', s.n('ShaderNodeMapRange', {0: d, 1: a.outputs[0], 2: z.outputs[0], 3: 0., 4: .97*forca}).outputs[0], .75); al = s.n('ShaderNodeSeparateXYZ', {0: s.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]
    cc = s.mistura(s.conta('POWER', s.n('ShaderNodeMapRange', {0: al, 1: 0., 2: h.outputs[0]}).outputs[0], .6), b.outputs[0], c.outputs[0]); fl.NEVOA.append((c.outputs[0], a.outputs[0], z.outputs[0])); d9.BAIXO.append((b.outputs[0], h.outputs[0]))
    lp = s.n('ShaderNodeLightPath'); lp = s.conta('MAXIMUM', lp.outputs['Is Camera Ray'], lp.outputs['Is Glossy Ray']); return s.n('ShaderNodeMixShader', {0: s.conta('MULTIPLY', f, lp), 1: sh, 2: s.n('ShaderNodeEmission', {0: cc}).outputs[0]}).outputs[0]
d9.com_nevoa = fl.com_nevoa = com_nevoa; limpar(); cam = d9.camera(360, 8); sc = bpy.context.scene; r = sc.render; cam.data.clip_end = 3000; fo = r.image_settings; fo.media_type = 'MULTI_LAYER_IMAGE'; fo.file_format = 'OPEN_EXR_MULTILAYER'; fo.color_depth = '16'; fo.exr_codec = 'DWAA'; vl = sc.view_layers[0]; vl.use_pass_z = True; vl.use_pass_object_index = True; r.use_persistent_data = True
exec(compile(T_[T_.index('def decalque('):T_.index('tapa = ')], 'quadros', 'exec'), globals()); d9.materiais(); d9.kit(); MT = d9.MT; B = d9.Bloco; hx = lambda h, k=1.: tuple(np.array(srgb(h)[:3])*k); RND = np.random.default_rng
def valor(nome): # número que a cena muda sem mexer no material
    g = bpy.data.node_groups.get('v_'+nome) or bpy.data.node_groups.new('v_'+nome, 'ShaderNodeTree')
    if not g.nodes: g.interface.new_socket('v', in_out='OUTPUT', socket_type='NodeSocketFloat'); v = g.nodes.new('ShaderNodeValue'); v.name = 'v'; g.links.new(v.outputs[0], g.nodes.new('NodeGroupOutput').inputs[0])
    return g
def poe_valor(nome, x): bpy.data.node_groups['v_'+nome].nodes['v'].outputs[0].default_value = x
def usa(s, nome): q = s.t.nodes.new('ShaderNodeGroup') if hasattr(s, 't') else s.n('ShaderNodeGroup'); q.node_tree = valor(nome); return q.outputs[0]
def luzinha(nome, cor, chave):
    s = No(nome); return s.fim(s.n('ShaderNodeEmission', {0: s.mistura(1., srgb(cor), s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY'), 1: usa(s, chave)}).outputs[0])
def mar(nome='mar'):
    s = No(nome); p = s.n('ShaderNodeNewGeometry').outputs['Position']; t = usa(s, 'mar_t'); q = lambda e, v: s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeVectorMath', {0: p, 1: e}, operation='MULTIPLY').outputs[0], 1: s.n('ShaderNodeCombineXYZ', {'X': s.conta('MULTIPLY', t, v[0]), 'Y': s.conta('MULTIPLY', t, v[1]), 'Z': s.conta('MULTIPLY', t, v[2])}).outputs[0]}, operation='ADD').outputs[0]
    n1 = s.n('ShaderNodeTexNoise', {'Vector': q((.16, .30, 0), (.10, -.16, .10)), 'Scale': 1., 'Detail': 3.}).outputs[0]; n2 = s.n('ShaderNodeTexNoise', {'Vector': q((.9, 1.7, 0), (-.3, -.5, .35)), 'Scale': 1., 'Detail': 2.}).outputs[0]; al = s.conta('ADD', s.conta('MULTIPLY', n1, 1.6), s.conta('MULTIPLY', n2, .32)); bu = s.n('ShaderNodeBump', {'Height': al, 'Strength': .55, 'Distance': .8}).outputs[0]
    cor = s.rampa(n1, [(.34, srgb('#0d4a63')), (.52, srgb('#17788c')), (.66, srgb('#3fb3b0'))]); es = s.rampa(s.conta('ADD', n1, s.conta('MULTIPLY', n2, .30)), [(.80, (0, 0, 0)), (.83, (1, 1, 1))]); cor = s.mistura(es, cor, srgb('#e6fbf6')); cor = s.mistura(1., cor, s.n('ShaderNodeCombineColor', {0: usa(s, 'mar_l'), 1: usa(s, 'mar_l'), 2: usa(s, 'mar_l')}).outputs[0], 'MULTIPLY')
    fr = s.n('ShaderNodeFresnel', {'IOR': 1.45, 'Normal': bu}).outputs[0]; fr = s.n('ShaderNodeMapRange', {0: fr, 1: 0., 2: .8, 3: .10, 4: .80}).outputs[0]
    return s.fim(com_nevoa(s, s.n('ShaderNodeMixShader', {0: fr, 1: s.n('ShaderNodeBsdfDiffuse', {0: cor, 'Normal': bu}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.95, .98, 1, 1), 'Roughness': .14, 'Normal': bu}).outputs[0]}).outputs[0]))
def rachado(nome, pal, claro=1.):
    """fundo do mar seco: placas de barro que se soltaram, com fresta funda"""
    s = No(nome); p = s.n('ShaderNodeNewGeometry').outputs['Position']; w = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': .5, 'Detail': 4.}).outputs; pp = s.n('ShaderNodeVectorMath', {0: p, 1: s.n('ShaderNodeVectorMath', {0: w[1], 1: (.9, .9, .0)}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0]; v = lambda e: s.n('ShaderNodeTexVoronoi', {'Vector': pp, 'Scale': e}, feature='DISTANCE_TO_EDGE', voronoi_dimensions='2D').outputs[0]; a, b = v(.55), v(1.7)
    k = s.rampa(a, [(.010, (0, 0, 0)), (.050, (1, 1, 1))]); k2 = s.rampa(b, [(.008, (.45, .45, .45)), (.05, (1, 1, 1))]); n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 1.3, 'Detail': 6.}).outputs[0]; c = s.rampa(n, [(.30+.40*i/(len(pal)-1), srgb(h)) for i, h in enumerate(pal)]); c = s.mistura(1., c, k2, 'MULTIPLY'); c = s.mistura(k, srgb('#1a1210'), c)
    al = s.conta('ADD', s.conta('MULTIPLY', s.n('ShaderNodeRGBToBW', {0: k}).outputs[0], .8), s.conta('MULTIPLY', n, .35)); return s.fim(com_nevoa(s, s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': s.n('ShaderNodeBump', {'Height': al, 'Strength': .8, 'Distance': .16}).outputs[0]}).outputs[0]))
valor('mar_t'); valor('mar_l'); valor('noite'); valor('fogo_b'); valor('lamp'); MT.update(novo=ce.liso('novo', '#ffffff'), verniz=ce.liso('verniz', '#ffffff', True, .10), janq=luzinha('janq', '#ffd08a', 'noite'), acesa=luzinha('acesa', '#ffe0a8', 'lamp'), bomba=luzinha('bomba', '#ffe6c0', 'fogo_b'), mar=mar(), cais=d9.metal('cais', 'concrete042c', 5., None, brilho=.08, claro=1.7), pedra=ce.pinta('pedra_cais', ('#6e6a72', '#8f8a8c', '#aea69e', '#c4bcae'), .7, relevo=.5), verde=ce.pinta('morro', ('#2f6a4a', '#4a8a52', '#74a85a', '#9cbf6a'), .06, relevo=.3), barro=rachado('barro', ('#5a4636', '#77603f', '#937a50', '#ab9468')))
# ---------- céus pintados (o mar reflete o mesmo céu que a câmera vê) ----------
from PIL import ImageFilter
CW, CH = 4096, 2048; U = lambda az: (.25+az/(2*PI)) % 1*CW; Vv = lambda el: (.5-el/PI)*CH; cc = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)
def nuvem(im, az, el, t, cores, g, chata=.62):
    """nuvem de desenho: barriga reta, três tons, o claro do lado do sol"""
    x, y = U(az), Vv(el); L = [(g.uniform(-1.5, 1.5), g.uniform(0, .75), g.uniform(.30, .62)) for _ in range(15)]; L = [(a, b*(1-abs(a)/1.7), q*(1-.45*abs(a)/1.6)) for a, b, q in L]
    for c, dx, dy, k in ((cores[0], 0, 0, 1.), (cores[1], .10, .13, .90), (cores[2], .20, .27, .70)):
        m = Image.new('L', (int(t*5), int(t*3)), 0); d = ImageDraw.Draw(m); X, Y = t*2.5, t*2.2; [d.ellipse((X+(a+dx-q*k)*t, Y-(b*chata+dy+q*k*chata*1.2)*t, X+(a+dx+q*k)*t, Y-(b*chata+dy-q*k*chata*1.2)*t), fill=255) for a, b, q in L]; d.rectangle((0, Y+t*.16, t*5, t*3), fill=0); m = m.filter(ImageFilter.GaussianBlur(max(1.2, t*.018))); im.paste(Image.new('RGB', m.size, c), (int(x-X), int(y-Y)), m)
def ceu(nome, topo, meio, hor, embaixo, sol=None, halo='#fff0c8', disco=.022, estrelas=0, nuv=(), veu=0., semente=3):
    el = (.5-(np.arange(CH)+.5)/CH)*PI; a = np.clip(el/(PI/2), 0, 1)[:, None]; c = np.where(a < .16, cc(hor)+(cc(meio)-cc(hor))*(a/.16)**.8, cc(meio)+(cc(topo)-cc(meio))*np.clip((a-.16)/.5, 0, 1)**.7); c = np.where(el[:, None] < 0, cc(embaixo), c); im = np.repeat(c[:, None], CW, 1).astype(np.float32); g = RND(semente); yy, xx = np.mgrid[0:CH, 0:CW]
    if veu: n = sum(np.asarray(Image.fromarray((g.random((h, w))*255).astype('uint8')).resize((CW, CH), Image.BICUBIC), np.float32)/255*k for h, w, k in ((14, 12, .5), (40, 26, .3), (110, 60, .2))); im *= (1-veu*.5+veu*n)[..., None]
    if estrelas:
        for _ in range(estrelas): x, y, q = g.integers(4, CW-4), int(Vv(g.random()**.8*1.35+.03)), g.choice([1, 2, 2, 3]); im[y:y+q, x:x+q] += 190*g.uniform(.3, 1)
    if sol is not None: d = np.hypot((xx-U(sol[0]))*math.cos(sol[1]), yy-Vv(sol[1]))/CW*2*PI; w = sum(k*np.exp(-(d/q)**1.3) for q, k in ((.62, .35), (.22, .45), (.07, .6))); im = im+(cc(halo)-im)*np.clip(w, 0, 1)[..., None]; k = np.clip((disco-d)*CW/2/PI/2, 0, 1)[..., None]; im = im*(1-k)+cc('#fffdf0')*k
    im = Image.fromarray(im.clip(0, 255).astype('uint8')); [nuvem(im, a_, e_, t_, co, g) for a_, e_, t_, co in nuv]; w = bpy.data.worlds.new(nome); w.use_nodes = True; N = w.node_tree.nodes; ti = N.new('ShaderNodeTexEnvironment'); ti.image = pil_img('ceu_'+nome, im); b1 = N['Background']; b2 = N.new('ShaderNodeBackground'); b2.name = 'vista'; lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader'); K = w.node_tree.links; K.new(ti.outputs[0], b1.inputs[0]); K.new(ti.outputs[0], b2.inputs[0]); mm = N.new('ShaderNodeMath'); mm.operation = 'MAXIMUM'; K.new(lp.outputs['Is Camera Ray'], mm.inputs[0]); K.new(lp.outputs['Is Glossy Ray'], mm.inputs[1]); K.new(mm.outputs[0], mx.inputs[0]); K.new(b1.outputs[0], mx.inputs[1]); K.new(b2.outputs[0], mx.inputs[2]); K.new(mx.outputs[0], N['World Output'].inputs[0]); return w
DIA = ('#a9c4dc', '#e4eef4', '#fffdf4'); g = RND(8); NU = [(a, e_, t, DIA) for a, e_, t in ((-.62, .30, 150), (-.28, .52, 190), (.10, .34, 120), (.36, .62, 210), (.72, .40, 150), (1.05, .26, 120), (-1.0, .5, 180), (.02, .15, 60), (.30, .12, 46), (.55, .17, 70), (-.35, .13, 56), (.85, .13, 50), (.16, .85, 230))]
CEU = dict(porto=ceu('porto', '#1f78c4', '#6fbbe6', '#fbeed2', '#2a7f92', (2.55, .7), nuv=NU), noite=ceu('noite', '#070d22', '#12204a', '#2c4676', '#0c1a30', (-1.9, .9), '#9fb8e8', .03, 2600), seco=ceu('seco', '#5f6a48', '#a8a468', '#e6d08c', '#5a4a34', (.35, .34), '#f0e2a0', .03, veu=.75, nuv=[(a, e_, t, ('#8a8258', '#aaa070', '#cbbd88')) for a, e_, t in ((-.42, .62, 170), (.34, .95, 200), (.40, .38, 110), (-.9, .3, 160), (-.1, .24, 60), (.16, .20, 46))]), obra=ceu('obra', '#5f7f9a', '#b4b498', '#f0cf8c', '#5a4a34', None, veu=.35, nuv=[(a, e_, t, ('#a08c72', '#c8b490', '#ecd8ac')) for a, e_, t in ((-.35, .5, 170), (.25, .75, 220), (.1, 1.05, 240), (.5, .35, 150), (-.7, .85, 220))]))
print('céus', round(time.time()-t0), flush=True)
GR = {}; ATUAL = [None]; ANT = set(sc.objects)
def grupo(nome):
    global ANT; bpy.context.view_layer.update(); GR.setdefault(ATUAL[0], []).extend([o for o in sc.objects if o not in ANT]) if ATUAL[0] else None; ANT = set(sc.objects); ATUAL[0] = nome
# ---------- o porto que existia ----------
grupo('porto'); MARZ = -2.4; ce.malha('mar', [(0, -400, MARZ), (1600, -400, MARZ), (1600, 2600, MARZ), (0, 2600, MARZ)], [(0, 1, 2, 3)], MT['mar']); b = B(); g = RND(5)
b.caixa('cais', (-90, -60, -6), (-.9, 420, 0), 1.); b.caixa('pedra', (-.9, -60, -6), (0, 420, -.02), 1.05); [b.caixa('novo', (-1.15, y, .0), (-.75, y+5.6, .012), hx('#f2c23c')) for y in np.arange(-60, 300, 7.)]   # beira do cais com faixa amarela
for y in np.arange(-10, 200, 9.): b.rolo('ferro', (-.45, y, 0), (-.45, y, .38), .17, 12, .8); b.rolo('ferro', (-.45, y, .38), (-.45, y, .52), .26, 12, .9); [b.rolo('borr', (.12, y+4.5, -.9+dz), (.30, y+4.5, -.9+dz), .46, 16, 2.) for dz in (0, -.95)]
[b.caixa('ferro', (x-.05, -60, .0), (x+.05, 300, .05), 1.2) for x in (-5., -27.)]
b.obj('cais')
def guindaste_novo(y, n):
    """guindaste de contêiner recém-pintado, com o número da doca"""
    b = B(); am, ve = hx('#f2f0e6'), hx('#d8452e'); x0, x1, H = -5., -27., 30.
    for x in (x0, x1): [b.caixa('novo', (x-.7, y+s*8-.7, 0), (x+.7, y+s*8+.7, H), am) for s in (-1, 1)]; b.caixa('novo', (x-.6, y-8, 13), (x+.6, y+8, 14.4), ve); b.caixa('novo', (x-.8, y-9, H-1.6), (x+.8, y+9, H), am)
    for s in (-1, 1): b.caixa('novo', (x1, y+s*8-.5, 13), (x0, y+s*8+.5, 14.2), am); b.rolo('novo', (x1, y+s*8, 14), (x0, y+s*8, H-1), .4, 8, am); b.caixa('novo', (x1-12, y+s*2.2-.35, H), (34, y+s*2.2+.35, H+1.5), ve); b.caixa('novo', (x0-.5, y+s*2.6-.5, H), (x0+.5, y+s*2.6+.5, H+17), am); [b.rolo('novo', (x0, y+s*2.4, H+16.5), (x, y+s*2.2, H+1.5), .14, 6, am) for x in (30, 14, x1-10)]
    [b.caixa('novo', (x-.2, y-2.2, H+.3), (x+.2, y+2.2, H+.8), ve) for x in np.arange(x1-10, 34, 3.)]; b.caixa('novo', (x1-8, y-3.4, H+1.5), (x1+3, y+3.4, H+6), am); b.caixa('novo', (10, y-1.6, H-3.4), (13, y+1.6, H-.8), hx('#e9f2f6')); b.caixa('janq', (10.2, y-1.64, H-2.8), (12.8, y-1.60, H-1.4), 1.); b.rolo('verm', (x0, y, H+17), (x0, y, H+17.7), .35, 8)
    [b.rolo('ferro', (x, y+s, H), (x, y+s, 13.4), .05, 5) for x in (17, 20) for s in (-2, 2)]; b.caixa('verniz', (15.4, y-3, 10.8), (21.6, y+3, 13.4), hx(('#2f7f9a', '#d8a23a', '#c8482f')[n % 3])); o = b.obj('guind%d' % n)
    im = Image.new('RGBA', (900, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((10, 10, 890, 450), 40, fill='#1f4f7a', outline='#f2f0e6', width=22); d.text((450, 225), 'DOCA %d' % n, font=ce.fonte(200), fill='#fff6dc', anchor='mm'); decalque('placa%d' % n, im, [(x0+3.2-9.4, y-9.06, 15.2), (x0+3.2, y-9.06, 15.2), (x0+3.2, y-9.06, 20.), (x0+3.2-9.4, y-9.06, 20.)], .25)
    b = B(); b.caixa('novo', (x0-6.4, y-9., 15.), (x0+3.4, y-8.8, 20.2), am); [b.rolo('novo', (x, y-8.9, 13), (x, y-8.9, 15), .12, 6, am) for x in (x0-5, x0+2)]; b.obj('chapa_placa')
[guindaste_novo(34+i*52, 9-i) for i in range(6)]
def navio_novo(p, giro, e, casco, faixa_, carga=True, sem=3):
    """cargueiro inteiro, pintado: casco em curva, linha d'água vermelha, contêineres coloridos e ponte branca. Proa para +x"""
    b = B(); g = RND(sem); S = [(-60, 12.4, 0), (-50, 13.6, 0), (28, 13.6, 0), (44, 10.8, .2), (56, 5.2, .8), (64, .35, 2.4)]; Z = [-3, 1.2, 1.7, 9, 12.6]; K = [.80, .90, .905, .97, 1.]; vs = []
    for sx, w, le in S:
        for z, k in zip(Z, K): px = sx+(max(0, z)/13)**1.3*8*(sx > 40); z_ = z+le*(z > 5); vs += [(px, -w*k, z_), (px, w*k, z_)]
    n = 10; bandas = [hx('#a8321f'), hx('#f4efe2'), hx(casco), hx(faixa_)]
    for j in range(4): b.poe('verniz', vs, [q for i in range(len(S)-1) for a in (i*n+j*2,) for q in ((a, a+n, a+n+2, a+2), (a+1, a+3, a+n+3, a+n+1))]+[(j*2, j*2+2, j*2+3, j*2+1)], bandas[j])
    b.poe('novo', vs, [(i*n+8, i*n+n+8, i*n+n+9, i*n+9) for i in range(len(S)-1)], hx('#7a8a8c'))
    [b.caixa('novo', (-58, -11, z), (-46, 11, z+3.), hx('#f6f2e8')) for z in (12.6, 15.8, 19., 22.2)]; b.caixa('novo', (-57, -13.6, 25.4), (-47.5, 13.6, 28.6), hx('#f6f2e8')); [b.caixa('janq', (-45.98, y, z+1.), (-45.9, y+1.5, z+2.1), g.uniform(.3, 1.1)) for z in (12.6, 15.8, 19., 22.2) for y in np.arange(-10, 9.5, 2.4)]; [b.caixa('breu', (-46.0, y, z+1.), (-45.96, y+1.5, z+2.1), 1.) for z in (12.6, 15.8, 19., 22.2) for y in np.arange(-10, 9.5, 2.4)]; b.caixa('breu', (-47.52, -13, 26.3), (-47.4, 13, 27.9), 1.); [b.caixa('janq', (x, s*11.02-.02, z+1.), (x+1.4, s*11.02+.02, z+2.1), g.uniform(.2, 1.)) for s in (-1, 1) for z in (12.6, 15.8, 19., 22.2) for x in np.arange(-57, -47, 2.4)]
    [b.rolo('breu', (47.5, s_*(9.3), 8.2), (48.1, s_*(10.6), 8.2), .75, 14) for s_ in (-1, 1)]; [b.caixa('ferro', (49.2, s_*9.1-.12, 2.6), (49.5, s_*9.1+.12, 7.6), 1.1) for s_ in (-1, 1)]; [b.caixa('novo', (55, s_*k_-.05, 14), (55.1, s_*k_+.05, 15.1), hx('#f6f2e8')) for s_ in (-1, 1) for k_ in (1, 2.5, 4)]
    b.rolo('novo', (-55, 0, 28), (-56, 0, 37), 2.6, 18, hx(casco)); b.rolo('novo', (-55.5, 0, 32.4), (-55.8, 0, 34.8), 2.68, 18, hx('#f2c23c')); b.rolo('novo', (52, 0, 13), (52, 0, 24), .35, 8, hx('#f6f2e8'))
    if carga: CO = ('#c8482f', '#2f7f9a', '#e0a23a', '#4f9a62', '#8a4f8a', '#e8e2d0', '#d86a2c', '#2f5f9a'); [b.caixa('novo', (x+.1, y+.06, 12.8+k*2.6), (x+6.0, y+2.46, 15.35+k*2.6), hx(CO[g.integers(8)], g.uniform(.85, 1.1))) for x in np.arange(-42, 38, 6.4) for y in np.arange(-12.4, 11, 2.5) for k in range(int(3+2*math.sin(x*.3)+g.integers(0, 2)))]
    return b.obj('navio_novo', p, (0, 0, giro)) if e == 1 else d9.por(b.me('navio_novo'), p, (0, 0, giro), e)
NAV = [navio_novo((18.0, 121, MARZ), -PI/2, 1, '#1f4f7a', '#e8e2d0', sem=3), navio_novo((150, 330, MARZ), PI*1.08, 1.1, '#8a2f2a', '#f2c23c', sem=5), navio_novo((330, 620, MARZ), PI*.95, 1.15, '#2f6f5a', '#e8e2d0', sem=7), navio_novo((70, 520, MARZ), PI*1.5, 1., '#3a3f5a', '#d86a2c', sem=9), navio_novo((560, 420, MARZ), PI*.2, 1.1, '#e0a23a', '#e8e2d0', sem=11)]
def veleiro(p, c, giro, e=1.): b = B(); b.perfil('verniz', [(-2.6, .9), (-1.9, 0), (1.7, 0), (3., 1.1)], -.7, .7, hx('#f6f2e8')); b.rolo('novo', (.2, 0, .8), (.2, 0, 8.), .07, 6, hx('#8a5a3a')); b.poe('novo', [(.35, 0, 1.6), (.35, 0, 7.8), (2.9, .3, 1.7), (.05, 0, 1.5), (.05, 0, 7.4), (-2.6, .35, 1.5)], [(0, 2, 1), (3, 4, 5)], hx(c)); return d9.por(b.me('veleiro'), p, (0, 0, giro), e)
VEL_ = [veleiro((x, y, MARZ), c, a, 1.6) for x, y, c, a in ((26, 40, '#fff6e2', .3), (46, 74, '#e8583a', 2.6), (62, 58, '#f2c23c', .1), (96, 150, '#fff6e2', 2.9), (40, 210, '#7fc4d8', .5), (128, 110, '#fff6e2', .2))]
b = B(); g = RND(12); CO = ('#c8482f', '#2f7f9a', '#e0a23a', '#4f9a62', '#e8e2d0', '#d86a2c')   # pátio, armazéns e a cidade antiga no morro
[b.caixa('novo', (x, y, k*2.62), (x+2.45, y+6.1, 2.55+k*2.62), hx(CO[g.integers(6)], g.uniform(.85, 1.05))) for x in np.arange(-46, -31, 2.7) for y in np.arange(4, 330, 6.6) for k in range(int(g.integers(2, 6)))]
[(b.caixa('novo', (-78, y, 0), (-52, y+26, 11), hx(c)), b.perfil('novo', [(-80, 11), (-65, 17), (-50, 11)], y-.8, y+26.8, hx('#8a4a3a')), [b.caixa('janq', (-52+.01, y+k, 5), (-51.95, y+k+2, 8), .7) for k in np.arange(2, 24, 4.)]) for y, c in zip(np.arange(-6, 330, 32.), ('#d8b48a', '#c88a6a', '#e0d2b0', '#b86a5a')*4)]
for _ in range(260): # casario que sobe o morro
    y = g.uniform(120, 720); q = g.random(); x = -95-q*150; z = 6+q*62+6*math.sin(y*.02); w, h = g.uniform(6, 11), g.uniform(6, 15); c = hx(('#f4ead2', '#e8c89a', '#e0a88a', '#d8d8d0', '#c8d8dc')[g.integers(5)]); b.caixa('novo', (x-w/2, y-w/2, z-12), (x+w/2, y+w/2, z+h), c); b.perfil('novo', [(x-w*.6, z+h), (x, z+h+w*.36), (x+w*.6, z+h)], y-w*.56, y+w*.56, hx('#b8583a')); [b.caixa('janq', (x+k-.5, y-w/2-.03, z+j), (x+k+.5, y-w/2, z+j+1.6), g.uniform(.2, 1.)) for k in (-w*.25, w*.25) for j in np.arange(1.5, h-2, 3.4) if g.random() < .6]
b.obj('cidade_velha'); ce.terreno(lambda x, y: -9+.42*max(0, -x-88)+8*math.sin(y*.02)*min(1, max(0, -x-90)/40)+3*math.sin(x*.09+y*.04)*min(1, max(0, -x-90)/40), MT['verde'], (-520, -84), (40, 1500), (50, 90)); ce.terreno(lambda x, y: -14+70*math.exp(-((x-520)/260)**2-((y-1500)/160)**2)+46*math.exp(-((x-60)/300)**2-((y-1650)/160)**2), MT['verde'], (-400, 1100), (1150, 1800), (60, 40))
b = B(); [b.rolo('novo', (150, 470, z), (150, 470, z+6), 4.6-z*.075, 18, hx('#d8452e' if i % 2 else '#f6f2e8'), 4.6-(z+6)*.075) for i, z in enumerate(np.arange(0, 30, 6.))]; b.rolo('acesa', (150, 470, 30), (150, 470, 34), 2.2, 14, 1.); b.rolo('novo', (150, 470, 34), (150, 470, 37), 3., 14, hx('#d8452e'), .3); b.rolo('pedra', (150, 470, -6), (150, 470, .6), 13, 20, 1., 9); b.obj('farol')
GEN = [(d9.por(d9.m_gente(RND(40+i), po), (x, y, 0), a), (x, y), a, po) for i, (x, y, a, po) in enumerate(((-3.2, 14, .3, 0), (-6.5, 20, 2.2, 3), (-9., 27, -1., 4), (-2.6, 30, 1.6, 1), (-12, 38, .6, 3), (-4.4, 47, 2.8, 4), (-8, 60, 0, 4), (-3, 70, 1.5, 1), (-14, 16, 1.2, 0), (-10, 9, 2.6, 4)))]
CAR = [d9.por(d9.KIT['carro'][i % 5], (0, 0, 0)) for i in range(0)]
GAIV = [d9.por(d9.m_gaivota(), (0, 0, 0), 0, 1.5) for _ in range(9)]
b = B(); [(b.rolo('ferro', (-2.9, y, 0), (-2.9, y, 5.2), .07, 8, .7), b.rolo('ferro', (-2.9, y, 5.2), (-1.7, y, 5.5), .05, 6, .7), b.rolo('acesa', (-1.7, y, 5.24), (-1.7, y, 5.46), .20, 12, 1.)) for y in np.arange(9, 200, 18.)]; b.obj('postes')
grupo('familia_l'); LP = [ce.luz((-1.7, y, 5.), '#ffcf8a', 0, .12) for y in (9, 27, 45)]
# ---------- as nove bolas de fogo no horizonte ----------
grupo('bombas'); BO = [] # (azimute, instante, tamanho)
BOMBAS = [(.80, 1.55, 1.), (.62, 2.45, .72), (1.00, 2.75, .80), (.71, 3.25, .55), (.90, 3.42, .62), (1.07, 3.62, .5), (.56, 3.78, .52), (.84, 3.90, .45), (.96, 4.02, .58)]
for az, t0b, e_ in BOMBAS: b = B(); d9.bola(b, 'bomba', (0, 0, 0), 26*e_, 1., 16); BO.append(b.obj('bomba', (math.sin(az)*1100, math.cos(az)*1100, 6)))
SOLB = ce.luz((0, 0, 0), '#ffe2b0', 0, tipo='SUN'); SOLB.data.angle = .02
# ---------- o mar seco ----------
grupo('seco'); alt = lambda x, y: .22*math.sin(x*.35+y*.21)+.16*math.sin(x*.8-y*.5)+.02*max(0, y-20)+.0016*max(0, abs(x)-14)**2; ce.terreno(alt, MT['barro'], (-260, 260), (-14, 620), (260, 240))
def enferruja_navio(o, p, giro, tomb, quilha, e=1.):
    """o MESMO navio do porto, oitenta e tantos anos depois da festa: outra pele, tombado no barro"""
    m = o.data.copy(); m.name = 'navio_seco'; tr = {'verniz': 'cont', 'novo': 'cont', 'janq': 'breu', 'lamp': 'breu', 'verm': 'ferro'}; nm = [k_.name for k_ in m.materials]
    for i_, k_ in enumerate(nm):
        q_ = next((MT[b_] for a_, b_ in tr.items() if MT.get(a_) and MT[a_].name == k_), None)
        if q_: m.materials[i_] = q_
    c_ = m.attributes['cor'].data; z_ = np.empty(len(c_)*4, np.float32); c_.foreach_get('color', z_); z_ = z_.reshape(-1, 4); z_[:, :3] = z_[:, :3]*.55+np.array([.42, .26, .16], np.float32)*.45*2*z_[:, :3].mean(1, keepdims=True)+.02; c_.foreach_set('color', z_.ravel()); s_ = d9.por(m, p, 0, e); s_.rotation_mode = 'XYZ'; s_.rotation_euler = (tomb, quilha, giro); return s_
enferruja_navio(NAV[0], (-19, 112, -1.2), -PI/2+.62, .30, .03); enferruja_navio(NAV[1], (92, 330, -2.), PI*1.18, -.26, .04, 1.1); enferruja_navio(NAV[2], (-150, 420, -2.), PI*.1, .22, .03, 1.1)
d9.guindaste(46, 220, e=1.2, giro=.9); [o for o in sc.objects if o.name.startswith('guindaste')][-1].rotation_euler = (.0, -.16, .9)
b = B(); g = RND(21)
for _ in range(70): x, y = g.uniform(-30, 30), g.uniform(6, 90); (abs(x) > 4 or y > 26) and b.caixa(('ferro', 'cont', 'lata', 'zinco')[g.integers(4)], (x-g.uniform(.2, 1.1), y-.4, alt(x, y)-.3), (x+g.uniform(.2, 1.1), y+.4, alt(x, y)+g.uniform(.1, .9)), g.uniform(.7, 1.1), tuple(g.uniform(-.5, .5, 3)))
for x, y, k in ((-7.5, 21, 1.), (9.5, 33, 1.3), (-13, 46, 1.6)): # âncoras e costelas de barco
    [b.rolo('ferro', (x+i*.9*k, y, alt(x, y)-.2), (x+i*.9*k+.2, y+(1.5+.3*math.sin(i))*k, alt(x, y)+2.6*k), .10*k, 6, .8) for i in range(6)]; [b.rolo('ferro', (x+i*.9*k, y+3.6*k, alt(x, y)-.2), (x+i*.9*k+.2, y+(2.2)*k, alt(x, y)+2.6*k), .10*k, 6, .8) for i in range(6)]; b.rolo('ferro', (x-1*k, y+1.8*k, alt(x, y)+.1), (x+6*k, y+1.8*k, alt(x, y)+.1), .16*k, 8, .8)
b.obj('restos'); MT['acido'] = d9.aceso('acido', '#8dff5a', 1.5); [ce.malha('poca_acida', [(x+math.cos(a)*q*(1+.25*math.sin(a*3+x)), y+math.sin(a)*q*.55*(1+.2*math.sin(a*2+y)), alt(x, y)+.12) for a in np.arange(26)/26*6.2832], [tuple(range(26))], MT['acido']) for x, y, q in ((6.4, 14, 1.7), (-9, 30, 3.2), (15, 52, 5.), (-3, 66, 5))]; [ce.luz((x, y, 1.4), '#7dff5a', e_, .6) for x, y, e_ in ((6.4, 14, 90), (-9, 30, 260), (15, 52, 600))]
FILA_ = [d9.por(d9.m_gente(RND(60+i), 4 if i % 4 else 3), (0, 0, 0)) for i in range(9)]; b = B(); b.caixa('ferro', (-.07, -.07, 0), (.07, .07, .03), 1.4); b.caixa('lamp', (-.05, -.05, .03), (.05, .05, .19)); b.caixa('ferro', (-.07, -.07, .19), (.07, .07, .22), 1.4); b.rolo('ferro', (0, 0, .22), (0, 0, .34), .012, 6, 1.4); LAN = [b.obj('lanterna')]+[d9.por(b.me('lanterna_'), (0, 0, 0)) for _ in range(5)]; LL = [ce.luz((0, 0, 0), '#ffb45a', e_, .06) for e_ in (46, 26, 26, 26)]
# ---------- a obra: a cidade sobe peça por peça ----------
grupo('obra'); ce.terreno(lambda x, y: .10*math.sin(x*.5+y*.3)+.0012*max(0, abs(x)-9)**2, MT['barro'], (-60, 60), (-16, 190), (120, 140), nome='chao_obra'); PECAS = []; g = RND(33)
for l in (-1, 1):
    an = -l*PI/2
    for j, y in enumerate(np.arange(3, 122, 9.4)):
        for f_, x in enumerate((9.6, 17.5)):
            z = 0.; topo = (g.uniform(24, 34) if f_ == 0 else g.uniform(36, 43)); k = 0
            while z < topo and not (f_ and z < 14 and j < 9 and k < 0):
                ti = ('cont', 'cont', 'onibus', 'barraco', 'carro', 'cont', 'barraco')[g.integers(7)] if z > .5 else ('cont', 'onibus')[g.integers(2)]; me = d9.KIT[ti][g.integers(len(d9.KIT[ti]))]; L_, H_ = d9.TAM[ti]; n_ = 1 if L_ > 5 else 2
                for q in range(n_): PECAS.append([d9.por(me, (0, 0, 0)), V((l*(x+g.uniform(-.5, .5)), y+(q-.5*(n_-1))*L_*1.04+g.uniform(-.5, .5), z+.05)), an+g.normal(0, .045), 0., g.uniform(-1, 1)])
                z += H_+.03; k += 1
for y, w in ((128, 0),): # fundo da rua
    for x in np.arange(-22, 23, 6.6):
        z = 0.
        while z < 40: PECAS.append([d9.por(d9.KIT['cont'][g.integers(4)], (0, 0, 0)), V((x+g.uniform(-.4, .4), y, z)), g.normal(0, .03), 0., 1.]); z += 2.56
for p in PECAS: p[3] = .15+(p[1].z/43)**.85*5.3+g.uniform(0, .9)+.35*(p[1].y/128)   # de baixo para cima
b = B(); FIOS = []
for i in range(16): y = 4+i*7.2+g.uniform(-2, 2); P = d9.cabo(b, (-8, y, g.uniform(8, 22)), (8, y+g.uniform(-4, 4), g.uniform(8, 22)), g.uniform(1, 2.2), .03, 14); [b.rolo('acesa', q-V((0, 0, .28)), q-V((0, 0, .06)), .10, 8) for q in P[1:-1]]
VARAL = b.obj('varal'); CASCA = []; TZ = 46.
for i, y in enumerate(np.arange(-14, 150, 7.)):
    for l in (-1, 1):
        for k in range(4): b = B(); c = ('chapa', 'zinco', 'lata', 'cont')[g.integers(4)]; q = g.uniform(.7, 1.1); b.caixa(c, (-3.7, -3.7, -.06), (3.7, 3.7, .06), q); b.caixa('ferro', (-3.7, -.14, -.34), (3.7, .14, -.06), .8); b.caixa('ferro', (-.14, -3.7, -.34), (.14, 3.7, -.06), .8); CASCA.append((b.obj('casca'), V((l*(3.5+k*7.), y, TZ+g.uniform(-.15, .15))), l, k, 6.0+(3-k)*.82+g.uniform(0, .55)))
GUI = []
for x, y, a in ((-3, 66, .5), (4, 100, -1.)): d9.guindaste(x, y, e=1.02, giro=a); GUI.append([o for o in sc.objects if o.name.startswith('guindaste')][-1])
LO = [ce.luz(p, c, 0, .5) for p, c in (((0, 6, 9), '#ffa850'), ((0, 34, 14), '#ff9440'), ((0, 74, 18), '#ffb060'), ((-5, 2, 4), '#ff9a4a'))]; [setattr(o.data, 'use_shadow', True) for o in LO]
b = B(); K0 = d9.KIT['cont'][1]; PASSA = d9.por(K0, (0, 0, -300)); [d9.cabo(b, (sx*2.8, sy, 2.5), (0, 0, 11), 0, .03, 2) for sx in (-1, 1) for sy in (0, 2.2)]; PASSC = b.obj('cabos_passa', (0, 0, -300)); grupo('gente'); LENCO = '#c8321f'
pele = dict(pele='#a86f47', sombra='#d1c8c3', cabelo='#2a1a20', risco='#6a4a50', iris='#5a3a22', cab=dict(semente=11, alto=(.05, 0), ondas=(10, .08), franja=.50, bico=0), penteado=M2.cachos); velho = {**pele, 'cabelo': '#cfcfd6', 'risco': '#9a9aa8'}; CS = open(M2.__file__).read(); CS = CS[CS.index('def cachecol('):CS.index('def gola_elastico(')].replace('def cachecol(', 'def cachecol_costas(').replace('o = s.L(.030+.012*i, -.098+.006*i, .434); fim = o+s.Q@V((.016+.034*i, -.008, -c))', 'c *= 1.9; o = s.L(.034-.050*i, .096+.006*i, .452); fim = o+s.Q@V((.020-.030*i, .050, -c))').replace('m = o+s.Q@V((.012+.016*i, -.018, -c*.5))', 'm = o+s.Q@V((.012-.016*i, .052, -c*.5))').replace("s.L(.014, -.098, .474), s.L(.030, -.106, .448), s.L(.036, -.100, .420)", "s.L(.004, .094, .486), s.L(.008, .104, .462), s.L(.006, .100, .434)"); assert CS.count('.096+.006') == 1 and CS.count('.104, .462') == 1; exec(CS, M2.__dict__); ex = lambda: M2.cachecol_costas(LENCO)
cri = M2.Heroi('cri', **pele, extra=ex(), roupa=dict(tronco='#f0dca8', manga='#f0dca8', calca='#3f6f8a', pe='#8a4a2c', punho='#c8a86a', detalhe='#f6ead2', barra='#5f8fa8'), arte=dict(calca=M2.jeans()))
cri_s = M2.Heroi('cris', **pele, extra=ex(), roupa=dict(tronco='#7a6a50', manga='#7a6a50', calca='#4a4a4c', pe='#4a3024', punho='#5a4a38', detalhe='#a89878', barra='#5a5a5a'), arte=dict(calca=M2.jeans()))
adu = RO.Morador('adu', **pele, extra=ex(), kit=[RO.cinto_ferramentas(), RO.joelheira()], roupa=dict(tronco='#8a5a34', manga='#8a5a34', calca='#454a5c', punho='#5a3620', punho_liso=1, luva='#6a4328', detalhe='#e8d0a0'), arte=dict(tronco=RO.casaco_solda(), manga=RO.manga_solda(), calca=RO.calca_carga()))
ido = RO.Morador('ido', **velho, extra=ex(), kit=[RO.poncho('#5a5a4c', '#b8863a')], roupa=dict(tronco='#6a5a48', manga='#6a5a48', calca='#3f3f48', punho='#4a3a2c', punho_liso=1, luva='#5a4030', detalhe='#d8c8a0'), arte=dict(calca=RO.calca_carga('#4a3a30')))
mae = M2.Heroi('mae', pele='#c98a5a', sombra='#d1c8c3', cabelo='#3a2018', risco='#7a5a4a', iris='#5a3a22', cab=dict(semente=3, alto=(.02, 0), ondas=(10, .05), franja=.47, bico=0), penteado=M2.franja_coques, extra=M2.gola_elastico('#e9dcc4', '#2f7f9a'), roupa=dict(tronco='#2f7f9a', manga='#2f7f9a', calca='#e0cfa8', pe='#8a3a2c', punho='#f3ead8', detalhe='#f3ead8', barra='#c8b088'), arte=dict(calca=M2.jeans('#8a7040', False)))
pai = RO.Morador('pai', pele='#8a5636', sombra='#cbbfc4', cabelo='#1c1218', iris='#4a2a1a', cab=dict(semente=6, alto=(.03, 0), ondas=(10, .06), franja=.50, bico=0), penteado=RO.cachos, bota='#4a3426', kit=[RO.cinto_ferramentas(itens=('chave',))], roupa=dict(tronco='#e8dcc0', manga='#e8dcc0', calca='#3a4a6a', punho='#b8a888', punho_liso=1, luva='#6a4a34', detalhe='#e8b52c'), arte=dict(tronco=RO.colete_rua('#e8b52c', 'DOCA 9'), manga=RO.manga_solda('#d8ccb0', '#c8b890', None, False)))
POVO = [RO.morador(i) for i in (0, 1, 2)]; TODOS = [cri, cri_s, adu, ido, mae, pai, *POVO]; E9.liga_na_luz(); E9.luz_unica(); [setattr(h.raiz, 'scale', (.70,)*3) for h in (cri, cri_s)]
[setattr(o, 'pass_index', i) for i, h in enumerate(TODOS, 1) for o in h.raiz.children_recursive]; grupo('fim'); SOL = ce.luz((0, 0, 0), '#fff0d0', 3., tipo='SUN'); SOL.data.angle = .012; CHEIA = ce.luz((0, 0, 0), '#8fc0f0', 1., tipo='SUN'); CHEIA.data.angle = .6; CHEIA.data.use_shadow = False; d9.leve(); print('mundo', round(time.time()-t0), 'objetos', len(sc.objects), flush=True)
# ==== daqui para baixo é relido a cada pedido do servidor ====
CENAS = [('porto', 0, 258), ('noite', 258, 480), ('seco', 480, 690), ('obra', 690, 1005)]; LONGE = (0, 0, -400); MA = MA; EF = []; EXTRA = {}; VEL = {}
lim = lambda x: max(0., min(1., x)); suave = lambda x: x*x*(3-2*x); e = lambda t, a, b: suave(lim((t-a)/(b-a))); mix = lambda a, b, u: a+(b-a)*u; v3 = lambda a, b, u: V(a).lerp(V(b), u)
E1 = open(os.path.join(AQ, 'ep1.py')).read(); exec(compile(E1[E1.index('def spline('):E1.index('COST = [')], 'ep1', 'exec'), globals()); exec(compile(T_[T_.index('def ef('):T_.index('BRAVO, MEDO')], 'q', 'exec'), globals())
def forca_ceu(luz, vista): N = sc.world.node_tree.nodes; N['Background'].inputs[1].default_value = luz; N['vista'].inputs[1].default_value = vista
def direcao(az, el): return V((math.sin(az)*math.cos(el), math.cos(az)*math.cos(el), math.sin(el)))
def aponta(l, az, el, en, cor=None): # sol que VEM de (az, el)
    l.rotation_euler = direcao(az, el).to_track_quat('Z', 'Y').to_euler(); l.data.energy = en
    if cor: l.data.color = srgb(cor)[:3]
def mira(de, para, lente, rola=0., pele='#f0d0b0', lado=(-.72, .35, .62), brilho=.6):
    d9.mira(cam, de, para, lente, rola); R_ = cam.matrix_basis.to_3x3(); E9.luz_desenho(R_@V((lado[0], lado[2], lado[1])), pele); E9.brilho_gente(brilho)
def limpa(*gr):
    [setattr(h.raiz, 'location', LONGE) for h in TODOS]
    for k, L in GR.items():
        if k != 'gente': [setattr(o, 'hide_render', k not in gr) for o in L]
def anda(h, pos, giro, u, k=1., **q): # u em passos (radianos); k = tamanho do passo
    p = dict(quadril=(.014*math.sin(u), 0, .872+.012*abs(math.sin(u))), torce=.10*math.cos(u)*k, maoE=(-.24, .20*math.cos(u)*k, .92), maoD=(.24, -.20*math.cos(u)*k, .92), inclina=.06)
    for c, l, o_ in (('E', -1, 0.), ('D', 1, math.pi)): a = u+o_; p['pe'+c] = (l*.078, -.24*k*math.cos(a), .10*k*max(0, math.sin(a))); p['bico'+c] = -.45*k*max(0, math.sin(a+.7))
    h.pose(pos=pos, giro=giro, **{**p, **q})
def gente_viva(t):
    for i, (o, (x, y), a, po) in enumerate(GEN):
        if po in (3, 4): L_ = 9.; u = (t*.9+i*3.7) % (2*L_); v = u < L_; s_ = (u if v else 2*L_-u)-L_/2; d = V((math.sin(a), -math.cos(a), 0)); q = V((x, y, 0))+d*s_; q.x = min(q.x, -1.8); o.location = q+V((0, 0, .04*abs(math.sin(t*6+i)))); o.rotation_euler = (0, .05*math.sin(t*6+i), a+(0 if v else PI))
        else: o.rotation_euler = (0, .05*math.sin(t*1.8+i), a)
def gaivotas(t, c, d, v=6.):
    for i, o in enumerate(GAIV): w = V((3.4*math.sin(i*2.1), 5*math.sin(i*1.3+1), 1.6*math.sin(i*3.3))); p = V(c)+w+V(d)*v*t+V((math.sin(t*.8+i), 0, .4*math.sin(t*1.1+i*2))); o.location = p; b_ = math.sin(t*(7+i*.3)+i*1.7); o.scale = (1.5, 1.5, 1.5*(1.2+3.*b_)); o.rotation_euler = (.10*math.sin(t+i), .22*math.sin(t*.8+i), math.atan2(d[0], -d[1]))
def porto(t, f, novo):
    if novo: limpa('porto', 'familia_l'); sc.world = CEU['porto']; d9.nevoa('#cfe4ea', '#bfe0e4', 40, 1500, 120.); poe_valor('noite', 0.); poe_valor('lamp', .9); [setattr(l.data, 'energy', 0) for l in LP]
    forca_ceu(.95, 1.); poe_valor('mar_t', t); poe_valor('mar_l', 1.); aponta(SOL, 2.45, .72, 4.3, '#ffe8c0'); aponta(CHEIA, -.6, 1.0, .55, '#a8d4ff'); gente_viva(t); gaivotas(t, (3.5, 15, 7.2), (.30, .95, .05), 3.2)
    for i, o in enumerate(VEL_): o.location.x += 0; o.rotation_euler.x = .07*math.sin(t*1.1+i*1.9); o.location = V(o.get('p0', o.location))+V((math.cos(o.rotation_euler.z), math.sin(o.rotation_euler.z), 0))*t*1.6; o['p0'] = o.get('p0', o.location[:])
    [setattr(o, 'location', V(o.get('p0', o.location))+V((math.cos(o.rotation_euler.z), math.sin(o.rotation_euler.z), 0))*t*v_+V((0, 0, .10*math.sin(t*.7+i)))) for i, (o, v_) in enumerate(zip(NAV, (0, 2.6, 2.2, 0, 2.6)))]
    ac = math.sin(t*3.1); g_ = PI-.42; cri.pose(pos=(-.95, 3.6, 0), giro=g_, maoD=(.30, -.12, 1.62+.05*ac), cotD=(1, .2, .1), dedosD=MA['aberta'], punhoD=(0, .35*math.sin(t*6.2)), maoE=(-.20, -.24, 1.02), dedosE=.5, peE=(-.09, .02, 0), peD=(.09, -.03, .05*max(0, math.sin(t*2))), quadril=(.012*math.sin(t*2), 0, .885+.010*abs(math.sin(t*3.1))), cabeca=.05*math.sin(t*1.4), olhar=-.18+.10*math.sin(t*.7), queixo=-.06, rosto=dict(boca='riso', sobry=.5), pano=(-.16+.05*math.sin(t*3.3), -.10+.04*math.sin(t*4.1), .06+.03*math.sin(t*5)))
    pai.pose(pos=(-1.72, 4.05, 0), giro=PI-.62, maoD=(.34, -.06, 1.18), dedosD=.3, cotD=(1, .3, -.3), maoE=(-.20, .02, .86), dedosE=.4, cabeca=.04*math.sin(t*.9), olhar=-.30+.45*e(t, 2.4, 3.4), queixo=.06*e(t, 2.4, 3.4), rosto=dict(boca='sorriso'), quadril=(0, 0, .885+.004*math.sin(t*2.2)))
    c = spline([(0., (-2.35, -.55, 1.18), (.55, 9., 1.62), 19.), (2.8, (-2.30, -.30, 1.70), (1.4, 14., 2.5), 18.5), (6.0, (-1.95, .55, 4.9), (4.2, 34., 6.4), 17.5), (8.6, (-1.40, 1.5, 9.2), (6.4, 50., 10.8), 17.)], t); mira(V(c[:3]), V(c[3:6]), float(c[6]), .012*math.sin(t*.7), '#fff0dc', (-.5, .5, .7), .72); t < 2.2 and EXTRA.update(foco=(6.5, .30))
def noite(t, f, novo):
    if novo: limpa('porto', 'familia_l', 'bombas'); sc.world = CEU['noite']; d9.nevoa('#1a2f5a', '#22406a', 30, 1500, 140.); [setattr(o, 'hide_render', True) for o in GAIV+[NAV[1], NAV[4]]]; [setattr(l.data, 'energy', 70) for l in LP]
    fl_ = [(math.exp(-(t-t0b)/.16) if t >= t0b else 0.) for _, t0b, _ in BOMBAS]; br = [(e(t, t0b, t0b+.10)*(.30+.70*math.exp(-(t-t0b)/.9)) if t >= t0b else 0.)*k for _, t0b, k in BOMBAS]; tot = sum(q*k[2] for q, k in zip(fl_, BOMBAS)); q_ = sum(br); poe_valor('noite', .9*(1-.8*e(t, 4.3, 4.6))); poe_valor('lamp', 5.*(1-e(t, 4.3, 4.5))); poe_valor('fogo_b', 9.); poe_valor('mar_t', t+20); poe_valor('mar_l', .22+.5*min(1.5, tot)+.10*q_); [setattr(l.data, 'energy', 70*(1-e(t, 4.3, 4.5))) for l in LP]
    forca_ceu(.8+1.9*min(1.2, tot)+.30*q_, .8+.75*min(1., tot)+.10*q_)
    for o, (az, t0b, k), x in zip(BO, BOMBAS, br): o.scale = (max(.001, x**.5*(1+.5*lim((t-t0b)/1.5))),)*3; o.location.z = 8+34*k*e(t, t0b, t0b+2.6)
    i = max([j for j, q in enumerate(BOMBAS) if q[1] <= t], key=lambda j: BOMBAS[j][1], default=0); aponta(SOLB, BOMBAS[i][0], .20, 9.*min(1.2, tot)+1.5*q_, '#ffd9a0' if tot > .3 else '#ff9a50'); aponta(SOL, -1.9, .9, .55, '#9fb8f0'); aponta(CHEIA, 0, 1.2, .22, '#5f86d0'); gente_viva(t*.0+3)
    s_ = e(t, 1.60, 1.95); m = e(t, 2.55, 3.1); ch = e(t, 6.15, 6.5); az = .80; g_ = PI-az; F = V((math.sin(az), math.cos(az), 0)); D_ = V((F.y, -F.x, 0)); O = V((-2.6, 2.6, 0)); po = lambda a, b_: tuple(O+D_*a+F*b_); ve = ch*(1+.2*math.sin(t*40))
    cri.pose(pos=po(.02, .10), giro=g_, maoE=(-.36, -.02, 1.22), dedosE=.7, maoD=tuple(v3(v3((.26, -.04, .84), (.36, -.44, 1.42), s_*(1-m)), (.30, .10, 1.20), m)), dedosD=MA['aponta'] if .3 < s_ < 1.1 and m < .3 else .5, inclina=-.04*s_-.16*ch, cabeca=.03*math.sin(t), queixo=-.10*s_, olhar=-.3*(1-s_), quadril=(0, .06*ch, .885), peD=(.10, .05+.18*ch, 0), rosto=SUSTO_, pano=(.03+sen_(t, 2.2, .02), -.02+ve*-.0+.02*math.sin(t*3), .01) if ch < .05 else (.06*math.sin(t*37), .42*ch, .16*ch+.05*math.sin(t*29)))
    mae.pose(pos=po(-.50, .02), giro=g_-.12, maoD=tuple(v3((.34, -.05, 1.02), (.42, -.10, 1.10), m)), dedosD=.5, cotD=(1, .3, -.3), maoE=tuple(v3(v3((-.24, .0, .84), (-.10, -.20, 1.56), s_), (-.26, -.34, 1.30), ch)), dedosE=MA['aberta'], cabeca=.02*math.sin(t*1.2), olhar=.35*(1-s_)+.25*m*(1-ch), queixo=-.04, tomba=.10*m, inclina=-.12*ch, rosto=SUSTO_, peE=(-.10, .20*ch, 0), quadril=(0, .04*ch, .885))
    pai.pose(pos=po(.62, -.10), giro=g_+.10, maoE=tuple(v3((-.24, .0, .86), (-.40, -.12, 1.12), m)), dedosE=.4, maoD=tuple(v3((.25, -.02, .84), (.20, -.38, 1.58), max(e(t, 1.62, 1.9)*(1-e(t, 2.5, 2.9)), ch))), dedosD=MA['aberta'], cotD=(1, .2, -.2), olhar=-.25*(1-s_), inclina=.05*m-.14*ch, rosto=SUSTO_, peD=(.12, .22*ch, 0), quadril=(0, .04*ch, .88))
    c = spline([(0., (-1.6, -5.1, 1.55), 0.), (7.4, (-2.0, -2.9, 1.42), 1.)], t); alvo = O+F*9+V((0, 0, mix(2.35, 2.75, e(t, 0, 6.)))); cp = O-F*mix(5.0, 3.7, t/7.4)+D_*mix(.55, .10, t/7.4)+V((0, 0, 1.45)); tr = .012*min(1., tot)+.05*e(t, 5.7, 6.4); mira(cp+V((math.sin(f*2.1), math.sin(f*2.7), math.sin(f*3.3)))*tr, alvo, 19.5, 0., '#8fa8e0' if tot+q_*.3 < .25 else '#ffc890', (.0, .15, -.9), .30+.10*min(1, tot))
    for (az, t0b, k), x in zip(BOMBAS, br):
        if t >= t0b: ef('cogumelo', tuple(direcao(az, 0)*1100), 210*k, t-t0b, k)
    if t > 5.3: EXTRA['choque'] = mix(1100, 0, e(t, 5.3, 6.5)); EXTRA['hor'] = ponto(direcao(.8, 0)*3000)[1]
    EXTRA['clarao'] = max(.34*min(1, fl_[0]), e(t, 6.35, 6.8)**1.5); EXTRA['ganho'] = 1.15
def seco(t, f, novo):
    if novo: limpa('seco'); sc.world = CEU['seco']; d9.nevoa('#cbb878', '#b49a5e', 14, 420, 60.)
    forca_ceu(.95, .92); aponta(SOL, 1.30, .50, 4.2, '#ffdf9c'); aponta(CHEIA, -1.6, .9, .7, '#b8c89a')
    for i, o in enumerate(FILA_): # a fila atravessa devagar, da direita para a esquerda, para dentro do quadro
        u = i*1.9+.0-t*.55; y = 13.5+i*2.5-t*.35; x = 1.9+u*.62+.4*math.sin(i*2.3); o.location = (x, y, alt(x, y)+.04*abs(math.sin(t*4+i))); o.rotation_euler = (0, .05*math.sin(t*4+i), -1.05+.12*math.sin(i)); o.scale = (1.,)*3
        if i % 2 == 0 and i//2+1 < len(LAN): h_ = Matrix.Rotation(-1.05, 3, 'Z')@V((.30, -.18, .74)); LAN[i//2+1].location = o.location+h_; i//2+1 < len(LL) and setattr(LL[i//2+1], 'location', o.location+h_+V((0, 0, .1)))
    vp = .52; X = lambda x0, y0: (x0-vp*t, y0+.10*t); pz = lambda p: (p[0], p[1], alt(*p)); u = t*vp/.24*PI/2; g_ = -PI/2+.18
    p = pz(X(1.75, 4.55)); anda(POVO[0], p, g_, u, .92, maoE=(-.10, -.34, 1.30), dedosE=.9, cotE=(-1, .3, -.4), inclina=.12, queixo=.08, rosto=dict(boca='traco', sobr=.4), pano=(0, .05, 0)); m = POVO[0].raiz.matrix_basis@V((-.10, -.37, 1.30)); bpy.context.view_layer.update(); hm = POVO[0].maos[0][0].matrix_world.translation; LAN[0].location = hm-V((0, 0, .36)); LAN[0].rotation_euler = (.12*math.sin(t*3.2), .08*math.sin(t*2.4), 0); LL[0].location = hm-V((.10, .10, .22))
    p = pz(X(2.62, 4.85)); anda(cri_s, p, g_, u*1.42+.6, .92, maoE=(-.30, .02, 1.12), dedosE=.7, queixo=.10+.03*math.sin(t*2), olhar=.25, inclina=.10, rosto=dict(boca='traco', sobr=.5, sobry=.3), pano=(.02, .13+.04*math.sin(t*4.1), .03+.03*math.sin(t*5.3)))
    p = pz(X(3.40, 5.30)); anda(POVO[2], p, g_, u+1.9, .92, inclina=.14, queixo=.10, rosto=dict(boca='traco', sobr=.3)); p = pz(X(4.70, 5.9)); anda(POVO[1], p, g_, u+.9, .92, inclina=.16, queixo=.12, maoD=(.18, -.30, 1.02), rosto=dict(boca='traco', sobr=.4))
    c = spline([(0., (1.05, -.6, .72), (.35, 9., 2.35), 18.), (7., (-1.25, -.2, 1.10), (-1.30, 9., 2.9), 18.)], t); mira(V(c[:3]), V(c[3:6]), float(c[6]), .015*math.sin(t*.6), '#e8cf98', (.6, .3, .6), .62); ef('cinza', 1., t); EXTRA['clarao'] = 1-e(t, 0., 1.1); EXTRA['foco'] = (6.2, .30)
def obra(t, f, novo):
    if novo: limpa('obra'); sc.world = CEU['obra']; d9.nevoa('#cbb58a', '#a8875c', 14, 210, 70.)
    fe = e(t, 6.3, 9.7); dia = t*.62; el = .42+.5*abs(math.sin(dia*PI*.9+.5)); lz = (1-fe)**1.4; q = lim((t-6.6)/2.6); poe_valor('noite', 0); poe_valor('lamp', mix(.25, 7., e(t, 6.6, 8.2))); forca_ceu(mix(1.05, .05, fe), mix(1.0, 1.25, fe)); aponta(SOL, mix(2.0, 4.3, (dia*.9) % 1.), el, 5.4*lz*(.55+.45*math.sin(((dia*.9) % 1.)*PI)), '#ffdca0'); aponta(CHEIA, 0, 1.3, .35*lz+.03, '#a8c0e0'); a_ = mix(0, 1, fe)
    d9.nevoa(*[('#%02x%02x%02x' % tuple(int(mix(x, y, a_)) for x, y in zip(cc(p), cc(q_)))) for p, q_ in (('#cbb58a', '#182c44'), ('#a8875c', '#a05c34'))], 14, mix(210, 170, a_), 70.)
    for o, p, a, t0p, s_ in PECAS:
        w = (t-t0p)/.55; o.hide_render = w <= 0
        if w > 0: k = min(1, w); ca = (1-k)**2; q_ = max(0, t-t0p-.55); z = p.z+7.5*ca+.10*math.exp(-q_*9)*abs(math.sin(q_*16)); o.location = (p.x, p.y, z); o.rotation_euler = (.10*s_*ca, .06*s_*ca, a+.35*s_*ca)
    VARAL.hide_render = t < 5.4
    for o, p, l, k, tq in CASCA: w = lim((t-tq)/.9); o.hide_render = w <= 0; u = 1-suave(w); o.location = (p.x+l*u*(13+k), p.y, p.z+.9*u); o.rotation_euler = (0, -l*.05*u, 0)
    [setattr(o, 'rotation_euler', (0, 0, a+.5*math.sin(t*1.5+a)*(1-fe))) for o, a in zip(GUI, (.5, -1.))]; [setattr(o, 'hide_render', t > 7.6) for o in GUI]; [setattr(l.data, 'energy', en*e(t, 6.6, 8.6)) for l, en in zip(LO, (900, 2600, 5200, 380))]
    ps = min((3.25, 6.55), key=lambda q: abs(t-q)); xp = (t-ps)*7.4; PASSA.hide_render = PASSC.hide_render = abs(xp) > 9; PASSA.location = PASSC.location = (xp*(1 if ps < 4 else -1), -3.0, .30+.10*math.sin(t*2)); PASSA.rotation_euler = PASSC.rotation_euler = (0, .02*math.sin(t*3), .03*math.sin(t*1.4))
    qual = cri_s if t < 3.25 else adu if t < 6.55 else ido; [setattr(h.raiz, 'location', LONGE) for h in TODOS]; ven = 1-fe*.8; pn = (.05*math.sin(t*2.9), -.16*ven+.04*math.sin(t*3.7), .06*ven+.03*math.sin(t*4.7)); P = (.0, .2, .04)
    if qual is cri_s: cri_s.pose(pos=P, giro=PI+.06, maoE=(-.24, 0, .85), maoD=(.24, 0, .85), queixo=-.16-.10*e(t, 0, 2.8), olhar=.25*math.sin(t*1.1), pano=pn)
    elif qual is adu: adu.pose(pos=P, giro=PI-.05, maoE=(-.215, -.02, .98), cotE=(-1, .6, 0), maoD=(.27, -.02, .84), dedosD=.7, queixo=-.26, olhar=.20*math.sin(t*1.1+1), pano=pn)
    else: ido.pose(pos=P, giro=PI+.04, inclina=.16, quadril=(0, .02, .85), maoE=(-.23, -.08, .86), maoD=(.20, -.26, .98), dedosD=.8, queixo=-.42, olhar=.06*math.sin(t*.9), pano=pn)
    c = spline([(0., (.55, -4.6, 1.05), (0, 16., 5.4), 16.5), (5., (.35, -5.6, 1.30), (0, 16., 10.6), 15.5), (8., (.15, -6.2, 1.15), (0, 16., 15.2), 14.6), (10.5, (.05, -6.4, 1.05), (0, 16., 16.4), 14.4)], t); mira(V(c[:3]), V(c[3:6]), float(c[6]), 0., '#ffe2b4' if fe < .5 else '#e8b48a', (.2, -.2, .9), mix(.62, .42, fe)); EXTRA['ganho'] = mix(1.0, 1.25, fe); lz > .02 and EXTRA.update(frestas=min(1., lz*1.2)); ef('cinza', .35, t)
SUSTO_ = dict(boca='o', olho=1.2, sobry=.8); sen_ = lambda t, w, k=1., p=0.: k*math.sin(t*w+p)
FN = dict(porto=porto, noite=noite, seco=seco, obra=obra)
def ponto(p): q = wcv(sc, cam, V(p)); return [q.x*r.resolution_x/r.resolution_y, 1-q.y, q.z]
def roda(D, QA, QB, PASSO=1, LG=360, AMO=4):
    os.makedirs(D, exist_ok=True); r.resolution_x, r.resolution_y = LG, LG*16//9; sc.cycles.samples = AMO; J = {}; atual = None; arq = f'{D}/pontos_{QA}_{os.getpid()}.json'
    for c, a, b in CENAS:
        for f in range(a, b):
            if not QA <= f < QB or (f-QA) % PASSO or (os.path.exists(f'{D}/{f:04d}.exr') and not SERV): continue
            t1 = time.time(); EF.clear(); VEL.clear(); EXTRA.clear(); novo = atual != c; atual = c; sc.frame_set(f); FN[c]((f-a)/30, f, novo); bpy.context.view_layer.update(); t2 = time.time(); W_ = cam.matrix_world.inverted()
            J[f] = dict(lente=cam.data.lens/24, e=[[x[0]]+[ponto(y) if isinstance(y, V) else y for y in x[1:]] for x in EF], hora=time.time(), f=f, sem=a+1, cena=c, cam=[list(x) for x in W_][:3], vel={}, **EXTRA); r.filepath = f'{D}/{f:04d}.exr'; bpy.ops.render.render(write_still=True); json.dump(J, open(arq+'.t', 'w')); os.replace(arq+'.t', arq); print('quadro', f, c, round(time.time()-t1, 1), 'pose', round(t2-t1, 1), flush=True)
# ==== fim da parte relida ====
if SERV:
    os.makedirs(PA+'/fila', exist_ok=True); print('pronto', flush=True)
    while True:
        L = sorted(x for x in os.listdir(PA+'/fila') if not x.endswith('.t'))
        if 'sair' in L: break
        if not L: time.sleep(.3); continue
        try: p_ = open(PA+'/fila/'+L[0]).read().split(); os.remove(PA+'/fila/'+L[0])
        except (FileNotFoundError, IndexError): continue
        try: x_ = open(os.path.join(AQ, 'antes.py')).read(); exec(compile(x_[x_.index('# ==== daqui'):x_.index('# ==== fim da')], 'antes', 'exec'), globals()); roda(p_[0], *[int(x) for x in p_[1:]]); print('FEITO', p_[1:], flush=True)
        except Exception: traceback.print_exc(); sys.stderr.flush(); print('ERRO', flush=True)
else: roda(PA, *[int(x) for x in ARGS])
