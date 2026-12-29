"""GUARDA-ROUPA DE DOCA 9: roupa feita do que a cidade tem (lona, couro de solda, pneu, calota, chapa, corrente, fita refletiva). Cada roupa diz o trabalho da pessoa.
teo_doca() remendador · lia_doca() guindasteira · magna_doca() chefe das docas · morador(i) gente da rua (estivador, catadora, soldadora, feirante)
Morador = Heroi + bota de solado de pneu + kit: lista de peças que seguem o corpo na pose (ombreira, joelheira, óculos, cinto, arnês, bateria...)."""
from base import *; import modelo as M, modelo2 as M2; from modelo import *; from modelo2 import mul, mancha, pesponto, vinco, Heroi, _dir, cachos, franja_coques, cachecol; from PIL import Image, ImageDraw, ImageFont, ImageFilter
_mul = mul; mul = lambda c, k: _mul(c if isinstance(c, str) else M2.hexa(c), k)   # aceita cor em texto ou em números
FONTE = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'; SUJO = '#2a2230'
# ---------- pintura: coisas que toda roupa daqui tem ----------
def remendo(d, x0, y0, x1, y1, cor, linha_='#f0e2c0', torto=.06, semente=0):
    """retalho costurado: beira torta, sombra embaixo e ponto cruzado em volta"""
    g = np.random.default_rng(semente+int(abs(x0)+abs(y0))); w, h = x1-x0, y1-y0; q = lambda a, b: (a+g.uniform(-1, 1)*abs(w)*torto, b+g.uniform(-1, 1)*abs(h)*torto); P = [q(x0, y0), q((x0+x1)/2, y0), q(x1, y0), q(x1, y1), q((x0+x1)/2, y1), q(x0, y1)]
    d.polygon([(a+8, b+10) for a, b in P], fill=mul(cor, .30)); d.polygon(P, fill=cor); d.line(P+P[:1], fill=mul(cor, .42), width=7, joint='curve'); [d.line((mix(a[0], b[0], u), mix(a[1], b[1], u), mix(a[0], b[0], u)+abs(w)*.12, mix(a[1], b[1], u)+abs(h)*.12), fill=mul(cor, .78), width=5) for a, b in ((P[0], P[4]),) for u in (.3, .5, .7)]
    for a, b in zip(P, P[1:]+P[:1]):
        L_ = math.hypot(b[0]-a[0], b[1]-a[1]); n = max(1, int(L_/34)); t = ((b[0]-a[0])/max(L_, 1), (b[1]-a[1])/max(L_, 1))
        for i in range(n): u = (i+.5)/n; x, y = mix(a[0], b[0], u), mix(a[1], b[1], u); d.line((x-t[1]*13-t[0]*4, y+t[0]*13-t[1]*4, x+t[1]*13+t[0]*4, y-t[0]*13+t[1]*4), fill=linha_, width=6)
def chapa(d, x0, y0, x1, y1, cor='#8d93a0'):
    """plaquinha de metal rebitada, com risco de ferrugem"""
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); d.rounded_rectangle((x0+7, y0+9, x1+7, y1+9), 14, fill=SUJO); d.rounded_rectangle((x0, y0, x1, y1), 14, fill=cor, outline=mul(cor, .38), width=8); d.line((x0+18, y0+16, x1-18, y0+16), fill=mul(cor, 1.35), width=7); mancha(d, [(x1-10, y1-10), (x1-(x1-x0)*.42, y1-10), (x1-(x1-x0)*.22, y1-(y1-y0)*.30), (x1-10, y1-(y1-y0)*.45)], '#a4552a')
    [(d.ellipse((x-10, y-10, x+10, y+10), fill=mul(cor, 1.4), outline=mul(cor, .38), width=4)) for x in (x0+24, x1-24) for y in (y0+30, y1-24)]
def faixa(d, x0, y0, x1, y1, borda='#e8b52c', meio='#e6e4d6'):
    """fita refletiva: amarela por fora, prata no meio"""
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); v = (y1-y0) > (x1-x0); d.rectangle((x0, y0, x1, y1), fill=borda); k = .24; q = ((x0+(x1-x0)*k, y0, x1-(x1-x0)*k, y1) if v else (x0, y0+(y1-y0)*k, x1, y1-(y1-y0)*k)); d.rectangle(q, fill=meio)
    if v: [d.line((a, y0, a, y1), fill=mul(borda, .45), width=5) for a in (x0, x1)]; [d.line((q[0], y, q[2], y+(q[2]-q[0])*.5), fill=mul(meio, .86), width=4) for y in np.arange(y0, y1, 22)]
    else: [d.line((x0, a, x1, a), fill=mul(borda, .45), width=5) for a in (y0, y1)]; [d.line((x, q[1], x+(q[3]-q[1])*.5, q[3]), fill=mul(meio, .86), width=4) for x in np.arange(x0, x1, 22)]
def zebra(d, x0, y0, x1, y1, a='#e8b52c', b='#231c28', passo=46):
    x0, x1 = sorted((int(x0), int(x1))); y0, y1 = sorted((int(y0), int(y1))); w, h = max(2, x1-x0), max(2, y1-y0); z = Image.new('RGB', (w, h), a); q = ImageDraw.Draw(z); [q.polygon([(x, h), (x+passo/2, h), (x+passo/2+h, 0), (x+h, 0)], fill=b) for x in np.arange(-h-passo, w+passo, passo)]; d._image.paste(z, (x0, y0)); d.rectangle((x0, y0, x1, y1), outline=mul(a, .4), width=6)
def estencil(d, cx, cy, txt, tam, cor='#efe6cc', gasto=.30, semente=1):
    """letra pintada com molde: cortes nas letras e tinta gasta"""
    f = ImageFont.truetype(FONTE, int(tam)); a, b, c, e = d.textbbox((0, 0), txt, font=f); w, h = c-a+40, e-b+40; m = Image.new('L', (w, h), 0); q = ImageDraw.Draw(m); q.text((20-a, 20-b), txt, font=f, fill=255); n = max(1, len(txt)); [q.rectangle((20+(i+.5)*(w-40)/n-tam*.035, 0, 20+(i+.5)*(w-40)/n+tam*.035, h), fill=0) for i in range(n) if txt[i] in 'O09DACQ8B6']
    g = np.random.default_rng(semente); r = np.asarray(Image.fromarray((g.random((max(3, h//22), max(3, w//22)))*255).astype('uint8')).resize((w, h), Image.BICUBIC), float)/255; fi = g.random((h, w)); k = np.asarray(m, float)*np.clip((r+.25*fi-gasto)/.10, 0, 1); d._image.paste(Image.new('RGB', (w, h), cor), (int(cx-w/2), int(cy-h/2)), Image.fromarray(k.astype('uint8')))
def graxa(d, x, y, r, cor, semente=3):
    g = np.random.default_rng(semente); mancha(d, [(x+math.cos(a)*r*g.uniform(.6, 1.15), y+math.sin(a)*r*g.uniform(.5, 1.)) for a in np.arange(0, 6.2, .7)], cor); [d.ellipse((x+q*r-e, y+w*r-e, x+q*r+e, y+w*r+e), fill=cor) for q, w, e in zip(g.uniform(-1.7, 1.7, 5), g.uniform(-1.5, 1.6, 5), g.uniform(4, 12, 5))]
def riscos(d, w, h, cor, n=26, semente=5):
    """trama e desgaste do pano: tracinhos curtos na diagonal"""
    g = np.random.default_rng(semente); [d.line((x, y, x+l*.6, y-l), fill=cor, width=4) for x, y, l in zip(g.uniform(0, w, n), g.uniform(0, h, n), g.uniform(18, 60, n))]
# ---------- roupas pintadas ----------
def casaco_solda(couro='#7b4a2b', dt='#f0dcae'):
    """REMENDADOR: lona laranja gasta, peitoral de couro com rebite, faixa refletiva e DOCA 9 nas costas"""
    def f(d, X, B, Y, c):
        es, ln = mul(c, .68), mul(c, .40); riscos(d, 1400, 1400, mul(c, .90), 60); riscos(d, 1400, 1400, mul(c, 1.14), 40, 8)
        for F in (X, B): d.polygon([(F(-1), Y(1)), (F(1), Y(1)), (F(1), Y(.80)), (F(0), Y(.835)), (F(-1), Y(.80))], fill=mul(c, .80)); d.line([(F(-1), Y(.80)), (F(0), Y(.835)), (F(1), Y(.80))], fill=ln, width=8); pesponto(d, [(F(-1), Y(.785)), (F(0), Y(.82)), (F(1), Y(.785))], dt, 6, 18)
        for l in (-1, 1): vinco(d, X, Y, l, .52, -.08, es, 28); vinco(d, X, Y, l, .16, .05, es, 26); vinco(d, B, Y, l, .20, -.06, es, 28); vinco(d, B, Y, l, .66, -.05, es, 24)
        P = [(X(-.50), Y(.80)), (X(.50), Y(.80)), (X(.62), Y(.52)), (X(.60), Y(0)), (X(-.60), Y(0)), (X(-.62), Y(.52))]; d.polygon([(a+10, b+8) for a, b in P], fill=ln); d.polygon(P, fill=couro); d.line(P+P[:1], fill=mul(couro, .45), width=10, joint='curve'); pesponto(d, [(X(a*.90), Y(.40+(v-.40)*.93)) for a, v in ((-.60, .02), (-.62, .52), (-.50, .80), (.50, .80), (.62, .52), (.60, .02))], dt, 7, 20); mancha(d, [(X(-.40), Y(.70)), (X(-.05), Y(.74)), (X(-.12), Y(.55)), (X(-.42), Y(.50))], mul(couro, 1.22)); graxa(d, X(.30), Y(.20), 64, mul(couro, .55)); graxa(d, X(-.34), Y(.12), 40, mul(couro, .62), 8)
        [d.polygon([(X(l*.50), Y(.80)), (X(l*.30), Y(.80)), (X(l*.46), Y(1)), (X(l*.70), Y(1))], fill=mul(couro, .82), outline=mul(couro, .40)) for l in (-1, 1)]; [d.ellipse((X(l*.41)-24, Y(.785)-24, X(l*.41)+24, Y(.785)+24), fill='#d9b25a', outline='#3a2418', width=7) for l in (-1, 1)]
        d.rounded_rectangle((X(-.42), Y(.46), X(.42), Y(.18)), 22, fill=mul(couro, .86), outline=mul(couro, .42), width=9); d.line((X(0), Y(.46), X(0), Y(.18)), fill=mul(couro, .42), width=8); pesponto(d, [(X(-.38), Y(.43)), (X(.38), Y(.43))], dt, 6, 18)   # bolso com giz e lápis
        for x, a, k in ((-.30, .13, '#efe9da'), (-.21, .10, '#d8b23a'), (-.12, .15, '#c43a2e')): d.rounded_rectangle((X(x), Y(.46+a), X(x+.065), Y(.45)), 8, fill=k, outline=SUJO, width=5)
        remendo(d, X(.60), Y(.42), X(.96), Y(.18), '#3f7f86'); remendo(d, X(-.98), Y(.60), X(-.70), Y(.40), '#d8a936', '#3a2418'); chapa(d, X(.08), Y(.72), X(.40), Y(.56))
        faixa(d, B(-1), Y(.335), B(1), Y(.255)); [faixa(d, B(l*.62), Y(1), B(l*.80), Y(.335)) for l in (-1, 1)]; estencil(d, B(0), Y(.71), 'DOCA', 146, '#f4ead0', .22); estencil(d, B(0), Y(.485), '9', 330, '#f4ead0', .24, 4); remendo(d, B(.30), Y(.215), B(-.12), Y(.04), couro); remendo(d, B(-.52), Y(.20), B(-.86), Y(.06), '#3f7f86')
    return f
def manga_solda(couro='#7b4a2b', dt='#f0dcae', remenda='#3f7f86', fita=True):
    """v=0 no ombro, v=1 no punho: lona em cima, manga de couro de soldador do cotovelo para baixo, fechada com tiras"""
    def f(d, X, B, Y, c):
        es, ln = mul(c, .68), mul(c, .40); riscos(d, 900, 1800, mul(c, .88), 50)
        if fita: faixa(d, 0, Y(.275), 900, Y(.205))
        for F in (X, B): [vinco(d, F, Y, l, v, e, es) for l, v, e in ((-1, .40, .030), (1, .36, -.025), (-1, .14, .02))]
        if remenda: remendo(d, X(-.45), Y(.40), X(.40), Y(.29), remenda)
        d.rectangle((0, Y(1), 900, Y(.53)), fill=couro); d.rectangle((0, Y(.56), 900, Y(.525)), fill=mul(couro, .72)); d.line((0, Y(.525), 900, Y(.525)), fill=mul(couro, .36), width=9); pesponto(d, [(0, Y(.575)), (450, Y(.575)), (900, Y(.575))], dt, 6, 18); riscos(d, 900, 800, mul(couro, .80), 34, 9)
        for v in (.66, .80): d.rectangle((0, Y(v)-19, 900, Y(v)+19), fill=mul(couro, .58)); d.line((0, Y(v)+19, 900, Y(v)+19), fill=mul(couro, .32), width=6); [(d.rounded_rectangle((F(0)-30, Y(v)-29, F(0)+30, Y(v)+29), 8, fill='#c9b27a', outline='#2e1f18', width=7), d.rectangle((F(0)-13, Y(v)-12, F(0)+13, Y(v)+12), fill=mul(couro, .5))) for F in (X, B)]
        graxa(d, B(.2), Y(.90), 46, mul(couro, .55))
    return f
def calca_carga(couro='#7b4a2b', dt='#e0a04a', fita=False, zeb=False, remenda='#a8562a'):
    """v=0 no quadril, v=1 no tornozelo"""
    def f(d, X, B, Y, c):
        es, ln, cl = mul(c, .64), mul(c, .42), mul(c, 1.20); riscos(d, 900, 1800, mul(c, .84), 60); riscos(d, 900, 1800, cl, 34, 7)
        for F in (X, B): [vinco(d, F, Y, l, v, e, es) for l, v, e in ((-1, .455, .026), (1, .46, .020), (-1, .555, -.022), (1, .54, -.018), (-1, .10, .050), (1, .12, .040), (-1, .80, .02))]; [pesponto(d, [(F(q), Y(0)), (F(q), Y(1))], dt, 6, 20) for q in (.86, .74)]
        for F in (X, B): x0, x1 = sorted((F(1.), F(.40))); d.rounded_rectangle((x0, Y(.225), x1, Y(.105)), 14, fill=mul(c, .88), outline=ln, width=8); d.rectangle((x0, Y(.142), x1, Y(.095)), fill=mul(c, 1.14)); d.line((x0, Y(.142), x1, Y(.142)), fill=ln, width=8); x = (x0+x1)/2; d.ellipse((x-13, Y(.128)-13, x+13, Y(.128)+13), fill='#c9b27a', outline=ln, width=5)
        P = [(X(-.62), Y(.42)), (X(.52), Y(.42)), (X(.56), Y(.60)), (X(-.60), Y(.60))]; couro and (d.polygon(P, fill=couro), d.line(P+P[:1], fill=mul(couro, .42), width=9, joint='curve'), pesponto(d, [(X(a*.88), Y(.51+(v-.51)*.84)) for a, v in ((-.62, .42), (.52, .42), (.56, .60), (-.60, .60), (-.62, .42))], dt, 7, 20))
        if remenda: remendo(d, B(-.45), Y(.30), B(.30), Y(.17), remenda); remendo(d, X(-.7), Y(.76), X(-.05), Y(.67), '#4c6f78')
        if fita: faixa(d, 0, Y(.70), 900, Y(.635)); faixa(d, 0, Y(.79), 900, Y(.735))
        if zeb: zebra(d, 0, Y(.72), 900, Y(.66))
        graxa(d, X(.34), Y(.22), 40, es); graxa(d, B(.1), Y(.60), 50, es, 6)
    return f
def macacao(fio='#f0c23a', costas='G-9'):
    """GUINDASTEIRA: macacão com zíper, fita refletiva em X nas costas e número do guindaste"""
    def f(d, X, B, Y, c):
        es, ln = mul(c, .66), mul(c, .38); riscos(d, 1400, 1400, mul(c, .88), 60); riscos(d, 1400, 1400, mul(c, 1.16), 40, 8)
        for l in (-1, 1): vinco(d, X, Y, l, .50, -.08, es, 28); vinco(d, X, Y, l, .14, .05, es, 26); vinco(d, B, Y, l, .22, -.06, es, 28)
        faixa(d, 0, Y(.335), 1400, Y(.265)); [faixa(d, X(l*.60), Y(1), X(l*.78), Y(.335)) for l in (-1, 1)]
        for l in (-1, 1): d.polygon([(X(l*.04), Y(.80)), (X(l*.34), Y(1)), (X(l*.56), Y(1)), (X(l*.42), Y(.80)), (X(l*.16), Y(.70))], fill=mul(c, .80), outline=ln)   # gola aberta
        d.rectangle((X(-.040), Y(.78), X(.040), Y(0)), fill=ln); [d.rectangle((X(-.030 if i % 2 else 0), Y(.78-i*.0125), X(0 if i % 2 else .030), Y(.78-i*.0125-.007)), fill='#d9c07a') for i in range(62)]; d.rounded_rectangle((X(-.03), Y(.76), X(.03), Y(.68)), 9, fill='#d9c07a', outline=ln, width=5)
        x0, x1 = X(.12), X(.52); d.rounded_rectangle((x0, Y(.62), x1, Y(.40)), 14, fill=mul(c, .84), outline=ln, width=8); d.rectangle((x0, Y(.62), x1, Y(.565)), fill=mul(c, 1.12)); d.line((x0, Y(.565), x1, Y(.565)), fill=ln, width=8); d.rounded_rectangle((X(-.52), Y(.60), X(-.12), Y(.50)), 10, fill='#efe6cc', outline=ln, width=7); estencil(d, X(-.32), Y(.55), 'LIA', 88, '#2a2230', .05)
        P = [(X(.34+a*.62), Y(.49+b*.62)) for a, b in ((.05, .13), (-.16, .0), (-.02, .0), (-.08, -.12), (.16, .03), (.02, .03))]; d.polygon(P, fill=fio); d.line(P+P[:1], fill=ln, width=7, joint='curve'); remendo(d, X(-.96), Y(.22), X(-.62), Y(.06), '#c8623a'); remendo(d, X(.55), Y(.20), X(.90), Y(.05), '#8a8f9c')
        [d.polygon([(B(l*.80), Y(1)), (B(l*.60), Y(1)), (B(-l*.80), Y(.335)), (B(-l*.60), Y(.335))], fill='#e6e4d6', outline='#8a7a3a') for l in (-1, 1)]; estencil(d, B(0), Y(.13), costas, 120, fio, .20, 6)
    return f
def peito_docas(dt='#c9ccd8'):
    """CHEFE DAS DOCAS: lona de contêiner canelada, placas parafusadas, ombro de couro"""
    def f(d, X, B, Y, c):
        es, cl, me = mul(c, .60), '#a4a9b8', '#7d8294'; [d.rectangle((x, 0, x+22, 1400), fill=mul(c, .84)) for x in range(0, 1400, 64)]; [d.line((x+22, 0, x+22, 1400), fill=es, width=5) for x in range(0, 1400, 64)]
        for F in (X, B): d.polygon([(F(-1), Y(1)), (F(1), Y(1)), (F(1), Y(.84)), (F(0), Y(.80)), (F(-1), Y(.84))], fill='#4a3040'); pesponto(d, [(F(-1), Y(.855)), (F(0), Y(.815)), (F(1), Y(.855))], dt, 7, 20)
        for a, b, e, h, k in ((-.70, .50, -.05, .78, me), (.05, .50, .70, .78, cl), (-.62, .20, -.04, .46, cl), (.04, .18, .64, .46, me)): chapa(d, X(a), Y(h), X(e), Y(b), k)
        estencil(d, X(.36), Y(.64), '9', 190, '#e8b52c', .25, 5); zebra(d, X(-.62), Y(.17), X(.64), Y(.10)); chapa(d, B(.62), Y(.80), B(-.62), Y(.44), me); estencil(d, B(0), Y(.525), 'CHEFE', 124, '#f0e6cc', .24, 9); zebra(d, B(.62), Y(.38), B(-.62), Y(.31))
    return f
def colete_rua(cor2='#e8b52c', txt='CAIS', pano='#efe0c0'):
    """gente da rua: camisa de saco e colete refletivo remendado"""
    def f(d, X, B, Y, c):
        ln = mul(cor2, .40); riscos(d, 1400, 1400, mul(c, .86), 70)
        for F in (X, B): d.polygon([(F(-1), Y(1)), (F(-.34), Y(1)), (F(-.16), Y(.45)), (F(-.16), Y(.06)), (F(-1), Y(.06))], fill=cor2, outline=ln); d.polygon([(F(1), Y(1)), (F(.34), Y(1)), (F(.16), Y(.45)), (F(.16), Y(.06)), (F(1), Y(.06))], fill=cor2, outline=ln)
        d.rectangle((min(B(-1), B(1)), Y(1), max(B(-1), B(1)), Y(.06)), fill=cor2); [faixa(d, F(-1), Y(v), F(1), Y(v-.07), mul(cor2, .7)) for F in (X, B) for v in (.52, .28)]; [d.rectangle((X(-.16), Y(v), X(.16), Y(v-.07)), fill=c) for v in (.52, .28)]; estencil(d, B(0), Y(.72), txt, 210, '#2a2230', .24, 3); remendo(d, X(-.92), Y(.80), X(-.56), Y(.60), '#c8623a'); remendo(d, X(.50), Y(.24), X(.86), Y(.08), '#4c6f78'); graxa(d, X(.05), Y(.36), 60, mul(c, .7))
    return f
def avental(couro='#6e4630'):
    """soldadora e feirante: avental de couro por cima da camisa, tiras em X nas costas"""
    def f(d, X, B, Y, c):
        riscos(d, 1400, 1400, mul(c, .84), 70); P = [(X(-.44), Y(.86)), (X(.44), Y(.86)), (X(.74), Y(.50)), (X(.80), Y(0)), (X(-.80), Y(0)), (X(-.74), Y(.50))]; d.polygon(P, fill=couro); d.line(P+P[:1], fill=mul(couro, .4), width=11, joint='curve'); pesponto(d, [(X(a*.92), Y(.42+(v-.42)*.94)) for a, v in ((-.80, .0), (-.74, .50), (-.44, .86), (.44, .86), (.74, .50), (.80, .0))], '#f0dcae', 7, 20)
        [d.polygon([(X(l*.44), Y(.86)), (X(l*.26), Y(.86)), (X(l*.42), Y(1)), (X(l*.64), Y(1))], fill=mul(couro, .8)) for l in (-1, 1)]; d.rounded_rectangle((X(-.46), Y(.42), X(.46), Y(.12)), 20, fill=mul(couro, .84), outline=mul(couro, .4), width=9); chapa(d, X(-.28), Y(.76), X(.28), Y(.54)); remendo(d, X(.10), Y(.36), X(.40), Y(.16), '#c8a23a'); graxa(d, X(-.25), Y(.26), 60, mul(couro, .5))
        [d.polygon([(B(l*.62), Y(1)), (B(l*.42), Y(1)), (B(-l*.82), Y(.22)), (B(-l*.62), Y(.22))], fill=couro, outline=mul(couro, .4)) for l in (-1, 1)]; d.rectangle((min(B(-1), B(1)), Y(.24), max(B(-1), B(1)), Y(.14)), fill=mul(couro, .85))
    return f
def couro_cinto(c, dt='#f0dcae'):
    def f(d, w, h): d.rectangle((0, 0, w, h), fill=c); pesponto(d, [(0, h*.16), (w*.5, h*.16), (w, h*.16)], dt, 6, 20); pesponto(d, [(0, h*.84), (w*.5, h*.84), (w, h*.84)], dt, 6, 20); [d.ellipse((x-7, h*.5-7, x+7, h*.5+7), fill=mul(c, .35)) for x in range(20, w, 52)]
    return f
# ---------- corpo: bota de pneu, cinto de couro e peças que seguem a pose ----------
class Morador(Heroi):
    """kit = [função(s) -> mover(p, G)]; G tem ombro, cotovelo, mão, joelho e tornozelo de cada lado (listas E, D). graxa = [(x, z, r)] manchas no rosto"""
    leve = 1   # gente de fundo: textura menor (menos memória)
    def __init__(s, nome, kit=(), cinto='#4a2e20', bota='#5d3a26', biqueira='#9aa0ac', cano=.150, graxa=(), **q):
        s.cinto_, s.bota_, s.biq_, s.cano_, s.graxa_ = cinto, bota, biqueira, cano, graxa; q.setdefault('roupa', {}); q['roupa'].setdefault('pe', bota); q['roupa'].setdefault('barra', bota); super().__init__(nome, **q)
        f = couro_cinto(bota); s.cn = [s.peca('cn%d' % i, bota, 14, 30, 2.8, f=lambda d, w, h: (f(d, w, h), [d.rectangle((0, h*v-20, w, h*v+20), fill=mul(bota, .58)) for v in (.30, .68)], [d.rounded_rectangle((w*u-26, h*v-30, w*u+26, h*v+30), 7, fill='#c9b27a', outline='#2e1f18', width=6) for v in (.30, .68) for u in (.25, .10)]), tam=(1024, 512)) for i in (0, 1)]; s.fiv = s.peca('fiv', '#c9a24a', 4, 6, 3., esp=.003); s.fiv2 = s.peca('fiv2', '#3a2a22', 4, 14, 2., tr=False); s.kit = [k(s) for k in kit]
    def peca(s, n, cor, seg=16, lados=20, quina=2.6, f=None, tam=(512, 512), pai=None, tr=True, esp=.0036, sombra='#b8b0d0'):
        """peça de roupa com material próprio; pai=s.cb prende na cabeça; f(d, w, h) pinta"""
        k = s.nome+'_'+n; m = bpy.data.materials.get(k) or chapado(k, cor, pil_img(k, folha(cor, *tam, f)) if f else None, sombra, macio=.03); return Peca(k, m, s.mt if tr else None, seg, lados, quina, esp, pai or s.raiz)
    def desenha_rosto(s, *a, **q):
        im = super().desenha_rosto(*a, **q)
        if s.graxa_:
            W = im.width; m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
            for x, z, r in s.graxa_: linha(d, [(W/2+(x-r)*W/2, W/2-(z-r*.4)*W/2), (W/2+x*W/2, W/2-(z+r*.1)*W/2), (W/2+(x+r)*W/2, W/2-(z+r*.5)*W/2)], 165, W*r*.32); linha(d, [(W/2+(x-r*.5)*W/2, W/2-(z-r*.75)*W/2), (W/2+(x+r*.7)*W/2, W/2-(z-r*.15)*W/2)], 130, W*r*.20)
            im = Image.composite(Image.new('RGB', im.size, '#3a2a30'), im, m)
        return im.resize((im.width//s.leve,)*2, Image.LANCZOS) if s.leve > 1 else im
    def alivia(s, k=3):
        """encolhe as texturas de quem só aparece ao fundo"""
        s.leve = k; V_ = set()
        for o in s.raiz.children_recursive:
            for m in (o.data.materials if o.type == 'MESH' else ()):
                for n in (m.node_tree.nodes if m else ()):
                    if n.type == 'TEX_IMAGE' and n.image and n.image.name not in V_ and n.image.size[0] > 256: i = n.image; V_.add(i.name); w, h = i.size; i.scale(max(128, w//k), max(128, h//k)); i.pack()
        return s
    def _canelado(s, k, c, risca=True, lados=30, seg=8):
        if k == 'cos': c = s.cinto_
        elif k[:2] == 'ba': c = s.bota_
        elif s.rp.get('punho_liso') is None: return super()._canelado(k, c, risca, lados, seg)
        return Peca(s.nome+k, s._pano(k, c, folha(c, 1024, 128, couro_cinto(c))), s.mt, seg, lados, 2.8, .0045, s.raiz)
    def _pe(s, M, i):
        """bota: solado de pneu com gomos, biqueira de aço, cano, língua e cadarço grosso"""
        n, mt = s.nome, s.mt; c = s.bota_; bo = '#2b2731'; mf = bpy.data.materials.get('traco_f2') or tinta('traco_f2', '#33223c'); p = lambda k, cor, *a, tr=mt, e=.0034, im=None: Peca(n+k+str(i), bpy.data.materials.get(n+k) or chapado(n+k, cor, im and pil_img(n+k, im), '#b8b4d0'), tr, *a, e, M)
        def gomo(d, w, h): [d.rectangle((0, y, w, y+h*.045), fill='#4d4857') for y in np.arange(0, h, h*.085)]
        p('so', bo, 24, 28, 3.2, im=folha(bo, 512, 1024, gomo)).mover([(0, .064, .017), (0, 0, .017), (0, -.075, .017), (0, -.166, .020)], [(.046, .018), (.052, .018), (.060, .018), (.050, .017)], (0, 0, 1), .80)
        [p('gm%d_' % k, bo, 3, 10, 5., tr=None).mover([(q*.052, y, .012), (q*.0625, y, .012)], [(.010, .0105)]*2, (0, 0, 1), .95) for k, (q, y) in enumerate((q, y) for q in (-1, 1) for y in (-.125, -.085, -.045, -.005, .035))]
        p('cab_', c, 18, 28, 2.5).mover([(0, .054, .058), (0, .0, .068), (0, -.066, .055), (0, -.130, .044)], [(.040, .038), (.046, .048), (.051, .036), (.047, .023)], (0, 0, 1), .78)
        p('cano', c, 10, 26, 2.5).mover([(0, .014, .056), (0, .013, .086), (0, .014, .118)], [(.045, .048), (.045, .047), (.048, .051)], (0, -1, 0), .92)
        p('biq', s.biq_, 14, 26, 2.4).mover([(0, -.092, .042), (0, -.134, .043), (0, -.166, .035)], [(.0535, .027), (.0520, .026), (.039, .015)], (0, 0, 1), .82); [p('reb%d_' % q, mul_hex(s.biq_, 1.35), 3, 10, 2., tr=mf, e=.0014).mover([(q*.032, -.100, .066), (q*.032, -.100, .072)], [(.006, .006)]*2, (0, -1, 0), .9) for q in (-1, 1)]
        p('ling', mul_hex(c, .78), 12, 18, 2.6, tr=mf, e=.0020).mover([(0, -.086, .076), (0, -.052, .096), (0, -.038, .140)], [(.022, .007), (.023, .008), (.025, .008)], (0, -.7, .7), .8)
        for k in range(4): y, z = -.086+.0165*k, .0830+.0130*k; p('cad%d_' % k, '#d8c08a', 10, 8, 2, tr=mf, e=.0018).mover([(-.030, y+.008, z-.006), (0, y-.003, z+.007), (.030, y+.008, z-.006)], [(.0062, .0044)]*2, (0, -.6, .8), .7)
        return M
    def pose(s, **q):
        super().pose(**q); p = {**PADRAO, **q}; L, Q = s.L, s.Q; G = dict(om=[], co=[], ma=[], an=list(s.anca), jo=[], tz=[], fr=Q@V((0, -1, 0)), fc=[], pn=V(p['pano']))
        for i, c in enumerate('ED'):
            l = -1 if i == 0 else 1; om = L(l*s.fo.get('ombro', .142), -.006, .398); j, mao = junta(om, V(p['mao'+c]), .276, .258, Q@V(p['cot'+c])); G['om'].append(om); G['co'].append(j); G['ma'].append(mao); Rp = Matrix.Rotation(p['virap'+c], 3, 'Z')@Matrix.Rotation(p['bico'+c], 3, 'X'); tz = s.pes[i].location+Rp@V((0, .012, .075)); jo = s.anca[i]+s.coxa[i]*.39; G['jo'].append(jo); G['tz'].append(tz); ei = (tz-s.anca[i]).normalized(); d = (tz-jo).normalized(); m = jo-(s.anca[i]+tz)/2; fw = (m if m.length > .03 else V((l*.10, -1, 0))); fw = (fw-ei*fw.dot(ei)).normalized(); G['fc'].append(fw)
            s.cn[i].mover([tz-d*s.cano_, tz-d*(s.cano_*.62), tz-d*.035, tz+d*.004], [(.0585, .0590), (.0560, .0565), (.0520, .0530), (.0505, .0515)], (l*.06, -1, 0), .92, eixo=p.get('eixoP'+c)); s.bar[i].mover([tz-d*(s.cano_+.014), tz-d*(s.cano_-.006)], [(.0615, .0620)]*2, (l*.06, -1, 0), .9, eixo=p.get('eixoP'+c))
        s.cos.mover([L(0, 0, z) for z in (-.040, -.012, .020)], [(.1575, .0925), (.1590, .0935), (.1580, .0925)], G['fr'], .92); s.fiv.mover([L(0, -.098, -.036), L(0, -.099, -.012), L(0, -.098, .014)], [(.030, .008)]*3, G['fr'], .95); s.fiv2.mover([L(0, -.104, -.027), L(0, -.105, .004)], [(.017, .006)]*2, G['fr'], .95)
        for k in s.kit: k(p, G)
        return s
def mul_hex(c, k): return M2.hexa(mul(c, k))
def anel(c, u, v, r, n=25, r2=None, a0=0., a1=2*math.pi): return [c+u*math.cos(a)*r+v*math.sin(a)*(r2 or r) for a in np.linspace(a0, a1, n)]
def pneu_(d, w, h):
    [d.polygon([(0, y), (w*.5, y+h*.018), (w, y), (w, y+h*.022), (w*.5, y+h*.040), (0, y+h*.022)], fill='#514b5c') for y in np.arange(0, h, h*.062)]; [d.line((x, 0, x, h), fill='#1d1923', width=9) for x in (w*.18, w*.32, w*.68, w*.82)]
def ombreira(lado='D', cor='#322d3a', n=3, f=pneu_, larg=.036, fivela=True, grande=1.):
    """tiras de pneu cortado por cima do ombro, presas por uma correia que cruza o peito"""
    def cria(s):
        i = 0 if lado == 'E' else 1; l = -1 if i == 0 else 1; T = [s.peca('omb%s%d' % (lado, k), cor, 26, 18, 3.4, f=f, tam=(256, 1024)) for k in range(n)]; co = [s.peca('corr%s%d' % (lado, k), '#4a2e20', 22, 10, 3., esp=.0026) for k in (0, 1)] if fivela else None; rb = [s.peca('orb%s%d' % (lado, k), '#d9b25a', 3, 10, 2., esp=.0018) for k in range(2*n)]
        def m(p, G):
            d = (G['co'][i]-G['om'][i]).normalized(); q = s.Q@V((l, 0, .55)); q = q-d*q.dot(d); q = q.normalized() if q.length > .1 else s.Q@V((0, 0, 1)); w = d.cross(q).normalized()
            for k, t in enumerate(T):
                c = G['om'][i]+d*(-.020+.046*k*grande); r = (.0715-.0042*k)*grande; P = [c+(q*math.cos(a)+w*math.sin(a))*r for a in np.linspace(-1.75, 1.75, 15)]; t.mover(P, [(.0070, larg*grande*.62), (.0088, larg*grande*.80), (.0070, larg*grande*.62)], d, .75)
                for h, sg in enumerate((-1, 1)): a = sg*1.50; o = q*math.cos(a)+w*math.sin(a); b = c+o*(r+.006); rb[2*k+h].mover([b, b+o*.006], [(.0075, .0075)]*2, d, .9)
            if co: # frente e costas: a face larga da correia fica sempre encostada no corpo
                for k, sg in enumerate((-1, 1)): y = .099 if sg < 0 else .100; co[k].mover([s.L(l*.104, sg*.020, .468), s.L(l*.098, sg*(y-.012), .400), s.L(l*.040, sg*y, .285), s.L(-l*.050, sg*y, .150), s.L(-l*.128, sg*(y-.012), .025)], [(.0145, .0048)]*2, s.Q@V((0, sg, .25)), .95)
        return m
    return cria
def joelheira(cor='#322d3a', lados='ED', f=pneu_):
    def cria(s):
        T = {c: (s.peca('joe'+c, cor, 14, 24, 2.6, f=f, tam=(512, 512)), s.peca('jot'+c, '#4a2e20', 22, 10, 3., esp=.0026)) for c in lados}
        def m(p, G):
            for c, (a, b) in T.items(): i = 'ED'.index(c); an, jo, tz, fw = G['an'][i], G['jo'][i], G['tz'][i], G['fc'][i]; u, v = (an-jo).normalized(), (tz-jo).normalized(); x = u.cross(fw).normalized(); a.mover([jo+u*.066+fw*.050, jo+u*.030+fw*.061, jo+fw*.063, jo+v*.030+fw*.060, jo+v*.064+fw*.048], [(.034, .010), (.049, .014), (.053, .016), (.047, .013), (.030, .009)], fw, .7); ax = (v-u).normalized(); y = ax.cross(x).normalized(); b.mover(anel(jo+v*.004-fw*.002, x, y, .0645, 21), [(.0035, .011)]*2, ax, 1)
        return m
    return cria
def oculos(lente='#1f6a56', aro='#b98a3a', el=36., r=.0430, tira='#3a2630', testa=1.205):
    """óculos de solda na testa: dois faróis pequenos com tira de borracha"""
    def cria(s):
        C = s.cb; t = s.peca('oct', tira, 60, 10, 3.2, pai=C, esp=.0030); t.mover([_dir(a, mix(-2, el-1, (.5+.5*math.cos(math.radians(a)))**1.3))*R*(1.185+.02*abs(math.sin(math.radians(a)))) for a in np.linspace(-180, 180, 37)], [(.0055, .0190)]*2, (0, .35, 1), 1)
        for l in (-1, 1):
            b = _dir(l*15.5, el)*R*testa; d = _dir(l*9, el*.55); f = (0, 0, 1); s.peca('oca%d' % l, aro, 8, 26, 2., pai=C).mover([b-d*.012, b+d*.012, b+d*.026], [(r, r), (r, r), (r*.96, r*.96)], f, .94); s.peca('ocb%d' % l, '#241d28', 4, 24, 2., pai=C, tr=False).mover([b+d*.022, b+d*.0275], [(r*.80, r*.80)]*2, f, .98); s.peca('ocl%d' % l, lente, 6, 24, 2., pai=C, tr=False, sombra='#8fb0a8').mover([b+d*.024, b+d*.0335], [(r*.72, r*.72), (r*.60, r*.60)], f, .9); q = d.cross(V((0, 0, 1))).normalized(); u = q.cross(d); h = b+d*.036; s.peca('och%d' % l, '#e8fff6', 8, 8, 2., pai=C, tr=False).mover([h-q*r*.34+u*r*.05, h-q*r*.18+u*r*.30, h+q*r*.06+u*r*.40], [(.0010, .0014), (.0040, .0020), (.0010, .0014)], d, .8)
            s.peca('ocp%d' % l, aro, 6, 14, 2.4, pai=C).mover([_dir(l*30, el-1)*R*1.195, _dir(l*38, el-3)*R*1.200], [(.010, .014)]*2, (0, 0, 1), .9)
        a, b = [_dir(l*3.0, el)*R*(testa+.05) for l in (-1, 1)]; s.peca('ocn', aro, 6, 12, 2.4, pai=C).mover([a, b], [(.007, .008)]*2, (0, 0, 1), .9); return lambda p, G: None
    return cria
def fone(cor='#e8742c', el=54.):
    """fone de operadora: arco na frente dos coques, concha grande e microfone na boca"""
    def cria(s):
        C = s.cb; e = math.radians(el); up = V((0, -math.cos(e), math.sin(e))); P = [(V((math.sin(a), 0, 0))+up*math.cos(a))*R*1.205 for a in np.linspace(-1.62, 1.62, 25)]; s.peca('foa', '#2b2731', 40, 12, 3., pai=C).mover(P, [(.006, .013)]*2, V((0, -math.sin(e), -math.cos(e))), .9)
        for l in (-1, 1):
            b = V((l*R*1.06, -.004, -R*.02)); d = V((l, 0, 0)); s.peca('fob%d' % l, '#2b2731', 6, 26, 2.2, pai=C).mover([b-d*.012, b+d*.020], [(.050, .057)]*2, (0, -1, 0), .9); s.peca('foc%d' % l, cor, 8, 26, 2.3, pai=C).mover([b+d*.016, b+d*.034, b+d*.046], [(.045, .052), (.043, .050), (.030, .036)], (0, -1, 0), .8); s.peca('foe%d' % l, '#f4e2b8', 4, 16, 2., pai=C, tr=False).mover([b+d*.044, b+d*.0485], [(.017, .019)]*2, (0, -1, 0), .95)
        s.peca('fom', '#2b2731', 18, 8, 2., pai=C, esp=.0024).mover([(-R*1.12, -.030, -R*.20), (-R*1.03, -.120, -R*.52), (-R*.66, -R*.88, -R*.62)], [(.0042, .0042)]*2, (0, 0, 1), .8); s.peca('fon', '#3a3442', 8, 12, 2.2, pai=C, esp=.0024).mover([(-R*.70, -R*.86, -R*.62), (-R*.50, -R*.99, -R*.62)], [(.014, .012)]*2, (0, 0, 1), .7); return lambda p, G: None
    return cria
def cinto_ferramentas(couro='#6b4028', itens=('bolsaE', 'chave', 'arame')):
    """bolsas e ferramentas que balançam no quadril"""
    def bol(d, w, h): d.rectangle((0, 0, w, h*.44), fill=mul(couro, .80)); d.line((0, h*.44, w, h*.44), fill=mul(couro, .38), width=12); [d.ellipse((w*u-20, h*.36-20, w*u+20, h*.36+20), fill='#d9b25a', outline='#2e1f18', width=6) for u in (.25, .75)]; pesponto(d, [(0, h*.92), (w*.5, h*.92), (w, h*.92)], '#f0dcae', 7, 22)
    def cria(s):
        F = []
        for it in itens:
            if it[:5] == 'bolsa':
                l = -1 if it[5] == 'E' else 1; a = s.peca(it, couro, 12, 24, 3.6, f=lambda d, w, h: (d.rectangle((0, 0, w, h), fill=couro), bol(d, w, h))); f2 = [s.peca(it+'f%d' % k, c, 5, 10, 2.6, esp=.0026) for k, c in enumerate(('#c43a2e', '#c9b27a'))]
                def m(p, G, l=l, a=a, f2=f2): v = G['pn']*.25; o = s.Q@V((l*.86, -.50, 0)); t = s.L(l*.148, -.062, -.018); a.mover([t+o*.018, t+o*.026+V((0, 0, -.050))+v*.4, t+o*.024+V((0, 0, -.112))+v], [(.046, .022), (.050, .027), (.043, .022)], o, .85); [f.mover([t+o*.018+s.Q@V((0, dx, -.01)), t+o*.018+s.Q@V((0, dx, .040))], [(.008, .008)]*2, o, .9) for f, dx in zip(f2, (-.018, .016))]
            elif it == 'chave':
                a = s.peca('chv', '#aab0bc', 14, 12, 3., esp=.0028); b = s.peca('chb', '#aab0bc', 16, 10, 2.6, esp=.0028); c = s.peca('chl', '#4a2e20', 12, 8, 3., esp=.0024)
                def m(p, G): v = G['pn']*.6; o = s.Q@V((.96, -.1, 0)); y = s.Q@V((0, -1, 0)); t = s.L(.170, -.030, -.040); f = t+V((0, 0, -.165))+v; ax = (f-t).normalized(); a.mover([t, f], [(.0095, .005), (.0110, .006)], o, .9); k = f+ax*.016; w = ax.cross(o).normalized(); b.mover([k+(w*math.sin(q)-ax*math.cos(q))*.021 for q in np.linspace(-2.45, 2.45, 13)], [(.0095, .0065)]*2, o, .75); c.mover([s.L(.160, -.050, -.02), t+o*.012+V((0, 0, -.030)), s.L(.166, -.008, -.02)], [(.004, .009)]*2, o, .9)
            elif it == 'arame':
                a = s.peca('arm', '#c9743a', 40, 10, 2.2, f=lambda d, w, h: [d.line((0, y, w, y+40), fill='#7a3c1c', width=9) for y in range(-40, h, 30)], tam=(256, 1024)); b = s.peca('arb', '#4a2e20', 10, 8, 3., esp=.0024)
                def m(p, G): v = G['pn']*.4; o = s.Q@V((-.55, .82, 0)); t = s.L(-.108, .098, -.030); x = o.cross(V((0, 0, 1))).normalized(); c = t+V((0, 0, -.062))+v+o*.022; a.mover(anel(c, x, V((0, 0, 1)), .050, 27), [(.0145, .0155)]*2, o, 1); b.mover([t+V((0, 0, .02))+o*.012, c+V((0, 0, .044))+o*.018, c+V((0, 0, .026))], [(.009, .004)]*2, o, .8)
            elif it == 'controle':
                def bot(d, w, h): [d.ellipse((w*.25-46, h*v-46, w*.25+46, h*v+46), fill=c, outline='#2a2230', width=10) for v, c in ((.24, '#d8342a'), (.50, '#38a860'), (.76, '#2f6fd0'))]
                a = s.peca('ctr', '#e8b52c', 12, 22, 5., f=bot, tam=(1024, 640)); b = s.peca('ctc', '#2b2731', 26, 8, 2., esp=.0024)
                def m(p, G): v = G['pn']*.6; o = s.Q@V((.72, -.70, 0)); t = s.L(.150, -.070, -.030); f = t+o*.030+V((0, 0, -.058))+v*.4; g_ = f+V((0, 0, -.120))+v*.6; a.mover([f, g_], [(.034, .022)]*2, o, .92); b.mover([t, f+V((0, 0, .016)), f], [(.006, .006)]*2, o, .8)
            elif it == 'martelo':
                a = s.peca('mrc', '#a8703c', 14, 12, 2.4, esp=.0028); b = s.peca('mrf', '#8d93a0', 12, 14, 3.4, esp=.0032)
                def m(p, G): v = G['pn']*.6; o = s.Q@V((-.96, -.1, 0)); t = s.L(-.176, -.020, .012); f = t+V((0, 0, -.190))+v; a.mover([t+V((0, 0, .01)), f], [(.0095, .008), (.012, .010)], o, .9); y = s.Q@V((0, -1, 0)); b.mover([t-y*.045+V((0, 0, .022)), t+V((0, 0, .022)), t+y*.040+V((0, 0, .022))], [(.018, .016), (.014, .014), (.018, .017)], o, .85)
            F.append(m)
        return lambda p, G: [m(p, G) for m in F]
    return cria
def arnes(cor='#d8452e'):
    """arnês de altura: tiras nos ombros, no peito e nas coxas, com mosquetão"""
    def cria(s):
        tx = lambda d, w, h: [d.line((x, 0, x, h), fill='#f6d9a0', width=14) for x in (w*.12, w*.38, w*.62, w*.88)]; A = [s.peca('ar%d' % k, cor, 34, 10, 3.4, f=tx, tam=(256, 512), esp=.0028) for k in range(2)]; Pt = s.peca('arp', cor, 20, 10, 3.4, f=tx, tam=(256, 512), esp=.0028); Cx = [s.peca('arc%d' % k, cor, 30, 10, 3.4, f=tx, tam=(256, 512), esp=.0028) for k in range(2)]; mo = s.peca('mos', '#c9ccd6', 26, 8, 2., esp=.0022); fv = [s.peca('arf%d' % k, '#c9ccd6', 4, 12, 5., esp=.0024) for k in range(2)]
        def m(p, G):
            for k, l in enumerate((-1, 1)):
                A[k].mover([s.L(l*x, y, z) for x, y, z in ((.066, -.096, .015), (.080, -.098, .14), (.092, -.097, .28), (.096, -.088, .385), (.098, -.040, .452), (.098, .028, .456), (.092, .084, .385), (.066, .098, .24), (.050, .098, .015))], [(.0050, .0145)]*2, s.Q@V((1, 0, 0)), .95); fv[k].mover([s.L(l*.090, -.105, .235), s.L(l*.091, -.105, .265)], [(.021, .005)]*2, G['fr'], .95)
                a = s.coxa[k]; x = a.cross(V((0, -1, .01))).normalized(); y = a.cross(x).normalized(); Cx[k].mover(anel(G['an'][k]+a*.115, x, y, .0800, 25, .0785), [(.0045, .0130)]*2, a, 1)
            Pt.mover([s.L(x, y, .325) for x, y in ((-.092, -.099), (0, -.104), (.092, -.099))], [(.0130, .0050)]*2, s.Q@V((0, -1, 0)) if False else s.Q@V((0, -1, 0)), .95); c = s.L(0, -.118, .292)+G['pn']*.3; mo.mover(anel(c, s.Q@V((1, 0, 0)), s.Q@V((0, 0, 1)), .015, 17, .026), [(.0042, .0042)]*2, G['fr'], 1)
        return m
    return cria
def bateria(cor='#2f3442'):
    """bateria de caminhão nas costas; um cabo por braço leva a carga até o punho"""
    def cx(d, w, h):
        zebra(d, w*.5, h*.80, w, h*.92); d.rounded_rectangle((w*.56, h*.26, w*.94, h*.68), 24, fill='#e8b52c', outline='#1d1923', width=12); estencil(d, w*.75, h*.47, '12V', h*.26, '#2a2230', .02); d.rectangle((0, 0, w, h*.14), fill='#c43a2e'); d.line((0, h*.14, w, h*.14), fill='#1d1923', width=10)
    def cria(s):
        a = s.peca('bat', cor, 14, 34, 6., f=cx, tam=(1024, 640)); T = [s.peca('bt%d' % k, '#c9ccd6', 5, 14, 2.2) for k in (0, 1)]; Cb = [s.peca('bc%d' % k, c, 46, 10, 2., esp=.0028) for k, c in enumerate(('#d23428', '#2b2731'))]; g = [s.peca('bg%d' % k, c, 6, 12, 3.) for k, c in enumerate(('#d23428', '#2b2731'))]
        def m(p, G):
            a.mover([s.L(0, .138, .150), s.L(0, .138, .345)], [(.092, .044)]*2, s.Q@V((0, -1, 0)), .96)
            for k, l in enumerate((-1, 1)):
                t = s.L(l*.052, .138, .372); T[k].mover([s.L(l*.052, .138, .340), t], [(.016, .016)]*2, G['fr'], .9); g[k].mover([t-s.Q@V((0, 0, .012)), t+s.Q@V((0, 0, .012))], [(.020, .018)]*2, G['fr'], .9); om, co, ma = G['om'][k], G['co'][k], G['ma'][k]; d1, d2 = (co-om).normalized(), (ma-co).normalized(); q = s.Q@V((l*.35, .9, .15)); q1 = (q-d1*q.dot(d1)).normalized(); q2 = (q-d2*q.dot(d2)).normalized(); f = -G['pn']*.0; Cb[k].mover([t, t+s.Q@V((l*.030, .010, .045)), om+q1*.074+s.Q@V((0, 0, .030)), om.lerp(co, .55)+q1*.080, co+(q1+q2).normalized()*.078, co.lerp(ma, .50)+q2*.066, co.lerp(ma, .80)+q2*.046], [(.0085, .0085)]*2, s.Q@V((1, 0, 0)), .9)
        return m
    return cria
def bobina(cor='#d07a3a'):
    """bobina de cobre no antebraço: por ela o raio sai"""
    def cria(s):
        fio = lambda d, w, h: [(d.rectangle((0, y, w, y+h*.045), fill='#f0a860'), d.rectangle((0, y+h*.050, w, y+h*.075), fill='#6e3418')) for y in np.arange(0, h, h*.10)]; B_ = [s.peca('bob%d' % k, cor, 16, 24, 2.4, f=fio, tam=(256, 512)) for k in (0, 1)]; E_ = [[s.peca('boe%d%d' % (k, j), '#2b2731', 4, 24, 2.4) for j in (0, 1)] for k in (0, 1)]
        def m(p, G):
            for k in (0, 1): c, a = G['co'][k], G['ma'][k]; B_[k].mover([c.lerp(a, .46), c.lerp(a, .82)], [(.0545, .0500), (.0475, .0430)], G['fr'], .97); [E_[k][j].mover([c.lerp(a, u-.022), c.lerp(a, u+.022)], [(r_, r_*.93)]*2, G['fr'], .95) for j, (u, r_) in enumerate(((.45, .0590), (.83, .0520)))]
        return m
    return cria
def roda_ombro(lados='ED', calota='#b4b9c6'):
    """pneu de carrinho com calota em cada ombro"""
    def cria(s):
        T = {}
        for c in lados: T[c] = (s.peca('ro'+c, '#2b2731', 34, 14, 2.6, f=pneu_, tam=(256, 1024)), s.peca('rc'+c, calota, 8, 30, 2., f=lambda d, w, h: (d.rectangle((0, h*.62, w, h), fill='#8a8f9e'),)), [s.peca('rr%s%d' % (c, k), '#6d7282', 5, 10, 3., esp=.0024) for k in range(5)], s.peca('rm'+c, '#d8a13a', 5, 16, 2.))
        def m(p, G):
            for c, (t, k, ra, mi) in T.items():
                i = 'ED'.index(c); l = -1 if i == 0 else 1; d = (G['co'][i]-G['om'][i]).normalized(); q = s.Q@V((l*.80, -.10, .62)); q = (q-d*q.dot(d)*.55).normalized(); o = G['om'][i]+q*.052; x = q.cross(s.Q@V((0, -1, 0))).normalized(); y = q.cross(x).normalized(); t.mover(anel(o, x, y, .074, 33), [(.0235, .0270)]*2, q, 1); k.mover([o-q*.012, o+q*.014, o+q*.026], [(.062, .062), (.058, .058), (.030, .030)], x, .92); mi.mover([o+q*.020, o+q*.036], [(.017, .017), (.013, .013)], x, .9)
                for j, r_ in enumerate(ra): a = j/5*6.283+.3; v = x*math.cos(a)+y*math.sin(a); r_.mover([o+q*.024+v*.018, o+q*.018+v*.052], [(.0085, .005), (.0110, .005)], q, .8)
        return m
    return cria
def casaco_longo(cor='#4d3a7a', forro='#8a3440', comp=.50):
    """abas de lona que descem do cinto e atrasam com o vento; abertas na frente para a perna passar"""
    def cria(s):
        def pan(d, w, h): [d.rectangle((x, 0, x+w*.03, h), fill=mul(cor, .82)) for x in np.arange(0, w, w*.11)]; zebra(d, 0, h*.045, w, h*.105); d.rectangle((0, 0, w, h*.03), fill=mul(cor, .5)); remendo(d, w*.10, h*.45, w*.30, h*.60, '#3f7f86'); remendo(d, w*.62, h*.26, w*.84, h*.40, '#a8562a'); pesponto(d, [(0, h*.15), (w*.5, h*.15), (w, h*.15)], '#c9ccd8', 7, 22)
        A = (-128, -82, -38, 0, 38, 82, 128); T = [s.peca('aba%d' % k, cor, 20, 16, 4., f=pan, tam=(768, 1024)) for k in range(7)]
        def m(p, G):
            for t, a in zip(T, A):
                a_ = math.radians(a); o = s.Q@V((math.sin(a_), math.cos(a_)*.9, 0)).normalized(); b = s.L(.150*math.sin(a_), .088*math.cos(a_), -.020); i = 1 if a > 0 else 0; tr = V((0, 0, 0))
                for k in (0, 1): z = G['jo'][k]-b; h_ = z.dot(o); w_ = 1 if abs(a) < 20 or (a > 0) == (k == 1) else .25; tr += o*max(0, h_-.035)*.9*w_
                v = G['pn']; q = [b+o*(.012+.05*u+.055*u*u)+V((0, 0, -comp*u))+v*(1.6*u*u)+tr*min(1, u*1.6) for u in (0, .3, .62, 1.)]; t.mover(q, [(.056, .0060), (.066, .0065), (.076, .0065), (.082, .0060)], o, .9)
        return m
    return cria
def corrente(cor='#b9bdc9', n=15):
    """corrente grossa do ombro ao quadril"""
    def cria(s):
        T = [s.peca('elo%d' % k, cor if k % 2 else mul_hex(cor, .78), 16, 8, 2., esp=.0022) for k in range(n)]
        def m(p, G):
            C = spline([s.L(-.112, -.020, .458), s.L(-.092, -.106, .36), s.L(0, -.128, .20)+G['pn']*.2, s.L(.090, -.118, .10)+G['pn']*.2, s.L(.150, -.070, .010)], n)
            for k, t in enumerate(T): a, b = C[k], C[k+1]; d = (b-a).normalized(); o = G['fr'] if k % 2 else d.cross(G['fr']).normalized(); w = d.cross(o).normalized(); t.mover(anel((a+b)/2, d, w, .0235, 13, .0135), [(.0050, .0050)]*2, o, 1)
        return m
    return cria
def fivela_ima():
    """ímã em U no cinto, vermelho com ponta de aço"""
    def cria(s):
        a = s.peca('ima', '#d23428', 26, 12, 3.6); P = [s.peca('imp%d' % k, '#e4e6ee', 5, 12, 3.6) for k in (0, 1)]
        def m(p, G): y = -.122; a.mover([s.L(x, y, z) for x, z in ((-.036, -.034), (-.037, .010), (-.022, .044), (0, .054), (.022, .044), (.037, .010), (.036, -.034))], [(.0165, .012)]*2, G['fr'], .95); [q.mover([s.L(l*.036, y, -.030), s.L(l*.036, y, -.066)], [(.0172, .0125)]*2, G['fr'], .95) for q, l in zip(P, (-1, 1))]
        return m
    return cria
def gola_alta(cor='#4a3040', forro='#8a3440', alto=.050):
    def cria(s):
        a = s.peca('gol', cor, 34, 12, 3.2); b = s.peca('gof', forro, 34, 10, 3.2, tr=False)
        def m(p, G): an = np.linspace(-2.55, 2.55, 23); [t.mover([s.L((.092+k)*math.sin(q), .012+(.082+k)*math.cos(q), .488-.030*max(0, -math.cos(q))) for q in an], [(.0065, alto*.55), (.0065, alto), (.0065, alto*.55)] if k == 0 else [(.003, alto*.5), (.003, alto*.92), (.003, alto*.5)], s.Q@V((0, 0, 1)), .9) for t, k in ((a, 0), (b, -.0065))]
        return m
    return cria
def capacete(cor='#e8b52c', numero=True):
    """capacete de obra riscado"""
    def cria(s):
        C = s.cb; f = lambda d, w, h: (riscos(d, w, h, mul(cor, .72), 26), [d.rectangle((w*u-26, 0, w*u+26, h), fill=mul(cor, 1.18)) for u in (.25, .75)]); s.peca('cap', cor, 18, 44, 2., f=f, pai=C, esp=.005).mover([(0, .010, R*.42), (0, .012, R*.74), (0, .014, R*1.12), (0, .016, R*1.36)], [(R*1.23, R*1.25), (R*1.20, R*1.22), (R*.98, R*1.0), (R*.40, R*.42)], (0, -1, 0), .92); s.peca('cab', mul_hex(cor, .86), 5, 44, 2., pai=C).mover([(0, -.012, R*.40), (0, -.014, R*.47)], [(R*1.32, R*1.44)]*2, (0, -1, 0), .96); s.peca('caf', '#2b2731', 5, 16, 3., pai=C).mover([(0, -R*1.20, R*.72), (0, -R*1.34, R*.70)], [(.030, .026)]*2, (0, 0, 1), .9); s.peca('cal', '#fff2c0', 4, 16, 2., pai=C, tr=False, sombra=None).mover([(0, -R*1.335, R*.70), (0, -R*1.365, R*.695)], [(.021, .021)]*2, (0, 0, 1), .9); return lambda p, G: None
    return cria
def chapeu_calota(cor='#a87a4a'):
    """chapéu cônico feito de antena parabólica e lona"""
    def cria(s):
        C = s.cb; f = lambda d, w, h: ([d.line((x, 0, x, h), fill=mul(cor, .66), width=12) for x in np.arange(0, w, w/22)], d.rectangle((0, h*.86, w, h), fill='#c8452e')); s.peca('chp', cor, 16, 44, 2., f=f, pai=C, esp=.005).mover([(0, .004, R*.50), (0, .006, R*.70), (0, .008, R*1.05), (0, .010, R*1.42)], [(R*1.78, R*1.78), (R*1.45, R*1.45), (R*.86, R*.86), (R*.14, R*.14)], (0, -1, 0), .97); return lambda p, G: None
    return cria
def mascara_solda(cor='#4c5562'):
    """máscara de solda levantada em cima da cabeça, com chama pintada"""
    def cria(s):
        C = s.cb; f = lambda d, w, h: (d.rounded_rectangle((w*.13, h*.52, w*.37, h*.70), 14, fill='#173a34', outline='#c9ccd6', width=12), d.line((w*.16, h*.56, w*.24, h*.54), fill='#8fe0c8', width=10), zebra(d, 0, h*.84, w*.5, h*.95)); b = V((0, -R*.62, R*1.02)); d = V((0, -.62, .78)).normalized(); u = V((0, .78, .62)).normalized(); s.peca('msk', cor, 16, 40, 3.4, f=f, tam=(1024, 768), pai=C, esp=.005).mover([b-u*R*.10-d*.01, b+u*R*.30+d*.022, b+u*R*.80+d*.020, b+u*R*1.12-d*.012], [(R*.70, .030), (R*.82, .044), (R*.80, .044), (R*.60, .028)], d, .9); s.peca('mst', '#3a2630', 40, 10, 3., pai=C).mover([_dir(a, 30)*R*1.13 for a in np.linspace(-180, 180, 31)], [(.0045, .016)]*2, (0, 0, 1), 1); return lambda p, G: None
    return cria
def lenco_cabeca(cor='#c8452e'):
    def cria(s):
        C = s.cb; f = lambda d, w, h: [d.ellipse((x-16, y-16, x+16, y+16), fill='#f6e2b4') for i, x in enumerate(np.arange(30, w, 74)) for y in np.arange(30+37*(i % 2), h, 74)]; s.peca('lca', cor, 40, 14, 3., f=f, tam=(256, 1024), pai=C).mover([_dir(a, mix(-6, 42, (.5+.5*math.cos(math.radians(a)))))*R*1.135 for a in np.linspace(-180, 180, 33)], [(.009, .034)]*2, (0, .35, 1), 1); [s.peca('lcn%d' % l, cor, 10, 14, 2.6, pai=C).mover([_dir(l*10, 46)*R*1.18, _dir(l*26, 62)*R*1.40, _dir(l*30, 66)*R*1.52], [(.012, .010), (.028, .012), (.010, .006)], (0, -1, .3), .7) for l in (-1, 1)]; return lambda p, G: None
    return cria
def poncho(cor='#5a7a5c', cor2='#c8a23a', comp=.40):
    """lona de caminhão cortada: cai dos ombros e balança"""
    def cria(s):
        f = lambda d, w, h: (riscos(d, w, h, mul(cor, .78), 60), [d.rectangle((0, h*v, w, h*(v+.05)), fill=cor2) for v in (.70, .80)], remendo(d, w*.12, h*.30, w*.26, h*.48, '#c8623a'), remendo(d, w*.62, h*.36, w*.80, h*.56, '#3f6f86'), [d.polygon([(x, h*.0), (x+w/22, h*.0), (x+w/44, h*.055)], fill=mul(cor, .5)) for x in np.arange(0, w, w/11)]); a = s.peca('pon', cor, 22, 48, 2.6, f=f, tam=(1400, 900), esp=.0055)
        def m(p, G): v = G['pn']; a.mover([s.L(0, 0, .478), s.L(0, 0, .425), s.L(0, 0, .30)+v*.2, s.L(0, 0, .478-comp)+v*.8], [(.080, .066), (.205, .122), (.262, .160), (.292, .188)], G['fr'], .95)
        return m
    return cria
# ---------- quem veste ----------
TEO = dict(pele='#a86f47', sombra='#d1c8c3', cabelo='#3b1420', risco='#86505a', iris='#8a4a22', cab=dict(semente=7, alto=(.08, 0), ondas=(10, .10), franja=.50, bico=0), penteado=cachos, rosto_=dict(sardas=True))
LIA = dict(pele='#e9b78c', sombra='#d6ccc6', cabelo='#14302f', iris='#3f8a3c', risco='#4f7a74', cab=dict(semente=3, alto=(.02, 0), ondas=(10, .05), franja=.47, bico=0), penteado=franja_coques, rosto_=dict(cilios=1, labio='#c8645a'))
def teo_doca(): return Morador('teo', **TEO, extra=cachecol(), graxa=[(.46, -.20, .13)], cinto='#4a2e20', bota='#5d3a26', kit=[ombreira('D'), joelheira(), oculos(), cinto_ferramentas()], roupa=dict(tronco='#cf6a2c', manga='#cf6a2c', calca='#454a5c', punho='#5a3620', punho_liso=1, luva='#6a4328', detalhe='#f0dcae'), arte=dict(tronco=casaco_solda(), manga=manga_solda(), calca=calca_carga()))
def lia_doca(): return Morador('lia', **LIA, extra=M2.gola_elastico('#d8452e', '#d07a3a'), cinto='#2b2731', bota='#dba02a', biqueira='#2b2731', kit=[fone(), arnes(), bateria(), bobina(), joelheira(cor='#4a4456'), cinto_ferramentas(itens=('controle',))], roupa=dict(tronco='#2b8089', manga='#2b8089', calca='#2b8089', punho='#e8b52c', punho_liso=1, luva='#2b2731', detalhe='#f3ead8'), arte=dict(tronco=macacao(), manga=manga_solda('#24606c', '#f0c23a', None), calca=calca_carga(None, '#f0c23a', fita=True, remenda='#c8623a')))
def magna_doca():
    from elenco_doca9 import rabo
    return Morador('magna', pele='#7a4a30', sombra='#cbbfc4', cabelo='#a9adc0', iris='#8a5ae0', risco='#7a7e96', cab=dict(semente=9, alto=(.0, .0), ondas=(8, .03), franja=.50, bico=0), penteado=rabo, rosto_=dict(cilios=1, labio='#9a4038'), cinto='#2e2630', bota='#3a3440', biqueira='#b4b9c6', cano=.190, kit=[gola_alta(), roda_ombro(), casaco_longo(), corrente(), fivela_ima()], roupa=dict(tronco='#5b4391', manga='#4d3a7a', calca='#34364a', punho='#a9adba', punho_liso=1, luva='#2c2a3a', detalhe='#c9ccd8'), arte=dict(tronco=peito_docas(), manga=manga_solda('#5b6070', '#c9ccd8', None, False), calca=calca_carga(None, '#8a5ae0', zeb=True, remenda=None)))
def sem_coques(): return [m for m in franja_coques() if max(V(p).length for p in m[0]) < R*1.22]   # para caber embaixo do chapéu
GENTE = [ # quem anda pela cidade
 dict(nome='estivador', pele='#c98a5a', cabelo='#241a20', cor=('#8a9098', '#3a4a5a'), penteado=cachos, arte=lambda: colete_rua('#e8b52c', 'CAIS'), kit=lambda: [capacete(), cinto_ferramentas(itens=('martelo', 'bolsaD')), joelheira()], bota='#4a3a30', graxa=[(-.45, -.22, .12)]),
 dict(nome='catadora', pele='#e8b088', cabelo='#7a3a24', cor=('#b8a888', '#5a4a40'), penteado=sem_coques, arte=lambda: colete_rua('#8a5a3a', 'LATA'), kit=lambda: [chapeu_calota(), poncho()], bota='#6a4a38', graxa=[]),
 dict(nome='soldadora', pele='#8a5636', cabelo='#1c1620', cor=('#7f8a94', '#3a3a46'), penteado=franja_coques, arte=lambda: avental(), kit=lambda: [mascara_solda(), ombreira('E', n=2), cinto_ferramentas(itens=('chave',))], bota='#3f2c22', graxa=[(.42, -.26, .14)]),
 dict(nome='feirante', pele='#f0c49a', cabelo='#c8a050', cor=('#a83f34', '#4a5440'), penteado=cachos, arte=lambda: avental('#4f6e58'), kit=lambda: [lenco_cabeca(), cinto_ferramentas('#5a4632', ('bolsaE',))], bota='#5d4030', graxa=[])]
def morador(i):
    g = GENTE[i % len(GENTE)]; t, c = g['cor']; return Morador(g['nome'], pele=g['pele'], sombra='#d1c8c3', cabelo=g['cabelo'], iris='#5a3a24', cab=dict(semente=5+i, alto=(.03, 0), ondas=(10, .06), franja=.50, bico=0), penteado=g['penteado'], kit=g['kit'](), bota=g['bota'], graxa=g['graxa'], roupa=dict(tronco=t, manga=t, calca=c, punho=mul_hex(t, .6), punho_liso=1, luva='#4a3a34', detalhe='#e8dcc0'), arte=dict(tronco=g['arte'](), manga=manga_solda('#6b4a34', '#e8dcc0', '#c8a23a', False), calca=calca_carga('#5a4030', zeb=i % 2 == 0)))
def morador0(): return morador(0)
def morador1(): return morador(1)
def morador2(): return morador(2)
def morador3(): return morador(3)
