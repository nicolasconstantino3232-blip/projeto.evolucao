"""CENÁRIOS PINTADOS. python cenarios.py <nome> <saida.png> [largura]     nomes: pantano cidade abandonada deserto neve vulcao gruta reino
Cada cenário = terreno + peças grandes + detalhe perto da lente + céu, luz e névoa na mesma cor. Acabamento (brilho, chuva, neve, brasa): acaba.py"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import floresta as fl, ambiente as amb, modelo as M; from modelo import pil_img; from texturas import textura; from PIL import Image, ImageDraw, ImageFont
from movimento import MAO
C = amb.CLIMAS; C.update({
 'pantano':    dict(alto='#2f4a52', meio='#7f9a78', baixo='#e2dc9a', nuvem='#b4bf94', nsomb='#54706a', disco='#fffbe0', halo='#f3e59a', pos=(.66, .30), r=.05, sol='#f2e39c', forca=9., dir=(.40, .60), amb='#86a890', famb=.95, nevoa=('#93a77c', 3.5, 24), pele='#dfe6c4', cheia='#dfe8b8', borda='#fff2b0', baixa=(.60, .66, .62), cheiaE=230),
 'cidade':     dict(alto='#120f33', meio='#3a2a70', baixo='#a04a96', nuvem='#6a4a9c', nsomb='#251d52', disco='#f4f0ff', halo='#b48cff', pos=(.62, .15), r=.05, sol='#9a8cff', forca=2.2, dir=(.3, .9), amb='#6a5cae', famb=.60, nevoa=('#6a3f92', 9, 46), pele='#c4b4e6', cheia='#c8a8f0', borda='#ff8adf', baixa=(.75, .60, .85), estrelas=1, lua=1, camadas=(0,)),
 'abandonada': dict(alto='#6f93b0', meio='#d8c49a', baixo='#fbe7b4', nuvem='#fff0cf', nsomb='#b09f94', disco='#fffbe6', halo='#ffe29a', pos=(.60, .30), r=.05, sol='#ffdf9c', forca=13., dir=(.16, .62), amb='#a4b0b8', famb=1.05, nevoa=('#cdbd98', 7, 46), pele='#f6ead2', cheia='#ffeacc', borda='#ffe6a8', baixa=(.86, .88, .86), cheiaE=420),
 'deserto':    dict(alto='#2f7fc4', meio='#86c0e0', baixo='#fbe6b8', nuvem='#fffaf0', nsomb='#d8c4b8', disco='#ffffff', halo='#fff0b0', pos=(.24, .17), r=.05, sol='#ffd49a', forca=7.4, dir=(-1.3, .85), amb='#a4a8d4', famb=.62, nevoa=('#eccb9c', 12, 60), pele='#fbeedc', cheia='#ffd8b4', borda='#fff0c4', baixa=(.98, .94, .90)),
 'neve':       dict(alto='#0c1a44', meio='#1f4a80', baixo='#6fa4c8', nuvem='#7fa6d0', nsomb='#2c4c80', disco='#f6faff', halo='#a8d8ff', pos=(.76, .13), r=.045, sol='#b4d0ff', forca=6., dir=(.6, .75), amb='#5f86c0', famb=.62, nevoa=('#5f8fc0', 9, 84), pele='#c0cdec', cheia='#a8c4f0', borda='#d8f4ff', baixa=(.92, .96, 1.), estrelas=1, lua=1, aurora=1, camadas=(0,)),
 'vulcao':     dict(alto='#1c0d18', meio='#6a2420', baixo='#ff8a3c', nuvem='#8a3a30', nsomb='#2c141c', disco='#ffb060', halo='#ff6a28', pos=(.56, .36), r=.001, sol='#ff9a5c', forca=3.0, dir=(.3, .6), amb='#7a4a58', famb=.50, nevoa=('#74302c', 9, 64), pele='#f0b89c', cheia='#ff9a6a', borda='#ffb060', baixa=(.95, .70, .60), camadas=(0, 1)),
 'reino':      dict(alto='#3a8ee6', meio='#8fd0fa', baixo='#fdeed8', nuvem='#ffffff', nsomb='#b4cbf0', disco='#ffffff', halo='#fff2c0', pos=(.76, .12), r=.05, sol='#fff0cc', forca=11., dir=(.8, .95), amb='#a4c4f0', famb=.75, nevoa=('#bfdcf4', 20, 130), pele='#faf4f0', cheia='#fff2e2', borda='#fff6d8', baixa=(1, 1, 1))})
_malha = malha
def malha(nome, vs, fs, mat=None, uv=None, liso=True, cor=None, pai=None): return _malha(nome, vs, fs, mat, uv, liso, cor if cor is not None else [(1, 1, 1, 1)]*len(vs), pai)
sc = None; LIN = lambda h, k=1.: tuple(np.append(np.array(srgb(h)[:3])*k, 1))
# ---------- peças ----------
class Monte:
    """junta milhares de caixas e placas em uma malha por material"""
    def __init__(s): s.d = {}
    def poe(s, m, vs, fs, cor=(1, 1, 1, 1)):
        v, f, c = s.d.setdefault(m.name, (m, [], [], []))[1:]; b = len(v); v += [tuple(x) for x in vs]; f += [tuple(b+i for i in q) for q in fs]; c += [cor]*len(vs)
    def caixa(s, m, a, b, cor=(1, 1, 1, 1), giro=None, eixo=None):
        P = [V((x, y, z)) for z in (a[2], b[2]) for y in (a[1], b[1]) for x in (a[0], b[0])]
        if giro: e = V(eixo) if eixo else (V(a)+V(b))/2; R = Euler(giro).to_matrix(); P = [e+R@(p-e) for p in P]
        s.poe(m, P, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], cor)
    def fim(s, chanfro=0., liso=False):
        R = []
        for m, v, f, c in s.d.values():
            o = malha('monte_'+m.name, v, f, m, cor=c, liso=liso); R.append(o)
            if chanfro: b = o.modifiers.new('b', 'BEVEL'); b.width = chanfro; b.segments = 1; b.limit_method = 'ANGLE'
        s.d = {}; return R
def tubo(nome, P, raios, mat, lados=14, n=24, gomos=0, fundo=.22, cor=None, tampa=True):
    """tubo por pontos; gomos = sulcos ao longo (cacto, coluna)"""
    c = spline(P, n) if len(P) > 1 else P; vs, fs = [], []; lado = V((1, 0, 0))
    for i, p in enumerate(c):
        t = (c[min(i+1, n)]-c[max(i-1, 0)]).normalized(); lado = (lado-t*lado.dot(t)); lado = lado.normalized() if lado.length > 1e-3 else t.orthogonal().normalized(); d = t.cross(lado); u = i/n*(len(raios)-1); k = min(int(u), len(raios)-2); r = mix(raios[k], raios[k+1], suave(u-k))
        for j in range(lados): a = j/lados*2*math.pi; q = r*(1-(fundo*(.5-.5*math.cos(a*gomos)) if gomos else 0)); vs.append(p+(lado*math.cos(a)+d*math.sin(a))*q)
    fs = [(i*lados+j, i*lados+(j+1) % lados, (i+1)*lados+(j+1) % lados, (i+1)*lados+j) for i in range(n) for j in range(lados)]
    if tampa: fs += [tuple(range(lados))[::-1], tuple(n*lados+j for j in range(lados))]
    return malha(nome, vs, fs, mat, cor=[cor or (1, 1, 1, 1)]*len(vs))
def torno(nome, x, y, perfil, mat, seed=0, lados=96, ang=.16, sulco=.05, liso=True, amassa=1.):
    """sólido de revolução irregular: mesa de deserto, vulcão, ilha. perfil = [(z, raio)]"""
    g = np.random.default_rng(seed); a = np.arange(lados)/lados*2*np.pi; f = lambda n0, n1: sum(g.normal()*np.sin(a*k+g.uniform(0, 6.28))/k**.6 for k in range(n0, n1)); gr = f(2, 6)*ang; fi = np.abs(f(9, 22))*sulco; vs = []
    for i, (z, r) in enumerate(perfil): rr = r*(1+gr-fi*(1.4 if i % 2 else .8)+g.normal(0, .008, lados)); vs += np.stack([x+np.cos(a)*rr, y+np.sin(a)*rr*amassa, z+0*a], -1).tolist()
    n = len(perfil); return malha(nome, vs, [(i*lados+j, i*lados+(j+1) % lados, (i+1)*lados+(j+1) % lados, (i+1)*lados+j) for i in range(n-1) for j in range(lados)]+[tuple((n-1)*lados+j for j in range(lados))], mat, liso=liso)
_ico = {}
def pedra(p, t, mat, seed=0, cortes=16, giro=None, nome='pedra'):
    """pedra lascada: bola cortada por planos, com quinas vivas para pintar a aresta"""
    import bmesh
    if 4 not in _ico: bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1.); bm.verts.ensure_lookup_table(); _ico[4] = (np.array([v.co for v in bm.verts]), [tuple(v.index for v in f.verts) for f in bm.faces])
    v, f = _ico[4]; g = np.random.default_rng(seed+900); v = v.copy()
    for _ in range(cortes): n = g.normal(size=3); n /= np.linalg.norm(n); d = g.uniform(.62, .90); v -= np.maximum(v@n-d, 0)[:, None]*n
    R = fl.rot(0, 0, g.uniform(0, 6.28) if giro is None else giro); return malha(nome, (v*np.array(t))@R.T+np.array(p), f, mat)
def terreno(h, mat, x=(-30, 30), y=(-7, 46), n=(200, 240), nome='terra'):
    X = np.linspace(*x, n[0]); Y = y[0]+(y[1]-y[0])*np.linspace(0, 1, n[1])**1.7; vs = [(a, b, h(a, b)) for b in Y for a in X]; k = n[0]; return malha(nome, vs, [(j*k+i, j*k+i+1, (j+1)*k+i+1, (j+1)*k+i) for j in range(n[1]-1) for i in range(k-1)], mat)
def pinta(nome, pal, esc=1.4, topo=None, aresta=None, faixas=0., estica=(1, 1, 1), onda=None, brilho=0., relevo=.25, corte=.72):
    """MATERIAL PINTADO: manchas em 3 a 4 tons, quina clara, fresta escura, cobertura no topo (musgo, neve, areia) e faixas de rocha"""
    s = No(nome); ge = s.n('ShaderNodeNewGeometry'); p = ge.outputs['Position']; q = s.n('ShaderNodeVectorMath', {0: p, 1: estica}, operation='MULTIPLY').outputs[0]; n = s.n('ShaderNodeTexNoise', {'Vector': q, 'Scale': esc, 'Detail': 6., 'Roughness': .62}).outputs[0]; f = n
    if faixas: z = s.n('ShaderNodeSeparateXYZ', {0: p}).outputs[2]; w = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeCombineXYZ', {'X': s.conta('MULTIPLY', n, .25), 'Z': s.conta('MULTIPLY', z, faixas)}).outputs[0], 'Scale': 1., 'Detail': 3.}).outputs[0]; f = s.conta('ADD', s.conta('MULTIPLY', w, .75), s.conta('MULTIPLY', n, .25))
    k = len(pal); c = s.rampa(f, [(.30+.40*i/(k-1), srgb(h)) for i, h in enumerate(pal)]); alt = n
    c = s.mistura(1., c, s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY') if nome.startswith('v_') else c
    if aresta: po = ge.outputs['Pointiness']; c = s.mistura(s.rampa(po, [(.42, (1, 1, 1)), (.485, (0, 0, 0))]), c, s.mistura(1., c, (.34, .28, .40, 1), 'MULTIPLY')); c = s.mistura(s.rampa(s.conta('ADD', po, s.conta('MULTIPLY', s.conta('SUBTRACT', n, .5), .06)), [(.525, (0, 0, 0)), (.56, (1, 1, 1))]), c, srgb(aresta))
    if topo: nz = s.n('ShaderNodeSeparateXYZ', {0: ge.outputs['Normal']}).outputs[2]; m = s.rampa(s.conta('ADD', nz, s.conta('MULTIPLY', s.conta('SUBTRACT', n, .5), .9)), [(corte, (0, 0, 0)), (corte+.06, (1, 1, 1))]); n2 = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 11., 'Detail': 3.}).outputs[0]; c = s.mistura(m, c, s.rampa(n2, [(.35, srgb(topo[0])), (.6, srgb(topo[1]))]))
    if onda: w = s.n('ShaderNodeTexWave', {'Vector': p, 'Scale': onda, 'Distortion': 5., 'Detail': 2., 'Detail Scale': .8}, bands_direction='Y').outputs[1]; alt = w; c = s.mistura(s.conta('MULTIPLY', w, .16), c, LIN('#ffffff'))
    sh = s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': s.n('ShaderNodeBump', {'Height': alt, 'Strength': relevo, 'Distance': .08}).outputs[0]}).outputs[0]
    if brilho: sh = s.n('ShaderNodeMixShader', {0: brilho, 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .22}).outputs[0]}).outputs[0]
    return s.fim(fl.com_nevoa(s, sh))
def liso(nome, cor, nevoa=True, brilho=0.):
    s = No(nome); sh = s.n('ShaderNodeBsdfDiffuse', {0: s.mistura(1., srgb(cor), s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY')}).outputs[0]
    if brilho: sh = s.n('ShaderNodeMixShader', {0: brilho, 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .15}).outputs[0]}).outputs[0]
    return s.fim(fl.com_nevoa(s, sh) if nevoa else sh)
def aceso(nome, cor='#ffffff', f=1., nevoa=.6):
    s = No(nome); e = s.n('ShaderNodeEmission', {0: s.mistura(1., srgb(cor), s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY'), 1: f}).outputs[0]; return s.fim(fl.com_nevoa(s, e, nevoa))
def espelho(nome, cor, mistura=.72, onda=.05, esc=4., raso=None, rug=.04):
    s = No(nome); p = s.n('ShaderNodeNewGeometry').outputs['Position']; n = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: (1, 2.6, 1)}, operation='MULTIPLY').outputs[0], 'Scale': esc, 'Detail': 2.}).outputs[0]; b = s.n('ShaderNodeBump', {'Height': n, 'Strength': onda, 'Distance': .05}).outputs[0]; c = srgb(cor)
    if raso: c = s.rampa(s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': .9, 'Detail': 4.}).outputs[0], [(.42, srgb(cor)), (.62, srgb(raso))])
    return s.fim(fl.com_nevoa(s, s.n('ShaderNodeMixShader', {0: mistura, 1: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.9, .95, .92, 1), 'Roughness': rug, 'Normal': b}).outputs[0]}).outputs[0], .8))
def mat_mato(nome='mato', luz=.45):
    s = No(nome); c = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; return s.fim(fl.com_nevoa(s, s.n('ShaderNodeMixShader', {0: luz, 1: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 2: s.n('ShaderNodeBsdfTranslucent', {0: c}).outputs[0]}).outputs[0]))
def mato(g, pts, pal, h=.35, n=16, larg=.013, abre=.35, mat=None, z=None, nome='mato'):
    """touceiras de lâmina curva: base escura, ponta clara"""
    vs, fs, co = [], [], []; pal = [np.array(srgb(c)) for c in pal]
    for x, y, e in pts:
        for _ in range(n):
            a = g.uniform(0, 6.283); H = h*e*g.uniform(.55, 1.15); d = np.array([math.cos(a), math.sin(a), 0]); q = np.array([-d[1], d[0], 0])*larg*(.6+e*.6); bx, by = x+g.normal(0, .07*e), y+g.normal(0, .07*e); p = np.array([bx, by, (z if z is not None else fl.altura(bx, by))-.02]); c = pal[g.integers(len(pal))]*g.uniform(.8, 1.25); k = abre*g.uniform(.3, 1.4)*H; b = len(vs)
            for u, w, l in ((0, 1, .38), (.45, .85, .75), (.8, .5, 1.05)): o = p+d*k*u*u+np.array([0, 0, H*u*(1-.18*u)]); vs += [o-q*w, o+q*w]; co += [(*(c[:3]*l), 1)]*2
            vs.append(p+d*k+np.array([0, 0, H*.84])); co.append((*(c[:3]*1.25), 1)); fs += [(b, b+1, b+3, b+2), (b+2, b+3, b+5, b+4), (b+4, b+5, b+6)]
    return malha(nome, vs, fs, mat or bpy.data.materials.get('mato') or mat_mato(), cor=co)
def copa(g, bolas, pal, n=620, mat='folha_da_copa', f=(.04, .07), forma=1, transl=.5, brilho=.12):
    """copa em nuvens de folha: clara em cima, escura embaixo. bolas = [(x, y, z, raio)]"""
    L = []; pal = [np.array(srgb(c)) for c in pal]
    for cx, cy, cz, r in bolas:
        for _ in range(n): v = g.normal(size=3); v /= np.linalg.norm(v); q = r*g.uniform(.72, 1.05); c = pal[min(3, max(0, int(1.4+v[2]*1.6+g.normal(0, .6))))]*(.75+.30*v[2]); c[3] = 1; L.append((tuple(np.array((cx, cy, cz))+v*q*np.array((1.15, 1, .72))), fl.rot(*g.uniform(-1.2, 1.2, 2), g.uniform(0, 6.28)), g.uniform(*f), tuple(c), forma))
    return fl.folhas(mat, L, bpy.data.materials.get(mat) or fl.mat_folha(mat, transl, brilho))
def flores(g, pts, cores, alt=.20):
    m = Monte(); mf = bpy.data.materials.get('florzinha') or mat_mato('florzinha', .4)
    for x, y, e in pts:
        z = fl.altura(x, y)+alt*e; c = srgb(cores[g.integers(len(cores))]); r = g.uniform(.022, .040); [m.poe(mf, [(x, y, z), (x+r*math.cos(a-.5), y+r*math.sin(a-.5)*.6-.01, z+r*.55*math.sin(a-.5)), (x+1.5*r*math.cos(a), y+1.5*r*math.sin(a)*.6-.012, z+r*.9*math.sin(a)), (x+r*math.cos(a+.5), y+r*math.sin(a+.5)*.6-.01, z+r*.55*math.sin(a+.5))], [(0, 1, 2, 3)], c) for a in np.arange(5)*1.2566]
    m.fim()
def bolinhas(nome, L, mat, r=.02):
    """pontos de luz: vaga-lume, brasa, lanterna. L = [(x, y, z, tamanho, cor)]"""
    m = Monte(); P = [(0, 0, 1), (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]; F = [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)]
    for x, y, z, t, c in L: m.poe(mat, [(x+a*r*t, y+b*r*t, z+e*r*t) for a, b, e in P], F, c)
    return m.fim(liso=True)
def luz(p, cor, e, r=.15, tipo='POINT'):
    l = bpy.data.lights.new('luz', tipo); l.energy = e; l.color = srgb(cor)[:3]
    if tipo == 'POINT': l.shadow_soft_size = r
    o = bpy.data.objects.new('luz', l); o.location = p; sc.collection.objects.link(o); o.visible_glossy = False; return o
def fonte(t):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'):
        if os.path.exists(f): return ImageFont.truetype(f, t)
    return ImageFont.load_default(t)
def letreiro(txt, p, larg, alt, cor, fundo='#140c22', vira=0., vertical=False, f=3.2, luzes=0.):
    """placa de neon: tubo claro no miolo, cor em volta. A mesma placa ilumina a rua"""
    H = 256; W = int(H*larg/alt) if larg > alt else 256; H = int(W*alt/larg); im = Image.new('RGB', (W, H), fundo); d = ImageDraw.Draw(im); m = 14; d.rounded_rectangle((m, m, W-m, H-m), 26, outline=cor, width=9); d.rounded_rectangle((m+3, m+3, W-m-3, H-m-3), 24, outline='#ffffff', width=2)
    if vertical: n = len(txt); t = int(min(W*.78, (H-60)/n)); [d.text((W/2, 30+(H-60)*(i+.5)/n), c, font=fonte(t), fill='#ffffff', stroke_width=5, stroke_fill=cor, anchor='mm') for i, c in enumerate(txt)]
    else:
        t = int(H*.62)
        while d.textlength(txt, font=fonte(t)) > W*.80: t -= 4
        d.text((W/2, H/2), txt, font=fonte(t), fill='#ffffff', stroke_width=5, stroke_fill=cor, anchor='mm')
    s = No('neon_'+txt); q = s.fim(fl.com_nevoa(s, s.n('ShaderNodeEmission', {0: s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=pil_img('neon_'+txt, im)).outputs[0], 1: f}).outputs[0], .5)); R = Euler((0, 0, vira)).to_matrix(); a, b = larg/2, alt/2; o = malha('neon', [V(p)+R@V(v) for v in ((-a, 0, -b), (a, 0, -b), (a, 0, b), (-a, 0, b))], [(0, 1, 2, 3)], q, [(0, 0), (1, 0), (1, 1), (0, 1)])
    c = bpy.data.materials.get('caixa_neon') or liso('caixa_neon', '#1c1626'); k = Monte(); k.caixa(c, (p[0]-a-.02, p[1]+.012, p[2]-b-.02), (p[0]+a+.02, p[1]+.09, p[2]+b+.02), giro=(0, 0, vira), eixo=p); k.fim(); luzes and luz(V(p)+R@V((0, -.35, 0)), cor, luzes, .3); return o
# ---------- prédio e carro ----------
def predio(K, x0, x1, y0, y1, andares, par, vid, lado, g, H=1.55, terreo=1.9, vao=1.15, acesas=.55, pal=('#ffd98a', '#ffb45c', '#8fe0ff', '#fff2d0'), ruina=0., sac=.3, ares=.3):
    """bloco com janela de verdade: pilar, peitoril e vidro recuado. lado = +1 se a rua fica à direita (x1). ruina derruba células de cima para baixo"""
    esc, ac = vid; f = .13; tom = (g.uniform(.75, 1.1),)*3+(1,); cai = lambda i, z: ruina and (z/andares)**2.2+.35*math.sin(i*1.3+x0)+.20*g.random() > 1.32-.62*ruina
    faces = [('x', y0, y1), ('y', x0, x1)]; mx = x1 if lado > 0 else x0; topo = {}
    for ax, a, b in faces:
        n = max(1, round((b-a)/vao)); w = (b-a)/n
        def bl(m, u0, u1, z0, z1, d0, d1, cor=tom): # d = para fora da parede
            if ax == 'x': K.caixa(m, (mx+lado*d0 if lado > 0 else mx-d1, u0, z0), (mx+d1 if lado > 0 else mx-d0, u1, z1), cor)
            else: K.caixa(m, (u0, y0-d1, z0), (u1, y0-d0, z1), cor)
        for i in range(n):
            u = a+i*w; k = andares
            while k > 1 and ruina and cai(i+(0 if ax == 'x' else 7), k): k -= 1
            topo[(ax, i)] = k
            for z in range(k):
                zb = terreo+z*H; bl(par, u, u+w*.16, zb, zb+H, -f, .0); bl(par, u+w*.84, u+w, zb, zb+H, -f, .0); bl(par, u, u+w, zb, zb+H*.27, -f, .01); bl(par, u, u+w, zb+H*.88, zb+H, -f, .02); bl(par, u+w*.12, u+w*.88, zb+H*.25, zb+H*.29, 0, .08, tuple(c*1.15 for c in tom))
                on = g.random() < acesas; m = ac if on else esc; c = LIN(pal[g.integers(len(pal))], g.uniform(.45, 1.1)) if on else (1, 1, 1, 1)
                if not (ruina and g.random() < .45): bl(m, u+w*.16, u+w*.84, zb+H*.27, zb+H*.88, -f-.01, -f+.012, c)
                bl(par, u+w*.485, u+w*.515, zb+H*.27, zb+H*.88, -f, -f+.05, (.35, .35, .4, 1)); g.random() < .5 and bl(par, u+w*.16, u+w*.84, zb+H*.60, zb+H*.625, -f, -f+.05, (.35, .35, .4, 1))
                if on and g.random() < .5: bl(par, u+w*.16, u+w*g.uniform(.24, .44), zb+H*.27, zb+H*.88, -f+.01, -f+.02, (.5, .35, .4, 1))   # cortina
                if g.random() < ares and not ruina: bl(liso_('ar', '#c4c8d4'), u+w*.55, u+w*.86, zb+H*.03, zb+H*.23, .02, .24)
                if g.random() < sac: # sacada
                    fe = liso_('ferro', '#2a2838'); bl(par, u+w*.05, u+w*.95, zb+H*.02, zb+H*.08, 0, .42); bl(fe, u+w*.05, u+w*.95, zb+H*.40, zb+H*.43, .39, .42); [bl(fe, u+w*(.05+.9*q/7), u+w*(.05+.9*q/7)+.018, zb+H*.08, zb+H*.40, .39, .41) for q in range(8)]
    mk = min(topo.values()) if ruina else andares; K.caixa(par, (x0+f, y0+f, 0), (x1-f, y1, terreo+mk*H-.02), (.10, .09, .13, 1) if ruina else (.3, .3, .36, 1))
    if ruina: [K.caixa(par, (x0+f, y0+f, terreo+z*H-.10), (x1-f, y1, terreo+z*H), (.55, .52, .5, 1)) for z in range(mk, max(topo.values()))]
    else: K.caixa(par, (x0-.08, y0-.08, terreo+andares*H), (x1+.08, y1, terreo+andares*H+.30), tuple(c*1.1 for c in tom)); K.caixa(par, (x0+.4, y0+.5, terreo+andares*H+.3), (x0+1.3, y0+1.5, terreo+andares*H+1.3), tom)
    K.caixa(par, (x0-.05, y0-.05, terreo-.16), (x1+.05, y1, terreo+.02), tuple(c*1.2 for c in tom)); return topo
def liso_(n, cor, **k): return bpy.data.materials.get(n) or liso(n, cor, **k)
def loja(K, x, y0, y1, lado, g, cor, tolda, par, vivo=True, h=1.75):
    """térreo: vitrine, porta, toldo listrado"""
    q = lambda m, u0, u1, z0, z1, d0, d1, c=(1, 1, 1, 1): K.caixa(m, (min(x+lado*d0, x+lado*d1), u0, z0), (max(x+lado*d0, x+lado*d1), u1, z1), c); w = y1-y0; ac = bpy.data.materials['aceso']; mol = liso_('moldura', '#2b2233')
    q(par, y0, y1, 0, .30, -.1, .03, (.7, .7, .8, 1)); q(par, y0, y0+.12, 0, h, -.1, .04); q(par, y1-.12, y1, 0, h, -.1, .04); q(ac if vivo else liso_('breu', '#0c0a12'), y0+.12, y1-.12, .30, h, -.05, -.02, LIN(cor, .85)); [q(mol, y0+w*u, y0+w*u+.045, 0, h, -.04, .03) for u in (.33, .64)]; q(mol, y0+w*.35, y0+w*.64, 0, .06, -.04, .05); q(mol, y0+.12, y1-.12, h*.80, h*.83, -.04, .03)
    if vivo: # mercadoria em silhueta na vitrine
        for i in range(int(w*9)): u = y0+.16+g.random()*(w-.4); q(liso_('coisa', '#5a3040'), u, u+g.uniform(.05, .14), .30, .30+g.uniform(.08, .42), -.015, .0, LIN(('#ff9a6a', '#ffe08a', '#7ad0c0', '#e06a90')[g.integers(4)], .8))
    n = 10; [q(liso_('toldoA', tolda) if i % 2 else liso_('toldoB', '#efe6dc'), y0+w*i/n, y0+w*(i+1)/n, h+.04, h+.09, 0, .02) for i in range(0)]
    for i in range(n):
        m = liso_('toldo'+tolda, tolda) if i % 2 else liso_('toldoB', '#efe6dc'); a, b = y0+w*i/n, y0+w*(i+1)/n
        if vivo or g.random() < .6: K.poe(m, [(x, a, h+.30), (x, b, h+.30), (x+lado*.62, b, h), (x+lado*.62, a, h), (x+lado*.62, b, h-.12), (x+lado*.62, a, h-.12)], [(0, 1, 2, 3), (3, 2, 4, 5)])
def carro(p, giro, lata, morto=False, e=1., cor_luz='#fff2cc'):
    """carro de desenho: corpo baixo gordo, cabine recuada, rodas grandes"""
    R = Matrix.Translation(p)@Matrix.Rotation(giro, 4, 'Z')@Matrix.Scale(e, 4); K = Monte(); vd = liso_('vidro_carro', '#1c2438', brilho=.5) if not morto else liso_('vidro_morto', '#23282a'); bo = liso_('borracha', '#17151c'); cr = liso_('cromo', '#b8bcc8', brilho=.3)
    def corpo(m, S, w, ch): # S = lista (y, zbaixo, zalto, meia-largura)
        vs = []; [vs.extend([(-l, y, a), (l, y, a), (l*w, y, b), (-l*w, y, b)]) for y, a, b, l in S]; n = len(S); fs = [(i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j) for i in range(n-1) for j in range(4)]+[(3, 2, 1, 0), tuple((n-1)*4+j for j in range(4))]; o = malha('carro', [R@V(v) for v in vs], fs, m, cor=[(1, 1, 1, 1)]*len(vs)); b = o.modifiers.new('b', 'BEVEL'); b.width = ch*e; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = .5; return o
    corpo(lata, [(-1.62, .24, .50, .60), (-1.52, .17, .64, .66), (-.62, .16, .74, .69), (.95, .16, .76, .69), (1.45, .20, .72, .66), (1.55, .28, .60, .60)], .93, .07); corpo(vd, [(-.74, .70, .72, .60), (-.24, .70, 1.14, .585), (.72, .70, 1.15, .585), (1.16, .70, .74, .59)], .84, .04); corpo(lata, [(-.30, 1.10, 1.155, .50), (-.2, 1.10, 1.185, .51), (.62, 1.10, 1.185, .51), (.78, 1.08, 1.15, .50)], .95, .02)
    cx = lambda m, a, b, c=(1, 1, 1, 1): K.poe(m, [R@V((x, y, z)) for z in (a[2], b[2]) for y in (a[1], b[1]) for x in (a[0], b[0])], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], c)
    for l in (-1, 1):
        [cx(lata, (l*.575-.02, y-.03, .72), (l*.575+.02, y+.03, 1.12)) for y in (.22,)]; cx(aceso_('farol', cor_luz, 5.) if not morto else cr, (l*.44-.12, -1.635, .42), (l*.44+.12, -1.58, .54)); cx(aceso_('lanterna', '#ff3020', 4.) if not morto else liso_('lant', '#5a1a18'), (l*.46-.13, 1.53, .46), (l*.46+.13, 1.575, .57)); cx(lata, (l*.70-.07, -.44, .76), (l*.70+.07, -.34, .86))
        for y in (-1.0, .98): murcho = morto and y > 0; tubo('roda', [R@V((l*.55, y, .27-(.05 if murcho else 0))), R@V((l*.70, y, .27-(.05 if murcho else 0)))], [.27*e]*2, bo, 24, 2); tubo('calota', [R@V((l*.69, y, .27)), R@V((l*.715, y, .27))], [.15*e]*2, cr if not morto else liso_('ferrug', '#6a3a22'), 16, 1)
    cx(cr, (-.60, -1.67, .20), (.60, -1.58, .30)); cx(cr, (-.60, 1.52, .22), (.60, 1.60, .32)); cx(bo, (-.26, -1.66, .32), (.26, -1.60, .50)); K.fim(.012*e)
def aceso_(n, cor, f): return bpy.data.materials.get(n) or aceso(n, cor, f)
def fios(g, pares, mat, r=.010):
    for a, b, q in pares: a, b = V(a), V(b); tubo('fio', [a, a.lerp(b, .25)-V((0, 0, q*.75)), a.lerp(b, .5)-V((0, 0, q)), a.lerp(b, .75)-V((0, 0, q*.75)), b], [r, r], mat, 5, 16)
# ---------- cenários: cada um devolve (personagem, pose, câmera) ----------
def pantano(g):
    ilhas = [(-2.6, 3.2, 1.5, .34), (2.7, 4.6, 1.6, .36), (-1.9, 9, 1.9, .4), (3.4, 11.5, 2.4, .4), (-5.5, 13, 3, .45), (.8, 17, 2.4, .4), (-1.55, -2.3, .95, .26), (1.75, -1.7, .7, .24)]
    fl.altura = lambda x, y: -.42+sum(h*2.0*math.exp(-(((x-a)/r)**2+((y-b)/r)**2)*1.3) for a, b, r, h in ilhas)+.03*math.sin(x*3+y*2)
    terreno(fl.altura, pinta('lodo', ('#1c1a16', '#2f2a1c', '#4a4024', '#5c5a2c'), 3., topo=('#3f5a22', '#7a8a34'), corte=.86)); malha('agua', [(-30, -7, 0), (30, -7, 0), (30, 46, 0), (-30, 46, 0)], [(0, 1, 2, 3)], espelho('agua_verde', '#28361c', .66, .10, 3., '#46562a', .06))
    ms = [fl.mat_casca(i) for i in (1, 2)]; fl.ARV.clear(); L = [(-2.7, 3.4, .42), (2.9, 4.9, .50), (-1.9, 9.3, .42), (3.6, 11.8, .55), (-5.6, 13, .6), (.9, 17.4, .5), (-3.9, 6.2, .26), (5.6, 8, .36), (-7.5, 18, .5), (5, 20, .5), (-3, 22, .45), (8, 16, .5)]+[(g.uniform(-13, 13), g.uniform(18, 34), g.uniform(.2, .45)) for _ in range(22)]
    for i, (x, y, r) in enumerate(L): fl.tronco(x, y, r, i+3, ms[i % 2], H=12 if y < 18 else 18, raiz=2.3, toco=y < 14).location.z = -.10
    fl.veste(g, [a for a in fl.ARV], fl.galhadas(g)); barba = []; Mb = Monte(); mb = mat_mato('barba', .5) # barba-de-velho: cortinas de fio
    for x, y, r, H, tx, ty in fl.ARV[:16]:
        for _ in range(26 if y < 14 else 12):
            a = g.uniform(0, 6.283); d = r+g.uniform(.2, 1.7); px, py, z = x+math.cos(a)*d, y+math.sin(a)*d, g.uniform(2.6, 6.); w = g.uniform(.05, .16); h = g.uniform(.7, 2.4); c = np.array(srgb(('#8fa07a', '#6f8462', '#a9b48a')[g.integers(3)]))
            for k in range(9):
                q = px+g.normal(0, w); s_ = g.uniform(.5, 1.); u = [(0, .012), (.35, .020), (.7, .012), (1, .001)]; vs = [(q+e*t+.03*math.sin(v*5+k), py+g.normal(0, .01), z-h*s_*v) for v, t in u for e in (-1, 1)]; Mb.poe(mb, vs, [(j*2, j*2+1, j*2+3, j*2+2) for j in range(3)], tuple(np.append(c[:3]*g.uniform(.6, 1.2), 1)))
    Mb.fim(); mm = textura('madeira', 'planks_grey', 1.1, '#f0dcb8', nevoa=True); K = Monte() # passarela torta
    for i in range(30): y = -5.6+i*.33; x = .10*math.sin(y*.5)-.02*y; z = .24+.012*math.sin(i*2.3); y < 4.2 and K.caixa(mm, (x-.50+g.uniform(-.06, .06), y, z), (x+.50+g.uniform(-.06, .06), y+.29, z+.05), (g.uniform(.65, 1.1),)*3+(1,), (g.normal(0, .015), g.normal(0, .03), g.normal(0, .03)))
    for y in (-3.4, -1.2, 1.0, 3.2):
        for l in (-1, 1): x = .10*math.sin(y*.5)-.02*y+l*.46; tubo('estaca', [(x, y, -.5), (x+.02*l, y, .5), (x+.04*l, y, .52+.42*(l > 0 or y > 0))], [.052, .046, .04], mm, 9, 8)
    K.fim(.008); pz = V((.62, 1.0, .95)); fe = liso_('ferro', '#2b2a30'); tubo('gancho', [pz, pz+V((0, 0, .75)), pz+V((-.10, -.05, .92)), pz+V((-.30, -.05, .86))], [.022, .02, .016, .012], fe, 8, 14); K = Monte(); lp = pz+V((-.30, -.05, .62)); K.caixa(fe, lp-V((.075, .075, .02)), lp+V((.075, .075, .0))); K.caixa(aceso('vela', '#ffb648', 7.), lp-V((.05, .05, 0)), lp+V((.05, .05, .15))); K.caixa(fe, lp+V((-.09, -.09, .15)), lp+V((.09, .09, .185))); [K.caixa(fe, lp+V((a*.066-.007, b*.066-.007, 0)), lp+V((a*.066+.007, b*.066+.007, .16))) for a in (-1, 1) for b in (-1, 1)]; K.fim(); luz(lp+V((0, -.02, .07)), '#ffa23c', 260, .06)
    n = 26; Mv = Monte(); vf = liso('vitoria', '#ffffff') # vitórias-régias com borda e flor
    for i in range(80):
        y = -3.6+g.random()**1.5*17; x = g.uniform(-1, 1)*(2.2+y*.35)
        if abs(x) < .70 and y < 5 or fl.altura(x, y) > -.05: continue
        r = g.uniform(.12, .34); a0 = g.uniform(0, 6.28); c = np.array(srgb(('#4c7a2c', '#6f9a36', '#3a6430', '#93a83c')[g.integers(4)]))*g.uniform(.7, 1.2); c[3] = 1; P = [(x+math.cos(a0+t)*r, y+math.sin(a0+t)*r, .016) for t in np.linspace(.22, 6.06, n)]; Mv.poe(vf, [(x, y, .012)]+P, [(0, j+1, j+2) for j in range(n-1)], tuple(c)); Mv.poe(vf, P+[(x+(a-x)*1.07, y+(b-y)*1.07, .045) for a, b, _ in P], [(j, j+1, j+1+n, j+n) for j in range(n-1)], tuple(np.append(c[:3]*1.4, 1)))
        if g.random() < .22:
            for k, (m, h, cr) in enumerate(((8, .10, '#e88ab8'), (6, .13, '#f8c4dc'))):
                for t in range(m): q = t/m*6.283+k; d = V((math.cos(q), math.sin(q), 0)); e = V((-d.y, d.x, 0)); b = V((x, y, .02)); Mv.poe(vf, [b, b+d*.05+e*.022+V((0, 0, h*.5)), b+d*.075*(1.2-k*.5)+V((0, 0, h)), b+d*.05-e*.022+V((0, 0, h*.5))], [(0, 1, 2, 3)], srgb(cr))
    Mv.fim(); mat_mato(); bor = [(a+math.cos(t)*r*q, b+math.sin(t)*r*q, g.uniform(.8, 1.5)) for a, b, r, h in ilhas for t in g.uniform(0, 6.28, 34) for q in (g.uniform(.4, 1.0),)]; mato(g, bor, ('#3f6a26', '#6f8a30', '#9aa23c', '#2c4f28'), .42, 13, .014); mato(g, [(x, y, e*1.7) for x, y, e in bor[::4]], ('#5f7a34', '#8a8f42'), .62, 7, .012, .18, nome='junco')
    tb = liso('taboa', '#5a3216'); [tubo('taboa', [(x+dx, y, z), (x+dx+.02, y, z+.20)], [.020, .020], tb, 8, 4) or tubo('haste', [(x+dx*.4, y, 0), (x+dx, y, z)], [.006, .006], tb, 5, 4) for x, y, e in bor[2::9] for dx in g.uniform(-.2, .2, 2) for z in (g.uniform(.65, 1.15),)]
    fl.samambaia(g, [(x, y, .55) for x, y, e in bor[1::14]]); cg = aceso('cogu', '#7dffc4', 1.7, .4); [torno('cogumelo', x, y, [(z0, .012), (z0+.10*e, .012), (z0+.10*e, .07*e), (z0+.13*e, .055*e), (z0+.155*e, .01)], cg, i, 14, 0, 0) for i, (x, y, e) in enumerate(bor[5::11]) for z0 in (fl.altura(x, y),)]
    bolinhas('vagalumes', [(g.uniform(-4, 4), g.uniform(-2, 9), g.uniform(.2, 2.8), g.uniform(.5, 1.2), (1, 1, 1, 1)) for _ in range(70)], aceso('vaga', '#e8ff8a', 6., .2), .013)
    fl.coracao(g, [(-1.15, -2.7, .72, .5, .30, '#5f8f2e'), (-1.40, -2.4, 1.05, .8, .28, '#33642c'), (1.38, -2.3, .60, -.6, .27, '#4a7a2c')], fl.mat_folha('coracao', .4, .10))
    return 'lia', dict(pos=(-.22, .2, .30), giro=.30, maoD=(.30, -.30, 1.28), cotD=(.8, .3, -.8), dedosD=MAO['aberta'], abreD=.8, maoE=(-.20, -.24, 1.02), dedosE=.5, inclina=.05, cabeca=.06, olhar=.25, rosto=dict(boca='o', olho=1.15, sobry=.8, px=.6)), ((0, -5.4, 1.15), 26, 91.5)
def rua(g, vivo=True, larg=1.75, fora=2.65):
    """rua em perspectiva com calçada e meio-fio; devolve (Monte, vidros)"""
    K = Monte(); ac = aceso('aceso', '#ffffff', 2.2 if vivo else 0, .5); esc = liso('vidro_noite', '#2a3358' if vivo else '#1e2a2c', brilho=.35 if vivo else .12); cc = textura('calcada', 'PavingStones128', 1.6, '#a89cc0' if vivo else '#c4bca8', nevoa=True); mf = liso_('meiofio', '#8a86a0' if vivo else '#a49c8a')
    for l in (-1, 1): K.caixa(cc, (min(l*larg, l*fora), -7, -.3), (max(l*larg, l*fora), 46, .10)); K.caixa(mf, (min(l*larg, l*(larg-.10)), -7, -.3), (max(l*larg, l*(larg-.10)), 46, .115))
    return K, (esc, ac)
def poste(x, y, lado, aceso_m, mat, torto=0., H=3.6):
    b = V((x, y, .1)); R = Matrix.Rotation(torto, 3, 'Y'); p = lambda *v: b+R@V(v); tubo('poste', [p(0, 0, 0), p(0, 0, .25), p(0, 0, H*.7), p(0, 0, H)], [.075, .05, .042, .036], mat, 10, 12); tubo('braco', [p(0, 0, H-.05), p(-lado*.35, 0, H+.12), p(-lado*.75, 0, H+.06)], [.028, .022], mat, 8, 10); K = Monte(); K.caixa(mat, p(-lado*.75-.17, -.07, H+.03), p(-lado*.75+.17, .07, H+.09)); aceso_m and K.caixa(aceso_m, p(-lado*.75-.13, -.05, H+.005), p(-lado*.75+.13, .05, H+.03)); K.fim(); return p(-lado*.75, 0, H-.08)
def cidade(g):
    fl.altura = lambda x, y: 0.; K, vid = rua(g); s = No('asfalto_molhado'); im = textura.__globals__['lista']('asfalto')[3]; p = s.n('ShaderNodeNewGeometry').outputs['Position']; t = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeVectorMath', {0: p, 1: (.7, .7, .7)}, operation='MULTIPLY').outputs[0]}, image=bpy.data.images.load(im)); n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 1.1, 'Detail': 5.}).outputs[0]; po = s.rampa(n, [(.46, (0, 0, 0)), (.54, (1, 1, 1))]); b = s.n('ShaderNodeBump', {'Height': s.mistura(po, t.outputs[0], (.5, .5, .5, 1)), 'Strength': .22, 'Distance': .03}).outputs[0]; fz = s.n('ShaderNodeRGBToBW', {0: po}).outputs[0]
    m = s.fim(fl.com_nevoa(s, s.n('ShaderNodeMixShader', {0: s.conta('ADD', .34, s.conta('MULTIPLY', fz, .40)), 1: s.n('ShaderNodeBsdfDiffuse', {0: s.mistura(1., t.outputs[0], srgb('#6a6890'), 'MULTIPLY')}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.9, .9, 1, 1), 'Roughness': s.conta('SUBTRACT', .24, s.conta('MULTIPLY', fz, .20)), 'Normal': b}).outputs[0]}).outputs[0], .7)); malha('rua', [(-1.75, -7, 0), (1.75, -7, 0), (1.75, 46, 0), (-1.75, 46, 0)], [(0, 1, 2, 3)], m)
    br = liso_('faixa', '#d8d4e4'); [K.caixa(br, (x-.13, 2.0, .002), (x+.13, 3.3, .006), (g.uniform(.7, 1),)*3+(1,)) for x in np.arange(-1.45, 1.6, .48)]; [K.caixa(br, (-.05, y, .002), (.05, y+.9, .006)) for y in np.arange(4.4, 40, 1.9)]
    par = [textura('casa_tijolo', 'brick_wall_006', 1.6, '#8f7aa8', nevoa=True), textura('casa_parede', 'plaster_grey_04', 2.4, '#8a80b0', nevoa=True), textura('casa_tijolo', 'red_brick_03', 1.5, '#a07a9a', nevoa=True), textura('calcada', 'PavingStones128', 2.2, '#7a7ab0', nevoa=True)]; lj = [('#ffc26a', '#c8324a'), ('#8fe6ff', '#2a7a8c'), ('#ffd890', '#d87a2c'), ('#ff9ac8', '#8a3a8c'), ('#b4ffd0', '#2f8a5c')]
    for l in (-1, 1):
        y = .6 if l > 0 else 1.6; i = 0
        while y < 42: w = g.uniform(2.6, 4.2); a = int(g.integers(3, 7)) if y < 16 else int(g.integers(6, 13)); x = l*2.65; pm = par[(i*2+(l > 0)) % 4]; predio(K, min(x, x+l*5), max(x, x+l*5), y, y+w, a, pm, vid, -l, g); c = lj[(i+2*(l > 0)) % 5]; loja(K, x, y+.05, y+w-.05, -l, g, *c, pm); y < 14 and luz((x-l*.5, y+w/2, .9), c[0], 26, .4); y += w+(.0 if g.random() < .7 else .7); i += 1
    for x, y, w, h in ((-6, 44, 5, 30), (0, 47, 5, 24), (5.5, 45, 5, 34)): predio(K, x-w/2, x+w/2, y, y+4, int(h/1.55), par[1], vid, 1 if x < 0 else -1, g, sac=0, ares=0, acesas=.5)
    K.fim(); fe = liso_('ferro', '#1c1a28'); lb = aceso('lampada', '#ffe2b0', 9., .3)
    for i, y in enumerate((3.9, 9.5, 16, 24, 33)): l = 1 if i % 2 else -1; q = poste(l*1.95, y, l, lb, fe); y < 26 and luz(q, '#ffc98a', 85, .15)
    letreiro('RAMEN', (-2.18, 3.3, 3.05), .52, 1.9, '#ff3c6e', vertical=True, luzes=60); letreiro('HOTEL', (2.16, 5.2, 3.9), .55, 2.3, '#3cc8ff', vertical=True, luzes=70); letreiro('JOGOS', (-2.1, 8.2, 3.5), 1.05, .62, '#b05cff', luzes=50); letreiro('24H', (2.1, 9.6, 2.6), .95, .62, '#4cff9c', luzes=45); letreiro('CAFÉ', (2.12, 2.7, 2.35), .92, .46, '#ffb03c', luzes=40); letreiro('KARAOKÊ', (-2.05, 13.5, 5.2), .62, 3.2, '#ff5cd0', vertical=True); letreiro('MANGÁ', (2.0, 15, 5.6), .62, 2.8, '#ffe04a', vertical=True); letreiro('CINE', (-2.0, 19, 3.4), 1.2, .7, '#5ce0ff')
    fios(g, [((-2.6, y, z), (2.6, y+g.uniform(-1, 2), z+g.uniform(-.5, .5)), g.uniform(.25, .6)) for y, z in ((2.4, 4.6), (3.1, 5.0), (6, 4.9), (6.4, 5.4), (10, 5.2), (14, 5.6), (18, 6))]+[((-1.95, 3.9, 3.7), (1.95, 9.5, 3.7), .5), ((1.95, 9.5, 3.75), (-1.95, 16, 3.75), .5)], fe); lv = aceso('lanterna_papel', '#ff6a3c', 3.2, .4)
    for i in range(9): x = -2.4+i*.6; z = 3.55-.32*math.sin((x+2.6)/5.2*math.pi); torno('lampiao', x, 4.4, [(z-.30, .05), (z-.27, .10), (z-.16, .135), (z-.05, .10), (z-.02, .05)], lv, i, 16, 0, .02)
    fios(g, [((-2.6, 4.4, 3.58), (2.6, 4.4, 3.58), .33)], fe); carro((1.12, 6.6, 0), .02, textura('metal_pintado', 'PaintedMetal004', 3., '#ff8a9a', nevoa=True), e=1.); luz((1.12, 4.7, .35), '#fff0c8', 40, .1); carro((-1.15, 13, 0), math.pi, liso('lata_azul', '#2c6a9c', brilho=.25))
    K = Monte(); mq = liso_('maquina', '#c8304a'); K.caixa(mq, (1.98, 1.05, .1), (2.55, 1.75, 1.5)); K.caixa(aceso_('vitr', '#c8f4ff', 2.6), (1.96, 1.12, .68), (1.985, 1.68, 1.40)); [K.caixa(liso_('lata', '#ffffff'), (1.945, 1.16+.10*a, .74+.22*b), (1.962, 1.22+.10*a, .88+.22*b), LIN(('#ff5c5c', '#4cb0ff', '#ffd84c', '#6ae08a')[(a+b) % 4])) for a in range(5) for b in range(3)]; K.caixa(liso_('breu', '#0c0a12'), (1.96, 1.2, .30), (1.985, 1.6, .46)); sc_ = liso_('saco', '#23202e'); K.fim(.015); luz((1.6, 1.4, 1.), '#bfeaff', 24, .3)
    [pedra((x, y, .10+t*.55), (t, t, t*.8), sc_, i, 9) for i, (x, y, t) in enumerate(((-2.2, .7, .24), (-2.45, .35, .2), (-2.0, .25, .16)))]
    return 'teo_cidade', dict(pos=(.10, 0, .0), giro=-.35, maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1), maoD=(.26, -.30, 1.42), cotD=(.7, .3, -1), dedosD=MAO['dois'], abreD=.9, cabeca=-.08, inclina=-.02, rosto=dict(boca='riso', sobry=.4)), ((-.12, -5.2, .95), 25, 94.5)
def abandonada(g):
    fl.altura = lambda x, y: .035*math.sin(x*1.3+y*.7)+.02*math.sin(y*2.1) if abs(x) < 1.75 else .10+.05*math.sin(x*2+y); K, vid = rua(g, False); ve = ('#3f6a2c', '#5f8a34', '#89a440', '#b0b850'); terreno(lambda x, y: .035*math.sin(x*1.3+y*.7)+.02*math.sin(y*2.1), textura('rua', 'asphalt_02', 2.6, '#cfc8bc', nevoa=True), (-1.76, 1.76), (-7, 46), (40, 200))
    par = [textura('casa_parede', 'plastered_wall', 2.6, '#d8ccb4', nevoa=True), textura('casa_tijolo', 'red_bricks_04', 1.6, '#d0b8a4', nevoa=True), textura('calcada', 'PavingStones128', 2.4, '#b4b0a4', nevoa=True), textura('casa_parede', 'painted_plaster_wall', 2.4, '#b8c0ac', nevoa=True)]; hera = []; topos = []
    for l in (-1, 1):
        y = 1.3 if l > 0 else 2.2; i = 0
        while y < 40: w = g.uniform(3., 4.4); a = int(g.integers(3, 6)) if y < 14 else int(g.integers(5, 10)); x = l*2.65; pm = par[(i+(l > 0)) % 4]; tp = predio(K, min(x, x+l*5), max(x, x+l*5), y, y+w, a, pm, vid, -l, g, acesas=0, ruina=g.uniform(.72, 1.0)); loja(K, x, y+.05, y+w-.05, -l, g, '#000000', ('#8a5a4a', '#5a7a74')[i % 2], pm, vivo=False); hera.append((x, y, w, l, min(tp.values()))); y += w+g.choice([0, 0, .9]); i += 1
    for x, y, w, h in ((-5, 40, 5, 9), (4.8, 43, 5, 13)): predio(K, x-w/2, x+w/2, y, y+4, h, par[0], vid, 1 if x < 0 else -1, g, acesas=0, ruina=.95)
    K.fim(); br = liso_('faixa_gasta', '#d8c890'); K = Monte(); [K.caixa(br, (-.05+g.uniform(0, .03), y+k*.18, .062), (.05, y+k*.18+g.uniform(.05, .17), .066)) for y in np.arange(-3, 34, 1.9) for k in range(5) if g.random() < .6]; K.fim(); mat_mato()
    # hera: cortina de folhas que desce das lajes e sobe do chão
    L = []; pal = [np.array(srgb(c)) for c in ('#2c4f24', '#477030', '#6c9238', '#9aae46')]
    for x, y, w, l, tp in hera:
        for _ in range(9 if y < 16 else 5):
            u = y+g.uniform(.1, w-.1); z0 = 1.9+g.integers(1, max(2, tp+1))*1.55; z = z0; larg = g.uniform(.10, .34); h = g.uniform(1.2, 4.5)
            for _ in range(int(h*(120 if y < 12 else 50))): v = g.random(); px = x-l*g.uniform(.06, .16); py = u+g.normal(0, larg*(1-.6*v)); pz = max(.1, z0-h*v); c = pal[min(3, int(g.random()*2.4+.9*(1-v)))]*g.uniform(.7, 1.25); c[3] = 1; L.append(((px, py, pz), np.array(Matrix.Rotation(g.normal(0, .5), 3, 'Z')@Matrix.Rotation(-l*1.2+g.normal(0, .3), 3, 'Y')@Matrix.Rotation(g.uniform(0, 6.28), 3, 'Z')), g.uniform(.05, .085), tuple(c), int(g.choice([0, 1, 2]))))
    fl.folhas('hera', L, fl.mat_folha('folha_hera', .4, .06)); pts = [(l*g.uniform(1.62, 1.86), g.uniform(-4, 26), g.uniform(.6, 1.3)) for l in (-1, 1) for _ in range(170)]+[(l*g.uniform(2.3, 2.65), g.uniform(-4, 22), g.uniform(.7, 1.6)) for l in (-1, 1) for _ in range(110)]
    for k in range(9): # rachaduras com mato
        x, y = g.uniform(-1.3, 1.3), g.uniform(-3, 16); a = g.uniform(0, 6.28); cr = []
        for _ in range(16): cr.append((x, y)); pts.append((x, y, g.uniform(.25, .7))); a += g.normal(0, .5); x += math.cos(a)*.14; y += math.sin(a)*.14
        K = Monte(); [K.poe(liso_('fenda', '#1c1a18'), [(p[0]-.02, p[1], .060), (p[0]+.02, p[1], .060), (q[0]+.02, q[1], .060), (q[0]-.02, q[1], .060)], [(0, 1, 2, 3)]) for p, q in zip(cr, cr[1:])]; K.fim()
    mato(g, [p for p in pts if not (abs(p[0]) < .7 and -5 < p[1] < -1)], ve, .34, 13, .012); flores(g, [p for p in pts[::3] if abs(p[0]) > .8], ('#fff4d0', '#ffd24c', '#e88ab0'), .30)
    ms = fl.mat_casca(1); fl.ARV.clear(); fl.tronco(.95, 12.5, .30, 5, ms, H=7.6, raiz=2.2); fl.veste(g, fl.ARV*2, fl.galhadas(g)); copa(g, [(.95+math.cos(a)*d, 12.5+math.sin(a)*d*.8, 7.6+z, q) for a, d, z, q in ((0, 0, .9, 1.3), (.4, 1.6, .1, 1.1), (2.0, 1.4, .3, 1.1), (3.3, 1.7, -.2, 1.1), (4.6, 1.5, .1, 1.2), (5.5, 1.3, .8, 1.0), (2.6, .8, 1.5, .9), (3.0, 2.3, -.9, .75), (.1, 2.3, -.9, .75))], ('#36602c', '#55843a', '#86a848', '#c0cc60'), 900, f=(.07, .12), forma=2); fe = pinta('ferrugem_', ('#4a2c20', '#7a4428', '#a4683a', '#5f5a50'), 6.)
    ent = pinta('entulho', ('#7a7468', '#a49c8c', '#c4baa4'), 3., topo=('#4f7030', '#86a040'), aresta='#e4dcc4', corte=1.02)
    for cx, cy, n in ((-2.0, 6.6, 40), (2.05, 3.3, 22), (-1.9, 1.0, 16)): [pedra((cx+g.normal(0, .42), cy+g.normal(0, .5), .08+g.random()*.32), (g.uniform(.06, .3), g.uniform(.06, .22), g.uniform(.05, .16)), ent, i+int(cy*9), 9) for i in range(n)]; [tubo('vergalhao', [(cx+g.normal(0, .3), cy, .2), (cx+g.normal(0, .5), cy, .7), (cx+g.normal(0, .7), cy+g.normal(0, .3), g.uniform(.8, 1.3))], [.010, .010], fe, 5, 8) for _ in range(5)]
    poste(1.95, 5.4, 1, None, fe, -.20); poste(-1.95, 9, -1, None, fe, .10); carro((-1.02, 4.2, .02), .25, textura('metal_pintado', 'PaintedMetal009', 2., '#b8c0a0', nevoa=True), True); carro((1.05, 7.8, .02), -.12, textura('carro_metal', 'rusty_metal_03', 1.6, '#b09a90', nevoa=True), True)
    mato(g, [(-1.02+g.uniform(-.7, .7), 4.2+g.uniform(-1.7, 1.7)*s_, g.uniform(.7, 1.2)) for _ in range(46) for s_ in (1,)], ve, .26, 10, .012, nome='mato_carro'); fios(g, [((-2.6, 7, 5.2), (2.6, 9, 4.2), 1.1), ((2.6, 4.2, 4.6), (1.9, 5.4, 2.3), .5)], fe); fl.samambaia(g, [(l*g.uniform(1.9, 2.5), g.uniform(-2.5, 12), g.uniform(.4, .7)) for l in (-1, 1) for _ in range(12)])
    for i in range(5): x, y, z = -1.6+i*.75+g.normal(0, .2), 24+i, 9.5+g.normal(0, .8); malha('ave', [(x, y, z), (x-.28, y, z+.14), (x-.55, y, z+.02), (x-.27, y, z+.06), (x+.28, y, z+.14), (x+.55, y, z+.02), (x+.27, y, z+.06)], [(0, 1, 2, 3), (0, 6, 5, 4)], liso_('ave_', '#4a4a58'))
    return 'teo_cidade', dict(pos=(.12, .2, .05), giro=math.pi-.55, maoE=(-.27, -.04, .84), maoD=(.27, -.02, .84), peE=(-.09, -.12, 0), peD=(.09, .12, 0), olhar=.5, queixo=-.18, cabeca=.05, rosto=dict(boca='o', olho=1.1, sobry=.8, px=.6)), ((.05, -5.3, .85), 25, 95.)
def deserto(g):
    def duna(x, y, e, a, f): s = (y*math.cos(a)+x*math.sin(a))/e+f+.22*math.sin(x*.21+f*5); q = s % 1; return suave(q/.76) if q < .76 else suave((1-q)/.24)
    fl.altura = lambda x, y: .05*math.sin(x*.9+y*.5)+1.0*rampa(y, 3.5, 9)*duna(x, y, 7.5, .35, .1)+2.1*rampa(y, 12, 24)*duna(x, y, 13, -.30, .4)+.55*rampa(abs(x), 1.6, 5)
    terreno(fl.altura, pinta('areia', ('#b8703c', '#d08a48', '#e0a45c', '#ecbc78'), .35, onda=1.7, relevo=.30)); ro = pinta('arenito', ('#8a3c26', '#c0643a', '#dc8a50', '#a04c30', '#eab07a'), 1.6, faixas=1.6, aresta='#ffd8a0', relevo=.5, topo=('#dca060', '#f0c484'), corte=.90)
    def mesa(x, y, r, h, s, base=1.5): z0 = fl.altura(x, y)-.8; P = [(0, base), (.10, base*.86), (.20, 1.10), (.23, 1.0), (.42, .93), (.45, 1.0), (.50, .97), (.68, .86), (.71, .93), (.78, .90), (.93, .82), (.95, .90), (.985, .86), (1., .72)]; return torno('mesa', x, y, [(z0+u*h, r*q) for u, q in P], ro, s, 130, .16, .055)
    mesa(-6.8, 25, 3.0, 10.5, 1); mesa(6.4, 30, 3.8, 13.5, 2); mesa(-1.6, 37, 2.2, 9, 5); mesa(2.9, 17, .75, 6.0, 4, 2.0); mesa(-12, 36, 5, 14, 7)
    # arco de pedra
    A = [(-4.9, 13, .3), (-4.7, 13, 2.6), (-4.0, 13, 4.3), (-2.6, 13.2, 4.9), (-1.5, 13.4, 3.7), (-1.15, 13.5, 1.9), (-1.2, 13.5, .2)]; o = tubo('arco', A, [1.05, .85, .72, .60, .55, .62, .95], ro, 26, 60); gg = np.random.default_rng(3); v = o.data.vertices; import mathutils
    for q in v: n = mathutils.noise.noise_vector(q.co*1.1)*.34+mathutils.noise.noise_vector(q.co*3.1)*.12; q.co += n
    ca = pinta('cacto', ('#2f5f34', '#4a8440', '#7aa850'), 5., aresta='#cfe08a', relevo=.1)
    def cacto(x, y, h): b = V((x, y, fl.altura(x, y)-.1)); r = h*.085; tubo('cacto', [b, b+V((0, 0, h*.5)), b+V((.02, 0, h*.93)), b+V((.02, 0, h))], [r*.9, r*1.05, r, r*.25], ca, 48, 26, 12, .24); [tubo('cacto', [b+V((0, 0, h*z)), b+V((l*r*2.0, 0, h*z)), b+V((l*r*2.9, 0, h*(z+.08))), b+V((l*r*2.9, 0, h*(z+c)-.05)), b+V((l*r*2.9, 0, h*(z+c)))], [r*.55, r*.62, r*.66, r*.6, r*.15], ca, 40, 26, 9, .24) for l, z, c in ((1, .38, .36), (-1, .50, .28))]
    cacto(1.75, 2.0, 2.5); cacto(-3.6, 7.2, 2.7); cacto(4.4, 11, 2.8); cacto(-1.7, 18, 2.2); cacto(.7, 9.8, 1.3)
    os_ = pinta('osso', ('#cbb58e', '#e8dabb', '#f6eed8'), 5., aresta='#fffaf0'); cx, cy = -1.95, 3.3; co = [V((cx+.35*i-.8, cy+.42*i, .06+.22*math.sin((i+1)/9*math.pi))) for i in range(9)]
    [pedra(p, (.13, .16, .12), os_, i, 8) for i, p in enumerate(co)]
    for i, p in enumerate(co[1:8]):
        h = 1.35*math.sin((i+1.6)/9*math.pi)**.7
        for l in (-1, 1): d = V((.78, -.64, 0))*l; tubo('costela', [p, p+d*.38*h+V((0, 0, h*.55)), p+d*.62*h+V((0, 0, h*.95)), p+d*.42*h+V((0, 0, h*1.42)), p+d*.05*h+V((0, 0, h*1.55))], [.062, .06, .048, .034, .008], os_, 10, 20)
    pe = pinta('pedrisco', ('#8a4a30', '#b8703c', '#d89a5c'), 4., aresta='#ffe0b0', topo=('#e0a868', '#f2cc90'), corte=1.05); [pedra((x, y, fl.altura(x, y)+t*.2), (t, t*.8, t*.6), pe, i, 12) for i in range(70) for x, y, t in ((g.uniform(-1, 1)*(1.6+max(0, i-20)*.10), g.uniform(-3.4, 1)+max(0, i-20)*.28, g.uniform(.03, .13)*(1+(i % 9 == 0)*1.6)),) if abs(x) > .55 or y > 1.5]; pedra((1.55, -2.2, .1), (.55, .42, .36), pe, 77, 18)
    mat_mato(); mato(g, [(g.uniform(-1, 1)*(1.8+y*.3), y, g.uniform(.6, 1.1)) for y in g.uniform(-3, 14, 34)], ('#a8863c', '#c8a850', '#8a7a3a'), .30, 18, .008, .6)
    return 'lia', dict(pos=(-.05, 0, fl.altura(-.05, 0)), giro=.5, maoD=(.17, -.20, 1.50), cotD=(1, .2, .2), punhoD=(1.1, 0), dedosD=.05, maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1), queixo=-.06, cabeca=.04, rosto=dict(boca='traco', olho=.55, sobr=.6)), ((0, -5.4, .95), 25, 93.)
def neve(g):
    fl.altura = lambda x, y: .12*math.sin(x*.8+1)*math.cos(y*.6)+.45*rampa(abs(x+.4), 1.4, 4)+(2.4*rampa(y, 13, 30)-.55*math.exp(-((x-.6)/4.2)**2-((y-8.2)/3.0)**2)*1.5); nv = pinta('neve_', ('#9cc0e8', '#c4dcf4', '#e8f4ff', '#ffffff'), .8, relevo=.18); terreno(fl.altura, nv); s = No('gelo_lago'); im = textura.__globals__['lista']('gelo')[3]; t = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeNewGeometry').outputs['Position'], 1: (.22, .22, .22)}, operation='MULTIPLY').outputs[0]}, image=bpy.data.images.load(im)); m = s.fim(fl.com_nevoa(s, s.n('ShaderNodeMixShader', {0: .62, 1: s.n('ShaderNodeBsdfDiffuse', {0: s.mistura(1., t.outputs[0], srgb('#a4e0f0'), 'MULTIPLY')}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.9, .97, 1, 1), 'Roughness': .06}).outputs[0]}).outputs[0], .7)); malha('lago', [(-7, 3.5, -.12), (8, 3.5, -.12), (8, 14, -.12), (-7, 14, -.12)], [(0, 1, 2, 3)], m)
    pn = mat_mato('pinha', .25); tn = liso('neve_galho', '#eef6ff'); tr = fl.mat_casca(2); Mp = Monte()
    def pinheiro(x, y, h):
        z0 = fl.altura(x, y); tubo('tr', [(x, y, z0-.1), (x, y, z0+h*.5)], [h*.035, h*.02], tr, 8, 4, cor=(.1, 0, 0, 1)); n = max(5, int(5+h*1.3))
        for k in range(n):
            u = k/n; z = z0+h*(.14+.80*u); r = h*.30*(1-u)**.85+.05; q = 13 if r > .5 else 9; a0 = g.uniform(0, 6.28)
            for i in range(q): # galho = losango caído, com neve por cima
                a = a0+i/q*6.283+g.normal(0, .07); d = V((math.cos(a), math.sin(a), 0)); e = V((-d.y, d.x, 0)); R = r*g.uniform(.82, 1.12); w = R*.30; c0, c1, c2 = V((x, y, z+h*.075)), V((x, y, z))+d*R*.62+V((0, 0, -R*.12)), V((x, y, z))+d*R+V((0, 0, -R*.42)); c = np.array(srgb(('#1c4a4c', '#235a50', '#2f6c58')[g.integers(3)]))*g.uniform(.7, 1.1); c[3] = 1
                Mp.poe(pn, [c0, c1+e*w, c2, c1-e*w, c1+V((0, 0, R*.10)), c2+e*w*.5+V((0, 0, .02)), c2-e*w*.5+V((0, 0, .02))], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 5, 2), (3, 2, 6)], tuple(c)); f = V((0, 0, h*.012+.012)); b = .80+.1*g.random(); Mp.poe(tn, [c0+f, c0.lerp(c1+e*w*.72, b)+f, c0.lerp(c2, b)+f*1.2, c0.lerp(c1-e*w*.72, b)+f, c1+V((0, 0, R*.10))+f*2.2], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)])
    for x, y, h in ((-2.5, 2.2, 4.2), (2.75, 3.6, 5.0), (-4.2, 5.5, 5.6), (4.7, 7, 5.6), (-5.6, 9.5, 6)): pinheiro(x, y, h)
    for i in range(110): y = 13+g.random()**1.2*20; x = g.uniform(-1, 1)*(4+y*.4); (abs(x-2.4) > 2.2 or y > 17) and pinheiro(x, y, g.uniform(3, 6))
    Mp.fim(); mo = pinta('montanha', ('#1c3460', '#2f5080', '#4a70a0'), .5, topo=('#cfe4fa', '#ffffff'), aresta='#e8f6ff', corte=.36, relevo=.6)
    for x, y, r, h, s_ in ((-10, 46, 10, 19, 1), (5, 49, 11, 25, 2), (15, 44, 9, 16, 3)): torno('montanha', x, y, [(h*u, r*(1-u)**.85*g.uniform(.93, 1.07)+.05) for u in np.linspace(0, 1, 12)], mo, s_, 44, .20, .42, liso=False)
    # cabana de toras
    X, Y = 2.7, 13.6; Z = fl.altura(X, Y); tc = textura('madeira', 'dark_wooden', 1.2, '#d8a07a', nevoa=True); [tubo('tora', [(X-1.5, Y-1.2, Z+.12+i*.22), (X+1.5, Y-1.2, Z+.12+i*.22)], [.12, .12], tc, 10, 2) for i in range(7)]; [tubo('tora', [(X+l*1.35, Y-1.4, Z+.12+i*.22), (X+l*1.35, Y+1.4, Z+.12+i*.22)], [.12, .12], tc, 10, 2) for i in range(7) for l in (-1, 1)]; K = Monte(); K.caixa(tc, (X-1.3, Y-1.1, Z), (X+1.3, Y+1.2, Z+1.5)); [K.poe(tc, [(X-1.35, Y-1.12, Z+1.5), (X+1.35, Y-1.12, Z+1.5), (X, Y-1.12, Z+2.75)], [(0, 1, 2)])]
    jn = aceso('janela_', '#ffb04c', 4.5, .3); K.caixa(jn, (X-1.0, Y-1.36, Z+.62), (X-.38, Y-1.31, Z+1.18)); K.caixa(tc, (X-.72, Y-1.39, Z+.6), (X-.66, Y-1.35, Z+1.2)); K.caixa(tc, (X-1.02, Y-1.39, Z+.87), (X-.36, Y-1.35, Z+.93)); K.caixa(liso_('porta_', '#5a2c20'), (X+.25, Y-1.36, Z+.05), (X+.85, Y-1.30, Z+1.25)); K.caixa(jn, (X+.42, Y-1.38, Z+.85), (X+.68, Y-1.35, Z+1.10)); K.caixa(pinta('cham', ('#4a4a5c', '#7a7a8c'), 6), (X+.55, Y+.1, Z+2.0), (X+.95, Y+.5, Z+3.1)); K.fim(.02)
    [malha('telhado', [(X+l*1.85, Y+q*1.65, Z+1.22+dz) for q in (-1, 1) for dz in (0, .24)]+[(X, Y+q*1.65, Z+2.95+dz) for q in (-1, 1) for dz in (0, .26)], [(0, 2, 6, 4), (1, 5, 7, 3), (0, 1, 3, 2), (0, 4, 5, 1), (2, 3, 7, 6)], tn, cor=[(1, 1, 1, 1)]*8) for l in (-1, 1)]; luz((X-.7, Y-2.0, Z+.9), '#ff9c3c', 220, .3); luz((X+.5, Y-2.0, Z+1.), '#ff9c3c', 90, .3)
    [pedra((x, y, fl.altura(x, y)+.02), (t, t*.8, t*.65), pinta('pedra_neve', ('#3a4a70', '#5a7098', '#8098bc'), 3., topo=('#d8ecff', '#ffffff'), aresta='#d8f0ff', corte=.55) if i == 0 else bpy.data.materials['pedra_neve'], i, 14) for i, (x, y, t) in enumerate(((1.75, -1.6, .55), (-1.75, -1.2, .42), (-1.3, 3.6, .4), (2.0, 5.0, .5), (-2.6, 6, .6), (1.0, -2.6, .16), (-1.05, -2.5, .2)))]
    [torno('pegada', x, y, [(fl.altura(x, y)+.012, .075), (fl.altura(x, y)+.03, .10), (fl.altura(x, y)+.0, .13)], nv, i, 14, 0, 0, amassa=1.5) for i in range(12) for x, y in ((-.05+(.10 if i % 2 else -.10)+.02*i, .4+i*.30),)]; lt = V((-.95, 1.2, fl.altura(-.95, 1.2))); K = Monte(); fe = liso_('ferro', '#2a2838'); tubo('ptl', [lt, lt+V((0, 0, 1.25))], [.04, .035], tc, 8, 4); K.caixa(aceso_('lamp_', '#ffc060', 7.), lt+V((-.07, -.07, 1.28)), lt+V((.07, .07, 1.50))); K.caixa(fe, lt+V((-.10, -.10, 1.25)), lt+V((.10, .10, 1.28))); K.caixa(tn, lt+V((-.13, -.13, 1.50)), lt+V((.13, .13, 1.60))); K.fim(.01); luz(lt+V((.12, -.18, 1.4)), '#ffa048', 60, .08)
    return 'teo_frio', dict(pos=(-.02, 0, fl.altura(-.02, 0)-.03), giro=-.30, maoE=(-.02, -.19, 1.10), maoD=(.05, -.21, 1.05), cotE=(-1, .1, -.6), cotD=(1, .1, -.6), dedosE=.7, dedosD=.7, inclina=.06, queixo=.04, rosto=dict(boca='dentes', olho=.8, sobr=.5, sobry=.5)), ((0, -5.4, 1.0), 25, 94.)
def vulcao(g):
    rio = lambda y: 1.25+.95*math.sin(y*.33+2.0)*rampa(y, -1, 5)-.08*max(0, y-4); lar = lambda y: .62+.045*max(0, y)
    def h(x, y): d = abs(x-rio(y))/lar(y); return (.16*math.sin(x*1.1+y*.7)+.10*math.sin(x*2.7-y*1.9)+.10+.7*rampa(abs(x), 2.2, 7)+1.0*rampa(y, 14, 30))-(.75+1.0*rampa(y, 14, 30))*suave((1.35-d)/.5)
    fl.altura = h; ro = pinta('basalto', ('#1a1420', '#2c222e', '#43343e', '#5c4648'), 2.2, aresta='#c87a5a', relevo=.6); terreno(h, ro); s = No('lava_'); im = textura.__globals__['lista']('lava')[3]; p = s.n('ShaderNodeNewGeometry').outputs['Position']; t = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeVectorMath', {0: p, 1: (.42, .22, .4)}, operation='MULTIPLY').outputs[0]}, image=bpy.data.images.load(im)); n = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: (1.5, .7, 1)}, operation='MULTIPLY').outputs[0], 'Scale': 1.3, 'Detail': 5., 'Distortion': 1.2}).outputs[0]; c = s.rampa(n, [(.30, srgb('#4a0c0a')), (.42, srgb('#d8300c')), (.52, srgb('#ff7a14')), (.62, srgb('#ffc83c')), (.72, srgb('#fff2a0'))]); c = s.mistura(.35, c, t.outputs[0]); lv = s.fim(fl.com_nevoa(s, s.n('ShaderNodeEmission', {0: c, 1: 2.6}).outputs[0], .35)); Y = np.linspace(-7, 40, 160); malha('lava', [(rio(y)+l*lar(y)*1.6, y, -.20+1.5*rampa(y, 14, 40)*.62) for y in Y for l in (-1, 1)], [(i*2, i*2+1, i*2+3, i*2+2) for i in range(159)], lv)
    for i in range(46): y = -3+g.random()*20; x = rio(y)+g.uniform(-.8, .8)*lar(y); t_ = g.uniform(.07, .26); pedra((x, y, -.20), (t_, t_*.8, .05), ro, i, 10)   # crosta boiando
    for y, e in ((-1.6, 90), (1.6, 130), (5, 190), (9, 260), (14, 380), (20, 500)): luz((rio(y), y, .35), '#ff6a1c', e*.45, .6)
    def coluna(x, y, r, z): # colunas de seis lados
        P = [(math.cos(a), math.sin(a)) for a in np.arange(6)*math.pi/3+.3]; b = h(x, y)-.4; Kc.poe(cb, [(x+a*r, y+c*r, q) for q in (b, z) for a, c in P], [(i, (i+1) % 6, 6+(i+1) % 6, 6+i) for i in range(6)]+[tuple(range(6, 12))])
    cb = pinta('v_coluna', ('#120e18', '#221a26', '#362a34', '#4a3a40'), 3.5, estica=(1, 1, .35), relevo=.9); Kc = Monte()
    for cx, cy, n_, H in ((-2.7, 3.4, 30, 3.0), (4.4, 6.4, 34, 4.2), (-5.4, 9.5, 46, 5.2), (6.8, 13, 40, 6), (-2.2, -1.9, 9, .7)):
        for i in range(n_): a = i*2.4; d = .30*math.sqrt(i)*1.02; coluna(cx+math.cos(a)*d, cy+math.sin(a)*d, .275, H*(1-(d/2.4)**1.5*.75)*g.uniform(.70, 1.12))
    Kc.fim(.02); [pedra((x, y, h(x, y)+t_*.25), (t_, t_*.8, t_*g.uniform(.6, 1.3)), ro, i+60, 18) for i, (x, y, t_) in enumerate([(-1.7, .8, .5), (2.75, 1.6, .55), (-1.35, -2.4, .30), (2.35, -1.7, .40)]+[(g.uniform(-2, 2), q, g.uniform(.03, .11)) for q in g.uniform(-3.4, 2, 60)]+[(g.uniform(-1, 1)*(2+q*.4), q, g.uniform(.12, .5)) for q in g.uniform(2, 20, 34)]) if abs(x-rio(y)) > lar(y)*1.3]
    # cone com lava escorrendo
    s = No('cone'); ge = s.n('ShaderNodeNewGeometry'); po = ge.outputs['Position']; se = s.n('ShaderNodeSeparateXYZ', {0: po}); an = s.conta('ARCTAN2', s.conta('SUBTRACT', se.outputs[1], 40.), s.conta('SUBTRACT', se.outputs[0], -.8)); nz = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeCombineXYZ', {'X': s.conta('MULTIPLY', an, 5.), 'Y': s.conta('MULTIPLY', se.outputs[2], .16)}).outputs[0], 'Scale': 1.2, 'Detail': 3.}).outputs[0]; f = s.rampa(s.conta('ADD', nz, s.conta('MULTIPLY', se.outputs[2], .0068)), [(.635, (0, 0, 0)), (.665, (1, 1, 1))]); d = s.n('ShaderNodeBsdfDiffuse', {0: s.rampa(s.n('ShaderNodeTexNoise', {'Vector': po, 'Scale': .8, 'Detail': 6.}).outputs[0], [(.35, srgb('#1c1420')), (.65, srgb('#4c3440'))])}).outputs[0]; e = s.n('ShaderNodeEmission', {0: s.rampa(nz, [(.5, srgb('#ff4a10')), (.70, srgb('#ffc040'))]), 1: 2.4}).outputs[0]; mt = s.fim(s.n('ShaderNodeMixShader', {0: f, 1: fl.com_nevoa(s, d, .75), 2: e}).outputs[0])
    torno('cone', -.8, 40, [(-1, 15), (3, 11.2), (7, 7.6), (11, 4.9), (14.5, 3.1), (17, 2.2), (17.4, 1.9), (16.6, 1.5)], mt, 4, 160, .05, .07); K = Monte(); be = aceso('brasa', '#ff9a30', 9., .2)
    fm = No('fumaca'); nn = fm.n('ShaderNodeTexNoise', {'Vector': fm.n('ShaderNodeNewGeometry').outputs['Position'], 'Scale': .7, 'Detail': 4.}).outputs[0]; zz = fm.n('ShaderNodeSeparateXYZ', {0: fm.n('ShaderNodeNewGeometry').outputs['Normal']}).outputs[2]; fm = fm.fim(fm.n('ShaderNodeEmission', {0: fm.rampa(fm.conta('SUBTRACT', fm.conta('MULTIPLY', nn, .55), fm.conta('MULTIPLY', zz, .30)), [(.0, srgb('#2a1620')), (.28, srgb('#5a2a2c')), (.42, srgb('#c04a24')), (.56, srgb('#ff8a3c'))])}).outputs[0]); esferas([(V((-.8+.35*i*math.sin(i*.6)*.5+i*.22+g.normal(0, .5), 40, 17.6+i*.62)), 1.0+i*.17+g.uniform(0, .5)) for i in range(20) for _ in range(3)], .16, 2, 'fumaca', fm)
    for i in range(60): a = g.uniform(-1.0, 1.0); u = np.linspace(0, 1, 9); T = g.uniform(3, 7); K_ = [V((-.8+math.sin(a)*T*q, 39, 17.3+math.cos(a)*T*q*1.7-5*q*q)) for q in u*g.uniform(.6, 1)]; tubo('jato', K_, [.012, .05], be, 5, 10)
    bolinhas('brasas', [(g.uniform(-4, 5), g.uniform(-3, 14), g.random()**1.5*5, g.uniform(.5, 1.5), LIN(('#ffffff', '#ffb080')[i % 2])) for i in range(150)], be, .013)
    return 'lia', dict(pos=(-.42, 0, h(-.42, 0)), giro=.65, maoD=(.10, -.34, 1.42), maoE=(-.12, -.30, 1.30), cotD=(1, .2, -.2), cotE=(-1, .2, -.2), palmaD=1.2, dedosD=MAO['aberta'], dedosE=MAO['aberta'], abreD=1, abreE=1, inclina=-.12, quadril=(0, .05, .84), peD=(.13, -.15, 0), peE=(-.10, .20, 0), rosto=dict(boca='dentes', olho=1.1, sobr=-.6, sobry=.5)), ((.10, -5.3, 1.05), 25, 93.5)
def gruta(g):
    import mathutils; no = mathutils.noise; fl.altura = lambda x, y: -.05+.16*math.sin(x*1.2+y*.5)+.09*math.sin(x*2.3-y*1.4)+.55*rampa(abs(x), 1.5, 4)-.42*math.exp(-((x-.7)/1.5)**2-((y-3.6)/2.2)**2); ro = pinta('rocha_gruta', ('#181434', '#28204c', '#3c3468', '#544a86'), 1.3, aresta='#8c84d0', relevo=.6); terreno(fl.altura, ro, (-8, 8), (-7, 34), (120, 200)); malha('agua', [(-6, -6, -.20), (7, -6, -.20), (7, 12, -.20), (-6, 12, -.20)], [(0, 1, 2, 3)], espelho('agua_gruta', '#123c5c', .75, .06, 3., rug=.02))
    n, k = 170, 110; vs = [] # túnel
    for i in range(n):
        y = -7+42*i/(n-1); cx = .5*math.sin(y*.2); R = 3.7+.8*math.sin(y*.45)+.03*y
        for j in range(k): a = -.35+(math.pi+.70)*j/(k-1); d = V((math.cos(a), 0, math.sin(a)*1.28)); p = V((cx, y, .2))+d*R; q = no.noise(p*.42)*1.25+no.noise(p*1.1)*.5+abs(no.noise(p*2.4))*.32; vs.append(p-d*q)
    malha('teto', vs, [(i*k+j, i*k+j+1, (i+1)*k+j+1, (i+1)*k+j) for i in range(n-1) for j in range(k-1)], ro)
    for i in range(70): y = g.uniform(1.0, 24); x = g.uniform(-3, 3); R = 3.7+.8*math.sin(y*.45)+.03*y; z = .2+1.28*math.sqrt(max(.1, R*R-x*x))-.2; L = g.uniform(.5, 2.2); r = L*g.uniform(.08, .13); torno('estalactite', x, y, [(z+.6, r*2.2), (z, r*1.3), (z-L*.4, r*.7), (z-L*.8, r*.28), (z-L, .008)], ro, i, 22, .10, .10); i % 4 == 0 and abs(x) > 1.2 and torno('estalagmite', x, y, [(fl.altura(x, y)-.2, r*2), (fl.altura(x, y)+L*.25, r*.9), (fl.altura(x, y)+L*.55, .01)], ro, i+200, 22, .10, .10)
    def mat_cristal(nome, a, b, c, f):
        s = No(nome); ge = s.n('ShaderNodeNewGeometry'); lw = s.n('ShaderNodeLayerWeight', {0: .38}).outputs[1]; n = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: ge.outputs['Position'], 1: (1.5, 1.5, .5)}, operation='MULTIPLY').outputs[0], 'Scale': 3., 'Detail': 3.}).outputs[0]; v = s.n('ShaderNodeSeparateColor', {0: s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]}).outputs[0]; q = s.conta('ADD', s.conta('MULTIPLY', v, .55), s.conta('MULTIPLY', n, .5)); co = s.mistura(lw, s.rampa(q, [(.15, srgb(a)), (.55, srgb(b)), (.95, srgb(c))]), srgb(c)); no_ = s.n('ShaderNodeVectorMath', {0: ge.outputs['Normal'], 1: (-.55, -.5, .67)}, operation='DOT_PRODUCT').outputs['Value']; co = s.mistura(1., co, s.rampa(no_, [(.0, (.48, .48, .62)), (.55, (1, 1, 1))]), 'MULTIPLY')
        return s.fim(fl.com_nevoa(s, s.n('ShaderNodeMixShader', {0: .20, 1: s.n('ShaderNodeEmission', {0: co, 1: f}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .08}).outputs[0]}).outputs[0], .6))
    mc = {'c': (mat_cristal('cr_ciano', '#0f5a9c', '#2ec4e8', '#d4fbff', 1.25), '#3cd0ff'), 'r': (mat_cristal('cr_roxo', '#4a1c9c', '#a452f0', '#f4d8ff', 1.25), '#a45cff'), 'p': (mat_cristal('cr_rosa', '#9c1c70', '#ff5cb4', '#ffe0f0', 1.2), '#ff5cb8')}; Kc = Monte()
    def cristal(p, d, L, r, m):
        d = V(d).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); P = [(math.cos(a)*(1 if i % 2 else .82), math.sin(a)*(1 if i % 2 else .82)) for i, a in enumerate(np.arange(6)*math.pi/3)]; b = V(p)-d*.25; vs = [b+(u*x+w*y)*r*.8 for x, y in P]+[b+d*L*.76+(u*x+w*y)*r for x, y in P]+[b+d*L+(u*.2+w*.1)*r]
        for i in range(6): Kc.poe(m, [vs[i], vs[(i+1) % 6], vs[6+(i+1) % 6], vs[6+i]], [(0, 1, 2, 3)], (.25, 0, 0, 1)); Kc.poe(m, [vs[6+i], vs[6+(i+1) % 6], vs[12]], [(0, 1, 2)], (.85, 0, 0, 1))
    for x, y, t, c in ((-2.5, 2.9, 2.0, 'r'), (2.9, 4.4, 2.5, 'c'), (-2.6, 7.2, 2.4, 'c'), (1.7, 10.5, 2.3, 'p'), (-.9, 13.5, 2.0, 'r'), (3.2, 15, 3.0, 'c'), (-3.2, 18, 3.4, 'p'), (.6, 23, 3.4, 'c'), (1.55, -1.5, .55, 'p'), (-1.5, -1.9, .50, 'c'), (1.95, 1.2, .8, 'r'), (-.95, -2.7, .24, 'r'), (.95, -2.6, .22, 'c'), (1.25, .6, .30, 'c'), (-1.35, .9, .34, 'p'), (-.75, -1.3, .16, 'c')):
        z = fl.altura(x, y); inc = -np.sign(x)*.28
        for i in range(11): a = i*2.4; e = .32*math.sqrt(i)*t*.33; k_ = 1/(1+.33*i); cristal((x+math.cos(a)*e, y+math.sin(a)*e, z-.05), (inc+math.cos(a)*.16*math.sqrt(i), math.sin(a)*.16*math.sqrt(i)-.10, 1), t*max(.22, k_)*g.uniform(.85, 1.15), t*.13*max(.35, k_**.5), mc[c][0])
        luz((x-np.sign(x)*.4*t*.5, y-.55*t*.6-.2, z+t*.45), mc[c][1], 60*t*t if t > 1 else 26*min(1, t*2.2), .25)
    for i in range(16): y = g.uniform(3, 22); x = g.uniform(-2.6, 2.6); R = 3.7+.8*math.sin(y*.45)+.03*y; z = .2+1.28*math.sqrt(max(.1, R*R-x*x))-.7; c = 'crp'[i % 3]; [cristal((x+g.normal(0, .15), y+g.normal(0, .15), z+.2), (g.normal(0, .3), g.normal(0, .3), -1), g.uniform(.5, 1.2), g.uniform(.06, .12), mc[c][0]) for _ in range(4)]
    Kc.fim(); bolinhas('po_magico', [(g.uniform(-3, 3), g.uniform(-3, 14), g.uniform(0, 4), g.uniform(.4, 1.3), LIN(('#7ae8ff', '#e0a0ff', '#ffb0dc')[i % 3])) for i in range(170)], aceso('po_', '#ffffff', 6., .2), .010); [pedra((x, y, fl.altura(x, y)+.05), (t, t*.8, t*.7), ro, i, 16) for i, (x, y, t) in enumerate(((-1.75, .4, .42), (1.9, -.6, .36), (1.05, -2.7, .2), (-1.15, -2.9, .16), (-1.2, 2.2, .3)))]; malha('fundo_luz', [(-4, 34, -1), (5, 34, -1), (5, 34, 7), (-4, 34, 7)], [(0, 1, 2, 3)], aceso('fundo_', '#7ab8ff', .9, 0)); luz((.4, 27, 2.6), '#8cc4ff', 1400, 1.); luz((-1.2, -4.2, 2.6), '#c4b8ff', 150, .8)
    return 'lia', dict(pos=(-.10, 0, fl.altura(-.1, 0)), giro=.45, maoD=(.32, -.30, 1.46), cotD=(.8, .3, -.8), dedosD=MAO['um'], maoE=(-.30, -.10, .98), dedosE=.2, abreE=.5, queixo=-.12, cabeca=-.06, rosto=dict(boca='riso', olho=1.2, sobry=.9, px=.4)), ((.05, -5.2, .95), 25, 94.)
def reino(g):
    beira = lambda x: 1.9+.5*math.sin(x*.9)+.25*math.sin(x*2.3); fl.altura = lambda x, y: .10*math.sin(x*.9+1)*math.cos(y*.7)+.30*rampa(abs(x), 1.2, 3.4)-9*rampa(y, beira(x), beira(x)+.8)**1.4; gr = pinta('relva', ('#3f8a34', '#64b03e', '#94cc4c', '#c4e066'), 1.6, relevo=.1); ro = pinta('rocha_ilha', ('#6a5a70', '#94809a', '#c4aeb4', '#e0ccc4'), 1.0, topo=('#5aa03c', '#a4d454'), aresta='#fff0dc', relevo=.5, faixas=.7, corte=.70); terreno(fl.altura, gr, (-9, 9), (-7, 3.2), (150, 120))
    def ilha(x, y, z, r, s): torno('ilha', x, y, [(z-r*1.55, r*.04), (z-r*1.15, r*.20), (z-r*.75, r*.44), (z-r*.38, r*.74), (z-r*.10, r*.98), (z, r*1.0)], ro, s, 90, .12, .11, liso=False); return torno('ilha_topo', x, y, [(z-.01, r*1.03), (z+.05*r, r*1.0), (z+.12*r, r*.74), (z+.16*r, r*.40), (z+.17*r, r*.05)], gr, s, 90, .12, .02)
    ilha(1.4, 27, .6, 6.6, 3); ilha(-5.2, 17, 4.6, 1.7, 5); ilha(4.9, 15, 5.6, 1.15, 6); ilha(-7.5, 33, 10, 2.8, 7); ilha(8.6, 40, 13, 3, 8); ilha(-3.2, 11, -1.7, 1.2, 9)
    # castelo
    pc = textura('pedra_castelo', 'castle_wall_slates', 2.6, '#fff0e4', nevoa=True); tl = pinta('telha_azul', ('#2c5aa8', '#3f7ac8', '#5f9ae0'), 2.5, estica=(1, 1, 3), aresta='#b4dcff'); ou = liso_('ouro', '#f0c050', brilho=.2); jl = liso_('janela_c', '#3a3458'); K = Monte(); X, Y, Z = 1.6, 27, 1.5
    def torre(x, y, r, h, z=Z): torno('torre', x, y, [(z-.6, r*1.12), (z+.3, r), (z+h*.86, r*.96), (z+h*.88, r*1.20), (z+h, r*1.20)], pc, 1, 28, 0, 0, liso=False); torno('cone', x, y, [(z+h, r*1.42), (z+h+r*1.5, r*.72), (z+h+r*3.2, r*.12), (z+h+r*3.6, .01)], tl, 1, 28, 0, .01); tubo('mastro', [(x, y, z+h+r*3.4), (x, y, z+h+r*4.6)], [.03, .03], ou, 6, 2); b = z+h+r*4.55; K.poe(liso_('bandeira', '#e0445a'), [(x, y, b), (x+r*1.1, y, b-.12), (x+r*.8, y, b-.28), (x+r*1.15, y, b-.46), (x, y, b-.5)], [(0, 1, 2), (0, 2, 4), (2, 3, 4)]); [K.caixa(jl, (x+dx-r*.13, y-r*1.05, z+h*q), (x+dx+r*.13, y-r*.9, z+h*q+r*.6)) for q in (.30, .62) for dx in (0,)]
    for a in ((X, Y+1.4, 1.05, 9.0), (X-1.7, Y+.4, .70, 6.2), (X+1.8, Y+.5, .75, 6.8), (X-3.4, Y-1, .72, 3.8), (X+3.5, Y-1, .72, 4.0), (X-1.0, Y-2.2, .50, 3.0), (X+1.0, Y-2.2, .50, 3.0), (X+.9, Y+2.2, .5, 7.6)): torre(*a)
    for a, b, c, d, h in ((X-3.4, X+3.5, Y-1.2, Y-.8, 2.5), (X-1.0, X+1.0, Y-2.4, Y-2.0, 2.5), (X-2, X+2.1, Y, Y+1.6, 4.4)): K.caixa(pc, (a, c, Z-.6), (b, d, Z+h)); [K.caixa(pc, (q, c-.06, Z+h), (q+.24, d, Z+h+.26)) for q in np.arange(a, b-.2, .46)]
    K.caixa(jl, (X-.42, Y-2.46, Z-.3), (X+.42, Y-2.38, Z+1.1)); K.poe(tl, [(X-2.1, Y-.1, Z+4.4), (X+2.2, Y-.1, Z+4.4), (X+2.2, Y+1.7, Z+4.4), (X-2.1, Y+1.7, Z+4.4), (X-2.1, Y+.8, Z+5.8), (X+2.2, Y+.8, Z+5.8)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)]); K.fim(.03)
    # cachoeiras
    s = No('queda'); u = s.n('ShaderNodeSeparateXYZ', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}); n = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeCombineXYZ', {'X': s.conta('MULTIPLY', u.outputs[0], 9.), 'Y': s.conta('MULTIPLY', u.outputs[1], 1.4)}).outputs[0], 'Scale': 1.4, 'Detail': 3.}).outputs[0]; al = s.conta('MULTIPLY', s.conta('MULTIPLY', s.conta('SINE', s.conta('MULTIPLY', u.outputs[0], 3.1416)), 2.2, use_clamp=True), s.conta('POWER', s.conta('SUBTRACT', 1., u.outputs[1], use_clamp=True), .8)); q = s.fim(s.n('ShaderNodeMixShader', {0: al, 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: s.n('ShaderNodeEmission', {0: s.rampa(n, [(.36, srgb('#7ac0f0')), (.50, srgb('#c4e8ff')), (.62, srgb('#ffffff'))])}).outputs[0]}).outputs[0])
    for x, y, z, w, h in ((-1.8, 20.6, .75, 1.0, 9), (4.6, 21.3, .75, .7, 8), (-5.0, 15.4, 4.72, .5, 6), (4.95, 13.95, 5.68, .35, 5)): m = 14; malha('queda', [(x+l*w/2*(1+.5*i/m), y-.35*math.sin(min(1, i/3)*1.57), z-h*(i/m)**1.3) for i in range(m+1) for l in (-1, 1)], [(i*2, i*2+1, i*2+3, i*2+2) for i in range(m)], q, [(l, i/m) for i in range(m+1) for l in (0, 1)]).visible_shadow = False
    # árvore de flor e jardim
    ms = fl.mat_casca(1); tubo('cerej', [(-2.15, .9, -.1), (-2.05, .9, 1.0), (-1.75, .85, 1.9), (-1.95, .8, 2.9)], [.20, .13, .10, .06], ms, 14, 24, cor=(.12, 0, 0, 1)); [tubo('cerej', [(-1.95, .87, 1.4+i*.3), (-1.95+d*.5, .8-i*.1, 2.0+i*.3), (-1.95+d*1.0, .6, 2.35+i*.33)], [.07, .02], ms, 8, 14, cor=(.1, 0, 0, 1)) for i, d in enumerate((1, -.8, .9, -.7, .5))]; L = []; pal = [np.array(srgb(c)) for c in ('#e0709c', '#f49abc', '#ffc4d8', '#ffe6ee')]
    copa(g, [(-1.0, .6, 2.55, .52), (-2.7, .7, 2.6, .60), (-1.6, .5, 3.15, .66), (-2.5, .8, 3.5, .60), (-1.15, .8, 3.5, .48), (-1.9, .9, 3.95, .5)], ('#e0709c', '#f49abc', '#ffc4d8', '#ffe6ee'), mat='petala')
    mat_mato()
    ok = lambda x, y: y < beira(x)-.05 and abs(x-.18*math.sin(y*1.2)) > .42; pts = [(x, y, g.uniform(.6, 1.2)) for x, y in zip(g.uniform(-3.4, 3.4, 900), g.uniform(-4.2, 2.6, 900)) if ok(x, y)]; mato(g, pts, ('#3f8a30', '#62ac3a', '#8ccc48', '#b8dc5c'), .21, 11, .012); flores(g, pts[::4], ('#ffffff', '#ffd84c', '#ff8ab4', '#a48cff', '#ff7a5c'))
    pl = pinta('laje', ('#b4a494', '#d4c4b0', '#ecdcc8'), 3., aresta='#fff4e0'); [pedra((.18*math.sin(y*1.2)+g.normal(0, .05), y, fl.altura(0, y)+.0), (g.uniform(.20, .30), .17, .05), pl, i, 10) for i, y in enumerate(np.arange(-4.4, 1.7, .40))]; [pedra((x, y, fl.altura(x, y)+.02), (t, t*.8, t*.7), ro, i+30, 15) for i, (x, y, t) in enumerate(((1.85, .9, .42), (1.5, 1.4, .24), (-1.5, -1.9, .26), (1.55, -2.2, .34)))]
    # mar de nuvens embaixo
    nm = No('nuvem3d'); zz = nm.n('ShaderNodeSeparateXYZ', {0: nm.n('ShaderNodeNewGeometry').outputs['Normal']}).outputs[2]; nm = nm.fim(fl.com_nevoa(nm, nm.n('ShaderNodeEmission', {0: nm.rampa(zz, [(.05, srgb('#a4bce8')), (.45, srgb('#d8e4fa')), (.80, srgb('#ffffff'))])}).outputs[0], .5)); esferas([(V((x+g.normal(0, 1.1), y+g.normal(0, .6), -7.4+.02*y+g.normal(0, .4))), g.uniform(.7, 1.9)) for y in (13, 18, 24, 31, 39) for x in np.linspace(-y*.55, y*.55, 13) for _ in range(2)], .17, 3, 'mar_nuvens', nm).visible_shadow = False
    for i in range(6): x, y, z = 3.2-i*.55, 20+i*.7, 9.6+.35*i+g.normal(0, .2); malha('ave', [(x, y, z), (x-.24, y, z+.13), (x-.5, y, z+.03), (x-.24, y, z+.05), (x+.24, y, z+.13), (x+.5, y, z+.03), (x+.24, y, z+.05)], [(0, 1, 2, 3), (0, 6, 5, 4)], liso_('ave_', '#ffffff'))
    return 'teo_cidade', dict(pos=(.10, -.1, fl.altura(.1, -.1)+.05), giro=math.pi-.45, maoD=(.52, -.10, 1.42), cotD=(1, .3, -.6), dedosD=MAO['aberta'], abreD=.9, maoE=(-.50, -.06, 1.36), cotE=(-1, .3, -.6), dedosE=MAO['aberta'], abreE=.9, queixo=-.10, olhar=.3, rosto=dict(boca='riso', olho=1.1, sobry=.8)), ((0, -5.4, 1.25), 25, 93.)
TODOS = dict(pantano=pantano, cidade=cidade, abandonada=abandonada, deserto=deserto, neve=neve, vulcao=vulcao, gruta=gruta, reino=reino)
def prepara(nome, larg=720, gente=True, folga=1.):
    """monta tudo e devolve (cena, câmera, personagem, pose)"""
    global sc; limpar(); sc = bpy.context.scene; g = np.random.default_rng(11); c = C.get(nome); fl.NEVOA.clear(); fl.NBAIXA[:] = c['baixa'] if c else (.7, .7, .9)
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = srgb('#3a3478'); b.inputs[1].default_value = .95; cd = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cd); sc.collection.objects.link(o); sc.camera = o; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.clip_end = 200
    quem, pose, (loc, lente, inc) = TODOS[nome](g); o.location = loc; cd.lens = lente/folga; o.rotation_euler = (math.radians(inc), 0, 0); r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = round(larg*folga), round(larg*folga*16/9); r.film_transparent = False
    if c: amb.clima(nome, o, 14.); amb.vento(40)
    else: fl.nevoa('#4a58c0', 6, 34)
    for x in list(sc.objects):
        if x.name.startswith('bruma') and nome not in ('pantano',): bpy.data.objects.remove(x)
    a = None
    if gente:
        a = getattr(M, quem)(); a.pose(**pose)
        for t in M.LZ.values(): t.default_value = srgb(c['pele'] if c else '#bcb4f4')
    sc.view_settings.view_transform = 'Standard'; k = sc.cycles; k.use_denoising = True; k.max_bounces = 3; k.diffuse_bounces = 1; k.glossy_bounces = 2; k.transparent_max_bounces = 24; k.caustics_reflective = k.caustics_refractive = False; k.sample_clamp_indirect = 3.; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('NUCLEOS', 2)); return sc, o, a, pose
if __name__ == '__main__':
    """prova: python cenarios.py <nome> <saida.png> [largura]
    camadas para vídeo: python cenarios.py <nome> camadas <pasta> [largura] [quadros]   fundo com folga, distância de cada ponto e a personagem viva em quadros soltos"""
    t = time.time(); nome, sai = sys.argv[1:3]
    if sai != 'camadas':
        L = int(sys.argv[3]) if len(sys.argv) > 3 else 720; s, o, a, p = prepara(nome, L); s.cycles.samples = int(os.environ.get('AM', 16 if L < 600 else 48)); s.render.filepath = sai; print(nome, 'monta', round(time.time()-t), flush=True); t = time.time(); bpy.ops.render.render(write_still=True); print(nome, 'render', round(time.time()-t)); sys.exit()
    from movimento import respira, pisca, Mola, Dedos, PADRAO
    D = f'{sys.argv[3]}/{nome}'; L = int(sys.argv[4]) if len(sys.argv) > 4 else 720; Q = int(sys.argv[5]) if len(sys.argv) > 5 else 90; os.makedirs(D, exist_ok=True); FO = 1.14; s, o, a, p = prepara(nome, L, folga=FO); r = s.render; W, H = r.resolution_x, r.resolution_y; env = [x for x in s.objects if x.type in ('MESH', 'LIGHT') and x.name not in ('astro', 'cheia')]; meus = set()
    def sobe(x): return x == a.raiz or (x.parent and sobe(x.parent))
    for x in [x for x in env if x.name.startswith(('monte_vaga', 'monte_brasa', 'monte_po_'))]: env.remove(x); bpy.data.objects.remove(x)   # partícula parada no ar: quem voa é o acaba.py
    dela = [x for x in s.objects if x.type == 'MESH' and sobe(x)]; env = [x for x in env if x not in dela]; prof = -(o.matrix_world.inverted()@V(p['pos'])).z if bpy.context.view_layer.update() is None else 0
    for x in dela: x.visible_camera = False
    s.cycles.samples = int(os.environ.get('AM', 56)); r.image_settings.file_format = 'PNG'; r.filepath = f'{D}/fundo.png'; os.path.exists(r.filepath) or bpy.ops.render.render(write_still=True); print(nome, 'fundo', round(time.time()-t), flush=True); t = time.time()
    for x in env: x.hide_render = x.type == 'MESH'
    for x in dela: x.visible_camera = True
    r.film_transparent = True; r.use_persistent_data = True; s.cycles.samples = 10; s.cycles.use_denoising = False; s.cycles.max_bounces = 0; from bpy_extras.object_utils import world_to_camera_view as wcv; dg = bpy.context.evaluated_depsgraph_get(); pt = [wcv(s, o, x.matrix_world@V(c)) for x in dela for c in x.evaluated_get(dg).bound_box if x.name != 'nada']; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x = max(0, min(q.x for q in pt)-.07), min(1, max(q.x for q in pt)+.07); r.border_min_y, r.border_max_y = max(0, min(q.y for q in pt)-.04), min(1, max(q.y for q in pt)+.05); print('area', r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y, flush=True); mo, de = Mola(), Dedos(); fa = {'cidade': 'fala', 'gruta': 'fala'}
    for f in range(Q):
        q = respira({**PADRAO, **p}, f, 1.); m = math.sin(f*.07); q['cabeca'] += .05*m; q['olhar'] += .10*math.sin(f*.05+1); q['torce'] += .05*math.sin(f*.06); q['maoD'] = tuple(V(q['maoD'])+V((.02*math.sin(f*.13), 0, .018*math.sin(f*.11+1)))); q['pano'] = mo.passo((0, -.02-.03*math.sin(f*.21), .02*math.sin(f*.17))); q = de.passo(q, f, f == 0); q = pisca(q, f, (18, 64)); r.filepath = f'{D}/g{f:03d}.png'; a.pose(**q); bpy.ops.render.render(write_still=True)
    for x in env: x.hide_render = False
    for x in dela: x.hide_render = True
    r.film_transparent = False; r.use_border = False; P = amb.mapa('Position', D); m = np.array(o.matrix_world.inverted()); np.save(f'{D}/dist.npy', (-(P@m[2, :3]+m[2, 3])).astype(np.float32)); os.remove(f'{D}/Position.exr')
    __import__('json').dump(dict(folga=FO, prof=prof, foco=o.data.lens*FO/24, larg=L, quadros=Q), open(f'{D}/info.json', 'w')); print(nome, 'gente', round(time.time()-t))
