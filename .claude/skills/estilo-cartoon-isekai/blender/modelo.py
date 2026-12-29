"""MODELO DO PERSONAGEM medido na referência (altura 1,75 m = 1980 px): desenho 2D com espessura.
Cabeça raio .181 encostada no tronco · tronco .31 x .47 quase retângulo · braço .095 de largura · perna .125 a .08.
Pele em DOIS tons com corte reto, sem luz 3D. Cabelo = mancha única de borda ondulada. Traço roxo-acinzentado fino."""
from base import *
from PIL import Image, ImageDraw, ImageFilter
R = .181; TRACO = '#33223c'
hx = lambda c: np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float)
def pil_img(nome, im):
    im = im.convert('RGBA'); b = bpy.data.images.new(nome, *im.size, alpha=True); b.pixels.foreach_set((np.flipud(np.asarray(im)).astype(np.float32)/255).ravel()); b.pack(); return b
LZ = {}
def chapado(nome, cor, img=None, sombra=None, corte=.42, macio=.012, luz=(-.72, -.62, .30)):
    """dois tons e nada mais: cor * (1 ou sombra), decidido pela direção da face. Sem brilho, sem luz da cena."""
    s = No(nome)
    if img: base = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=img, extension='EXTEND').outputs[0]
    else: base = s.n('ShaderNodeRGB'); base.outputs[0].default_value = srgb(cor); base = base.outputs[0]
    c = base
    if sombra:
        d = s.n('ShaderNodeCombineXYZ', dict(zip('XYZ', V(luz).normalized()))); l = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeNewGeometry').outputs['Normal'], 1: d.outputs[0]}, operation='DOT_PRODUCT').outputs['Value']
        m = s.n('ShaderNodeMapRange', {0: l, 1: corte-macio, 2: corte+macio}, interpolation_type='SMOOTHSTEP').outputs[0]; c = s.mistura(m, s.mistura(1., base, srgb(sombra), 'MULTIPLY'), base)
    t = s.n('ShaderNodeRGB', label='ambiente'); t.outputs[0].default_value = (1, 1, 1, 1); c = s.mistura(1., c, t.outputs[0], 'MULTIPLY'); LZ[nome] = t.outputs[0]
    return s.fim(s.n('ShaderNodeEmission', {0: c}).outputs[0])
class Peca(Tabua):
    """Tabua com UV de desenho: a frente ocupa a metade esquerda da imagem, as costas a direita"""
    def __init__(s, nome, mat, mt, seg=26, lados=40, quina=2.7, esp=.0068, pai=None):
        super().__init__(nome, mat, mt, seg, lados, quina, esp, pai); n = len(s.o.data.vertices); uv = [((x*.5+.5)*.5 if y > 0 else 1-(x*.5+.5)*.5, i/seg) for i in range(seg+1) for x, y in zip(s.cx, s.cy)]+[(.25, 0), (.25, 1)]
        idx = np.empty(len(s.o.data.loops), int); s.o.data.loops.foreach_get('vertex_index', idx); s.o.data.uv_layers['uv'].data.foreach_set('uv', np.array(uv, dtype=np.float32)[idx].ravel())
def folha(cor, w=1024, h=1024, f=None):
    """papel da peça: cor 100% lisa (mancha de aerógrafo tira a cara de desenho) e as linhas de dentro por cima"""
    im = Image.new('RGB', (w, h), tuple(hx(cor).astype(int))); f and f(ImageDraw.Draw(im), w, h); return im
def linha(d, P, cor, w):
    """traço de pincel: afina nas pontas"""
    P = [V((*p, 0)) for p in P]; N = max(40, int(sum((b-a).length for a, b in zip(P, P[1:]))/max(1, w*.22))); c = spline(P, N) if len(P) > 2 else [P[0].lerp(P[1], i/N) for i in range(N+1)]
    for i, p in enumerate(c): r = w*.5*(.25+.75*math.sin(math.pi*i/N)); d.ellipse((p.x-r, p.y-r, p.x+r, p.y+r), fill=cor)
def rosto(pele, cab, olho=1., px=0., py=0., sobr=0., sobry=0., boca='sorriso', modo='', iris='#4a2c1c', suor=False, sombra_franja=True):
    """coordenadas em raios da cabeça: X(-1..1), Z(-1..1). Proporções lidas na referência."""
    W = 1600; X = lambda x: W/2+x*W/2; Z = lambda z: W/2-z*W/2; k = W/2; T = '#2b1512'; esc = tuple((hx(pele)*(.80, .70, .62)).astype(int)); im = Image.new('RGB', (W, W), pele)
    g = Image.new('L', (W, W), 0); ImageDraw.Draw(g).ellipse((X(-.80), Z(.98), X(.80), Z(-.79)), fill=255); g = g.filter(ImageFilter.GaussianBlur(30)); im = Image.composite(im, Image.new('RGB', (W, W), tuple((hx(pele)*(.90, .84, .82)).astype(int))), g)
    if sombra_franja: q = Image.new('L', (W, W), 0); ImageDraw.Draw(q).rectangle((0, 0, W, Z(.30)), fill=95); im = Image.composite(Image.new('RGB', (W, W), tuple((hx(pele)*(.80, .55, .55)).astype(int))), im, q.filter(ImageFilter.GaussianBlur(34)))
    d = ImageDraw.Draw(im); ey = -.055
    for s in (-1, 1):
        ex = s*.165; arco = lambda x, z, l, h, w, c=T: linha(d, [(X(x-l), Z(z)), (X(x-l*.55), Z(z+h*.8)), (X(x), Z(z+h)), (X(x+l*.55), Z(z+h*.8)), (X(x+l), Z(z))], c, w*k)
        if modo == 'feliz': arco(ex, ey-.02, .105, .065, .036)
        elif modo == 'x': linha(d, [(X(ex-.08), Z(ey+.08)), (X(ex+.08), Z(ey-.08))], T, .04*k); linha(d, [(X(ex+.08), Z(ey+.08)), (X(ex-.08), Z(ey-.08))], T, .04*k)
        elif olho < .2: arco(ex, ey-.03, .105, -.045, .034)
        else:
            rx, rz = .118, .132*min(1.2, max(.45, olho)); d.ellipse((X(ex-rx), Z(ey+rz), X(ex+rx), Z(ey-rz)), fill='#f7e6cf'); m = Image.new('L', (W, W), 0); ImageDraw.Draw(m).ellipse((X(ex-rx), Z(ey+rz), X(ex+rx), Z(ey-rz)), fill=255); o = Image.new('RGB', (W, W), '#f7e6cf'); q = ImageDraw.Draw(o); ix, iz, r = ex+px*.045-s*.012, ey+py*.045-.008, .078 if olho <= 1.1 else .06
            q.ellipse((X(ix-r), Z(iz+r*1.08), X(ix+r), Z(iz-r*1.08)), fill='#22110e'); q.pieslice((X(ix-r*.82), Z(iz+r*.86), X(ix+r*.82), Z(iz-r*.90)), 0, 180, fill=iris); q.ellipse((X(ix-r*.42), Z(iz+r*.42), X(ix+r*.42), Z(iz-r*.42)), fill='#160a0a'); q.ellipse((X(ix+.012), Z(iz+.056), X(ix+.046), Z(iz+.020)), fill='white'); q.ellipse((X(ix-.040), Z(iz-.022), X(ix-.020), Z(iz-.044)), fill='#e9d9cc'); im.paste(o, (0, 0), m); d = ImageDraw.Draw(im)
            top = ey+rz if olho >= .75 else ey+rz*.62
            if olho < .75: d.rectangle((X(ex-rx-.01), Z(ey+rz+.02), X(ex+rx+.01), Z(top)), fill=pele); linha(d, [(X(ex-rx-.02), Z(top)), (X(ex+rx+.02), Z(top))], T, .042*k)
            else: P = [(ex+math.cos(a)*(rx+.012), ey+math.sin(a)*(rz+.012)) for a in np.linspace(2.95, .19, 9)]; linha(d, [(X(a), Z(b)) for a, b in P], T, .042*k); linha(d, [(X(ex+s*rx*.94), Z(ey+.045)), (X(ex+s*(rx+.040)), Z(ey+.062))], T, .030*k)
        # sobrancelha: bloco grosso de ponta arredondada
        bz = .225+.075*sobry+max(0, olho-1)*.10; A = (X(ex-s*.085), Z(bz-.075*sobr)); B = (X(ex-s*.01), Z(bz+.035)); C = (X(ex+s*.150), Z(bz+.045*sobr-.012))
        c = spline([V((*p, 0)) for p in (A, B, C)], 30)
        for i, p in enumerate(c): r = k*(.044-.016*(i/30)**2); d.ellipse((p.x-r, p.y-r, p.x+r, p.y+r), fill=cab)
    linha(d, [(X(.0), Z(-.125)), (X(.036), Z(-.165)), (X(.030), Z(-.215)), (X(-.012), Z(-.228))], esc, .034*k); mz = -.40
    if boca == 'traco': linha(d, [(X(-.07), Z(mz)), (X(.07), Z(mz))], T, .032*k)
    elif boca in ('sorriso', 'triste'): s = 1 if boca == 'sorriso' else -1; linha(d, [(X(-.125), Z(mz+.03*s)), (X(-.06), Z(mz-.018*s)), (X(.05), Z(mz-.020*s)), (X(.125), Z(mz+.03*s))], T, .034*k)
    else:
        w, a, b = {'o': (.045, .05, .055), 'fala': (.115, .035, .085), 'grito': (.13, .11, .16), 'riso': (.15, .035, .13), 'dentes': (.13, .055, .06)}[boca]; pt = []
        for t in np.linspace(0, 2*math.pi, 60): x = math.cos(t)*w; z = math.sin(t); pt.append((X(x), Z(mz+(z*a if z > 0 else z*b))))
        m = Image.new('L', (W, W), 0); ImageDraw.Draw(m).polygon(pt, fill=255); o = Image.new('RGB', (W, W), '#fbf1dc' if boca == 'dentes' else '#4a151a'); q = ImageDraw.Draw(o)
        if boca == 'dentes': q.line((X(-w), Z(mz), X(w), Z(mz)), T, 7); [q.line((X(x), Z(mz+.1), X(x), Z(mz-.1)), '#8d7468', 5) for x in (-.07, 0, .07)]
        elif boca != 'o': q.rectangle((X(-w), Z(mz+a), X(w), Z(mz+a-.055)), fill='#fbf1dc'); q.ellipse((X(-w*.7), Z(mz-b*.45), X(w*.7), Z(mz-b*1.8)), fill='#cf5b53')
        im.paste(o, (0, 0), m); d = ImageDraw.Draw(im); d.line(pt+[pt[1]], T, int(.026*k), joint='curve')
    return im
def casco_cabelo(ondas=(10, .21), alto=(.06, .10), franja=.36, bico=.05, semente=2, atras=-.72):
    """mancha única: esfera com lóbulos na borda, recortada pela linha da testa. Cor chapada, então só a silhueta aparece."""
    g = np.random.default_rng(semente); D = []; n = 62
    for i in range(n): z = 1-1.75*(i+.5)/n; r = math.sqrt(max(0, 1-z*z)); a = i*2.39996+g.normal(0, .12); D.append((V((r*math.cos(a), r*math.sin(a), z)), g.uniform(.85, 1.15)))
    A, B = 120, 180; pt = {}; vs, fs = [], []
    def borda(d):
        x = d.x; fr = franja+.05*math.cos(x*4.2+.5)+.022*math.sin(x*13)-bico*math.exp(-((x-.10)/.045)**2)*1.6; lado = suave((abs(x)-.80)/.16); fr = mix(fr, -.12, lado); t = suave(d.y*2.2+.12); return mix(fr, atras+.10*abs(x)**2, t)
    for i in range(A+1):
        for j in range(B):
            a = math.pi*i/A; b = 2*math.pi*j/B; d = V((math.sin(a)*math.sin(b), -math.sin(a)*math.cos(b), math.cos(a))); f = borda(d); lob = max((max(0, 1-(d.angle(q)/(.31*w))**2)**.5*w for q, w in D), default=0); e = suave((d.z-f)/.22+.15)
            if d.z < f: d2 = V((d.x, d.y, f)); d2 = V((d.x, d.y, 0)).normalized()*math.sqrt(max(0, 1-f*f))+V((0, 0, f)) if d.z > f-.16 else d
            else: d2 = d
            vs.append(d2*R*(1.02+(ondas[1]*lob)*e)+V((0, 0, alto[0]*R*max(0, d.z)**2+0))); pt[i, j] = d.z >= f-.035
    for i in range(A):
        for j in range(B):
            q = [(i, j), (i+1, j), (i+1, (j+1) % B), (i, (j+1) % B)]
            if all(pt[x] for x in q): fs.append(tuple(a*B+b for a, b in q))
    return vs, fs
PADRAO = dict(quadril=(0, 0, .885), inclina=0., tomba=0., torce=0., giro=0., pos=(0, 0, 0), maoE=(-.25, -.02, .82), maoD=(.25, -.02, .82), peE=(-.078, 0, 0), peD=(.078, 0, 0), bicoE=0., bicoD=0., virapE=-.30, virapD=.30, dedosE=.25, dedosD=.25, palmaE=0., palmaD=0., punhoE=(0, 0), punhoD=(0, 0), abreE=0., abreD=0., cotE=(-1, .4, -.1), cotD=(1, .4, -.1), olhar=0., queixo=0., cabeca=0., rosto={}, pano=(0, 0, 0), aponta='')
class Personagem:
    """JUNTAS QUE GIRAM (tamanho dos ossos nunca muda): pescoço (queixo, cabeca, olhar), ombro e cotovelo (mao + cot), punho (punho, palma), quadril e joelho (pe), tornozelo (bico, virap), cintura (torce, tomba, inclina)."""
    fo = {}   # corpo próprio de cada um: raios de tronco (tr), braço (br), perna (pn), cós (cos), ombro
    desenha_rosto = staticmethod(rosto)   # modelo2.py troca só este desenho
    def __init__(s, nome, pele='#dfb482', sombra='#d1c8c3', cabelo='#140e20', iris='#4a2c1c', risco='#5b5468', tronco=None, saia=None, cinto='#4a2f2a', cab={}, extra=None, roupa={}, calcao='#7d5226'):
        """roupa: dict(tronco, manga, calca, pe) com cores. Roupa é a MESMA tábua pintada, sem malha solta."""
        s.coxa = [V((0, 0, -1))]*2; s.anca = [V((0, 0, 0))]*2; s.nome, s.pele, s.cab, s.iris, s.cache = nome, pele, cabelo, iris, {}; col = bpy.context.scene.collection; vazio = lambda n, p=None: (lambda o: (col.objects.link(o), setattr(o, 'parent', p), o)[2])(bpy.data.objects.new(nome+n, None)); E = s.raiz = vazio(''); mt = s.mt = bpy.data.materials.get('traco') or tinta(cor=TRACO); ln = tuple((hx(pele)*(.66, .56, .52)).astype(int))
        def tor(d, w, h):
            X = lambda x: (x*.5+.5)*w*.5; Y = lambda y: (1-y)*h; f = lambda P, e=9: linha(d, [(X(a), Y(b)) for a, b in P], ln, e)
            es = tuple((hx(pele)*(.83, .79, .77)).astype(int)); d.polygon([(X(-.44), Y(1)), (X(-.40), Y(.965)), (X(-.24), Y(.930)), (X(-.13), Y(.918)), (X(-.10), Y(.845)), (X(0), Y(.815)), (X(.10), Y(.845)), (X(.13), Y(.918)), (X(.30), Y(.935)), (X(.52), Y(.975)), (X(.54), Y(1))], fill=es)
            f([(-.62, .875), (-.34, .850), (-.13, .815)]); f([(.62, .875), (.34, .850), (.13, .815)]); f([(-.70, .60), (-.48, .575), (-.24, .585)], 6); f([(.70, .60), (.48, .575), (.24, .585)], 6); f([(.02, .17), (.0, .13), (-.05, .125)], 7); B = lambda x: w*.5+(.5-x*.5)*w*.5
            for l in (-1, 1): linha(d, [(B(l*.45), Y(.72)), (B(l*.30), Y(.52)), (B(l*.28), Y(.40))], ln, 8)
            linha(d, [(B(0), Y(.66)), (B(.02), Y(.3))], ln, 5); tronco and tronco(d, w, h, X, Y)
        def pern(d, w, h): X = lambda x: (x*.5+.5)*w*.5; linha(d, [(X(-.42), h*.525), (X(-.05), h*.505), (X(.40), h*.53)], ln, 8)
        mp = s.mp = chapado(nome+'pele', pele, pil_img(nome+'pele', folha(pele, 256, 256)), sombra); mtr = chapado(nome+'tr', pele, pil_img(nome+'tr', folha(pele, f=tor)), sombra, macio=.05); mpn = chapado(nome+'pn', pele, pil_img(nome+'pn', folha(pele, 512, 1024, pern)), sombra)
        def pano(k, c, f=None): return chapado(nome+k, c, pil_img(nome+k, folha(c, f=f)), '#b8b4d0', macio=.03)
        def camisa(d, w, h):
            es = tuple((hx(roupa['tronco'])*.62).astype(int)); X = lambda x: (x*.5+.5)*w*.5
            for a, b, c0, e in ((-.8, .20, -.35, .12), (.75, .26, .30, .15), (-.7, .62, -.45, .50), (.72, .60, .5, .47)): linha(d, [(X(a), (1-b)*h), (X((a+c0)/2), (1-(b+e)/2-.015)*h), (X(c0), (1-e)*h)], es, 9)
            for q in (0, .5): d.rectangle((q*w, h*.955, (q+.5)*w, h*.965), fill=es)
            tronco and tronco(d, w, h, X, lambda y: (1-y)*h)
        def calca(d, w, h):
            es = tuple((hx(roupa['calca'])*.6).astype(int)); X = lambda x: (x*.5+.5)*w*.5
            for a, b, c0, e in ((-.7, .50, .1, .52), (.6, .46, 0, .485), (-.6, .90, .2, .92), (.7, .86, .1, .885)): linha(d, [(X(a), b*h), (X((a+c0)/2), ((b+e)/2+.008)*h), (X(c0), e*h)], es, 9)
        mbr = pano('manga', roupa['manga']) if 'manga' in roupa else mp; s.mpe = pano('sap', roupa['pe']) if 'pe' in roupa else mp; s.calcado = 'pe' in roupa
        if 'tronco' in roupa: mtr = pano('cam', roupa['tronco'], camisa)
        if 'calca' in roupa: mpn = pano('cal', roupa['calca'], calca)
        s.tr = Peca(nome+'tr', mtr, mt, 34, 56, 3.2, pai=E); s.pesc = Peca(nome+'pc', chapado(nome+'pc', '#%02x%02x%02x' % tuple((hx(pele)*(.83, .79, .77)).astype(int))), mt, 6, 24, 2.2, pai=E); s.br = [Peca(nome+'br%d' % i, mbr, mt, 52, pai=E) for i in (0, 1)]; s.pn = [Peca(nome+'pn%d' % i, mpn, mt, 52, quina=2.9, pai=E) for i in (0, 1)]
        s.maos = [(vazio('mao%d' % i, E), [Peca(nome+'d%d%d' % (i, k), mp, mt, 24, 16, 2.5, .0032) for k in range(5)], Peca(nome+'pal%d' % i, mp, mt, 12, 24, 3, .003)) for i in (0, 1)]
        for M, D, P in s.maos:
            M.rotation_mode = 'QUATERNION'
            for o in D+[P]: o.o.parent = M
            P.mover([(0, 0, -.022), (0, 0, .02), (0, 0, .066)], [(.029, .020), (.037, .019), (.040, .016)], ponta=.7)
        s.pes = [s._pe(vazio('pe%d' % i, E), i) for i in (0, 1)]
        C = s.cb = vazio('cb', E); A, B = 64, 96; vs, uv = [], []
        for i in range(A+1):
            for j in range(B): a, b = math.pi*i/A, 2*math.pi*j/B; p = V((math.sin(a)*math.sin(b), -math.sin(a)*math.cos(b), math.cos(a))); vs.append(p*R); uv.append((.5+p.x*.5/1.16, .5+(p.z*.5+.012)/1.16))
        s.im0 = pil_img(nome+'rosto', rosto(pele, cabelo, iris=iris)); mr = chapado(nome+'rosto', pele, s.im0); s.tx = [n for n in mr.node_tree.nodes if n.type == 'TEX_IMAGE'][0]
        fb = [(i*B+j, (i+1)*B+j, (i+1)*B+(j+1) % B, i*B+(j+1) % B) for i in range(A) for j in range(B)]; o = malha(nome+'bola', vs, fb, mr, uv, pai=C); o.data.materials.append(mp)
        for f in o.data.polygons:
            if f.center.y > .02: f.material_index = 1
        tracar(o, mt, .0068)
        for l in (-1, 1):
            o = Peca(nome+'or', mp, mt, 10, 20, 2.1, .0034, C); o.mover([(l*R*.97, .012, -R*.34), (l*R*1.06, .016, -R*.10), (l*R*.99, .018, R*.14)], [(.020, .020), (.030, .028), (.020, .020)], (0, -1, 0), .5)
        mh = s.mh = chapado(nome+'cab', cabelo); v, f = casco_cabelo(**cab); o = malha(nome+'cabelo', v, f, mh, pai=C); tracar(o, mh, .0025); s.cabelo = o
        for l in (-1, 1): # cacho da costeleta, por cima da testa
            o = esferas([(V((l*.80, -.60, .19))*R*1.01, R*.175), (V((l*.94, -.36, .10))*R, R*.17), (V((l*.99, -.16, -.10))*R, R*.10)], .006, 2, nome+'cacho', mh); o.parent = C
        q = No(nome+'risco'); mm = q.fim(q.n('ShaderNodeEmission', {0: srgb(risco)}).outputs[0]); bpy.context.view_layer.update(); q2 = No(nome+'fio'); mf = q2.fim(q2.n('ShaderNodeEmission', {0: srgb('#%02x%02x%02x' % tuple(int(mix(a, b, .30)) for a, b in zip(hx(cabelo), hx(risco))))}).outputs[0])
        def fio(n, m, A, lar): # traço curvo pousado no cabelo; A = [(lado, altura)] em graus
            P = []
            for az, el in spline([V((x, y, 0)) for x, y in A], 16) and [(p.x, p.y) for p in spline([V((x, y, 0)) for x, y in A], 16)]:
                az, el = math.radians(az), math.radians(el); dr = V((math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el))); ok, h, _, _ = s.cabelo.ray_cast(dr*.6, -dr); P.append((h if ok else dr*R*1.1)+dr*.0050)
            t = Peca(nome+'fio%d' % n, m, None, 24, 8, 2, pai=C); t.mover(P, [(.0008, .0008), (lar, .0028), (lar, .0028), (.0008, .0008)], (0, -1, .7))
        fio(0, mm, [(-46, 44), (-36, 57), (-14, 64)], .0062); fio(1, mm, [(-52, 40), (-50, 43), (-47, 46)], .004)
        for k, A in enumerate(([(8, 66), (22, 58), (30, 46)], [(34, 60), (48, 50), (54, 38)], [(-70, 52), (-78, 40), (-80, 28)], [(68, 46), (78, 34), (80, 24)], [(120, 40), (128, 24), (126, 8)], [(160, 44), (168, 24), (164, 4)], [(-160, 40), (-168, 20), (-164, 0)], [(-122, 44), (-130, 26), (-128, 8)])): fio(k+2, mf, A, .0036)
        s.saia = saia and saia(s, E, mt); s.cinto = Peca(nome+'cinto', chapado(nome+'cinto', cinto, pil_img(nome+'cinto', s._corda(cinto)), '#a58fae'), mt, 48, 14, 3, .003, E) if saia else None; s.calcao = [Peca(nome+'cc%d' % i, chapado(nome+'cc%d' % i, calcao, None, '#b8b4d0'), mt, 14, 32, 3, .0045, E) for i in range(3)] if saia else None; s.extra = extra and extra(s, C, E, mt)
    def _corda(s, c):
        def f(d, w, h):
            for y in range(-40, h, 40): d.line((0, y, w, y+60), tuple((hx(c)*.6).astype(int)), 9); d.line((0, y+12, w, y+72), tuple((hx(c)*1.35).clip(0, 255).astype(int)), 5)
        return folha(c, 256, 1024, f)
    def _pe(s, M, i):
        l = -1 if i == 0 else 1; p = Peca(s.nome+'pp%d' % i, s.mpe, s.mt, 16, 24, 2.6, .0034, M); p.mover([(0, .045, .030), (0, .0, .040), (0, -.055, .028), (0, -.105, .017)], [(.031, .028), (.038, .040), (.043, .027), (.043, .015)], (0, 0, 1), .75)
        if s.calcado:
            p.mover([(0, .050, .040), (0, .0, .048), (0, -.07, .036), (0, -.140, .026)], [(.038, .038), (.044, .046), (.050, .034), (.046, .024)], (0, 0, 1), .7); so = Peca(s.nome+'sola%d' % i, chapado(s.nome+'sola%d' % i, '#efe6dc', None, '#b8b4d0'), s.mt, 16, 24, 2.8, .0034, M); so.mover([(0, .055, .009), (0, 0, .009), (0, -.07, .009), (0, -.150, .009)], [(.040, .010), (.046, .010), (.053, .010), (.047, .010)], (0, 0, 1), .7); return M
        for k in range(5): x = l*(-.034+.0172*k); r = .0130-.0014*k; Peca(s.nome+'t%d%d' % (i, k), s.mp, s.mt, 8, 12, 2.3, .0022, M).mover([(x, -.088+.004*k, .015), (x*1.06, -.124+.010*k, .016), (x*1.06, -.140+.013*k, .013)], [(r, r)]*3, (0, 0, 1), .65)
        return M
    def pose(s, **q):
        p = {**PADRAO, **q}; s.raiz.location = p['pos']; s.raiz.rotation_euler = (0, 0, p['giro']); h = V(p['quadril']); Q = Matrix.Rotation(p['torce'], 3, 'Z')@Matrix.Rotation(p['tomba'], 3, 'Y')@Matrix.Rotation(p['inclina'], 3, 'X'); L = s.L = lambda x, y, z: h+Q@V((x, y, z)); fr = Q@V((0, -1, 0)); s.Q = Q
        s.tr.mover([L(0, 0, z) for z in (-.03, .05, .13, .21, .29, .37, .425, .455, .478)], s.fo.get('tr') or [(.150, .084), (.150, .084), (.152, .085), (.155, .086), (.160, .085), (.164, .081), (.156, .073), (.118, .060), (.068, .046)], fr, .8); s.pesc.mover([L(0, 0, .44), L(0, -.004, .49), L(0, -.008, .54)], [(.054, .046)]*3, fr)
        for i, c in enumerate('ED'):
            l = -1 if i == 0 else 1; om = L(l*s.fo.get('ombro', .142), -.006, .398); j, mao = junta(om, V(p['mao'+c]), .276, .258, Q@V(p['cot'+c])); o0 = om+(om-j).normalized()*.040; s.br[i].mover(dobra(o0, j, mao, .070), s.fo.get('br') or [(.054, .050), (.057, .050), (.056, .049), (.055, .048), (.054, .047), (.051, .045), (.042, .038), (.031, .026)], fr, .25, eixo=p.get('eixo'+c))
            M, D, _ = s.maos[i]; d = (mao-j).normalized(); ex = p.get('eixo'+c); lado = d.cross(fr) if ex is None else ex-d*ex.dot(d); lado = lado.normalized() if lado.length > .05 else V((1, 0, 0)); B = Matrix((lado, -lado.cross(d), d)).transposed(); M.location = mao; M.rotation_quaternion = (B@Matrix.Rotation(p['palma'+c], 3, 'Z')@Matrix.Rotation(p['punho'+c][0], 3, 'X')@Matrix.Rotation(p['punho'+c][1], 3, 'Y')).to_quaternion() if p.get('base'+c) is None else p['base'+c].to_quaternion(); f = p['dedos'+c]
            F = f if hasattr(f, '__len__') else (f,)*5; ab = p['abre'+c]
            for k, t in enumerate(D): # 0 indicador, 1 médio, 2 anelar, 3 mínimo, 4 polegar; 0 = esticado, 1 = fechado
                w = 0. if c in p['aponta'] and k == 0 else F[k]
                if k == 4: # polegar: sai do lado da palma e cruza por cima dela
                    d1 = V((-l*mix(.90, .25, w), -mix(.10, .85, w), mix(.62, .50, w))).normalized(); d2 = V((l*mix(-.55, .85, w), -mix(.05, .55, w), mix(.90, .35, w))).normalized(); d3 = V((l*mix(-.35, 1., w), -mix(0, .10, w), mix(1., .15, w))).normalized(); q = V((-l*.024, -.002, .008)); P = [q, q+d1*.030, q+d1*.030+d2*.026, q+d1*.030+d2*.026+d3*.021]; r = .0122
                else: # três falanges, cada junta gira mais que a anterior
                    q = V((-l*(.0300-.0198*k), 0, .054)); e = (.96, 1.08, 1., .82)[k]; g = -l*(1.5-k)*(ab*.16+.03)*(1-min(1, max(0, w))); P = [q]; an = 0
                    for gi, cp in zip((1.35, 1.65, .95), (.034, .027, .021)): an += w*gi; q = q+V((math.sin(g)*math.cos(an), -math.sin(an), math.cos(g)*math.cos(an)))*cp*e; P.append(q)
                    r = (.0113, .0116, .0112, .0102)[k]
                t.mover(P, [(r, r), (r, r), (r*.97, r*.97), (r*.86, r*.86)], (0, -1, .01), .65)
            f = V(p['pe'+c]); e = p['bico'+c]; vr = p['virap'+c]; Rp = Matrix.Rotation(vr, 3, 'Z')@Matrix.Rotation(e, 3, 'X'); tz = f+Rp@V((0, .012, .075)); qd = h+Matrix.Rotation(p['torce']*.4, 3, 'Z')@V((l*.070, 0, -.055)); j, tz = junta(qd, tz, .39, .40, V((l*.10, -1, .1))); s.coxa[i] = (j-qd)/.39; s.anca[i] = qd
            s.pn[i].mover(dobra(qd+V((0, 0, .035)), j, tz, .10), s.fo.get('pn') or [(.069, .066), (.067, .064), (.062, .060), (.057, .056), (.055, .055), (.050, .050), (.044, .044), (.039, .040)], (l*.06, -1, 0), .85, eixo=p.get('eixoP'+c)); s.pes[i].location = tz-Rp@V((0, .012, .075)); s.pes[i].rotation_euler = (e, 0, vr)
        if s.cinto: s.cinto.mover([L(.153*math.sin(a), -.089*math.cos(a), .012) for a in np.linspace(0, 2*math.pi, 25)], [(.010, .021)]*2, (0, 0, 1), 1); s.saia(p); s.calcao[0].mover([L(0, 0, -.085), L(0, 0, -.03), L(0, 0, .02)], [(.136, .076), (.151, .085), (.153, .087)], fr, .8); [s.calcao[1+i].mover([s.anca[i]-s.coxa[i]*.03, s.anca[i]+s.coxa[i]*.06, s.anca[i]+s.coxa[i]*.15], [(.071, .069), (.073, .071), (.074, .072)], (0, -1, .01), .9) for i in (0, 1)]
        s.extra and s.extra(p); s.cb.location = L(0, -.012, .492)+Euler((p['inclina']*.3+p['queixo']*.5, p['cabeca'], 0)).to_matrix()@V((0, 0, R*.985)); s.cb.rotation_euler = Euler((p['queixo'], p['cabeca'], p['olhar']), 'YXZ'); k = repr(sorted(p['rosto'].items()))
        if k not in s.cache: s.cache[k] = pil_img(s.nome+'f%d' % len(s.cache), s.desenha_rosto(s.pele, s.cab, iris=s.iris, **p['rosto']))
        s.tx.image = s.cache[k]; return s
def saia_pontas(cores=('#c08a35', '#a9742a', '#cf9b45'), comp=.235, larg=.088, n=9, veio=True):
    """folhas ou retalhos sobrepostos presos na cintura"""
    def cria(s, E, mt):
        F = []
        for i in range(n):
            c = cores[i % len(cores)]
            def f(d, w, h, c=c):
                cl = tuple(mix(a, 255, .34) for a in hx(c)); cl = tuple(int(a) for a in cl); m = w*.25; d.rectangle((m, 0, w*.5, h), fill=tuple((hx(c)*(.86, .85, .88)).astype(int))); linha(d, [(m, 0), (m+4, h*.5), (m, h)], cl, 11)
                for y in range(60, h+260, 150): [linha(d, [(m, y), (m+l*w*.12, y-88), (m+l*w*.245, y-200)], cl, 6) for l in (-1, 1)]
            F.append((Peca(s.nome+'sa%d' % i, chapado(s.nome+'sa%d' % i, c, pil_img(s.nome+'sa%d' % i, folha(c, 512, 1024, f if veio else None).transpose(1)), '#c9c6cf'), mt, 40, 16, 3, .0034, E), i/n*2*math.pi, comp*(1+.13*math.sin(i*2.4+.8))))
        def anda(p):
            for i, (t, a, cp) in enumerate(F): d = s.Q@V((math.sin(a), -math.cos(a), 0)); cx = s.coxa[1 if math.sin(a) >= 0 else 0]; fr = cx.y*(-math.cos(a)); sobe = max(0, fr)*lim(1.4-abs(math.sin(a))*.55); u = V((0, cx.y, 0))*sobe*.95; pn = V(p['pano'])*(1-.8*sobe)+u*cp+V((0, 0, cp*.62*sobe*abs(cx.y))); k = .004*(i % 2); o = s.L((.148+k)*math.sin(a), -(.086+k)*math.cos(a), .012); t.mover([o, o+d*(.014+k)+V((0, -.045*sobe, -cp*.38))+pn*.3, o+d*(.026+k)+V((0, -.03*sobe, .03*sobe-cp*.74))+pn*.7, o+d*.032+V((0, 0, -cp))+pn], [(larg*.66, .004), (larg*.88, .0045), (larg, .005), (larg*.93, .005), (larg*.97, .005), (larg*.78, .0045), (larg*.80, .0045), (larg*.50, .004), (larg*.50, .004), (larg*.20, .003), (.003, .003)], d, .8)
        return anda
    return cria

# ---------- elenco de exemplo (originais) ----------
def lenco(s, C, E, mt):
    a = Peca('len', chapado('len', '#b5382f', None, '#c9aab8'), mt, 40, 16, 2.6, .0045, E); b = Peca('lenp', chapado('lenp', '#a02f30', None, '#c9aab8'), mt, 14, 16, 3, .0045, E)
    def f(p): v = V(p['pano']); a.mover([s.L(.078*math.sin(q), -.068*math.cos(q)-.006, .470-.016*math.cos(q)) for q in np.linspace(0, 2*math.pi, 21)], [(.022, .022), (.027, .024), (.022, .022)], (0, 0, 1), 1); o = s.L(.028, -.085, .452); b.mover([o, o+s.Q@V((.012, -.012, -.05))+v*.4, o+s.Q@V((.022, -.006, -.12))+v], [(.018, .010), (.030, .008), (.036, .006)], s.Q@V((0, -1, 0)), .8)
    return f
def teo(): return Personagem('teo', pele='#a86f47', sombra='#d1c8c3', cabelo='#3b1420', risco='#86505a', saia=saia_pontas(), cinto='#5a3a2c', cab=dict(semente=7, alto=(.10, 0), ondas=(10, .22), franja=.38), extra=lenco)
def lia():
    def ex(s, C, E, mt):
        for l in (-1, 1): # dois coques ondulados
            g = np.random.default_rng(6); c = V((l*.80, .10, .92))*R; o = esferas([(c, R*.34)]+[(c+V((math.cos(a)*.27, g.normal(0, .05), math.sin(a)*.27))*R, R*.15) for a in np.arange(7)*.8976], .006, 1, 'coque', s.mh); o.parent = C; e = Peca('elast%d' % l, chapado('elast%d' % l, '#e0a02c', None, '#c9aab8'), mt, 10, 16, 2.2, .003, C); d = V((l*.80, .10, .92)).normalized(); e.mover([d*R*1.09, d*R*1.20], [(.036, .036)]*2, (0, -1, 0), .9)
        g = Peca('gola', chapado('gola', '#e9dcc4', None, '#c4b8c8'), mt, 40, 14, 2.6, .0045, E); return lambda p: g.mover([s.L(.074*math.sin(q), -.062*math.cos(q)-.004, .476-.012*math.cos(q)) for q in np.linspace(0, 2*math.pi, 21)], [(.013, .015)]*2, (0, 0, 1), 1)
    def raio(d, w, h, X, Y): d.polygon([(X(a), Y(b)) for a, b in ((.02, .74), (-.30, .52), (-.04, .54), (-.12, .36), (.28, .60), (.04, .59))], fill='#e9c14a', outline='#4b3654', width=7)
    return Personagem('lia', pele='#e9b78c', sombra='#d6ccc6', cabelo='#14302f', iris='#3c5a2c', risco='#4f7a74', cab=dict(semente=3, alto=(.02, 0), ondas=(10, .10), franja=.33, bico=0), extra=ex, tronco=raio, roupa=dict(tronco='#2f7f86', manga='#2f7f86', calca='#4a4660', pe='#b8493a'))

def teo_vestido(casaco='#d8702c', calca='#3a4a78', pe='#e8e4dc', cachecol=True):
    """o mesmo Téo com roupa de cidade ou de frio"""
    def bolso(d, w, h, X, Y):
        ln = '#6a3420' if casaco == '#d8702c' else '#3c1a2a'; d.line([(X(-.34), Y(.34)), (X(-.24), Y(.12)), (X(.24), Y(.12)), (X(.34), Y(.34)), (X(-.34), Y(.34))], fill=ln, width=7); d.line([(X(0), Y(1)), (X(0), Y(.40))], fill=ln, width=5)
    return Personagem('teo', pele='#a86f47', sombra='#d1c8c3', cabelo='#3b1420', risco='#86505a', cab=dict(semente=7, alto=(.10, 0), ondas=(10, .22), franja=.38), extra=lenco if cachecol else None, tronco=bolso, roupa=dict(tronco=casaco, manga=casaco, calca=calca, pe=pe))
def teo_cidade(): return teo_vestido()
def teo_frio(): return teo_vestido('#b83a4c', '#33406a', '#5a3a2c')
