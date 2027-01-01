"""PRAIA DO EPISÓDIO 2: areia, mar congelado, onda gigante parada no ar, castelo de gelo, calçadão com prédios e coqueiros (a câmera dá a volta inteira).
Um passe só: cenário com sol de verdade (sombra de corte reto), gente e gelo em tinta chapada. HORA muda sol, céu, neblina e a cor do ar.
python praia.py saida.png largura amostras hora  de(x y z) para(x y z) lente"""
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(_d, *p)) for p in (('..', 'lixo_lendario'), ('..', 'mistura'), ('..', 'sem_poder'), ('..', 'lixo_cel'), ('.',))]
from pecas_cel import *; import mata as MT
HORAS = dict(
 sol=dict(dir=(.50, .62, -.62), sol='#fff0c8', forca=2.5, amb='#b8c4f0', famb=.50, nevoa='#bfe4f6', perto=18, longe=95, ceu=('#2f8fe0', '#7cc8f4', '#fff0cc'), nuv=('#ffffff', '#c4d8f4'), ar='#fff6e8', gelo=('#3f9fe0', '#7fd0f6', '#d4f6ff')),
 frio=dict(dir=(.45, .70, -.60), sol='#d4e8ff', forca=1.55, amb='#8fa4ec', famb=.62, nevoa='#a9c8ee', perto=12, longe=62, ceu=('#39508f', '#7f9fd6', '#d2e6f8'), nuv=('#c8d6f2', '#7f93c8'), ar='#d6e2fa', gelo=('#3a80d4', '#6fbcf0', '#dcf8ff')),
 fim=dict(dir=(-.55, -.62, -.34), sol='#ffc07a', forca=2.5, amb='#a88ae0', famb=.52, nevoa='#ffc4a0', perto=14, longe=80, ceu=('#4a4fa8', '#e88aa0', '#ffd890'), nuv=('#ffe0b0', '#d87a9c'), ar='#ffe8d6', gelo=('#6f7ad8', '#9fc0f0', '#ffe9dc')))
H = dict(HORAS['sol']); AR = (9.0, 5.0); ARENA = [False]; longe_ = lambda x, y, r=6.6: not ARENA[0] or math.hypot(x-AR[0], y-AR[1]) > r   # AR = meio da luta
def nevoa(s, sh):
    """some na cor do horizonte com a distância, em degraus macios"""
    z = s.n('ShaderNodeCameraData').outputs['View Distance']; k = s.conta('MULTIPLY', s.n('ShaderNodeMapRange', {0: z, 1: H['perto'], 2: H['longe']}).outputs[0], .88); return s.n('ShaderNodeMixShader', {0: k, 1: sh, 2: s.n('ShaderNodeEmission', {0: srgb(H['nevoa'])}).outputs[0]}).outputs[0]
def pint(nome, cor=None, esc=2.2, var=.16, fino=14., f2=.07, desenho=None, brilho=0.):
    """cenário pintado: cor (ou a cor do vértice), manchas de pincel em degraus, sol com sombra dura + cor do ar. desenho(s, c) mexe na cor"""
    if bpy.data.materials.get(nome): return bpy.data.materials[nome]
    s = No(nome); p = s.n('ShaderNodeNewGeometry').outputs['Position']; c = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0] if cor is None else srgb(cor)
    for e, v, q in ((esc, var, 3.), (fino, f2, 2.)):
        r = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': e, 'Detail': q}).outputs[0]; c = s.mistura(1., c, s.rampa(r, [(0., (1-v*1.3, 1-v*1.25, 1-v*.9)), (.43, (1-v*.4,)*3), (.53, (1+v*.3,)*3), (.62, (1+v, 1+v*.95, 1+v*.8))], 'CONSTANT'), 'MULTIPLY')
    if desenho: c = desenho(s, c, p)
    am = srgb(H['amb']); e = s.n('ShaderNodeEmission', {0: s.mistura(1., c, am, 'MULTIPLY'), 1: H['famb']*1.55}); d = s.n('ShaderNodeBsdfDiffuse', {0: c}); sh = s.n('ShaderNodeAddShader', {0: e.outputs[0], 1: d.outputs[0]}).outputs[0]
    return s.fim(nevoa(s, sh))
def gelo(nome='gelo', claro=1., transp=0., risca=True, luz=None, corte=(.40, .72)):
    """gelo em desenho: três tons pela direção da face, risco branco, borda que acende"""
    if bpy.data.materials.get(nome): return bpy.data.materials[nome]
    s = No(nome); g = s.n('ShaderNodeNewGeometry'); l = -V(luz or H['dir']).normalized(); l = V((l.x, l.y-.5, l.z)).normalized(); d = s.n('ShaderNodeVectorMath', {0: g.outputs['Normal'], 1: tuple(l)}, operation='DOT_PRODUCT').outputs['Value']; a, b, c_ = [srgb(x) for x in H['gelo']]
    n = s.n('ShaderNodeTexNoise', {'Vector': g.outputs['Position'], 'Scale': 1.5, 'Detail': 3.}).outputs[0]; t = s.conta('ADD', d, s.conta('MULTIPLY', s.conta('SUBTRACT', n, .5), .7)); c = s.rampa(s.conta('ADD', s.conta('MULTIPLY', t, .5), .5), [(0., a), (corte[0], b), (corte[1], c_)], 'CONSTANT')
    if risca: v = s.n('ShaderNodeTexVoronoi', {'Vector': g.outputs['Position'], 'Scale': 1.1}, feature='DISTANCE_TO_EDGE').outputs[0]; c = s.mistura(s.rampa(v, [(0., (.75,)*3), (.016, (0, 0, 0))], 'CONSTANT'), c, srgb('#f4fdff'))
    lw = s.n('ShaderNodeLayerWeight', {0: .35}).outputs[1]; c = s.mistura(s.rampa(lw, [(0., (0, 0, 0)), (.70, (.55,)*3)], 'CONSTANT'), c, srgb('#f0fcff')); co = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; c = s.mistura(1., c, co, 'MULTIPLY'); sh = s.n('ShaderNodeEmission', {0: c, 1: claro}).outputs[0]
    if transp: sh = s.n('ShaderNodeMixShader', {0: s.rampa(lw, [(0., (1-transp,)*3), (.55, (1-transp*.4,)*3), (.8, (1, 1, 1))], 'CONSTANT'), 1: s.n('ShaderNodeBsdfTransparent', {0: (.80, .95, 1, 1)}).outputs[0], 2: sh}).outputs[0]
    return s.fim(nevoa(s, sh))
class Junto:
    """junta caixas, tubos, cones e placas com cor por vértice numa malha só"""
    def __init__(s, nome, mat, traco=.014, liso=False): s.nome, s.mat, s.tr, s.liso = nome, mat, traco, liso; s.v, s.f, s.c = [], [], []
    def poe(s, v, f, cor): k = len(s.v); s.v += [tuple(p) for p in v]; s.f += [tuple(i+k for i in q) for q in f]; c = srgb(cor) if isinstance(cor, str) else cor; s.c += [c]*len(v) if not isinstance(c, list) else c; return s
    def cx(s, c, t, cor, giro=0., incl=0.):
        R = Matrix.Rotation(giro*MT.math.pi/180, 3, 'Z')@Matrix.Rotation(incl*math.pi/180, 3, 'X'); c = V(c); v = [c+R@V((x*t[0]/2, y*t[1]/2, z*t[2]/2)) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]; return s.poe(v, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], cor)
    def tronco(s, P, r, cor, n=8, giro=0., tampa=True):
        """anéis de n lados pelos pontos P com raios r"""
        P = [V(p) for p in P]; v, f = [], []
        for i, p in enumerate(P):
            t = (P[min(i+1, len(P)-1)]-P[max(i-1, 0)]).normalized(); a = t.cross(V((0, 1, 0) if abs(t.y) < .9 else (1, 0, 0))).normalized(); b = t.cross(a); v += [p+(a*math.cos(q)+b*math.sin(q))*max(r[i], 1e-3) for q in np.linspace(0, 2*math.pi, n, endpoint=False)+giro]
        for i in range(len(P)-1): f += [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for j in range(n)]
        if tampa: f += [tuple(range(n))[::-1], tuple((len(P)-1)*n+j for j in range(n))]
        return s.poe(v, f, cor)
    def fim(s):
        if not s.v: return None
        o = malha(s.nome, s.v, s.f, s.mat, liso=s.liso, cor=s.c); s.tr and tracar(o, MT.tinta_fundo(), s.tr); o['cenario'] = 1; return o
def ceu():
    """céu em volta, pintado: degradê e nuvens gordas em dois tons"""
    W, h = 4096, 2048; k = lambda c: np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float); y = np.linspace(1, -1, h)[:, None, None]; a, b, c = [k(x) for x in H['ceu']]; e = np.clip(y*1.5, 0, 1)**.7; im = b+(a-b)*e; im = im+(c-im)*np.clip(1-np.abs(y)/.16, 0, 1)**1.3; im = np.broadcast_to(im, (h, W, 3)).clip(0, 255).astype('uint8'); im = Image.fromarray(im.copy()); g = np.random.default_rng(3); cl, so = H['nuv']
    for i in range(40):
        x0, y0, t = g.uniform(0, W), h*(.5-g.uniform(.03, .24)), g.uniform(.22, .62); B = [(x0+g.normal(0, 130)*t, y0-abs(g.normal(0, 34))*t, g.uniform(34, 88)*t) for _ in range(13)]; cam = Image.new('RGBA', (W, h), (0, 0, 0, 0)) if 0 else None; d = ImageDraw.Draw(im)
        for dx, dy, q, cor in ((0, 10*t, 1.0, so), (-7*t, -12*t, .90, cl)): [d.ellipse((x+dx+w-r*q*1.25, yy+dy-r*q, x+dx+w+r*q*1.25, yy+dy+r*q), fill=cor) for x, yy, r in B for w in (0, -W, W)]
    im = im.filter(ImageFilter.GaussianBlur(1.6)); w = bpy.context.scene.world; w.cycles.sampling_method = 'NONE'; w.cycles_visibility.diffuse = False; w.cycles_visibility.glossy = False; t = w.node_tree; t.nodes.clear(); tc = t.nodes.new('ShaderNodeTexEnvironment'); tc.image = pil_img('ceu_praia', im); bg = t.nodes.new('ShaderNodeBackground'); o = t.nodes.new('ShaderNodeOutputWorld'); t.links.new(tc.outputs[0], bg.inputs[0]); t.links.new(bg.outputs[0], o.inputs[0])
def alt(x, y):
    """altura da areia: duna leve, desce até o mar em y = 6"""
    z = .10*math.sin(x*.55+1)*math.cos(y*.42)+.05*math.sin(x*1.3+y*.9); k = lim((y-3.2)/3.); r = math.hypot(x, y); h = z*(.25+.75*lim((r-3)/4))*(1-k)-.22*k*k; q = lim((7.2-math.hypot(x-AR[0], y-AR[1]))/1.4) if ARENA[0] else 0.; return h*(1-q)-.16*q
def areia():
    def des(s, c, p):
        x = s.n('ShaderNodeSeparateXYZ', {0: p}); n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': .9, 'Detail': 2.}).outputs[0]; o = s.n('ShaderNodeTexWave', {'Vector': p, 'Scale': 1.15, 'Distortion': 7., 'Detail': 2., 'Detail Scale': .7}, bands_direction='Y').outputs[1]; c = s.mistura(1., c, s.rampa(o, [(0., (.90, .86, .84)), (.16, (1, 1, 1))], 'CONSTANT'), 'MULTIPLY')
        m = s.conta('ADD', x.outputs[1], s.conta('MULTIPLY', n, 2.2)); c = s.mistura(s.rampa(s.conta('MULTIPLY', m, .1), [(0., (0, 0, 0)), (.565, (1, 1, 1))], 'CONSTANT'), c, s.mistura(1., c, (.70, .62, .66, 1), 'MULTIPLY'))
        if H is not None and H.get('geada', 0): q = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 1.7, 'Detail': 5., 'Roughness': .65}).outputs[0]; c = s.mistura(s.rampa(s.conta('ADD', q, s.conta('MULTIPLY', x.outputs[1], .035)), [(0., (0, 0, 0)), (.63-.12*H['geada'], (.9,)*3)], 'CONSTANT'), c, srgb('#e4f2ff'))
        return c
    m = pint('areia', '#f2cf94', 1.1, .09, 30., .07, des); n = 130; X = np.linspace(-34, 34, n); Y = np.linspace(-16, 7.5, 60); v = [(x, y, alt(x, y)) for y in Y for x in X]; o = malha('areia', v, [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(59) for i in range(n-1)], m); o['cenario'] = 1
def mar_agua():
    """mar de verão: turquesa em faixas, risco de espuma, beirada molhada"""
    s = No('mar_agua'); p = s.n('ShaderNodeNewGeometry').outputs['Position']; y = s.n('ShaderNodeSeparateXYZ', {0: p}).outputs[1]; n = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: (.35, 1.6, 1)}, operation='MULTIPLY').outputs[0], 'Scale': .8, 'Detail': 3., 'Distortion': .6}).outputs[0]; t = s.conta('ADD', s.conta('MULTIPLY', y, .012), s.conta('MULTIPLY', n, .55)); c = s.rampa(t, [(0., '#bff4ee'), (.27, '#6fe0e0'), (.36, '#38bfe0'), (.50, '#2a98dc'), (.72, '#2478c8')] and [(a, srgb(b)) for a, b in ((0., '#bff4ee'), (.27, '#6fe0e0'), (.36, '#38bfe0'), (.50, '#2a98dc'), (.72, '#2478c8'))], 'CONSTANT'); c = s.mistura(s.rampa(n, [(0., (0, 0, 0)), (.60, (.9,)*3), (.615, (0, 0, 0))], 'CONSTANT'), c, srgb('#ffffff'))
    o = malha('mar', [(-90, 4.6, -.10), (90, 4.6, -.10), (90, 150, -.10), (-90, 150, -.10)], [(0, 1, 2, 3)], s.fim(nevoa(s, s.n('ShaderNodeEmission', {0: c}).outputs[0]))); o['cenario'] = 1
def rinque():
    """chão de gelo da luta, plano em z = 0, com beirada quebrada e pontas"""
    g = np.random.default_rng(12); n = 64; A_ = np.linspace(0, 6.283, n, endpoint=False); q = 6.3*(1+.05*np.sin(A_*3+1)+.04*np.sin(A_*7)+g.normal(0, .025, n)); v = [(AR[0], AR[1], 0)]+[(AR[0]+math.cos(a)*r, AR[1]+math.sin(a)*r, 0) for a, r in zip(A_, q)]+[(AR[0]+math.cos(a)*r*1.02, AR[1]+math.sin(a)*r*1.02, -.45) for a, r in zip(A_, q)]; f = [(0, 1+i, 1+(i+1) % n) for i in range(n)]+[(1+i, 1+n+i, 1+n+(i+1) % n, 1+(i+1) % n) for i in range(n)]; o = malha('rinque', v, f, bpy.data.materials['mar_gelo'], liso=False); tracar(o, MT.tinta_fundo(), .02); o['cenario'] = 1; J = Junto('pontas', gelo(), .014)
    for i in range(54):
        a = g.uniform(0, 6.283); r = 6.3+g.uniform(-.1, .7); h = g.uniform(.25, 1.1); p = V((AR[0]+math.cos(a)*r, AR[1]+math.sin(a)*r, -.2))
        if p.y < 2.2 and p.x < 11.5: continue   # por onde a Nina entra e a câmera filma
        J.tronco([p, p+V((math.cos(a)*h*.4, math.sin(a)*h*.4, h+.2))], [h*.20, .01], (1, 1, 1, 1), 5, a)
    J.fim()
def mar():
    """placas de gelo até o horizonte: rachaduras, neve soprada, blocos empurrados para cima"""
    s = No('mar_gelo'); p = s.n('ShaderNodeNewGeometry').outputs['Position']; a, b, c_ = [srgb(x) for x in H['gelo']]; n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': .55, 'Detail': 4.}).outputs[0]; c = s.rampa(n, [(0., a), (.40, b), (.56, srgb('#a8e2fa')), (.66, srgb('#eef9ff'))], 'CONSTANT')
    for e, w, f in ((.42, .020, .9), (1.3, .018, .55)): vo = s.n('ShaderNodeTexVoronoi', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 1.2}).outputs[1], 1: (.7, .7, 0)}, operation='MULTIPLY').outputs[0]}).outputs[0], 'Scale': e}, feature='DISTANCE_TO_EDGE').outputs[0]; c = s.mistura(s.rampa(vo, [(0., (f,)*3), (w, (0, 0, 0))], 'CONSTANT'), c, srgb('#f8feff') if e < 1 else srgb('#3a78c8'))
    am = srgb(H['amb']); sh = s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeEmission', {0: s.mistura(.55, c, am, 'MULTIPLY'), 1: .55}).outputs[0], 1: s.n('ShaderNodeBsdfDiffuse', {0: s.mistura(.35, c, (0, 0, 0, 1))}).outputs[0]}).outputs[0]; m = s.fim(nevoa(s, sh))
    o = malha('mar', [(-90, 4.6, -.12), (90, 4.6, -.12), (90, 150, -.12), (-90, 150, -.12)], [(0, 1, 2, 3)], m); o['cenario'] = 1; g = np.random.default_rng(5); J = Junto('placas', gelo(), .012)
    for i in range(70):
        x, y = g.uniform(-26, 26), 6.5+g.random()**1.5*34
        if abs(x) < 5 and y < 13 or not longe_(x, y, 7.4) or math.hypot(x-CASTELO.x, y-CASTELO.y) < 8: continue
        t = g.uniform(.4, 1.5)*(1+y*.02); q = g.uniform(0, 6.28); J.tronco([(x, y, -.3), (x+.15*math.cos(q)*t, y+.15*math.sin(q)*t, .10+.35*t*g.random())], [t*.75, t*.68], (1, 1, 1, 1), int(g.integers(4, 7)), q)
    for i in range(46): x, y = g.uniform(-24, 24), g.uniform(5.0, 7.4); t = g.uniform(.1, .4); abs(x) > 2.5 and longe_(x, y) and J.tronco([(x, y, -.25), (x+g.normal(0, .1), y+g.normal(0, .1), t*1.3)], [t*.5, .01], (1, 1, 1, 1), 5, g.uniform(0, 6))
    J.fim()
def m_onda():
    """parede da onda: azul fundo embaixo, turquesa claro em cima, fios d'água parados subindo para a crista"""
    s = No('onda_m'); a, b, c_ = [srgb(x) for x in H['gelo']]; uv = s.n('ShaderNodeSeparateXYZ', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}); u, v = uv.outputs[0], uv.outputs[1]; P = s.n('ShaderNodeCombineXYZ', {0: s.conta('MULTIPLY', u, 34.), 1: s.conta('MULTIPLY', v, 3.2)}).outputs[0]; n = s.n('ShaderNodeTexNoise', {'Vector': P, 'Scale': 1.5, 'Detail': 3., 'Distortion': .8}).outputs[0]
    t = s.conta('ADD', v, s.conta('MULTIPLY', s.conta('SUBTRACT', n, .5), .55)); c = s.rampa(t, [(0., MT_cor(a, .62)), (.22, MT_cor(a, .82)), (.40, a), (.58, b), (.76, c_), (.90, srgb('#ffffff'))], 'CONSTANT'); f = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeCombineXYZ', {0: s.conta('MULTIPLY', u, 60.), 1: s.conta('MULTIPLY', v, 2.4)}).outputs[0], 'Scale': 1.7, 'Detail': 2., 'Distortion': 1.4}).outputs[0]
    c = s.mistura(s.rampa(f, [(0., (0, 0, 0)), (.60, (.75,)*3), (.64, (0, 0, 0))], 'CONSTANT'), c, srgb('#dff8ff')); g = s.n('ShaderNodeNewGeometry'); vo = s.n('ShaderNodeTexVoronoi', {'Vector': g.outputs['Position'], 'Scale': .8}, feature='DISTANCE_TO_EDGE').outputs[0]; c = s.mistura(s.rampa(vo, [(0., (.55,)*3), (.014, (0, 0, 0))], 'CONSTANT'), c, srgb('#f4fdff')); return s.fim(nevoa(s, s.n('ShaderNodeEmission', {0: c}).outputs[0]))
def MT_cor(c, f): return (c[0]*f, c[1]*f, c[2]*(.3+.7*f), 1)
PERF = [(9.6, -.3), (9.0, .6), (8.55, 1.7), (8.45, 2.9), (8.55, 4.0), (8.3, 5.1), (7.6, 5.9), (6.6, 6.35), (5.55, 6.25), (4.75, 5.75), (4.25, 5.05), (4.02, 4.35)]
def onda(dx=0.):
    """a onda parada no ar: parede côncava, crista que passa por cima da areia, espuma virada pedra, pingentes"""
    g = np.random.default_rng(9); nx, n = 74, 46; X = np.linspace(-17, 6.2, nx); pf = spline([V((0, a, b)) for a, b in PERF], n-1); fo = [p+(V((0, 1.15, .55)) if i < n*.45 else V((0, .55+.9*(1-i/n), .75*(1-((i/n-.45)/.55)**3)))) for i, p in enumerate(pf)]; v, c = [], []
    for lad, Q in ((0, pf), (1, fo)):
        for i, x in enumerate(X):
            k = lim((x+17)/5)*lim((6.2-x)/3.2); k = .18+.82*suave(k); k *= 1+.06*math.sin(x*.7)+.04*math.sin(x*1.9+1)
            for j, p in enumerate(Q):
                u = j/(n-1); w = .10*math.sin(x*2.3+j*.22)*u+.07*math.sin(x*5.1+j*.35); v.append((x+.35*math.sin(j*.13+x*.4)*u, 9.4-(9.4-p.y)*(.35+.65*k)+w, -.3+(p.z+.3)*k+w*.6)); r = .5+.5*math.sin(x*3.1+1.8*math.sin(j*.16)+j*.05); t = (.66 if r < .25 else 1.)*(.72+.40*u); es = u > .80+.07*math.sin(x*4); q = (1.25, 1.18, 1.10, 1) if es and lad == 0 else (t, t*1.0, min(1.1, t*1.05), 1); c.append(q)
    I = lambda l, i, j: l*nx*n+i*n+j; f = [(I(0, i, j), I(0, i, j+1), I(0, i+1, j+1), I(0, i+1, j)) for i in range(nx-1) for j in range(n-1)]+[(I(1, i, j), I(1, i+1, j), I(1, i+1, j+1), I(1, i, j+1)) for i in range(nx-1) for j in range(n-1)]+[(I(0, i, n-1), I(1, i, n-1), I(1, i+1, n-1), I(0, i+1, n-1)) for i in range(nx-1)]+[(I(0, i, j), I(1, i, j), I(1, i, j+1), I(0, i, j+1)) if i else (I(0, i, j), I(0, i, j+1), I(1, i, j+1), I(1, i, j)) for i in (0, nx-1) for j in range(n-1)]
    uv = [(i/(nx-1), j/(n-1)) for _ in (0, 1) for i in range(nx) for j in range(n)]; o = malha('onda', v, f, m_onda(), uv); tracar(o, MT.tinta_fundo(), .035); o['cenario'] = 1; E = Junto('espuma', gelo('gelo_neve', 1.05, risca=False), .016, True); P = Junto('pingente', gelo(), .010)
    for i in range(nx-1): # bolas de espuma na crista e pingentes na ponta
        p = V(v[I(0, i, n-1)]); q = V(v[I(1, i, n-1)]); m = (p+q)/2
        for _ in range(3): r = g.uniform(.16, .40); c0 = m+V((g.uniform(-.2, .2), g.normal(0, .16), g.normal(.05, .16))); bola(E, c0, r, (1.18, 1.16, 1.12, 1))
        for _ in range(2): a = p+V((g.uniform(-.17, .17), g.uniform(-.1, .25), .05)); L = g.uniform(.25, 1.25)*(1.2-.5*abs(math.sin(i))); P.tronco([a, a+V((g.normal(0, .03), g.normal(0, .03), -L))], [g.uniform(.05, .11), .004], (1.05, 1.05, 1.05, 1), 6)
    for _ in range(34): x = g.uniform(-9, 4.5); p = V((x, g.uniform(3.0, 4.4), g.uniform(3.4, 6.4))); bola(E, p, g.uniform(.03, .10), (1.15, 1.15, 1.1, 1), 1)   # gotas paradas no ar
    for q_ in (o, E.fim(), P.fim()): q_.location.x = dx
_ic = {}
def bola(J, c, r, cor, det=2):
    if det not in _ic: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=det, radius=1); o = bpy.context.object; _ic[det] = ([V(p.co) for p in o.data.vertices], [tuple(q.vertices) for q in o.data.polygons]); bpy.data.objects.remove(o)
    v, f = _ic[det]; c = V(c); J.poe([c+V((p.x*r, p.y*r, p.z*r*.9)) for p in v], f, cor)
CASTELO = V((12.5, 23, 0))
def castelo(sobe=1.):
    """torres de gelo em volta do portão, com ameias, pontas e janela acesa. sobe 0..1: nasce do chão"""
    g = np.random.default_rng(2); J = Junto('castelo', gelo('gelo_cast'), .05); A = Junto('janelas', aceso_('cast_luz', '#aef4ff'), 0); N = Junto('neve_cast', gelo('gelo_neve', 1.05, risca=False), .03); b = (1, 1, 1, 1)
    def torre(x, y, r, h, n=7):
        J.tronco([(x, y, -1), (x, y, h*.5), (x, y, h)], [r*1.15, r, r*.94], b, n, .3); J.tronco([(x, y, h), (x, y, h+r*.35), (x, y, h+r*.9)], [r*1.0, r*1.32, r*1.32], (1.06, 1.06, 1.05, 1), n, .3); N.tronco([(x, y, h+r*.88), (x, y, h+r*1.05)], [r*1.36, r*1.20], (1.1, 1.1, 1.08, 1), n, .3); J.tronco([(x, y, h+r*.9), (x+g.normal(0, .1), y, h+r*3.9)], [r*1.0, .02], (.94, .97, 1.05, 1), n, .3)
        for q in range(3): z = h*(.35+.22*q); A.cx((x-r*.2, y-r*1.0, z), (r*.28, .12, r*.60), '#c8f8ff')
        for a in np.linspace(0, 6.28, 7, endpoint=False): J.tronco([(x+math.cos(a)*r*1.2, y+math.sin(a)*r*1.2, h+r*.3), (x+math.cos(a)*r*1.22, y+math.sin(a)*r*1.22, h-r*g.uniform(.3, 1.1))], [r*.13, .01], b, 5)
    for x, y, r, h in ((0, 3, 2.2, 15), (-4.6, 1, 1.5, 9.5), (4.6, 1.2, 1.5, 10.5), (-2.5, -1.2, 1.1, 7.2), (2.5, -1.2, 1.1, 7.6), (-7.4, 3, 1.1, 6.6), (7.4, 3, 1.2, 7.4), (-1.6, 5, 1.2, 18.5), (3, 6, 1.0, 13)): torre(x, y, r, h)
    J.cx((0, .2, 2.4), (9, 1.6, 6), b); [J.cx((x, -.4, 5.7), (.55, .8, .7), b) for x in np.arange(-4, 4.1, 1.05)]; D = Junto('boca', aceso_('cast_boca', '#16306e'), 0); D.tronco([(0, -.62, 1.2), (0, -.70, 1.2)], [1.5, 1.5], '#16306e', 16); D.cx((0, -.66, .2), (3., .1, 2.4), '#16306e')
    for i in range(44): a = g.uniform(-3.5, .3) if i % 2 else g.uniform(0, 6.28); q = g.uniform(6.5, 11); p = V((math.cos(a)*q, math.sin(a)*q*.6, -.4)); h = g.uniform(1.2, 4.2); J.tronco([p, p+V((math.cos(a)*h*.35, math.sin(a)*h*.35, h))], [h*.17, .01], b, 5, a)
    L = [o for o in (J.fim(), A.fim(), N.fim(), D.fim()) if o]; r = bpy.data.objects.new('castelo', None); bpy.context.scene.collection.objects.link(r); [setattr(o, 'parent', r) for o in L]; r.location = CASTELO+V((0, 0, -24*(1-sobe))); r.rotation_euler = (0, 0, .22); return r
def aceso_(n, cor, f=1.):
    if bpy.data.materials.get(n): return bpy.data.materials[n]
    s = No(n); return s.fim(nevoa(s, s.n('ShaderNodeEmission', {0: srgb(cor), 1: f}).outputs[0]))
def coqueiro(T, F, x, y, h, g):
    z = alt(x, y) if y > -14 else 1.2; t = g.normal(0, .35, 2); P = [V((x+t[0]*u*u*h*.5, y+t[1]*u*u*h*.3, z-.2+h*u)) for u in np.linspace(0, 1, 10)]
    for i in range(9): T.tronco([P[i], P[i+1]], [.19-.009*i+.03, .16-.009*i], ('#b98a5a', '#a4764c')[i % 2], 9)
    c = P[-1]
    for i in range(13):
        a = i*2.4+g.normal(0, .1); e = .55-.11*(i % 5)+g.normal(0, .05); L = g.uniform(1.9, 2.7); d = V((math.cos(a), math.sin(a), 0)); w = V((-d.y, d.x, 0)); q = [c+d*L*u*(1-.15*u)+V((0, 0, L*(e*u*1.6-1.05*u*u))) for u in np.linspace(0, 1, 9)]; co = ('#2f9a52', '#49b84e', '#7fd04c', '#237a50')[i % 4]
        for k in range(8): # folíolos dos dois lados da nervura
            for l in (-1, 1):
                for j in (0, .5): p = q[k].lerp(q[k+1], j); u = (k+j)/8; r = .62*math.sin(math.pi*(.12+.86*u))**.8; F.poe([p, p+(q[k+1]-q[k])*.42, p+(q[k+1]-q[k])*1.2+w*l*r+V((0, 0, -.28*r))], [(0, 1, 2)] if l > 0 else [(0, 2, 1)], co)
    for i in range(4): bola(T, c+V((math.cos(i*1.6)*.2, math.sin(i*1.6)*.2, -.14)), .13, '#7a4c30')
def guardasol(J, x, y, c1, c2, giro=0., h=2.15, aberto=True, tomba=0.):
    z = alt(x, y); R = Matrix.Rotation(tomba, 3, 'Y'); o = V((x, y, z)); J.tronco([o-V((0, 0, .1)), o+R@V((0, 0, h+.1))], [.028, .026], '#f4ecdc', 8); n = 8; r = 1.25; K = 5
    for i in range(n): # gomos abaulados
        a0, a1 = [(i+k)/n*6.283+giro for k in (0, 1)]; co = (c1, c2)[i % 2]; v = [o+R@V((math.cos(a)*r*math.sin(u*1.25)/math.sin(1.25), math.sin(a)*r*math.sin(u*1.25)/math.sin(1.25), h-.62*(1-math.cos(u*1.25))/(1-math.cos(1.25)))) for u in np.linspace(0, 1, K+1) for a in (a0, (a0+a1)/2, a1)]; f = [(k*3+j, (k+1)*3+j, (k+1)*3+j+1, k*3+j+1) for k in range(K) for j in (0, 1)]; J.poe(v, f, co); J.poe([p-V((0, 0, .012)) for p in v], [q[::-1] for q in f], MT_mul(co, .78)); e = v[-3:]; J.poe([e[0], e[1], e[2], e[2]+R@V((0, 0, -.14)), e[1]+R@V((0, 0, -.20)), e[0]+R@V((0, 0, -.14))], [(0, 1, 4, 5), (1, 2, 3, 4), (5, 4, 1, 0), (4, 3, 2, 1)], co)
def MT_mul(c, f): return '#'+''.join('%02x' % max(0, min(255, int(int(c[i:i+2], 16)*f))) for i in (1, 3, 5))
def espregui(J, x, y, giro, cor, c2='#fff6e0'):
    """cadeira de praia de lona: pés em xis e pano listrado. origem no assento"""
    R = Matrix.Rotation(giro*math.pi/180, 3, 'Z'); z = alt(x, y); L = lambda p: V((x, y, z))+R@V(p); m = '#c98a4e'
    for l in (-.34, .34): J.tronco([L((l, -.62, .30)), L((l, .62, 1.10))], [.024, .024], m, 6); J.tronco([L((l, -.50, .0)), L((l, .22, .84))], [.024, .024], m, 6); J.tronco([L((l, .52, .0)), L((l, -.30, .52))], [.024, .024], m, 6)
    c = [(-.62, .31), (-.34, .25), (-.05, .24), (.14, .42), (.36, .76), (.60, 1.10)]; P = spline([V((0, a, b)) for a, b in c], 16)
    for i in range(6): a, b = -.31+.62*i/6, -.31+.62*(i+1)/6; co = (cor, c2)[i % 2]; v = [L((u, p.y, p.z)) for p in P for u in (a, b)]; f = [(k*2, k*2+1, k*2+3, k*2+2) for k in range(16)]; J.poe(v, f, co); J.poe([p-V((0, 0, .008)) for p in v], [q[::-1] for q in f], MT_mul(co, .74))
def tralha_praia(limpo=()):
    g = np.random.default_rng(4); J = Junto('tralha', pint('pano', None, 3., .05, 30., .03), .010)
    for x, y, a, b, t in ((-3.7, 2.1, '#ff5a5a', '#fff4e0', .10), (3.9, 2.6, '#2fb0c8', '#ffe27a', -.08), (-7.0, -1., '#ffb02f', '#fff4e0', .05), (7.4, -.6, '#8a5ad8', '#ffe9f4', -.1), (-9.4, 3.0, '#3fc07a', '#fff4e0', .1), (10.4, 2.4, '#ff7ab0', '#fff4e0', .06), (-5.2, -5., '#3f8ae8', '#fff4e0', -.06), (5.6, -5.4, '#ff8a3a', '#fff4e0', .1), (-12, -3, '#ff5a5a', '#ffe27a', 0), (13, -3, '#2fb0c8', '#fff4e0', 0)): longe_(x, y) and guardasol(J, x, y, a, b, g.uniform(0, 1), 2.1, tomba=t)
    for x, y, q, a in ((-4.2, 1.5, 12, '#2fa0d8'), (4.4, 2.0, -16, '#ff7a4a'), (-7.6, -1.5, 30, '#8a5ad8'), (8.0, -1.1, -30, '#3fc07a'), (-9.9, 2.4, 20, '#ff5a8a')): longe_(x, y) and espregui(J, x, y, q, a)
    for x, y, q, a, b in ((-5.6, 1.2, 15, '#ffd23a', '#ff7a4a'), (6.0, 1.3, -20, '#ff9ac0', '#ffffff'), (-6.4, -4.4, 70, '#6ad0e0', '#ffffff'), (5.0, -4.2, 30, '#b8e07a', '#4aa85a')): # toalha listrada na areia
        if not longe_(x, y): continue
        R = Matrix.Rotation(q*math.pi/180, 3, 'Z')
        for i in range(7): v = [V((x, y, 0))+R@V((u, w, 0)) for u, w in ((-.42, -.9+i*.257), (.42, -.9+i*.257), (.42, -.9+(i+1)*.257), (-.42, -.9+(i+1)*.257))]; J.poe([V((p.x, p.y, alt(p.x, p.y)+.022)) for p in v], [(0, 1, 2, 3)], (a, b)[i % 2])
    for x, y, c, d in ((-8.4, 1.0, '#ff5a5a', '#ffe27a'), (-8.0, .6, '#2fb0c8', '#ffffff'), (8.8, 1.6, '#ffb02f', '#ff5a8a')): # pranchas fincadas
        if not longe_(x, y): continue
        o = V((x, y, alt(x, y)-.3)); n = 14; w = lambda u: .27*math.sin(math.pi*min(.97, .10+u*.90))**.6; v = [o+V((s_*w(i/n), e+.05*math.sin(i/n*3), i/n*2.3)) for e in (-.03, .03) for i in range(n+1) for s_ in (-1, 1)]; q = 2*(n+1); f = [(i*2, i*2+1, i*2+3, i*2+2) for i in range(n)]+[(q+i*2+1, q+i*2, q+i*2+2, q+i*2+3) for i in range(n)]+[(i*2, i*2+2, q+i*2+2, q+i*2) for i in range(n)]+[(i*2+3, i*2+1, q+i*2+1, q+i*2+3) for i in range(n)]; J.poe(v, f, [srgb(c if (i//2) % 15 not in (8, 9, 10) else d) for i in range(len(v))])
    for x, y, r, c in ((-2.9, 3.2, .24, '#ff5a5a'), (5.3, .2, .24, '#ffd23a'), (-6.2, 2.6, .2, '#3f8ae8')):
        if not longe_(x, y): continue
        n, k = 12, 8; z = alt(x, y)+r; v = [V((x, y, z))+V((r*math.sin(b)*math.cos(a), r*math.sin(b)*math.sin(a), r*math.cos(b))) for b in np.linspace(0.01, 3.13, k+1) for a in np.linspace(0, 6.283, n, endpoint=False)]; [J.poe([v[i*n+j], v[(i+1)*n+j], v[(i+1)*n+(j+1) % n], v[i*n+(j+1) % n]], [(0, 1, 2, 3)], c if j//2 % 2 else '#fff6e8') for i in range(k) for j in range(n)]
    for x, y in ((-2.2, 4.0), (6.6, 3.4)): # castelinho de areia e balde
        if not longe_(x, y): continue
        z = alt(x, y); [J.tronco([(x+a, y+b, z), (x+a, y+b, z+h)], [r, r*.82], '#e6bc7e', 10) for a, b, r, h in ((0, 0, .30, .30), (0, 0, .17, .56), (-.3, -.1, .12, .38), (.3, -.1, .12, .36), (.05, -.34, .11, .22))]; J.tronco([(x, y, z+.56), (x, y, z+.86)], [.008, .008], '#8a5a3a', 5); J.poe([(x, y, z+.86), (x, y, z+.72), (x+.20, y, z+.79)], [(0, 1, 2), (2, 1, 0)], '#ff4a4a'); J.tronco([(x+.7, y-.2, z), (x+.7, y-.2, z+.24)], [.10, .14], '#2fa0e8', 12)
    for i in range(70): x, y = g.uniform(-14, 14), g.uniform(-9, 4.4); abs(x) < 1.6 and y < 2 or J.tronco([(x, y, alt(x, y)-.02), (x+.01, y, alt(x, y)+g.uniform(.02, .07))], [g.uniform(.03, .09), .02], ('#fff0e0', '#ffc8b0', '#d8b8a8', '#c8a48c')[i % 4], 6)
    # posto do salva-vidas
    x, y = -11.5, -1.5; z = alt(x, y); [J.tronco([(x+a*1.1, y+b*1.0, z-.2), (x+a*.8, y+b*.8, z+2.1)], [.07, .06], '#fff4e0', 6) for a in (-1, 1) for b in (-1, 1)]; J.cx((x, y, z+2.15), (2.2, 2.2, .12), '#e8b878'); J.cx((x, y+.2, z+3.0), (1.6, 1.4, 1.6), '#ff5a4a'); J.cx((x, y+.2, z+3.2), (1.64, 1.44, .30), '#fff4e0'); J.poe([(x-1.2, y-.9, z+3.8), (x+1.2, y-.9, z+3.8), (x+1.2, y+1.2, z+3.8), (x-1.2, y+1.2, z+3.8), (x-1.2, y+.15, z+4.6), (x+1.2, y+.15, z+4.6)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)], '#ffe27a'); [J.cx((x+1.5+.12*i, y, z+1.9-.3*i), (.1, .8, .05), '#e8b878') for i in range(6)]
    J.fim()
def calcadao():
    """atrás da areia: mureta, calçada de ondas, coqueiros, quiosque, prédios com varanda e toldo"""
    g = np.random.default_rng(6); J = Junto('orla', pint('orla', None, 1.6, .07, 12., .04), .022); A = Junto('orla_luz', aceso_('orla_luz', '#ffe6a0', 1.), 0); Z = 1.0
    J.cx((0, -13.4, .3), (80, .5, 1.6), '#f6e6cc'); J.cx((0, -13.35, 1.14), (80, .66, .14), '#fff8ea'); J.cx((0, -17.5, .46), (80, 8, 1.), '#f4ead8')
    for k in range(4): # ondas pretas da calçada
        y = -14.4-k*.95; X = np.linspace(-34, 34, 150); v = [(x, y+.32*math.sin(x*1.5)+d, .975) for x in X for d in (-.20, .20)]; J.poe(v, [(i*2, i*2+2, i*2+3, i*2+1) for i in range(149)], '#3a3450')
    J.cx((0, -21.6, .46), (80, 1.2, 1.1), '#d8cfc4'); J.cx((0, -25, .40), (80, 6, 1.), '#6a6a80'); P = ('#ff9a7a', '#ffd27a', '#8ad0c8', '#f4a8c0', '#a8c8f0', '#ffe8c0', '#b8d890', '#d0b0e8'); x = -38
    i = 0
    while x < 38:
        w = g.uniform(4.6, 7.); n = int(g.integers(3, 8)); c = P[i % 8]; y = -31; h = n*1.9+1.6; J.cx((x+w/2, y, h/2+.9), (w-.15, 6, h), c); J.cx((x+w/2, y+.1, h+1.0), (w+.1, 6.3, .30), MT_mul(c, .80))
        for a in range(n):
            z = 3.5+a*1.9; q = max(2, int(w/1.7))
            for b in range(q):
                u = x+(b+.5)*w/q; J.cx((u, y+3.02, z+.1), (.98, .10, 1.28), '#fff8ea'); J.cx((u, y+3.08, z+.1), (.78, .06, 1.08), '#7ac4e4' if (a+b+i) % 3 else '#bfeaf6'); J.cx((u, y+3.11, z+.1), (.06, .05, 1.08), '#fff8ea')
                if (a+i) % 2 == 0: J.cx((u, y+3.35, z-.58), (1.3, .75, .10), '#fff8ea'); [J.cx((u+e, y+3.68, z-.28), (.05, .05, .55), MT_mul(c, .7)) for e in np.linspace(-.58, .58, 6)]; J.cx((u, y+3.68, z+.0), (1.3, .07, .07), MT_mul(c, .7)); (b+a) % 2 and [bola(J, (u+e, y+3.6, z-.42), .17, ('#3fa85a', '#6ac84e')[k % 2], 1) for k, e in enumerate((-.35, 0, .35))]
        for b in range(int(w/1.0)): u = x+.5+b; co = ('#ff5a5a', '#2fb0c8', '#ffb02f', '#3fc07a')[i % 4] if b % 2 else '#fff8ea'; J.poe([(u-.5, y+3.0, 2.95), (u+.5, y+3.0, 2.95), (u+.5, y+4.2, 2.45), (u-.5, y+4.2, 2.45)], [(0, 1, 2, 3), (3, 2, 1, 0)], co); A.cx((u, y+3.04, 1.85), (.9, .06, 1.2), '#ffe9a8')
        x += w; i += 1
    for x in np.arange(-32, 33, 8.): J.tronco([(x, -21.2, .9), (x, -21.2, 4.6), (x, -20.5, 5.0)], [.07, .05, .04], '#4a4a6a', 7); bola(A, (x, -20.4, 4.9), .2, '#fff2c8', 1)
    for x, c in ((-9, '#ff7a4a'), (10, '#2fb0a0')): # quiosque de coco
        J.cx((x, -15.6, 1.7), (2.6, 1.8, 1.5), c); J.cx((x, -14.65, 2.5), (2.9, .5, .10), '#e8b878'); J.cx((x, -15.6, 3.3), (2.4, 1.6, 1.7), '#fff0d4'); A.cx((x, -14.78, 3.2), (2.0, .05, 1.1), '#ffd88a'); J.tronco([(x, -15.5, 4.0), (x, -15.5, 5.3)], [2.1, .08], '#d8a860', 12); [bola(J, (x-.9+.35*k, -14.6, 2.66), .13, '#4aa84a', 1) for k in range(5)]
    J.fim(); A.fim(); T = Junto('tronco', pint('tronco', None, 5., .10), .016); F = Junto('palha', pint('palha', None, 2., .06), 0)
    for x, y, h in ((-15, -12.2, 6.5), (-10.5, -12.6, 7.6), (-4.5, -12.4, 6.9), (2.5, -12.6, 7.8), (8.2, -12.3, 6.6), (14, -12.5, 7.4), (-17, 1.5, 6.8), (-19, -5, 7.5), (17, 0., 7.2), (19.5, -5.5, 6.6), (22, 3, 7), (-23, 3.4, 7)): coqueiro(T, F, x, y, h, g)
    T.fim(); F.fim(); M = Junto('morro', pint('morro', None, .22, .16, 1.2, .10), .06, True)
    for x, y, r, h, c in ((-52, 46, 15, 17, '#3f8a6a'), (-68, 24, 18, 24, '#357a66'), (58, 50, 17, 19, '#3f8a6a'), (72, 26, 16, 26, '#357a66'), (44, 74, 14, 15, '#5a9a80')): # morros arredondados dos dois lados da baía
        n, k = 28, 12; a = g.uniform(0, 6); v = [(x+math.cos(q)*r*(1-u**2.4)**.5*(1+.10*math.sin(3*q+a)), y+math.sin(q)*r*.7*(1-u**2.4)**.5, -1+h*u*(1+.05*math.sin(2*q+a))) for u in np.linspace(0, .995, k) for q in np.linspace(0, 6.283, n, endpoint=False)]; M.poe(v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(k-1) for j in range(n)]+[tuple((k-1)*n+j for j in range(n))], c)
    M.fim()
def astro():
    l = bpy.data.lights.new('astro', 'SUN'); l.energy = H['forca']; l.color = srgb(H['sol'])[:3]; l.angle = 0.; o = bpy.data.objects.new('astro', l); o.rotation_euler = V(H['dir']).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def monta(hora='sol', cast=None, geada=0., onda_=True, orla=True, agua=False, arena=False):
    """tudo no lugar. cast = None (não existe ainda), 0..1 (quanto subiu). devolve dict com o castelo"""
    H.clear(); H.update(HORAS[hora]); H['geada'] = geada; ceu(); astro(); ARENA[0] = arena; areia(); mar_agua() if agua else mar(); arena and rinque(); onda_ is not False and not agua and onda(0. if onda_ is True else onda_); tralha_praia(); orla and calcadao(); c = castelo(cast) if cast is not None else None; luz_gente(H['ar']); MT.traco_sem_sombra(); [setattr(m.cycles, 'emission_sampling', 'NONE') for m in bpy.data.materials]; return dict(castelo=c)
if __name__ == '__main__':
    a = sys.argv; limpar(); cam = MT.camera(int(a[2])); import time; t = time.time(); monta(a[4], float(os.environ['CAST']) if 'CAST' in os.environ else None, float(os.environ.get('GEADA', 0))); q = [float(x) for x in a[5:]]; MT.mira(cam, q[:3], q[3:6], q[6]); sc = bpy.context.scene; sc.cycles.samples = int(a[3]); sc.render.filepath = a[1]; print('monta', round(time.time()-t, 1)); t = time.time(); bpy.ops.render.render(write_still=True); print('OK', round(time.time()-t, 1))
