"""PERSONAGEM "2D COM VOLUME": bola + tábua + membros quadrados, rosto pequeno desenhado, cabelo em massa ondulada, traço fino e sombra em degrau.
Altura ~1,75 m. Olha para -Y. pose() refaz tudo a cada quadro."""
import bpy, math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from base import *
R = .235
ROSTO = 1.22   # quanto o rosto cresce na bola
def pil_img(nome, im):
    im = im.convert('RGBA'); b = bpy.data.images.new(nome, *im.size, alpha=True); b.pixels.foreach_set((np.flipud(np.asarray(im)).astype(np.float32)/255).ravel()); b.pack(); return b
def rosto(pele, cab, olho=1., px=0., py=0., sobr=0., sobry=0., boca='sorriso', modo='', iris='#6b3f26', vira=0., barba=None, suor=False):
    """rosto pequeno e junto no centro da bola. sobr: -1 aflito .. +1 bravo"""
    W = 1024; im = Image.new('RGBA', (W, W), pele); d = ImageDraw.Draw(im); T = '#2a1622'; c = W//2; k = 1.0
    # sombra de aerógrafo na borda da bola
    g = Image.new('L', (W, W), 0); ImageDraw.Draw(g).ellipse((150, 120, 850, 815), fill=255); g = g.filter(ImageFilter.GaussianBlur(70)); esc = Image.new('RGBA', (W, W), tuple(int(int(pele[i:i+2], 16)*m) for i, m in ((1, .80), (3, .70), (5, .70)))+(255,)); im = Image.composite(im, esc, g)
    b = Image.new('RGBA', (W, W), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    for s in (-1, 1): bd.ellipse((c+s*150-46, c+62, c+s*150+46, c+112), fill=(214, 84, 70, 70))
    im.alpha_composite(b.filter(ImageFilter.GaussianBlur(16))); d = ImageDraw.Draw(im); ey = c-22
    for s in (-1, 1):
        ex = c+s*72; w, h = 47, 50*min(1.25, olho)
        if modo == 'x': d.line((ex-30, ey-30, ex+30, ey+30), T, 14); d.line((ex+30, ey-30, ex-30, ey+30), T, 14)
        elif modo == 'feliz': d.arc((ex-38, ey-26, ex+38, ey+46), 195, 345, T, 13)
        elif olho < .16: d.arc((ex-38, ey-40, ex+38, ey+14), 20, 160, T, 12)
        else:
            m = Image.new('L', (W, W), 0); ImageDraw.Draw(m).ellipse((ex-w, ey-h, ex+w, ey+h), fill=255); o = Image.new('RGBA', (W, W), '#fff6e6'); q = ImageDraw.Draw(o); ix, iy, r = ex+px*20, ey+py*18+3, 28 if olho <= 1.1 else 22
            q.ellipse((ix-r, iy-r-2, ix+r, iy+r+2), fill=T); q.ellipse((ix-r+6, iy-r+6, ix+r-6, iy+r-3), fill=iris); q.ellipse((ix-r*.5, iy-r*.5, ix+r*.5, iy+r*.5), fill='#1b0d14'); q.ellipse((ix+3, iy-r+3, ix+19, iy-r+19), fill='white'); q.ellipse((ix-13, iy+8, ix-5, iy+16), fill='#ffffffbb'); im.paste(o, (0, 0), m); d = ImageDraw.Draw(im)
            d.arc((ex-w-5, ey-h-6, ex+w+5, ey+h+4), 188, 352, T, 15)
            if olho < .75: d.line((ex-w-3, ey-h+4, ex+w+3, ey-h+4), T, 13)
        by = ey-86-26*sobry-(max(0, olho-1)*46); a = [(ex-s*46, by+22*sobr), (ex-s*10, by-15+4*sobr), (ex+s*46, by-14*sobr+4)]; pts = [((1-t)**2*a[0][0]+2*t*(1-t)*a[1][0]+t*t*a[2][0], (1-t)**2*a[0][1]+2*t*(1-t)*a[1][1]+t*t*a[2][1]) for t in np.linspace(0, 1, 26)]
        for i, (x, y) in enumerate(pts): r = 15*(1-.45*(i/25)); d.ellipse((x-r, y-r, x+r, y+r), fill=cab)
    nz = tuple(int(int(pele[i:i+2], 16)*m) for i, m in ((1, .72), (3, .58), (5, .56))); d.arc((c-16, c+8, c+22, c+58), 290, 100, nz, 9); my = c+112
    if barba: my -= 4
    if boca == 'traco': d.line((c-26, my, c+26, my), T, 10)
    elif boca == 'sorriso': d.arc((c-42, my-44, c+42, my+14), 25, 155, T, 11)
    elif boca == 'triste': d.arc((c-32, my-4, c+32, my+44), 205, 335, T, 11)
    else:
        w, h = {'o': (20, 26), 'fala': (38, 24), 'grito': (46, 56), 'riso': (62, 44), 'dentes': (52, 26)}[boca]; m = Image.new('L', (W, W), 0); q = ImageDraw.Draw(m)
        if boca in ('o', 'grito', 'dentes'): q.ellipse((c-w, my-h, c+w, my+h), fill=255)
        else: q.pieslice((c-w, my-h*1.6, c+w, my+h), 0, 180, fill=255)
        o = Image.new('RGBA', (W, W), '#fff6e6' if boca == 'dentes' else '#4a1220'); q = ImageDraw.Draw(o)
        if boca == 'dentes': q.line((c-w, my, c+w, my), T, 6); [q.line((c+x, my-h, c+x, my+h), T, 5) for x in (-26, 0, 26)]
        else: q.ellipse((c-w*.8, my+h*.35, c+w*.8, my+h*1.7), fill='#dd6560'); boca != 'o' and q.rectangle((c-w, my-h*(1 if boca == 'grito' else .5), c+w, my-h*(.55 if boca == 'grito' else -.05)), fill='#fff6e6')
        bo = Image.new('RGBA', (W, W), T); im.paste(bo, (0, 0), m.filter(ImageFilter.MaxFilter(13))); im.paste(o, (0, 0), m)
    d = ImageDraw.Draw(im)
    if suor:
        for x, y in ((c-215, c-60), (c+190, c-110), (c+225, c+20)): d.polygon([(x, y-26), (x-13, y+4), (x+13, y+4)], '#bfe6f2'); d.ellipse((x-14, y-8, x+14, y+20), '#bfe6f2', '#4f7f98', 3)
    return im
def pano(cor, w=512, h=512, desenho=None, s=3, fio=True):
    """tecido pintado à mão: manchas suaves, fios e desenho por cima"""
    r = np.random.default_rng(s); b = np.array([int(cor[i:i+2], 16) for i in (1, 3, 5)], float); n = np.asarray(Image.fromarray((r.random((9, 9))*255).astype('uint8')).resize((w, h), 3), float)/255; f = np.asarray(Image.fromarray((r.random((h, 5))*255).astype('uint8')).resize((w, h), 3), float)/255; a = b*((.86+.2*n+.08*f) if fio else (.97+.04*n))[..., None]
    im = Image.fromarray(a.clip(0, 255).astype('uint8')).convert('RGBA'); desenho and desenho(ImageDraw.Draw(im), w, h); return im
PADRAO = dict(quadril=(0, 0, .80), inclina=0., tomba=0., torce=0., giro=0., pos=(0, 0, 0), maoE=(-.36, -.02, .78), maoD=(.36, -.02, .78), peE=(-.105, 0, 0), peD=(.105, 0, 0), bicoE=0., bicoD=0., dedosE=.25, dedosD=.25, palmaE=0., palmaD=0., cotE=(-1, .5, -.2), cotD=(1, .5, -.2), olhar=0., queixo=0., cabeca=0., rosto={}, pano=(0, 0, 0), aponta='')
class Personagem:
    def __init__(s, nome, pele='#8a5236', sombra='#7a5a86', cabelo='#1d1226', bolas=None, tronco=None, manga=.0, calca='#3b4a6b', roupa='#c8892f', altura=1., largura=1., desenho_tronco=None, saia=None, extra=None, barba=None, iris='#6b3f26', bota=None, brilho=True):
        s.pele, s.cab, s.barba, s.iris, s.W, s.A = pele, cabelo, barba, iris, largura, altura; E = s.raiz = bpy.data.objects.new(nome, None); bpy.context.scene.collection.objects.link(E); mt = s.mt = bpy.data.materials.get('traco') or tinta(); s.cache = {}
        mp = s.mp = desenho(nome+'pele', pele, sombra=sombra)
        faixa = lambda *f: (lambda d, w, h: [d.rectangle((0, h-b*h, w, h-a*h), fill=c) for a, b, c in f])
        s.tr = Tabua(nome+'tr', desenho(nome+'tr', roupa, pil_img(nome+'tr', pano(roupa, 1024, 1024, desenho_tronco)), sombra=sombra), mt, 30, 40, 5.5, pai=E)
        im = lambda c, m, r: pil_img(nome+'m'+c+str(m), pano(c, 256, 512, faixa(*r), fio=False))
        mb = desenho(nome+'br', pele, im(pele, 1, [(0, manga, roupa)] if manga else []), sombra=sombra); mc = desenho(nome+'pn', pele, im(pele, 2, [(0, .62, calca)]+([(.76, 1, bota)] if bota else [])), sombra=sombra)
        s.br = [Tabua(nome+'br%d' % i, mb, mt, 26, 24, 4, pai=E) for i in (0, 1)]; s.pn = [Tabua(nome+'pn%d' % i, mc, mt, 26, 24, 4.4, pai=E) for i in (0, 1)]; s.pes = [s._pe(nome, i, bota) for i in (0, 1)]; s.pesc = Tabua(nome+'pc', mp, None, 6, 20, 2.4, pai=E)
        s.maos = [s._mao(nome, i) for i in (0, 1)]; s.saia = saia and s._saia(nome, saia)
        C = s.cb = bpy.data.objects.new(nome+'cb', None); bpy.context.scene.collection.objects.link(C); C.parent = E; vs, fs, uv = [], [], []; A, B = 48, 72
        for i in range(A+1):
            for j in range(B): a, b = math.pi*i/A, 2*math.pi*j/B; p = V((math.sin(a)*math.sin(b), -math.sin(a)*math.cos(b), math.cos(a))); vs.append(p*R); m = 1 if p.y < .02 else 0; uv.append((.5+p.x*.5/ROSTO, .5+p.z*.5/ROSTO) if m else (.5, .035))
        fs = [(i*B+j, (i+1)*B+j, (i+1)*B+(j+1) % B, i*B+(j+1) % B) for i in range(A) for j in range(B)]; s.im0 = pil_img(nome+'rosto', rosto(pele, cabelo, barba=barba, iris=iris)); s.mr = desenho(nome+'rosto', pele, s.im0, sombra=sombra, suave_borda=1); s.tx = [n for n in s.mr.node_tree.nodes if n.type == 'TEX_IMAGE'][0]
        o = malha(nome+'bola', vs, fs, s.mr, uv, pai=C); tracar(o, mt, .008)
        for l in (-1, 1): o = esferas([((l*R*1.0, .02, -.02), .046), ((l*R*1.04, .018, .012), .04)], .008, 3, nome+'or', s.mp); o.parent = C; tracar(o, mt, .006)
        mh = desenho(nome+'cab', cabelo, sombra='#6d5a80'); L = bolas or cabelo_cacheado(); o = esferas(L, .012, 3, nome+'cabelo', mh); o.parent = C; tracar(o, mt, .008); s.cabelo = o
        if brilho: # risco de luz do cabelo
            q = No(nome+'br'); mm = q.fim(q.n('ShaderNodeEmission', {0: srgb(brilho if isinstance(brilho, str) else '#5d4a72')}).outputs[0]); t = Tabua(nome+'risco', mm, None, 16, 10, 2, pai=C); dg = bpy.context.evaluated_depsgraph_get(); P = []
            for a in np.linspace(-.62, -.12, 7): dr = V((math.sin(a)*.86, -.62, .74+.12*math.cos(a*3))).normalized(); ok, h, n, _ = o.ray_cast(dr*.8, -dr); P.append((h if ok else dr*R*1.2)+dr*.002)
            t.mover(P, [(.003, .003), (.009, .005), (.009, .005), (.003, .003)], (0, -1, .5))
        if barba:
            B = []; g = np.random.default_rng(4)
            for a in np.linspace(-1.35, 1.35, 17):
                for z in np.linspace(-.42, -1.02, 6):
                    y = -math.cos(a); w = math.sqrt(max(.02, 1-min(.98, abs(z))**2)); cz = z-.05*math.cos(a)
                    if abs(math.sin(a)*w) < .30 and z > -.50: continue
                    B.append((V((math.sin(a)*w, y*w-.10, cz-.06))*R*1.02, R*(.15+.06*g.random())))
            for l in (-1, 1): B += [(V((l*.13, -.955, -.27))*R, R*.10), (V((l*.27, -.93, -.33))*R, R*.09)]
            o = esferas(B, .011, 4, nome+'barba', desenho(nome+'barba', barba, sombra='#8a5a80')); o.parent = C; tracar(o, mt, .007)
        extra and extra(s, C, E)
    def _mao(s, nome, i):
        l = -1 if i == 0 else 1; M = bpy.data.objects.new(nome+'mao%d' % i, None); bpy.context.scene.collection.objects.link(M); M.parent = s.raiz; M.rotation_mode = 'QUATERNION'; s_ = []; pal = Tabua(nome+'pal%d' % i, s.mp, s.mt, 10, 20, 3.2, .005, M); pal.mover([(0, 0, -.02), (0, 0, .035), (0, 0, .082)], [(.030, .021), (.043, .022), (.046, .019)], ponta=.7)
        for k in range(5): s_.append(Tabua(nome+'d%d%d' % (i, k), s.mp, s.mt, 10, 12, 2.7, .004, M))
        M['l'] = l; return M, s_
    def _pe(s, nome, i, bota):
        M = bpy.data.objects.new(nome+'pe%d' % i, None); bpy.context.scene.collection.objects.link(M); M.parent = s.raiz; mm = desenho(nome+'bota', bota) if bota else s.mp
        p = Tabua(nome+'pp%d' % i, mm, s.mt, 14, 20, 3, .006, M); p.mover([(0, .055, .04), (0, 0, .046), (0, -.07, .034), (0, -.135, .024)], [(.040, .038), (.050, .046), (.054, .032), (.052, .022)], (0, 0, 1), .75)
        if not bota:
            l = -1 if i == 0 else 1
            for k in range(5): x = l*(-.041+.0205*k); t = Tabua(nome+'t%d%d' % (i, k), mm, s.mt, 6, 10, 2.4, .004, M); r = .0155-.0016*k; t.mover([(x, -.115+.004*k, .02), (x*1.05, -.155+.010*k, .021), (x*1.05, -.172+.012*k, .017)], [(r, r)]*3, (0, 0, 1), .6)
        return M
    def _saia(s, nome, S):
        """barra de pontas (folhas ou retalhos) presa na cintura"""
        L = []; n = S.get('n', 11); m1 = [desenho(nome+'sa%d' % k, c, pil_img(nome+'sa%d' % k, S['pinta'](c)) if S.get('pinta') else None) for k, c in enumerate(S['cores'])]
        for i in range(n): L.append((Tabua(nome+'s%d' % i, m1[i % len(m1)], s.mt, 12, 16, 3, .005, s.raiz), (i+.5)/n*2*math.pi, S['comp']*(1+.16*math.sin(i*2.4)), S['larg']))
        c = Tabua(nome+'cinto', desenho(nome+'cinto', S['cinto']), s.mt, 40, 12, 3, .005, s.raiz); return L, c
    def pose(s, **q):
        p = {**PADRAO, **q}; W, A = s.W, s.A; s.raiz.location = p['pos']; s.raiz.rotation_euler = (0, 0, p['giro']); h = V(p['quadril']); Q = (Matrix.Rotation(p['torce'], 3, 'Z')@Matrix.Rotation(p['tomba'], 3, 'Y')@Matrix.Rotation(p['inclina'], 3, 'X')); L = lambda x, y, z: h+Q@V((x*W, y, z*A)); fr = Q@V((0, -1, 0))
        s.tr.mover([L(0, 0, -.05), L(0, 0, .15), L(0, -.004, .33), L(0, 0, .475)], [(.128*W, .082), (.134*W, .086), (.165*W, .090), (.158*W, .078)], fr, .80); s.pesc.mover([L(0, 0, .42), L(0, 0, .52), L(0, -.01, .60)], [(.056, .05)]*3, fr)
        for i, (m, cot, ded, pal) in enumerate((('maoE', 'cotE', 'dedosE', 'palmaE'), ('maoD', 'cotD', 'dedosD', 'palmaD'))):
            l = -1 if i == 0 else 1; om = L(l*.168, 0, .425); j, mao = junta(om, V(p[m]), .262*A, .25*A, Q@V(p[cot])); u = (j-om).normalized(); s.br[i].mover([om+Q@V((-l*.028, 0, .012)), om.lerp(j, .3), om.lerp(j, .75), j, j.lerp(mao, .25), j.lerp(mao, .7), mao], [(.056, .056), (.055, .054), (.047, .047), (.044, .045), (.047, .045), (.038, .036), (.029, .027)], fr, .72)
            M, D = s.maos[i]; d = (mao-j).normalized(); lado = d.cross(fr).normalized() if d.cross(fr).length > .05 else V((1, 0, 0)); fz = lado.cross(d); B = Matrix((lado, -fz, d)).transposed(); M.location = mao; M.rotation_quaternion = (B@Matrix.Rotation(p[pal], 3, 'Z')).to_quaternion(); c = p[ded]; ap = ('ED'[i] in p['aponta'])
            for k, t in enumerate(D):
                if k == 4: a = c*.5; P = [V((-l*.034, 0, .02)), V((-l*(.066-.02*c), -.012-.02*c, .046)), V((-l*(.080-.055*c), -.016-.034*c, .078))]; r = .0135
                else:
                    w = .05 if ap and k == 0 else c; x = -l*(.033-.022*k); f1, f2 = w*1.45, w*2.9; q1 = V((x, 0, .072)); l1 = (.036, .041, .038, .030)[k]; q2 = q1+V((x*.12*(1-w), -math.sin(f1)*l1, math.cos(f1)*l1)); q3 = q2+V((x*.08*(1-w), -math.sin(f2)*l1*.95, math.cos(f2)*l1*.95)); P = [q1, q2, q3]; r = .0125
                t.mover(P, [(r, r), (r, r), (r*.82, r*.82)], (0, -1, .01), .62)
        for i, (m, b) in enumerate((('peE', 'bicoE'), ('peD', 'bicoD'))):
            l = -1 if i == 0 else 1; qd = h+Matrix.Rotation(p['torce']*.4, 3, 'Z')@V((l*.066*W, 0, .0)); e = p[b]; f = V(p[m]); tz = f+Matrix.Rotation(e, 3, 'X')@V((0, .02, .07)); fw = V((l*.12, -1, .12)); j, tz = junta(qd, tz, .385*A, .365*A, fw); s.pn[i].mover([qd+V((0, 0, .03)), qd.lerp(j, .4), j.lerp(qd, .12), j, j.lerp(tz, .3), j.lerp(tz, .75), tz], [(.070, .070), (.066, .066), (.055, .056), (.053, .056), (.055, .055), (.043, .043), (.037, .037)], (l*.05, -1, 0), .8)
            M = s.pes[i]; M.location = tz-Matrix.Rotation(e, 3, 'X')@V((0, .02, .07)); M.rotation_euler = (e, 0, l*.16)
        if s.saia:
            F, c = s.saia; pn = V(p['pano']); rx, ry = .142*W, .098
            c.mover([L(rx/W*math.sin(a), -ry*math.cos(a), .0) for a in np.linspace(0, 2*math.pi, 21)], [(.020, .010)]*3, (0, 0, 1), 1)
            for t, a, cp, lg in F: d = V((math.sin(a), -math.cos(a), 0)); o = L(rx*.97/W*d.x, ry*.97*d.y, .005); dd = Q@d; t.mover([o, o+dd*.022+V((0, 0, -cp*.45))+pn*.35, o+dd*.040+V((0, 0, -cp))+pn], [(lg*.62, .006), (lg, .007), (lg*.72, .006), (.006, .004)], dd, .7)
        s.cb.location = L(0, -.008, .575)+Euler((p['inclina']*.3+p['queixo']*.5, p['cabeca'], 0)).to_matrix()@V((0, 0, R*.90)); s.cb.rotation_euler = Euler((p['queixo'], p['cabeca'], p['olhar']), 'YXZ')
        k = repr(sorted(p['rosto'].items()))
        if k not in s.cache: s.cache[k] = pil_img(s.raiz.name+'f%d' % len(s.cache), rosto(s.pele, s.cab, iris=s.iris, barba=s.barba, **p['rosto']))
        s.tx.image = s.cache[k]; return s
def cabelo_cacheado(vol=1., alto=0., s=2, atras=.0, franja=.42, cachos=1.):
    """casca de bolas: silhueta em ondas, testa livre, costeletas"""
    L = [(V((0, .035, .045)), R*1.0)]; n = 95
    for i in range(n):
        z = 1-2*(i+.5)/n; r = math.sqrt(1-z*z); a = i*2.39996; d = V((r*math.cos(a), r*math.sin(a), z)); fr = lim(-d.y*1.7+.3); lin = mix(-.42-atras, franja+.10*math.sin(d.x*7+s)-.75*suave((abs(d.x)-.70)/.2), suave(fr))
        if z > lin: q = .5+.5*math.sin(i*12.9898+s); L.append((d*R*(1.02+.05*vol)+V((0, .008, max(0, z)*alto)), R*(.20+.11*q)*vol*cachos))
    return L
