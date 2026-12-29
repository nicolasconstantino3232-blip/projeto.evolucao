"""CADA COISA COM O SEU MATERIAL: ouro é metal, jeans tem trama, luva é borracha, pele deixa a luz entrar, pedra é pedra. Substitui a "tinta única" de pintura.gente()/pintura.mundo() quando a cena pede desenho REALISTA.
O desenho da roupa (cores chapadas de modelo2/roupas) vira mapa: cada cor diz de que é feita (TAB); daí saem cor, relevo (dobra, trama, costura, placa), aspereza e metal, assados uma vez e guardados em cache.
veste(nome, tab)  →  personagem inteiro   ·   mundo(regras)  →  cenário e objetos por pedaço do nome   ·   foto(s, nome, vec)  →  textura fotografada em qualquer material"""
from base import *; import modelo as M, cinema as cin, floresta as fl, json, os, hashlib, tempfile; from scipy import ndimage as nd; from PIL import Image
PI = math.pi; TX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'texturas', 'materia'); MED = json.load(open(os.path.join(TX, 'media.json'))); CA = os.environ.get('MATERIA_CACHE', os.path.join(tempfile.gettempdir(), 'materia_cache')); os.makedirs(CA, exist_ok=True); VERSAO = 3
lin = lambda h: np.array(srgb(h)[:3], np.float32); des = lambda c: np.where(c <= .0031308, c*12.92, 1.055*np.maximum(c, 1e-6)**(1/2.4)-.055)
# ---------- de que é feito: aspereza, metal, trama fotografada (nome, metros por ladrilho, relevo mm, força na cor), dobra (mm), sobe (mm acima do vizinho), quina (mm) ----------
FEITO = dict(brim=(.80, 0, ('brim', .16, .55, .9), 5.5, 0, 0), malha=(.88, 0, ('malha', .15, .35, .5), 4., .9, 2), lona=(.42, 0, ('trama', .20, .25, .35), 3.2, 1.6, 3), borracha=(.30, 0, ('borracha', .30, .10, .15), 2.4, 1.2, 3), couro=(.46, 0, ('granulado', .22, .40, .5), 2.4, 2., 3), metal=(.33, .80, ('metal', .30, .05, .0), 0., 3.6, 9), trama=(.74, 0, ('trama', .16, .35, .55), 5.5, .6, 2), cetim=(.32, 0, ('trama', .12, .10, .1), 3., 1.2, 4), pele=(.46, 0, None, .6, 0, 0), gema=(.05, 0, None, 0., 7., 14), linha=(.75, 0, None, 1., -1.2, 1), costura=(.80, 0, None, 3., 1., 1.2))
ID = {k: i for i, k in enumerate(FEITO)}
_foto = {}
def _le(nome):
    if nome not in _foto: c = np.asarray(Image.open(f'{TX}/{nome}_c.jpg'), np.float32)/255; r = np.asarray(Image.open(f'{TX}/{nome}_r.png'), np.float32)/255; _foto[nome] = (c.mean(2)**2.2, r[..., 3], r[..., 2])
    return _foto[nome]
def _ladrilho(img, W, H, larg, alt, lad):
    """repete a foto em escala real numa área de larg x alt metros"""
    n = img.shape[0]; p = max(8, int(round(lad/larg*W))); k = np.asarray(Image.fromarray(img).resize((p, p), Image.BOX if p < n else Image.BICUBIC)); y = (np.arange(H)*(p/(lad/alt*H))).astype(int) % p; x = np.arange(W) % p; return k[np.ix_(y, x)]
def vincos(W, H, larg, alt, zonas, g):
    """dobras de tecido em mm: arcos que dão a volta no braço ou na perna, mais fechados onde o osso dobra. zonas = [(altura 0..1, espalha, quantas, força)]"""
    F = np.zeros((H, W), np.float32); mmx, mmy = larg*1000/W, alt*1000/H
    for vc, es, n, fo in zonas:
        for _ in range(n):
            v0 = g.normal(vc, es); L = g.uniform(.16, .50)*W; c0 = g.uniform(0, W); q = int(L); xs = np.arange(q); u = xs/max(1, q-1)*2-1; w = g.uniform(3.2, 8.5)/mmy; arco = g.uniform(-26, 26)/mmy; inc = g.normal(0, 24)/mmy; yc = (1-v0)*H+arco*u*u+inc*u+g.normal(0, 3)/mmy*np.sin(u*4+g.uniform(0, 6)); tp = np.clip((1-np.abs(u))*2.2, 0, 1)**1.3; a = fo*g.uniform(.45, 1.); s_ = g.choice((-1, 1)); R = int(w*4)+2; dy = np.arange(-R, R+1)[:, None]; yi = np.round(yc).astype(int); d = (dy+yi-yc)/w; p = np.exp(-d*d)-.62*np.exp(-((d+s_*1.55)/.95)**2); rr = (yi+dy); ok = (rr >= 0) & (rr < H); cc = np.broadcast_to((c0+xs).astype(int) % W, rr.shape); np.add.at(F, (rr[ok], cc[ok]), (a*tp*p)[ok].astype(np.float32))
    g2 = g.normal(0, 1, (H//16+2, W//16+2)).astype(np.float32); m = nd.gaussian_filter(g2, 1.6, mode='wrap'); m = np.asarray(Image.fromarray(m/m.std()).resize((W, H), Image.BICUBIC)); return nd.gaussian_filter(F, 1.1, mode=('nearest', 'wrap'))+m*.35
def classes(A, tab):
    """cada pixel do desenho → a matéria da cor mais próxima da tabela"""
    P = np.array([M.hx('#'+h) for k in tab for h in k.split(',')], np.float32); dono = [v for k, v in tab.items() for _ in k.split(',')]; g = np.stack(np.meshgrid(*[np.arange(32)*8+4]*3, indexing='ij'), -1).reshape(-1, 1, 3).astype(np.float32); LUT = ((g-P[None])**2).sum(2).argmin(1); q = (A.astype(int) >> 3); k = LUT[q[..., 0]*1024+q[..., 1]*32+q[..., 2]]; return nd.median_filter(k, 3), dono
def assa(nome, A, tab, larg, alt, W, H, zonas, colu=None, semente=1):
    """A = desenho (h, w, 3) uint8. colu = para cada coluna da volta real, a coluna do desenho (0..1). Devolve caminhos (cor.png, relevo.exr)"""
    ch = hashlib.md5(repr((VERSAO, nome, sorted((k, v) for k, v in tab.items()), round(larg, 3), round(alt, 3), W, H, zonas, semente, FEITO)).encode()+A[::7, ::7].tobytes()).hexdigest()[:14]; pc, pr = f'{CA}/{nome}_{ch}_c.png', f'{CA}/{nome}_{ch}_r.exr'
    if os.path.exists(pc) and os.path.exists(pr): return pc, pr
    h, w = A.shape[:2]; x = (colu if colu is not None else (np.arange(W)+.5)/W)*w; x = np.clip(x.astype(int), 0, w-1); y = np.clip(((np.arange(H)+.5)/H*h).astype(int), 0, h-1); B = A[np.ix_(y, x)]; k, dono = classes(B, tab); g = np.random.default_rng(semente); mm = alt*1000/H
    cls = np.array([ID[d[0]] for d in dono])[k]; fixa = np.array([lin(d[1]) if d[1] else (0, 0, 0) for d in dono], np.float32)[k]; tem = np.array([bool(d[1]) for d in dono])[k]; C = np.where(tem[..., None], fixa, (B.astype(np.float32)/255)**2.2)
    Fo = vincos(W, H, larg, alt, zonas, g) if zonas else np.zeros((H, W), np.float32); Hh = np.zeros((H, W), np.float32); Ru = np.zeros((H, W), np.float32); Me = np.zeros((H, W), np.float32); lum = np.ones((H, W), np.float32); borda = np.full((H, W), 99., np.float32); li = cls == ID['linha']; dl = nd.distance_transform_edt(~li)*mm if li.any() else np.full((H, W), 99., np.float32)
    nz = lambda e: (lambda q: q/q.std())(nd.gaussian_filter(g.normal(0, 1, (H, W)).astype(np.float32), e/mm, mode='wrap'))
    n1 = np.array(Image.fromarray(nd.gaussian_filter(g.normal(0, 1, (H//8+1, W//8+1)).astype(np.float32), 2.2, mode='wrap')).resize((W, H), Image.BICUBIC)); n1 /= n1.std()
    for nm, (ru, me, tr, do, so, qu) in FEITO.items():
        m = cls == ID[nm]
        if not m.any(): continue
        h_ = Fo*(do/5.5); l_ = np.ones((H, W), np.float32); r_ = np.full((H, W), ru, np.float32)
        if tr: L_, A_, R_ = _le(tr[0]); L_ = _ladrilho(L_, W, H, larg, alt, tr[1]); A_ = _ladrilho(A_, W, H, larg, alt, tr[1]); h_ = h_+(A_-A_.mean())*tr[2]; l_ = np.clip(L_/L_.mean(), .3, 2.4)**tr[3]
        if so: d = nd.distance_transform_edt(np.pad(m, ((1, 1), (0, 0)), constant_values=True) if nm != 'costura' else np.pad(m, ((1, 1), (0, 0))))[1:-1]*mm; q = np.clip(d/max(qu, .1), 0, 1); h_ = h_+so*np.sqrt(1-(1-q)**2); borda = np.where(m, d, borda)
        if do and nm in ('brim', 'trama', 'malha', 'lona'): cr = np.clip(Fo/4.5, -1, 1); l_ = l_*(1+(.42 if nm == 'brim' else .20)*np.clip(cr, 0, 1)-.34*np.clip(-cr, 0, 1))*(1+.07*n1)   # crista gasta e vale escuro
        if nm == 'metal': # risco fino, amassado, sujeira perto da junta
            ri = np.zeros((H, W), np.float32)
            for _ in range(int(W*H/5200)): a = g.uniform(0, PI); L = g.uniform(4, 34)/mm; t = np.linspace(0, 1, max(2, int(L))); yy = (g.uniform(0, H)+np.sin(a)*L*t).astype(int) % H; xx = (g.uniform(0, W)+np.cos(a)*L*t).astype(int) % W; ri[yy, xx] = g.uniform(.3, 1)
            r_ = np.clip(r_+.22*ri+.26*np.exp(-dl/3.5), .16, .85); h_ = h_+.05*n1-.05*ri; l_ = l_*(1-.42*np.exp(-dl/3.))*(1+.05*n1)
        elif nm in ('borracha', 'lona', 'couro'): r_ = np.clip(r_+.07*n1+.12*np.exp(-dl/4.), .12, .95); l_ = l_*(1+.05*n1)*(1-.25*np.exp(-dl/4.))
        elif nm == 'pele': l_ = l_*(1+.025*n1)
        else: r_ = r_+.04*n1
        Hh = np.where(m, h_, Hh); lum = np.where(m, l_, lum); Ru = np.where(m, r_, Ru); Me = np.where(m, me, Me)
    Hh = nd.gaussian_filter(Hh, .6, mode=('nearest', 'wrap')); C = (C*lum[..., None]).clip(0, 1); C = np.stack([nd.gaussian_filter(C[..., i], .55, mode=('nearest', 'wrap')) for i in range(3)], -1); Me = nd.gaussian_filter(Me, .6); Ru = nd.gaussian_filter(Ru, .5)
    Image.fromarray((des(C)*255+.5).clip(0, 255).astype('uint8')).save(pc); _exr(pr, np.stack([Hh/20+.5, Ru, Me], -1)); return pc, pr
def _exr(cam, a):
    H, W = a.shape[:2]; i = bpy.data.images.new('tmp_exr', W, H, float_buffer=True, alpha=False); i.colorspace_settings.name = 'Non-Color'; q = np.ones((H, W, 4), np.float32); q[..., :3] = a[::-1]; i.pixels.foreach_set(q.ravel()); f = bpy.context.scene.render.image_settings; g = (f.media_type, f.file_format, f.color_depth, f.exr_codec) if f.media_type != 'IMAGE' else (None, f.file_format, f.color_depth, None); f.media_type = 'IMAGE'; f.file_format = 'OPEN_EXR'; f.color_depth = '16'; f.exr_codec = 'ZIP'; f.color_mode = 'RGB'; i.save_render(cam); bpy.data.images.remove(i)
    if g[0]: f.media_type = g[0]; f.file_format = g[1]; f.color_depth = g[2]; f.exr_codec = g[3]
def _abre(cam, dado): i = bpy.data.images.load(cam, check_existing=True); i.colorspace_settings.name = 'Non-Color' if dado else 'sRGB'; return i
# ---------- a volta real da peça: UV em metros ----------
def volta(o):
    """cria a UV 'fio' (0..1 na volta e no comprimento, sem esticar na lateral). Devolve (largura m, comprimento m, coluna do desenho para cada ponto da volta)"""
    me = o.data
    if 'lados' not in o:
        l = me.uv_layers.get('uv') or me.uv_layers[0]; a = sum(p.area for p in me.polygons); uv = np.empty(len(me.loops)*2, np.float32); l.data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); au = 0.
        for p in me.polygons: q = uv[p.loop_start:p.loop_start+p.loop_total]; au += abs(np.dot(q[:, 0], np.roll(q[:, 1], 1))-np.dot(q[:, 1], np.roll(q[:, 0], 1)))/2
        k = math.sqrt(max(a, 1e-6)/max(au, 1e-6)); return k, k, None, l.name
    L, S = o['lados'], o['seg']; n = (S+1)*L; co = np.empty(len(me.vertices)*3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3)[:n].reshape(S+1, L, 3); an = co[S//4:max(S//4+1, S*3//4)]; seg = np.linalg.norm(np.roll(an, -1, 1)-an, axis=2).mean(0); lar = float(seg.sum()); s = np.concatenate([[0], np.cumsum(seg)])/max(lar, 1e-6); alt = float(np.linalg.norm(np.diff(co.mean(1), axis=0), axis=1).sum())
    t = (np.arange(L)+.5)/L*2*PI; e = 2/o['quina']; cx = np.sign(np.cos(t))*np.abs(np.cos(t))**e; cy = np.sin(t); u = np.where(cy > 0, (cx*.5+.5)*.5, 1-(cx*.5+.5)*.5); W = 2048; col = (np.arange(W)+.5)/W; x = np.interp(col, s, np.append(cx, cx[0])); fr = np.interp(col, s, np.append(cy, cy[0])) > 0; colu = np.where(fr, (x*.5+.5)*.5, 1-(x*.5+.5)*.5)
    if 'fio' not in me.uv_layers:
        a = me.uv_layers.new(name='fio'); idx = np.empty(len(me.loops), int); me.loops.foreach_get('vertex_index', idx); st = np.empty(len(me.polygons), int); me.polygons.foreach_get('loop_start', st); to = np.empty(len(me.polygons), int); me.polygons.foreach_get('loop_total', to); j = np.where(idx < n, idx % L, 0); i = np.where(idx < n, idx//L, np.where(idx == n, 0, S)); U = s[j].copy(); f = np.repeat(np.arange(len(st)), to); mj = np.full(len(st), 0); np.maximum.at(mj, f, j); U[(j == 0) & (mj[f] == L-1) & (idx < n)] = 1.; o_ = np.stack([U, i/S], 1).astype(np.float32); a.data.foreach_set('uv', o_.ravel())
    return max(lar, .01), max(alt, .01), colu, 'fio'
def foto(s, nome, vec, plano=False):
    """(cor dividida pela média, aspereza, altura, nó da imagem) de uma foto; vec já dividido pelo tamanho do ladrilho"""
    k = dict(projection='FLAT') if plano else dict(projection='BOX', projection_blend=.15); c = s.n('ShaderNodeTexImage', {0: vec}, image=_abre(f'{TX}/{nome}_c.jpg', False), **k).outputs[0]; im = _abre(f'{TX}/{nome}_r.png', True); im.alpha_mode = 'CHANNEL_PACKED'; r = s.n('ShaderNodeTexImage', {0: vec}, image=im, **k); md = MED[nome]['cor']; x = s.n('ShaderNodeSeparateColor', {0: r.outputs[0]}).outputs
    return s.n('ShaderNodeVectorMath', {0: c, 1: tuple(1/max(.01, q) for q in md)}, operation='MULTIPLY').outputs[0], x[2], r.outputs[1]
def _limpa(m, deixa=()):
    t = m.node_tree; import doca9 as d9
    for L in (fl.NEVOA, d9.BAIXO): L[:] = [x for x in L if x[0].id_data != t]   # soquete de nó apagado derruba o Blender
    M.LZ.pop(m.name, None); [t.nodes.remove(n) for n in list(t.nodes) if n not in deixa]; s = No.__new__(No); s.m, s.t = m, t; s.saida = t.nodes.new('ShaderNodeOutputMaterial'); return s
def _pbr(s, c, ru, me, N=None, **k):
    e = {'Base Color': c, 'Roughness': ru, 'Metallic': me}; N and e.update(Normal=N); e.update(k); q = s.n('ShaderNodeBsdfPrincipled', e); q.label = 'materia'; return q
def _base(m):
    ns = m.node_tree.nodes; b = next((n for n in ns if n.type == 'TEX_IMAGE' and n.image and 'pinceladas' not in n.image.name and 'altura_rosto' not in n.image.name and n.image.name[:4] not in ('raio',)), None); r = next((n for n in ns if n.type == 'RGB' and n.label != 'ambiente'), None); return b, tuple(r.outputs[0].default_value)[:3] if r else (.5, .5, .5)
def _px(im): w, h = im.size; a = np.empty(w*h*4, np.float32); im.pixels.foreach_get(a); return (a.reshape(h, w, 4)[::-1, :, :3]*255+.5).clip(0, 255).astype('uint8')
ZONAS = dict(braco=[(.04, .05, 9, 3.2), (.50, .085, 26, 4.2), (.93, .04, 10, 3.), (.5, .30, 14, 2.)], perna=[(.05, .05, 12, 3.4), (.50, .07, 24, 4.4), (.94, .05, 18, 4.), (.5, .30, 16, 2.)], tronco=[(.10, .06, 22, 3.8), (.40, .14, 20, 2.6), (.85, .08, 14, 2.8)], pano=[(.5, .3, 26, 3.)])
def mescla_pele(s, cor, uv, N=None, sss=.16): # pele: a luz entra e sai avermelhada; poro fininho
    po = s.n('ShaderNodeTexNoise', {'Vector': uv, 'Scale': 210., 'Detail': 2.}).outputs[0]; n = s.n('ShaderNodeBump', {'Height': po, 'Strength': .10, 'Distance': .0012, **({'Normal': N} if N else {})}).outputs[0]
    return dict(N=n, **{'Subsurface Weight': sss, 'Subsurface Scale': .030, 'Subsurface Radius': (1., .36, .20), 'Specular IOR Level': .42})
def _fios(cb, tom, W=512, H=1024):
    """mecha: fio por fio, raiz escura, ponta clara"""
    g = np.random.default_rng(int(tom*10)); x = np.arange(W); a = sum(k*(lambda q: q/q.std())(nd.gaussian_filter1d(g.normal(0, 1, W), e, mode='wrap')) for e, k in ((1.3, .8), (3.5, .8), (11, .9))); a = a/a.std(); y = np.linspace(0, 1, H)[:, None]; dx = 5*np.sin(y*7+1.)+3*np.sin(y*17); X = (x[None]+dx).astype(int) % W; F = a[X]; F = F+.25*nd.gaussian_filter1d(g.normal(0, 1, (H, W)), 30, axis=0)*6; v = 1-y; c = lin(cb)*tom; K = np.clip(1+.26*F, .35, 1.9)[..., None]*(.62+.55*v[..., None]); C = c[None, None]*K; C = C*(1+np.array([.10, .02, -.10], np.float32)*np.clip(F, 0, 2)[..., None]); return (des(C.clip(0, 1))*255).clip(0, 255).astype('uint8'), F.astype(np.float32)
def cabelo(m, cor, tom):
    n = m.name; cb = '#%02x%02x%02x' % tuple(int(x) for x in (des(np.array(cor))*255).clip(0, 255)); pc, pr = f'{CA}/fios_{cb[1:]}_{tom}_{VERSAO}_c.png', f'{CA}/fios_{cb[1:]}_{tom}_{VERSAO}_r.exr'
    if not os.path.exists(pr): C, F = _fios(cb, tom); Image.fromarray(C).save(pc); _exr(pr, np.stack([F*.10+.5, np.full_like(F, .36)-.03*F, F*0], -1))
    s = _limpa(m); uv = s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]; c = s.n('ShaderNodeTexImage', {0: uv}, image=_abre(pc, False)).outputs[0]; r = s.n('ShaderNodeSeparateColor', {0: s.n('ShaderNodeTexImage', {0: uv}, image=_abre(pr, True)).outputs[0]}).outputs; b = s.n('ShaderNodeBump', {'Height': r[0], 'Strength': .75, 'Distance': .006}).outputs[0]; tg = s.n('ShaderNodeTangent', direction_type='UV_MAP', uv_map='uv').outputs[0]
    return s.fim(_pbr(s, c, r[1], 0., b, **{'Anisotropic': .70, 'Anisotropic Rotation': .25, 'Tangent': tg, 'Specular IOR Level': .55, 'Sheen Weight': .10, 'Sheen Roughness': .4}).outputs[0])
def rosto(m, b):
    """mantém o desenho do rosto (que troca a cada expressão) e dá pele, poro, relevo e olho molhado"""
    import pintura; s = _limpa(m, (b,)); uv = s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]; s.t.links.new(uv, b.inputs[0]); p = f'{CA}/olho_mask_{VERSAO}.png'
    if not os.path.exists(p): W = 512; a = np.linspace(-1, 1, W); x, z = np.meshgrid(a, -a); q = sum(np.clip(1.25-((x-l*.205)/.150)**2-((z+.045)/.176)**2, 0, 1) for l in (-1, 1)); lb = np.exp(-(x/.12)**2-((z+.47)/.045)**2); Image.fromarray((np.stack([q.clip(0, 1), lb, 0*q], -1)*255).astype('uint8')).save(p)
    e = s.n('ShaderNodeSeparateColor', {0: s.n('ShaderNodeTexImage', {0: uv}, image=_abre(p, True), extension='EXTEND').outputs[0]}).outputs; h = s.n('ShaderNodeTexImage', {0: uv}, image=pintura.altura_rosto(), extension='EXTEND').outputs[0]; n = s.n('ShaderNodeBump', {'Height': h, 'Strength': 1., 'Distance': .030}).outputs[0]; k = mescla_pele(s, None, uv, n); N = k.pop('N'); ru = s.conta('SUBTRACT', s.n('ShaderNodeMapRange', {0: e[0], 1: 0., 2: .7, 3: .47, 4: .06}).outputs[0], s.conta('MULTIPLY', e[1], .14))
    return s.fim(_pbr(s, b.outputs[0], ru, 0., N, **k).outputs[0])
def simples(m, cor, tipo, mult=1.):
    """peça sem desenho (fivela, friso, cadarço): cor + foto da matéria"""
    ru, me, tr, *_ = FEITO[tipo]; s = _limpa(m); c = (*[float(x)*mult for x in cor], 1); N = None
    if tipo == 'pele': uv = s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]; k = mescla_pele(s, None, uv); N = k.pop('N'); return s.fim(_pbr(s, c, ru, 0., N, **k).outputs[0])
    if tr: co = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeTexCoord').outputs['Object'], 3: 1/tr[1]}, operation='SCALE').outputs[0]; f, r_, h = foto(s, tr[0], co); c = s.mistura(tr[3], c, s.mistura(1., c, f, 'MULTIPLY')); N = s.n('ShaderNodeBump', {'Height': h, 'Strength': .8, 'Distance': tr[2]/1000*1.6}).outputs[0]; ru = s.n('ShaderNodeMapRange', {0: r_, 1: MED[tr[0]]['rug']-.25, 2: MED[tr[0]]['rug']+.25, 3: max(.05, ru-.10), 4: ru+.12}).outputs[0]
    return s.fim(_pbr(s, c, ru, float(me), N, **({'Coat Weight': .35, 'Coat Roughness': .10} if tipo == 'borracha' else {})).outputs[0])
def veste(nome, tab, extra={}, cab=None):
    """repinta todos os materiais de um personagem. tab = {'hex,hex': (matéria, cor final ou None)}; extra = {sufixo: matéria} para peças sem desenho ou {sufixo: tab própria}"""
    dono = {}; L = []
    for o in bpy.data.objects:
        if o.type == 'MESH':
            for sl in o.material_slots:
                if sl.material and sl.material.name.startswith(nome): dono.setdefault(sl.material.name, []).append(o)
    for n, obs in dono.items():
        m = bpy.data.materials[n]; k = n[len(nome):].strip('_'); t = m.node_tree
        if not t or any(q.label == 'materia' for q in t.nodes) or n.endswith('trc') or not any(q.type in ('EMISSION',) for q in t.nodes): continue
        b, c = _base(m); ex = next((extra[q] for q in sorted(extra, key=len, reverse=True) if k.startswith(q)), None)
        if k == 'rosto': rosto(m, b); continue
        if k == 'cab' or k[:2] == 'mc': cabelo(m, lin(cab) if cab else c, (1.05, 1.25, 1.5)[int(k[2])] if k[:2] == 'mc' else .72) if k != 'cab' else simples(m, (lin(cab) if cab else np.array(c))*.45, 'malha'); continue
        if k in ('pele', 'orl', 'pc', 'orelha'): simples(m, lin('#%02x%02x%02x' % tuple(_px(b.image)[4, 4])) if b else c, 'pele'); continue
        if isinstance(ex, str): simples(m, lin('#%02x%02x%02x' % tuple(np.median(_px(b.image).reshape(-1, 3), 0).astype(int))) if b else c, ex); continue
        if isinstance(ex, tuple): simples(m, lin(ex[1]), ex[0]); continue
        if not b: simples(m, c, 'malha'); continue
        o = obs[0]; bpy.context.view_layer.update(); larg, alt, colu, uv = volta(o); [volta(x) for x in obs[1:]]; z = 'braco' if k.startswith('manga') else 'perna' if k.startswith('cal') else 'tronco' if k.startswith('cam') else 'pano' if (k.startswith(('capa', 'lca'))) else None; d = 2300. if z else 3200.; W = int(min(2048, max(256, larg*d)))//8*8; H = int(min(2048, max(128, alt*d)))//8*8
        cl = colu[(np.arange(W)*2048//W)] if colu is not None else None; pc, pr = assa(n, _px(b.image), ex if isinstance(ex, dict) else tab, larg, alt, W, H, ZONAS.get(z), cl, len(n)); s = _limpa(m); q = s.n('ShaderNodeUVMap', uv_map=uv).outputs[0]; co = s.n('ShaderNodeTexImage', {0: q}, image=_abre(pc, False), extension='EXTEND' if colu is None else 'REPEAT').outputs[0]; r = s.n('ShaderNodeSeparateColor', {0: s.n('ShaderNodeTexImage', {0: q}, image=_abre(pr, True), extension='EXTEND' if colu is None else 'REPEAT').outputs[0]}).outputs
        N = s.n('ShaderNodeBump', {'Height': r[0], 'Strength': 1., 'Distance': .020}).outputs[0]; s.fim(_pbr(s, co, r[1], r[2], N, **({'Subsurface Weight': .12, 'Subsurface Scale': .02} if k in ('ded', 'pol', 'pal') and 'pele' in str(ex or tab) and nome.startswith('terno') else {})).outputs[0]); L.append((n, W, H))
    return L
def traco(k=.5, cor='#1a1016'):
    """contorno de desenho mais fino e na cor da sombra: continua desenho, sem virar adesivo"""
    for o in bpy.data.objects:
        for m in getattr(o, 'modifiers', []):
            if m.type == 'SOLIDIFY' and m.use_flip_normals and 'fino' not in o: m.thickness *= k; o['fino'] = 1
    for m in bpy.data.materials:
        if m.name.startswith('traco') and m.node_tree:
            for n in m.node_tree.nodes:
                if n.type == 'EMISSION': n.inputs[0].default_value = srgb(cor)
# ---------- cenário e objetos ----------
def _grande(s, p, esc, de, ate, a=0., b=1., semente=0.): # mancha grande, lisa
    n = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: (semente, semente*.7, 0)}, operation='ADD').outputs[0], 'Scale': esc, 'Detail': 3., 'Roughness': .6}).outputs[0]; return s.n('ShaderNodeMapRange', {0: n, 1: de, 2: ate, 3: a, 4: b}, interpolation_type='SMOOTHSTEP').outputs[0]
def pedra(m, tons, lad=1.7, molhado=0., musgo_=0., relevo=.022, quina=True, nevoa=True, foto_='rocha', forca=.95):
    """bloco lavrado: foto de rocha deslocada em cada bloco, tom próprio, quina gasta, encardido que escorre, musgo no pé e poça brilhante no chão"""
    s = _limpa(m); ge = s.n('ShaderNodeNewGeometry'); p = ge.outputs['Position']; il = ge.outputs['Random Per Island']; ds = s.n('ShaderNodeVectorMath', {0: (37., 19., 53.), 3: il}, operation='SCALE').outputs[0]; v = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeVectorMath', {0: p, 3: 1/lad}, operation='SCALE').outputs[0], 1: ds}, operation='ADD').outputs[0]
    f, ru, h = foto(s, foto_, v); k = len(tons); c = s.rampa(il, [(i/(k-1), srgb(t)) for i, t in enumerate(tons)]); bw = s.n('ShaderNodeRGBToBW', {0: f}).outputs[0]; f = s.mistura(.55, f, s.n('ShaderNodeCombineColor', {0: bw, 1: bw, 2: bw}).outputs[0]); c = s.mistura(forca, c, s.mistura(1., c, f, 'MULTIPLY')); nz = s.n('ShaderNodeSeparateXYZ', {0: ge.outputs['Normal']}).outputs[2]; z = s.n('ShaderNodeSeparateXYZ', {0: p}).outputs[2]
    es = _grande(s, s.n('ShaderNodeVectorMath', {0: p, 1: (1., 1., .30)}, operation='MULTIPLY').outputs[0], .55, .36, .64); c = s.mistura(es, s.mistura(1., c, (.46, .44, .42, 1), 'MULTIPLY'), c)
    if quina: po = ge.outputs['Pointiness']; c = s.mistura(s.n('ShaderNodeMapRange', {0: po, 1: .515, 2: .56, 3: 0., 4: .42}).outputs[0], c, s.mistura(1., c, (1.55, 1.48, 1.38, 1), 'MULTIPLY')); c = s.mistura(s.n('ShaderNodeMapRange', {0: po, 1: .485, 2: .44, 3: 0., 4: .75}).outputs[0], c, s.mistura(1., c, (.22, .20, .20, 1), 'MULTIPLY'))
    st = 1.
    if musgo_: # sobe do chão e pousa em cima das pedras
        q = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 1.5, 'Detail': 5., 'Roughness': .7}).outputs[0]; pe = s.n('ShaderNodeMapRange', {0: z, 1: 0., 2: 1.7, 3: .24, 4: 0.}).outputs[0]; al = s.conta('MULTIPLY', s.conta('MAXIMUM', nz, 0.), .13); mk = s.n('ShaderNodeMapRange', {0: s.conta('ADD', s.conta('ADD', q, pe), al), 1: .74-musgo_*.12, 2: .80-musgo_*.12}).outputs[0]; g = s.mistura(q, srgb('#2c3818'), srgb('#6d7a34')); g = s.mistura(1., g, s.n('ShaderNodeCombineColor', {0: bw, 1: bw, 2: bw}).outputs[0], 'MULTIPLY'); c = s.mistura(mk, c, g)
    ru = s.n('ShaderNodeMapRange', {0: ru, 1: .55, 2: 1., 3: .52, 4: .92}).outputs[0]
    if molhado: a = _grande(s, p, .42, .53-.10*molhado, .60-.06*molhado, semente=3.); a = s.conta('MULTIPLY', a, s.conta('GREATER_THAN', nz, .6)); c = s.mistura(a, c, s.mistura(1., c, (.42, .42, .45, 1), 'MULTIPLY')); ru = s.conta('ADD', s.conta('MULTIPLY', ru, s.conta('SUBTRACT', 1., a)), s.conta('MULTIPLY', a, .10)); st = s.n('ShaderNodeMapRange', {0: a, 1: 0., 2: 1., 3: 1., 4: .16}).outputs[0]
    N = s.n('ShaderNodeBump', {'Height': h, 'Strength': st, 'Distance': relevo}).outputs[0]; sh = _pbr(s, c, ru, 0., N, **{'Specular IOR Level': .45}).outputs[0]; return s.fim(fl.com_nevoa(s, sh) if nevoa else sh)
def _obj(s, lad): return s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeTexCoord').outputs['Object'], 3: 1/lad}, operation='SCALE').outputs[0]
def _tom(s, c): return s.mistura(1., c, s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY')
def ferro(m, cor='#3c3d42', oxido=.4, nevoa=True, lad=.7):
    """ferro batido: metal escuro com ferrugem fotografada comendo pelas bordas"""
    s = _limpa(m); v = _obj(s, lad); f, ru, h = foto(s, 'ferrugem', v); p = s.n('ShaderNodeNewGeometry').outputs['Position']; k = s.conta('ADD', _grande(s, p, 2.2, .40, .66), s.conta('MULTIPLY', s.conta('SUBTRACT', .5, h), .8)); ox = s.n('ShaderNodeMapRange', {0: k, 1: 1.-oxido-.12, 2: 1.-oxido+.12}).outputs[0]
    c = s.mistura(ox, srgb(cor), s.mistura(1., srgb('#7a3e1e'), f, 'MULTIPLY')); r = s.mistura(ox, (.40,)*3+(1,), (.88,)*3+(1,)); sh = _pbr(s, c, s.n('ShaderNodeRGBToBW', {0: r}).outputs[0], s.conta('SUBTRACT', 1., ox), s.n('ShaderNodeBump', {'Height': h, 'Strength': .9, 'Distance': .004}).outputs[0]).outputs[0]; return s.fim(fl.com_nevoa(s, sh) if nevoa else sh)
def metal(m, cor, asp=.22, nevoa=False, lad=.35, tom=False):
    s = _limpa(m); v = _obj(s, lad); f, ru, h = foto(s, 'escovado', v); n = s.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': 3., 'Detail': 4.}).outputs[0]; po = s.n('ShaderNodeNewGeometry').outputs['Pointiness']; c = srgb(cor); c = _tom(s, c) if tom else c; c = s.mistura(s.n('ShaderNodeMapRange', {0: po, 1: .49, 2: .44, 3: 0., 4: .75}).outputs[0], c, s.mistura(1., c, (.22, .16, .12, 1), 'MULTIPLY')); r = s.conta('ADD', s.conta('MULTIPLY', s.conta('SUBTRACT', n, .5), .34), asp); r = s.conta('ADD', r, s.conta('MULTIPLY', s.conta('SUBTRACT', ru, MED['escovado']['rug']), .5)); sh = _pbr(s, c, r, 1., s.n('ShaderNodeBump', {'Height': h, 'Strength': .5, 'Distance': .0010}).outputs[0]).outputs[0]; return s.fim(fl.com_nevoa(s, sh) if nevoa else sh)
def madeira(m, cor='#7a5232', lad=.9, nevoa=True, asp=.62, tom=True):
    s = _limpa(m); f, ru, h = foto(s, 'tabua', _obj(s, lad)); c = s.mistura(1., srgb(cor), f, 'MULTIPLY'); c = _tom(s, c) if tom else c; sh = _pbr(s, c, s.conta('ADD', s.conta('MULTIPLY', s.conta('SUBTRACT', ru, .66), .6), asp), 0., s.n('ShaderNodeBump', {'Height': h, 'Strength': .9, 'Distance': .006}).outputs[0]).outputs[0]; return s.fim(fl.com_nevoa(s, sh) if nevoa else sh)
def plastico(m, cor='#0e0f14', asp=.24): # saco de lixo: preto que brilha em mil amassados
    s = _limpa(m); v = s.n('ShaderNodeTexCoord').outputs['Object']; d = s.n('ShaderNodeVectorMath', {0: v, 1: s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeTexNoise', {'Vector': v, 'Scale': 5., 'Detail': 2.}).outputs[1], 3: .22}, operation='SCALE').outputs[0]}, operation='ADD').outputs[0]; e = s.n('ShaderNodeTexVoronoi', {'Vector': s.n('ShaderNodeVectorMath', {0: d, 1: (1., 1., .45)}, operation='MULTIPLY').outputs[0], 'Scale': 13.}, feature='SMOOTH_F1').outputs[0]; e2 = s.n('ShaderNodeTexNoise', {'Vector': d, 'Scale': 16., 'Detail': 3.}).outputs[0]; h = s.conta('ADD', e, s.conta('MULTIPLY', e2, .5))
    return s.fim(_pbr(s, srgb(cor), asp, 0., s.n('ShaderNodeBump', {'Height': h, 'Strength': 1., 'Distance': .030}).outputs[0], **{'Specular IOR Level': .8, 'Coat Weight': .4, 'Coat Roughness': .12}).outputs[0])
def palha(m, cor='#c89a3e'):
    s = _limpa(m); il = s.n('ShaderNodeNewGeometry').outputs['Random Per Island']; o = s.n('ShaderNodeObjectInfo').outputs['Random']; n = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeTexCoord').outputs['Object'], 1: (60., 60., 8.)}, operation='MULTIPLY').outputs[0], 'Scale': 3., 'Detail': 2.}).outputs[0]; k = s.conta('ADD', s.conta('MULTIPLY', o, .5), s.conta('MULTIPLY', n, .5)); c = s.rampa(k, [(.2, srgb('#6e4a18')), (.5, srgb(cor)), (.85, srgb('#e8cc84'))]); return s.fim(_pbr(s, c, .58, 0.).outputs[0])
def tecido(m, cor, tipo='trama'): return simples(m, lin(cor), tipo)
def quina(p, q): # troca a seção quadrada por uma mais redonda sem mexer no desenho
    t = (np.arange(p.L)+.5)/p.L*2*np.pi; e = 2/q; p.cx = np.sign(np.cos(t))*np.abs(np.cos(t))**e; p.cy = np.sign(np.sin(t))*np.abs(np.sin(t))**e
def corpo(h, tronco=2.45, membro=2.1, **fo):
    """tira o corpo de caixa: cintura, quadril, ombro caído, coxa e panturrilha. fo = raios (tr, br, pn, cos, ombro)"""
    h.fo = fo; quina(h.tr, tronco); [quina(p, membro) for p in h.br+h.pn+h.pun+h.bar]; quina(h.cos, tronco)
