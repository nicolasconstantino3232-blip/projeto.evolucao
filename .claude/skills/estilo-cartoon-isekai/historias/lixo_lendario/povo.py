"""POVO DA CIDADE: figurantes no MESMO molde da Nina (corpo redondo, rosto desenhado, mechas, dedos, traço). Cada pessoa é montada, posada e congelada em uma malha leve para repetir na multidão, na calçada, nas lojas e nos apartamentos.
python povo.py assa 0,1,2  →  arte/povo/pN.blend + pinturas;  import povo; povo.carrega(); povo.me(quem, pose) → malha;  python povo.py prova saida.png [quem,...]
poses: 0 parado, 1 comemora, 2 filma com o celular, 3 cartaz, 4 anda, 5 sentado, 6 atrás do balcão, 7 acena, 8 conversa"""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); sys.path.insert(0, os.path.join(AQ, '..', '..', 'blender')); DIR = AQ+'/arte/povo'
from base import *; from PIL import Image, ImageDraw
QUEM = ('fa', 'ruiva', 'moletom', 'rosa', 'senhor', 'senhora', 'lojista', 'padeira', 'aluna', 'chefe', 'cosplay', 'barba'); VAI = {'fa': (0, 1, 3, 7, 4), 'ruiva': (1, 2, 7, 0, 5), 'moletom': (1, 2, 4, 5, 8), 'rosa': (1, 2, 3, 4, 8), 'senhor': (0, 4, 5, 8, 7), 'senhora': (0, 4, 5, 7, 8), 'lojista': (6, 0, 8, 4), 'padeira': (6, 0, 7, 8), 'aluna': (1, 2, 4, 5, 7), 'chefe': (0, 2, 4, 5, 8), 'cosplay': (1, 3, 7, 5), 'barba': (1, 2, 0, 6, 4)}
_M = {}
# ---------- usar ----------
def _mat(nome, img=None, traco=False):
    import floresta as fl
    s = No(nome)
    if traco: c = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; e = s.n('ShaderNodeEmission', {0: c, 1: .55}).outputs[0]; lp = s.n('ShaderNodeLightPath'); fa = s.conta('MAXIMUM', s.n('ShaderNodeNewGeometry').outputs['Backfacing'], s.conta('MAXIMUM', lp.outputs['Is Shadow Ray'], lp.outputs['Is Diffuse Ray'])); return s.fim(s.n('ShaderNodeMixShader', {0: fa, 1: fl.com_nevoa(s, e), 2: s.n('ShaderNodeBsdfTransparent').outputs[0]}).outputs[0])
    c = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=img, extension='EXTEND').outputs[0] if img else s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]
    l = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeNewGeometry').outputs['Normal'], 1: V((-.45, -.5, .74)).normalized()}, operation='DOT_PRODUCT').outputs['Value']; m = s.n('ShaderNodeMapRange', {0: l, 1: -.12, 2: .06}, interpolation_type='SMOOTHSTEP').outputs[0]; c2 = s.mistura(m, s.mistura(1., c, srgb('#b0a0c4'), 'MULTIPLY'), c)
    c2 = s.mistura(1., c2, s.rampa(s.n('ShaderNodeAmbientOcclusion', {'Distance': .10}, samples=2).outputs[1], [(.2, (.55, .42, .55)), (.8, (1, 1, 1))]), 'MULTIPLY'); return s.fim(fl.com_nevoa(s, s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeEmission', {0: c2, 1: .10}).outputs[0], 1: s.n('ShaderNodeBsdfDiffuse', {0: s.mistura(1., c2, (.86, .86, .86, 1), 'MULTIPLY')}).outputs[0]}).outputs[0]))
def carrega(so=None):
    """lê as malhas congeladas e refaz as tintas na névoa da cena atual"""
    _M.clear(); MA = {}
    for f in sorted(os.listdir(DIR)):
        if not f.endswith('.blend') or (so and f[:-6] not in so): continue
        with bpy.data.libraries.load(f'{DIR}/{f}') as (de, pa): pa.meshes = [n for n in de.meshes if n.startswith('pv_')]
        for m in pa.meshes:
            _M[m.name.split('.')[0]] = m
            for i, a in enumerate(m.materials):
                k = a.name.split('.')[0]
                if k not in MA: MA[k] = _mat('L'+k, bpy.data.images.load(f'{DIR}/{k[3:]}.png') if k[:3] == 'im_' else None, k == 'pv_traco')
                m.materials[i] = MA[k]
    return _M
def me(q, p): q = QUEM[q % len(QUEM)] if isinstance(q, int) else q; return _M.get(f'pv_{q}_{p}') or _M[f'pv_{q}_{VAI[q][0]}']
def quem(p): return [q for q in QUEM if p in VAI[q] and f'pv_{q}_{p}' in _M]
# ---------- fazer ----------
def fabrica(L_):
    from elenco import R, Morador, fluxo, vinco, mancha, linha, mul, pesponto, _dir, juba, gomalina, paleto, manga_terno, calca_terno, capa, oval, fonte_, RO; import modelo2 as M2; from movimento import MAO; import elenco, pintura; pintura.realista(); mul = M2.mul
    def curto(s=3): T = []; g = np.random.default_rng(s); k = _dir(30, 70); [T.append((fluxo(a, e, g.uniform(-14, 14)+(16 if e > 50 else 0), -24+g.uniform(-6, 4), 1.03, .10, 1.09, g.uniform(-3, 3), 6), .040, .016, i % 3, 0.)) for i, (a, e) in enumerate([(-180+j*24, 34 if abs(-180+j*24) > 60 else 50) for j in range(15)]+[(-180+j*36+12, 58) for j in range(10)]+[(-150+j*60, 76) for j in range(6)])]; return T
    def longo(s=5):
        T = []; g = np.random.default_rng(s)
        for i in range(26):
            a = -180+i*360/26
            if abs(a) < 34: continue
            P = fluxo(a*.55, 72, a*.50, -84, 1.04, .10, 1.12, 3, 6); z = P[-1]; T.append((P+[z+V((z.x*.10, z.y*.06, -.07)), z+V((z.x*.02, z.y*.02, -.15-.03*g.random()))], .040, .018, i % 3, .35))
        T += [(fluxo(6, 68, l*q, -30, 1.05, .16, 1.10, l*4, 7), .036, .016, 1+(q > 40), .2) for l, q in ((-1, 24), (-1, 46), (1, 30), (1, 52))]; return T
    def coque(s=7): T = [(fluxo(a, 40 if abs(a) > 50 else 54, (180-abs(a))*.6*(1 if a > 0 else -1), 18, 1.04, .08, 1.06, 0, 7), .036, .015, i % 3, 0.) for i, a in enumerate(np.linspace(-176, 176, 20))]; c = _dir(180, 40)*R*1.22; T += [([c+V((math.cos(a+u)*.055, math.sin(a+u)*.030, math.sin(a*2)*.02+.03*math.sin(a+u*2))) for u in np.linspace(0, 2.4, 6)], .030, .024, i % 3, 0.) for i, a in enumerate(np.arange(8)*.785)]; return T
    def basico(d, X, B, Y, c): es = mul(c, .70); RO.riscos(d, 1400, 1400, mul(c, .92), 40); [vinco(d, F, Y, l, v, -.06, es, 26) for F in (X, B) for l, v in ((-1, .66), (1, .62), (-1, .28), (1, .32))]
    def camiseta(est='V', c2='#c8303a', gola='#fff4e0'):
        def f(d, X, B, Y, c):
            basico(d, X, B, Y, c); [d.arc((F(-.42) if F is X else F(.42), Y(1.12), F(.42) if F is X else F(-.42), Y(.84)), 0, 180, fill=gola, width=34) for F in (X, B)]; ln = mul(c2, .5)
            if est == 'V': P = [(X(a), Y(b)) for a, b in ((-.52, .72), (-.24, .72), (0, .38), (.24, .72), (.52, .72), (.12, .22), (-.12, .22))]; d.polygon(P, fill=c2); d.line(P+P[:1], fill=ln, width=10, joint='curve'); d.text((B(0), Y(.72)), 'VALENTE', font=fonte_(104), fill=c2, anchor='mm'); d.text((B(0), Y(.52)), '1', font=fonte_(230), fill=c2, anchor='mm')
            elif est == 'estrela': P = [(X(math.sin(i*PI_/5)*(.46 if i % 2 == 0 else .20)), Y(.50+math.cos(i*PI_/5)*(.26 if i % 2 == 0 else .11))) for i in range(10)]; d.polygon(P, fill=c2); d.line(P+P[:1], fill=ln, width=10, joint='curve')
            elif est == 'listra': [d.rectangle((0, Y(v+.055), 1400, Y(v)), fill=c2) for v in np.arange(.08, .84, .15)]
        return f
    PI_ = math.pi
    def curta(pele): # manga curta: tecido até acima do cotovelo, depois pele
        def f(d, X, B, Y, c): d.rectangle((0, 0, 900, Y(.40)), fill=pele); d.rectangle((0, Y(.44), 900, Y(.40)), fill=mul(c, .74)); d.line((0, Y(.445), 900, Y(.445)), fill=mul(c, .42), width=9); d.line((0, Y(.40), 900, Y(.40)), fill=mul(c, .42), width=9); d.rectangle((0, Y(.46), 900, Y(.445)), fill=mul(pele, .80)); [vinco(d, F, Y, 1, .24, .03, mul(c, .70)) for F in (X, B)]
        return f
    def comprida(d, X, B, Y, c): [vinco(d, F, Y, l, v, e, mul(c, .66)) for F in (X, B) for l, v, e in ((-1, .46, .03), (1, .42, -.025), (-1, .14, .02), (1, .80, .02))]; d.rectangle((0, Y(1), 900, Y(.94)), fill=mul(c, .78))
    def calca(d, X, B, Y, c): RO.riscos(d, 900, 1800, mul(c, .90), 40); [vinco(d, F, Y, l, v, e, mul(c, .64)) for F in (X, B) for l, v, e in ((-1, .46, .024), (1, .47, .02), (-1, .88, .02), (1, .14, .03))]; [d.line((F(.92), 0, F(.92), 1800), fill=mul(c, 1.35), width=7) for F in (X, B)]
    def social(c2, av=None, susp=None):
        def f(d, X, B, Y, c):
            basico(d, X, B, Y, c); ln = mul(c, .5); [d.line((x, 0, x, 1400), fill=mul(c, .90), width=6) for x in range(20, 1400, 58)]; d.line((X(0), 0, X(0), 1400), fill=ln, width=9); [oval(d, X(.05), Y(v), 12, 12, fill='#fff8ec', outline=ln, width=5) for v in (.86, .72, .58, .44)]; [d.polygon([(X(0), Y(.88)), (X(l*.14), Y(1)), (X(l*.44), Y(1)), (X(l*.28), Y(.82))], fill=mul(c, 1.12), outline=ln) for l in (-1, 1)]
            if susp: [d.line((F(l*.40), 0, F(l*.34), 1400), fill=susp, width=54) for F in (X, B) for l in (-1, 1)]
            if av: P = [(X(-.44), Y(.76)), (X(.44), Y(.76)), (X(.72), Y(.44)), (X(.82), Y(0)), (X(-.82), Y(0)), (X(-.72), Y(.44))]; d.polygon(P, fill=av); d.line(P+P[:1], fill=mul(av, .45), width=11, joint='curve'); [d.line((X(l*.42), Y(.76), X(l*.50), Y(1)), fill=av, width=60) for l in (-1, 1)]; d.rounded_rectangle((X(-.40), Y(.36), X(.40), Y(.10)), 22, fill=mul(av, .90), outline=mul(av, .45), width=9); d.rectangle((min(B(-1), B(1)), Y(.24), max(B(-1), B(1)), Y(.15)), fill=av)
        return f
    def moleton(txt):
        def f(d, X, B, Y, c): basico(d, X, B, Y, c); P = [(X(-.56), Y(.10)), (X(.56), Y(.10)), (X(.36), Y(.36)), (X(-.36), Y(.36))]; d.polygon(P, fill=mul(c, .90)); d.line(P+P[:1], fill=mul(c, .52), width=10, joint='curve'); d.text((X(0), Y(.60)), txt, font=fonte_(128), fill='#fff2da', anchor='mm'); d.rectangle((0, Y(.06), 1400, Y(0)), fill=mul(c, .78))
        return f
    def bone(cor, aba=True):
        def cria(s):
            C = s.cb; fa = lambda d, w, h: [d.line((w*u, 0, w*u, h), fill=mul(cor, .62), width=9) for u in (.0, .125, .25, .375, .5, .625, .75, .875)]; s.peca('bon', cor, 14, 40, 2., f=fa, pai=C, esp=.005).mover([(0, .006, R*z) for z in (.36, .44, .62, .84, 1.04, 1.16, 1.20)], [(R*r, R*r*1.03) for r in (1.17, 1.19, 1.16, .98, .66, .26, .02)], (0, -1, 0), .6); aba and s.peca('aba', mul_h(cor, .86), 10, 24, 2.2, pai=C).mover([(0, -R*.98, R*.42), (0, -R*1.40, R*.40), (0, -R*1.76, R*.30)], [(R*.92, .008), (R*.82, .008), (R*.40, .006)], (0, 0, 1), .6); s.peca('bot', mul_h(cor, .7), 6, 10, 2., pai=C).mover([(0, .006, R*1.17), (0, .006, R*1.24)], [(.013, .013), (.008, .008)], (0, -1, 0), .7); return lambda p, G: None
        return cria
    mul_h = lambda c, k: M2.hexa(mul(c, k))
    def P_(nome, pele, cab, pent, tr, cal, art, man=None, tenis='#f4f0ea', kit=(), sem=5, **k):
        return Morador(nome, pele=pele, sombra='#d1c8c3', cabelo=cab, risco=mul_h(cab, 1.7), iris=k.pop('iris', '#5a3a24'), cab=dict(semente=sem, alto=(.02, 0), ondas=(9, .05), franja=k.pop('franja', .48), bico=0), penteado=pent, rosto_=k.pop('rosto', {}), kit=kit, cinto='#4a3228', bota=tenis, biqueira='#ffffff', cano=k.pop('cano', .10), roupa=dict(tronco=tr, manga=tr, calca=cal, punho=k.pop('punho', pele if man is None else mul_h(tr, .8)), punho_liso=1, luva=pele, detalhe='#f6ead2'), arte=dict(tronco=art, manga=man or curta(pele), calca=k.pop('perna', calca)), **k)
    F = dict(fa=lambda: P_('fa', '#c98a5a', '#2c2028', curto, '#f0b830', '#3a5288', camiseta('V'), kit=[bone('#c8303a')]), ruiva=lambda: P_('ruiva', '#f2c8a0', '#b8482a', longo, '#d8403c', '#3f5a94', camiseta('estrela', '#ffd24a'), rosto=dict(cilios=1, sardas=True, labio='#b8504a'), iris='#3f8a5a'), moletom=lambda: P_('moletom', '#8a5636', '#1e161c', M2.cachos, '#3f9070', '#4a4a5c', moleton('GG'), comprida, capuz='#347a5e', tenis='#e85a3a'),
        rosa=lambda: P_('rosa', '#e6b088', '#ea78b4', M2.franja_coques, '#4a74b8', '#2c2a3a', camiseta('listra', '#f6efe2'), comprida, rosto=dict(cilios=1, labio='#c04a6a'), tenis='#ffd24a', iris='#7a4ab0'), senhor=lambda: P_('senhor', '#e8b890', '#c4c4cc', gomalina, '#a8c4e0', '#7a5c44', social('#fff', None, '#8a3a34'), comprida, tenis='#5a3a28'), senhora=lambda: P_('senhora', '#6e442e', '#9a98a4', coque, '#8a5ab4', '#4a3a52', social('#fff'), comprida, rosto=dict(cilios=1, labio='#8a3a44'), tenis='#7a3a4a'),
        lojista=lambda: P_('lojista', '#94603e', '#1e161c', curto, '#f2ece0', '#3a3a4c', social('#fff', '#3f8a5c'), comprida, sem=8), padeira=lambda: P_('padeira', '#f2c8a0', '#dca850', RO.sem_coques, '#d8584a', '#4a5a8a', social('#fff', '#fbf0da'), comprida, kit=[RO.lenco_cabeca('#fff4e4')], rosto=dict(cilios=1, sardas=True, labio='#b8504a')), aluna=lambda: P_('aluna', '#c98a5a', '#241a28', M2.franja_coques, '#f4f2ee', '#2c3a68', camiseta('listra', '#2c3a68'), rosto=dict(cilios=1), tenis='#c8303a'),
        chefe=lambda: P_('chefe', '#d8a078', '#3a2430', longo, '#5a5f78', '#5a5f78', paleto('#2f8a8a'), manga_terno(), rosto=dict(cilios=1, labio='#b03a4a'), perna=calca_terno(), tenis='#241c2a', punho='#f8f5ee', sem=11), cosplay=lambda: P_('cosplay', '#f0c49a', '#7a4a2a', juba, '#f6efe2', '#3f5a94', camiseta('V', '#e8a41c'), kit=[capa('#d83a44', '#8a2030', .92)], sem=6), barba=lambda: P_('barba', '#b87850', '#3a241c', curto, '#7a4a34', '#3a4460', social('#fff'), comprida, kit=[bone('#2f6a72')], tenis='#5a3a28', sem=9))
    ESC = dict(fa=(1, 1, 1, 1), ruiva=(.96, .96, .97, 1), moletom=(1.08, 1.08, 1.05, .97), rosa=(.95, .95, .95, 1), senhor=(1.10, 1.14, .96, 1), senhora=(1.10, 1.10, .91, 1.02), lojista=(1.06, 1.08, 1.03, .98), padeira=(1.12, 1.16, .94, 1), aluna=(.80, .80, .74, 1.10), chefe=(.96, .94, 1.04, .97), cosplay=(.86, .86, .82, 1.08), barba=(1.14, 1.16, 1.07, .96))
    M_ = MAO; feliz, grito = dict(boca='sorriso', olho=1.), dict(boca='grito', olho=1.08, sobry=.3)
    POSE = {0: dict(quadril=(.018, 0, .880), tomba=.03, torce=.06, maoE=(-.215, -.06, .785), maoD=(.225, -.03, .775), peE=(-.10, .01, 0), peD=(.09, -.03, 0), olhar=.18, queixo=-.04, rosto=feliz, dedosE=M_['solta'], dedosD=M_['solta']), 1: dict(quadril=(0, 0, .872), inclina=.05, torce=-.08, maoE=(-.30, -.10, 1.72), maoD=(.27, -.08, 1.76), dedosE=M_['punho'], dedosD=M_['punho'], peE=(-.12, .02, 0), peD=(.12, -.03, 0), queixo=.10, rosto=grito, cotE=(-1, -.3, .1), cotD=(1, -.3, .1)),
        2: dict(quadril=(-.01, 0, .882), maoE=(-.22, -.05, .79), maoD=(.10, -.36, 1.45), dedosE=M_['solta'], dedosD=(.55, .60, .65, .70, .3), palmaD=1.2, cotD=(1, .3, -.6), queixo=.05, olhar=-.04, rosto=dict(boca='o', olho=1.05)), 3: dict(maoE=(-.24, -.15, 1.76), maoD=(.24, -.15, 1.76), dedosE=M_['punho'], dedosD=M_['punho'], cotE=(-1, -.2, .1), cotD=(1, -.2, .1), rosto=grito, queixo=.03), 4: dict(quadril=(0, 0, .862), inclina=.05, torce=.14, maoE=(-.21, -.22, .93), maoD=(.22, .17, .88), peE=(-.07, .24, .045), peD=(.07, -.22, .012), bicoE=.50, bicoD=-.22, virapE=-.1, virapD=.1, rosto=feliz, dedosE=M_['solta'], dedosD=M_['solta']),
        5: dict(quadril=(0, 0, .520), inclina=-.06, maoE=(-.17, -.33, .57), maoD=(.17, -.33, .57), peE=(-.13, -.40, 0), peD=(.13, -.40, 0), palmaE=.3, palmaD=-.3, dedosE=M_['solta'], dedosD=M_['solta'], olhar=.10, rosto=feliz), 6: dict(quadril=(0, 0, .876), inclina=.12, maoE=(-.25, -.31, 1.035), maoD=(.25, -.31, 1.035), punhoE=(-.6, 0), punhoD=(-.6, 0), dedosE=.12, dedosD=.12, rosto=feliz, queixo=-.04, olhar=-.12), 7: dict(tomba=-.04, maoE=(-.32, -.14, 1.66), maoD=(.22, -.05, .785), abreE=1., dedosE=M_['aberta'], dedosD=M_['solta'], cotE=(-1, -.2, -.2), queixo=.03, olhar=-.12, rosto=dict(boca='riso', olho=1.)), 8: dict(quadril=(-.015, 0, .880), torce=-.10, maoE=(-.21, -.29, 1.15), maoD=(.24, -.24, 1.05), palmaE=1.2, palmaD=-1.2, abreE=.7, dedosE=(.1, .12, .16, .2, 0), dedosD=M_['solta'], olhar=-.20, rosto=dict(boca='fala', olho=1.))}
    lin = lambda c: np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4); IM = {}; feito = []
    def im_(n):
        if n not in IM: i = bpy.data.images[n]; a = np.empty(i.size[0]*i.size[1]*4, np.float32); i.pixels.foreach_get(a); IM[n] = a.reshape(i.size[1], i.size[0], 4)[..., :3]
        return IM[n]
    def grava(n, k, t): a = (im_(n)[::-1]*255).round().astype('uint8'); Image.fromarray(a).resize((t, t), Image.LANCZOS).save(f'{DIR}/{k}.png')
    import time
    for q in L_:
        t0 = time.time(); p = F[q](); e = ESC[q]; tr_ = p.tr.o.data.materials[0]; tem = set()
        for o in p.raiz.children_recursive:
            if o.type == 'MESH' and len(o.data.vertices) > 200 and o != p.tr.o: d = o.modifiers.new('dec', 'DECIMATE'); d.ratio = .34 if 'bola' in o.name else .15 if 'mecha' not in o.name else .20; o.modifiers.move(len(o.modifiers)-1, 0)
        for po in VAI[q]:
            p.pose(**{**POSE[po], 'pos': (0, 0, 0), 'giro': 0}); p.cb.scale = (e[3],)*3; p.raiz.scale = e[:3]; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); A = dict(v=[], li=[], ls=[], uv=[], co=[], mi=[]); SL = ['pv_cor', 'pv_traco']; nv = nl = 0; rt = p.tx.image.name; kr = f'{q}_r{po}'; grava(rt, kr, 512); kt = f'{q}_t'
            if kt not in tem: tem.add(kt); grava(next(n for n in tr_.node_tree.nodes if n.type == 'TEX_IMAGE').image.name, kt, 640)
            SL += ['im_'+kr, 'im_'+kt]
            for o in p.raiz.children_recursive:
                if o.type != 'MESH' or o.hide_render or not len(o.data.polygons): continue
                if curta and 'pu' in o.name[len(q):len(q)+2] and p.rp['punho'] == p.pele: continue
                ev = o.evaluated_get(dg); m = ev.to_mesh(); n, l, f = len(m.vertices), len(m.loops), len(m.polygons); X = np.empty(n*3, np.float32); m.vertices.foreach_get('co', X); W = np.array(o.matrix_world); X = X.reshape(-1, 3)@W[:3, :3].T+W[:3, 3]; li = np.empty(l, np.int32); m.loops.foreach_get('vertex_index', li); lt = np.empty(f, np.int32); m.polygons.foreach_get('loop_total', lt); mi = np.empty(f, np.int32); m.polygons.foreach_get('material_index', mi); U = np.zeros(l*2, np.float32); uvl = m.uv_layers.get('uv') or (m.uv_layers[0] if m.uv_layers else None); uvl and uvl.data.foreach_get('uv', U); U = U.reshape(-1, 2); fl_ = np.repeat(mi, lt); C = np.zeros((l, 3), np.float32); dst = np.zeros(f, np.int32)
                for i, ma in enumerate(ev.data.materials if len(ev.data.materials) else o.data.materials):
                    if ma is None: continue
                    N = ma.node_tree.nodes; tx = next((x for x in N if x.type == 'TEX_IMAGE' and x.image), None); w = fl_ == i
                    if any(x.type in ('BSDF_TRANSPARENT',) for x in N): k = 1; rg = next((x for x in N if x.type == 'EMISSION'), None); C[w] = tuple(rg.inputs[0].default_value)[:3] if rg and not rg.inputs[0].links else srgb('#33223c')[:3]
                    elif tx and tx.image.name == rt: k = 2
                    elif ma.name == tr_.name: k = 3
                    elif tx: a = im_(tx.image.name); H_, W_ = a.shape[:2]; k = 0; C[w] = lin(a[np.clip((U[w, 1]*H_).astype(int), 0, H_-1), np.clip((U[w, 0]*W_).astype(int), 0, W_-1)])
                    else: k = 0; rg = next((x for x in N if x.type == 'RGB' and x.label != 'ambiente'), None); C[w] = tuple(rg.outputs[0].default_value)[:3] if rg else (.5, .5, .5)
                    dst[mi == i] = k
                A['v'].append(X); A['li'].append(li+nv); A['ls'].append(lt); A['uv'].append(U); A['co'].append(C); A['mi'].append(dst); nv += n; nl += l; ev.to_mesh_clear()
            def solta(cx, cor, k=0): # caixinha extra (celular, cartaz)
                nonlocal nv; (a, b), F6 = cx, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]; A['v'].append(np.array([(x, y, z) for z in (a[2], b[2]) for y in (a[1], b[1]) for x in (a[0], b[0])], np.float32)); A['li'].append(np.array(F6, np.int32).ravel()+nv); A['ls'].append(np.full(6, 4, np.int32)); A['uv'].append(np.zeros((24, 2), np.float32)); A['co'].append(np.tile(np.array(srgb(cor)[:3], np.float32), (24, 1))); A['mi'].append(np.full(6, k, np.int32)); nv += 8
            kx, ky, kz = e[:3]
            if po == 2: x, y, z = .085*kx, -.415*ky, 1.52*kz; solta(((x-.042, y-.008, z-.085), (x+.042, y+.004, z+.085)), '#17141f'); solta(((x-.036, y+.004, z-.078), (x+.036, y+.007, z+.078)), '#9ad8ff')
            if po == 3:
                y, z = -.19*ky, 1.74*kz; solta(((-.46, y-.010, z), (.46, y+.006, z+.52)), '#fff6e4'); SL.append('im_cartaz_'+q); A['v'].append(np.array([(-.44, y-.014, z+.02), (.44, y-.014, z+.02), (.44, y-.014, z+.50), (-.44, y-.014, z+.50)], np.float32)); A['li'].append(np.arange(4, dtype=np.int32)+nv); A['ls'].append(np.array([4], np.int32)); A['uv'].append(np.array([(0, 0), (1, 0), (1, 1), (0, 1)], np.float32)); A['co'].append(np.ones((4, 3), np.float32)); A['mi'].append(np.array([4], np.int32)); nv += 4
                fu, tx_, co_ = dict(fa=('#ffd23a', ('VALENTE', 'Nº 1!'), '#c8262e'), rosa=('#ffb0c8', ('CASA', 'COMIGO?'), '#8a2a6a'), cosplay=('#9ad8f0', ('ME LEVA', 'JUNTO!'), '#20407a'))[q]; im = Image.new('RGB', (880, 480), fu); d = ImageDraw.Draw(im); d.rectangle((14, 14, 866, 466), outline=co_, width=14)
                for n_, t_ in enumerate(tx_): ft = fonte_(200); w_ = d.textlength(t_, font=ft); ft = fonte_(int(200*min(1, 780/w_))); d.text((440, 145+n_*195), t_, font=ft, fill=co_, anchor='mm')
                im.save(f'{DIR}/cartaz_{q}.png')
            v, li, lt = np.concatenate(A['v']), np.concatenate(A['li']), np.concatenate(A['ls']); n = f'pv_{q}_{po}'; m = bpy.data.meshes.new(n); m.vertices.add(len(v)); m.vertices.foreach_set('co', v.astype(np.float32).ravel()); m.loops.add(len(li)); m.loops.foreach_set('vertex_index', li); m.polygons.add(len(lt)); m.polygons.foreach_set('loop_start', np.r_[0, np.cumsum(lt)[:-1]].astype(np.int32)); m.polygons.foreach_set('loop_total', lt); [m.materials.append(bpy.data.materials.get(k) or bpy.data.materials.new(k)) for k in SL]; m.polygons.foreach_set('material_index', np.concatenate(A['mi'])); m.uv_layers.new(name='uv').data.foreach_set('uv', np.concatenate(A['uv']).ravel()); c = np.concatenate(A['co']); at = m.attributes.new('cor', 'BYTE_COLOR', 'CORNER'); at.data.foreach_set('color', np.c_[c, np.ones(len(c))].astype(np.float32).ravel()); m.polygons.foreach_set('use_smooth', np.ones(len(lt), bool)); m.update(); m.validate(); feito.append(m)
        print(q, len(VAI[q]), 'poses', len(v), 'vértices', round(time.time()-t0, 1), 's', flush=True); bpy.data.libraries.write(f'{DIR}/{q}.blend', set(feito[-len(VAI[q]):]), fake_user=True, compress=True)
if __name__ == '__main__':
    if sys.argv[1] == 'assa': limpar(); fabrica([QUEM[int(i)] for i in sys.argv[2].split(',')])
    else:
        import doca9 as d9, floresta as fl, cenarios as ce; limpar(); fl.NEVOA.clear(); o = d9.camera(int(sys.argv[4]) if len(sys.argv) > 4 else 1400, 24); ce.sc = sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.45, .38, .62, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8; sel = sys.argv[3].split(','); carrega(sel); d9.nevoa('#d88a98', '#d88a98', 500, 900); r = sc.render; r.resolution_x = int(sys.argv[4]) if len(sys.argv) > 4 else 1400; nl = 2; por = math.ceil(len(sel)/nl); r.resolution_y = int(r.resolution_x*.66)
        ce.malha('chao', [(-20, -20, 0), (20, -20, 0), (20, 20, 0), (-20, 20, 0)], [(0, 1, 2, 3)], ce.liso('chao_', '#7a6a80'))
        for i, q in enumerate(sel):
            P = VAI[q]; a = bpy.data.objects.new('x', _M[f'pv_{q}_{P[(i*2+1) % len(P)]}']); sc.collection.objects.link(a); a.location = ((i % por-(por-1)/2)*.86, (i//por)*1.5, (i//por)*.62); a.rotation_euler = (0, 0, .25*math.sin(i*2))
        l = bpy.data.lights.new('s', 'SUN'); l.color = srgb('#ffc890')[:3]; l.energy = 4.2; l.angle = .02; b = bpy.data.objects.new('s', l); b.rotation_euler = (math.radians(52), 0, math.radians(-38)); sc.collection.objects.link(b); d9.mira(o, (0, -7.4, 1.7), (0, 0, 1.34), 74); r.filepath = sys.argv[2]; bpy.ops.render.render(write_still=True)
