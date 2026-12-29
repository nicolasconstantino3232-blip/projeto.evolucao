"""GENTE no visual dos vídeos de referência: cor chapada, sombra de corte reto, contorno escuro, rosto simples (olho redondo, sobrancelha em barra, nariz miúdo).
nina(), valente(), guarda() · luz_gente(cor, sombra) pinta todo mundo com a luz do lugar · poe_fogo(p, cor, forca) acende um lado"""
from mata import *; import elenco as E, modelo2 as M2; from modelo import linha, hx
from elenco import *
def rosto_cel(pele, cab, olho=1., px=0., py=0., sobr=0., sobry=0., boca='sorriso', modo='', iris='#3a2418', suor=False, sobrancelha=None, rubor=.35, sujo=(), barba=0, cilio=0, sono=0., verm=0., **_):
    """X e Z em raios da cabeça. sobr > 0 = brava, < 0 = triste; sono 0..1 desce a pálpebra; modo 'feliz' (arcos), 'x', 'pisca'"""
    W = 1200; k = W/2; X = lambda x: k+x*k; Z = lambda z: k-z*k; T = '#2a1620'; P_ = hx(pele); im = Image.new('RGB', (W, W), pele); mul_ = lambda f: tuple(int(v) for v in (P_*np.array(f)).clip(0, 255))
    def nevoa_(forma, cor, borra): # mancha de aerógrafo
        nonlocal im; g = Image.new('L', (W, W), 0); forma(ImageDraw.Draw(g)); im = Image.composite(Image.new('RGB', (W, W), cor), im, g.filter(ImageFilter.GaussianBlur(borra*k)))
    nevoa_(lambda d: (d.rectangle((0, 0, W, W), fill=120), d.ellipse((X(-.84), Z(1.05), X(.76), Z(-.70)), fill=0)), mul_((.80, .68, .66)), .11)
    nevoa_(lambda d: d.ellipse((X(-.86), Z(.42), X(-.10), Z(-.60)), fill=58), mul_((1.16, 1.10, 1.04)), .20)
    nevoa_(lambda d: d.rectangle((0, 0, W, Z(.36)), fill=125), mul_((.74, .56, .58)), .045)
    if rubor: [nevoa_(lambda d, s=s: d.ellipse((X(s*.40-.115), Z(-.17), X(s*.40+.115), Z(-.36)), fill=int(255*rubor)), mul_((1.10, .62, .56)), .022) for s in (-1, 1)]
    d = ImageDraw.Draw(im); ey = -.045; sc = sobrancelha or cab; tr = lambda P, w, c=T: linha(d, [(X(a), Z(b)) for a, b in P], c, w*k)
    def barra(P, w, c): # traço de grossura igual e ponta redonda
        q = spline([V((X(a), Z(b), 0)) for a, b in P], 40)
        for p in q: d.ellipse((p.x-w*k/2, p.y-w*k/2, p.x+w*k/2, p.y+w*k/2), fill=c)
    for s in (-1, 1):
        ex = s*.185
        if modo in ('feliz', 'pisca'): u = 1 if modo == 'feliz' else -1; barra([(ex-.095, ey-.02*u), (ex, ey+.055*u), (ex+.095, ey-.02*u)], .034, T)
        elif modo == 'x': barra([(ex-.08, ey+.07), (ex+.08, ey-.07)], .036, T); barra([(ex+.08, ey+.07), (ex-.08, ey-.07)], .036, T)
        else:
            a = min(1.25, max(.3, olho)); rx, rz = .104*(1+.14*max(0, a-1)), .108*a**.6*(1+.14*max(0, a-1)); m = Image.new('L', (W, W), 0); md = ImageDraw.Draw(m); md.ellipse((X(ex-rx), Z(ey+rz), X(ex+rx), Z(ey-rz)), fill=255); topo = ey+rz*(1-2*max(sono, 1-a if a < .9 else 0)*.62); topo < ey+rz and md.rectangle((0, 0, W, Z(topo)), fill=0)
            o = Image.new('RGB', (W, W), '#fffaf0'); q = ImageDraw.Draw(o); r = .070*(1 if a <= 1.05 else .72); ix, iz = ex+px*.045-s*.010, ey+py*.045-.004; q.ellipse((X(ix-r), Z(iz+r), X(ix+r), Z(iz-r)), fill='#24120f'); q.ellipse((X(ix-r*.80), Z(iz+r*.62), X(ix+r*.80), Z(iz-r*.88)), fill=iris); q.ellipse((X(ix-r*.44), Z(iz+r*.46), X(ix+r*.44), Z(iz-r*.42)), fill='#170b0b'); q.ellipse((X(ix+.006), Z(iz+.056), X(ix+.044), Z(iz+.018)), fill='#ffffff'); im.paste(o, (0, 0), m); d = ImageDraw.Draw(im)
            if topo < ey+rz: w = rx*math.sqrt(max(.1, 1-((topo-ey)/rz)**2))+.03; barra([(ex-w, topo+.004), (ex+w, topo+.004)], .036, T)
            else: barra([(ex+math.cos(t)*(rx+.004), ey+math.sin(t)*(rz+.004)) for t in np.linspace(2.75, .39, 7)], .034, T)
            if cilio: tr([(ex+s*rx*.90, topo-.035), (ex+s*(rx+.055), topo-.005)], .034)
        bz = .205+.075*(sobry[0 if s < 0 else 1] if hasattr(sobry, '__len__') else sobry)+max(0, olho-1)*.14; barra([(ex-s*.115, bz-.080*sobr), (ex-s*.005, bz+.022), (ex+s*.130, bz+.060*sobr)], .078, sc)
    barra([(.004, -.150), (.034, -.190), (.026, -.232), (-.010, -.236)], .024, mul_((.78, .60, .56))); mz = -.425
    for x, z, t in sujo: # graxa: dois golpes de dedo
        for j in (0, 1): linha(d, [(X(x-t), Z(z-.05-.07*j)), (X(x), Z(z-.07*j+.01)), (X(x+t), Z(z+.04-.07*j))], mul_((.62, .52, .52)), .075*k)
    if barba: [d.line((X(x), Z(-.31), X(x-.004), Z(-.355)), fill=mul_((.62, .48, .44)), width=7) for x in np.linspace(-.14, .14, 13)]
    if boca == 'traco': barra([(-.075, mz), (.075, mz)], .032, T)
    elif boca in ('sorriso', 'triste', 'torta'): u = -1 if boca == 'triste' else 1; barra([(-.125, mz+.034*u), (-.05, mz-.022*u), (.05, mz-.022*u), (.125, mz+.034*u)] if boca != 'torta' else [(-.085, mz-.020), (.0, mz-.024), (.085, mz-.004), (.140, mz+.052)], .036, T)
    else:
        w, a, b = dict(o=(.055, .06, .07), fala=(.115, .035, .085), grito=(.150, .105, .175), riso=(.165, .030, .140), dentes=(.140, .055, .060))[boca]; pt = [(X(math.cos(t)*w), Z(mz+math.sin(t)*(a if math.sin(t) > 0 else b))) for t in np.linspace(0, 2*math.pi, 60)]; m = Image.new('L', (W, W), 0); ImageDraw.Draw(m).polygon(pt, fill=255); o = Image.new('RGB', (W, W), '#fff6e4' if boca == 'dentes' else '#5a1420'); q = ImageDraw.Draw(o)
        if boca == 'dentes': q.line((X(-w), Z(mz), X(w), Z(mz)), T, 7); [q.line((X(x), Z(mz+.1), X(x), Z(mz-.1)), '#b9a294', 5) for x in (-.09, -.03, .03, .09)]
        elif boca != 'o': q.rectangle((X(-w), Z(mz+a), X(w), Z(mz+a-.052)), fill='#fff6e4'); q.ellipse((X(-w*.70), Z(mz-b*.42), X(w*.70), Z(mz-b*1.9)), fill='#d8605c')
        im.paste(o, (0, 0), m); d = ImageDraw.Draw(im); d.line(pt+[pt[1]], T, int(.030*k), joint='curve')
    if suor:
        for x, z in ((-.52, .16), (.56, .02)): d.ellipse((X(x-.030), Z(z+.03), X(x+.030), Z(z-.05)), fill='#dff2ff', outline='#7fa6d6', width=5); d.polygon([(X(x-.024), Z(z+.02)), (X(x+.024), Z(z+.02)), (X(x), Z(z+.085))], fill='#dff2ff')
    return im
def troca_rosto(h, **fixo): h.cache.clear(); h.desenha_rosto = lambda pele, cab, iris='#3a2418', **q: rosto_cel(pele, cab, iris=fixo.get('iris_', iris), **{**dict(sono=.40), **{a: b for a, b in fixo.items() if a != 'iris_'}, **q}); return h
def nina(): return troca_rosto(E.nina(), sobrancelha='#4e1a12', sujo=[(-.56, -.20, .11)], rubor=.10, iris_='#2c5a40')
def valente(): return troca_rosto(E.valente(), sobrancelha='#a8701c', rubor=.18)
def luz_gente(cor='#e6def0'):
    """a cor do ar entra em todo mundo: nada de boneco mais vivo do que o lugar"""
    for t in M.LZ.values(): t.default_value = srgb(cor)
