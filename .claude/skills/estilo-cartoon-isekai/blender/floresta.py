"""FLORESTA PINTADA: troncos com sulcos longos na vertical, raízes com musgo, milhares de folhas soltas, folhagem por camadas, névoa azul por distância."""
import bpy, math, numpy as np
from base import *
from modelo import pil_img
from PIL import Image
ARV = []
POCAS = []   # (x, y, rx, ry): onde há água, a folha sai do caminho
NBAIXA = [.42, .42, .52]   # a névoa rente ao chão: escura na mata; deixe perto de 1 em deserto, neve e céu aberto
NEVOA = []   # (cor, começo, fim) editáveis por plano
def ruido(w, h, sx, sy, s):
    """ruído suave que emenda nas bordas; sx, sy = tamanho das manchas em pixels"""
    g = np.random.default_rng(s).standard_normal((h, w)); fx = np.fft.fftfreq(w)[None]; fy = np.fft.fftfreq(h)[:, None]; r = np.fft.ifft2(np.fft.fft2(g)*np.exp(-2*(np.pi**2)*((fx*sx)**2+(fy*sy)**2))).real; return r/r.std()
def casca(s=1, w=1024, h=2048):
    """placas compridas: os sulcos são as linhas onde o ruído esticado troca de sinal"""
    ond = ruido(w, h, 26, 60, s+9)*9; X = (np.arange(w)[None]+ond).astype(int) % w; Y = np.arange(h)[:, None]
    p = lambda n: n[Y, X]; a, b, c = p(ruido(w, h, 17, 120, s)), p(ruido(w, h, 13, 95, s+1)), p(ruido(w, h, 7, 40, s+2))
    ls = lambda n, k: np.clip(np.abs(n)/k, 0, 1); d = np.minimum(ls(a, .34), ls(b, .30)); f = np.clip(d, 0, 1); f = f*f*(3-2*f); fino = ls(c, .10)
    alt = f*(.86+.14*fino); lado = np.roll(alt, 5, 1)-np.roll(alt, -5, 1); mancha = ruido(w, h, 60, 200, s+4); fio = ruido(w, h, 1.2, 26, s+5)
    base = np.array([134, 92, 82.])[None, None]*(1+.10*mancha+.045*fio)[..., None]+np.array([10, 2, 8.])*ruido(w, h, 120, 160, s+6)[..., None]; esc = np.array([36, 19, 30.])
    cor = esc+(base-esc)*alt[..., None]; cor *= (1+.42*np.clip(-lado, 0, 1)-.25*np.clip(lado, 0, 1))[..., None]
    im = lambda a: Image.fromarray(a.clip(0, 255).astype('uint8')); return pil_img('casca%d' % s, im(cor)), pil_img('alt%d' % s, im(np.repeat((alt*255)[..., None], 3, 2)))
def com_nevoa(s, sh, forca=1.):
    """mistura o material com a cor da névoa conforme a distância da câmera"""
    d = s.n('ShaderNodeCameraData').outputs['View Distance']; a = s.n('ShaderNodeValue', label='ini'); z = s.n('ShaderNodeValue', label='fim'); c = s.n('ShaderNodeRGB', label='cor'); a.outputs[0].default_value = 6; z.outputs[0].default_value = 30; c.outputs[0].default_value = srgb('#4d6aa8')
    f = s.n('ShaderNodeMapRange', {0: d, 1: a.outputs[0], 2: z.outputs[0], 3: 0., 4: .97*forca}).outputs[0]; f = s.conta('POWER', f, .8); al = s.n('ShaderNodeSeparateXYZ', {0: s.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]
    cc = s.mistura(s.n('ShaderNodeMapRange', {0: al, 1: 0., 2: 7.}).outputs[0], s.mistura(1., c.outputs[0], (*NBAIXA, 1), 'MULTIPLY'), c.outputs[0]); NEVOA.append((c.outputs[0], a.outputs[0], z.outputs[0]))
    lp = s.n('ShaderNodeLightPath'); lp = s.conta('MAXIMUM', lp.outputs['Is Camera Ray'], lp.outputs['Is Glossy Ray']); return s.n('ShaderNodeMixShader', {0: s.conta('MULTIPLY', f, lp), 1: sh, 2: s.n('ShaderNodeEmission', {0: cc}).outputs[0]}).outputs[0]
def nevoa(cor, ini, fim):
    for c, a, z in NEVOA: c.default_value = srgb(cor); a.default_value = ini; z.default_value = fim
def mat_casca(s=1):
    im, al = casca(s); q = No('casca%d' % s); uv = q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]; c = q.n('ShaderNodeTexImage', {0: uv}, image=im).outputs[0]; h = q.n('ShaderNodeTexImage', {0: uv}, image=al); al.colorspace_settings.name = 'Non-Color'
    g = q.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; pos = q.n('ShaderNodeNewGeometry').outputs['Position']; n = q.n('ShaderNodeTexNoise', {'Vector': pos, 'Scale': 7., 'Detail': 6.}).outputs[0]; n2 = q.n('ShaderNodeTexNoise', {'Vector': pos, 'Scale': 38., 'Detail': 3.}).outputs[0]
    mu = q.rampa(q.conta('ADD', q.n('ShaderNodeSeparateColor', {0: g}).outputs[0], q.conta('MULTIPLY', q.conta('SUBTRACT', n, .5), 1.7)), [(.44, (0, 0, 0)), (.56, (1, 1, 1))]); vd = q.rampa(n2, [(.32, srgb('#1d3416')), (.52, srgb('#41682a')), (.68, srgb('#7d9a3c'))])
    c = q.mistura(mu, c, vd); alt = q.conta('ADD', h.outputs[0], q.conta('MULTIPLY', q.n('ShaderNodeRGBToBW', {0: mu}).outputs[0], n2)); b = q.n('ShaderNodeBump', {'Height': alt, 'Strength': .9, 'Distance': .05}).outputs[0]
    return q.fim(com_nevoa(q, q.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': b}).outputs[0]))
ALTO = 0   # altura até onde os troncos continuam (32 = saem da tela mesmo com a câmera no chão). 0 = como sempre foi
pende = lambda z, H: np.where(z <= H, 2*(z/H)**2, 2+4*(z/H-1))   # quanto o tronco já inclinou nesta altura
def tronco(x, y, r, s, mat, H=13., raiz=1., toco=True):
    """cilindro torto que abre em raízes; cor.r = quanto de musgo cabe ali"""
    g = np.random.default_rng(int(s*97)+3); A, B = (90, 72) if toco else (36, 30); k = 5+int(g.random()*3); fa = g.random(k)*.5+np.arange(k)/k*6.283; fo = .7+g.random(k)*.7; tx, ty = (g.random(2)-.5)*.5; vs, uv, co = [], [], []; esp = max(1, round(r*2.4))
    z = (H*(np.arange(A+1)/A)**1.75)[:, None]; a = (np.arange(B+1)/B*2*np.pi)[None]; base = np.exp(-z*1.9/(r+.35)); lob = sum(f*np.exp(-(((a-q+np.pi) % (2*np.pi)-np.pi)/.30)**2) for q, f in zip(fa, fo))
    rr = r*(1-.028*z)*(1+.05*np.sin(a*3+z*.7+s)+.03*np.sin(a*5-z*1.3))+raiz*r*base*(.22+1.9*lob*np.exp(-z*.8)); zz = z-.10-.12*base*(1-np.minimum(1, lob)); X = x+np.cos(a)*rr+tx*(z/H)**2*2+.06*np.sin(z*.8+s); Y = y+np.sin(a)*rr+ty*(z/H)**2*2
    m = np.maximum(np.exp(-z*.9/(r+.2))*1.15, .30*np.exp(-z*.18)*(.5+.5*np.sin(a+s))); vs = np.stack([X, Y, zz], -1).reshape(-1, 3).tolist(); uv = np.stack(np.broadcast_arrays(a/(2*np.pi)*esp, z/(r*5.2)*.5*esp*.55), -1).reshape(-1, 2); co = np.stack([m, 0*m, 0*m, 0*m+1], -1).reshape(-1, 4)
    C = B+1; o = malha('tronco', vs, [(i*C+j, i*C+j+1, (i+1)*C+j+1, (i+1)*C+j) for i in range(A) for j in range(B)], mat, uv, cor=co)
    if toco: # galhos secos quebrados
        for q in range(3):
            a = g.random()*6.283; z = 1.8+g.random()*3.6; L = .35+g.random()*.5; d = V((math.cos(a), math.sin(a), .35)); p = V((x, y, z))+d*r*.8; t = Tabua('galho', mat, None, 8, 8, 2); t.mover([p, p+d*L*.5, p+d*L+V((0, 0, .06))], [(.05, .05), (.03, .03), (.008, .008)], (.1, .2, 1))
    if ALTO and H < 25: # o tronco continua até sair da tela: câmera baixa não pode ver a ponta cortada. Sem sombra, para não escurecer o palco
        A, B = 26, 30; z = (H*.96+(ALTO-H*.96)*np.arange(A+1)/A)[:, None]; a = (np.arange(B+1)/B*2*np.pi)[None]; k = pende(z, H); rr = r*np.maximum(1-.028*z, .10)*(1+.05*np.sin(a*3+z*.7+s)+.03*np.sin(a*5-z*1.3)); X = x+np.cos(a)*rr+tx*k+.06*np.sin(z*.8+s); Y = y+np.sin(a)*rr+ty*k; C = B+1
        t = malha('tronco_alto', np.stack(np.broadcast_arrays(X, Y, z-.10), -1).reshape(-1, 3).tolist(), [(i*C+j, i*C+j+1, (i+1)*C+j+1, (i+1)*C+j) for i in range(A) for j in range(B)], mat, np.stack(np.broadcast_arrays(a/(2*np.pi)*esp, z/(r*5.2)*.5*esp*.55), -1).reshape(-1, 2), cor=np.tile([0., 0, 0, 1], ((A+1)*C, 1))); t.visible_shadow = False
    ARV.append((x, y, r, H, tx, ty)); return o
# ---------- folhas ----------
def forma(t):
    if t == 0: # bordo, 5 pontas
        P = []; pts = [(-90, .30), (-62, .52), (-48, .42), (-25, .86), (-8, .50), (18, 1.0), (30, .60), (52, .72), (66, .56), (90, 1.12)]
        P = [(math.cos(math.radians(a))*r, math.sin(math.radians(a))*r) for a, r in pts]; return P+[(-x, y) for x, y in P[-2:0:-1]]
    n = 14; f = (lambda u: math.sin(u*math.pi)**.8*.42) if t == 1 else (lambda u: math.sin(u**.75*math.pi)*.60); L = [(f(i/n), i/n*2-1) for i in range(n+1)]; return L+[(-a, b) for a, b in L[-2:0:-1]]
FORMAS = [forma(i) for i in range(3)]
def folhas(nome, itens, mat):
    """itens: (posição, matriz 3x3, tamanho, cor, tipo). Uma malha só, com dobra no meio e veio escuro pela UV."""
    vs, fs, uv, co = [], [], [], []
    for p, M, t, c, k in itens:
        F = FORMAS[k]; b = len(vs); n = len(F); P = np.array([(0, 0, .02)]+[(x, y, .20*abs(x)+.10*y*y) for x, y in F])*t; vs += (P@np.asarray(M).T+np.asarray(p)).tolist(); uv += [(.5, .5)]+[(.5+x*.5, .5+y*.5) for x, y in F]; co += [c]*(n+1); fs += [(b, b+1+i, b+1+(i+1) % n) for i in range(n)]
    return malha(nome, vs, fs, mat, uv, liso=False, cor=co)
def mat_folha(nome, transl=.35, brilho=0.):
    q = No(nome); c = q.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; u = q.n('ShaderNodeSeparateXYZ', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}); x = q.conta('ABSOLUTE', q.conta('SUBTRACT', u.outputs[0], .5)); w = q.conta('PINGPONG', q.conta('SUBTRACT', u.outputs[1], q.conta('MULTIPLY', x, .7)), .07)
    ve = q.conta('MAXIMUM', q.conta('LESS_THAN', x, .013), q.conta('LESS_THAN', w, .007)); c = q.mistura(q.conta('MULTIPLY', ve, .5), c, q.mistura(1., c, (.35, .3, .3, 1) if not brilho else (2.2, 1.9, 1.4, 1), 'MULTIPLY')); lado = q.conta('GREATER_THAN', u.outputs[0], .5); c = q.mistura(q.conta('MULTIPLY', lado, .30), c, q.mistura(1., c, (.45, .4, .5, 1), 'MULTIPLY'))
    s = q.n('ShaderNodeMixShader', {0: transl, 1: q.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 2: q.n('ShaderNodeBsdfTranslucent', {0: c}).outputs[0]}).outputs[0]
    if brilho: s = q.n('ShaderNodeAddShader', {0: s, 1: q.n('ShaderNodeEmission', {0: c, 1: brilho}).outputs[0]}).outputs[0]
    return q.fim(com_nevoa(q, s))
rot = lambda x, y, z: np.array(Euler((x, y, z)).to_matrix())
CHAO = ['#7a3a1e', '#a4552a', '#8c6a3a', '#5a3524', '#b9853f', '#6b5a48', '#94442a', '#c79a55', '#4a3a34', '#857a5c', '#6e7a3a']
PLANO = None   # f(x, y) 0..1: quanto o chão ali é piso reto e sem folha (praça, corredor). None = mata inteira
def altura(x, y):
    z = .10*math.sin(x*.55+1)*math.cos(y*.42)+.05*math.sin(x*1.7+y*1.1)+.035*max(0, abs(x)-2)+.018*max(0, y-3)*1.0-.05
    if PLANO: p = PLANO(x, y); z = z*(1-p)-.030*p
    return z
def chao(g, area=(-7, 7, -5, 16), n=26000, camx=0.):
    q = No('terra'); p = q.n('ShaderNodeNewGeometry').outputs['Position']; c = q.rampa(q.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 9., 'Detail': 7.}).outputs[0], [(.3, srgb('#1c1012')), (.55, srgb('#3a2118')), (.75, srgb('#5a3320'))]); m = q.fim(com_nevoa(q, q.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]))
    X = np.linspace(-26, 26, 120); Y = np.linspace((-34 if VOLTA else -9) if area[3] != -area[2] else -26, 46, 150 if VOLTA else 120); nY = len(Y); malha('terra', [(x, y, altura(x, y)) for y in Y for x in X], [(j*120+i, j*120+i+1, (j+1)*120+i+1, (j+1)*120+i) for j in range(nY-1) for i in range(119)], m)
    cs = [srgb(c) for c in CHAO]; L = []
    for i in range(n):
        x = g.uniform(area[0], area[1]); y = area[2]+(area[3]-area[2])*(g.random()**1.7 if area[3] != -area[2] else g.random()); k = g.choice([0, 0, 1, 2, 2]); t = g.uniform(.045, .095)*(1.25 if g.random() < .12 else 1); c = np.array(cs[g.integers(len(cs))]); c = c*g.uniform(.6, 1.35); c[3] = 1
        if any(((x-a)/b1)**2+((y-b)/b2)**2 < .92 for a, b, b1, b2 in POCAS) and g.random() > .06: continue
        if PLANO and g.random() < PLANO(x, y)*.985: continue
        L.append(((x, y, altura(x, y)+.012+.05*g.random()), rot(g.normal(0, .42), g.normal(0, .42), g.uniform(0, 6.28)), t, tuple(c), int(k)))
    return folhas('folhas_chao', L, mat_folha('folha_seca', .15))
def ramos(g, bases, n_por=7):
    """leques chatos de folhinhas presos nos troncos e nas mudas finas"""
    L = []; pal = [srgb(c) for c in ('#24451f', '#3d6a26', '#5f8a2c', '#8fae3a', '#b9c74e')]; mg = No('galhinho'); mm = mg.fim(com_nevoa(mg, mg.n('ShaderNodeBsdfDiffuse', {0: srgb('#2c1c1c')}).outputs[0]))
    for (x, y, z, a, comp) in bases:
        d = V((math.cos(a), math.sin(a), .10)); lado = V((-math.sin(a), math.cos(a), 0)); P = [V((x, y, z))+d*comp*u+V((0, 0, -.28*comp*u*u)) for u in (0, .33, .66, 1)]; Tabua('rm', mm, None, 10, 6, 2).mover(P, [(.016, .016), (.010, .010), (.004, .004)], (.1, .1, 1)); c = spline(P, 24); lum = g.uniform(.5, 1.25)
        for i in range(4, 25):
            for l in (-1, 1):
                w = comp*.42*math.sin(min(1, (i-2)/8)*1.57)*(1.06-i/25); m = max(2, int(w/.062))
                for k in range(m):
                    p = c[i]+lado*l*(k+.6)/m*w+d*(k/m*w*.5)+V((0, 0, -.12*(k/m)**2*w+g.normal(0, .012))); cc = np.array(pal[min(4, int(g.random()**1.3*3.2+(1.6 if lum > .95 else 0)))])*lum*g.uniform(.8, 1.2); cc[3] = 1; L.append((tuple(p), rot(g.normal(0, .35)+.1, g.normal(0, .35), a-1.57+l*-.75+g.normal(0, .3)), g.uniform(.040, .068), tuple(cc), 2 if g.random() < .6 else 1))
    return folhas('ramos', L, mat_folha('folha_verde', .45, .10))
VOLTA = []   # [(x, y)] = centro da cena quando a câmera dá a volta inteira: a mata fica completa para todos os lados, não só para o fundo
def galhadas(g, n=5):
    """moldes de galho de árvore grande: galho torto que se divide, com tufos de folha em camadas. Montados uma vez e repetidos sem pesar na memória."""
    mg = No('galhao'); ng = mg.n('ShaderNodeTexNoise', {'Vector': mg.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 14., 'Detail': 4.}).outputs[0]; mm = mg.fim(com_nevoa(mg, mg.n('ShaderNodeBsdfDiffuse', {0: mg.rampa(ng, [(.35, srgb('#2a1a1c')), (.6, srgb('#5a3d36')), (.75, srgb('#5f7a35'))])}).outputs[0])); mf = mat_folha('folha_copa', .45, .06); pal = [srgb(c) for c in ('#1f3d1f', '#31592a', '#4b7a2c', '#74983a', '#a8b848')]; R = []
    for k in range(n+2):
        seco = k >= n; vs, fs, L = [], [], []; pontas = []
        def tubo(P, r0, r1):
            c = spline([V(p) for p in P], 10); b = len(vs)
            for i, p in enumerate(c):
                t = (c[min(i+1, 10)]-c[max(i-1, 0)]).normalized(); a = t.cross(V((0, 0, 1))); a = a.normalized() if a.length > 1e-3 else V((1, 0, 0)); d = t.cross(a); q = mix(r0, r1, (i/10)**.8); vs.extend([tuple(p+(a*math.cos(x)+d*math.sin(x))*q) for x in np.linspace(0, 6.283, 8)[:-1]])
            fs.extend([(b+i*7+j, b+i*7+(j+1) % 7, b+(i+1)*7+(j+1) % 7, b+(i+1)*7+j) for i in range(10) for j in range(7)]); return c
        z = g.uniform(.25, .55); P = [(0, 0, 0), (.45, g.normal(0, .08), z*.45), (1.0, g.normal(0, .16), z*.8+g.normal(0, .06)), (1.75, g.normal(0, .25), z+g.normal(0, .12))]; c = tubo(P, .085, .016)
        for q in range(5 if not seco else 6):
            i = 3+q+(q > 2); l = 1 if q % 2 else -1; p = c[min(i, 10)]; e = g.uniform(.45, .85)*(1.15-i*.05); d = V((g.uniform(.35, .7), l*g.uniform(.5, .9), g.uniform(-.05, .5)))*e; t = tubo([p, p+d*.5+V((0, 0, .06)), p+d], .030, .006); pontas += [t[6], t[10]]
        pontas += [c[7], c[10]]
        if not seco:
            for p in pontas: # tufo achatado: cúpula clara em cima, escura embaixo
                w = g.uniform(.26, .46)
                for _ in range(46):
                    a = g.uniform(0, 6.283); q = math.sqrt(g.random()); h = g.uniform(-.35, 1)*(1-q*q)**.5; o = V((math.cos(a)*q*w, math.sin(a)*q*w, h*w*.42-.05)); lum = .55+.55*max(0, h)+g.uniform(-.1, .2); cc = np.array(pal[min(4, max(0, int(1.2+h*2.2+g.normal(0, .7))))])*lum; cc[3] = 1; L.append((tuple(p+o), rot(g.normal(0, .5), g.normal(0, .5), a-1.57+g.normal(0, .5)), g.uniform(.055, .095), tuple(cc), 2 if g.random() < .7 else 1))
        A = malha('copa_galho', vs, fs, mm); A.location = (0, 0, -90); F = None
        if L: F = folhas('copa_folha', L, mf); F.location = (0, 0, -90)
        R.append((A.data, F.data if F else None))
    return R
def veste(g, arv, moldes):
    """põe galhos em cada tronco. arv: (x, y, r, H, tx, ty). Perto do chão, galho seco; para cima, copa cada vez mais cheia"""
    col = bpy.context.scene.collection
    def poe(k, p, a, e, inc, sombra=True):
        M = Matrix.LocRotScale(V(p), Euler((g.normal(0, .15), inc, a)), V((e, e*g.choice([-1, 1]), e)))
        for d, n in zip(moldes[k], ('copa_galho', 'copa_folha')):
            if d: o = bpy.data.objects.new(n, d); o.matrix_world = M; o.visible_shadow = sombra; col.objects.link(o)
    n = len(moldes)-2; mc = No('cipo'); mc = mc.fim(com_nevoa(mc, mc.n('ShaderNodeBsdfDiffuse', {0: srgb('#33402a')}).outputs[0]))
    for j, (x, y, r, H, tx, ty) in enumerate(arv):
        yr = y; y = math.hypot(x-VOLTA[0][0], y-VOLTA[0][1]) if VOLTA else y; topo = min(H*.95, 3.5+y*.62); z = g.uniform(1.4, 2.4) if y > 6 else g.uniform(3.0, 3.8); a = g.uniform(0, 6.28); e0 = .75+min(r, .45)*1.5
        while z < topo:
            u = z/H; p = (x+tx*u*u*2+math.cos(a)*r*.6, yr+ty*u*u*2+math.sin(a)*r*.6, z); seco = g.random() < .75*math.exp(-(z-1.2)/1.6); poe(n+int(g.random()*2) if seco else int(g.random()*n), p, a, e0*g.uniform(.7, 1.2)*(.62 if seco else 1), g.uniform(-.25, .18), not VOLTA or z < 3.5+yr*.62 or g.random() < .12); a += 2.4+g.normal(0, .3); z += g.uniform(.45, .85)*(2.1 if y > 10 else 1)
        dist, y = y, yr
        if ALTO and H < 25: # copa de cima, no pedaço que continua
            g2 = np.random.default_rng(int(abs(x*91+y*37)*100)+5); z = topo+.4; b = g2.uniform(0, 6.28)
            while z < min(ALTO-4, 8+dist*1.5):
                k = float(pende(np.float64(z), H)); M = Matrix.LocRotScale(V((x+tx*k+math.cos(b)*r*.4, y+ty*k+math.sin(b)*r*.4, z)), Euler((g2.normal(0, .15), g2.uniform(-.3, .12), b)), V((1, g2.choice([-1, 1]), 1))*float(e0*g2.uniform(.85, 1.5)))
                for d, nm in zip(moldes[int(g2.random()*n)], ('copa_galho', 'copa_folha')):
                    if d: o = bpy.data.objects.new(nm, d); o.matrix_world = M; o.visible_shadow = False; col.objects.link(o)
                b += 2.4+g2.normal(0, .3); z += g2.uniform(.9, 1.5)
        if dist < 12 and g.random() < .45: # cipó pendurado entre galhos
            zt = g.uniform(4, 6); b = a+g.uniform(-1, 1); Tabua('cipo', mc, None, 16, 6, 2).mover([(x+math.cos(b)*r, y+math.sin(b)*r, zt), (x+math.cos(b)*(r+.35), y+math.sin(b)*(r+.35), zt*.62), (x+math.cos(b)*(r+.8), y+math.sin(b)*(r+.8), zt*.55), (x+math.cos(b)*(r+1.4), y+math.sin(b)*(r+1.4), zt*.95)], [(.014, .014)]*2, (.1, .1, 1))
def samambaia(g, pts):
    L = []; pal = [srgb(c) for c in ('#1d3f22', '#2f5f2a', '#4f8234', '#7ba03e')]
    for x, y, e in pts:
        for r in range(9):
            a = r/9*6.28+g.normal(0, .15); H = e*g.uniform(.75, 1.1)
            for i in range(2, 20):
                u = i/20; p = V((x+math.cos(a)*u*H*.95, y+math.sin(a)*u*H*.95, altura(x, y)+H*.85*math.sin(u*2.15))); w = .23*H*math.sin(min(1, u*3.5)*1.57)*(1.05-u)
                for l in (-1, 1): q = p+V((-math.sin(a), math.cos(a), -.25))*l*w*.5; c = np.array(pal[min(3, int(g.random()*2.2+u*1.8))]); L.append((tuple(q), rot(0, -l*.25, a+1.57-l*1.9+3.14*(l < 0)*0), 0, tuple(c), 1)); L[-1] = (L[-1][0], np.array(Matrix.Rotation(a+l*1.25-1.57, 3, 'Z')@Matrix.Rotation(-.25, 3, 'X')@Matrix.Diagonal((.30, 1, 1))), w*.62, L[-1][3], 2)
    return folhas('samambaias', L, mat_folha('folha_sam', .35, .05))
def coracao(g, pts, mat):
    """folhas grandes de coração em primeiro plano, com nervura clara"""
    N = 40; F = []
    for i in range(N): t = i/N*6.283; x = 16*math.sin(t)**3; y = 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t); F.append((x/19, -y/17))
    for x, y, h, a, t, cor in pts:
        vs = [(0, -.25, 0)]+[(u*.86, v, -.22*u*u+.06*math.sin(v*5+u*3)) for u, v in F]; M = Matrix.Translation((x, y, altura(x, y)+h))@Matrix.Rotation(a, 4, 'Z')@Matrix.Rotation(.75, 4, 'X')@Matrix.Scale(t, 4); W = [M@V(v) for v in vs]; c = srgb(cor)
        malha('coracao', W, [(0, 1+i, 1+(i+1) % N) for i in range(N)], mat, [(.5, .5)]+[(.5+u*.5, .5+v*.5) for u, v in F], cor=[c]*(N+1)); b = V((x, y+.12, altura(x, y))); q = No('talo'); m = bpy.data.materials.get('talo_') or q.fim(com_nevoa(q, q.n('ShaderNodeBsdfDiffuse', {0: srgb('#3f6a28')}).outputs[0])); m.name = 'talo_'; to = M@V((0, -.62, -.02)); Tabua('talo', m, None, 10, 8, 2).mover([b, b.lerp(to, .55)+V((.04, .05, .05)), to], [(.012, .012), (.008, .008)], (.1, -1, 0))
def ceu(cor='#7fa0da'):
    q = No('ceu'); z = q.n('ShaderNodeSeparateXYZ', {0: q.n('ShaderNodeNewGeometry').outputs['Position']}).outputs[2]; m = q.fim(q.n('ShaderNodeEmission', {0: q.rampa(q.n('ShaderNodeMapRange', {0: z, 1: 0., 2: 14.}).outputs[0], [(0, srgb('#26355f')), (.35, srgb('#4a68a6')), (.8, srgb(cor)), (1, srgb('#a9c3ee'))])}).outputs[0]); return malha('ceu', [(-40, 40, -4), (40, 40, -4), (40, 40, 34), (-40, 40, 34)], [(0, 1, 2, 3)], m)
def fachos(g, n=7):
    q = No('facho'); u = q.n('ShaderNodeSeparateXYZ', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}); f = q.conta('MULTIPLY', q.conta('SINE', q.conta('MULTIPLY', u.outputs[0], 3.1416)), q.conta('POWER', u.outputs[1], 1.3)); m = q.fim(q.n('ShaderNodeMixShader', {0: q.conta('MULTIPLY', f, .17), 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: srgb('#b9d0ff'), 1: 1.}).outputs[0]}).outputs[0])
    for i in range(n): x = -6+12*i/(n-1)+g.normal(0, .5); y = 5+g.random()*8; w = .35+.6*g.random(); o = malha('facho', [(x-w-2, y, 0), (x+w-2, y, 0), (x+w+1.6, y, 11), (x-w+1.6, y, 11)], [(0, 1, 2, 3)], m, [(0, 0), (1, 0), (1, 1), (0, 1)]); o.visible_shadow = False; o.visible_diffuse = False
def montar_volta(perto, livre, semente=5, R=24., n=70, folhas_n=46000, dentro=6.4):
    """floresta para todos os lados, para a câmera girar dentro dela. perto = troncos escolhidos à mão; livre(x, y, r) = False onde não pode haver árvore (caminho da câmera)"""
    ARV.clear(); g = np.random.default_rng(semente); ms = [mat_casca(i) for i in (1, 2)]; pos = []
    for x, y, r in perto: tronco(x, y, r, abs(x*3+y+7), ms[len(pos) % 2], H=16.); pos.append((x, y, r))
    for i in range(1500):
        d = dentro+g.random()**.8*(R-dentro); a = g.uniform(0, 6.283); x, y = d*math.cos(a), d*math.sin(a); r = g.uniform(.20, .52) if d < 14 else g.uniform(.14, .34)
        if len(pos) > n: break
        if livre(x, y, r) and all(math.hypot(x-p, y-q) > 1.2+r+c for p, q, c in pos): tronco(x, y, r, i, ms[i % 2], H=22., toco=d < 11); pos.append((x, y, r))
    veste(g, [(x, y, r, H, tx, ty) for x, y, r, H, tx, ty in ARV], galhadas(g)); B = []
    for i in range(34): # moitas e mudas em toda a volta
        a = i/34*6.283+g.normal(0, .08); d = g.uniform(6.6, 12); x, y = d*math.cos(a), d*math.sin(a)
        if livre(x, y, .7):
            for k in range(5): B.append((x, y, g.uniform(.15, 1.4), k*1.26+i, g.uniform(.6, 1.1)))
    ramos(g, B); samambaia(g, [(x+math.cos(a)*(r+.35), y+math.sin(a)*(r+.35), g.uniform(.4, .8)) for x, y, r in pos if math.hypot(x, y) < 14 for a in (g.uniform(0, 6.283),)]+[(d*math.cos(a), d*math.sin(a), g.uniform(.35, .7)) for a, d in zip(g.uniform(0, 6.283, 40), g.uniform(5.6, 12, 40)) if livre(d*math.cos(a), d*math.sin(a), .5)]); chao(g, (-10, 10, -10, 10), folhas_n); return pos
def montar(semente=3, perto=(), folhas_n=26000, livre=1.7, largura=1., area=(-7, 7, -5, 16), denso=1., ceu_=True, clareira=0):
    """denso < 1 abre janelas para o céu aparecer; ceu_=False quando usar ambiente.clima; clareira = metros entre uma janela de céu e outra"""
    aberto = lambda x, y: clareira and y > 3.6 and x % clareira < clareira*.68
    ARV.clear(); g = np.random.default_rng(semente); ms = [mat_casca(i) for i in (1, 2)]; pos = []
    for x, y, r in perto: tronco(x, y, r, abs(x*3+y+7), ms[len(pos) % 2]); pos.append((x, y, r))
    for i in range(int(400*largura)):
        y = 2.5+g.random()**1.1*26; x = g.uniform(-1, 1)*(3.2+y*.55+7*(largura-1)); r = g.uniform(.20, .50)
        if aberto(x, y) or abs(x) < livre*(1 if y < 9 else .25) or any(math.hypot(x-a, y-b) < 1.0+r+c for a, b, c in pos) or len(pos) > 46*largura*denso: continue
        tronco(x, y, r, i, ms[i % 2], toco=y < 12); pos.append((x, y, r))
    for i in range(int(150*largura*denso**2)): # fundo: troncos finos até fechar o horizonte
        y = 13+g.random()*20; x = g.uniform(-1, 1)*(2+y*.42+7*(largura-1)); r = g.uniform(.10, .26)
        if not aberto(x, y) and all(math.hypot(x-a, y-b) > .5+r+c for a, b, c in pos): tronco(x, y, r, i+500, ms[i % 2], H=30., raiz=.5, toco=False); pos.append((x, y, r))
    veste(g, ARV, galhadas(g)); B = []
    for i in range(int(46*largura)): # moitas no horizonte
        x = g.uniform(-7, 7)*largura; y = g.uniform(8, 17)
        for k in range(5): B.append((x, y, g.uniform(.15, 1.3), k*1.26+i, g.uniform(.6, 1.2)))
    for i in range(int(16*largura)): # mudas finas com ramos em andares
        x = g.choice([-1, 1])*g.uniform(1.5 if largura == 1 else 0, 4.5+7*(largura-1)); y = g.uniform(2.2, 9); h = g.uniform(2.2, 4.4); y = 2.2+(y-2.2)*.5 if aberto(x, 9) else y; h = h*.45 if aberto(x, 9) else h; Tabua('muda', ms[0], None, 12, 8, 2).mover([(x, y, 0), (x+.05, y, h*.5), (x, y, h)], [(.035, .035), (.012, .012)], (.1, -1, 0))
        for k in range(8): B.append((x, y, h*(.30+.70*k/8), k*2.4+i, (1.15-.75*k/8)*g.uniform(.7, 1.1)))
    for x, y, r in pos[:int(22*largura)]:
        for k in range(3): a = g.uniform(3.4, 6.0); B.append((x+math.cos(a)*r*.8, y+math.sin(a)*r*.8, g.uniform(2.6, 5.2), a, g.uniform(.8, 1.5)))
    ramos(g, B); samambaia(g, [(x+g.normal(0, .5), y-r-.35, g.uniform(.45, .85)) for x, y, r in pos if y < 16]+[(g.choice([-1, 1])*g.uniform(1.6 if largura == 1 else 0, 5*largura), g.uniform(1.5, 10), g.uniform(.4, .8)) for _ in range(int(22*largura))]); chao(g, area, folhas_n)
    if ceu_: ceu(); fachos(g)
    return pos
