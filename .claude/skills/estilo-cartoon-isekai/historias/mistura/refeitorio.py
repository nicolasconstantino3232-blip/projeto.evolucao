"""REFEITÓRIO DO COLÉGIO PRISMA: salão alto de janelas em arco, uma mesa comprida e um estandarte por elemento, o quadro da regra na parede do fundo.
A gente senta do lado de lá da mesa principal (y = LUGAR_Y) olhando para -y; a câmera fica em y negativo. monta(cam) ergue tudo; mesa_principal() volta também no passe da gente, como recorte."""
from turma import *; from desenho import *; import time;import mata as MT, floresta as fl; from modelo import pil_img; from PIL import Image, ImageDraw, ImageFont
TAMPO, LUGAR_Y, FUNDO, LADO, ALTO = .70, .60, 11.5, 5.6, 7.2
MAD, MADC, PAR, PEDRA = '#a8643a', '#c98a50', '#e4c492', '#b98f68'
RC = lambda t: ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'fontes', 'RobotoCondensed_800ExtraBold.ttf'), int(t))
def rgb(h, f=1.): c = [x*f for x in srgb(h)[:3]]; return (*c, 1)
def m_pinta(nome, veio=0.):
    """cor da malha com manchas de pincel em degraus; veio > 0 estica a mancha ao longo da tábua"""
    m = bpy.data.materials.get(nome)
    if m: return m
    s = No(nome); p = s.n('ShaderNodeNewGeometry').outputs['Position']; esc = (1.2, 14, 14) if veio else (1, 1, 1); p = s.n('ShaderNodeVectorMath', {0: p, 1: esc}, operation='MULTIPLY').outputs[0]
    n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 1.3 if veio else 2.2, 'Detail': 4., 'Roughness': .6}).outputs[0]; c = s.mistura(1., s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], s.rampa(n, [(0., (.76, .70, .72)), (.42, (.92, .90, .90)), (.52, (1.03, 1.02, 1.)), (.63, (1.16, 1.13, 1.05))], 'CONSTANT'), 'MULTIPLY')
    return s.fim(fl.com_nevoa(s, s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]))
class Bloco:
    """junta caixas, tambores e chapas numa malha só"""
    def __init__(s, nome, veio=0., traco=.010, semente=3): s.v, s.f, s.c = [], [], []; s.n, s.ve, s.t, s.g = nome, veio, traco, np.random.default_rng(semente)
    def cx(s, c, t, cor, giro=0., q=.012, var=.07): MT._bloco(s.v, s.f, s.c, V(c), t, s.g, rgb(cor, s.g.uniform(1-var, 1+var)), giro, q); return s
    def torno(s, c, perfil, cor, lados=40):
        """peça de torno: perfil = [(raio, z), ...] de baixo para cima"""
        b = len(s.v); c = V(c)
        for r, z in perfil: s.v += [tuple(c+V((math.cos(a)*r, math.sin(a)*r, z))) for a in np.linspace(0, 2*math.pi, lados, endpoint=False)]
        s.c += [rgb(cor)]*(len(perfil)*lados); s.f += [(b+i*lados+j, b+i*lados+(j+1) % lados, b+(i+1)*lados+(j+1) % lados, b+(i+1)*lados+j) for i in range(len(perfil)-1) for j in range(lados)]+[tuple(b+j for j in range(lados))[::-1], tuple(b+(len(perfil)-1)*lados+j for j in range(lados))]; return s
    def face(s, P, cor): b = len(s.v); s.v += [tuple(p) for p in P]; s.c += [rgb(cor)]*len(P); s.f.append(tuple(range(b, b+len(P)))); return s
    def fim(s): o = malha(s.n, s.v, s.f, m_pinta('ref_madeira' if s.ve else 'ref_pinta', s.ve), liso=False, cor=s.c); s.t and tracar(o, MT.tinta_fundo('traco_ref', '#3a1f2a'), s.t); return o
def chapa(nome, img, c, w, h, normal=(0, -1, 0), brilho=.0, pregas=0.):
    """desenho pintado numa placa ou pano"""
    s = No('m_'+nome); t = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=pil_img(nome, img), extension='EXTEND'); d = s.n('ShaderNodeEmission', {0: t.outputs[0], 1: brilho}).outputs[0] if brilho else s.n('ShaderNodeBsdfDiffuse', {0: t.outputs[0]}).outputs[0]; m = s.fim(s.n('ShaderNodeMixShader', {0: t.outputs[1], 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: fl.com_nevoa(s, d)}).outputs[0])
    n = V(normal); u = V((0, 0, 1)).cross(n).normalized(); N = 24; vs, uv, fs = [], [], []
    for i in range(N+1):
        for j in (0, 1): vs.append(tuple(V(c)+u*((i/N-.5)*w)+V((0, 0, (j-.5)*h))+n*pregas*math.sin(i*1.3)*(1-j*.8))); uv.append((i/N, j))
    fs = [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(N)]; return malha(nome, vs, fs, m, uv, liso=True)
ELEM = (('fogo', '#d8482a', '#ffc04a'), ('areia', '#d9a03a', '#fff0c0'), ('planta', '#3f8a4a', '#d8f08a'), ('gelo', '#3a86c0', '#e0f8ff'), ('sombra', '#5a3f8a', '#d8b8ff'), ('som', '#c0487a', '#ffd8e8'))
def icone(d, e, x, y, r, c):
    if e == 'fogo': d.polygon([(x+r*a, y+r*b) for a, b in ((0, -1.1), (.22, -.45), (.52, -.62), (.66, .15), (.5, .7), (0, .98), (-.5, .7), (-.66, .1), (-.40, -.38), (-.2, -.2))], fill=c)
    elif e == 'areia': [d.polygon([(x-r*.9, y+r*(k*.42)+r*.1), (x-r*.2, y+r*(k*.42)-r*.35), (x+r*.9, y+r*(k*.42)+r*.1), (x+r*.2, y+r*(k*.42)-r*.08)], fill=c) for k in (-1, 0, 1)]
    elif e == 'planta': d.ellipse((x-r*.75, y-r*.8, x+r*.05, y+r*.25), fill=c); d.ellipse((x-r*.05, y-r*1., x+r*.75, y), fill=c); d.rectangle((x-r*.07, y-r*.1, x+r*.07, y+r*.95), fill=c)
    elif e == 'gelo': [d.line((x-r*math.cos(a), y-r*math.sin(a), x+r*math.cos(a), y+r*math.sin(a)), fill=c, width=int(r*.2)) for a in (math.pi/2, math.pi/6, -math.pi/6)]
    elif e == 'sombra': d.pieslice((x-r, y-r, x+r, y+r), 60, 300, fill=c)
    else: [d.arc((x-r*k, y-r*k, x+r*k, y+r*k), -55, 55, fill=c, width=int(r*.2)) for k in (.4, .75, 1.1)]; d.ellipse((x-r*.7, y-r*.25, x-r*.2, y+r*.25), fill=c)
def estandarte(e, cor, claro):
    W, H = 420, 1100; im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); d.polygon([(0, 0), (W, 0), (W, H-150), (W//2, H), (0, H-150)], fill=cor); d.line([(24, 0), (24, H-165), (W//2, H-34), (W-24, H-165), (W-24, 0)], fill='#f0c04a', width=20); d.rectangle((0, 0, W, 60), fill='#f0c04a'); d.ellipse((60, 270, W-60, 570), fill=E.mul(cor, .62)); icone(d, e, W/2, 420, 105, claro); return im
def quadro_regra():
    W, H = 1500, 760; im = Image.new('RGBA', (W, H), '#6a3a22'); d = ImageDraw.Draw(im); d.rectangle((14, 14, W-14, H-14), outline='#e8b04a', width=26); d.rectangle((60, 60, W-60, H-60), fill='#f6e6bc', outline='#8a5a2a', width=8)
    for t, y, z, c in (('REGRA Nº 1', 150, 92, '#8a5a2a'), ('ELEMENTOS', 300, 170, '#3a1f2a'), ('NÃO SE MISTURAM', 480, 160, '#c03028')): d.text((W/2, y), t, font=RC(z), fill=c, anchor='mm')
    d.line((250, 590, W-250, 590), fill='#c03028', width=12)
    for i, (e, c, _) in enumerate(ELEM[:5]): icone(d, e, 430+i*160, 648, 34, c)
    return im
def janela_luz():
    """vitral claro: céu dourado, copas lá fora e caixilhos"""
    W, H = 500, 1100; y = np.linspace(0, 1, H)[:, None, None]; k = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float); im = np.broadcast_to(k('#8fd0ee')+(k('#fff2c4')-k('#8fd0ee'))*np.clip(y*1.35, 0, 1), (H, W, 3)); im = Image.fromarray(im.astype('uint8')).convert('RGBA'); d = ImageDraw.Draw(im); g = np.random.default_rng(4)
    for y0, c in ((760, '#a8d890'), (880, '#74b86a')): [d.ellipse((x-90, y0+g.uniform(-60, 60), x+90, y0+420), fill=c) for x in range(0, W+80, 80)]
    return im
def mesa(B, x, y, comp, larg_=.86, z=TAMPO, cor=MADC):
    n = 4; w = larg_/n
    for i in range(n): B.cx((x, y-larg_/2+w*(i+.5), z-.03), (comp, w-.008, .06), cor)
    B.cx((x, y-larg_/2+.05, z-.105), (comp-.24, .05, .10), MAD).cx((x, y+larg_/2-.05, z-.105), (comp-.24, .05, .10), MAD)
    for l in (-1, 1): B.cx((x+l*(comp/2-.32), y, (z-.16)/2), (.13, larg_*.72, z-.16), MAD).cx((x+l*(comp/2-.32), y, .04), (.22, larg_*.92, .08), MAD)
def cadeira(B, x, y, sinal=1):
    B.cx((x, y, .47), (.44, .42, .055), MADC); [B.cx((x+a*.19, y+b*.18, .20), (.05, .05, .42), MAD) for a in (-1, 1) for b in (-1, 1)]; [B.cx((x+a*.19, y+sinal*.21, .72), (.05, .05, .60), MAD) for a in (-1, 1)]; B.cx((x, y+sinal*.21, .96), (.46, .045, .16), MADC).cx((x, y+sinal*.21, .74), (.40, .035, .07), MADC)
MESA_Y = .02
def mesa_principal():
    """mesa de frente, com as bandejas e a louça: também recorta a gente que senta atrás dela"""
    B = Bloco('mesa_principal', 1., .010); mesa(B, 0, MESA_Y, 3.9, .80); O = [B.fim()]; L = Bloco('louca', 0, .006, 5); z = TAMPO
    for x, c in ((-.54, '#e07a4a'), (.54, '#d9b05a')): # bandeja, prato e tigela de cada um
        L.cx((x, .06, z+.012), (.46, .32, .022), c, q=.03); L.torno((x+.06, .06, z+.024), ((.08, 0), (.125, .014), (.128, .02)), '#fff6e4'); L.torno((x-.17, .10, z+.024), ((.035, 0), (.062, .03), (.068, .055), (.060, .055), (.05, .034)), '#f6ead0')
    L.torno((1.05, .10, z), ((.07, 0), (.10, .06), (.095, .15), (.055, .20), (.06, .24)), '#5fa8b8').torno((-1.08, .08, z), ((.10, 0), (.16, .05), (.17, .085), (.15, .085)), '#c8844a'); [L.torno((-1.08+a, .08+b, z+.06), ((.03, 0), (.052, .035), (.046, .075), (.012, .09)), c) for a, b, c in ((-.06, .02, '#d8402e'), (.05, .04, '#e8a030'), (0, -.05, '#8ab83a'))]
    O.append(L.fim()); return O
def plateia(g):
    """alunos de cada mesa: gente de verdade, assada numa malha e repetida longe e fora de foco"""
    def fluo(sem, el): return lambda: base_(np.random.default_rng(sem), el)+[(fluxo(a, 56, a*.4, -20, 1.06, .16, 1.1, 3, 7), .034, .016, i % 3, .3) for i, a in enumerate(np.linspace(-60, 60, 9))]
    C = [aluno('p0', '#c98a5c', '#2f6f8a', '#5fb0c8', '#4a90a0', '#3a86c0', fluo(3, 44), '#2a3a5a', '#1a3a4a'), aluno('p1', '#8a5434', '#3a2030', '#7a4a6a', '#6a4426', '#5a3f8a', redemoinho, '#3a3a4a', '#1a1018'), aluno('p2', '#f0c8a4', '#4f8a3a', '#8ac05a', '#5a8a3a', '#3f8a4a', duna, '#6a4a2a', '#3a5a2a'), aluno('p3', '#e0a878', '#8a4a9a', '#c08ad0', '#8a5ab0', '#c0487a', rabo_chama, '#3a2a4a', '#4a2a5a')]; K = []; luz_gente()
    for i, h in enumerate(C):
        F = Folha(h, lugar=(0, 0, 0)); F.pes('E', ((-.12, -.30), -6)); F.pes('D', ((.12, -.28), 6)); F.col('quad', (0, (0, 0, -.36))); F.col('tronco', (0, ((8, 4, 12, 2)[i], 0, (0, 10, -12, 0)[i]))); F.col('cab', (0, ((8, 0, 4, -4)[i], (4, -6, 0, 8)[i], (10, 30, -34, -16)[i]))); F.col('brE', (0, ((46, 6, 26, 78), (60, 10, 30, 96), (30, 4, 30, 90), (52, 8, 24, 70))[i])); F.col('brD', (0, ((40, 8, 28, 88), (34, 6, 28, 84), (70, 14, 20, 96), (44, 8, 28, 80))[i])); F.rosto((-99, dict(boca=('riso', 'fala', 'o', 'riso')[i]))); F.assa(1); F.pose(0); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); L = []
        def pega(o):
            if o.type == 'MESH' and not o.hide_render: L.append((bpy.data.meshes.new_from_object(o.evaluated_get(dg)), o.matrix_world.copy()))
            for q in o.children: pega(q)
        R = h.raiz if hasattr(h, 'raiz') else h.o; pega(R); K.append(L)
        def some(o): o.hide_render = True; [some(q) for q in o.children]
        some(R)
    def poe(k, x, y, giro):
        M = Matrix.Translation((x, y, 0))@Matrix.Rotation(giro*G, 4, 'Z')
        for me, mw in K[k]: o = bpy.data.objects.new('plateia', me); o.matrix_world = M@mw; bpy.context.scene.collection.objects.link(o)
    return poe
def monta(cam, patio=False, roda=None):
    g = np.random.default_rng(12); fl.NBAIXA[:] = [1., .95, .9]
    P = Bloco('piso', 0, 0., 7); n = .46   # ladrilho em xadrez
    for i in range(-12, 12):
        for j in range(-8, 26): P.cx(((i+.5)*n, (j+.5)*n, -.03), (n-.012, n-.012, .06), ('#d8b488', '#b9825a')[(i+j) % 2], q=.01, var=.10)
    P.face([(-6, -5, -.05), (6, -5, -.05), (6, 12, -.05), (-6, 12, -.05)], '#7a4a34'); P.fim(); A = Bloco('parede', 0, .016, 9); y = FUNDO; vao, bay = 1.15, 3.7   # parede do fundo: três janelas em arco
    def arco(cx, z0, r, topo, N=16):
        a = [(cx+r*math.cos(t), z0+r*math.sin(t)) for t in np.linspace(math.pi, 0, N+1)]
        for (x0, h0), (x1, h1) in zip(a, a[1:]): A.face([(x0, y, h0), (x1, y, h1), (x1, y, topo), (x0, y, topo)], PAR); A.face([(x0, y, h0), (x0, y+.5, h0), (x1, y+.5, h1), (x1, y, h1)], '#fff0c8')
    for k in (-1, 0, 1):
        c = k*bay; arco(c, 4.6, vao, ALTO); base = 1.5 if k else 3.55; A.face([(c-vao, y, 0), (c+vao, y, 0), (c+vao, y, base), (c-vao, y, base)], PAR); [A.face([(c+l*vao, y, base), (c+l*vao, y+.5, base), (c+l*vao, y+.5, 4.6), (c+l*vao, y, 4.6)], '#fff0c8') for l in (-1, 1)]; A.cx((c, y-.08, base), (2*vao+.3, .34, .14), PEDRA)
        chapa('vidro%d' % k, janela_luz(), (c, y+.52, (base+5.8)/2), 2*vao+.2, 5.9-base, brilho=1.25); [A.cx((c+x, y+.46, (base+5.7)/2), (.05, .05, 5.7-base), '#7a4a30') for x in (-.39, .39)]; [A.cx((c, y+.46, z), (2*vao, .05, .05), '#7a4a30') for z in np.arange(base+.7, 5.6, .8)]
    for k in (-1.5, -.5, .5, 1.5): # colunas entre as janelas e o pano da parede
        w = bay-2*vao; A.face([(k*bay-w/2, y, 0), (k*bay+w/2, y, 0), (k*bay+w/2, y, ALTO), (k*bay-w/2, y, ALTO)], PAR); A.torno((k*bay, y-.12, 0), ((.34, 0), (.34, .30), (.25, .36), (.22, 4.3), (.30, 4.5), (.36, 4.62), (.36, 4.8)), PEDRA)
    A.cx((0, y-.05, .45), (2*LADO, .12, .9), '#8a4f34'); A.cx((0, y-.09, .93), (2*LADO, .2, .08), '#c98a50')
    for l in (-1, 1): # laterais: pilares com arco, lambri e portas de luz
        x = l*LADO; A.face([(x, -6, 0), (x, y, 0), (x, y, ALTO), (x, -6, ALTO)][::l], PAR); A.cx((x-l*.05, 3, .45), (.12, 18, .9), '#8a4f34'); A.cx((x-l*.09, 3, .93), (.2, 18, .08), '#c98a50')
        for q in np.arange(-1.6, y, 2.6): A.torno((x-l*.10, q, 0), ((.34, 0), (.34, .30), (.25, .36), (.22, 4.6), (.32, 4.85), (.38, 5.0)), PEDRA)
        for i, q in enumerate(np.arange(-.3, y-1, 2.6)): e, c, cl = ELEM[(i*2+(l > 0)) % 6]; o = chapa(f'est{l}{i}', estandarte(e, c, cl), (x-l*.34, q, 3.5), 1.05, 2.6, (-l, 0, 0), pregas=.03)
    for i, k in enumerate((-1.5, -.5, .5, 1.5)): e, c, cl = ELEM[(1, 0, 3, 4)[i]]; chapa(f'estf{i}', estandarte(e, c, cl), (k*bay, y-.52, 5.0), .86, 2.1, pregas=.03)
    PA = A.fim(); T = Bloco('teto', 1., .014, 4)
    for q in np.arange(-3, y, 2.6): T.cx((0, q, 6.3), (2*LADO, .26, .34), MAD); [T.cx((l*(LADO-.8), q, 5.75), (.2, .2, 1.6), MAD, q=.02) for l in (-1, 1)]
    T.cx((0, 3, 6.62), (.3, 18, .3), MAD); T.face([(-LADO, -6, ALTO), (-LADO, y, ALTO), (LADO, y, ALTO), (LADO, -6, ALTO)], '#8a5638'); T.fim()
    chapa('regra', quadro_regra(), (0, y-.20, 2.42), 3.3, 1.67); M = Bloco('mesas', 1., .012, 6); LO = Bloco('louca_longe', 0, .008, 8); poe = plateia(g); k = 0
    for l in (-1, 1): # duas fileiras compridas que correm para o fundo
        for q in (3.2, 6.6): 
            x = l*2.35; B_ = Bloco(f'mesa_l{l}{q}', 1., .012, 6); n0 = len(M.v)
            for i in range(4): M.cx((x-.33+i*.22, q, TAMPO-.03), (.212, 2.9, .06), MADC)
            [M.cx((x, q+s_*1.1, .32), (.62, .13, .62), MAD) for s_ in (-1, 1)]; [M.cx((x+s_*.72, q, .43), (.32, 2.8, .06), MADC).cx((x+s_*.72, q-1.1, .2), (.24, .1, .4), MAD).cx((x+s_*.72, q+1.1, .2), (.24, .1, .4), MAD) for s_ in (-1, 1)]
            for j in (-.95, 0., .95):
                for s_ in (-1, 1):
                    if g.random() < .12: continue
                    poe(k % 4, x+s_*.66, q+j+g.uniform(-.1, .1), -s_*90+g.uniform(-14, 14)); k += 1 if g.random() < .7 else 2
                    LO.cx((x+s_*.20, q+j, TAMPO+.012), (.26, .36, .022), ELEM[int(g.integers(6))][1]); LO.torno((x+s_*.18, q+j, TAMPO+.02), ((.07, 0), (.10, .015)), '#fff6e4'); LO.torno((x+s_*.10, q+j+.2, TAMPO), ((.03, 0), (.036, .11)), '#ffb84a')
    M.fim(); LO.fim(); K = Bloco('cadeiras', 1., .010, 2); [cadeira(K, x, LUGAR_Y+.06) for x in (-.54, 0, .54)]; K.fim(); mesa_principal()
    for q in (1.8, 5.2, 8.6): # lustres de aro com globos acesos
        F_ = Bloco('lustre%.0f' % q, 0, .010); F_.torno((0, q, 4.55), ((.62, 0), (.66, .04), (.62, .08), (.56, .08), (.56, 0)), '#8a5a2a', 30); F_.cx((0, q, 5.4), (.03, .03, 1.6), '#5a3a2a'); F_.fim()
        for a in np.linspace(0, 2*math.pi, 6, endpoint=False): bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=8, radius=.10, location=(.60*math.cos(a), q+.60*math.sin(a), 4.74)); bpy.context.object.data.materials.append(bpy.data.materials.get('globo') or tinta('globo', '#fff0b8'))
    # sol da tarde: entra por cima da câmera, pela esquerda, recortado por um caixilho que ninguém vê
    l_ = bpy.data.lights.new('astro', 'SUN'); l_.energy = 4.6; l_.color = srgb('#ffdca0')[:3]; l_.angle = .02; o = bpy.data.objects.new('astro', l_); D = V((.60, .44, -.66)); o.rotation_euler = D.to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o)
    for q in bpy.data.objects:
        if q.name.startswith(('parede', 'teto', 'vidro', 'est', 'lustre')): q.visible_shadow = False
    vs, fs = [], []; u = D.cross(V((0, 0, 1))).normalized(); v = u.cross(D).normalized(); c0 = V((0, 2, 0))-D*9
    def tapa(a0, a1, b0, b1): b = len(vs); vs.extend(tuple(c0+u*a+v*z) for a, z in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))); fs.append((b, b+1, b+2, b+3))
    for a in np.arange(-14, 14, 2.5): tapa(a, a+.62, -12, 12); tapa(a+1.50, a+1.58, -12, 12)
    [tapa(-14, 14, b, b+.09) for b in np.arange(-12, 12, 1.3)]; go = malha('caixilho', vs, fs, tinta('gobo', '#000000'), liso=False); go.data.materials[0].use_nodes = True; go.visible_camera = False
    s = No('gobo2'); go.data.materials[0] = s.fim(s.n('ShaderNodeBsdfDiffuse', {0: (0, 0, 0, 1)}).outputs[0]); go.data.materials[0]['amb'] = 1
    fl.nevoa('#ffe2b8', 7., 52.); MT.ambiente_chapado(.58, '#cfa8b4'); MT.traco_sem_sombra(); return dict(vivo=None)
if __name__ == '__main__': # python refeitorio.py saida.png largura amostras [de x y z  para x y z  lente]
    aq, W, am = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); c = [float(x) for x in sys.argv[4:]] or [0, -3.4, 1.55, 0, 2, 1.45, 26]; limpar(); cam = MT.camera(W); t = time.time(); monta(cam); print('monta', round(time.time()-t, 1), flush=True); MT.mira(cam, V(c[:3]), V(c[3:6]), c[6]); sc = bpy.context.scene; sc.cycles.samples = am; sc.render.filepath = aq; t = time.time(); bpy.ops.render.render(write_still=True); print('OK', round(time.time()-t, 1))
