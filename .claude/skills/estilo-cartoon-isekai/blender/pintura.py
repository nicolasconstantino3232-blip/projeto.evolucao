"""PINTURA REALISTA COM ALMA DE DESENHO (guache de arte conceitual): a pincelada entorta a superfície, então a luz de verdade da cena quebra em pinceladas; cada uma tem tom e temperatura próprios, com cerdas finas e a sombra puxando para o frio.
pele(s, c, vec, esc, k) → (cor pintada, normal pintada) para usar em qualquer material;  gente(emite, recebe) → repinta todos os personagens de modelo.py/modelo2.py/roupas"""
from base import *; import cinema, modelo as M; from modelo import hx
import modelo2 as M2; from PIL import Image, ImageDraw, ImageFilter
import os; PINC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'texturas', 'pbr', 'pinceladas.png'); _ro0 = M2.rosto2; _TR = {}
def _campo(W=900):
    if W not in _TR:
        a = np.linspace(-1, 1, W, dtype=np.float32); x, z = np.meshgrid(a, -a); G = lambda cx, cz, sx, sz: np.exp(-((x-cx)/sx)**2-((z-cz)/sz)**2); P = lambda cx, cz, sx, sz: G(cx, cz, sx, sz)+G(-cx, cz, sx, sz); r = np.sqrt((x/.98)**2+((z-.02)/1.02)**2)
        luz = .15*G(0, .20, .55, .13)-.27*P(.20, .035, .20, .20)+.20*G(-.012, -.03, .036, .12)+.26*G(-.008, -.150, .048, .042)-.30*G(.080, -.165, .036, .070)-.13*G(-.075, -.180, .030, .045)-.26*G(.01, -.262, .085, .030)+.17*P(.40, -.115, .13, .065)-.12*P(.56, -.42, .16, .20)-.20*G(0, -.575, .15, .040)+.13*G(0, -.69, .16, .065)-.10*G(0, -.34, .05, .05)-.34*np.clip((r-.60)/.40, 0, 1)**1.6
        cor = np.ones((W, W, 3), np.float32); mul_ = lambda m, c: cor.__imul__(1+(np.array(c, np.float32)-1)*m[..., None]); mul_(P(.20, .03, .19, .17), (1.0, .88, .90)); mul_(P(.46, -.24, .20, .14), (1.10, .86, .80)); mul_(G(0, -.17, .10, .07), (1.08, .88, .82)); mul_(np.clip((r-.55)/.45, 0, 1), (.92, .90, 1.06)); mul_(G(0, .28, .6, .16), (1.05, 1.02, .92))
        alt = .50*G(0, -.03, .055, .14)+1.5*G(0, -.155, .078, .064)+.62*P(.070, -.185, .036, .034)+.40*P(.40, -.20, .19, .14)+.36*P(.21, .245, .17, .055)-.62*P(.205, -.03, .145, .150)+.34*P(.205, -.05, .105, .115)+.20*G(0, -.40, .14, .030)+.24*G(0, -.485, .12, .034)-.20*G(0, -.55, .15, .030)+.40*G(0, -.70, .16, .10)-.10*G(0, -.30, .022, .05)
        g = np.random.default_rng(3); T = [] # pinceladas fixas: a textura não ferve quando a expressão muda
        for i in range(2600): px, pz = g.uniform(-1, 1, 2); n_ = math.atan2(pz, px)+PI/2+g.normal(0, .5); n_ = PI/2+g.normal(0, .35) if abs(px) < .07 and -.25 < pz < .15 else n_; L = g.uniform(.030, .085)*(.6 if abs(px) < .5 and pz > -.6 else 1.2); T.append((px, pz, math.cos(n_)*L, math.sin(n_)*L, g.uniform(.010, .026), g.uniform(.965, 1.035), g.uniform(-.018, .018)))
        _TR[W] = (x, z, luz, cor, alt, T, G, P)
    return _TR[W]
PI = math.pi
def rosto_pintado(pele_, cab, olho=1., px=0., py=0., sobr=0., sobry=0., boca='sorriso', **k):
    """o mesmo rosto de modelo2, repintado: volume de testa, órbita, nariz, maçã do rosto, lábio e queixo em pinceladas, íris com fibras, olho com sombra da pálpebra"""
    W = 900; A = np.asarray(_ro0(pele_, cab, olho, px, py, sobr, sobry, boca, **k).resize((W, W), Image.LANCZOS), np.float32); x, z, luz, cor, alt, T, G, P = _campo(W); pl = hx(pele_).astype(np.float32); q = A/pl; m = ((q[..., 0] > .70) & (q[..., 0] < 1.24) & (q[..., 1] > .54) & (np.abs(q[..., 1]-q[..., 2]) < .17) & (q[..., 1] < 1.2)).astype(np.float32)
    m = np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.6)), np.float32)[..., None]/255; mz = -.43; lab = np.array(hx(k.get('labio') or M2.hexa(M2.mul(pele_, (.80, .56, .52)))), np.float32)
    m0 = np.asarray(Image.fromarray((m[..., 0]*255).astype('uint8')).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(5)), np.float32)[..., None]/255; L_ = A*m0+pl*(1-m0)
    B = (pl*.55+L_*.45)*(1+luz[..., None]*(1.15 if pl.sum() > 420 else 1.35))*cor
    if boca in ('sorriso', 'traco', 'triste'): u = G(0, mz-.052, .105, .030)[..., None]*.75; B = B*(1-u)+lab*1.12*u; u = G(0, mz+.030, .115, .022)[..., None]*.62; B = B*(1-u)+lab*.82*u; B *= 1+.30*G(-.02, mz-.055, .045, .012)[..., None]
    B = B.clip(0, 255); im = Image.fromarray(B.astype('uint8')); d = ImageDraw.Draw(im); at = lambda a, b: B[min(W-1, max(0, int((1-b)*W/2))), min(W-1, max(0, int((a+1)*W/2)))]
    for a, b, u, v, w, t, h in T: c = at(a, b)*t*np.array((1+h, 1, 1-h)); p0, p1 = ((a-u+1)*W/2, (1-b+v)*W/2), ((a+u+1)*W/2, (1-b-v)*W/2); w_ = w*W/2; d.line((*p0, *p1), fill=tuple(c.clip(0, 255).astype(int)), width=max(2, int(w_*2))); [d.ellipse((e[0]-w_, e[1]-w_, e[0]+w_, e[1]+w_), fill=tuple(c.clip(0, 255).astype(int))) for e in (p0, p1)]
    pin = np.asarray(im.filter(ImageFilter.GaussianBlur(1.3)), np.float32); fi = np.random.default_rng(1).normal(0, 1, (W//2, W//2)).astype(np.float32); fi = np.asarray(Image.fromarray(fi).resize((W, W), Image.BILINEAR)); S_ = pin*.50+B*.50; S_ *= 1+.014*fi[..., None]
    if olho > .2: # olho: branco com volume, íris com fibras
        O = A.copy(); an = None
        for s in (-1, 1):
            ex, ey = s*.205, -.045; rx, rz = .150, .176*min(1.18, max(.42, olho)); e = ((x-ex)/rx)**2+((z-ey)/rz)**2; w = (e < 1.02)[..., None]; ix, iz = ex+px*.060-s*.014, ey+py*.055-.010; r = .106 if olho <= 1.1 else .080; ri = np.sqrt((x-ix)**2+((z-iz)/1.1)**2)/r; an = np.arctan2(z-iz, x-ix); f = 1+.16*np.sin(an*23+3*np.sin(an*5))*np.clip((ri-.42)*3, 0, 1)*(ri < .98); som = 1-.26*np.clip(e, 0, 1)**2.2-.20*np.clip((z-(ey+rz*.25))/(rz*.75), 0, 1); bc = (ri > 1.02)[..., None]; O = np.where(w, np.where(bc, O*som[..., None]*np.array((1., .965, .96), np.float32), O*f[..., None]), O)
        A = O
    R_ = S_*m+A*(1-m); return Image.fromarray(R_.clip(0, 255).astype('uint8'))
def realista():
    """liga o rosto pintado para todo personagem criado daqui para a frente"""
    M2.rosto2 = rosto_pintado; import sys; v = M2.mul
    if getattr(v, 'quente', 0): return
    def mul(c, k, *a): # luz de pintor: clarear puxa para o creme, nunca para o amarelo-limão
        if a or not isinstance(k, (int, float)) or k <= 1 or not isinstance(c, str): return v(c, k, *a)
        q = hx(c); return tuple(int(a) for a in q+(np.array((255., 240., 208.))-q)*min(.6, (k-1)*.36))
    mul.quente = 1; [setattr(m, 'mul', mul) for m in list(sys.modules.values()) if getattr(m, 'mul', None) is v]
def altura_rosto():
    im = bpy.data.images.get('altura_rosto')
    if not im: a = _campo(900)[4][::2, ::2]; a = ((a-a.min())/(a.max()-a.min())); im = M.pil_img('altura_rosto', Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))); im.colorspace_settings.name = 'Non-Color'
    return im
def pincel(s, vec, esc=(9., 9., 9.), k=.55, gira=.5, N=None):
    """vec = coordenada do objeto (caixa) ou UV; esc = pinceladas por unidade em cada eixo; k = quanto entorta a luz. Lê o ladrilho pronto de texturas/pinceladas.py: um só acesso por raio. Devolve (sorteio RGB, cerdas 0..1, normal)"""
    im = bpy.data.images.load(PINC, check_existing=True); im.colorspace_settings.name = 'Non-Color'; im.alpha_mode = 'CHANNEL_PACKED'; pl = esc[2] == 1.; v = s.n('ShaderNodeVectorMath', {0: vec, 1: (esc[0]/24, esc[1]/(9 if pl else 24), esc[2]/9)}, operation='MULTIPLY').outputs[0]   # o ladrilho tem ~24 pinceladas na largura e ~9 na altura
    t = s.n('ShaderNodeTexImage', {0: v}, image=im, projection='FLAT' if pl else 'BOX', projection_blend=0. if pl else .10); r, ce = t.outputs[0], t.outputs[1]; N = N or s.n('ShaderNodeNewGeometry').outputs['Normal']; d = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeVectorMath', {0: r, 1: (.5, .5, .5)}, operation='SUBTRACT').outputs[0], 3: k}, operation='SCALE').outputs[0]
    return r, ce, s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeVectorMath', {0: N, 1: d}, operation='ADD').outputs[0]}, operation='NORMALIZE').outputs[0]
def pele(s, c, vec, esc=(9., 9., 9.), k=.55, var=.16, frio=.5, ao=.12, gira=.5, N=None):
    """c = cor de base (socket ou cor). var = diferença de tom entre pinceladas; frio = quanto a sombra de contato puxa para o azul-violeta"""
    r, ce, n = pincel(s, vec, esc, k, gira, N); x, y, z = s.n('ShaderNodeSeparateColor', {0: r}).outputs[:3]; K = s.conta
    vl = K('ADD', 1.-var, K('MULTIPLY', x, var*2)); vl = K('MULTIPLY', vl, K('ADD', 1.-var*.9, K('MULTIPLY', ce, var*1.8))); t = s.mistura(y, (.93, .97, 1.07, 1), (1.07, 1.01, .92, 1)); c = s.mistura(1., c, t, 'MULTIPLY'); c = s.mistura(1., c, s.n('ShaderNodeCombineColor', {0: vl, 1: vl, 2: vl}).outputs[0], 'MULTIPLY')
    if ao: a = s.n('ShaderNodeAmbientOcclusion', {'Distance': ao, 'Normal': n}, samples=2).outputs[1]; c = s.mistura(1., c, s.rampa(a, [(.18, tuple(mix(1, q, frio+.3) for q in (.40, .28, .48))), (.80, (1, 1, 1))]), 'MULTIPLY')
    return c, n
def gente(emite=.15, recebe=.95, k=.62, var=.10):
    """chamar depois de criar os personagens, no lugar de liga_na_luz(). A cor da peça continua a mesma; a luz da cena passa a modelar o volume em pinceladas"""
    traco_vaza()
    for nome in M.LZ:
        m = bpy.data.materials.get(nome); t = m and m.node_tree
        if not t or any(n.label == 'pintado' for n in t.nodes): continue
        s = No.__new__(No); s.m, s.t = m, t; e = next(n for n in t.nodes if n.type == 'EMISSION'); so = s.saida = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); base = next((n for n in t.nodes if n.type == 'TEX_IMAGE'), None) or next(n for n in t.nodes if n.type == 'RGB' and n.label != 'ambiente'); img = base.type == 'TEX_IMAGE'; am = next(n for n in t.nodes if n.type == 'RGB' and n.label == 'ambiente').outputs[0]
        uv = s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]; mc = 'mc' in nome or 'mecha' in nome or nome.endswith('cab'); ro = 'rosto' in nome; tr = nome.endswith(('tr', 'cam')); esc = (9., 5., 1.) if mc else (15., 15., 1.) if ro else (34., 6., 1.) if tr else (20., 7., 1.)
        N_ = s.n('ShaderNodeBump', {'Height': s.n('ShaderNodeTexImage', {0: uv}, image=altura_rosto(), extension='EXTEND').outputs[0], 'Strength': 1., 'Distance': .030}).outputs[0] if ro else None
        c, n = pele(s, base.outputs[0], uv, esc, k*(.13 if ro else 1.), var*(.22 if ro else 1.5 if mc else 1.), .4, .05, N=N_); c = s.mistura(1., c, am, 'MULTIPLY')
        N0 = s.n('ShaderNodeNewGeometry').outputs['Normal']; so_ = next((q for q in t.nodes if q.type == 'MAP_RANGE'), None); fr = so_.outputs[0] if so_ else None; ce_ = s.mistura(fr, s.mistura(1., c, (.74, .66, .92, 1), 'MULTIPLY'), c) if fr else c
        if so_: L_ = next((q for q in t.nodes if q.type == 'VECT_MATH' and q.operation == 'DOT_PRODUCT'), None); L_ and t.links.new(n, L_.inputs[0]); so_.inputs[1].default_value, so_.inputs[2].default_value = -.05, .55
        # borda acesa: a luz que vem de trás desenha um filete no contorno
        b = s.n('ShaderNodeBsdfDiffuse', {0: s.mistura(1., ce_, (recebe,)*3+(1,), 'MULTIPLY'), 'Normal': n}).outputs[0]; t.links.new(ce_, e.inputs[0]); e.inputs[1].default_value = emite; e.label = 'emite'; g = s.n('ShaderNodeMixShader', {0: s.conta('MULTIPLY', s.n('ShaderNodeLayerWeight', {0: .22, 'Normal': n}).outputs[1], .16 if not mc else .30), 1: b, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, .95, .9, 1), 'Roughness': .42, 'Normal': n}).outputs[0]}).outputs[0]
        if ro or nome.endswith(('ca', 'pe', 'ma', 'orelha')): ss = s.n('ShaderNodeSubsurfaceScattering', {0: s.mistura(1., ce_, (recebe*1.25, recebe*1.18, recebe*1.15, 1), 'MULTIPLY'), 'Scale': .035, 'Radius': (1., .32, .18), 'Normal': n}).outputs[0]; g = s.n('ShaderNodeMixShader', {0: .42, 1: g, 2: ss}).outputs[0]   # dispersão: a luz entra na pele e sai avermelhada
        a = s.n('ShaderNodeAddShader', {0: e.outputs[0], 1: g}); a.label = 'pintado'; t.links.new(a.outputs[0], so.inputs[0])
def traco_vaza():
    """o casco do contorno fazia sombra no próprio personagem: agora ele só existe para a câmera, e a luz da cena chega na pele"""
    for m in bpy.data.materials:
        t = m.use_nodes and m.node_tree
        if not t or any(n.label == 'vaza' for n in t.nodes) or not any(n.type == 'BSDF_TRANSPARENT' for n in t.nodes): continue
        mx = next((n for n in t.nodes if n.type == 'MIX_SHADER' and n.inputs[0].links and n.inputs[0].links[0].from_socket.name == 'Backfacing'), None)
        if not mx: continue
        tr = next(n for n in t.nodes if n.type == 'BSDF_TRANSPARENT'); inv = mx.inputs[1].links[0].from_node == tr
        if inv: continue
        s = No.__new__(No); s.m, s.t = m, t; b = mx.inputs[0].links[0].from_socket; lp = s.n('ShaderNodeLightPath'); q = s.n('ShaderNodeMath', {0: b, 1: s.conta('MAXIMUM', lp.outputs['Is Shadow Ray'], lp.outputs['Is Diffuse Ray'])}, operation='MAXIMUM'); q.label = 'vaza'; t.links.new(q.outputs[0], mx.inputs[0])
def mundo(esc=(6., 6., 2.6), k=.45, var=.11, frio=.5, quina=0., so=None, pula=(), uv=(), solto=False, uv_esc=(16., 8., 1.), verniz=.05, rug=(.30, .70), mapa={}):
    """repinta TODO o resto (parede, chão, móvel, objeto, povo congelado): cada tinta difusa ganha pinceladas presas na superfície. quina>0 arredonda as arestas na luz. uv = pedaços de nome cujos objetos se deformam (usa o UV em vez da posição); solto = objetos rígidos que andam (a pincelada anda junto); verniz/rug = brilho com rugosidade irregular; mapa = {pedaço do nome: (textura de texturas/pbr, tamanho do ladrilho em metros, força)} = relevo fotografado (mapa de normais + rugosidade) por baixo da pincelada"""
    q = 0
    for m in list(bpy.data.materials):
        t = m.use_nodes and m.node_tree
        if not t or m.name in M.LZ or (so and not any(a in m.name for a in so)) or any(a in m.name for a in pula): continue
        s = None
        for b in [n for n in t.nodes if n.type in ('BSDF_DIFFUSE', 'BSDF_PRINCIPLED') and n.label != 'pintado']:
            s = s or No.__new__(No); s.m, s.t = m, t; e = b.inputs[0]; c = e.links[0].from_socket if e.links else tuple(e.default_value); n_ = b.inputs['Normal']; N = n_.links[0].from_socket if n_.links else (s.n('ShaderNodeBevel', {0: quina}, samples=2).outputs[0] if quina else None)
            mp = next((q_ for a, q_ in mapa.items() if a in m.name), None); pm = mp and s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeTexCoord').outputs['Object'], 3: 1./mp[1]}, operation='SCALE').outputs[0]; N = cinema.normais(s, mp[0], pm, mp[2], N) if mp else N
            d = any(a in m.name for a in uv); v = s.n('ShaderNodeUVMap').outputs[0] if d else s.n('ShaderNodeTexCoord').outputs['Object']; c, n = pele(s, c, v, uv_esc if d else esc, k, var, frio, 0, .5, N); t.links.new(c, e); t.links.new(n, n_); b.label = 'pintado'; q += 1
            if verniz and b.type == 'BSDF_DIFFUSE': P_ = [l.to_socket for l in b.outputs[0].links]; ru = cinema.rugoso(s, mp[0], pm, .16, .80) if mp else s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeRGBToBW', {0: c}).outputs[0], 1: 0., 2: .6, 3: rug[1], 4: rug[0]}).outputs[0]; g = s.n('ShaderNodeBsdfGlossy', {0: (1, .97, .93, 1), 'Roughness': ru, 'Normal': n}).outputs[0]; mx = s.n('ShaderNodeMixShader', {0: s.conta('ADD', verniz*.5, s.conta('MULTIPLY', s.n('ShaderNodeLayerWeight', {0: .12, 'Normal': n}).outputs[0], .55)), 1: b.outputs[0], 2: g}); mx.label = 'verniz'; [t.links.new(mx.outputs[0], a) for a in P_]
    return q
