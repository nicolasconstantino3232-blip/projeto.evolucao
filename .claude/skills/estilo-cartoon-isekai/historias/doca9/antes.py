"""ANTES DE TUDO: o prólogo da série, sem carregar a cidade. python antes.py <pasta> <a> <b> [passo] [largura] [amostras]  ·  python antes.py <pasta> servidor (atende <pasta>/fila/*, relendo este arquivo)
rosto e porto (o mar que existia) → noite, olhos e abraco (nove clarões) → ferve (o mar some, o MESMO navio desce e enferruja) → seco (o ar virou veneno) → crianca, adulto e velho (a cidade sobe em volta da mesma pessoa, no mesmo lugar) → fecha e alivio (o céu fecha e dá para tirar o pano do rosto).
Refeito depois da crítica de 27/12/2026 (videos/doca9/critica-parte1.md): nada surge nem some em quadro, pé de apoio cravado no chão, guindaste atrás da rua, tudo que a voz diz aparece na imagem.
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
    s = No(nome); return s.fim(s.n('ShaderNodeEmission', {0: s.mistura(1., srgb(cor), s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY'), 1: usa(s, chave)}).outputs[0]) if chave != 'noite' else s.fim(com_nevoa(s, s.n('ShaderNodeEmission', {0: s.mistura(1., srgb(cor), s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY'), 1: usa(s, chave)}).outputs[0]))
def mar(nome='mar'):
    s = No(nome); p = s.n('ShaderNodeNewGeometry').outputs['Position']; t = usa(s, 'mar_t'); q = lambda e, v: s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeVectorMath', {0: p, 1: e}, operation='MULTIPLY').outputs[0], 1: s.n('ShaderNodeCombineXYZ', {'X': s.conta('MULTIPLY', t, v[0]), 'Y': s.conta('MULTIPLY', t, v[1]), 'Z': s.conta('MULTIPLY', t, v[2])}).outputs[0]}, operation='ADD').outputs[0]
    n1 = s.n('ShaderNodeTexNoise', {'Vector': q((.16, .30, 0), (.10, -.16, .10)), 'Scale': 1., 'Detail': 3.}).outputs[0]; n2 = s.n('ShaderNodeTexNoise', {'Vector': q((.9, 1.7, 0), (-.3, -.5, .35)), 'Scale': 1., 'Detail': 2.}).outputs[0]; al = s.conta('ADD', s.conta('MULTIPLY', n1, 1.6), s.conta('MULTIPLY', n2, .32)); bu = s.n('ShaderNodeBump', {'Height': al, 'Strength': .55, 'Distance': .8}).outputs[0]
    cor = s.rampa(n1, [(.34, srgb('#0d4a63')), (.52, srgb('#17788c')), (.66, srgb('#3fb3b0'))]); es = s.rampa(s.conta('ADD', s.conta('ADD', n1, s.conta('MULTIPLY', n2, .30)), usa(s, 'mar_f')), [(.80, (0, 0, 0)), (.83, (1, 1, 1))]); cor = s.mistura(es, cor, srgb('#e6fbf6')); cor = s.mistura(1., cor, s.n('ShaderNodeCombineColor', {0: usa(s, 'mar_l'), 1: usa(s, 'mar_l'), 2: usa(s, 'mar_l')}).outputs[0], 'MULTIPLY')
    fr = s.n('ShaderNodeFresnel', {'IOR': 1.45, 'Normal': bu}).outputs[0]; fr = s.n('ShaderNodeMapRange', {0: fr, 1: 0., 2: .8, 3: .10, 4: .80}).outputs[0]
    return s.fim(com_nevoa(s, s.n('ShaderNodeMixShader', {0: fr, 1: s.n('ShaderNodeBsdfDiffuse', {0: cor, 'Normal': bu}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.95, .98, 1, 1), 'Roughness': .14, 'Normal': bu}).outputs[0]}).outputs[0]))
def rachado(nome, pal, claro=1.):
    """fundo do mar seco: placas de barro que se soltaram, com fresta funda"""
    s = No(nome); p = s.n('ShaderNodeNewGeometry').outputs['Position']; w = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': .5, 'Detail': 4.}).outputs; pp = s.n('ShaderNodeVectorMath', {0: p, 1: s.n('ShaderNodeVectorMath', {0: w[1], 1: (.9, .9, .0)}, operation='MULTIPLY').outputs[0]}, operation='ADD').outputs[0]; v = lambda e: s.n('ShaderNodeTexVoronoi', {'Vector': pp, 'Scale': e}, feature='DISTANCE_TO_EDGE', voronoi_dimensions='2D').outputs[0]; a, b = v(.55), v(1.7)
    k = s.rampa(a, [(.010, (0, 0, 0)), (.050, (1, 1, 1))]); k2 = s.rampa(b, [(.008, (.45, .45, .45)), (.05, (1, 1, 1))]); n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 1.3, 'Detail': 6.}).outputs[0]; c = s.rampa(n, [(.30+.40*i/(len(pal)-1), srgb(h)) for i, h in enumerate(pal)]); c = s.mistura(1., c, k2, 'MULTIPLY'); c = s.mistura(k, srgb('#1a1210'), c)
    al = s.conta('ADD', s.conta('MULTIPLY', s.n('ShaderNodeRGBToBW', {0: k}).outputs[0], .8), s.conta('MULTIPLY', n, .35)); return s.fim(com_nevoa(s, s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': s.n('ShaderNodeBump', {'Height': al, 'Strength': .8, 'Distance': .16}).outputs[0]}).outputs[0]))
def pintado(nome, brilho=0.):
    """tinta de fábrica que enferruja: 'ferru' 0 = nova, 1 = oitenta anos depois. O navio, os guindastes e os contêineres do porto usam a mesma"""
    s = No(nome); p = s.n('ShaderNodeTexCoord').outputs['Object']; c0 = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; q = lambda e, d, w=(1, 1, 1): s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: w}, operation='MULTIPLY').outputs[0], 'Scale': e, 'Detail': d}).outputs[0]; n1, n2 = q(.22, 5.), q(.55, 4., (1., 1., .16)); f = usa(s, 'ferru')
    fe = s.rampa(q(1.1, 6.), [(.32, srgb('#3a1c16')), (.46, srgb('#6e3420')), (.58, srgb('#a2562c')), (.70, srgb('#c98a50'))]); m = s.n('ShaderNodeMapRange', {0: s.conta('ADD', s.conta('ADD', s.conta('MULTIPLY', n1, .55), s.conta('MULTIPLY', n2, .45)), s.conta('MULTIPLY', f, .40)), 1: .74, 2: .80}).outputs[0]; m = s.conta('MULTIPLY', m, s.n('ShaderNodeMapRange', {0: f, 1: 0., 2: .15}).outputs[0]); gasta = s.mistura(s.conta('MULTIPLY', f, .62), c0, s.mistura(1., s.n('ShaderNodeRGBToBW', {0: c0}).outputs[0], srgb('#d8c0a0'), 'MULTIPLY')); c = s.mistura(m, gasta, fe)
    sh = s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': s.n('ShaderNodeBump', {'Height': s.conta('MULTIPLY', m, n2), 'Strength': .5, 'Distance': .2}).outputs[0]}).outputs[0]
    if brilho: sh = s.n('ShaderNodeMixShader', {0: s.conta('MULTIPLY', brilho, s.conta('SUBTRACT', 1., f)), 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .15}).outputs[0]}).outputs[0]
    return s.fim(com_nevoa(s, sh))
valor('ferru'); valor('mar_f'); valor('mar_t'); valor('mar_l'); valor('noite'); valor('fogo_b'); valor('lamp'); MT.update(novo=pintado('novo'), verniz=pintado('verniz', .10), janq=luzinha('janq', '#ffd08a', 'noite'), acesa=luzinha('acesa', '#ffe0a8', 'lamp'), bomba=luzinha('bomba', '#ffe6c0', 'fogo_b'), mar=mar(), cais=d9.metal('cais', 'concrete042c', 5., None, brilho=.08, claro=1.7), pedra=ce.pinta('pedra_cais', ('#6e6a72', '#8f8a8c', '#aea69e', '#c4bcae'), .7, relevo=.5), espuma=ce.liso('espuma', '#f2fbfa'), verde=ce.pinta('morro', ('#2f6a4a', '#4a8a52', '#74a85a', '#9cbf6a'), .06, relevo=.3), barro=rachado('barro', ('#5a4636', '#77603f', '#937a50', '#ab9468')))
# ---------- céus pintados (o mar reflete o mesmo céu que a câmera vê) ----------
from PIL import ImageFilter
CW, CH = 6144, 3072; U = lambda az: (.25+az/(2*PI)) % 1*CW; Vv = lambda el: (.5-el/PI)*CH; cc = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)
def nuvem(im, az, el, t, cores, g, chata=.62):
    """nuvem pintada: gomos redondos, cada um com o seu claro (lado do sol) e a sua sombra, barriga reta e esfumada"""
    t = t*CW/4096; x, y = U(az), Vv(el); w, h = int(t*5), int(t*3); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); C = np.zeros((h, w, 3), np.float32); A = np.zeros((h, w), np.float32); X, Y = w/2, t*2.2; so, me_, lu = (cc(c).astype(np.float32) for c in cores)
    L = [(g.uniform(-1.6, 1.6), g.uniform(0, 1.), g.uniform(.26, .56)) for _ in range(30)]; L = sorted([(a, b*(1-(abs(a)/1.75)**1.5)*1.05, q*(1-.5*abs(a)/1.7)) for a, b, q in L], key=lambda q: -q[1])
    for a, b, q in L:
        px, py, rr = X+a*t, Y-b*chata*t, q*t; x0, x1, y0, y1 = max(0, int(px-rr-3)), min(w, int(px+rr+3)), max(0, int(py-rr-3)), min(h, int(py+rr+3)); dx, dy = (xx[y0:y1, x0:x1]-px)/rr, (yy[y0:y1, x0:x1]-py)/rr; d = np.hypot(dx, dy); m = np.clip((1-d)*rr*.16, 0, 1); k = np.clip(.66+.26*dx-.36*dy+.42*b, 0, 1)[..., None]; c = np.where(k < .5, so+(me_-so)*k*2, me_+(lu-me_)*(k*2-1)); m3 = m[..., None]; C[y0:y1, x0:x1] = C[y0:y1, x0:x1]*(1-m3)+c*m3; A[y0:y1, x0:x1] = 1-(1-A[y0:y1, x0:x1])*(1-m)
    C = np.where(A[..., None] > .02, C/np.maximum(A[..., None], .02), me_); A *= np.clip((Y+t*(.05+.05*np.sin(xx/t*2.1+X))-yy)/(t*.16), 0, 1); im.paste(Image.fromarray(C.clip(0, 255).astype('uint8')), (int(x-X), int(y-Y)), Image.fromarray((A*255).astype('uint8')))
def ceu(nome, topo, meio, hor, embaixo, sol=None, halo='#fff0c8', disco=.022, estrelas=0, nuv=(), veu=0., semente=3):
    el = (.5-(np.arange(CH)+.5)/CH)*PI; a = np.clip(el/(PI/2), 0, 1)[:, None]; c = np.where(a < .16, cc(hor)+(cc(meio)-cc(hor))*(a/.16)**.8, cc(meio)+(cc(topo)-cc(meio))*np.clip((a-.16)/.5, 0, 1)**.7); c = np.where(el[:, None] < 0, cc(embaixo), c); im = np.repeat(c[:, None], CW, 1).astype(np.float32); g = RND(semente); yy, xx = np.mgrid[0:CH, 0:CW]
    if veu: n = sum(np.asarray(Image.fromarray((g.random((h, w))*255).astype('uint8')).resize((CW, CH), Image.BICUBIC), np.float32)/255*k for h, w, k in ((14, 12, .5), (40, 26, .3), (110, 60, .2))); im *= (1-veu*.5+veu*n)[..., None]
    if estrelas:
        for _ in range(estrelas): x, y, q = g.integers(4, CW-4), int(Vv(g.random()**.8*1.35+.03)), g.choice([1, 2, 2, 3]); im[y:y+q, x:x+q] += 190*g.uniform(.3, 1)
    if sol is not None: d = np.hypot((xx-U(sol[0]))*math.cos(sol[1]), yy-Vv(sol[1]))/CW*2*PI; w = sum(k*np.exp(-(d/q)**1.3) for q, k in ((.62, .35), (.22, .45), (.07, .6))); im = im+(cc(halo)-im)*np.clip(w, 0, 1)[..., None]; k = np.clip((disco-d)*CW/2/PI/2, 0, 1)[..., None]; im = im*(1-k)+cc('#fffdf0')*k
    im = Image.fromarray(im.clip(0, 255).astype('uint8')); [nuvem(im, a_, e_, t_, co, g) for a_, e_, t_, co in nuv]; w = bpy.data.worlds.new(nome); w.use_nodes = True; N = w.node_tree.nodes; ti = N.new('ShaderNodeTexEnvironment'); ti.image = pil_img('ceu_'+nome, im); b1 = N['Background']; b2 = N.new('ShaderNodeBackground'); b2.name = 'vista'; lp = N.new('ShaderNodeLightPath'); mx = N.new('ShaderNodeMixShader'); K = w.node_tree.links; K.new(ti.outputs[0], b1.inputs[0]); K.new(ti.outputs[0], b2.inputs[0]); mm = N.new('ShaderNodeMath'); mm.operation = 'MAXIMUM'; K.new(lp.outputs['Is Camera Ray'], mm.inputs[0]); K.new(lp.outputs['Is Glossy Ray'], mm.inputs[1]); K.new(mm.outputs[0], mx.inputs[0]); K.new(b1.outputs[0], mx.inputs[1]); K.new(b2.outputs[0], mx.inputs[2]); K.new(mx.outputs[0], N['World Output'].inputs[0]); return w
DIA = ('#9fbcd8', '#dcebf4', '#fffdf4'); g = RND(8); NU = [(a, e_, t, DIA) for a, e_, t in ((-.62, .30, 150), (-.28, .52, 190), (.10, .34, 120), (.36, .62, 210), (.72, .40, 150), (1.05, .26, 120), (-1.0, .5, 180), (.02, .15, 60), (.30, .12, 46), (.55, .17, 70), (-.35, .13, 56), (.85, .13, 50), (.16, .85, 230))]
CEU = dict(porto=ceu('porto', '#1f78c4', '#6fbbe6', '#fbeed2', '#2a7f92', (2.55, .7), nuv=NU), noite=ceu('noite', '#070d22', '#12204a', '#2c4676', '#0c1a30', (-1.9, .9), '#9fb8e8', .03, 2600), seco=ceu('seco', '#5f6a48', '#a8a468', '#e6d08c', '#5a4a34', (.35, .34), '#f0e2a0', .03, veu=.75, nuv=[(a, e_, t, ('#8a8258', '#aaa070', '#cbbd88')) for a, e_, t in ((.95, .20, 46), (-.9, .24, 60), (-.1, .17, 40), (.42, .15, 34))]), obra=ceu('obra', '#4c4a34', '#8f8248', '#d8a858', '#5a4a34', (.10, .30), '#f0c878', .028, veu=.85), ferve=ceu('ferve', '#4a2420', '#a04a2a', '#f0a050', '#4a2a22', (.62, .20), '#ffd890', .034, veu=.95))
print('céus', round(time.time()-t0), flush=True)
GR = {}; ATUAL = [None]; ANT = set(sc.objects)
def grupo(nome):
    global ANT; bpy.context.view_layer.update(); GR.setdefault(ATUAL[0], []).extend([o for o in sc.objects if o not in ANT]) if ATUAL[0] else None; ANT = set(sc.objects); ATUAL[0] = nome
# ---------- o porto que existia ----------
grupo('porto'); MARZ = -2.4; ce.malha('mar', [(0, -400, MARZ), (1600, -400, MARZ), (1600, 2600, MARZ), (0, 2600, MARZ)], [(0, 1, 2, 3)], MT['mar']); b = B(); g = RND(5)
b.caixa('cais', (-90, -60, -16), (-.9, 420, 0), 1.); b.caixa('pedra', (-.9, -60, -16), (0, 420, -.02), 1.05); [b.caixa('novo', (-1.15, y, .0), (-.75, y+5.6, .012), hx('#f2c23c')) for y in np.arange(-60, 300, 7.)]   # beira do cais com faixa amarela
for y in np.arange(-10, 200, 9.): b.rolo('ferro', (-.45, y, 0), (-.45, y, .38), .17, 12, .8); b.rolo('ferro', (-.45, y, .38), (-.45, y, .52), .26, 12, .9); [b.rolo('borr', (.12, y+4.5, -.9+dz), (.30, y+4.5, -.9+dz), .46, 16, 2.) for dz in (0, -.95)]
[b.caixa('ferro', (x-.05, -60, .0), (x+.05, 300, .05), 1.2) for x in (-5., -27.)]
b.obj('cais')
def guindaste_novo(y, n):
    """guindaste de contêiner recém-pintado, com o número da doca"""
    b = B(); am, ve = hx('#f2f0e6'), hx('#d8452e'); x0, x1, H = -5., -27., 30.
    for x in (x0, x1): [b.caixa('novo', (x-.7, y+s*8-.7, 0), (x+.7, y+s*8+.7, H), am) for s in (-1, 1)]; b.caixa('novo', (x-.6, y-8, 13), (x+.6, y+8, 14.4), ve); b.caixa('novo', (x-.8, y-9, H-1.6), (x+.8, y+9, H), am)
    for s in (-1, 1): b.caixa('novo', (x1, y+s*8-.5, 13), (x0, y+s*8+.5, 14.2), am); b.rolo('novo', (x1, y+s*8, 14), (x0, y+s*8, H-1), .4, 8, am); b.caixa('novo', (x1-12, y+s*2.2-.35, H), (34, y+s*2.2+.35, H+1.5), ve); b.caixa('novo', (x0-.5, y+s*2.6-.5, H), (x0+.5, y+s*2.6+.5, H+17), am); [b.rolo('novo', (x0, y+s*2.4, H+16.5), (x, y+s*2.2, H+1.5), .14, 6, am) for x in (30, 14, x1-10)]
    [b.caixa('novo', (x-.2, y-2.2, H+.3), (x+.2, y+2.2, H+.8), ve) for x in np.arange(x1-10, 34, 3.)]; b.caixa('novo', (x1-8, y-3.4, H+1.5), (x1+3, y+3.4, H+6), am); b.caixa('novo', (10, y-1.6, H-3.4), (13, y+1.6, H-.8), hx('#e9f2f6')); b.caixa('janq', (10.2, y-1.64, H-2.8), (12.8, y-1.60, H-1.4), 1.); b.rolo('verm', (x0, y, H+17), (x0, y, H+17.7), .35, 8)
    zc = 10.8 if n == 9 else 23.7; n not in (6, 9) and [b.rolo('ferro', (x, y+s, H), (x, y+s, zc+2.6), .05, 5) for x in (17, 20) for s in (-2, 2)]; b.caixa('verniz', (15.4, y-3, zc), (21.6, y+3, zc+2.6), hx(('#2f7f9a', '#d8a23a', '#c8482f')[n % 3])) if n not in (6, 9) else None; o = b.obj('guind%d' % n)
    im = Image.new('RGBA', (900, 460), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((10, 10, 890, 450), 40, fill='#1f4f7a', outline='#f2f0e6', width=22); d.text((450, 225), 'DOCA %d' % n, font=ce.fonte(168), fill='#fff6dc', anchor='mm'); decalque('placa%d' % n, im, [(x0+3.2-9.4, y-9.06, 15.2), (x0+3.2, y-9.06, 15.2), (x0+3.2, y-9.06, 20.), (x0+3.2-9.4, y-9.06, 20.)], .25)
    b = B(); b.caixa('novo', (x0-6.4, y-9., 15.), (x0+3.4, y-8.8, 20.2), am); [b.rolo('novo', (x, y-8.9, 13), (x, y-8.9, 15), .12, 6, am) for x in (x0-5, x0+2)]; b.obj('chapa_placa')
[guindaste_novo(34+i*52, 9-i) for i in range(6)]; b = B(); [b.rolo('ferro', (x, 34+s, 30), (x, 34+s, 20.6), .05, 5) for x in (17, 20) for s in (-2, 2)]; b.caixa('verniz', (15.4, 31, 18.), (21.6, 37, 20.6), hx('#2f7f9a')); CARGA9 = b.obj('carga9')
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
    b.rolo('novo', (-55, 0, 28), (-55.6, 0, 31.9), 2.6, 18, hx(casco)); b.rolo('novo', (-55.2, 0, 29.6), (-55.4, 0, 30.9), 2.68, 18, hx('#f2c23c')); b.rolo('novo', (52, 0, 13), (52, 0, 24), .35, 8, hx('#f6f2e8'))
    if carga: CO = ('#c8482f', '#2f7f9a', '#e0a23a', '#4f9a62', '#8a4f8a', '#e8e2d0', '#d86a2c', '#2f5f9a'); [b.caixa('novo', (x+.1, y+.06, 12.8+k*2.6), (x+6.0, y+2.46, 15.35+k*2.6), hx(CO[g.integers(8)], g.uniform(.85, 1.1))) for x in np.arange(-42, 38, 6.4) for y in np.arange(-12.4, 11, 2.5) for k in range(int(3+2*math.sin(x*.3)+g.integers(0, 2)))]
    return b.obj('navio_novo', p, (0, 0, giro)) if e == 1 else d9.por(b.me('navio_novo'), p, (0, 0, giro), e)
NAV = [navio_novo((18.0, 121, MARZ), -PI/2, 1, '#1f4f7a', '#e8e2d0', sem=3), navio_novo((150, 330, MARZ), PI*1.08, 1.1, '#8a2f2a', '#f2c23c', sem=5), navio_novo((330, 620, MARZ), PI*.95, 1.15, '#2f6f5a', '#e8e2d0', sem=7), navio_novo((70, 520, MARZ), PI*1.5, 1., '#3a3f5a', '#d86a2c', sem=9), navio_novo((560, 420, MARZ), PI*.2, 1.1, '#e0a23a', '#e8e2d0', sem=11)]
def veleiro(p, c, giro, e=1.): b = B(); b.perfil('verniz', [(-2.6, .9), (-1.9, 0), (1.7, 0), (3., 1.1)], -.7, .7, hx('#f6f2e8')); b.rolo('novo', (.2, 0, .8), (.2, 0, 8.), .07, 6, hx('#8a5a3a')); b.poe('novo', [(.35, 0, 1.6), (.35, 0, 7.8), (2.9, .3, 1.7), (.05, 0, 1.5), (.05, 0, 7.4), (-2.6, .35, 1.5)], [(0, 2, 1), (3, 4, 5)], hx(c)); return d9.por(b.me('veleiro'), p, (0, 0, giro), e)
VEL_ = [veleiro((x, y, MARZ), c, a, 1.6) for x, y, c, a in ((26, 40, '#fff6e2', .3), (51, 74, '#e8583a', 2.6), (62, 58, '#f2c23c', .1), (96, 150, '#fff6e2', 2.9), (40, 210, '#7fc4d8', .5), (128, 110, '#fff6e2', .2))]
b = B(); g = RND(12); CO = ('#c8482f', '#2f7f9a', '#e0a23a', '#4f9a62', '#e8e2d0', '#d86a2c')   # pátio, armazéns e a cidade antiga no morro
[b.caixa('novo', (x, y, k*2.62), (x+2.45, y+6.1, 2.55+k*2.62), hx(CO[g.integers(6)], g.uniform(.85, 1.05))) for x in np.arange(-46, -31, 2.7) for y in np.arange(4, 330, 6.6) for k in range(int(g.integers(2, 6)))]
[(b.caixa('novo', (-78, y, 0), (-52, y+26, 11), hx(c)), b.perfil('novo', [(-80, 11), (-65, 17), (-50, 11)], y-.8, y+26.8, hx('#8a4a3a')), [b.caixa('janq', (-52+.01, y+k, 5), (-51.95, y+k+2, 8), .7) for k in np.arange(2, 24, 4.)]) for y, c in zip(np.arange(-6, 330, 32.), ('#d8b48a', '#c88a6a', '#e0d2b0', '#b86a5a')*4)]
for _ in range(260): # casario que sobe o morro
    y = g.uniform(120, 720); q = g.random(); x = -95-q*150; z = 6+q*62+6*math.sin(y*.02); w, h = g.uniform(6, 11), g.uniform(6, 15); c = hx(('#f4ead2', '#e8c89a', '#e0a88a', '#d8d8d0', '#c8d8dc')[g.integers(5)]); b.caixa('novo', (x-w/2, y-w/2, z-12), (x+w/2, y+w/2, z+h), c); b.perfil('novo', [(x-w*.6, z+h), (x, z+h+w*.36), (x+w*.6, z+h)], y-w*.56, y+w*.56, hx('#b8583a')); [b.caixa('janq', (x+k-.5, y-w/2-.03, z+j), (x+k+.5, y-w/2, z+j+1.6), g.uniform(.2, 1.)) for k in (-w*.25, w*.25) for j in np.arange(1.5, h-2, 3.4) if g.random() < .6]
b.obj('cidade_velha'); ce.terreno(lambda x, y: -9+.42*max(0, -x-88)+8*math.sin(y*.02)*min(1, max(0, -x-90)/40)+3*math.sin(x*.09+y*.04)*min(1, max(0, -x-90)/40), MT['verde'], (-520, -84), (40, 1500), (50, 90)); ce.terreno(lambda x, y: -14+70*math.exp(-((x-520)/260)**2-((y-1500)/160)**2)+46*math.exp(-((x-60)/300)**2-((y-1650)/160)**2), MT['verde'], (-400, 1100), (1150, 1800), (60, 40))
b = B(); [b.rolo('novo', (150, 470, z), (150, 470, z+6), 4.6-z*.075, 18, hx('#d8452e' if i % 2 else '#f6f2e8'), 4.6-(z+6)*.075) for i, z in enumerate(np.arange(0, 30, 6.))]; b.rolo('acesa', (150, 470, 30), (150, 470, 34), 2.2, 14, 1.); b.rolo('novo', (150, 470, 34), (150, 470, 37), 3., 14, hx('#d8452e'), .3); b.rolo('pedra', (150, 470, -6), (150, 470, .6), 13, 20, 1., 9); b.obj('farol')
GEN = [(d9.por(d9.m_gente(RND(40+i), po), (x, y, 0), a), (x, y), a, po) for i, (x, y, a, po) in enumerate(((-3.2, 14, .3, 0), (-6.5, 20, 2.2, 3), (-9., 27, -1., 4), (-2.6, 30, 1.6, 1), (-12, 38, .6, 3), (-4.4, 47, 2.8, 4), (-8, 60, 0, 4), (-3, 70, 1.5, 1), (-14, 16, 1.2, 0), (-10, 9, 2.6, 4)))]
CAR = [d9.por(d9.KIT['carro'][i % 5], (0, 0, 0)) for i in range(0)]
GAIV = [d9.por(d9.m_gaivota(), (0, 0, 0), 0, 1.5) for _ in range(4)]
b = B(); g = RND(17); LP_ = [(x_*1., w_) for x_, w_ in ((64, .4), (61, 2.4), (57, 5.), (52, 7.4), (46, 10.), (39, 12.6), (32, 14.2), (24, 14.4))]   # espuma da proa, presa ao navio
for (x_, w_), e_ in zip(LP_, (1.9, 2.0, 1.8, 1.5, 1.2, .95, .75, .55)): [d9.bola(b, 'espuma', (x_+g.uniform(-2.4, 2.4), s_*(w_+g.uniform(-.2, .9)), g.uniform(-.1, .5)*e_), g.uniform(.45, .85)*e_, g.uniform(.92, 1.05), 9, .62) for s_ in (-1, 1) for _ in range(6)]
[b.poe('espuma', [(x_, s_*(15.2+(24-x_)*.10), .05), (x_-9, s_*(16.2+(33-x_)*.10), .05), (x_-9, s_*(17.0+(33-x_)*.12), .05), (x_, s_*(15.9+(24-x_)*.12), .05)], [(0, 1, 2, 3)], .95) for x_ in np.arange(24, -66, -13.) for s_ in (-1, 1)]; ESP = b.obj('espuma_proa', (0, 0, -300))
BOL = []; g = RND(23)   # bolhas do mar fervendo
for _ in range(150): y_ = 3+190*g.random()**1.9; b = None; BOL.append((None, g.uniform(.6, .6+y_*.62), y_, g.uniform(.10, .30)*(1+y_*.045), g.random(), g.uniform(.55, 1.1)))
b = B(); d9.bola(b, 'espuma', (0, 0, 0), 1., (.86, .97, .98), 10); MB_ = b.me('bolha'); BOL = [(d9.por(MB_, (x_, y_, -300)), x_, y_, r_, f_, v_) for _, x_, y_, r_, f_, v_ in BOL]
b = B(); [(b.rolo('ferro', (-2.9, y, 0), (-2.9, y, 5.2), .07, 8, .7), b.rolo('ferro', (-2.9, y, 5.2), (-1.7, y, 5.5), .05, 6, .7), b.rolo('acesa', (-1.7, y, 5.24), (-1.7, y, 5.46), .20, 12, 1.)) for y in np.arange(9, 200, 18.)]; b.obj('postes')
grupo('leito'); LEITO = -10.2; ce.terreno(lambda x, y: LEITO+.5*math.sin(x*.11+y*.07)+.3*math.sin(x*.31-y*.23), MT['barro'], (-.5, 420), (-70, 1300), (170, 260), nome='leito_mar'); grupo('familia_l'); LP = [ce.luz((-1.7, y, 5.), '#ffcf8a', 0, .12) for y in (9, 27, 45)]
# ---------- as nove bolas de fogo no horizonte ----------
grupo('bombas'); BO = [] # (azimute, instante, tamanho)
BOMBAS = [(.53+.0675*i, tq, k, v) for i, tq, k, v in ((4, 10.75, 1.0, 0), (1, 11.55, .80, 1), (7, 12.25, .86, 2), (3, 12.75, .60, 2), (6, 13.30, .66, 0), (0, 13.75, .62, 1), (8, 14.10, .70, 0), (2, 14.40, .56, 0), (5, 14.65, .60, 1))]   # azimute, segundo do filme, tamanho, forma da nuvem
for az, t0b, e_, _v in BOMBAS: b = B(); d9.bola(b, 'bomba', (0, 0, 0), 26*e_, 1., 16); BO.append(b.obj('bomba', (math.sin(az)*1100, math.cos(az)*1100, 6)))
SOLB = ce.luz((0, 0, 0), '#ffe2b0', 0, tipo='SUN'); SOLB.data.angle = .02
# ---------- o mar seco ----------
grupo('seco'); alt = lambda x, y: .22*math.sin(x*.35+y*.21)+.16*math.sin(x*.8-y*.5)+.02*max(0, y-20)+.0016*max(0, abs(x)-14)**2; ce.terreno(alt, MT['barro'], (-260, 260), (-14, 620), (260, 240))
def navio_seco(o, p, giro, tomb, quilha, e=1.): s_ = d9.por(o.data, p, 0, e); s_.rotation_mode = 'XYZ'; s_.rotation_euler = (tomb, quilha, giro); return s_   # a MESMA malha do porto; quem muda é a tinta (chave 'ferru')
navio_seco(NAV[0], (6., 101, 1.2), -PI/2-.22, -.22, .02); navio_seco(NAV[1], (92, 330, .5), PI*1.18, -.26, .04, 1.1); navio_seco(NAV[2], (-150, 420, .5), PI*.1, .22, .03, 1.1)
d9.guindaste(46, 220, e=1.2, giro=.9); [o for o in sc.objects if o.name.startswith('guindaste')][-1].rotation_euler = (.0, -.16, .9)
b = B(); g = RND(21)
for _ in range(70): x, y = g.uniform(-30, 30), g.uniform(6, 90); (abs(x) > 5.5 and y > 11 and abs(x) > .22*y and not (x > 0 and abs(x-(2.8+.5*(y-15))) < 2.8 and y < 45)) and b.caixa(('ferro', 'cont', 'lata', 'zinco')[g.integers(4)], (x-g.uniform(.2, 1.1), y-.4, alt(x, y)-.3), (x+g.uniform(.2, 1.1), y+.4, alt(x, y)+g.uniform(.1, .9)), g.uniform(.7, 1.1), tuple(g.uniform(-.5, .5, 3)))
for x, y, k in ((-10.5, 21, 1.), (18.5, 33, 1.3), (-17, 46, 1.6)): # âncoras e costelas de barco
    [b.rolo('ferro', (x+i*.9*k, y, alt(x, y)-.2), (x+i*.9*k+.2, y+(1.5+.3*math.sin(i))*k, alt(x, y)+2.6*k), .10*k, 6, .8) for i in range(6)]; [b.rolo('ferro', (x+i*.9*k, y+3.6*k, alt(x, y)-.2), (x+i*.9*k+.2, y+(2.2)*k, alt(x, y)+2.6*k), .10*k, 6, .8) for i in range(6)]; b.rolo('ferro', (x-1*k, y+1.8*k, alt(x, y)+.1), (x+6*k, y+1.8*k, alt(x, y)+.1), .16*k, 8, .8)
b.obj('restos'); MT['acido'] = d9.aceso('acido', '#8dff5a', 1.5); [ce.malha('poca_acida', [(x+math.cos(a)*q*(1+.25*math.sin(a*3+x)), y+math.sin(a)*q*.55*(1+.2*math.sin(a*2+y)), alt(x, y)+.12) for a in np.arange(26)/26*6.2832], [tuple(range(26))], MT['acido']) for x, y, q in ((8.4, 14, 1.7), (-12, 30, 3.2), (18, 52, 5.), (-16, 66, 5))]; [ce.luz((x, y, 1.4), '#7dff5a', e_, .6) for x, y, e_ in ((8.4, 14, 90), (-12, 30, 260), (18, 52, 600))]
FILA_ = [d9.por(d9.m_gente(RND(60+i), 4 if i % 4 else 3), (0, 0, 0)) for i in range(9)]; b = B(); b.caixa('ferro', (-.07, -.07, 0), (.07, .07, .03), 1.4); b.caixa('lamp', (-.05, -.05, .03), (.05, .05, .19)); b.caixa('ferro', (-.07, -.07, .19), (.07, .07, .22), 1.4); b.rolo('ferro', (0, 0, .22), (0, 0, .34), .012, 6, 1.4); LAN = [b.obj('lanterna')]+[d9.por(b.me('lanterna_'), (0, 0, 0)) for _ in range(5)]; LL = [ce.luz((0, 0, 0), '#ffb45a', e_, .06) for e_ in (46, 26, 26, 26)]
# ---------- a obra: a cidade sobe peça por peça ----------
grupo('obra'); altO = lambda x, y: .06*math.sin(x*.5+y*.3)*min(1, max(0, abs(y-2)-3)/6)+.0012*max(0, abs(x)-9)**2; ce.terreno(altO, MT['barro'], (-70, 70), (-16, 210), (140, 150), nome='chao_obra'); PECAS = []; g = RND(33)
# a cidade em três idades, sempre no mesmo lugar: est 1 = um ou dois andares, 2 = meia altura, 3 = até o teto. Só muda no corte: em cena, quem se mexe é o que tem cabo e gente puxando
for l in (-1, 1):
    an = -l*PI/2
    for j, y in enumerate(np.arange(3, 122, 9.4)):
        for f_, x in enumerate((9.9, 17.8)):
            z = 0.; topo = (g.uniform(24, 34) if f_ == 0 else g.uniform(36, 43)); k = 0; n1 = int(g.choice([0, 1, 1, 2] if f_ == 0 else [0, 1, 2, 3])); z2 = g.uniform(9, 17) if f_ == 0 else g.uniform(13, 23)
            while z < topo:
                ti = ('cont', 'cont', 'onibus', 'barraco', 'carro', 'cont', 'barraco')[g.integers(7)] if z > .5 else ('cont', 'onibus')[g.integers(2)]; me = d9.KIT[ti][g.integers(len(d9.KIT[ti]))]; L_, H_ = d9.TAM[ti]; n_ = 1 if L_ > 5 else 2; dx = l*(x+g.uniform(-.35, .35))
                for q in range(n_): PECAS.append([d9.por(me, V((dx, y+(q-.5*(n_-1))*L_*1.04+g.uniform(-.2, .2), z+.05)), (0, 0, an+g.normal(0, .03))), 1 if k < n1 else 2 if z < z2 else 3])
                z += H_+.03; k += 1
for x in np.arange(-22, 23, 6.6): # fundo da rua
    z = 0.
    while z < 40: PECAS.append([d9.por(d9.KIT['cont'][g.integers(4)], V((x+g.uniform(-.4, .4), 128, z)), (0, 0, g.normal(0, .03))), 1 if z < 2.6 and abs(x) > 8 else 2 if z < 16 else 3]); z += 2.56
CASA = [(d9.por(d9.KIT['cont'][2], (3.0, 12.6, 0), (0, 0, .04)), 1), (d9.por(d9.KIT['cont'][0], (3.1, 12.7, 2.55), (0, 0, -.03)), 2), (d9.por(d9.KIT['cont'][1], (2.9, 12.55, 5.10), (0, 0, .05)), 2), (d9.por(d9.KIT['onibus'][1], (3.0, 12.5, 7.70), (0, 0, .0)), 3), (d9.por(d9.KIT['barraco'][3], (1.2, 12.8, 10.42), (0, 0, .02)), 3), (d9.por(d9.KIT['ant'][1], (5.0, 13.6, 10.40), 0), 3)]   # a primeira casa: aparece nas três idades
ONDE_GENTE = ((-6.4, 21), (6.2, 27), (-5.6, 33), (-6.3, 19), (6.4, 25), (-6., 36), (5.8, 41))
b = B(); g = RND(41)
for _ in range(46): # sobra de chapa e tralha encostada na beira da rua
    x, y = g.uniform(3.2, 7.6)*g.choice([-1, 1]), g.uniform(5, 60)
    if x > 0 and y < 19: continue
    if -5.5 < x < 0 and y < 13: continue
    if any(math.hypot(x-p_, y-q_) < 2.1 for p_, q_ in ONDE_GENTE): continue
    b.caixa(('chapa', 'zinco', 'lata', 'ferro')[g.integers(4)], (x-g.uniform(.4, 1.1), y-.5, .0), (x+g.uniform(.4, 1.1), y+.5, g.uniform(.10, .8)), g.uniform(.7, 1.1), (g.uniform(-.12, .12), g.uniform(-.12, .12), g.uniform(-.6, .6)))
b.obj('sobras')
for i, y in enumerate(np.arange(20, 90, 6.)):
    for sx in (-1, 1): x = sx*g.uniform(5.2, 7.); a = g.uniform(0, 6); any(math.hypot(x-p_, y-q_) < 1.9 for p_, q_ in ONDE_GENTE) or d9.por(d9.KIT['bag'][i % 14], (x, y, 0), a)
b = B(); b.rolo('ferro', (0, 0, 0), (0, 0, 1), 1., 7, .9); MC_ = b.me('corda'); CORDA = [d9.por(MC_, (0, 0, -300)) for _ in range(14)]
def corda(i, a, c, r_=.020): o = CORDA[i]; a, c = V(a), V(c); d = c-a; o.location = a; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.scale = (r_, r_, d.length); o.hide_render = False
# idade 1: tripé de canos com roldana, içando a parede do segundo andar
b = B(); TP = V((3.0, 13.5, 8.3)); [b.rolo('ferro', p, TP, .10, 8, .9) for p in ((-.7, 11.4, 0), (6.7, 11.4, 0), (3.0, 17.2, 0))]; b.rolo('ferro', TP-V((.16, 0, .30)), TP-V((-.16, 0, .30)), .24, 14, 1.2); TRIPE = b.obj('tripe')
b = B(); b.caixa('zinco', (-1.7, -.05, 0), (1.7, .05, 2.3), .95); [b.caixa('ferro', (x-.05, -.09, 0), (x+.05, .09, 2.3), .8) for x in (-1.65, 0, 1.65)]; [b.caixa('ferro', (-1.7, -.08, z), (1.7, .08, z+.08), .8) for z in (0, 2.22)]; b.caixa('breu', (.35, -.07, .7), (1.2, .07, 1.6), 1.); PAREDE = b.obj('parede')
mo_ = d9.KIT['onibus'][1].copy(); [mo_.materials.__setitem__(i, MT['breu']) for i, k_ in enumerate(mo_.materials) if k_.name.startswith(('jan', 'farol', 'lamp', 'verm'))]; ONIB = d9.por(mo_, (0, 0, -300)); b = B(); b.caixa('ferro', (-1.4, -.16, 0), (1.4, .16, .22), .8); b.rolo('verm', (0, 0, .22), (0, 0, .7), .20, 10, 1.); GANCHO = b.obj('balancim', (0, 0, -300))
# mesa de trabalho da mãe (idade 1): dois caixotes e uma chapa
b = B(); [b.caixa('lata', (x, 7.1, 0), (x+.5, 7.6, .62), .9) for x in (.35, 1.25)]; b.caixa('chapa', (.2, 6.95, .62), (1.95, 7.75, .67), 1.15); BANCA = b.obj('banca')
# varais de luz: cada um é um fio que se estica e lâmpadas que acendem uma a uma
b = B(); d9.bola(b, 'breu', (0, 0, 0), .10, 1.6, 8); b.rolo('ferro', (0, 0, .06), (0, 0, .16), .05, 6, .8); ML0 = b.me('lampada'); b = B(); d9.bola(b, 'acesa', (0, 0, 0), .125, 1., 10); ML1 = b.me('lampada_acesa'); b = B(); b.caixa('ferro', (-.10, -.05, -.05), (.10, .05, .05), 1.2); MG_ = b.me('grampo'); VARAL = []; g = RND(52)
for i, (a, c, q, n_, est) in enumerate([((-8.2, 14.6, 7.6), (.05, 12.55, 6.0), .9, 9, 2), ((-8.4, 24, 11.5), (8.4, 22.5, 10.6), 1.4, 13, 2)]+[((-8.3, y, g.uniform(9, 24)), (8.3, y+g.uniform(-3, 3), g.uniform(9, 24)), g.uniform(1, 2.2), 13, 3) for y in np.arange(29, 118, 7.)]):
    a, c = V(a), V(c); P = [a.lerp(c, k/(n_+1))-V((0, 0, q*4*(k/(n_+1))*(1-k/(n_+1)))) for k in range(n_+2)]; b = B(); [b.rolo('borr', u, v, .03, 5, 1.) for u, v in zip(P, P[1:])] if est == 3 else None; VARAL.append(dict(P=P, a=a, c=c, q=q, est=est, fio=b.obj('fio') if est == 3 else None, seg=[d9.por(MC_, (0, 0, -300)) for _ in range(n_+1)] if est < 3 else [], gr=d9.por(MG_, (0, 0, -300)) if est < 3 else None, l0=[d9.por(ML0, p-V((0, 0, .16))) for p in P[1:-1]], l1=[d9.por(ML1, p-V((0, 0, .16))) for p in P[1:-1]]))
CASCA = []; TZ = 46.; g = RND(61)
for i, y in enumerate(np.arange(-14, 143, 7.)):
    for l in (-1, 1):
        for k in range(4): b = B(); c = ('chapa', 'zinco', 'lata', 'cont')[g.integers(4)]; q = g.uniform(.7, 1.1); b.caixa(c, (-3.7, -3.7, -.06), (3.7, 3.7, .06), q); b.caixa('ferro', (-3.7, -.14, -.34), (3.7, .14, -.06), .8); b.caixa('ferro', (-.14, -3.7, -.34), (.14, 3.7, -.06), .8); CASCA.append((b.obj('casca'), V((l*(3.5+k*7.), y, TZ+.30*((i+k) % 2)+g.uniform(-.04, .04))), l, k, (35.05, 34.1, 33.6, 33.2)[k]-1.1*abs(y-17)/133+g.uniform(0, .08)))   # segundo do filme em que cada chapa sai; as do meio fecham por último
GUI = []
for x, y, a in ((-17, 166, .16), (19, 184, -.20)): d9.guindaste(x, y, e=1.75, giro=a); GUI.append([o for o in sc.objects if o.name.startswith('guindaste')][-1])   # atrás da rua, lança a 47 m: acima de qualquer telhado
LO = [ce.luz(p, c, 0, .5) for p, c in (((0, 6, 9), '#ffa850'), ((0, 34, 14), '#ff9440'), ((0, 74, 18), '#ffb060'), ((-5, 2, 4), '#ff9a4a'))]; LSOL = ce.luz((0, 0, -300), '#ffb060', 0, .05)
b = B(); g = RND(77); b.caixa('zinco', (-2.1, -.015, 0), (2.1, .015, 3.2), .95); [b.caixa('zinco', (x-.045, -.045, .06), (x+.045, -.015, 3.14), g.uniform(.85, 1.15)) for x in np.arange(-2., 2.05, .16)]; [b.caixa('ferro', (-2.1, -.07, z), (2.1, .05, z+.10), .9) for z in (0, 1.55, 3.10)]; [b.caixa(c, (x, -.066, z), (x+w, -.046, z+h), q) for c, x, z, w, h, q in (('cont', -1.5, .55, .9, .7, 1.1), ('lata', .3, 1.95, .8, .75, 1.2), ('chapa', -.5, 1.9, .5, .9, 1.3), ('cont', 1.0, .4, .7, .9, .9))]; [b.rolo('ferro', (x, -.07, z+.05), (x, -.095, z+.05), .030, 8, 1.4) for x in np.arange(-1.9, 2., .38) for z in (0, 1.55, 3.10)]; PASSA = b.obj('chapa_passa', (0, 0, -300))
b = B(); [d9.cabo(b, (sx*1.7, 0, 3.2), (0, 0, 12.5), 0, .025, 2) for sx in (-1, 1)]; PASSC = b.obj('cabos_passa', (0, 0, -300))
b = B(); b.caixa('chapa', (-.95, -.03, 0), (.95, .03, 1.35), .85); [b.caixa('ferro', (x-.03, -.06, 0), (x+.03, .06, 1.35), .7) for x in (-.92, 0, .92)]; b.caixa('zinco', (-.6, -.05, .35), (.2, -.03, .95), 1.1); [b.rolo('ferro', (x, -.05, z), (x, -.075, z), .028, 8, 1.4) for x in (-.55, .15) for z in (.42, .88)]; CHAPA = b.obj('chapa_levada', (0, 0, -300))
FIL2 = [(d9.por(d9.m_gente(RND(80+i), po), (x, y, z), a), est) for i, (x, y, z, a, po, est) in enumerate(((.32, 13.2, 2.57, .5, 1, 1), (5.75, 13.3, 2.57, -.6, 2, 1), (-6.4, 21, 0, 1.2, 2, 1), (6.2, 27, 0, -1.4, 3, 1), (-5.6, 33, 0, .8, 1, 1), (-6.3, 19, 0, 1.4, 2, 2), (6.4, 25, 0, -1.2, 0, 2), (-6., 36, 0, .7, 3, 2), (5.8, 41, 0, -.4, 1, 2), (5.3, 13.4, 7.66, .2, 1, 9)))]
grupo('gente'); LENCO = '#c8321f'
pele = dict(pele='#a86f47', sombra='#d1c8c3', cabelo='#2a1a20', risco='#6a4a50', iris='#5a3a22', cab=dict(semente=11, alto=(.05, 0), ondas=(10, .08), franja=.50, bico=0), penteado=M2.cachos); velho = {**pele, 'cabelo': '#cfcfd6', 'risco': '#9a9aa8'}; CS = open(M2.__file__).read(); CS = CS[CS.index('def cachecol('):CS.index('def gola_elastico(')].replace('def cachecol(', 'def cachecol_costas(').replace('o = s.L(.030+.012*i, -.098+.006*i, .434); fim = o+s.Q@V((.016+.034*i, -.008, -c))', 'c *= 1.9; o = s.L(.034-.050*i, .096+.006*i, .452); fim = o+s.Q@V((.020-.030*i, .050, -c))').replace('m = o+s.Q@V((.012+.016*i, -.018, -c*.5))', 'm = o+s.Q@V((.012-.016*i, .052, -c*.5))').replace("s.L(.014, -.098, .474), s.L(.030, -.106, .448), s.L(.036, -.100, .420)", "s.L(.004, .094, .486), s.L(.008, .104, .462), s.L(.006, .100, .434)"); assert CS.count('.096+.006') == 1 and CS.count('.104, .462') == 1
def ex(suf='', cor=LENCO): x = CS.replace("'len", "'len"+suf) if suf else CS; exec(x, M2.__dict__); return M2.cachecol_costas(cor)   # o cachecol desbota a cada época
def pano_rosto(cor='#c8b898', faixa=None):
    """pano que cobre nariz e boca. A pose manda: pano_rosto=1 no rosto, 0 caído no pescoço"""
    def cria(s):
        f = lambda d, w, h: [d.line((0, h*v, w, h*v), fill=RO.mul(cor, .74), width=9) for v in (.2, .48, .8)]+([d.rectangle((0, h*.86, w, h*.94), fill=faixa)] if faixa else []); a = s.peca('pnr', cor, 44, 14, 2.6, f=f, tam=(512, 512), pai=s.cb, esp=.0040)
        def m(p, G):
            u = p.get('pano_rosto', 1.); an = np.linspace(-112, 112, 31); C_ = [abs(q)/112 for q in an]; a.mover([M2._dir(q, 0)*M.R*mix_(.735, 1.075-.05*c, u)+V((0, .012*(1-u), mix_(-.218+.020*c, mix_(-.098, -.040, c**1.4), u))) for q, c in zip(an, C_)], [(.0050, mix_(.018, .016, u)), (.0056, mix_(.022, .048, u)), (.0060, mix_(.026, .056, u)), (.0056, mix_(.022, .048, u)), (.0050, mix_(.018, .016, u))], (0, .22*u, 1), 1)
        return m
    return cria
mix_ = lambda a, b, u: a+(b-a)*u
cri = M2.Heroi('cri', **pele, extra=ex(), roupa=dict(tronco='#f0dca8', manga='#f0dca8', calca='#3f6f8a', pe='#8a4a2c', punho='#c8a86a', detalhe='#f6ead2', barra='#5f8fa8'), arte=dict(calca=M2.jeans()))
cri_s = RO.Morador('cris', **pele, extra=ex('b', '#b8402a'), bota='#4a3024', cinto='#4a3a2c', kit=[pano_rosto('#c4b48e')], roupa=dict(tronco='#8a7a58', manga='#8a7a58', calca='#4a4e58', punho='#6a5a40', punho_liso=1, luva='#6a4a34', detalhe='#c8b890'), arte=dict(calca=RO.calca_carga('#5a4030')))
adu = RO.Morador('adu', **pele, extra=ex('c', '#a4402c'), kit=[RO.cinto_ferramentas(), RO.joelheira(), pano_rosto('#b8a47c')], roupa=dict(tronco='#8a5a34', manga='#8a5a34', calca='#454a5c', punho='#5a3620', punho_liso=1, luva='#6a4328', detalhe='#e8d0a0'), arte=dict(tronco=RO.casaco_solda(), manga=RO.manga_solda(), calca=RO.calca_carga()))
ido = RO.Morador('ido', **velho, extra=ex('d', '#8a4634'), kit=[RO.poncho('#5a5a4c', '#b8863a'), pano_rosto('#a8977a')], roupa=dict(tronco='#6a5a48', manga='#6a5a48', calca='#3f3f48', punho='#4a3a2c', punho_liso=1, luva='#5a4030', detalhe='#d8c8a0'), arte=dict(calca=RO.calca_carga('#4a3a30')))
mae = M2.Heroi('mae', pele='#c98a5a', sombra='#d1c8c3', cabelo='#3a2018', risco='#7a5a4a', iris='#5a3a22', cab=dict(semente=3, alto=(.02, 0), ondas=(10, .05), franja=.47, bico=0), penteado=M2.franja_coques, extra=M2.gola_elastico('#e9dcc4', '#2f7f9a'), roupa=dict(tronco='#2f7f9a', manga='#2f7f9a', calca='#e0cfa8', pe='#8a3a2c', punho='#f3ead8', detalhe='#f3ead8', barra='#c8b088'), arte=dict(calca=M2.jeans('#8a7040', False)))
pai = RO.Morador('pai', pele='#8a5636', sombra='#cbbfc4', cabelo='#1c1218', iris='#4a2a1a', cab=dict(semente=6, alto=(.03, 0), ondas=(10, .06), franja=.50, bico=0), penteado=RO.cachos, bota='#4a3426', kit=[RO.cinto_ferramentas(itens=('chave',))], roupa=dict(tronco='#e8dcc0', manga='#e8dcc0', calca='#3a4a6a', punho='#b8a888', punho_liso=1, luva='#6a4a34', detalhe='#e8b52c'), arte=dict(tronco=RO.colete_rua('#e8b52c', 'DOCA 9'), manga=RO.manga_solda('#d8ccb0', '#c8b890', None, False)))
mae_s = RO.Morador('maes', pele='#c98a5a', sombra='#d1c8c3', cabelo='#3a2018', risco='#7a5a4a', iris='#5a3a22', cab=dict(semente=3, alto=(.02, 0), ondas=(10, .05), franja=.47, bico=0), penteado=M2.franja_coques, bota='#5a4030', cinto='#4a3428', kit=[pano_rosto('#7f98a0')], roupa=dict(tronco='#4f7480', manga='#4f7480', calca='#8a7c60', punho='#c8bca0', punho_liso=1, luva='#6a4a34', detalhe='#d8ccb0'), arte=dict(calca=RO.calca_carga('#6a5030')))
def com_pano(i, cor): k = RO.GENTE[i]['kit']; RO.GENTE[i]['kit'] = lambda: k()+[pano_rosto(cor)]; m = RO.morador(i); RO.GENTE[i]['kit'] = k; return m
POVO = [com_pano(0, '#8a9a8c'), com_pano(1, '#c8a878'), com_pano(2, '#b8b0a4')]; TODOS = [cri, cri_s, adu, ido, mae, pai, mae_s, *POVO]; E9.liga_na_luz(); E9.luz_unica(); [setattr(h.raiz, 'scale', (.70,)*3) for h in (cri, cri_s)]; FIOC = d9.B() if False else None
[setattr(o, 'pass_index', i) for i, h in enumerate(TODOS, 1) for o in h.raiz.children_recursive]; IDV = {h.nome: i for i, h in enumerate(TODOS, 1)}; PASSA.pass_index, CHAPA.pass_index = 30, 31; grupo('fim'); SOL = ce.luz((0, 0, 0), '#fff0d0', 3., tipo='SUN'); SOL.data.angle = .012; CHEIA = ce.luz((0, 0, 0), '#8fc0f0', 1., tipo='SUN'); CHEIA.data.angle = .6; CHEIA.data.use_shadow = False; d9.leve(); print('mundo', round(time.time()-t0), 'objetos', len(sc.objects), flush=True)
# ==== daqui para baixo é relido a cada pedido do servidor ====
CENAS = [('rosto', 0, 96), ('porto', 96, 282), ('noite', 282, 390), ('olhos', 390, 456), ('abraco', 456, 537), ('ferve', 537, 648), ('seco', 648, 792), ('crianca', 792, 882), ('adulto', 882, 990), ('velho', 990, 1044), ('fecha', 1044, 1095), ('alivio', 1095, 1140)]; LONGE = (0, 0, -400); EF = []; EXTRA = {}; VEL = {}
lim = lambda x: max(0., min(1., x)); suave = lambda x: x*x*(3-2*x); e = lambda t, a, b: suave(lim((t-a)/(b-a))); mix = lambda a, b, u: a+(b-a)*u; v3 = lambda a, b, u: V(a).lerp(V(b), u); sen_ = lambda t, w, k=1., p=0.: k*math.sin(t*w+p); rz = lambda a: Matrix.Rotation(a, 3, 'Z')
E1 = open(os.path.join(AQ, 'ep1.py')).read(); exec(compile(E1[E1.index('def spline('):E1.index('COST = [')], 'ep1', 'exec'), globals()); exec(compile(T_[T_.index('def ef('):T_.index('BRAVO, MEDO')], 'q', 'exec'), globals())
def forca_ceu(luz, vista): N = sc.world.node_tree.nodes; N['Background'].inputs[1].default_value = luz; N['vista'].inputs[1].default_value = vista
def direcao(az, el): return V((math.sin(az)*math.cos(el), math.cos(az)*math.cos(el), math.sin(el)))
def aponta(l, az, el, en, cor=None): # sol que VEM de (az, el)
    l.rotation_euler = direcao(az, el).to_track_quat('Z', 'Y').to_euler(); l.data.energy = en
    if cor: l.data.color = srgb(cor)[:3]
def hexa_mix(a, b, u): return '#%02x%02x%02x' % tuple(int(mix(x, y, lim(u))) for x, y in zip(cc(a), cc(b)))
def mira(de, para, lente, rola=0., pele='#f0d0b0', lado=(-.72, .35, .62), brilho=.6, de_onde=None):
    d9.mira(cam, de, para, lente, rola); R_ = cam.matrix_basis.to_3x3(); E9.luz_desenho(V(de_onde) if de_onde else R_@V((lado[0], lado[2], lado[1])), pele); E9.brilho_gente(brilho)
def limpa(*gr):
    [setattr(h.raiz, 'location', LONGE) for h in TODOS]; [setattr(o, 'location', LONGE) for o in FILA_+LAN]; [setattr(l.data, 'energy', 0) for l in LL+LO+LP+[LSOL, SOLB]]
    for k, L in GR.items():
        if k != 'gente': [setattr(o, 'hide_render', k not in gr) for o in L]
def mescla(p, q, u):
    """entre duas poses: número mistura, rosto e texto trocam no meio"""
    o = {}
    for k in {**p, **q}:
        a, b = p.get(k, M.PADRAO.get(k)), q.get(k, M.PADRAO.get(k)); a = b if a is None else a; b = a if b is None else b
        if isinstance(a, (dict, str)): o[k] = b if u > .5 else a
        elif hasattr(a, '__len__') or hasattr(b, '__len__'): n = len(a) if hasattr(a, '__len__') else len(b); a = a if hasattr(a, '__len__') else (a,)*n; b = b if hasattr(b, '__len__') else (b,)*n; o[k] = tuple(mix(x, y, u) for x, y in zip(a, b))
        else: o[k] = mix(a, b, u)
    return o
def local(h, w, pos, giro): return tuple(rz(-giro)@(V(w)-V(pos))/h.raiz.scale.x)
def anda(v, *q): # velocidade de quem se mexe (m/s), para o borrão de movimento saber que não é só a câmera
    for h in q: VEL[h if isinstance(h, int) else IDV[h.nome]] = tuple(V(v)/30)
def passo(h, p0, d, s, P=.34, solo=None, para=0., alto=.085, lar=.068, **q):
    """caminhada com o pé de apoio CRAVADO no mundo; quem anda é o corpo. s = metros andados desde p0, P = meio ciclo; devolve a pose"""
    solo = solo or (lambda x, y: 0.); d = V(d).normalized(); te = math.atan2(d.x, -d.y); R_ = rz(te); k_ = h.raiz.scale.x; u = s/(2*P); c = V(p0)+d*s; base = solo(c.x, c.y); O = V((c.x, c.y, base)); osc = math.cos(4*math.pi*(u-.05)); gi = math.cos(2*math.pi*u)*(1-para)
    p = dict(pos=tuple(O), giro=te, quadril=(.016*math.sin(2*math.pi*(u-.05))*(1-para), 0, mix(.872-.018*osc, .880, para)), torce=.12*gi, tomba=.025*math.sin(2*math.pi*(u-.05))*(1-para), inclina=.05)
    for cc_, l, o in (('E', -1, 0.), ('D', 1, .5)):
        w_ = u+o; n = math.floor(w_); ph = w_-n
        def planta(k): a = V(p0)+d*((k-o+.30)*2*P)+R_@V((l*lar*k_, 0, 0)); return V((a.x, a.y, solo(a.x, a.y)))
        w0, w1 = planta(n), planta(n+1); lo = lambda e_, pt: (R_@V((0, -pt, 0))-R_@Matrix.Rotation(e_, 3, 'X')@V((0, -pt, 0)))*k_
        if ph < .60: ee = (-.30*(1-suave(ph/.10)) if ph < .10 else .66*suave(lim((ph-.40)/.20)))*(1-para); w = w0+lo(ee, .125 if ee > 0 else -.05)
        else:
            x = (ph-.60)/.40; w = w0.lerp(w1, x*x*(3-2*x)*.55+x*.45); ee = (mix(.66, -.30, suave(x*1.25)) if x < .8 else -.30)*(1-para); w.z += alto*k_*math.sin(math.pi*min(1, x*1.04))*(1-para)+.03*k_*(1-x)*(1-para)
            if x < .5: w += lo(.66*(1-para), .125)*(1-suave(x*2))
        p['pe'+cc_] = tuple(rz(-te)@(w-O)/k_); p['bico'+cc_] = ee; p['virap'+cc_] = l*.10; b = -l*gi; p['mao'+cc_] = (l*(.200+.01*abs(b)), -.035-.19*b, .800+.05*abs(b)); p['cot'+cc_] = (l*.45, 1., -.1); p['dedos'+cc_] = .35
    return {**p, **q}
def puxa(h, pos, giro, alvo, wE, wD, forca, **q):
    """puxa corda: pés largos, corpo cai para trás na força e volta quando a mão corre para pegar mais corda"""
    f_ = forca; k = dict(pos=pos, giro=giro, quadril=(0, .02+.10*f_, .80-.03*f_), inclina=mix(.16, -.20, f_), torce=.10, peE=(-.13, -.27, 0), peD=(.13, .23, .02), bicoD=.30*f_+.12, bicoE=-.05, virapE=-.15, virapD=.5, maoE=local(h, wE, pos, giro), maoD=local(h, wD, pos, giro), dedosE=.88, dedosD=.88, cotE=(-1, .5, -.6), cotD=(1, .5, -.6), punhoE=(.3, 0), punhoD=(.3, 0)); h.pose(**{**k, **q})
def onde(h, p): bpy.context.view_layer.update(); return h.cb.matrix_world@V(p)   # ponto da cabeça no mundo
def olhos_de(h): return [onde(h, V((s_*.238, -.968, -.076))*M.R*1.01) for s_ in (-1, 1)]
def gente_viva(t):
    for i, (o, (x, y), a, po) in enumerate(GEN):
        if po in (3, 4): L_ = 9.; u = (t*.9+i*3.7) % (2*L_); v = u < L_; s_ = (u if v else 2*L_-u)-L_/2; d = V((math.sin(a), -math.cos(a), 0)); q = V((x, y, 0))+d*s_; q.x = min(q.x, -1.8); o.location = q+V((0, 0, .04*abs(math.sin(t*6+i)))); o.rotation_euler = (0, .05*math.sin(t*6+i), a+(0 if v else PI))
        else: o.rotation_euler = (0, .05*math.sin(t*1.8+i), a)
def gaivotas(t, c, d, v=5., e_=2.1):
    for i, o in enumerate(GAIV): p = V(c)+V(((0, 2.6, -1.9, 4.6)[i], (0, 3.4, 5.6, 7.2)[i], (0, 1.1, 1.9, .3)[i]))+V(d)*v*t+V((math.sin(t*.8+i), 0, .4*math.sin(t*1.1+i*2))); o.location = p; b_ = math.sin(t*(6+i*.5)+i*1.7)*(.35+.65*lim(math.sin(t*.9+i*1.9)+.6)); o.scale = (e_, e_, e_*(1.3+2.6*b_)); o.rotation_euler = (.10*math.sin(t+i), .20*math.sin(t*.8+i), math.atan2(d[0], -d[1]))
def frota(t, baixo=0.):
    """navios e veleiros no relógio do porto (t = segundos do filme); baixo = quanto o mar já desceu"""
    chega = 27.*(1-lim((t-0.)/9.4))**1.35 if t < 9.4 else 0.; NAV[0].location = (18., 121+chega, MARZ+.08*math.sin(t*.8)-baixo); NAV[0].rotation_euler = (.006*math.sin(t*.7), 0, -PI/2)
    for i, (o, v_) in enumerate(zip(NAV[1:], (2.6, 2.2, 0, 2.6)), 1): p0 = o.get('p0') or list(o.location); o['p0'] = p0; g_ = o.rotation_euler.z; o.location = V(p0)+V((math.cos(g_), math.sin(g_), 0))*t*v_+V((0, 0, .10*math.sin(t*.7+i)-baixo))
    for i, o in enumerate(VEL_): p0 = o.get('p0') or list(o.location); o['p0'] = p0; g_ = o.rotation_euler.z; o.rotation_euler.x = .07*math.sin(t*1.1+i*1.9); o.location = V(p0)+V((math.cos(g_), math.sin(g_), 0))*t*1.2+V((0, 0, -baixo))
    ESP.location = NAV[0].location+V((0, 0, .02)); f_ = .25+.75*lim(chega/14) if t < 9.4 else 0; ESP.scale = (1, 1+.02*math.sin(t*7), max(.02, f_*(1+.12*math.sin(t*5.3)))); ESP.rotation_euler = (0, 0, -PI/2); ESP.hide_render = f_ <= .02
def porto_base(novo, t):
    if novo: limpa('porto', 'familia_l'); sc.world = CEU['porto']; d9.nevoa('#cfe4ea', '#bfe0e4', 40, 1500, 120.); poe_valor('noite', 0.); poe_valor('lamp', .9); poe_valor('ferru', 0.); poe_valor('mar_f', 0.); [setattr(q[0], 'location', LONGE) for q in BOL]; [setattr(o, 'hide_render', False) for o in VEL_+NAV]
    forca_ceu(.95, 1.); poe_valor('mar_t', t); poe_valor('mar_l', 1.); MARO.location.z = 0; aponta(SOL, 2.45, .72, 4.3, '#ffe8c0'); aponta(CHEIA, -.6, 1.0, .55, '#a8d4ff'); gente_viva(t); frota(t)
MARO = next(o for o in GR['porto'] if o.name.startswith('mar'))
PCRI = (-1.0, 3.6, 0)
def rosto(t, T, f, novo): # A1: a cara de quem conta a história, feliz, com o porto atrás
    porto_base(novo, T); gaivotas(t, (4.2, 26, 8.5), (-.95, .20, .04), 2.4); ri = .5+.5*math.sin(t*7.5); vira = e(t, 2.35, 3.0); g_ = -.34+.55*vira
    cri.pose(pos=PCRI, giro=g_, maoD=(.07, -.17+.004*ri, 1.20), cotD=(1, .3, -.7), dedosD=.72, punhoD=(.2, 0), maoE=tuple(v3((-.27, -.05, .86), (-.34, -.22, 1.34+.05*math.sin(t*9)), e(t, .2, .7)*(1-e(t, 2.0, 2.5)))), dedosE=MA['aberta'], punhoE=(0, .35*math.sin(t*9)), cotE=(-1, .3, -.4), quadril=(.008*math.sin(t*2.2), 0, .885+.007*ri*(1-vira)), inclina=.03+.02*ri*(1-vira), cabeca=.05*math.sin(t*1.7), queixo=-.10+.05*ri*(1-vira)-.10*vira, olhar=.10*math.sin(t*1.2)+.35*vira, rosto=dict(boca='riso', olho=1.05, modo='feliz' if .55 < t < 1.75 else '', px=.5*vira, sobry=.35), pano=(.10+.04*math.sin(t*3.3), .07+.03*math.sin(t*4.1), .05+.03*math.sin(t*5)))
    pai.pose(pos=(-1.16, 4.62, 0), giro=-.10, maoE=(-.24, -.04, .84), maoD=(.30, -.34, 1.06), cotD=(1, .4, -.4), dedosD=.35, queixo=.20-.12*vira, olhar=.42*(1-vira)+.55*vira, cabeca=.03*math.sin(t*1.1), rosto=dict(boca='sorriso', px=.4), quadril=(0, 0, .885+.004*math.sin(t*2.2)))
    F_ = V((-1.0, 3.6, 1.10)); c = F_+V((-.62, -1.62, .02)).lerp(V((-.50, -1.42, .0)), t/3.2); mira(c, F_+V((.06, 0, .035)), 31., .008*math.sin(t*.7), '#fff0dc', (-.5, .5, .7), .74); EXTRA['foco'] = (1.75, .55)
def porto(t, T, f, novo): # A2: a câmera recua da criança e mostra tudo sem largar dela
    porto_base(novo, T); gaivotas(t, (-1.0, 21, 9.), (.72, .60, .05), 2.6); ac = math.sin(t*6.2); g_ = PI-.42; sobe = e(t, .5, 1.0)*(1-e(t, 4.4, 5.0))
    cri.pose(pos=PCRI, giro=g_, maoD=tuple(v3((.27, -.04, .84), (.34, -.12, 1.62+.04*ac), sobe)), cotD=(1, .2, .1), dedosD=MA['aberta'], punhoD=(0, .35*ac*sobe), maoE=(-.22, -.10, .98), dedosE=.5, peE=(-.09, .02, 0), peD=(.09, -.03, .05*max(0, math.sin(t*2.4))*sobe), quadril=(.012*math.sin(t*2), 0, .885+.010*abs(math.sin(t*3.1))*sobe), cabeca=.05*math.sin(t*1.4), olhar=-.10+.12*math.sin(t*.7), queixo=-.10, rosto=dict(boca='riso', sobry=.5), pano=(-.16+.05*math.sin(t*3.3), -.10+.04*math.sin(t*4.1), .06+.03*math.sin(t*5)))
    pai.pose(pos=(-1.78, 4.05, 0), giro=PI-.62, maoD=tuple(v3((.30, -.02, .90), (.30, -.42, 1.52), e(t, 1.7, 2.3)*(1-e(t, 4.6, 5.2)))), dedosD=MA['aponta'] if 1.9 < t < 4.9 else .4, cotD=(1, .3, -.3), maoE=(-.20, .02, .86), dedosE=.4, cabeca=.04*math.sin(t*.9), olhar=-.30+.45*e(t, 3.4, 4.2), queixo=.02, rosto=dict(boca='sorriso'), quadril=(0, 0, .885+.004*math.sin(t*2.2)))
    c = spline([(0., (-2.9, -.9, 1.45), (1.2, 12., 1.9), 19.), (1.8, (-3.7, -3.3, 2.0), (.9, 20., 4.0), 17.8), (3.6, (-4.6, -5.4, 2.65), (.3, 30., 6.2), 17.), (6.4, (-4.8, -5.9, 2.8), (.3, 30., 6.4), 17.)], t); mira(V(c[:3]), V(c[3:6]), float(c[6]), 0., '#fff0dc', (-.5, .5, .7), .72)
    if t > .3: w = lim((t-.3)/3.); p = NAV[0].location+V((0, 56, 34)); [ef('rolo_vapor', tuple(p+V((1.5*u*6, -2., 2+u*13))), 2.2+4.*u, .75*(1-u)*min(1, (t-.3)/.4)*(1-e(t, 3.2, 4.)), i) for i, u in enumerate(((k*.2+t*.35) % 1 for k in range(5)))]   # o apito solta vapor
# ---------- a noite: a luz de cada bomba nasce depressa e morre devagar ----------
OF = V((-2.6, 2.6, 0)); AZ_ = .80; FF = direcao(AZ_, 0); DD = V((FF.y, -FF.x, 0))
def bombas(T, ganho=1.):
    I = [0. if T < b_[1] else min(1, (T-b_[1])/.07)*(.60*math.exp(-(T-b_[1])/.42)+.40*math.exp(-(T-b_[1])/3.4))*b_[2]**.5 for b_ in BOMBAS]; so = sum(I); luz = so/(1+.42*so); az = sum(i*b_[0] for i, b_ in zip(I, BOMBAS))/so if so > 1e-4 else AZ_
    for o, b_ in zip(BO, BOMBAS): o.scale = (max(.001, (lim((T-b_[1])/.10)*math.exp(-max(0, T-b_[1])/1.6)*b_[2])**.5),)*3; o.location.z = 10+40*b_[2]*lim((T-b_[1])/2.); o.hide_render = T < b_[1]
    ap = 1-e(T, 13.55, 13.8); poe_valor('noite', .9*mix(.12, 1, ap)); poe_valor('lamp', 5.*ap); [setattr(l.data, 'energy', 70*ap) for l in LP]; poe_valor('fogo_b', 7.); poe_valor('mar_t', T+20); poe_valor('mar_l', .22+.60*luz); forca_ceu((.62+1.7*luz)*ganho, .80+.55*luz); aponta(SOLB, az, .20, 8.5*luz*ganho, hexa_mix('#ff9448', '#ffe0b0', luz*1.1)); aponta(SOL, -1.9, .9, .45, '#9fb8f0'); aponta(CHEIA, 0, 1.2, .22, '#5f86d0')
    return luz
def pulso(T): return max([0.]+[.42*min(1, (T-b_[1])/.05)*math.exp(-(T-b_[1])/.32)*b_[2]**.3 for b_ in BOMBAS if T >= b_[1]])   # cada clarão bate no quadro inteiro e morre devagar: dá para contar
def nuvens_bomba(T, k=1.): [ef('cogumelo', tuple(direcao(a, 0)*1100), 205*z*k, T-t0b, z, v) for a, t0b, z, v in BOMBAS if T >= t0b]
def noite_base(novo):
    if novo: limpa('porto', 'familia_l', 'bombas'); sc.world = CEU['noite']; d9.nevoa('#1a2f5a', '#22406a', 30, 1500, 140.); poe_valor('ferru', 0.); poe_valor('mar_f', 0.); [setattr(o, 'hide_render', True) for o in GAIV+NAV[1:]+VEL_+[o_ for o_ in GR['porto'] if o_.name.startswith('carga9')]]; [setattr(q[0], 'location', LONGE) for q in BOL]; ESP.hide_render = True; MARO.location.z = 0
    frota(9.4); gente_viva(3.)
def noite(t, T, f, novo): # B1: horizonte limpo, um clarão por batida
    noite_base(novo); lz = bombas(T); po = lambda a, b_: tuple(OF+DD*a+FF*b_); g_ = PI-AZ_; s_ = e(T, 10.80, 11.10); m = e(T, 11.7, 12.3); m2 = e(T, 12.4, 12.9)
    cri.pose(pos=po(.02, .10), giro=g_, maoE=(-.32, -.02, 1.22), dedosE=.7, maoD=tuple(v3(v3((.26, -.04, .84), (.36, -.44, 1.42), s_*(1-m)), (.10, -.18, 1.20), m)), dedosD=MA['aponta'] if .3 < s_ and m < .3 else .7, cotD=(1, .3, -.6), inclina=-.03*s_+.03*m, cabeca=.03*math.sin(t), queixo=-.06*s_, olhar=-.3*(1-s_), rosto=SUSTO_, pano=(.03+sen_(t, 2.2, .02), -.02+.02*math.sin(t*3), .01))
    mae.pose(pos=po(-.50, .02), giro=g_-.12, maoE=tuple(v3((-.33, -.02, .98), (-.40, -.16, .96), m)), dedosE=.35, cotE=(-1, .3, -.3), maoD=tuple(v3((.24, .0, .84), (.07, -.19, 1.42), s_*(1-.3*m2))), dedosD=MA['aberta'], cotD=(1, .3, -.6), cabeca=.02*math.sin(t*1.2), olhar=.35*(1-s_)+.30*m2, queixo=-.04, tomba=.10*m, inclina=.03+.03*math.sin(t*1.7), rosto=SUSTO_, quadril=(.012*math.sin(t*1.3), 0, .885))
    pai.pose(pos=po(.62, -.10+.10*m2), giro=g_+.10, maoD=tuple(v3((.24, .0, .86), (.42, -.16, 1.00), m)), dedosD=.4, maoE=tuple(v3((-.25, -.02, .84), (-.20, -.38, 1.58), e(T, 10.82, 11.05)*(1-e(T, 11.9, 12.4)))), dedosE=MA['aberta'], cotE=(-1, .2, -.2), olhar=-.25*(1-s_)-.35*m2, inclina=.05*m+.02*math.sin(t*1.5), rosto=SUSTO_, quadril=(.010*math.sin(t*1.1+1), 0, .88))
    tr = .010*lz; q = suave(t/3.6); cp = OF-FF*mix(4.7, 4.0, q)+DD*mix(.35, .05, q)+V((0, 0, mix(2.75, 2.62, q))); mira(cp+V((math.sin(f*2.1), math.sin(f*2.7), math.sin(f*3.3)))*tr, cp+FF*30+V((0, 0, -2.7)), 20.5, 0., hexa_mix('#7f98d8', '#ffc48c', lz*1.5), (.0, .15, -.9), .24+.12*lz); nuvens_bomba(T); EXTRA['clarao'] = .18*max(0, 1-abs(T-10.79)/.09); EXTRA['ganho'] = 1.15
def olhos(t, T, f, novo): # B2: os outros clarões batem no rosto e se refletem nos olhos
    noite_base(novo); lz = bombas(T, .62); g_ = PI-AZ_; po = lambda a, b_: tuple(OF+DD*a+FF*b_); bate = max(math.exp(-(T-b_[1])/.16) if T >= b_[1] else 0. for b_ in BOMBAS); ch = e(T, 14.45, 15.05); tre = .006*math.sin(t*31)
    cri.pose(pos=po(0, .10), giro=g_, maoE=(-.10+tre, -.17, 1.19), maoD=(.10-tre, -.175, 1.18), cotE=(-1, .3, -.8), cotD=(1, .3, -.8), dedosE=.80, dedosD=.80, inclina=.02-.05*bate, queixo=-.05-.05*bate, cabeca=.03*math.sin(t*1.3)+.05*ch, olhar=.04*math.sin(t*1.1)+.22*ch, rosto=dict(boca='o', olho=1.28 if bate > .35 else 1.18, sobry=.7, sobr=-.45, px=.0), pano=(.02+sen_(t, 2.7, .02), .02, .01), quadril=(0, .02*bate, .885))
    mae.pose(pos=po(-.50+.10*ch, -.14), giro=g_+.25*ch, maoE=tuple(v3((-.40, -.20, .97), (-.37, -.27, .955), ch)), dedosE=.30, cotE=(-1, .4, .1), maoD=(.08, -.19, 1.42), dedosD=.5, cotD=(1, .3, -.6), quadril=(0, 0, mix(.885, .66, ch)), peE=(-.10, -.06*ch, 0), peD=(.10, .20*ch, .04*ch), bicoD=.6*ch, tomba=-.08*ch, inclina=.10*ch, olhar=-.45*ch, queixo=.16*ch, rosto=SUSTO_)
    pai.pose(pos=po(.62, -.42), giro=g_+.10-.35*ch, maoD=tuple(v3((.42, -.16, 1.00), (.48, -.22, .98), ch)), dedosD=.35, cotD=(1, .4, 0), maoE=(-.24, -.10, .92), olhar=.4*ch, queixo=.10, rosto=SUSTO_, inclina=.05)
    F_ = V(po(0, .10))+V((0, 0, 1.10)); c = F_+FF*mix(1.62, 1.36, suave(t/2.2))+DD*(-.34)+V((0, 0, -.03+.004*math.sin(f*2.3)*lz)); mira(c, F_+V((0, 0, -.005)), 37., .01, hexa_mix('#8ea4dc', '#ffbf84', .10+lz*1.15), None or (0, 0, 1), .30+.34*lz, FF+V((0, 0, .35))+DD*.25*math.sin(T*3)); EXTRA['foco'] = (1.55, .6)
    al = [b_ for b_ in BOMBAS if T >= b_[1]]; [ef('olhos', p, .0150, [[(.80-b_[0])*2.1, T-b_[1], b_[2]] for b_ in al]) for p in olhos_de(cri)]; EXTRA['ganho'] = 1.0+pulso(T)
def abraco(t, T, f, novo): # B3: a mãe ajoelha e cobre a criança, o pai cobre as duas
    noite_base(novo); lz = bombas(T, .85); po = lambda a, b_: tuple(OF+DD*a+FF*b_); g_ = -AZ_; u = e(T, 15.1, 15.85); pc = e(T, 15.5, 16.3); ve = e(T, 16.9, 17.25); ag = u+.35*ve; tre = .010*math.sin(t*37)*(.3+ve); vento = (.05*math.sin(t*31)*ve, -.42*ve, .10*ve+.05*math.sin(t*27)*ve)
    cri.pose(pos=po(0, 0), giro=g_+.05, quadril=(0, .03, mix(.80, .70, ag)), inclina=mix(.05, .26, ag), queixo=mix(-.05, .22, ag), olhar=.10+.12*u, maoE=(-.08, -.18, 1.02), maoD=(.08, -.19, 1.00), cotE=(-1, .3, -.8), cotD=(1, .3, -.8), dedosE=.85, dedosD=.85, peE=(-.10, -.02, 0), peD=(.10, .06, 0), rosto=dict(boca='o', olho=1.15, sobr=-.5, sobry=.6) if T < 15.75 else dict(boca='traco', olho=.1, sobr=-.6, sobry=.3), pano=vento)
    mae.pose(pos=po(-.13, .40), giro=g_-.10, quadril=(.02+tre, .04, mix(.62, .47, u)), inclina=mix(.10, .34, ag), tomba=.05, queixo=mix(0., .26, ag), olhar=.22*u, maoE=tuple(v3((-.36, -.34, .92), (-.05, -.50, .66), u)), maoD=tuple(v3((.40, -.32, .92), (.17, -.50, .74), u)), cotE=(-1, -.1, .1), cotD=(1, -.1, .1), dedosE=.45, dedosD=.45, peE=(-.13, -.16, 0), peD=(.13, .44, .06), bicoD=.95, rosto=dict(boca='traco', olho=.9, sobr=-.6, sobry=.4, py=-.6) if T < 15.95 else dict(boca='traco', olho=.1, sobr=-.6, sobry=.3), pano=vento)
    pai.pose(pos=po(.20, mix(1.25, .86, pc)), giro=g_+.12, quadril=(-.03, .10*pc, mix(.86, .74, pc)), inclina=mix(.05, .56, pc)+.10*ve, queixo=mix(.05, .12, pc), olhar=-.12, maoE=tuple(v3((-.30, -.20, 1.00), (-.30, -.64, .98), pc)), maoD=tuple(v3((.30, -.20, 1.00), (.32, -.62, .92), pc)), cotE=(-.8, .3, -.8), cotD=(.8, .3, -.8), dedosE=.25, dedosD=.25, peE=(-.17, -.20, 0), peD=(.17, .24, .02), bicoD=.25, rosto=dict(boca='dentes', olho=1., sobr=.5, sobry=.1) if T < 16.8 else dict(boca='dentes', olho=.1, sobr=.5, sobry=.1), pano=vento)
    tr = .010*lz+.045*e(T, 16.5, 17.3); q = suave(t/2.7); cp = OF-FF*mix(2.75, 2.15, q)+DD*mix(-.30, -.12, q)+V((0, 0, mix(1.06, .98, q))); mira(cp+V((math.sin(f*2.1), math.sin(f*2.7), math.sin(f*3.3)))*tr, OF+FF*6+V((0, 0, mix(1.95, 1.80, q))), 21., 0., hexa_mix('#93a6da', '#ffbe88', .30+lz*.8), (.25, .30, .55), .34+.10*lz); nuvens_bomba(T, 1.12)
    if T > 15.95: EXTRA['choque'] = mix(1100, 0, e(T, 15.95, 17.35)); EXTRA['hor'] = ponto(direcao(.8, 0)*3000)[1]
    EXTRA['clarao'] = e(T, 17.10, 17.92)**1.8; EXTRA['ganho'] = 1.15
def ferve(t, T, f, novo): # C1: o mesmo quadro do porto; o mar ferve, baixa, e o navio deita e enferruja
    if novo: limpa('porto', 'leito'); sc.world = CEU['ferve']; [setattr(o, 'hide_render', True) for o in GAIV]; [setattr(o, 'location', LONGE) for o, *_ in GEN]; poe_valor('noite', 0.); poe_valor('lamp', 0.); ESP.hide_render = True; [setattr(o, 'hide_render', False) for o in VEL_]
    q = e(t, .45, 2.45); baixo = 6.75*q+1.75*lim((t-1.95)/1.45)**1.1; fv = e(t, .0, .7)*(1-.75*e(t, 2.2, 3.0)); d9.nevoa(hexa_mix('#c87a4a', '#cfa866', e(t, 1.6, 3.4)), hexa_mix('#f0c090', '#b8935a', e(t, 1.6, 3.4)), 26, mix(420, 900, e(t, 1.8, 3.4)), 90.); forca_ceu(1.0, 1.); aponta(SOL, mix(.35, 1.15, t/3.7), mix(.34, .62, t/3.7), 3.8, '#ffc484'); aponta(CHEIA, -1.6, 1.0, .75, '#d8a088'); poe_valor('mar_t', 30+t*7); poe_valor('mar_l', 1.); poe_valor('mar_f', .125*fv); poe_valor('ferru', e(t, .5, 3.1)); MARO.location.z = -baixo-(3. if t > 3.42 else 0)
    frota(9.4+t*.2, baixo); mix_t = e(t, 1.7, 3.1); NAV[0].rotation_euler = (.215*mix_t, .012*mix_t, -PI/2); NAV[0].location.z = MARZ-min(baixo, 4.85)+1.0*mix_t-.12*math.sin(math.pi*lim((t-3.1)/.35))
    for i, o in enumerate(VEL_): z_ = max(MARZ-baixo, LEITO+.4); o.location.z = z_; o.rotation_euler.x = .07*math.sin(T*1.1+i*1.9)*(1-mix_t)+(1.15 if i % 2 else -1.2)*mix_t
    for i, o in enumerate(NAV[1:]): o.location.z = MARZ-min(baixo, 5.2); o.rotation_euler.x = (.2 if i % 2 else -.24)*mix_t
    for o, x, y, r_, fa, ve in BOL: k = (t*ve*1.5+fa) % 1; s_ = 1.5*r_*k**.5*(1 if k < .86 else 0)*fv*(q < .97); o.location = (x, y, MARZ-baixo-.35*s_); o.scale = (max(.001, s_),)*3
    g__ = np.random.default_rng(5)
    for i in range(60): # colunas de vapor que sobem da água
        y = 6+170*g__.random()**1.5; x = g__.uniform(.5, .5+y*.75); fa, ve = g__.random(), g__.uniform(.40, .75); k = (t*ve+fa) % 1; fo_ = fv*math.sin(math.pi*k)**.8; fo_ > .04 and ef('rolo_vapor', (x+1.2*k*(1+y*.03), y, MARZ-baixo+.3+k*(2.5+y*.13)), (.55+.030*y)*(.6+1.1*k), .62*fo_, i)
    c = spline([(0., (-2.0, 1.0, 4.7), (8.9, 30., 2.0)), (3.7, (-1.3, 2.2, 4.5), (9.2, 30., -.4))], t); mira(V(c[:3]), V(c[3:6]), 17.5, 0., '#ffd0a0', (-.5, .5, .7), .6); EXTRA['clarao'] = 1-e(t, -.13, .37); ef('cinza', .5, t)
def seco(t, T, f, novo): # C2: pano no rosto, tosse, gente que cai e gente que levanta
    if novo: limpa('seco'); sc.world = CEU['seco']; d9.nevoa('#cbb878', '#b49a5e', 14, 420, 60.); poe_valor('ferru', 1.); poe_valor('lamp', 5.); poe_valor('noite', 0.)
    forca_ceu(.95, .92); aponta(SOL, 1.30, .50, 4.2, '#ffdf9c'); aponta(CHEIA, -1.6, .9, .7, '#b8c89a')
    for i, o in enumerate(FILA_): # a fila vem atrás, em caminho livre de sucata
        s_ = i*2.1-t*.50; y = 15.+i*2.6-t*.30; x = 2.8+s_*.62; o.location = (x, y, alt(x, y)+.03*abs(math.sin(t*4+i))); o.rotation_euler = (0, .05*math.sin(t*4+i), -1.05+.12*math.sin(i))
        if i % 2 == 0 and i//2+1 < len(LAN): h_ = rz(-1.05)@V((.30, -.18, .74)); LAN[i//2+1].location = o.location+h_; LAN[i//2+1].rotation_euler = (0, 0, 0); i//2+1 < len(LL) and (setattr(LL[i//2+1], 'location', o.location+h_+V((0, 0, .1))), setattr(LL[i//2+1].data, 'energy', 26))
    D_ = V((-.93, -.37, 0)).normalized(); vp = .56; s = vp*t; tos = [math.exp(-((t-q)/.075)**2) for q in (1.22, 1.52, 1.90, 3.75, 4.02)]; to = sum(tos); mao_b = e(t, .85, 1.1)*(1-e(t, 2.3, 2.7))+e(t, 3.5, 3.7)*(1-e(t, 4.3, 4.6))
    p = passo(pai, (.60, 3.85, 0), D_, s+.10, .33, alt); p.update(maoD=(.24, -.40, 1.30), dedosD=.9, cotD=(1, .3, -.4), inclina=.13, queixo=.06, olhar=.10*math.sin(t*.9), rosto=dict(boca='traco', sobr=-.3, olho=.8), pano=(0, .06, 0)); POVO[0].pose(**p); bpy.context.view_layer.update(); hm = POVO[0].maos[1][0].matrix_world.translation; LAN[0].location = hm-V((0, 0, .36)); LAN[0].rotation_euler = (.12*math.sin(t*3.2), .08*math.sin(t*2.4), 0); LL[0].location = hm-V((.10, .10, .22)); LL[0].data.energy = 46
    q = passo(mae_s, (1.62, 4.02, 0), D_, s+.24, .33, alt); mc = V(q['pos'])+rz(q['giro'])@V((-.40, -.02, .80)); q.update(maoE=(-.37, -.03, .80), dedosE=.75, cotE=(-1, .5, -.2), inclina=.12+.02*to, queixo=.10+.10*e(t, 1.1, 1.5)*(1-e(t, 2.4, 2.8)), olhar=-.12-.50*e(t, 1.1, 1.5)*(1-e(t, 2.4, 2.8)), rosto=dict(boca='traco', sobr=-.5, sobry=.2, olho=.95), pano=(0, .05, 0)); mae_s.pose(**q)
    k = passo(cri_s, (1.50, 3.46, 0), D_, s+.05, .235, alt); mh = local(cri_s, mc, k['pos'], k['giro']); k.update(maoD=mh, dedosD=.8, cotD=(1, .4, .2), maoE=tuple(v3(k['maoE'], (-.03, -.215, 1.24), lim(mao_b))), dedosE=mix(.35, .55, lim(mao_b)), cotE=(-1, .3, -.6), inclina=.10+.20*to, queixo=.06+.26*to-.10*e(t, 2.4, 3.), olhar=.18*e(t, 2.3, 2.8), quadril=(k['quadril'][0], .05*to, k['quadril'][2]-.02*to), rosto=dict(boca='traco', olho=.12 if to > .25 else .95, sobr=-.6, sobry=.3), pano=(.02, .13+.04*math.sin(t*4.1), .03+.03*math.sin(t*5.3)), pano_rosto=1.); cri_s.pose(**k)
    cai = e(t, 1.25, 1.95); aj = e(t, 2.1, 2.9); s2 = .46*(t if t < 1.3 else 1.3+.30*(1-math.exp(-(t-1.3)/.30))); P2 = (2.75, 4.70, 0); j = passo(POVO[2], P2, D_, s2+.02, .31, alt, inclina=.14, queixo=.12, rosto=dict(boca='traco', sobr=-.5, olho=.6))
    J_ = {**j, 'quadril': (0, -.06, .42), 'inclina': 1.10+.04*math.sin(t*6), 'maoE': (-.20, -.52, .05), 'maoD': (.20, -.50, .05), 'dedosE': .15, 'dedosD': .15, 'peE': (-.10, .34, .07), 'peD': (.10, .12, 0), 'bicoE': .95, 'bicoD': 0., 'queixo': .10+.18*abs(math.sin(t*5))*(t < 3.2), 'torce': 0., 'rosto': dict(boca='traco', sobr=-.6, olho=.1)}; J2 = {**J_, 'quadril': (0, 0, .60), 'inclina': .42, 'maoE': (-.24, -.30, .62), 'queixo': -.05, 'maoD': (.30, -.16, 1.02)}; POVO[2].pose(**mescla(mescla(j, J_, cai), J2, aj*.9))
    s3 = .46*(t if t < 1.55 else 1.55+.5*(1-math.exp(-(t-1.55)/.5))); h3 = passo(POVO[1], (3.42, 5.12, 0), D_, s3+.13, .31, alt, para=e(t, 1.9, 2.4), inclina=.12, queixo=.10, rosto=dict(boca='traco', sobr=-.4)); al_ = V(POVO[2].raiz.location)+V((.10, -.05, mix(.62, .98, aj))); m3 = local(POVO[1], al_, h3['pos'], h3['giro']); POVO[1].pose(**mescla(h3, {**h3, 'inclina': mix(.62, .30, aj), 'maoD': m3, 'dedosD': .5, 'cotD': (1, .3, -.3), 'olhar': .7, 'queixo': .25, 'torce': .45, 'quadril': (0, .10, .78)}, e(t, 1.9, 2.5)))
    anda(D_*vp, mae_s, cri_s, POVO[0]); anda(D_*.46*(1-cai), POVO[2]); anda(D_*.46*(1-e(t, 1.5, 2.1)), POVO[1]); c0 = V((1.50, 3.46, 0))+D_*(s*.92+.1); c = c0+V((-1.35+.22*t*.2, -2.35, .92)); mira(c, c0+V((.17, .3, 1.04)), mix(25., 26.5, t/4.8), .010*math.sin(t*.9), '#e8cf98', (.6, .3, .6), .62); ef('cinza', 1., t); EXTRA['foco'] = (2.75, .32)
# ---------- a cidade sobe: mesma pessoa, mesmo lugar, mesma corda ----------
PO = V((-.35, .30, 0)); QC = V((3.4, -4.6, 0)); GO = math.atan2(QC.x-PO.x, -(QC.y-PO.y)); DO = V((QC.x-PO.x, QC.y-PO.y, 0)).normalized()
def obra_base(novo, est, t, T):
    if novo:
        limpa('obra'); sc.world = CEU['obra']; [setattr(p[0], 'hide_render', p[1] > est) for p in PECAS]; [setattr(o, 'hide_render', q > est) for o, q in CASA]; [setattr(o, 'hide_render', q != est) for o, q in FIL2]; [setattr(o, 'hide_render', True) for o in CORDA+[TRIPE, PAREDE, BANCA, ONIB, GANCHO, PASSA, PASSC, CHAPA]]; poe_valor('noite', 0); poe_valor('ferru', 1.); poe_valor('lamp', 6.)
        for v in VARAL: ok = v['est'] <= est and not (est == 2); [setattr(o, 'hide_render', not ok) for o in v['l0']+v['l1']+([v['fio']] if v['fio'] else [])+v['seg']]; v['gr'] and setattr(v['gr'], 'hide_render', True); ok and [setattr(o, 'scale', (1,)*3) for o in v['l1']]; ok and v['seg'] and estica(v, 1.)
    for i, (o, q) in enumerate(FIL2):
        if q == est: o.rotation_euler.y = .05*math.sin(t*2.2+i); o.rotation_euler.x = .10*max(0, math.sin(t*4.5+i*2)) if i % 5 in (1, 2) else 0
    [setattr(o, 'rotation_euler', (0, 0, a+.10*math.sin(T*.55+a*9))) for o, a in zip(GUI, (.16, -.20))]
    [setattr(o, 'scale', (o.scale.x, o.scale.x, o.scale.x*(.945 if est == 3 else 1.))) for o in GUI]   # com o teto chegando, a lança trabalha por baixo dele
    for o, p, l, k, tq in CASCA: w = lim((T-tq)/.85); o.hide_render = est < 3; u = 1-suave(w); o.location = (p.x+l*u*(9+k), p.y, p.z+.7*min(1, u*4)); o.rotation_euler = (0, -l*.04*u, 0)
def estica(v, w): # o grampo corre levando o fio; a barriga cresce com o vão
    fim = v['a'].lerp(v['c'], w); n = len(v['seg']); P = [v['a'].lerp(fim, k/n)-V((0, 0, v['q']*w*w*4*(k/n)*(1-k/n))) for k in range(n+1)]
    for o, a, c in zip(v['seg'], P, P[1:]): d = c-a; o.location = a; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.scale = (.03, .03, max(.001, d.length)); o.hide_render = False
    v['gr'].location = fim; v['gr'].hide_render = False
def luz_doente(T, k=1.): forca_ceu(1.0*k, 1.0); aponta(SOL, .55+.05*(T-26.4), .62, 3.9*k, '#ffd08a'); aponta(CHEIA, 2.9, .75, 1.3*k, '#e0c898')
def ritmo(t, T0=0., P=1.2): # 0..1 = puxada, depois a mão corre; devolve (força, quanto a corda andou, avanço da mão)
    n = math.floor((t+T0)/P); x = (t+T0)/P-n; p = suave(lim(x/.52)); v = suave(lim((x-.60)/.40)); return p*(1-v), n+p, p-v
def camera_obra(rosto_, d, t, dur, fator=1., lente=21., alvo=(-.05, 9., 1.55)): u = suave(lim(t/dur)); c = rosto_+V((.34, -2.30, -.16))*fator*mix(.94, 1.06, u); mira(c, rosto_+(V(alvo)), lente, .008*math.sin(t*.8), '#f0cf98', (.55, .45, .6), .74); EXTRA['foco'] = (d*fator, .30); EXTRA['ganho'] = 1.30
def crianca(t, T, f, novo): # D1: um ou dois andares; tripé, roldana e braço
    obra_base(novo, 1, t, T); luz_doente(T); d9.nevoa('#a08a50', '#8f7440', 16, 230, 60.); fo_, an_, mo = ritmo(t, .10); TRIPE.hide_render = PAREDE.hide_render = BANCA.hide_render = False; z = 2.75+.42*an_; ba = .035*math.sin(t*2.3); PAREDE.location = (3.0+ba, 13.45, z); PAREDE.rotation_euler = (0, .05*math.sin(t*2.3+.6), .06*math.sin(t*1.1)); corda(0, V((3.0, 13.5, 8.0)), PAREDE.location+V((0, 0, 2.3)), .035); Qz = QC+V((0, 0, 2.3)); corda(1, V((3.0, 13.3, 8.0)), QC+V((.5, .2, 3.4)), .026)
    r_ = lambda s_: PO+DO*s_; ln = lambda s_, z_: r_(s_)+V((0, 0, z_)); aT = POVO[0]; pA = tuple(r_(-1.05)); h0 = ln(.24+.24*(1-mo), .86+.05*(1-mo)); h1 = ln(.14+.24*(1-mo), .84+.04*(1-mo)); l_ = rz(GO)@V((.02, 0, 0)); puxa(cri_s, tuple(PO), GO, None, h1-l_, h0+l_, fo_, queixo=-.12-.05*fo_, olhar=-.30-.10*math.sin(t*.9), rosto=dict(boca='traco', olho=.62 if fo_ > .6 else 1., sobr=.5*fo_-.2, sobry=.2, px=.3), pano=(-.05, .10+.03*math.sin(t*3.7), .03+.03*math.sin(t*4.7)), pano_rosto=1.)
    j0, j1 = ln(-1.05+.44+.26*(1-mo), .93), ln(-1.05+.30+.26*(1-mo), .90); puxa(aT, pA, GO+.05, None, j1-l_, j0+l_, fo_, queixo=-.10, olhar=-.2, rosto=dict(boca='traco', sobr=.4, olho=.7), pano=(0, .04, 0)); K_ = Qz; corda(2, K_, h0, .013); corda(3, h0, h1, .013); corda(4, h1, j0, .013); corda(5, j0, j1, .013); corda(6, j1, V(pA)-DO*.75+V((0, 0, .03)), .013)
    ba_ = abs(math.sin(t*4.2)); mae_s.pose(pos=(1.05, 8.12, 0), giro=-.10, quadril=(0, .05, .83), inclina=.36, maoE=(-.14, -.50, .80), maoD=(.16, -.46, .84+.30*ba_), dedosD=.9, dedosE=.3, cotD=(1, .4, .1), queixo=.16, rosto=dict(boca='traco', sobr=.2, olho=.75), peE=(-.14, -.08, 0), peD=(.14, .16, 0), pano=(0, .03, 0))
    camera_obra(V((-.35, .30, 1.08)), 2.45, t, 3.); passa_cont(T, 29.40)
def passa_cont(T, meio): x = (T-meio)*8.2; PASSA.hide_render = PASSC.hide_render = abs(x) > 5.5; PASSA.location = PASSC.location = (x-.02, cam.location.y+.92, .10+.05*math.sin(T*2)); anda((8.2, 0, 0), 30); PASSA.rotation_euler = PASSC.rotation_euler = (.03*math.sin(T*2.3), .015*math.sin(T*3), .04*math.sin(T*1.4))   # chapa que vai pendurada num cabo: larga o bastante para tapar a tela por menos de meio segundo
def adulto(t, T, f, novo): # D2: meia altura; ônibus na corda guia, solda, varal que estica e acende
    obra_base(novo, 2, t, T); luz_doente(T, .92); d9.nevoa('#94803f', '#8a6a38', 16, 220, 62.); fo_, an_, mo = ritmo(t, .25, 1.35); z = mix(11.2, 7.70, e(t, .1, 2.55)); po_ = math.exp(-max(0, t-2.55)*7)*.05*math.sin(max(0, t-2.55)*30); ONIB.hide_render = GANCHO.hide_render = False; ba = .10*math.sin(t*1.5)*(1-e(t, 1.6, 2.5)); ONIB.location = (3.0+ba, 12.5, z+po_); ONIB.rotation_euler = (0, .02*math.sin(t*1.9)*(1-e(t, 1.6, 2.5)), .10*math.sin(t*.9)*(1-e(t, 1.2, 2.4))); O_ = ONIB.location+V((0, 1.2, 2.7)); GANCHO.location = O_+V((0, 0, 2.4)); [corda(i, O_+V((sx*3.4, 0, 0)), GANCHO.location+V((sx*1.3, 0, .1)), .035) for i, sx in ((0, -1), (1, 1))]; corda(2, GANCHO.location+V((0, 0, .6)), GANCHO.location+V((0, 0, 42)), .05); corda(3, ONIB.location+V((-3.6, .1, .5)), QC+V((.5, .2, 3.4)), .024)
    t > 2.55 and [ef('rolo_vapor', (3.0+sx*(1.2+(t-2.55)*2.2+k*.9), 12.1, 7.75+.25*k), .45+(t-2.55)*.9, .55*(1-e(t, 2.6, 3.5)), 20+k) for sx in (-1, 1) for k in range(3)]
    r_ = lambda s_: PO+DO*s_; ln = lambda s_, z_: r_(s_)+V((0, 0, z_)); l_ = rz(GO)@V((.03, 0, 0)); h0, h1 = ln(.36+.26*(1-mo), 1.10+.05*(1-mo)), ln(.22+.26*(1-mo), 1.06+.05*(1-mo)); adu.pose() if False else None; puxa(adu, tuple(PO), GO, None, h1-l_, h0+l_, fo_, queixo=-.12-.05*fo_, olhar=-.30-.10*math.sin(t*.9+1), rosto=dict(boca='traco', olho=.62 if fo_ > .6 else 1., sobr=.5*fo_-.1, sobry=.2, px=.3), pano=(-.05, .10+.03*math.sin(t*3.7), .03+.03*math.sin(t*4.7)), pano_rosto=1.)
    corda(4, QC+V((0, 0, 2.7)), h0, .014); corda(5, h0, h1, .014); corda(6, h1, tuple(r_(-.55)+V((-.05, .1, .04))), .014)
    ps = V((1.30, 11.92, 0)); w0 = V((1.16, 12.54, 1.06)); POVO[2].pose(pos=tuple(ps), giro=PI+.30, quadril=(0, .02, .80), inclina=.40, maoD=(.10, -.50, .98), maoE=(-.14, -.42, .96), dedosD=.8, dedosE=.4, queixo=.22, rosto=dict(boca='traco', sobr=.3, olho=.4)); so_ = .5+.5*math.sin(t*41)*math.sin(t*23); lig = 0. if 1.35 < t < 1.75 else 1.; LSOL.location = w0+V((0, -.15, .25)); LSOL.data.energy = 95*lig*(.6+.4*so_); lig and ef('faisca', tuple(w0))
    for v, t0_, t1_, ta in ((VARAL[0], .25, 1.45, 1.60), (VARAL[1], -2, -1, .55)):
        w = e(t, t0_, t1_); estica(v, max(.02, w)); v['gr'].hide_render = False
        for i, (a, b_) in enumerate(zip(v['l0'], v['l1'])): u_ = lim((t-ta-i*.145)/.10); q = (i+1)/(len(v['l0'])+1); a.hide_render = False; b_.hide_render = u_ <= 0; b_.scale = (max(.01, u_*(1+.25*math.sin(math.pi*u_))),)*3; zz = v['a'].lerp(v['a'].lerp(v['c'], w), min(1, q/max(w, .01)))-V((0, 0, v['q']*w*w*4*(lambda k: k*(1-k))(min(1, q/max(w, .01)))+.16)); a.location = zz; b_.location = zz
    camera_obra(V((-.35, .30, 1.56)), 2.45, t, 3.6, 1.12); passa_cont(T, 29.40); leva_chapa(T, 32.92)
def leva_chapa(T, meio): # dois carregadores cruzam colados na câmera com uma chapa: é ela que troca a época
    x = (T-meio)*1.95; y = cam.location.y+.62; z = cam.location.z; CHAPA.hide_render = abs(x) > 3.3; CHAPA.scale = (.66, 1, 1); CHAPA.location = (cam.location.x+x, y, z-.62+.015*math.sin(T*9)); CHAPA.rotation_euler = (0, .012*math.sin(T*9), .03)
    abs(x) < 3.3 and anda((1.95, 0, 0), 31, POVO[0], POVO[1])
    for h, dx in ((POVO[1], 1.10), (POVO[0], -1.24)):
        if abs(x) < 3.3: s_ = x+3.4; p = passo(h, (cam.location.x+dx-3.4, y+.02, 0), (1, 0, 0), s_, .37); lado = -1 if dx > 0 else 1; mw = V((cam.location.x+x+(.61 if dx > 0 else -.61), y, z-.10)); mv = V((cam.location.x+x+(.61 if dx > 0 else -.61), y, z+.22)); p.update(maoE=local(h, mv, p['pos'], p['giro']), maoD=local(h, mw, p['pos'], p['giro']), dedosE=.8, dedosD=.8, inclina=.10); h.pose(**p)
        else: h.raiz.location = LONGE
def fresta(T): return e(T, 33.0, 35.95)
def luz_fecha(T):
    fe = fresta(T); k = (1-fe)**1.15; forca_ceu(mix(1.0, .035, fe), 1.0); aponta(SOL, .10, 1.22, 4.4*mix(1, .75, fe), '#ffd08a'); aponta(CHEIA, 0, 1.3, .5*k+.02, '#c8b888'); lf = e(T, 34.0, 36.0); poe_valor('lamp', mix(3., 8., lf)); [setattr(l.data, 'energy', en*lf) for l, en in zip(LO, (1000, 2600, 5200, 420))]; d9.nevoa(hexa_mix('#94803f', '#1c2634', fe), hexa_mix('#8a6a38', '#9a5a34', fe), 16, mix(220, 170, fe), 66.); return fe
def velho(t, T, f, novo): # D3: a cara de quem esperou a vida toda; a sombra do teto passa por ela
    obra_base(novo, 3, t, T); fe = luz_fecha(T); P = tuple(PO); mx = V((PO.x+.30, PO.y-.26, 1.44)); ido.pose(pos=P, giro=GO-.10, inclina=.10, quadril=(0, .02, .855), maoD=local(ido, mx+V((0, 0, .02*math.sin(t*2))), P, GO-.10), dedosD=.86, cotD=(1, .3, -.8), maoE=(-.03, -.20, 1.16), dedosE=.70, cotE=(-1, .3, -.7), queixo=-.30-.10*e(t, .2, 1.2), olhar=-.22+.05*math.sin(t*.9), cabeca=.03*math.sin(t*1.1), rosto=dict(boca='traco', olho=1.0, sobr=-.4, sobry=.4, py=.7), pano=(.02, .05+.02*math.sin(t*2.9), .02), pano_rosto=1.); corda(0, mx-V((0, 0, .62)), mx, .013); corda(1, mx, V((1.4, 9., 45.)), .013)
    F_ = V((-.35, .30, 1.50)); u = suave(t/1.8); c = F_+V((.36, -1.75, -.22)).lerp(V((.30, -1.42, -.20)), u); mira(c, F_+V((.02, 2., .24)), 29., 0., hexa_mix('#f0cf98', '#a8845c', fe), (.35, -.10, .95), mix(.62, .40, fe)); EXTRA['foco'] = (1.6, .5); lz = 1-fe; [ef('olhos', p, .0200, [[0., 99., lz]]) for p in olhos_de(ido)]; leva_chapa(T, 32.92)
def fecha(t, T, f, novo): # D4: de baixo, a última fresta
    obra_base(novo, 3, t, T); fe = luz_fecha(T); P = tuple(PO); px_ = e(T, 34.9, 35.92); mx = V((PO.x+.34, PO.y+.20, 1.62-.42*px_+.02*math.sin(t*5)*(1-px_))); ido.pose(pos=P, giro=PI+.10, inclina=.06, quadril=(0, .02, .855), maoE=local(ido, mx, P, PI+.10), dedosE=.86, cotE=(-1, .3, -.8), maoD=(.24, -.14, .95), queixo=-.40, olhar=.05*math.sin(t), pano=(.02, .03, .01)); corda(0, mx-V((0, 0, .62)), mx, .015); corda(1, mx, mx+(V((1.4, 9., 45.))-mx)*1.4, .015); bat = math.exp(-max(0, T-35.92)*6)*(T > 35.92); c = V((.55, -5.6, .72)); mira(c+V((math.sin(f*2.9), 0, math.sin(f*3.7)))*.05*bat, V((.10, 15., mix(15.2, 14.2, suave(t/1.7)))), 14.6, 0., hexa_mix('#e8c890', '#c89468', fe), (.2, -.2, .9), mix(.52, .36, fe)); EXTRA['frestas'] = max(.001, (1-fe)**.7); EXTRA['ganho'] = mix(1.0, 1.35, fe); ef('cinza', .35, t)
def alivio(t, T, f, novo): # D5: silêncio; ele baixa o pano e respira
    obra_base(novo, 3, t, T); luz_fecha(T); P = tuple(PO); ba = e(t, .10, .55); re_ = e(t, .55, 1.05)*(1-e(t, 1.1, 1.5)); ido.pose(pos=P, giro=GO-.12, inclina=.08-.05*re_, quadril=(0, .02, .855+.010*re_), maoE=tuple(v3(v3((-.105, -.315, 1.405), (-.095, -.275, 1.275), ba), (-.01, -.20, 1.12), e(t, .72, 1.12))), dedosE=mix(.80, .55, e(t, .66, .9)), cotE=(-1, .2, -.55), maoD=(.26, -.06, .84), queixo=mix(-.20, .02, e(t, .5, 1.2))-.06*re_, olhar=-.24, rosto=dict(boca='traco', olho=.9, sobr=-.3, sobry=.3) if t < .55 else dict(boca='sorriso', olho=.12 if t < 1.0 else .85, sobr=-.25, sobry=.35), pano=(.01, .02, .005), pano_rosto=1-ba)
    F_ = V((-.35, .30, 1.48)); c = F_+V((.32, -1.55, -.10)).lerp(V((.30, -1.40, -.08)), t/1.5); mira(c, F_+V((-.12, 2., .06)), 29., 0., '#ffbe84', (.62, .25, .55), .50); EXTRA['foco'] = (1.55, .6); EXTRA['ganho'] = 1.35
SUSTO_ = dict(boca='o', olho=1.2, sobry=.8); sen_ = lambda t, w, k=1., p=0.: k*math.sin(t*w+p)
FN = {k: globals()[k] for k, *_ in CENAS}
def ponto(p): q = wcv(sc, cam, V(p)); return [q.x*r.resolution_x/r.resolution_y, 1-q.y, q.z]
def roda(D, QA, QB, PASSO=1, LG=360, AMO=4):
    os.makedirs(D, exist_ok=True); r.resolution_x, r.resolution_y = LG, LG*16//9; sc.cycles.samples = AMO; J = {}; atual = None; arq = f'{D}/pontos_{QA}_{os.getpid()}.json'
    for c, a, b in CENAS:
        for f in range(a, b):
            if not QA <= f < QB or (f-QA) % PASSO or (os.path.exists(f'{D}/{f:04d}.exr') and not SERV): continue
            t1 = time.time(); EF.clear(); VEL.clear(); EXTRA.clear(); novo = atual != c; atual = c; sc.frame_set(f); FN[c]((f-a)/30, f/30, f, novo); bpy.context.view_layer.update(); t2 = time.time(); W_ = cam.matrix_world.inverted()
            J[f] = dict(lente=cam.data.lens/24, e=[[x[0]]+[ponto(y) if isinstance(y, V) else y for y in x[1:]] for x in EF], hora=time.time(), f=f, sem=a+1, cena=c, cam=[list(x) for x in W_][:3], vel={str(k): v for k, v in VEL.items()}, **EXTRA); r.filepath = f'{D}/{f:04d}.exr'; bpy.ops.render.render(write_still=True); json.dump(J, open(arq+'.t', 'w')); os.replace(arq+'.t', arq); print('quadro', f, c, round(time.time()-t1, 1), 'pose', round(t2-t1, 1), flush=True)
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
