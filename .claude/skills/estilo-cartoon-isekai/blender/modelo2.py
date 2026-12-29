"""PERSONAGENS COM MAIS DETALHE. Mesmo corpo, mesmas juntas e mesmas poses de modelo.py (a corrida aprovada roda igual aqui).
Muda o desenho: olho maior com íris em camadas, cabelo em mechas que balançam, roupa com costura, punho, capuz e bolso, unha nos dedos e tênis de cano com cadarço."""
from modelo import *; import modelo as _m
mul = lambda c, k: tuple(int(max(0, min(255, a*b))) for a, b in zip(hx(c), k if hasattr(k, '__len__') else (k,)*3))
hexa = lambda t: '#%02x%02x%02x' % tuple(int(a) for a in t)
def mancha(d, P, cor, n=60):
    """forma pintada de contorno macio (dobra larga, remendo, gola)"""
    d.polygon([(p.x, p.y) for p in spline([V((*p, 0)) for p in P+P[:1]], n)], fill=cor)
def pesponto(d, P, cor, w=5, passo=20):
    c = [p for p in spline([V((*p, 0)) for p in P], 200)]; ac = 0
    for a, b in zip(c, c[1:]):
        ac += (b-a).length
        if int(ac/passo) % 2 == 0: d.line((a.x, a.y, b.x, b.y), fill=cor, width=w)
def rosto2(pele, cab, olho=1., px=0., py=0., sobr=0., sobry=0., boca='sorriso', modo='', iris='#4a2c1c', suor=False, sombra_franja=True, sardas=False, cilios=0, labio=None):
    W = 1800; k = W/2; X = lambda x: k+x*k; Z = lambda z: k-z*k; T = '#26101a'; pt = lambda L: [(X(a), Z(b)) for a, b in L]; som = mul(pele, (.80, .66, .62)); im = Image.new('RGB', (W, W), pele)
    def veu(cor, forma, bor, op):
        nonlocal im; q = Image.new('L', (W, W), 0); forma(ImageDraw.Draw(q)); q = q.filter(ImageFilter.GaussianBlur(bor)).point(lambda v: int(v*op)); im = Image.composite(Image.new('RGB', (W, W), cor), im, q)
    veu(mul(pele, (.88, .80, .80)), lambda q: (q.rectangle((0, 0, W, W), fill=255), q.ellipse((X(-.86), Z(1.0), X(.86), Z(-.80)), fill=0)), 26, 1.)
    if sombra_franja: veu(som, lambda q: q.polygon([(0, 0), (W, 0)]+pt([(1, .26), (.62, .36), (.40, .445), (.16, .41), (.02, .455), (-.16, .41), (-.36, .45), (-.62, .36), (-1, .26)]), fill=255), 6, .55)
    for s in (-1, 1): veu(mul(pele, (1.06, .74, .66)) if sum(hx(pele)) > 420 else mul(pele, (1.13, .74, .66)), lambda q: q.ellipse((X(s*.43-.125), Z(-.165), X(s*.43+.125), Z(-.325)), fill=255), 26, .62)
    d = ImageDraw.Draw(im)
    for s in (-1, 1): [linha(d, pt([(s*.43+a, -.205), (s*.43+a-.030, -.275)]), mul(pele, (.92, .58, .50)), .013*k) for a in (-.045, .005, .055)]
    if sardas: g = np.random.default_rng(4); [d.ellipse((X(s*(.27+x))-r, Z(-.225+y)-r, X(s*(.27+x))+r, Z(-.225+y)+r), fill=mul(pele, (.82, .66, .58))) for s in (-1, 1) for x, y, r in zip(g.uniform(-.07, .17, 7), g.uniform(-.05, .035, 7), g.uniform(5, 9, 7))]
    ey = -.045
    for s in (-1, 1):
        ex = s*.205; arco = lambda x, z, l, h, w, c=T: linha(d, pt([(x-l, z), (x-l*.55, z+h*.8), (x, z+h), (x+l*.55, z+h*.8), (x+l, z)]), c, w*k)
        if modo == 'feliz': arco(ex, ey-.03, .135, .085, .046); [linha(d, pt([(ex+s*.125, ey-.01+q*.03), (ex+s*(.185), ey+.012+q*.05)]), T, .024*k) for q in range(2)] if cilios else None
        elif modo == 'x': [linha(d, pt([(ex-.10, ey+.09*q), (ex+.10, ey-.09*q)]), T, .046*k) for q in (-1, 1)]
        elif olho < .2:
            arco(ex, ey-.045, .135, -.052, .042); [linha(d, pt([(ex+s*.105, ey-.075), (ex+s*(.165), ey-.115+q*.05)]), T, .022*k) for q in range(2)]; arco(ex, ey+.055, .115, .035, .014, som)
        else:
            rx, rz = .150, .176*min(1.18, max(.42, olho)); cx = (X(ex-rx), Z(ey+rz), X(ex+rx), Z(ey-rz)); m = Image.new('L', (W, W), 0); ImageDraw.Draw(m).ellipse(cx, fill=255); o = Image.new('RGB', (W, W), '#fff6e8'); q = ImageDraw.Draw(o); ix, iz = ex+px*.060-s*.014, ey+py*.055-.010; r = .106 if olho <= 1.1 else .080; el = lambda x, z, a, b, c: q.ellipse((X(x-a), Z(z+b), X(x+a), Z(z-b)), fill=c)
            el(ix, iz, r, r*1.12, mul(iris, .42)); el(ix, iz, r*.88, r*1.0, mul(iris, .95))
            for i in range(9): f = i/8; q.pieslice((X(ix-r*(.88-.05*f)), Z(iz+r*(1.0-.05*f)), X(ix+r*(.88-.05*f)), Z(iz-r*(1.0-.02*f))), 18+f*50, 162-f*50, fill=mul(iris, 1.05+f*.95))   # luz que sobe do fundo da íris
            q.pieslice((X(ix-r*.88), Z(iz+r*1.0), X(ix+r*.88), Z(iz-r*1.0)), 188, 352, fill=mul(iris, .58)); el(ix, iz, r*.45, r*.52, '#12070c')
            v = Image.new('L', (W, W), 0); ImageDraw.Draw(v).ellipse((X(ex-rx*1.25), Z(ey+rz*2.55), X(ex+rx*1.25), Z(ey+rz*.52)), fill=105); o = Image.composite(Image.new('RGB', (W, W), '#5a3650'), o, v); q = ImageDraw.Draw(o)   # sombra da pálpebra no olho
            el(ix-.040, iz+.052, .034, .042, '#ffffff'); el(ix+.044, iz-.050, .016, .019, '#fff3e0'); im.paste(o, (0, 0), m); d = ImageDraw.Draw(im); top = ey+rz
            if olho < .75: top = ey+rz*.55; d.pieslice((X(ex-rx-.012), Z(ey+rz+.02), X(ex+rx+.012), Z(ey-rz-.02)), 180+18, 360-18, fill=mul(pele, (.93, .86, .84))); linha(d, pt([(ex-rx-.015, top-.045), (ex-rx*.4, top-.018), (ex+rx*.4, top-.018), (ex+rx+.015, top-.045)]), T, .050*k)
            else:
                P = [(ex+math.cos(a)*(rx+.010), ey+math.sin(a)*(rz+.008)) for a in np.linspace(3.02, .12, 90)]; c = pt(P)
                for i, (a, b) in enumerate(c): f = (i/89 if s > 0 else 1-i/89); w = k*(.012+(.019 if cilios else .013)*suave(f*1.25)); d.ellipse((a-w, b-w, a+w, b+w), fill=T)
                for q_ in range(2+cilios if cilios else 1): a0 = .30+q_*.30; e0 = V((ex+s*math.cos(a0)*rx, ey+math.sin(a0)*rz, 0)); g_ = V((s*math.cos(a0*.75), math.sin(a0*.75)+.10, 0)); linha(d, pt([(e0.x, e0.y), (e0.x+g_.x*.045, e0.y+g_.y*.030), (e0.x+g_.x*(.078-.010*q_), e0.y+g_.y*.080)]), T, .026*k)
                arco(ex-s*.004, top+.030, .100, .026, .013, som)   # dobra da pálpebra
            linha(d, pt([(ex-rx*.55, ey-rz-.012), (ex, ey-rz-.020), (ex+rx*.60, ey-rz*.86-.010)]), som, .014*k)
        bz = .245+.075*sobry+max(0, olho-1)*.10; c = spline([V((a, b, 0)) for a, b in ((ex-s*.115, bz+.012-.092*sobr), (ex-s*.03, bz+.040-.02*sobr), (ex+s*.085, bz+.040+.035*sobr), (ex+s*.185, bz-.022+.045*sobr))], 60)
        for i, p in enumerate(c): f = i/60; r = k*((.030+.011*min(1, f*4))*(1-f**2.2)+.009); a, b = X(p.x), Z(p.y); d.ellipse((a-r, b-r, a+r, b+r), fill=cab)
        for i in (4, 13, 22): p = c[i]; linha(d, [(X(p.x-s*.008), Z(p.y-.028)), (X(p.x+s*.030), Z(p.y+.022))], mul(cab, 1.75), .010*k)
    linha(d, pt([(.036, -.045), (.050, -.110), (.062, -.160)]), mul(pele, (.90, .80, .77)), .024*k); linha(d, pt([(.055, -.150), (.066, -.190), (.040, -.222), (-.010, -.220), (-.030, -.204)]), mul(pele, (.62, .46, .42)), .026*k); d.ellipse((X(-.012), Z(-.128), X(.020), Z(-.158)), fill=mul(pele, 1.14)); mz = -.43
    lab = labio or hexa(mul(pele, (.80, .56, .52)))
    if boca == 'traco': linha(d, pt([(-.09, mz), (0, mz+.006), (.09, mz)]), T, .030*k); linha(d, pt([(-.04, mz-.060), (.04, mz-.060)]), som, .016*k)
    elif boca in ('sorriso', 'triste'):
        s = 1 if boca == 'sorriso' else -1; linha(d, pt([(-.165, mz+.045*s), (-.085, mz-.020*s), (0, mz-.036*s), (.085, mz-.020*s), (.165, mz+.045*s)]), T, .034*k)
        for l in (-1, 1): linha(d, pt([(l*.178, mz+.070*s), (l*.176, mz+.040*s), (l*.158, mz+.022*s)]), som, .020*k)
        linha(d, pt([(-.05, mz-.095), (0, mz-.104), (.05, mz-.095)]), lab, .026*k)
    else:
        w, a, b = {'o': (.060, .065, .075), 'fala': (.135, .040, .100), 'grito': (.160, .120, .185), 'riso': (.185, .030, .165), 'dentes': (.155, .060, .070)}[boca]; Q = [(math.cos(t)*w, mz+math.sin(t)*(a if math.sin(t) > 0 else b)+(.035*abs(math.cos(t))**3 if boca == 'riso' else 0)) for t in np.linspace(0, 2*math.pi, 80)]; Q = pt(Q)
        m = Image.new('L', (W, W), 0); ImageDraw.Draw(m).polygon(Q, fill=255); o = Image.new('RGB', (W, W), '#fff4e2' if boca == 'dentes' else '#3c0f1c'); q = ImageDraw.Draw(o)
        if boca == 'dentes': q.line((X(-w), Z(mz), X(w), Z(mz)), T, 9); [q.line((X(x), Z(mz+.1), X(x), Z(mz-.1)), '#b59b8c', 5) for x in (-.10, -.05, 0, .05, .10)]
        elif boca != 'o': q.rounded_rectangle((X(-w*.80), Z(mz+a+.04), X(w*.80), Z(mz+a-.055)), 14, fill='#fff4e2'); q.ellipse((X(-w*.72), Z(mz-b*.40), X(w*.72), Z(mz-b*1.9)), fill='#d5605c'); q.line((X(0), Z(mz-b*.55), X(0), Z(mz-b)), '#b04a4c', 7)
        im.paste(o, (0, 0), m); d = ImageDraw.Draw(im); d.line(Q+[Q[1]], T, int(.026*k), joint='curve'); linha(d, pt([(-w*.5, mz-b-.040), (0, mz-b-.050), (w*.5, mz-b-.040)]), lab, .026*k)
    if suor: [(d.ellipse((X(x)-16, Z(z)-14, X(x)+16, Z(z)+20), fill='#bfe6f5'), d.polygon([(X(x)-13, Z(z)-6), (X(x), Z(z)-44), (X(x)+13, Z(z)-6)], fill='#bfe6f5')) for x, z in ((-.55, .10), (.58, .02))]
    return im
class Heroi(Personagem):
    """roupa: além de tronco, manga, calca e pe, aceita detalhe (cor das faixas), punho, sola, luva. arte: dict de funções que pintam tronco, manga e calca. penteado: função que devolve as mechas."""
    def __init__(s, nome, penteado=None, arte={}, rosto_={}, mechas=None, capuz=None, camiseta=None, **q):
        s.rx = rosto_; s.rp = q.get('roupa', {}); s.capuz = None; q.setdefault('cab', {}); super().__init__(nome, **q); C = s.cb; mt = s.mt; pele = s.pele; E = s.raiz
        for k, f in arte.items(): # pinta por cima do material que a peça já usa
            mm = {'tronco': s.tr, 'manga': s.br[0], 'calca': s.pn[0]}[k].o.data.materials[0]; w, h = (1400, 1400) if k == 'tronco' else (900, 1800); im = Image.new('RGB', (w, h), s.rp[k]); f(ImageDraw.Draw(im), lambda x: (x*.5+.5)*w*.5, lambda x: w*.5+(.5-x*.5)*w*.5, lambda v: (1-v)*h, s.rp[k]); s._img(mm).image = pil_img(nome+k+'2', im)
        for t in s.br+s.pn: t.vg = None   # traço inteiro na dobra: vira vinco, sem serrilhado
        s.finos = tinta('traco_fino', '#33223c'); s._dedos(); s.pun = [s._canelado('pu%d' % i, s.rp.get('punho', s.rp.get('manga'))) for i in (0, 1)]; s.bar = [s._canelado('ba%d' % i, s.rp.get('barra', s.rp['calca']), False) for i in (0, 1)]; s.cos = s._canelado('cos', s.rp.get('punho', s.rp['tronco']), lados=48, seg=40)
        if capuz: mc = s._pano('cz', capuz); s.capuz = [Peca(nome+'cz0', mc, mt, 40, 20, 2.4, .0045, E), Peca(nome+'cz1', s._pano('czd', hexa(mul(capuz, .80))), mt, 20, 28, 2.6, .0045, E)]; mk = s._pano('cord', '#f3e6cf'); mp = s._pano('pont', '#5a4656'); s.cord = [(Peca(nome+'co%d' % i, mk, s.finos, 20, 10, 2, .0022, E), Peca(nome+'cp%d' % i, mp, s.finos, 6, 10, 2, .0022, E)) for i in (0, 1)]; s.vel = V((0, 0, 0))
        # orelha com concha
        for o in C.children:
            if o.name.startswith(nome+'or'): l = 1 if np.mean([v.co.x for v in o.data.vertices]) > 0 else -1; mo = s._pano('orl', hexa(mul(pele, (.70, .52, .48)))); t = Peca(nome+'orl', mo, None, 16, 8, 2, pai=C); t.mover([(l*R*1.02, -.013, R*.05), (l*R*1.10, -.015, R*.02), (l*R*1.10, -.015, -R*.14), (l*R*1.03, -.012, -R*.22)], [(.0012, .0012), (.0030, .0026), (.0030, .0026), (.0012, .0012)], (0, -1, 0))
        # cabelo novo: some com os riscos e cachos do modelo simples, encolhe o casco e põe mecha por mecha
        for o in list(C.children):
            if o.name.startswith((nome+'fio', nome+'cacho')): bpy.data.objects.remove(o)
        for n in s.mh.node_tree.nodes: # casco no tom médio das mechas: não parece falha entre elas
            if n.type == 'RGB' and n.label != 'ambiente': n.outputs[0].default_value = srgb(hexa(mul(s.cab, 1.12)))
        s.cabelo.scale = (.985, .985, .985); s.tufos = []; cb = s.cab
        def tinge(n, esc):
            im = Image.new('RGB', (256, 1024), tuple(mul(cb, esc))); d = ImageDraw.Draw(im); cl = mul(cb, [esc*x for x in (1.50, 1.46, 1.40)]); es = mul(cb, esc*.70)
            for lado in (0, 128): mancha(d, [(lado+0, 1024), (lado+128, 1024), (lado+128, 850), (lado+64, 800), (lado+0, 850)], es); linha(d, [(lado+36, 80), (lado+44, 480), (lado+34, 860)], es, 13); linha(d, [(lado+92, 300), (lado+98, 560), (lado+90, 760)], es, 9); mancha(d, [(lado+58, 690), (lado+80, 700), (lado+84, 520), (lado+72, 400), (lado+58, 520)], cl)
            return chapado(nome+n, cb, pil_img(nome+n, im), '#a898b8', corte=.10, macio=.02, luz=(-.45, -.45, .80))
        M3 = [tinge('mc%d' % i, e) for i, e in enumerate((1.12, 1.30, 1.48))]; ml = s.mch = bpy.data.materials.get(nome+'trc') or tinta(nome+'trc', hexa(mul(cb, .48)))
        for i, (P, larg, esp, tom, solto) in enumerate(penteado() if penteado else []): t = Peca(nome+'mecha%d' % i, M3[tom % 3], ml, 22, 14, 2.2, .0026, C); t.dir = sum((V(p) for p in P), V((0, 0, 0))).normalized(); s.tufos.append((t, [V(p) for p in P], larg, esp, solto)); s._mecha(s.tufos[-1], V((0, 0, 0)))
        s.va = V((0, 0, 0))
    def desenha_rosto(s, *a, **q): return rosto2(*a, **{**s.rx, **q})
    def _img(s, m): return [n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE'][0]
    def _pano(s, k, c, im=None): return bpy.data.materials.get(s.nome+k) or chapado(s.nome+k, c, pil_img(s.nome+k, im) if im else None, '#b8b0d0', macio=.03)
    def _canelado(s, k, c, risca=True, lados=30, seg=8):
        im = Image.new('RGB', (1024, 128), c); d = ImageDraw.Draw(im)
        if risca: [d.line((x, 0, x, 128), fill=mul(c, .72), width=9) for x in range(16, 1024, 46 if lados < 40 else 30)]
        else: [pesponto(d, [(0, y), (512, y), (1024, y)], mul(c, .60), 9, 26) for y in (30,)]
        return Peca(s.nome+k, s._pano(k, c, im), s.mt, seg, lados, 2.8, .0045, s.raiz)
    def _dedos(s):
        pele = s.pele; lu = s.rp.get('luva'); es = mul(pele, (.70, .56, .52)); un = mul(pele, (1.18, 1.05, 1.03))
        def arte(luva, polegar=False):
            im = Image.new('RGB', (512, 768), pele); d = ImageDraw.Draw(im); Y = lambda v: (1-v)*768; j1, j2 = (.40, .72) if polegar else (.36, .68)
            for v in (j1, j2): linha(d, [(30, Y(v)), (128, Y(v-.012)), (226, Y(v))], es, 13); [linha(d, [(310, Y(v+q)), (384, Y(v+q+.012)), (458, Y(v+q))], es, 9) for q in (-.018, .018)]
            d.rounded_rectangle((318, Y(.985), 450, Y(.80)), 52, fill=un, outline=es, width=8); d.arc((330, Y(.875), 438, Y(.80)), 180, 360, fill='#fff6ec', width=9)
            if luva: d.rectangle((0, Y(.46), 512, 768), fill=luva); d.rectangle((0, Y(.485), 512, Y(.455)), fill=mul(luva, 1.5)); d.line((0, Y(.485), 512, Y(.485)), fill=mul(luva, .5), width=8)
            return im
        a = chapado(s.nome+'ded', pele, pil_img(s.nome+'ded', arte(lu)), '#d1c8c3'); b = chapado(s.nome+'pol', pele, pil_img(s.nome+'pol', arte(lu, True)), '#d1c8c3')
        im = Image.new('RGB', (512, 256), lu or pele); d = ImageDraw.Draw(im); e2 = mul(lu, .6) if lu else es; linha(d, [(40, 60), (110, 110), (200, 96)], e2, 9); linha(d, [(60, 110), (120, 170), (150, 236)], e2, 9); [linha(d, [(300+i*46, 24), (304+i*46, 90)], e2, 8) for i in range(4)]; c = chapado(s.nome+'pal', pele, pil_img(s.nome+'pal', im), '#d1c8c3')
        for _, D, P in s.maos: [t.o.data.materials.__setitem__(0, b if k == 4 else a) for k, t in enumerate(D)]; P.o.data.materials[0] = c
    def _mecha(s, m, v):
        t, P, larg, esp, solto = m; n = len(P); t.mover([p+v*(solto*(i/(n-1))**1.6) for i, p in enumerate(P)], [(larg*.55, esp*.7), (larg*.95, esp), (larg, esp), (larg*.72, esp*.8), (larg*.10, esp*.25)], t.dir, .4)
    def _pe(s, M, i):
        """tênis de cano: sola com friso, biqueira, língua, cadarço, selo redondo"""
        l = -1 if i == 0 else 1; n, mt = s.nome, s.mt; mf = bpy.data.materials.get('traco_f2') or tinta('traco_f2', '#33223c'); c = s.rp['pe']; dt = s.rp.get('detalhe', '#f6ead2'); so = s.rp.get('sola', '#f4ecdf'); f = '#b8b4d0'; p = lambda k, cor, *a, tr=mt, e=.0034: Peca(n+k+str(i), bpy.data.materials.get(n+k) or chapado(n+k, cor, None, f), tr, *a, e, M)
        im = Image.new('RGB', (1024, 256), so); d = ImageDraw.Draw(im); d.rectangle((0, 96, 1024, 150), fill=s.rp.get('friso', c)); ms = bpy.data.materials.get(n+'sola') or chapado(n+'sola', so, None, f)
        Peca(n+'so%d' % i, ms, mt, 18, 28, 2.8, .0034, M).mover([(0, .058, .012), (0, 0, .012), (0, -.07, .012), (0, -.152, .014)], [(.040, .013), (.046, .013), (.053, .013), (.045, .013)], (0, 0, 1), .72)
        p('friso', s.rp.get('friso', c), 18, 28, 2.8, tr=None).mover([(0, .0590, .014), (0, 0, .014), (0, -.07, .014), (0, -.1535, .016)], [(.0412, .0035), (.0472, .0035), (.0542, .0035), (.0462, .0035)], (0, 0, 1), .72)
        p('cab_', c, 18, 28, 2.4).mover([(0, .050, .050), (0, .0, .058), (0, -.06, .046), (0, -.118, .036)], [(.036, .034), (.042, .044), (.046, .032), (.042, .020)], (0, 0, 1), .75)
        p('cano', c, 10, 26, 2.4).mover([(0, .014, .050), (0, .013, .078), (0, .014, .104)], [(.041, .044), (.041, .043), (.043, .046)], (0, -1, 0), .92); p('boca', hexa(mul(c, .72)), 8, 26, 2.4).mover([(0, .014, .098), (0, .014, .112)], [(.0455, .0485), (.0455, .0485)], (0, -1, 0), .85)
        p('biq', so, 12, 26, 2.3).mover([(0, -.092, .030), (0, -.125, .032), (0, -.152, .026)], [(.0475, .020), (.0465, .021), (.036, .013)], (0, 0, 1), .8)
        p('ling', dt, 12, 18, 2.6, tr=mf, e=.0020).mover([(0, -.088, .062), (0, -.050, .084), (0, -.036, .122)], [(.020, .006), (.021, .007), (.023, .007)], (0, -.7, .7), .8)
        for k in range(4): y, z = -.086+.0175*k, .0665+.0125*k; q = p('cad%d_' % k, '#fffaf0', 10, 8, 2, tr=mf, e=.0018); q.mover([(-.026, y+.006, z-.003), (0, y-.002, z+.008), (.026, y+.006, z-.003)], [(.0050, .0036)]*2, (0, -.6, .8), .7)
        for q in (-1, 1): p('laco%d_' % q, '#fffaf0', 14, 8, 2, tr=mf, e=.0018).mover([(0, -.040, .118), (q*.016, -.056, .126), (q*.030, -.056, .108), (q*.010, -.045, .112)], [(.0030, .0030)]*2, (0, -1, .2), .7)
        for q in (-1, 1): p('selo%d_' % q, dt, 4, 22, 2, tr=mf, e=.0018).mover([(q*.0405, .012, .070), (q*.0455, .012, .070)], [(.016, .016)]*2, (0, 0, 1), .92)
        return M
    def pose(s, **q):
        super().pose(**q); p = {**PADRAO, **q}; h = V(p['quadril']); fr = s.Q@V((0, -1, 0)); L = s.L; pn = V(p['pano'])
        for i, c in enumerate('ED'):
            l = -1 if i == 0 else 1; om = L(l*s.fo.get('ombro', .142), -.006, .398); j, mao = junta(om, V(p['mao'+c]), .276, .258, s.Q@V(p['cot'+c])); d = (mao-j).normalized(); s.pun[i].mover([mao-d*.052, mao-d*.028, mao-d*.004], [(.0405, .0365), (.0425, .0380), (.0395, .0350)], fr, .82, eixo=p.get('eixo'+c))
            Rp = Matrix.Rotation(p['virap'+c], 3, 'Z')@Matrix.Rotation(p['bico'+c], 3, 'X'); tz = s.pes[i].location+Rp@V((0, .012, .075)); jo = s.anca[i]+s.coxa[i]*.39; d = (tz-jo).normalized(); s.bar[i].mover([tz-d*.062, tz-d*.035, tz-d*.004], [(.0465, .0475), (.0485, .0495), (.0500, .0510)], (l*.06, -1, 0), .88, eixo=p.get('eixoP'+c))
        s.cos.mover([L(0, 0, z) for z in (-.040, -.012, .016)], s.fo.get('cos') or [(.151, .087), (.1555, .0895), (.1545, .0885)], fr, .86)
        if s.capuz: # capuz caído nas costas e cordões que atrasam
            s.capuz[0].mover([L(.106*math.sin(a), -.016-.088*math.cos(a) if abs(a) < 1.5 else -.016-.100*math.cos(a), .452-.020*math.cos(a)) for a in np.linspace(-2.75-.0, 2.75, 27)][::1] if False else [L(.104*math.sin(a), .004+.092*math.cos(a), .458+.014*math.cos(a)-(.050*max(0, -math.cos(a)))) for a in np.linspace(-2.80, 2.80, 25)], [(.020, .018), (.030, .026), (.036, .034), (.030, .026), (.020, .018)], s.Q@V((0, 0, 1)), .7)
            s.capuz[1].mover([L(0, .088, .462), L(0, .120, .400)+pn*.15, L(0, .112, .318)+pn*.3, L(0, .096, .262)+pn*.4], [(.078, .030), (.100, .036), (.088, .030), (.020, .012)], s.Q@V((0, 1, 0)), .7)
            for i, (a, b) in enumerate(s.cord): l = -1 if i == 0 else 1; o = L(l*.040, -.090, .425); u = o+s.Q@V((l*.010, -.010, -.115))+pn*.9; a.mover([o, o+s.Q@V((l*.004, -.012, -.055))+pn*.35, u], [(.0042, .0042)]*2, fr, .8); b.mover([u, u+(u-o).normalized()*.018], [(.0058, .0058)]*2, fr, .8)
        v = s.cb.rotation_euler.to_matrix().transposed()@pn; [s._mecha(m, v) for m in s.tufos if m[4]] if (v-s.va).length > 1e-4 else None; s.va = v; return s
# ---------- penteados ----------
def _dir(az, el): az, el = math.radians(az), math.radians(el); return V((math.sin(az)*math.cos(el), -math.cos(az)*math.cos(el), math.sin(el)))
def fluxo(az, el, daz, del_, r0=1.03, bojo=.16, fim=1.10, onda=0., n=6):
    """mecha pousada na cabeça: sai de (az, el) em graus, anda (daz, del_), estufa no meio"""
    P = []
    for i in range(n): u = i/(n-1); d = _dir(az+daz*u+onda*math.sin(u*5.2), el+del_*u); P.append(d*R*(mix(r0, fim, u)+bojo*math.sin(math.pi*min(1, u*1.05))))
    return P
def cachos(semente=3):
    """TÉO: cachos grossos e curtos, em camadas, que se abrem do topo; os da frente caem na testa"""
    g = np.random.default_rng(semente); T = []; sinal = 1
    for el, n, dl, larg in ((-22, 13, -14, .032), (-8, 16, -20, .036), (6, 17, -22, .038), (20, 17, -24, .040), (35, 16, -26, .042), (50, 13, -28, .042), (65, 9, -28, .042), (80, 5, -30, .038)):
        for i in range(n):
            az = 360*(i+.5*(el % 4 > 1))/n+g.uniform(-6, 6); a = (az+180) % 360-180
            if abs(a) < 66 and el < 60: continue
            if abs(a) < 84 and el < 30 or abs(a) < 112 and el < 15: continue
            sinal = -sinal; T.append((fluxo(a, el+g.uniform(-3, 3), sinal*g.uniform(12, 22)/max(.35, math.cos(math.radians(max(0, el-6)))), dl*g.uniform(.85, 1.15), 1.05, .15+.05*g.random(), 1.17+.07*g.random(), sinal*5.), larg*g.uniform(.9, 1.12), .022, int(g.integers(3)), .30))
    for a, el, da, dl, w, t in ((-58, 48, -14, -31, .036, 0), (-38, 56, -20, -37, .040, 1), (-14, 58, -20, -38, .040, 0), (8, 59, -17, -37, .038, 2), (28, 58, 18, -37, .040, 0), (50, 54, 18, -37, .038, 1), (64, 46, 12, -35, .034, 0), (-22, 64, 26, -33, .036, 2), (20, 66, -24, -31, .034, 1)): T.append((fluxo(a, el, da, dl, 1.06, .17, 1.10, (4 if da > 0 else -4)), w, .021, t, .32))
    for l in (-1, 1): T += [(fluxo(l*66, 40, l*4, -28, 1.05, .08, 1.06, l*3), .028, .016, 1, .15), (fluxo(l*72, 22, l*5, -30, 1.06, .07, 1.05, l*3), .024, .015, 0, .15), (fluxo(l*88, 26, l*-8, -30, 1.08, .10, 1.10, l*-4), .028, .018, 1, .2)]
    return T
def franja_coques(semente=5):
    """LIA: risca no meio, franja lateral em mechas lisas, nuca puxada para os coques e fios soltos na frente da orelha"""
    g = np.random.default_rng(semente); T = []; cq = [V((l*.80, .10, .92)).normalized() for l in (-1, 1)]
    for l in (-1, 1):
        for a, el, da, dl, w, t in ((4, 74, 16, -48, .030, 0), (16, 70, 22, -46, .034, 1), (34, 64, 22, -42, .036, 0), (52, 58, 18, -38, .034, 2), (66, 50, 12, -36, .030, 0)): T.append((fluxo(l*a, el, l*da, dl, 1.04, .09, 1.07, l*2), w, .015, t, .28))
        T.append((fluxo(l*60, 44, l*8, -40, 1.045, .07, 1.05, l*2), .030, .012, 0, .12)); T.append((fluxo(l*70, 34, l*4, -36, 1.05, .06, 1.05, l*2), .026, .012, 1, .12))
        T.append((fluxo(l*74, 22, l*3, -62, 1.04, .10, 1.10, l*4, 8), .021, .012, 1, .75)); T.append((fluxo(l*82, 20, l*-3, -44, 1.05, .10, 1.12, l*-5, 8), .015, .010, 0, .8))
        for k in range(9): # mechas da nuca sobem para o coque
            az, el = l*(84+k*11.5), (-6 if k > 1 else 14)-2*(k % 2); a = _dir(az, el); b = cq[0 if l < 0 else 1]; T.append(([a.lerp(b, u).normalized()*R*(1.035+.075*math.sin(math.pi*u)) for u in np.linspace(0, .92, 6)], .033, .013, k % 3, 0.))
        for k in range(8): # fileira de baixo, da raiz da nuca
            a = _dir(l*(98+k*11.7), -30-6*(k % 2)); b = _dir(l*(84+k*9), 16); T.append(([a.lerp(b, u).normalized()*R*(1.03+.06*math.sin(math.pi*u)) for u in np.linspace(0, 1, 6)], .030, .012, (k+1) % 3, 0.))
        c = cq[0 if l < 0 else 1]*R*1.30; e = cq[0 if l < 0 else 1]; u = e.cross(V((0, 1, 0))).normalized(); w = e.cross(u) # coque: corda enrolada em três voltas
        for k, (alt, r) in enumerate(((-.12, .30), (.10, .27), (.30, .16))):
            for q in range(4 if k < 2 else 2): a0 = q*(1.571 if k < 2 else 3.14)+k*.6; T.append(([c+e*R*(alt+.05*math.sin(x*3))+(u*math.cos(a0+x)+w*math.sin(a0+x))*R*r for x in np.linspace(0, 2.15 if k < 2 else 3.3, 7)], .026, .024, (q+k) % 3, 0.))
        for a0 in (.4, 1.5, 2.6): f = (u*math.cos(a0+(l > 0)*.2)+w*math.sin(a0)); T.append(([c+e*R*.15+f*R*.22, c+e*R*.34+f*R*.36, c+e*R*.40+f*R*.52], .011, .008, 1, .5))
    return T
# ---------- roupas pintadas ----------
def vinco(d, F, Y, l, v, e, c, w=24):
    """dobra de pano: pincelada que nasce na borda, curva e afina"""
    linha(d, [(F(l*1.0), Y(v)), (F(l*.55), Y(v+e*.75)), (F(l*.02), Y(v+e))], c, w); linha(d, [(F(l*.95), Y(v-.012*(1 if e > 0 else -1))), (F(l*.62), Y(v+e*.30))], c, w*.6)
def jaqueta(dt='#f6ead2'):
    def f(d, X, B, Y, c):
        es, cl, ln = mul(c, .70), mul(c, 1.12), mul(c, .42)
        for F in (X, B): # ombreira mais escura com vivo claro
            d.polygon([(F(-1), Y(1)), (F(1), Y(1)), (F(1), Y(.735)), (F(.45), Y(.715)), (F(0), Y(.745)), (F(-.45), Y(.715)), (F(-1), Y(.735))], fill=mul(c, .80)); P = [(F(-1), Y(.735)), (F(-.45), Y(.715)), (F(0), Y(.745)), (F(.45), Y(.715)), (F(1), Y(.735))]; d.line(P, fill=dt, width=20, joint='curve'); d.line([(a, b+12) for a, b in P], fill=ln, width=4, joint='curve')
        d.polygon([(X(-.20), Y(1)), (X(.20), Y(1)), (X(.03), Y(.80)), (X(-.03), Y(.80))], fill=dt); [d.line((X(-.16), Y(1-.026*i), X(.16), Y(1-.026*i)), fill=mul(dt, .84), width=6) for i in range(1, 6)]
        for l in (-1, 1): vinco(d, X, Y, l, .655, -.12, es, 30); vinco(d, X, Y, l, .12, .06, es, 26); vinco(d, X, Y, l, .50, -.05, es, 20)
        for l in (-1, 1): # bolso faca com aba
            P = [(X(l*.24), Y(.40)), (X(l*.36), Y(.42)), (X(l*.66), Y(.17)), (X(l*.54), Y(.15))]; d.polygon(P, fill=mul(c, .84)); d.line(P+P[:1], fill=ln, width=6, joint='curve'); pesponto(d, [(X(l*.21), Y(.39)), (X(l*.36), Y(.27)), (X(l*.50), Y(.14))], dt, 5, 16)
        d.rectangle((X(-.040), Y(.80), X(.040), Y(0)), fill=ln); [d.rectangle((X(-.030 if i % 2 else 0), Y(.80-i*.0125), X(0 if i % 2 else .030), Y(.80-i*.0125-.007)), fill='#f2d692') for i in range(64)]; d.rounded_rectangle((X(-.050), Y(.80), X(.050), Y(.765)), 8, fill='#f2d692', outline=ln, width=5); d.rounded_rectangle((X(-.026), Y(.765), X(.026), Y(.70)), 9, fill='#f2d692', outline=ln, width=5)
        [pesponto(d, [(X(l*.10), Y(.78)), (X(l*.10), Y(.4)), (X(l*.10), Y(.02))], es, 5, 18) for l in (-1, 1)]
        x, y, r = X(-.56), Y(.60), 60; d.ellipse((x-r, y-r, x+r, y+r), fill='#2f4a7a', outline=dt, width=9); P = lambda e, a, b: (x+a*r*e, y-b*r*e); mancha(d, [P(1, 0, .72), P(1, .42, .05), P(1, .30, -.50), P(1, -.30, -.50), P(1, -.42, .0), P(1, -.12, .18)], '#f0703a'); mancha(d, [P(1, .03, .22), P(1, .20, -.18), P(1, 0, -.46), P(1, -.19, -.18)], '#ffd45a')
        # costas: emblema grande de lua e estrela
        x, y, r = B(0), Y(.42), 178; d.ellipse((x-r, y-r, x+r, y+r), outline=dt, width=16); d.ellipse((x-r*.70, y-r*.70, x+r*.70, y+r*.70), fill=dt); d.ellipse((x-r*.36, y-r*.82, x+r*.92, y+r*.46), fill=c); d.polygon([(x+r*.36+math.cos(a)*r*(.30 if i % 2 == 0 else .12), y-r*.24+math.sin(a)*r*(.30 if i % 2 == 0 else .12)) for i, a in enumerate(np.linspace(-1.571, 4.712, 11)[:-1])], fill=dt)
        for l in (-1, 1): vinco(d, B, Y, l, .24, -.08, es, 28); vinco(d, B, Y, l, .62, -.08, es, 28)
    return f
def manga(dt='#f6ead2', cotoveleira=True):
    def f(d, X, B, Y, c):
        es, ln = mul(c, .70), mul(c, .42); d.rectangle((0, Y(.135), 900, Y(0)), fill=mul(c, .80))
        for v, a in ((.135, 14), (.205, 32), (.245, 12)): d.rectangle((0, Y(v)-a, 900, Y(v)+a), fill=dt); d.line((0, Y(v)+a, 900, Y(v)+a), fill=ln, width=5)
        for F in (X, B): # dobra em leque no cotovelo e no punho
            [vinco(d, F, Y, l, v, e, es) for l, v, e in ((-1, .47, .040), (-1, .555, -.030), (1, .44, .030), (1, .60, -.035), (-1, .80, .030), (1, .86, .022), (-1, .90, .012))]
        if False: P = [(B(math.cos(a)*.48), Y(.515+math.sin(a)*.075)) for a in np.linspace(0, 6.283, 40)]; d.polygon(P, fill=mul(c, .58)); pesponto(d, [(B(math.cos(a)*.40), Y(.515+math.sin(a)*.063)) for a in np.linspace(0, 6.283, 30)], dt, 6, 17)
        pesponto(d, [(X(.70), Y(.27)), (X(.70), Y(.6)), (X(.62), Y(.95))], es, 5, 18)
    return f
def jeans(linha_='#e0a04a', joelho=True):
    def f(d, X, B, Y, c):
        es, cl, ln = mul(c, .68), mul(c, (1.22, 1.20, 1.16)), mul(c, .45)
        for v, w, a in ((.30, .52, .10), (.505, .46, .055), (.72, .40, .11)): mancha(d, [(X(-w), Y(v)), (X(-w*.3), Y(v+a)), (X(w), Y(v+a*.4)), (X(w*.6), Y(v-a*.8)), (X(-w*.4), Y(v-a))], cl)
        for F in (X, B): [vinco(d, F, Y, l, v, e, es) for l, v, e in ((-1, .455, .026), (1, .46, .020), (-1, .555, -.022), (1, .54, -.018), (-1, .10, .050), (1, .13, .040), (1, .88, .018), (-1, .915, .014), (-1, .83, .016))]
        [pesponto(d, [(F(.86), Y(0)), (F(.84), Y(.5)), (F(.80), Y(1))], linha_, 6, 20) for F in (X, B)]; [d.line((F(.90), Y(0), F(.84), Y(1)), fill=ln, width=5) for F in (X, B)]
        d.line([(X(-.15), Y(.16)), (X(.20), Y(.085)), (X(.92), Y(.055))], fill=ln, width=7); pesponto(d, [(X(-.12), Y(.172)), (X(.22), Y(.098)), (X(.92), Y(.068))], linha_, 6, 16)
        P = [(B(-.52), Y(.10)), (B(.52), Y(.10)), (B(.52), Y(.225)), (B(0), Y(.265)), (B(-.52), Y(.225))]; d.polygon(P, fill=mul(c, .90)); d.line(P+P[:1], fill=ln, width=6); pesponto(d, [(a+(B(0)-a)*.12, b+(Y(.17)-b)*.12) for a, b in P[1:]+P[:1]], linha_, 6, 16)
        if joelho: # rasgo com linhas claras
            mancha(d, [(X(-.34), Y(.500)), (X(0), Y(.522)), (X(.36), Y(.505)), (X(.30), Y(.480)), (X(0), Y(.470)), (X(-.30), Y(.482))], '#e9e4da'); [d.line((X(-.30), Y(v), X(.32), Y(v+.004)), fill=mul(c, .92), width=6) for v in (.484, .494, .505)]
    return f
def blusa_raio(dt='#f2c23c', faixa='#f3ead8'):
    def f(d, X, B, Y, c):
        es, ln = mul(c, .70), mul(c, .40)
        for F in (X, B): d.polygon([(F(-1), Y(.60)), (F(-.62), Y(.70)), (F(-.34), Y(1)), (F(-1), Y(1))], fill=mul(c, .66)); d.polygon([(F(1), Y(.60)), (F(.62), Y(.70)), (F(.34), Y(1)), (F(1), Y(1))], fill=mul(c, .66)); [d.line([(F(l*1), Y(.60)), (F(l*.62), Y(.70)), (F(l*.34), Y(1))], fill=dt, width=15, joint='curve') for l in (-1, 1)]
        for F in (X, B): d.rectangle((min(F(-1), F(1)), Y(.205), max(F(-1), F(1)), Y(.135)), fill=faixa); [d.line((F(-1), Y(v), F(1), Y(v)), fill=ln, width=6) for v in (.205, .135)]
        for l in (-1, 1): [vinco(d, F, Y, l, a, b, es, 28) for F in (X, B) for a, b in ((.54, -.10), (.30, -.05))]
        for F, e in ((X, 1.), (B, 1.25)):
            P = [(F(a*e), Y(.52+(b-.52)*e)) for a, b in ((.10, .80), (-.34, .52), (-.06, .54), (-.16, .29), (.34, .60), (.06, .585))]; d.polygon([(a+9, b+12) for a, b in P], fill=ln); d.polygon(P, fill=dt); d.line(P+P[:1], fill=ln, width=11, joint='curve')
    return f
def cargo(dt='#f2c23c'):
    def f(d, X, B, Y, c):
        es, ln = mul(c, .66), mul(c, .42); cl = mul(c, 1.18); mancha(d, [(X(-.4), Y(.52)), (X(.1), Y(.56)), (X(.46), Y(.50)), (X(0), Y(.455))], cl)
        for F in (X, B): [vinco(d, F, Y, l, v, e, es) for l, v, e in ((-1, .455, .026), (1, .46, .020), (-1, .555, -.022), (1, .54, -.018), (-1, .10, .050), (1, .88, .018), (-1, .915, .014))]
        for F in (X, B): # bolso de lado, em cada face
            for l in (-1, 1): x0, x1 = sorted((F(l*1.0), F(l*.42))); xi = F(l*.42); d.rectangle((x0, Y(.405), x1, Y(.245)), fill=mul(c, .88)); d.rectangle((x0, Y(.285), x1, Y(.235)), fill=mul(c, 1.10)); [d.line((x0, Y(v), x1, Y(v)), fill=ln, width=7) for v in (.405, .285, .235)]; d.line((xi, Y(.405), xi, Y(.235)), fill=ln, width=7); x = (x0+x1)/2; d.ellipse((x-11, Y(.262)-11, x+11, Y(.262)+11), fill=dt, outline=ln, width=4)
        [pesponto(d, [(F(q), Y(.60)), (F(0), Y(.612)), (F(-q), Y(.60))], dt, 5, 18) for F in (X, B) for q in (.95,)]; d.line([(X(-.15), Y(.16)), (X(.20), Y(.085)), (X(.92), Y(.055))], fill=ln, width=7)
    return f
def cachecol(cor='#b5382f', dt='#f0c46a'):
    def cria(s, C, E, mt):
        im = Image.new('RGB', (512, 512), cor); d = ImageDraw.Draw(im); [(d.rectangle((0, y, 512, y+34), fill=dt), d.rectangle((0, y+50, 512, y+60), fill=dt)) for y in (60, 190)]; [d.line((x, 0, x, 512), fill=mul(cor, .84), width=5) for x in range(10, 512, 28)]; mc = chapado('len', cor, None, '#c9aab8'); mp = chapado('lenp', cor, pil_img('lenp', im), '#c9aab8'); a = Peca('len', mc, mt, 40, 18, 2.4, .0045, E); a2 = Peca('len2', chapado('len2', hexa(mul(cor, .84)), None, '#c9aab8'), mt, 40, 18, 2.4, .0045, E); no = Peca('lenno', mc, mt, 10, 18, 2.2, .0045, E); b = [Peca('lenp%d' % i, mp, mt, 20, 18, 3, .0045, E) for i in (0, 1)]; F = [Peca('fr%d' % i, mc, None, 6, 6, 2, pai=E) for i in range(10)]
        def f(p):
            v = V(p['pano']); an = np.linspace(0, 2*math.pi, 25); a.mover([s.L(.084*math.sin(q), -.074*math.cos(q)-.006, .482-.012*math.cos(q)) for q in an], [(.022, .022), (.028, .024), (.022, .022)], (0, 0, 1), 1); a2.mover([s.L(.094*math.sin(q), -.083*math.cos(q)-.006, .452-.018*math.cos(q)) for q in an], [(.018, .020), (.023, .022), (.018, .020)], (0, 0, 1), 1)
            no.mover([s.L(.014, -.098, .474), s.L(.030, -.106, .448), s.L(.036, -.100, .420)], [(.020, .016), (.026, .021), (.021, .016)], s.Q@V((0, -1, 0)), .75)
            for i, t in enumerate(b):
                c = (.165, .120)[i]; o = s.L(.030+.012*i, -.098+.006*i, .434); fim = o+s.Q@V((.016+.034*i, -.008, -c))+v*(1.+.25*i); m = o+s.Q@V((.012+.016*i, -.018, -c*.5))+v*.45
                if i == 0 and p.get('ponta'): fim = V(p['ponta']); m = V(p['pega']) if p.get('pega') else (o+fim)/2+V((0, 0, -.030))+s.Q@V((0, -.035, 0))   # a mão segura a ponta do cachecol
                t.mover([o, m, fim], [(.017, .009), (.027, .008), (.031, .007)], s.Q@V((0, -1, 0)), .9); d = (fim-m).normalized(); w = d.cross(s.Q@V((0, -1, 0))).normalized()
                for k in range(5): q = fim+w*(k-2)*.0125-d*.004; F[i*5+k].mover([q, q+d*.012+v*.04, q+d*.026+v*.10], [(.0045, .004), (.0030, .003)], (0, -1, 0), .8)
        return f
    return cria
def gola_elastico(cor='#e9dcc4', dt='#f2c23c'):
    def ex(s, C, E, mt):
        for l in (-1, 1): e = Peca('elast%d' % l, chapado('elast', dt, None, '#c9aab8') if l < 0 else bpy.data.materials['elast'], mt, 10, 20, 2.2, .003, C); d = V((l*.80, .10, .92)).normalized(); e.mover([d*R*1.06, d*R*1.17], [(.046, .046)]*2, (0, -1, 0), .85)
        g = Peca('gola', chapado('gola', cor, None, '#c4b8c8'), mt, 40, 14, 2.6, .0045, E); g2 = Peca('gola2', chapado('gola2', dt, None, '#c4b8c8'), None, 40, 12, 2.4, pai=E); an = np.linspace(0, 2*math.pi, 25)
        def f(p): g.mover([s.L(.077*math.sin(q), -.065*math.cos(q)-.004, .480-.012*math.cos(q)) for q in an], [(.017, .022)]*2, (0, 0, 1), 1); g2.mover([s.L(.084*math.sin(q), -.072*math.cos(q)-.004, .488-.012*math.cos(q)) for q in an], [(.011, .0035)]*2, (0, 0, 1), 1)
        return f
    return ex
# ---------- elenco ----------
def _teo(casaco, calca, pe, punho, friso, capuz, dt='#f6ead2', **k):
    return Heroi('teo', pele='#a86f47', sombra='#d1c8c3', cabelo='#3b1420', risco='#86505a', iris='#8a4a22', cab=dict(semente=7, alto=(.08, 0), ondas=(10, .10), franja=.50, bico=0), penteado=cachos, rosto_=dict(sardas=True), extra=cachecol(), capuz=capuz, roupa=dict(tronco=casaco, manga=casaco, calca=calca, pe=pe, punho=punho, detalhe=dt, friso=friso, barra=hexa(mul(calca, (1.30, 1.28, 1.22)))), arte=dict(tronco=jaqueta(dt), manga=manga(dt), calca=jeans()), **k)
def teo_cidade(): return _teo('#dc7029', '#3c5288', '#c33d33', '#8c3a22', '#c33d33', '#c45a20')
def teo_frio(): return _teo('#b83a4c', '#3a4a76', '#6a4230', '#6a2036', '#d8a050', '#8f2a40')
def lia(): return Heroi('lia', pele='#e9b78c', sombra='#d6ccc6', cabelo='#14302f', iris='#3f8a3c', risco='#4f7a74', cab=dict(semente=3, alto=(.02, 0), ondas=(10, .05), franja=.47, bico=0), penteado=franja_coques, rosto_=dict(cilios=1, labio='#c8645a'), extra=gola_elastico(), roupa=dict(tronco='#2b8089', manga='#1f5a68', calca='#4d4868', pe='#c8463a', punho='#f2c23c', detalhe='#f3ead8', friso='#f2c23c', barra='#39344f', luva='#3a2f48'), arte=dict(tronco=blusa_raio(), manga=manga('#f2c23c', False), calca=cargo()))
