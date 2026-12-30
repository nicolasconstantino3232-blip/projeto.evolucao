"""MASMORRA NA MATA: ruína de pedra roxa engolida pela floresta azul-violeta, no visual dos vídeos de referência.
Dois desenhos por quadro: FUNDO (cenário + sombra das pessoas, vira pintura no acabamento) e GENTE (bonecos e bichos nítidos, com contorno, recortados pelo que está na frente)."""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); RZ = os.path.join(AQ, '..', '..'); [sys.path.insert(0, os.path.join(RZ, *p)) for p in (('blender',), ('historias', 'lixo_lendario'), ('historias', 'doca9'))]
from base import *; import floresta as fl, ambiente as amb, modelo as M
from modelo import pil_img
from PIL import Image, ImageDraw, ImageFilter
amb.CLIMAS['mata'] = dict(alto='#3c4f8e', meio='#7f98cf', baixo='#c9dcf0', nuvem='#dfe8fa', nsomb='#8a9cd0', disco='#ffffff', halo='#dcecff', pos=(.62, .20), r=.0, sol='#ffe9c4', forca=6.0, dir=(.55, .85), amb='#6a74b8', famb=.0, nevoa=('#6478b4', 6, 34), pele='#ffffff', cheia='#8fa8e0', cheiaE=0, borda='#e4efff', camadas=())
AMB = []      # (entrada de força, entrada de cor) da luz que vem de todo lado
PEDRA = ['#8c7d9a', '#7a6c8c', '#9a8a9e', '#6d5e7a', '#85789a', '#a3937f']
def ambiente_chapado(forca=.42, cor='#8f9ae0'):
    """a luz de todo lado vira parte da cor do material: nada de rebatida sorteada, então não há chuvisco e o render é rápido"""
    for m in bpy.data.materials:
        if not m.node_tree or m.get('amb') or m.name in M.LZ: continue
        t = m.node_tree
        for b in [n for n in t.nodes if n.type == 'BSDF_DIFFUSE']:
            e = t.nodes.new('ShaderNodeEmission'); x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; x.inputs[7].default_value = srgb(cor)
            if b.inputs[0].links: t.links.new(b.inputs[0].links[0].from_socket, x.inputs[6])
            else: x.inputs[6].default_value = b.inputs[0].default_value
            t.links.new(x.outputs[2], e.inputs[0]); e.inputs[1].default_value = forca; AMB.append((e.inputs[1], x.inputs[7])); a = t.nodes.new('ShaderNodeAddShader'); D = [l.to_socket for l in b.outputs[0].links]; t.links.new(b.outputs[0], a.inputs[0]); t.links.new(e.outputs[0], a.inputs[1]); [t.links.new(a.outputs[0], d) for d in D]
        m['amb'] = 1
def m_pedra(nome, cor, musgo=.70):
    """pedra pintada: cor chapada, manchas de pincel em degraus, lascas claras no canto e musgo"""
    s = No(nome); p = s.n('ShaderNodeNewGeometry').outputs['Position']; oi = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]
    n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 3.2, 'Detail': 5., 'Roughness': .62}).outputs[0]; c = s.mistura(1., oi, s.rampa(n, [(.0, (.72, .70, .78)), (.44, (.92, .90, .96)), (.53, (1.06, 1.04, 1.04)), (.64, (1.24, 1.20, 1.10))], 'CONSTANT'), 'MULTIPLY')
    f = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 16., 'Detail': 3.}).outputs[0]; c = s.mistura(1., c, s.rampa(f, [(0., (.80, .78, .84)), (.36, (1, 1, 1)), (.70, (1.12, 1.10, 1.04))], 'CONSTANT'), 'MULTIPLY')
    z = s.n('ShaderNodeSeparateXYZ', {0: s.n('ShaderNodeNewGeometry').outputs['Normal']}).outputs[2]; mu = s.rampa(s.conta('ADD', s.conta('MULTIPLY', z, .22), n), [(0., (0, 0, 0)), (musgo, (1, 1, 1))], 'CONSTANT'); c = s.mistura(s.n('ShaderNodeRGBToBW', {0: mu}).outputs[0], c, s.rampa(f, [(0., srgb('#2c4a2c')), (.48, srgb('#4c7034')), (.6, srgb('#7f9c44'))], 'CONSTANT'))
    import ruina; return s.fim(fl.com_nevoa(s, s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 1: ruina.brilho_fogo(s, c, n)}).outputs[0]))
def _bloco(vs, fs, co, c, t, g, cor, giro=0., q=.035):
    """pedra lavrada de canto quebrado: 24 pontos, cada canto cortado do seu jeito"""
    b = len(vs); T = V(t)/2; R_ = Matrix.Rotation(giro, 3, 'Z')@Euler((g.normal(0, .012), g.normal(0, .012), g.normal(0, .02))).to_matrix()
    P = []; idx = {}
    for sx in (-1, 1):
        for sy in (-1, 1):
            for sz in (-1, 1):
                for e in range(3): k = [q*g.uniform(.5, 1.7)]*3; k[e] = 0.; idx[sx, sy, sz, e] = b+len(P); P.append(V(c)+R_@V((sx*(T.x-k[0]), sy*(T.y-k[1]), sz*(T.z-k[2]))))
    vs += [tuple(p) for p in P]; co += [cor]*24; I = idx
    for e, (u, v) in ((0, (1, 2)), (1, (2, 0)), (2, (0, 1))):
        for s_ in (-1, 1):
            L = []
            for a, d in ((-1, -1), (1, -1), (1, 1), (-1, 1)): k = [0, 0, 0]; k[e] = s_; k[u] = a; k[v] = d; L.append(I[(*k, e)])
            fs.append(tuple(L if s_ > 0 else L[::-1]))
    for sx in (-1, 1): # quinas
        for sy in (-1, 1):
            for sz in (-1, 1): f = (I[sx, sy, sz, 0], I[sx, sy, sz, 1], I[sx, sy, sz, 2]); fs.append(f if sx*sy*sz > 0 else f[::-1])
    for e, (u, v) in ((0, (1, 2)), (1, (2, 0)), (2, (0, 1))): # arestas
        for a in (-1, 1):
            for d in (-1, 1):
                k0 = [0, 0, 0]; k1 = [0, 0, 0]; k0[e], k1[e] = -1, 1; k0[u] = k1[u] = a; k0[v] = k1[v] = d; f = (I[(*k0, u)], I[(*k0, v)], I[(*k1, v)], I[(*k1, u)]); fs.append(f if a*d > 0 else f[::-1])
def tinta_fundo(nome='traco_fundo', cor='#241a36'): return bpy.data.materials.get(nome) or tinta(nome, cor)
def pedras(nome, L, semente=1, traco=.014, mat=None, clara=1.):
    """L = [(centro, tamanho, giro)]: uma malha só, cada bloco com sua cor, e o contorno escuro por fora"""
    g = np.random.default_rng(semente); vs, fs, co = [], [], []; cs = [np.array(srgb(c)) for c in PEDRA]
    for c, t, a in L: k = cs[int(g.integers(len(cs)))]*g.uniform(.82, 1.14)*clara; k[3] = 1; _bloco(vs, fs, co, c, t, g, tuple(k), a)
    m = mat or bpy.data.materials.get('pedra_mata') or m_pedra('pedra_mata', None); o = malha(nome, vs, fs, m, liso=False, cor=co); traco and tracar(o, tinta_fundo(), traco); return o
def muro(p, dirx, comp, alt, g, esp=.45, h=.36, falha=.5):
    """fiada de blocos desencontrados; a borda de cima e a ponta são quebradas"""
    L = []; a = math.atan2(dirx[1], dirx[0]); d = V((dirx[0], dirx[1], 0)).normalized()
    for k in range(int(alt/h)):
        x = -.25*(k % 2)
        while x < comp:
            w = g.uniform(.45, .85); topo = alt*(1-falha*suave(x/comp)**1.2)+g.normal(0, .12)
            if (k+.5)*h < topo: L.append((V(p)+d*(x+w/2)+V((0, 0, (k+.5)*h-.08)), (w-.02, esp*g.uniform(.94, 1.06), h-.02), a))
            x += w
    return L
def arco(y, g, vao=1.35, alt=2.35, esp=.62):
    """portal de pedra: dois pilares e aduelas em volta"""
    L = []
    for l in (-1, 1):
        for k in range(int(alt/.42)): L.append((V((l*(vao+.34), y, (k+.5)*.42-.08)), (.68+.05*(k % 2), esp, .40), 0.))
    n = 11
    for i in range(n): a = math.pi*(i+.5)/n; L.append((V((-math.cos(a)*(vao+.34), y, alt-.10+math.sin(a)*(vao+.34))), (.70, esp*(1.08 if i == n//2 else 1), .47), a))
    return L, n
def arco_pedras(y, g, vao=1.35, alt=2.35, esp=.62):
    L, n = arco(y, g, vao, alt, esp); o = pedras('pilar', L[:-n], 5); vs, fs, co = [], [], []; cs = [np.array(srgb(c)) for c in PEDRA]
    for i, (c, t, a) in enumerate(L[-n:]): # aduela: bloco girado no plano do arco
        A, B, C = [], [], []; _bloco(A, B, C, (0, 0, 0), t, g, tuple(np.append(cs[i % 6][:3]*g.uniform(.86, 1.1), 1))); R_ = Matrix.Rotation(a, 3, 'Y'); b = len(vs); vs += [tuple(V(c)+R_@V(v)) for v in A]; fs += [tuple(b+j for j in f) for f in B]; co += C
    q = malha('aduela', vs, fs, bpy.data.materials['pedra_mata'], liso=False, cor=co); tracar(q, tinta_fundo(), .014); return o, q
def liso(nome, cor, escuro=None):
    """cor chapada com névoa, para peça de cenário"""
    m = bpy.data.materials.get(nome)
    if m: return m
    s = No(nome); return s.fim(fl.com_nevoa(s, s.n('ShaderNodeBsdfDiffuse', {0: srgb(cor)}).outputs[0]))
def grade(y, vao=1.35, alt=2.35, aberta=0.):
    """portão de ferro que desce: barras com ponta e travessas rebitadas; devolve o vazio que sobe e desce"""
    E = bpy.data.objects.new('grade', None); bpy.context.scene.collection.objects.link(E); m = liso('ferro_mata', '#4a4560'); mt = tinta_fundo()
    for x in np.linspace(-vao+.10, vao-.10, 7):
        h = alt+math.sqrt(max(0, 1.5**2-x*x))-.1; Tabua('grade_b', m, mt, 6, 10, 3.4, .010, E).mover([(x, y, .10), (x, y, h*.5), (x, y, h)], [(.042, .042)]*2, ponta=.9); Tabua('grade_p', m, mt, 4, 10, 3.0, .010, E).mover([(x, y, -.04), (x, y, .05), (x, y, .12)], [(.006, .006), (.034, .034), (.050, .050)], ponta=.9)
    for z in (.55, 1.25, 1.95, 2.65):
        w = vao if z < alt else math.sqrt(max(.01, 1.62**2-(z-alt)**2)); Tabua('grade_t', m, mt, 6, 10, 3.6, .010, E).mover([(-w, y-.03, z), (0, y-.03, z), (w, y-.03, z)], [(.052, .030)]*2, (0, -1, 0), .95)
    E.location = (0, 0, aberta); return E
def tocha(p, lado=0., nome='tocha'):
    """tocha de parede; o fogo é desenhado no acabamento, aqui só o suporte e a luz"""
    m = liso('madeira_tocha', '#6b4028'); f = liso('ferro_mata', '#4a4560'); mt = tinta_fundo(); p = V(p); t = p+V((0, -.16, .42)); Tabua(nome, m, mt, 6, 10, 2.4, .008).mover([p, p.lerp(t, .5), t], [(.030, .030), (.036, .036), (.044, .044)]); Tabua(nome, f, mt, 6, 12, 2.2, .008).mover([t-V((0, -.02, .08)), t, t+V((0, -.02, .07))], [(.050, .050), (.072, .072), (.086, .086)], ponta=.9); return t+V((0, -.03, .10))
def hera(g, pts, n=60):
    """trepadeira caindo da pedra: folhas de coração em cacho"""
    L = []; pal = [srgb(c) for c in ('#234a34', '#356a34', '#558a36', '#86ad42')]
    for (x, y, z), comp in pts:
        for _ in range(int(n*comp)): u = g.random(); w = .30*(1-u)+.07; c = np.array(pal[min(3, int(g.random()*2.4+(1-u)*1.4))])*g.uniform(.8, 1.2); c[3] = 1; L.append(((x+g.normal(0, w), y-.05-abs(g.normal(0, .07)), z-u*comp), rot3(1.2+g.normal(0, .35), g.normal(0, .4), g.normal(0, .6)), g.uniform(.055, .10), tuple(c), 2))
    return fl.folhas('hera', L, bpy.data.materials.get('folha_hera') or fl.mat_folha('folha_hera', .25))
rot3 = fl.rot
def laje(g, area=(-3.4, 3.4, 1.5, 12.), some=.30, patio=False):
    """calçamento afundado na terra: pedras chatas com folha por cima, algumas faltando"""
    L = []; y = area[2]
    while y < area[3]:
        d = g.uniform(.62, .98); x = area[0]+g.uniform(-.3, .3)
        while x < area[1]:
            w = g.uniform(.62, 1.15)
            if g.random() > some+.35*abs(x)/area[1]: L.append((V((x+w/2, y+d/2, fl.altura(x+w/2, y+d/2)-.055+g.uniform(-.012, .018))), (w-.05, d-.05, .16), g.normal(0, .02)))
            x += w
        y += d
    return pedras('laje', L, 9, .012, m_pedra('pedra_patio', None, .84), (1.18, 1.14, 1.12, 1)) if patio else pedras('laje', L, 9, .012)   # pátio: pedra clara e quente, pouco musgo, para a folha e o pé se lerem
def luz_ponto(nome, p, cor, forca, raio=.06):
    l = bpy.data.lights.new(nome, 'POINT'); l.energy = forca; l.color = srgb(cor)[:3]; l.shadow_soft_size = raio; o = bpy.data.objects.new(nome, l); o.location = p; bpy.context.scene.collection.objects.link(o); return o
def camera(W=720):
    sc = bpy.context.scene; sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; sc.world.node_tree.nodes['Background'].inputs[1].default_value = 0.; cd = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cd); sc.collection.objects.link(o); sc.camera = o; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.clip_start = .03; cd.clip_end = 200; o.rotation_mode = 'QUATERNION'
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = W, W*16//9; sc.view_settings.view_transform = 'Standard'; k = sc.cycles; k.max_bounces = 0; k.transparent_max_bounces = 24; k.use_denoising = False; k.use_adaptive_sampling = False; k.sample_clamp_direct = 6.; k.caustics_reflective = k.caustics_refractive = False; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('NUCLEOS', 4)); r.use_persistent_data = True; return o
def mira(o, de, para, lente=35, rola=0.):
    d = V(para)-V(de); o.location = de; o.rotation_quaternion = d.to_track_quat('-Z', 'Y')@Matrix.Rotation(rola, 3, 'Z').to_quaternion(); o.data.lens = lente
def pinta_mata(W=1080, H=1920):
    """céu entre as copas: claro no meio, azul-violeta em cima, com copas distantes em manchas de pincel"""
    k = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float); y = np.linspace(0, 1, H)[:, None, None]; x = np.linspace(0, 1, W)[None, :, None]; im = k('#46589a')+(k('#8ea6d8')-k('#46589a'))*np.clip(y/.35, 0, 1); im = im+(k('#d3e2f2')-im)*np.clip((y-.18)/.30, 0, 1)
    im = np.broadcast_to(im, (H, W, 3)).copy(); im += (k('#f4f6ff')-im)*.55*np.clip(1-np.sqrt(((x-.55)*1.0)**2+((y-.36)*1.5)**2)/.55, 0, 1)**1.4
    g = np.random.default_rng(8); im = Image.fromarray(im.clip(0, 255).astype('uint8')); d = ImageDraw.Draw(im, 'RGBA')
    for c, n, w0, a in (('#a9bce4', 15, 16, 120), ('#8ba2d6', 11, 30, 120)): # troncos que somem na claridade
        for i in range(n): x0 = (i+g.uniform(.1, .9))/n*W; w = w0*g.uniform(.6, 1.5); t = g.normal(0, 26); d.polygon([(x0-w*.6+t, 0), (x0+w*.6+t, 0), (x0+w, H), (x0-w, H)], fill=(*[int(v) for v in k(c)], a))
        im = im.filter(ImageFilter.GaussianBlur(2)); d = ImageDraw.Draw(im, 'RGBA')
    im = np.asarray(im).astype(float)
    return Image.fromarray(im.clip(0, 255).astype('uint8'))
LIVRE = []   # [(x, y, raio)]: roda por onde a câmera passa; nada nasce aí dentro
def ceu_volta():
    """céu preso no mundo, em volta toda: a claridade e os troncos do fundo ficam no lugar quando a câmera gira"""
    W, H = 6144, 1536; k = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float); e = np.linspace(1, -1, H)[:, None, None]*50.; x = np.linspace(0, 1, W, endpoint=False)[None, :, None]   # e = altura em graus
    im = k('#d3e2f2')+(k('#8ea6d8')-k('#d3e2f2'))*np.clip((e-7)/14., 0, 1); im = im+(k('#46589a')-im)*np.clip((e-19)/20., 0, 1); im = np.broadcast_to(im, (H, W, 3)).copy(); g = np.random.default_rng(8)
    for a, f, l in ((.02, .62, .045), (.17, .34, .030), (.31, .42, .034), (.47, .50, .040), (.61, .32, .030), (.74, .46, .036), (.88, .36, .030)): d = np.abs((x-a+.5) % 1-.5)/l; im += (k('#f4f6ff')-im)*f*np.exp(-d*d)*np.clip(1-np.abs(e-9)/22., 0, 1)
    im = Image.fromarray(im.clip(0, 255).astype('uint8'))
    for c, n, w0, al in (('#a9bce4', 92, 13, 120), ('#8ba2d6', 66, 23, 120)): # troncos que somem na claridade; repetem de um lado e do outro da emenda
        d = ImageDraw.Draw(im, 'RGBA')
        for i in range(n):
            x0 = (i+g.uniform(.1, .9))/n*W; w = w0*g.uniform(.6, 1.5); t = g.normal(0, 18)
            for q in (-W, 0, W): d.polygon([(q+x0-w*.6+t, 0), (q+x0+w*.6+t, 0), (q+x0+w, H), (q+x0-w, H)], fill=(*[int(v) for v in k(c)], al))
        b = Image.new('RGB', (W+64, H)); b.paste(im, (32, 0)); b.paste(im.crop((W-32, 0, W, H)), (0, 0)); b.paste(im.crop((0, 0, 32, H)), (W+32, 0)); im = b.filter(ImageFilter.GaussianBlur(2)).crop((32, 0, W+32, H))
    w = bpy.context.scene.world; t = w.node_tree; t.nodes.clear(); n = lambda q, **a: (lambda o: ([setattr(o, i, v) for i, v in a.items()], o)[1])(t.nodes.new(q)); L = t.links.new
    s = n('ShaderNodeSeparateXYZ'); L(n('ShaderNodeTexCoord').outputs['Generated'], s.inputs[0])
    def m(op, a, b=None):
        o = n('ShaderNodeMath', operation=op)
        for i, v in enumerate((a, b)): v is not None and (L(v, o.inputs[i]) if hasattr(v, 'links') else setattr(o.inputs[i], 'default_value', v))
        return o.outputs[0]
    c = n('ShaderNodeCombineXYZ'); L(m('ADD', m('DIVIDE', m('ARCTAN2', s.outputs[0], s.outputs[1]), 2*math.pi), .5), c.inputs[0]); L(m('ADD', m('DIVIDE', m('ARCSINE', s.outputs[2]), math.radians(100.)), .5), c.inputs[1]); im_ = n('ShaderNodeTexImage', image=pil_img('ceu_volta', im), extension='EXTEND', interpolation='Cubic'); L(c.outputs[0], im_.inputs[0]); b = n('ShaderNodeBackground'); L(im_.outputs[0], b.inputs[0]); L(b.outputs[0], n('ShaderNodeOutputWorld').inputs[0])
def bruma_volta(centro=(0, 4.), raios=(9.5, 13., 17.5)):
    """a mesma névoa entre as árvores, em anel: não some nem vira risco quando a câmera olha de lado"""
    for i, (o, r) in enumerate(zip([o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith('bruma')], raios)):
        N = 72; h = 2.2+.55*i; vs = [(centro[0]+r*math.cos(a), centro[1]+r*math.sin(a), z) for a in np.linspace(0, 2*math.pi, N+1) for z in (-.25, h)]; me = bpy.data.meshes.new('bruma_anel'); me.from_pydata(vs, [], [(2*j, 2*j+2, 2*j+3, 2*j+1) for j in range(N)]); uv = me.uv_layers.new().data; volta = round(2*math.pi*r/11)
        for j in range(N): [setattr(uv[4*j+q], 'uv', (u/N*volta, v)) for q, (u, v) in enumerate(((j, 0), (j+1, 0), (j+1, 1), (j, 1)))]
        me.materials.append(o.data.materials[0]); o.data = me; o.matrix_world = Matrix(); o.visible_shadow = False; o.visible_diffuse = False
def ceu_fixo():
    """céu no fundo do mundo: anda pouco com a câmera e não pesa no render"""
    w = bpy.context.scene.world; t = w.node_tree; t.nodes.clear(); tc = t.nodes.new('ShaderNodeTexCoord'); im = t.nodes.new('ShaderNodeTexImage'); im.image = pil_img('ceu_mata', pinta_mata()); im.extension = 'EXTEND'; mp = t.nodes.new('ShaderNodeMapping'); mp.name = 'desliza'; t.links.new(tc.outputs['Window'], mp.inputs[0]); t.links.new(mp.outputs[0], im.inputs[0]); b = t.nodes.new('ShaderNodeBackground'); t.links.new(im.outputs[0], b.inputs[0]); o = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(b.outputs[0], o.inputs[0]); return mp
def sol():
    c = amb.CLIMAS['mata']; l = bpy.data.lights.new('astro', 'SUN'); l.energy = c['forca']; l.color = srgb(c['sol'])[:3]; l.angle = .012; o = bpy.data.objects.new('astro', l); o.rotation_euler = V(LUZ_DIR).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
PORTAO_Y = 12.4; LUZ_DIR = (.62, .52, -.80)   # a luz entra por trás da câmera, pela esquerda: a mesma da sombra dos bonecos
def aberta(x, y, r=0.): # clareira da luta e caminho até o portal: nada nasce aqui
    return ((x/(4.2+r))**2+((y-5.6)/(8.6+r))**2 < 1) or (abs(x) < 2.6+r and y > 5) or any(math.hypot(x-a, y-b) < q+r for a, b, q in LIVRE)
NA_RUINA = lambda x, y, r=0.: math.hypot(x, y-3.) < 14.2+r or (abs(x) < 8+r and 14 < y < 21)
def floresta(g, folhas_n):
    """árvores grandes em volta da clareira, mata fechada atrás dos muros, janela de céu acima do portal"""
    fl.ARV.clear(); ms = [fl.mat_casca(i) for i in (1, 2)]; pos = []
    for x, y, r in ((-4.9, 6.4, .62), (5.2, 8.0, .70), (-6.6, 10.6, .55), (5.4, 2.2, .50), (-5.2, 1.2, .52), (-6.4, -3.4, .5), (6.2, -3.0, .55), (3.6, 15.2, .5), (-3.8, 15.6, .55)):
        d = math.hypot(x, y-3.); k = 15.3; x, y = x/d*k, 3.+(y-3.)/d*k   # as grandes ficam logo atrás das colunas
        if abs(x) < 8 and y > 14: x = math.copysign(9.6, x)
        for a, b, q in LIVRE: # árvore no caminho da câmera vai para a beira da roda
            d = math.hypot(x-a, y-b)
            if d < q+r+.9: x, y = a+(x-a)/d*(q+r+.9), b+(y-b)/d*(q+r+.9)
        fl.tronco(x, y, r, abs(x*3+y+7), ms[len(pos) % 2], H=16.); pos.append((x, y, r))
    for i in range(900):
        a = g.uniform(0, 6.283); d = 7+g.random()**.8*19; x, y = d*math.cos(a), 5+d*math.sin(a); r = g.uniform(.18, .46)
        d = 14.6+g.random()**.8*14; x, y = d*math.cos(a), 3+d*math.sin(a)
        if len(pos) > 66: break
        if NA_RUINA(x, y): continue
        if aberta(x, y, 1.0) or (abs(x) < 7.8 and abs(y-PORTAO_Y) < .9) or (abs(x) < .09*(y-5)+1.0 and y > PORTAO_Y) or any(math.hypot(x-p, y-q) < 1.3+r+c for p, q, c in pos): continue
        fl.tronco(x, y, r, i, ms[i % 2], H=22., toco=d < 11); pos.append((x, y, r))
    fl.veste(g, fl.ARV, fl.galhadas(g)); B = []
    for i in range(40): # moitas baixas na borda da clareira
        a = i/40*6.283+g.normal(0, .07); d = g.uniform(1.12, 1.7); x, y = 4.6*d*math.cos(a), 5.6+9.0*d*math.sin(a)
        if aberta(x, y, .35) or (abs(x) < 7.8 and abs(y-PORTAO_Y) < .8): continue
        for k in range(4): B.append((x, y, g.uniform(.10, .9), k*1.57+i, g.uniform(.5, .95)))
    fl.ramos(g, B); fl.samambaia(g, [(x+math.cos(a)*(r+.35), y+math.sin(a)*(r+.35), g.uniform(.4, .8)) for x, y, r in pos if math.hypot(x, y-5) < 13 for a in g.uniform(0, 6.283, 2)]+[(x, PORTAO_Y-.7+g.normal(0, .15), g.uniform(.35, .6)) for x in (-6.2, -5.1, -4., -3., 3.1, 4.2, 5.4, 6.4)])
    fl.coracao(g, [(x, y, g.uniform(.25, .5), g.uniform(-.8, .8), g.uniform(.20, .34), ('#3f7a34', '#56923a', '#2f6438')[i % 3]) for i, (x, y) in enumerate(((-3.9, 3.0), (-4.2, 3.5), (4.1, 4.6), (3.8, 5.0), (-3.6, 9.2), (3.5, 10.4)))], fl.mat_folha('folha_cor', .3, .05))
    fl.chao(g, (-7, 7, -6, 14), folhas_n)
    if fl.VOLTA: fl.chao(g, (-13, 13, -14, -5.5), folhas_n//2)   # folha seca também atrás da câmera de antes
    return pos
def varrido(x, y):
    """pátio de pedra onde a cena acontece: folha só nas beiradas, para se ver o que a vassoura e o vento fazem"""
    d = (8.5+.35*math.sin(math.atan2(x, y-3.)*7)-math.hypot(x, y-3.))/1.0; d = max(0., min(1., d)); return d*d*(3-2*d)
def traco_sem_sombra():
    """o contorno é uma casca em volta da pedra: sem isto ela tapa o sol da própria pedra, e o cenário inteiro fica na sombra"""
    for m in bpy.data.materials:
        if not m.name.startswith('traco') or not m.node_tree or m.get('sem_sombra'): continue
        t = m.node_tree; o = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); l = o.inputs[0].links[0].from_socket; x = t.nodes.new('ShaderNodeMixShader'); p = t.nodes.new('ShaderNodeLightPath'); b = t.nodes.new('ShaderNodeBsdfTransparent'); t.links.new(p.outputs['Is Shadow Ray'], x.inputs[0]); t.links.new(l, x.inputs[1]); t.links.new(b.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], o.inputs[0]); m['sem_sombra'] = 1
def monta(cam, folhas=26000, semente=11, patio=False, roda=None):
    """clareira da ruína: portal ao fundo, muros caindo para os lados, árvores enormes por trás e por dentro"""
    import ruina; fl.ALTO = 32.; LIVRE[:] = [roda] if roda else []; fl.VOLTA[:] = [roda[:2]] if roda else []; g = np.random.default_rng(semente); fl.PLANO = varrido if patio else None; floresta(g, folhas)
    ruina.piso_roda(g) if patio else laje(g); arco_pedras(PORTAO_Y, g); pedras('muro', muro((1.75, PORTAO_Y, 0), (1, .06), 5.6, 3.4, g)+muro((-1.75, PORTAO_Y, 0), (-1, .10), 5.6, 3.0, g), 3); G = grade(PORTAO_Y)
    pedras('pilar_caido', [(V((-2.9, 7.2, .28+.02*i))+V((.62*i, .16*i, 0)), (.60, .62, .60), .26) for i in range(4)]+[(V((3.0, 6.0, .18)), (.7, .55, .42), .5), (V((3.3, 9.4, .22)), (.8, .6, .5), -.4), (V((-3.5, 3.6, .15)), (.6, .5, .36), .9)], 4)
    hera(g, [((x, PORTAO_Y-.32, z), c) for x, z, c in ((-1.9, 3.3, 1.7), (1.6, 3.9, 1.3), (.3, 4.05, .7), (-3.4, 2.6, 1.5), (3.2, 3.2, 1.9), (4.8, 2.5, 1.2), (-5., 2.0, 1.1))])
    cam.data.lens = 17   # o cartão do céu nasce do tamanho da lente mais aberta
    T = [tocha((l*2.06, PORTAO_Y-.36, 1.72)) for l in (-1, 1)]; ceu_volta(); sol(); fl.nevoa(*amb.CLIMAS['mata']['nevoa']); amb.VENTO.clear(); amb.bruma('mata', (7.5, 11.2, 15.5)); roda and bruma_volta(); [luz_ponto('tocha%d' % i, p+V((0, -.25, .15)), '#ff9a3c', 55.) for i, p in enumerate(T)]
    vivo = ruina.ergue(np.random.default_rng(5), PEDRA) if patio else None
    ambiente_chapado(); traco_sem_sombra() if patio else None; return dict(grade=G, tochas=T, vivo=vivo)
