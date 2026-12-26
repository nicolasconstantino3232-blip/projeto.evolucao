"""LUZ, CÉU E FOLHAS NO VENTO. clima('tarde'|'noite'|'dia', camera) monta céu pintado preso à câmera, sol ou lua, sombra longa, névoa e ambiente na mesma cor.
poca(...) = água que espelha; Folhagem = folhas chutadas a cada pisada + folhas no vento + pó."""
from base import *; import floresta as fl; from modelo import pil_img; from PIL import Image
# sol: posição do disco na tela (0..1, y para baixo); dir: de onde vem a luz (x, altura); luz do personagem; névoa (cor, começo, fim)
CLIMAS = {
 'tarde': dict(alto='#5b7fc0', meio='#f0a878', baixo='#ffe0a0', nuvem='#ffd9b0', nsomb='#c98a8e', disco='#fff6d8', halo='#ffc65c', pos=(.70, .27), r=.055, sol='#ffbd6b', forca=17., dir=(.45, .62), amb='#8a86b8', famb=.55, nevoa=('#c98f78', 5, 30), pele='#fbe6d4', cheia='#ffd8b0', borda='#ffd08a'),
 'dia':   dict(alto='#3f86d8', meio='#8fc4f2', baixo='#e4f4ff', nuvem='#ffffff', nsomb='#b9cdea', disco='#ffffff', halo='#fff3c0', pos=(.30, .16), r=.045, sol='#fff0d0', forca=11., dir=(-.45, .95), amb='#9dbbe8', famb=.7, nevoa=('#8fb4d8', 7, 38), pele='#f2ecf0', cheia='#fff0e0', borda='#fff3cf'),
 'terror': dict(alto='#03060c', meio='#0c1c26', baixo='#2c4c52', nuvem='#243c44', nsomb='#0a141c', disco='#e8f4e0', halo='#5a8a86', pos=(.70, .22), r=.062, sol='#9fd0dc', forca=5., dir=(.45, .70), amb='#2c4656', famb=.30, nevoa=('#1c3438', 4, 22), pele='#8a9ab0', cheia='#5c8a98', cheiaE=30, borda='#bfe0e0'),
 'noite': dict(alto='#0d1438', meio='#24407e', baixo='#5478b4', nuvem='#6f8fc6', nsomb='#22356a', disco='#f4f6ff', halo='#9fc0ff', pos=(.68, .24), r=.075, sol='#a9c6ff', forca=9.5, dir=(.45, .70), amb='#4a62a8', famb=.42, nevoa=('#35528f', 5, 28), pele='#a9b2dc', cheia='#8fa8e0', borda='#cfe0ff')}
def pinta_ceu(modo, W=1080, H=1920):
    c = CLIMAS[modo]; k = lambda h: np.array(Image.new('RGB', (1, 1), h).getpixel((0, 0)), float); y = np.linspace(0, 1, H)[:, None, None]; x = np.linspace(0, 1, W)[None, :, None]
    im = k(c['alto'])+(k(c['meio'])-k(c['alto']))*np.clip(y/.34, 0, 1); im = im+(k(c['baixo'])-im)*np.clip((y-.30)/.28, 0, 1); im = np.broadcast_to(im, (H, W, 3)).copy(); g = np.random.default_rng(4)
    if modo == 'noite' or c.get('estrelas'):
        for _ in range(420): a, b, r = g.integers(4, W-4), int(g.random()**1.3*H*.6), g.choice([1, 1, 2, 3]); im[b:b+r, a:a+r] += 150*g.uniform(.4, 1)
    sx, sy = c['pos']; d = np.sqrt(((x-sx)*W)**2+((y-sy)*H)**2)/W; hl = k(c['halo'])
    for r, f in ((.62, .28), (.34, .32), (.17, .42)): im = im+(hl-im)*f*np.clip(1-d/r, 0, 1)**1.5
    disco = np.clip((c['r']-d)*W/2, 0, 1); im = im+(k(c['disco'])-im)*disco
    if modo == 'noite' or c.get('lua'):
        for a, b, r in ((-.35, -.2, .26), (.25, .30, .18), (.15, -.45, .12), (-.2, .45, .14), (.5, -.05, .10)): e = np.sqrt(((x-sx)*W/W/c['r']-a)**2+((y-sy)*H/W/c['r']-b)**2); im = im+(k('#c3cfee')-im)*np.clip((r-e)*24, 0, 1)*disco*.8
    if c.get('aurora'): # cortinas de luz: a borda de baixo é nítida, o véu sobe e some
        X = np.arange(W)
        for i, (b0, amp, fr, cr, alt) in enumerate(((.33, .050, 1.1, '#5ff7b0', .30), (.24, .035, 1.7, '#49c8e8', .24), (.40, .030, 2.3, '#b070f0', .20))):
            base = (b0+amp*np.sin(X/W*6.283*fr+i*2)+.018*np.sin(X/W*6.283*fr*3.1+i)-.08*X/W)*H; raio = np.clip(.62+.30*fl.ruido(W, 8, 9, 2, 60+i)[0]+.25*fl.ruido(W, 8, 60, 2, 70+i)[0], .05, 1.3); q = (base[None]-np.arange(H)[:, None])/(alt*H); f = np.where(q < 0, np.exp(q*60), np.exp(-q*3.2)*np.clip(1-q, 0, 1)); im = im+(k(cr)-im*.35)*(f*raio[None]*.75)[..., None]
    return Image.fromarray(im.clip(0, 255).astype('uint8'))
VENTO = []   # (entrada de deslocamento, velocidade própria, quanto acompanha a câmera)
def pinta_nuvens(modo, camada, W=1536, H=1536):
    """nuvem fofa: bolhas empilhadas sobre base reta, iluminadas do lado do astro em 3 tons. Emenda na horizontal."""
    c = CLIMAS[modo]; k = lambda h: np.array(Image.new('RGB', (1, 1), h).getpixel((0, 0)), float); g = np.random.default_rng(20+camada); h = np.zeros((H, W)); n, tam, faixa = ((7, 46, (.34, .54)), (4, 84, (.17, .42)), (2, 135, (.06, .20)))[camada]; Y = np.arange(H)[:, None]; X = np.arange(W)[None]; on = fl.ruido(W, H, 12, 12, camada)*3.2+fl.ruido(W, H, 40, 30, camada+5)*6
    for i in range(n):
        cx = (i+g.uniform(.1, .9))/n*W; cy = g.uniform(*faixa)*H; L = tam*g.uniform(1.5, 2.7)
        for _ in range(int(46+L/6)): u = g.uniform(-1, 1); q = tam*(.20+.46*(1-u*u)*g.uniform(.35, 1)); py = cy-tam*(1-u*u)*g.uniform(0, 1.25); R = int(q*1.25)+12; ys = np.arange(max(0, int(py)-R), min(H, int(py)+R)); xs = np.arange(int(cx+u*L)-R, int(cx+u*L)+R); I = np.ix_(ys, xs % W); o = on[I]; yy = ys[:, None]; d2 = (xs[None]-cx-u*L+o)**2+((yy-py)*1.12+o*.6)**2; h[I] = np.maximum(h[I], np.where(yy+o*.5 < cy+tam*.24, np.sqrt(np.maximum(q*q-d2, 0)), 0))
    a = np.clip(h/(tam*.16), 0, 1); b = tam*.085; h = np.fft.ifft2(np.fft.fft2(h)*np.exp(-2*np.pi**2*b*b*(np.fft.fftfreq(W)[None]**2+np.fft.fftfreq(H)[:, None]**2))).real; gy, gx = np.gradient(h); nn = np.sqrt(gx**2+gy**2+1); sx = 1 if c['pos'][0] > .5 else -1; luz = (-gx*sx*.55+gy*.72+.40)/nn; m = np.clip((luz-.02)/.26, 0, 1)*.62+np.clip((luz-.50)/.22, 0, 1)*.38
    cor = k(c['nsomb'])+(k(c['nuvem'])-k(c['nsomb']))*m[..., None]; cor = cor+(k(c['meio'])-cor)*(.45, .22, .05)[camada]; return Image.fromarray(np.concatenate([cor, a[..., None]*(235, 240, 225)[camada]], 2).clip(0, 255).astype('uint8'), 'RGBA')
def _carta(nome, img, forca, vel, par, escala=(1, 1)):
    """cartão transparente que o vento empurra"""
    q = No(nome); mp = q.n('ShaderNodeMapping', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}); mp.inputs['Scale'].default_value = (*escala, 1); t = q.n('ShaderNodeTexImage', {0: mp.outputs[0]}, image=img); VENTO.append((mp.inputs['Location'], vel, par)); return q, t, forca
def vento(f, camx=0.):
    """chame a cada quadro: nuvens e névoa andam sozinhas e também com a câmera, cada camada no seu passo"""
    for l, v, p in VENTO: l.default_value = (v*f+p*camx, 0, 0)
def nuvens(modo, cam):
    for i, (D, v, p) in enumerate(((58, .00035, .0025), (54, .0008, .007), (50, .0016, .016))):
        if i not in CLIMAS[modo].get('camadas', (0, 1, 2)): continue
        q, t, _ = _carta('nuvem%d' % i, pil_img('nuvem%d_%s' % (i, modo), pinta_nuvens(modo, i)), 1, v, p, (.62, 1)); m = q.fim(q.n('ShaderNodeMixShader', {0: t.outputs[1], 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: t.outputs[0]}).outputs[0]}).outputs[0]); h = 24/cam.data.lens*D/2*1.03; w = h*9/16; o = malha('nuvem', [(-w, -h, -D), (w, -h, -D), (w, h, -D), (-w, h, -D)], [(0, 1, 2, 3)], m, [(0, 0), (1, 0), (1, 1), (0, 1)]); o.parent = cam; o.visible_shadow = False; o.visible_diffuse = False
def bruma(modo, Y=(6.5, 10.5, 15.5), x0=-26, x1=22):
    """bancos de névoa entre as filas de árvores: cada fila descola da outra"""
    W, H = 1024, 256; n = fl.ruido(W, H, 90, 16, 3)+.5*fl.ruido(W, H, 30, 9, 4)+.2*fl.ruido(W, H, 10, 5, 5); y = np.linspace(1, 0, H)[:, None]; a = np.clip(.52+.34*n, 0, 1)*np.clip(y/.10, 0, 1)*np.clip(1-y, 0, 1)**1.25; im = pil_img('bruma', Image.fromarray(np.concatenate([np.full((H, W, 3), 255), a[..., None]*255], 2).astype('uint8'), 'RGBA')); c = np.array(srgb(CLIMAS[modo]['nevoa'][0])[:3]); cl = np.array(srgb(CLIMAS[modo]['baixo'])[:3]); g = np.random.default_rng(2)
    for i, yy in enumerate(Y): q, t, _ = _carta('bruma%d' % i, im, 1, (.0009, -.0006, .0005)[i % 3], 0, ((x1-x0)/11, 1)); m = q.fim(q.n('ShaderNodeMixShader', {0: q.conta('MULTIPLY', t.outputs[1], (.42, .62, .80)[i % 3]), 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: tuple(np.append(c*.55+cl*.45, 1))}).outputs[0]}).outputs[0]); z = fl.altura(0, yy)-.2; o = malha('bruma', [(x0, yy, z), (x1, yy, z), (x1, yy, z+2.2+.55*i), (x0, yy, z+2.2+.55*i)], [(0, 1, 2, 3)], m, [(0, 0), (1, 0), (1, 1), (0, 1)]); o.visible_shadow = False; o.visible_diffuse = False
def mapa(qual, D, meia=True):
    """rende 'Position' ou 'Normal' de cada ponto visível (para pintar luz e sombra depois). Troca os materiais: use por último"""
    sc = bpy.context.scene; r = sc.render
    for m in bpy.data.materials:
        if not m.node_tree: continue
        t = m.node_tree; o = next((n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'), None)
        if o: e = t.nodes.new('ShaderNodeEmission'); t.links.new(t.nodes.new('ShaderNodeNewGeometry').outputs[qual], e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0])
    b = sc.world.node_tree.nodes['Background']; b.inputs[1].default_value = 0; a = (r.resolution_percentage, sc.cycles.samples, sc.cycles.use_denoising, r.image_settings.file_format); r.resolution_percentage = 50 if meia else 100; sc.cycles.samples = 1; sc.cycles.use_denoising = False; sc.cycles.pixel_filter_type = 'BOX'; sc.cycles.filter_width = .01; r.image_settings.file_format = 'OPEN_EXR'; r.image_settings.color_mode = 'RGB'; r.image_settings.color_depth = '32'; r.filepath = f'{D}/{qual}.exr'; bpy.ops.render.render(write_still=True)
    i = bpy.data.images.load(r.filepath); w, h = i.size; p = np.empty(w*h*4, np.float32); i.pixels.foreach_get(p); return p.reshape(h, w, 4)[::-1, :, :3].copy()
def direcao(modo): a, h = CLIMAS[modo]['dir']; return V((-a, -1, -h)).normalized()
def clima(modo, cam, sombra_longe=7.):
    """depois de fl.montar(..., ceu_=False). O céu acompanha a câmera, como se estivesse no infinito."""
    VENTO.clear(); nuvens(modo, cam); bruma(modo); c = CLIMAS[modo]; sc = bpy.context.scene; q = No('ceu_'+modo); u = q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]; m = q.fim(q.n('ShaderNodeEmission', {0: q.n('ShaderNodeTexImage', {0: u}, image=pil_img('ceu_'+modo, pinta_ceu(modo))).outputs[0], 1: 1.05}).outputs[0])
    D = 60.; h = 24/cam.data.lens*D/2*1.03; w = h*9/16; o = malha('ceu', [(-w, -h, -D), (w, -h, -D), (w, h, -D), (-w, h, -D)], [(0, 1, 2, 3)], m, [(0, 0), (1, 0), (1, 1), (0, 1)]); o.parent = cam; o.visible_shadow = False; o.visible_diffuse = False
    l = bpy.data.lights.new('astro', 'SUN'); l.energy = c['forca']; l.color = srgb(c['sol'])[:3]; l.angle = .015; s = bpy.data.objects.new('astro', l); s.rotation_euler = direcao(modo).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(s)
    l = bpy.data.lights.new('cheia', 'AREA'); l.energy = c.get('cheiaE', 95); l.size = 3.; l.color = srgb(c['cheia'])[:3]; s = bpy.data.objects.new('cheia', l); s.location = (-1.6, 1.2, -.6); s.rotation_euler = (math.radians(-35), math.radians(-18), 0); s.parent = cam; sc.collection.objects.link(s); s.visible_glossy = False
    w = sc.world or bpy.data.worlds.new('w'); sc.world = w; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = srgb(c['amb']); b.inputs[1].default_value = c['famb']; fl.nevoa(*c['nevoa'])
    for t in sc.objects: # só os troncos próximos fazem sombra: sobram faixas de sol no chão
        if t.type == 'MESH' and t.name.startswith(('tronco', 'ramos', 'copa', 'cipo')): t.visible_shadow = t.name.startswith('tronco') and min(v[1] for v in t.bound_box) < sombra_longe
    return o
def poca(x, y, rx, ry, s=0):
    """água parada: espelho escuro com borda irregular. Chame reserva() antes de fl.montar para as folhas abrirem espaço."""
    m = bpy.data.materials.get('agua_')
    if not m: q = No('agua_'); n = q.n('ShaderNodeTexNoise', {'Vector': q.n('ShaderNodeNewGeometry').outputs['Position'], 'Scale': 5., 'Detail': 2.}).outputs[0]; b = q.n('ShaderNodeBump', {'Height': n, 'Strength': .05, 'Distance': .02}).outputs[0]; m = q.fim(q.n('ShaderNodeMixShader', {0: .80, 1: q.n('ShaderNodeBsdfDiffuse', {0: srgb('#1a1c2c')}).outputs[0], 2: q.n('ShaderNodeBsdfGlossy', {0: (.92, .95, 1, 1), 'Roughness': .03, 'Normal': b}).outputs[0]}).outputs[0]); m.name = 'agua_'
    P = [(x+math.cos(a)*rx*(1+.10*math.sin(3*a+s)+.06*math.sin(5*a+2*s)), y+math.sin(a)*ry*(1+.10*math.sin(3*a+s)+.06*math.sin(5*a+2*s))) for a in np.linspace(0, 6.2832, 49)[:-1]]; z = max(fl.altura(a, b) for a, b in P+[(x, y)])+.010; te = bpy.data.materials.get('terra')
    if te: Q = [(x+(a-x)*k, y+(b-y)*k) for k in (.97, 1.10, 1.45) for a, b in P]; malha('margem', [(a, b, (z-.004, z+.012, fl.altura(a, b)-.03)[i//48]) for i, (a, b) in enumerate(Q)], [(j*48+i, j*48+(i+1) % 48, (j+1)*48+(i+1) % 48, (j+1)*48+i) for j in range(2) for i in range(48)], te)
    mf = bpy.data.materials.get('folha_seca')
    if mf: # folhagem por cima da borda: esconde a emenda e deixa só o espelho d'água à mostra
        g = np.random.default_rng(int(s*31)+5); L = []; cs = [srgb(c) for c in fl.CHAO]
        for _ in range(int(620*(rx+ry))):
            i = g.integers(48); a, b = P[i]; frente = b < y; k = g.uniform(1.06, 1.5) if frente else g.uniform(.93, 1.5); px, py = x+(a-x)*k+g.normal(0, .02), y+(b-y)*k+g.normal(0, .02); c = np.array(cs[g.integers(len(cs))])*g.uniform(.8, 1.6); c[3] = 1
            pz = max(z, fl.altura(px, py)) if k < 1.2 else z+(fl.altura(px, py)-z)*min(1, (k-1.2)/.3); L.append(((px, py, pz+.004+(.006 if frente else .03)*g.random()), fl.rot(*(g.normal(0, .10 if frente else .30, 2)), g.uniform(0, 6.28)), g.uniform(.035, .06 if frente else .088), tuple(c), int(g.choice([0, 0, 1, 2]))))
        fl.folhas('folhas_borda', L, mf)
    return malha('poca', [(a, b, z) for a, b in P], [tuple(range(48))], m)
def reserva(L): fl.POCAS[:] = [(x, y, rx, ry) for x, y, rx, ry in L]
class Folhagem:
    """folhas(g) em função do tempo: nada é simulado, então qualquer quadro (e subquadro) sai igual sempre."""
    def __init__(s, modo, xis, passo=5, ini=-40, fim=140, por_passo=14, vel=.185, zchao=.05):
        g = np.random.default_rng(7); q = No('fvoa'); c = q.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; u = q.n('ShaderNodeSeparateXYZ', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}); x = q.conta('ABSOLUTE', q.conta('SUBTRACT', u.outputs[0], .5)); c = q.mistura(q.conta('GREATER_THAN', u.outputs[0], .5), c, q.mistura(1., c, (.50, .42, .52, 1), 'MULTIPLY')); c = q.mistura(q.conta('LESS_THAN', x, .016), c, (.05, .02, .03, 1)); m = q.fim(q.n('ShaderNodeEmission', {0: c}).outputs[0]); tom = np.array(srgb(CLIMAS[modo]['pele'])[:3]); s.L, s.P = [], []; s.z0 = zchao; pal = ['#d97a2c', '#e8a83c', '#b8502a', '#f0c050', '#8f9a3c', '#c4622e']; base = []
        for k in range(3):
            for h in pal: o = fl.folhas('fv', [((0, 0, 0), np.eye(3), 1., tuple(np.append(np.array(srgb(h)[:3])*tom*1.05, 1)), k)], m); o.location = (900, 0, 0); base.append(o)
        def nova(**d): o = bpy.data.objects.new('fv_', base[g.integers(len(base))].data); bpy.context.scene.collection.objects.link(o); s.L.append((o, dict(ang=g.uniform(0, 6.28, 3), gira=g.normal(0, .26, 3), fase=g.uniform(0, 6.28), **d)))
        for t0 in range(ini, fim, passo): # chutadas: sobem no vácuo do corredor e ficam para trás
            for _ in range(por_passo): nova(t0=t0+g.uniform(0, 1.5), vida=46, p=(xis(t0)+g.uniform(-.05, .42), g.uniform(-.38, .34), zchao), v=(-vel*g.uniform(.45, 1.15), g.normal(0, .012), g.uniform(.045, .125)), t=g.uniform(.036, .082), T=g.uniform(9, 20))
        a, b = xis(fim), xis(ini)
        for _ in range(int(abs(b-a)*5)): nova(t0=None, p=(g.uniform(a, b), g.uniform(-.9, 2.6), g.uniform(0, 3.2)), v=(g.uniform(.004, .02), 0, -.011), t=g.uniform(.032, .06), T=1)   # caindo no vento
        q = No('po'); u = q.n('ShaderNodeVectorMath', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, operation='LENGTH').outputs['Value']; al = q.conta('MULTIPLY', q.conta('POWER', q.conta('SUBTRACT', 1., u, use_clamp=True), 1.4), q.n('ShaderNodeObjectInfo').outputs['Alpha']); mp = q.fim(q.n('ShaderNodeMixShader', {0: al, 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: tuple(np.append(np.array(srgb('#d8b494')[:3])*tom, 1))}).outputs[0]}).outputs[0])
        for t0 in range(ini, fim, passo):
            for k in range(4): o = malha('po', [(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], [(0, 1, 2, 3)], mp, [(-1, -1), (1, -1), (1, 1), (-1, 1)]); s.P.append((o, t0, xis(t0)+.05+k*.11, g.uniform(-.12, .2), g.uniform(.5, 1.2)))
    def em(s, g):
        for o, d in s.L:
            x, y, z = d['p']; vx, vy, vz = d['v']; a = d['ang']; w = d['gira']
            if d['t0'] is None: t = g; x += vx*t+.07*math.sin(t*.11+d['fase']); z = s.z0+(z+vz*t-s.z0) % 3.2; y += .05*math.sin(t*.13+d['fase']); k = 1.
            else:
                t = g-d['t0']
                if t < 0 or t > d['vida']: o.location = (900, 0, 0); continue
                T = d['T']; x += vx*T*(1-math.exp(-t/T)); y += vy*T*(1-math.exp(-t/T))+.05*math.sin(t*.25+d['fase'])*min(1, t/8); e = 9*(1-math.exp(-t/9)); z = max(s.z0+.01, z+vz*e-.017*(t-e)); k = min(1, t/1.5)*min(1, (d['vida']-t)/6)
            o.matrix_world = Matrix.LocRotScale(V((x, y, z)), Euler((a[0]+w[0]*t, a[1]+w[1]*t, a[2]+w[2]*t)), V((1, 1, 1))*max(1e-4, d['t']*k))
        for o, t0, x, y, r in s.P:
            t = g-t0
            if t < 0 or t > 13: o.location = (900, 0, 0); continue
            o.location = (x-.05*t*.5, y, s.z0+.03+.012*t*r); e = r*(.05+.030*t**.8); o.scale = (e*1.4, 1, e); o.color = (1, 1, 1, .42*(1-t/13)*min(1, t+.4))
