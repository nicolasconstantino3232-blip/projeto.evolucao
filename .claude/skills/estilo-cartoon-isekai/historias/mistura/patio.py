"""PÁTIO DO COLÉGIO PRISMA, fechado pelos quatro lados para a câmera dar a volta: monta(cam, hora='tarde'|'noite'|'manha', rachado=0..1).
Onda(): onda de vidro facetada que cresce com .poe(k, treme) e se enrola da esquerda para a direita; o que ela engole fica dentro."""
from refeitorio import *; import refeitorio as RF
MEIO, RAIO = 17., 17.   # metade do lado do pátio
HORAS = dict(tarde=dict(alto='#4a86c8', meio='#f6c88a', baixo='#ffe6b0', nuvem='#fff0d0', nsomb='#e09a7a', sol='#ffd092', forca=4.4, dir=(.62, .50, -.60), amb='#c79ab8', famb=.60, nevoa='#ffd6a4', jan='#ffe9a8', janf=.9),
    manha=dict(alto='#3f8fd8', meio='#a8d8f4', baixo='#e4f6ff', nuvem='#ffffff', nsomb='#a8c4e4', sol='#fff0cc', forca=4.2, dir=(.55, .55, -.66), amb='#a8b4dc', famb=.62, nevoa='#cfe6fa', jan='#d8f0ff', janf=.8),
    noite=dict(alto='#141a4a', meio='#3a3f8a', baixo='#7a64b0', nuvem='#5a5aa8', nsomb='#2c2f6e', sol='#a8c0ff', forca=1.9, dir=(-.50, .55, -.70), amb='#5a62b8', famb=.55, nevoa='#4a4a94', jan='#ffcf6a', janf=1.5))
def panorama(c, W=8192, H=2048):
    """céu em volta toda: degradê em faixas de pincel, nuvens gordas de dois tons; e = altura em graus de -50 a 50"""
    k = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float); e = np.linspace(1, -1, H)[:, None, None]*50.; u = np.clip(e/42., 0, 1); u = np.round(u*14)/14*.55+u*.45; im = np.where(u < .42, k(c['baixo'])+(k(c['meio'])-k(c['baixo']))*(u/.42), k(c['meio'])+(k(c['alto'])-k(c['meio']))*((u-.42)/.58)); im = Image.fromarray(np.broadcast_to(im, (H, W, 3)).clip(0, 255).astype('uint8')); d = ImageDraw.Draw(im); g = np.random.default_rng(5)
    if c['forca'] < 2.5: [d.ellipse((x-r, y-r, x+r, y+r), fill='#e8ecff') for x, y, r in zip(g.uniform(0, W, 420), g.uniform(0, H*.42, 420), g.uniform(.8, 3.2, 420))]
    for i in range(22):
        x0, y0, L = i/22*W+g.uniform(-60, 60), g.uniform(.12, .36)*H, g.uniform(70, 150); B = [(x0+q*L, y0-abs(g.normal(0, 9))*(1-q*q)*2, (13+20*(1-q*q))*g.uniform(.7, 1.15)) for q in g.uniform(-1, 1, 15)]
        for cor, dx, dy, q in ((c['nsomb'], 4, 11, 1.0), (c['nuvem'], 0, 0, .96)): [d.ellipse((x+o+dx-r*1.5*q, y+dy-r*q, x+o+dx+r*1.5*q, y+dy+r*q*.72), fill=cor) for x, y, r in B for o in (-W, 0, W)]
    return im
def ceu_mundo(c):
    w = bpy.context.scene.world; t = w.node_tree; t.nodes.clear(); n = lambda q, **a: (lambda o: ([setattr(o, i, v) for i, v in a.items()], o)[1])(t.nodes.new(q)); L = t.links.new; s = n('ShaderNodeSeparateXYZ'); L(n('ShaderNodeTexCoord').outputs['Generated'], s.inputs[0])
    def m(op, a, b=None):
        o = n('ShaderNodeMath', operation=op)
        for i, v in enumerate((a, b)): v is not None and (L(v, o.inputs[i]) if hasattr(v, 'links') else setattr(o.inputs[i], 'default_value', v))
        return o.outputs[0]
    x = n('ShaderNodeCombineXYZ'); L(m('ADD', m('DIVIDE', m('ARCTAN2', s.outputs[0], s.outputs[1]), 2*math.pi), .5), x.inputs[0]); L(m('ADD', m('DIVIDE', m('ARCSINE', s.outputs[2]), math.radians(100.)), .5), x.inputs[1]); im = n('ShaderNodeTexImage', image=pil_img('ceu_patio', panorama(c)), extension='EXTEND', interpolation='Cubic'); L(x.outputs[0], im.inputs[0]); b = n('ShaderNodeBackground'); L(im.outputs[0], b.inputs[0]); L(b.outputs[0], n('ShaderNodeOutputWorld').inputs[0])
TINTA = dict(parede='#e8c08c', fundo='#9a6a54', arco='#e0b684', torre='#e4ba86', telha='#b0503c', telha1='#c8644a', telha2='#94402f', cornija='#c98f64', pedra=PEDRA)
def lado(A, T, J, giro, torre=False, sem=1):
    """um lado do colégio: arcada no térreo, dois andares de janelas em arco, telhado inclinado e frontão"""
    R_ = Matrix.Rotation(giro*G, 4, 'Z'); g = np.random.default_rng(sem); P = lambda x, y, z: tuple(R_@V((x, MEIO+y, z)))
    cx = lambda B, x, y, z, a, b, h, cor: B.cx(P(x, y, z), (a, b, h), cor, giro*G); L_ = MEIO+1.5; bay = 3.3; n = 5
    f = lambda B, q, cor: B.face([P(*v) for v in q], cor)
    f(A, [(-L_, 2.6, 0), (L_, 2.6, 0), (L_, 2.6, 4.2), (-L_, 2.6, 4.2)], TINTA['fundo']); f(A, [(-L_, 0, 4.2), (L_, 0, 4.2), (L_, 0, 11.4), (-L_, 0, 11.4)], TINTA['parede'])   # fundo da galeria e parede de cima
    for i in range(-n, n+1):
        x = i*bay; cx(A, x, -.05, 2.0, .62, .62, 4.0, TINTA['pedra']); cx(A, x, -.08, .22, .84, .84, .44, '#9a7458'); cx(A, x, -.08, 3.62, .84, .84, .22, '#d8b088')
        if i < n: # arco entre as colunas
            r = bay/2-.31; a = [(x+bay/2+r*math.cos(t), 2.75+r*.95*math.sin(t)) for t in np.linspace(math.pi, 0, 13)]; [f(A, [(x0, -.02, z0), (x1, -.02, z1), (x1, -.02, 4.4), (x0, -.02, 4.4)], TINTA['arco']) for (x0, z0), (x1, z1) in zip(a, a[1:])]; [f(A, [(x0, -.02, z0), (x0, .5, z0), (x1, .5, z1), (x1, -.02, z1)], '#b98662') for (x0, z0), (x1, z1) in zip(a, a[1:])]
            for z0, h in ((5.3, 1.7), (8.5, 1.6)): # janelas
                c = x+bay/2; w = .62; q = [(c+w*math.cos(t), -.06, z0+h+w*math.sin(t)) for t in np.linspace(0, math.pi, 11)]; f(J if g.random() < .72 else T, [(c-w, -.06, z0), (c+w, -.06, z0)]+q, '#ffffff' if True else '#fff'); cx(A, c, -.12, z0-.08, 1.62, .34, .16, '#f4dcae'); [cx(A, c+l*(w+.07), -.10, z0+h/2, .14, .20, h, '#f4dcae') for l in (-1, 1)]; cx(A, c, -.09, z0+h*.55, .06, .06, h*1.1+.5, '#7a4a30'); cx(A, c, -.09, z0+h*.62, 2*w, .06, .06, '#7a4a30')
                k = [(c+(w+.13)*math.cos(t), z0+h+(w+.13)*math.sin(t)) for t in np.linspace(0, math.pi, 9)]; [cx(A, (a0+b0)/2, -.10, (a1+b1)/2, .27, .18, .14, '#f4dcae') for (a0, a1), (b0, b1) in zip(k, k[1:])]
    for z, h, y in ((4.45, .30, -.14), (7.95, .18, -.10), (11.4, .42, -.22)): cx(A, 0, y, z, 2*L_, .5, h, TINTA['cornija'])
    f(T, [(-L_, -.6, 11.5), (L_, -.6, 11.5), (L_-2, 4.2, 15.4), (-L_+2, 4.2, 15.4)], TINTA['telha']); [cx(T, x, .9+q*1.1, 12.75+q*.92, .9, .10, .08, (TINTA['telha1'], TINTA['telha2'])[int(g.integers(2))]) for q in range(3) for x in g.uniform(-L_+2.5, L_-2.5, 16)]
    for x in (-9.9, 9.9): cx(A, x, 1.6, 15., .9, .9, 3.4, '#a8705a'); cx(A, x, 1.6, 16.8, 1.15, 1.15, .3, TINTA['cornija'])
    if torre: # torre do relógio com o brasão
        cx(A, 0, .3, 9.5, 5.4, 3.0, 19., TINTA['torre']); [cx(A, l*2.7, -1.2, 9.5, .5, .5, 19., TINTA['pedra']) for l in (-1, 1)]; cx(A, 0, .3, 19.1, 6.2, 3.8, .5, TINTA['cornija']); q = [(-3.2, -1.7), (3.2, -1.7), (3.2, 2.3), (-3.2, 2.3)]; [f(T, [(*q[i], 19.3), (*q[(i+1) % 4], 19.3), (0, .3, 26.)], (TINTA['telha'], TINTA['telha2'])[i % 2]) for i in range(4)]; R2 = R_.to_3x3(); nn = tuple(R2@V((0, -1, 0)))
        chapa('relogio', relogio(), P(0, -1.26, 15.6), 3.1, 3.1, nn); chapa('brasao', brasao(), P(0, -1.26, 11.2), 2.7, 3.3, nn); q = [(1.3*math.cos(t), -1.28, 3.4+1.3*math.sin(t)) for t in np.linspace(0, math.pi, 13)]; f(A, [(-1.3, -1.28, 0), (1.3, -1.28, 0)]+q, '#6a3a26'); [cx(A, l*1.42, -1.36, 1.7, .26, .3, 3.4, '#f4dcae') for l in (-1, 1)]; [cx(A, 0, -1.8-i*.45, .30-i*.12, 4.2+i*.5, .9, .24, '#c9a078') for i in range(3)]
def relogio():
    im = Image.new('RGBA', (800, 800)); d = ImageDraw.Draw(im); d.ellipse((10, 10, 790, 790), fill='#8a4f34'); d.ellipse((50, 50, 750, 750), fill='#fff0c8', outline='#e6a92e', width=22); [d.line((400+math.cos(a)*285, 400+math.sin(a)*285, 400+math.cos(a)*325, 400+math.sin(a)*325), fill='#3a1f2a', width=18) for a in np.linspace(0, 2*math.pi, 13)]; d.line((400, 400, 400, 170), fill='#3a1f2a', width=20); d.line((400, 400, 540, 480), fill='#3a1f2a', width=28); d.ellipse((370, 370, 430, 430), fill='#c03028'); return im
def brasao(): im = Image.new('RGBA', (900, 1100)); logo(ImageDraw.Draw(im), 450, 450, 360, nome='PRISMA'); return im
def rosacea():
    """mosaico no meio do piso: o prisma e o leque de cores"""
    im = Image.new('RGBA', (1600, 1600)); d = ImageDraw.Draw(im); d.ellipse((10, 10, 1590, 1590), fill='#a8704e'); d.ellipse((60, 60, 1540, 1540), fill='#f0d8a8')
    for i in range(24): d.pieslice((110, 110, 1490, 1490), i*15, i*15+15, fill=(*ARCO, '#e6d2a0')[i//2 % 6] if i % 2 else '#e6cc98')
    d.ellipse((330, 330, 1270, 1270), fill='#f0d8a8', outline='#8a5a3a', width=18); logo(d, 800, 800, 330); return im
def arvore(F, T, x, y, g, s=1.):
    T.torno((x, y, 0), ((1.15*s, 0), (1.15*s, .42), (1.0*s, .42), (1.0*s, .30)), '#c9a078', 20); T.torno((x, y, .3), ((.26*s, 0), (.17*s, .8*s), (.15*s, 2.4*s)), '#7a4a30', 10); P = [(x+g.normal(0, .75)*s, y+g.normal(0, .75)*s, (3.3+g.uniform(-.7, 1.2))*s, g.uniform(.62, 1.05)*s) for _ in range(11)]
    for px, py, pz, r in P:
        for _ in range(95): a, b = g.uniform(0, 6.28), math.acos(g.uniform(-.6, 1)); d = V((math.sin(b)*math.cos(a), math.sin(b)*math.sin(a), math.cos(b))); q = V((px, py, pz))+d*r*g.uniform(.72, 1.05); u = d.cross(V((g.normal(), g.normal(), g.normal()))).normalized(); w = d.cross(u); t = .19*s*g.uniform(.7, 1.3); F.face([q-u*t, q+w*t*.55, q+u*t, q-w*t*.55], ('#4f7a34', '#6f9a3c', '#96b84a', '#c0c860')[min(3, max(0, int(d.z*1.7+1.2+g.normal(0, .5))))])
def monta(cam, patio=False, roda=None, hora='tarde', rachado=0., extra=None):
    c = HORAS[hora]; g = np.random.default_rng(3); fl.NBAIXA[:] = [1., .95, .9]; A, T, J = Bloco('fachada', 0, .030, 9), Bloco('telhado', 0, .030, 4), Bloco('janelas', 0, 0, 2)
    for i, q in enumerate((0, 90, 180, 270)): lado(A, T, J, q, i == 0, i+1)
    A.fim(); T.fim(); o = J.fim(); s = No('vidraca'); o.data.materials[0] = s.fim(fl.com_nevoa(s, s.n('ShaderNodeEmission', {0: srgb(c['jan']), 1: c['janf']}).outputs[0]))
    P = Bloco('piso', 0, 0., 7); n = 1.05   # lajes em volta do mosaico, com trinca onde a fera saiu
    for i in range(-17, 17):
        for j in range(-17, 17):
            x, y = (i+.5)*n, (j+.5)*n; r = math.hypot(x, y)
            if r > 3.3: d = math.hypot(x, y-5.2); k = rachado*max(0, 1-d/3.4); P.cx((x+g.normal(0, .10)*k, y+g.normal(0, .10)*k, -.06+g.uniform(-.25, .32)*k), (n-.03, n-.03, .12), ('#d8b890', '#c9a47c', '#e0c49a', '#bf9874')[int(g.integers(4))], g.normal(0, .35)*k, .015, .06)
    P.face([(-20, -20, -.20), (20, -20, -.20), (20, 20, -.20), (-20, 20, -.20)], '#5a3a34'); [P.cx((a*18.3, 0, -.05) if q else (0, a*18.3, -.05), (3.2, 39, .10) if q else (39, 3.2, .10), '#b08468') for a in (-1, 1) for q in (0, 1)]; P.fim(); m = chapa('mosaico', rosacea(), (0, 0, .006), 7.1, 7.1, (0, 0, 1)); m.data.vertices.foreach_set('co', np.array([(u-3.55, v-3.55, .006) for i in range(25) for u, v in ((i/24*7.1, 0), (i/24*7.1, 7.1))], np.float32).ravel()); m.data.update()
    F, B = Bloco('copas', 0, .010, 5), Bloco('canteiros', 0, .014, 6); [arvore(F, B, x, y, g, s_) for x, y, s_ in ((-10.5, 10.5, 1.25), (10.5, 10.5, 1.2), (-10.8, -10.2, 1.2), (10.6, -10.6, 1.3), (-12.2, .4, 1.05), (12.2, -.6, 1.05))]; F.fim()
    for x, y, q in ((-9.2, 5.2, 90), (9.2, 5.4, 90), (-9.2, -5.2, 90), (9.2, -5., 90), (-5.4, 12.6, 0), (5.4, 12.6, 0), (-5.4, -12.4, 0), (5.4, -12.4, 0)): # bancos e postes
        a = q*G; B.cx((x, y, .46), (2.0, .52, .08), MADC, a); [B.cx((x+math.cos(a)*l*.8, y+math.sin(a)*l*.8, .21), (.12, .44, .42), '#8a6a5a', a) for l in (-1, 1)]; X, Y = x+math.cos(a)*1.7, y+math.sin(a)*1.7; B.torno((X, Y, 0), ((.18, 0), (.16, .3), (.06, .4), (.05, 3.1), (.12, 3.2)), '#4a3a44', 10)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=8, radius=.24, location=(X, Y, 3.42)); bpy.context.object.data.materials.append(bpy.data.materials.get('lampiao') or tinta('lampiao', '#fff0b8' if hora == 'noite' else '#f0e4c8'))
        if hora == 'noite': l_ = bpy.data.lights.new('poste', 'POINT'); l_.energy = 260; l_.color = srgb('#ffb85a')[:3]; l_.shadow_soft_size = .2; o = bpy.data.objects.new('poste', l_); o.location = (X, Y, 3.4); bpy.context.scene.collection.objects.link(o)
    B.fim(); extra and extra(); ceu_mundo(c); l_ = bpy.data.lights.new('astro', 'SUN'); l_.energy = c['forca']; l_.color = srgb(c['sol'])[:3]; l_.angle = .02; o = bpy.data.objects.new('astro', l_); o.rotation_euler = V(c['dir']).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o)
    fl.nevoa(c['nevoa'], 14., 90.); MT.ambiente_chapado(c['famb'], c['amb']); MT.traco_sem_sombra(); return dict(vivo=None)
# ---------- a onda de vidro ----------
PERFIL = [(-5.6, 0), (-5.3, 1.6), (-4.7, 3.3), (-3.5, 5.0), (-1.7, 6.2), (.4, 6.6), (2.2, 6.1), (3.3, 5.0), (3.4, 3.9), (2.7, 3.2), (1.9, 3.3)]   # por fora, do pé até a ponta enrolada
class Onda:
    """casca facetada entre o perfil de fora e o de dentro, com garras na crista; origem no chão, no meio da onda"""
    NY = 9
    def __init__(s, pos=(0, 5., 0), giro=0., esc=1., nome='onda'):
        s.raiz = bpy.data.objects.new(nome, None); bpy.context.scene.collection.objects.link(s.raiz); s.raiz.location = pos; s.raiz.rotation_euler = (0, 0, giro*G); s.raiz.scale = (esc,)*3; s.fora = [V(p) for p in spline([V((x, 0, z)) for x, z in PERFIL], 30)]; s.g = np.random.default_rng(6); nu = len(s.fora); s.nu = nu; N = s.NY
        s.ru = s.g.normal(0, 1, (N, nu, 3)); fs, co = [], []; k = lambda j, i, l: (l*N+j)*nu+i; pal = [srgb(h)[:3] for h in ('#6fd0e4', '#9fe6f0', '#4fb4d8', '#c8f6fa', '#7fc4ec')]
        for l in (0, 1):
            for j in range(N-1):
                for i in range(nu-1): q = [k(j, i, l), k(j+1, i, l), k(j+1, i+1, l), k(j, i+1, l)]; q = q if l == 0 else q[::-1]; fs += [tuple(q[:3]), (q[0], q[2], q[3])]
        for j in (0, N-1): fs += [(k(j, i, 0), k(j, i+1, 0), k(j, i+1, 1), k(j, i, 1)) for i in range(nu-1)]
        s.fs = fs; s.cor = [pal[int(s.g.integers(5))] for _ in fs]; q = No('vidro_onda'); at = q.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; lw = q.n('ShaderNodeLayerWeight', {0: .5}).outputs[1]; brilho = q.rampa(lw, [(0., (.36, .36, .36)), (.45, (.50, .50, .50)), (.72, (.72, .72, .72)), (.86, (.95, .95, .95))], 'CONSTANT'); c = q.mistura(q.rampa(lw, [(0., (0, 0, 0)), (.80, (.55, .55, .55)), (.90, (1, 1, 1))], 'CONSTANT'), at, (.92, 1., 1., 1)); visto = q.n('ShaderNodeMixShader', {0: brilho, 1: q.n('ShaderNodeBsdfTransparent', {0: (.80, .95, 1., 1)}).outputs[0], 2: q.n('ShaderNodeEmission', {0: c}).outputs[0]}).outputs[0]; m = q.fim(q.n('ShaderNodeMixShader', {0: q.n('ShaderNodeLightPath').outputs['Is Shadow Ray'], 1: visto, 2: q.n('ShaderNodeBsdfTransparent', {0: (.42, .86, 1., 1)}).outputs[0]}).outputs[0])   # a sombra do vidro no chão é azul, não preta
        nv = len(fs)*3+2*(nu-1); s.idx = [i for f in fs for i in f]; vs = [(0, 0, 0)]*len(s.idx); f2, b = [], 0
        for f in fs: f2.append(tuple(range(b, b+len(f)))); b += len(f)
        s.o = malha(nome+'_v', vs, f2, m, liso=False, cor=[(*c, 1) for f, c in zip(fs, s.cor) for _ in f], pai=s.raiz); s.poe(1.)
    def pontos(s, k, t=0.):
        nu, N = s.nu, s.NY; P = np.zeros((2, N, nu, 3))
        for j in range(N):
            v = j/(N-1)*2-1; at = max(.02, min(1., k*(1.25-.25*abs(v)))); h = 1-.30*v*v
            for i in range(nu):
                x = i/(nu-1)*at*(nu-1); a = int(min(x, nu-2)); p = s.fora[a].lerp(s.fora[a+1], x-a); u = i/(nu-1); d = s.fora[min(a+1, nu-1)]-s.fora[max(a-1, 0)]; n = V((d.z, 0, -d.x)).normalized(); e = (2.5*(1-u)**1.1+.12)*(.4+.6*at); garra = (.45 if j % 2 else -.15)*max(0, u-.8)*5*at; r = s.ru[j, i]*.10*(1-.5*u)
                for l in (0, 1): q = p*h+n*e*l+d.normalized()*garra*.8; P[l, j, i] = (q.x+r[0]+(.05*math.sin(t*1.3+i) if t else 0), v*2.7*(1-.25*u)+r[1]*1.6, max(0., q.z+r[2] if i else 0.))
        return P.reshape(-1, 3)
    def bloco(s, c, r, semente=4, n=11):
        """casca de vidro facetado em volta do que foi engolido: só o lado de quem olha. c e r no espaço da onda"""
        g = np.random.default_rng(semente); pal = [srgb(h)[:3] for h in ('#6fd0e4', '#9fe6f0', '#4fb4d8', '#c8f6fa', '#7fc4ec')]; P = {}
        for j in range(n+1):
            for i in range(n+1): a, b = -95+190*i/n, -46+134*j/n; a += g.normal(0, 4.5)*(0 < i < n); b += g.normal(0, 3.5)*(0 < j < n); k = 1+g.normal(0, .045); P[i, j] = (c[0]+r[0]*k*math.sin(a*G)*math.cos(b*G)**.7, c[1]-r[1]*k*math.cos(a*G)*math.cos(b*G)**.7, max(0., c[2]+r[2]*k*math.sin(b*G)))
        vs, fs, co = [], [], []
        for j in range(n):
            for i in range(n):
                for t in (((i, j), (i+1, j), (i+1, j+1)), ((i, j), (i+1, j+1), (i, j+1))): b = len(vs); vs += [P[q] for q in t]; fs.append((b, b+1, b+2)); co += [(*pal[int(g.integers(5))], 1)]*3
        m = s.o.data.materials[0].copy(); m.name = 'vidro_bloco'; ra = [n for n in m.node_tree.nodes if n.type == 'VALTORGB'][0]
        for n in m.node_tree.nodes: # mais limpo que o da onda: quem está preso aparece
            if n.type == 'VALTORGB' and n.color_ramp.elements[0].color[0] > .3: [setattr(e, 'color', (k, k, k, 1)) for e, k in zip(n.color_ramp.elements, (.13, .26, .55, .92))]
        s.b = malha('onda_bloco', vs, fs, m, liso=False, cor=co, pai=s.raiz); return s.b
    def poe(s, k, t=0.): P = s.pontos(k, t)[s.idx]; s.o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); s.o.data.update(); s.o.hide_render = k < .02
if __name__ == '__main__': # python patio.py saida.png largura amostras hora rachado onda(0..1) [de x y z  para x y z  lente]
    aq, W, am, h, ra, on = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], float(sys.argv[5]), float(sys.argv[6]); c = [float(x) for x in sys.argv[7:]] or [0, -5, 1.6, 0, 4, 3., 24]; limpar(); cam = MT.camera(W); t = time.time(); monta(cam, hora=h, rachado=ra); on and Onda().poe(on); print('monta', round(time.time()-t, 1), flush=True); MT.mira(cam, V(c[:3]), V(c[3:6]), c[6]); sc = bpy.context.scene; sc.cycles.samples = am; sc.render.filepath = aq; t = time.time(); bpy.ops.render.render(write_still=True); print('OK', round(time.time()-t, 1))
