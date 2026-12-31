"""PÁTIO TRABALHADO: o mesmo pátio de patio.py (mesmas medidas, a câmera dá a volta), vestido em camadas:
fundo (torres distantes, morros), telhado (telha a telha, mansardas), fachada (tijolo, hera, jardineira, estandarte, vitral), galeria acesa (porta, armário, mural, lanterna),
um jardim por elemento nos quatro cantos, bandeirinhas de lado a lado e chão vivo (mato na junta, folha caída, objeto de aluno). O miolo (raio 7) fica livre para a luta.
python patio_rico.py saida.png largura amostras hora  de x y z  para x y z  lente"""
import patio as PT; from patio import *; from parede import sinal; import ruina as RU
PT.TINTA.update(parede='#f0d2a0', fundo='#7a4c48', arco='#d8b48c', torre='#efcf9c', telha='#2f7f8c', telha1='#4a9ca4', telha2='#236672', cornija='#b98a6a', pedra='#a89a9c')
def tom(h, f): return '#'+''.join('%02x' % max(0, min(255, int(int(h[i:i+2], 16)*f))) for i in (1, 3, 5))
FLOR = ('#f04a5a', '#ffb03a', '#ff7ac0', '#fff2d0', '#8a6af0')
VERDE = ('#2f6a3a', '#4a8a3c', '#74ac42', '#a8cc58')
def folha(F, p, n, t, g, pal=VERDE, k=None):
    n = V(n).normalized(); u = n.cross(V((g.normal(), g.normal(), g.normal()))).normalized(); w = n.cross(u); p = V(p); c = pal[k if k is not None else int(g.integers(len(pal)))]; F.face([p-u*t, p+w*t*.55, p+u*t*1.1, p-w*t*.55], c)
def moita(F, c, r, g, n=70, flor=0, esc=.13):
    c = V(c)
    for _ in range(n):
        a, b = g.uniform(0, 6.28), math.acos(g.uniform(-.1, 1)); d = V((math.sin(b)*math.cos(a), math.sin(b)*math.sin(a), math.cos(b))); q = c+V((d.x*r[0], d.y*r[1], d.z*r[2]))*g.uniform(.75, 1.05); folha(F, q, d, esc*g.uniform(.7, 1.3), g, VERDE, min(3, max(0, int(d.z*2.2+g.uniform(0, 1.6)))))
    for _ in range(flor):
        a, b = g.uniform(0, 6.28), math.acos(g.uniform(.1, 1)); d = V((math.sin(b)*math.cos(a), math.sin(b)*math.sin(a), math.cos(b))); q = c+V((d.x*r[0], d.y*r[1], d.z*r[2]))*1.10; k = int(g.integers(5)); [folha(F, q+V((g.normal(0, .03), g.normal(0, .03), g.normal(0, .02))), d+V((g.normal(0, .3), g.normal(0, .3), 0)), esc*.55, g, FLOR, k) for _ in range(3)]
def vitral():
    im = Image.new('RGBA', (900, 900)); d = ImageDraw.Draw(im); d.ellipse((4, 4, 896, 896), fill='#4a3040')
    for i in range(12): a = i*30; d.pieslice((50, 50, 850, 850), a+1.5, a+28.5, fill=ARCO[i % len(ARCO)]); d.pieslice((190, 190, 710, 710), a+3, a+27, fill=('#fff0b8', '#bfe8ff')[i % 2])
    d.ellipse((310, 310, 590, 590), fill='#4a3040'); d.polygon([(450, 335), (560, 530), (340, 530)], fill='#f4fbff'); return im
def mural():
    g = np.random.default_rng(8); im = Image.new('RGBA', (1100, 760), '#6a4028'); d = ImageDraw.Draw(im); d.rectangle((34, 34, 1066, 726), fill='#c8935a')
    for i in range(11): x, y, w, h = 70+(i % 4)*250+g.uniform(-14, 14), 66+(i//4)*215+g.uniform(-12, 12), g.uniform(150, 205), g.uniform(150, 190); d.rectangle((x, y, x+w, y+h), fill=('#fff6dc', '#ffe08a', '#a8dcf0', '#ffb8a8')[i % 4]); sinal(d, ('fogo', 'som', 'planta', 'gelo', 'gravidade', 'sombra', 'cola', 'areia', 'sal', 'cheiro', 'ferrugem')[i], x+w/2, y+h*.40, h*.22, '#5a3040'); [d.line((x+18, y+h*(.74+.1*k), x+w-(18+30*k), y+h*(.74+.1*k)), fill='#8a6a5a', width=7) for k in range(2)]; d.ellipse((x+w/2-9, y-3, x+w/2+9, y+15), fill='#d83a3a')
    return im
def vestido(giro, torre, sem, hora):
    """tudo o que veste um lado do prédio"""
    R_ = Matrix.Rotation(giro*G, 4, 'Z'); R3 = R_.to_3x3(); g = np.random.default_rng(sem+40); P = lambda x, y, z: tuple(R_@V((x, MEIO+y, z))); N = R3@V((0, -1, 0)); bay = 3.3; L_ = MEIO+1.5
    B, T, F, M = Bloco('veste%d' % sem, 0, .014, sem), Bloco('telhas%d' % sem, 0, .010, sem), Bloco('hera%d' % sem, 0, 0., sem), Bloco('miudo%d' % sem, 0, .008, sem); cx = lambda K, x, y, z, a, b, h, cor, var=.07: K.cx(P(x, y, z), (a, b, h), cor, giro*G, .012, var)
    livre = lambda x: not torre or abs(x) > 3.4
    # tijolo aparente em ilhas, onde o reboco caiu
    for _ in range(26):
        x0, z0 = g.uniform(-L_+1, L_-1), g.uniform(4.9, 11.); W_, H_ = g.uniform(.5, 1.3), g.uniform(.3, .9)
        for r in range(int(H_/.17)+1):
            for c in range(int(W_/.42)+1):
                x, z = x0+c*.42+.21*(r % 2), z0+r*.17; d = abs(((x/bay) % 1)-.5)*bay
                if g.random() < .82 and livre(x) and z < 11.1 and (d > 1.0 or 7.75 < z < 8.2): cx(B, x, -.02, z, .39, .07, .145, ('#c98260', '#b56c50', '#d8986e')[int(g.integers(3))])
    if torre: # tijolo, cantaria, pináculos, rosácea e sacada na torre
        for _ in range(16):
            x0, z0 = g.uniform(-2.1, 1.3), g.uniform(5.4, 18.)
            for r in range(int(g.integers(2, 6))):
                for c in range(int(g.integers(1, 4))): x = x0+c*.42+.21*(r % 2); abs(x) < 2.3 and not (8.9 < z0+r*.17 < 17.4 and abs(x) < 1.75) and cx(B, x, -1.23, z0+r*.17, .39, .07, .145, ('#c98260', '#b56c50', '#d8986e')[int(g.integers(3))])
        for l in (-1, 1):
            for k in range(23): cx(B, l*2.62, -1.50, .45+k*.82, (.86, .62)[k % 2], .20, .40, '#c4b4b0')
            cx(B, l*2.9, -1.5, 19.9, .8, .8, 1.5, '#c4b4b0'); [T.face([P(l*2.9+a*.46, -1.5+b*.46, 20.65), P(l*2.9+c*.46, -1.5+d*.46, 20.65), P(l*2.9, -1.5, 22.9)], cor) for (a, b, c, d), cor in zip(((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)), ('#4a9ca4', '#236672')*2)]; T.torno(P(l*2.9, -1.5, 22.85), ((.05, 0), (.13, .12), (.13, .22), (.03, .5)), '#f0c04a', 8)
        for z in (8.7, 13.6, 17.6): cx(B, 0, -1.36, z, 5.7, .34, .22, '#c4b4b0'); [cx(B, x, -1.42, z-.20, .20, .30, .22, '#a89a9c') for x in np.linspace(-2.5, 2.5, 12)]
        q = [(1.95*math.cos(t), 15.6+1.95*math.sin(t)) for t in np.linspace(0, 2*math.pi, 25)]; [cx(B, x, -1.36, z, .42, .28, .42, ('#c4b4b0', '#d8b46a')[i % 2]) for i, (x, z) in enumerate(q[:-1])]
        chapa('vitral', vitral(), P(0, -1.30, 6.75), 2.2, 2.2, N, .95); [cx(B, 1.28*math.cos(t), -1.38, 6.75+1.28*math.sin(t), .30, .26, .30, '#c4b4b0') for t in np.linspace(0, 2*math.pi, 21)]
        cx(B, 0, -1.9, 5.05, 4.4, 1.2, .20, '#c4b4b0'); [B.torno(P(x, -2.4, 5.15), ((.07, 0), (.05, .08), (.10, .28), (.05, .46), (.08, .56)), '#d8c8c0', 8) for x in np.linspace(-2.05, 2.05, 13)]; cx(B, 0, -2.4, 5.76, 4.4, .20, .13, '#c4b4b0'); [moita(F, P(x, -2.5, 5.85), (.5, .5, .30), g, 60, 12, .11) for x in (-1.7, -.6, .6, 1.7)]
        for k in range(4): cx(M, -.95+k*.63, -1.34, 1.55, .60, .10, 3.1, '#7a4428'); [cx(M, 0, -1.40, z, 2.5, .05, .12, '#3a2a3a') for z in (.7, 2.3)]; [M.torno(P(l*.18, -1.46, 1.5), ((.07, 0), (.07, .05)), '#f0c04a', 8) for l in (-1, 1)]
    for i in range(-5, 5):
        x = (i+.5)*bay
        if not livre(x): continue
        # galeria: porta, armários ou mural no fundo, com lanterna acesa no arco
        t = (i+sem*2) % 3
        if t == 0: cx(M, x, 2.45, 1.45, 1.5, .16, 2.9, '#4a7a70'); cx(M, x, 2.40, 3.0, 1.8, .26, .22, '#c4b4b0'); [cx(M, x+l*.36, 2.34, z, .52, .06, .95, '#386058') for l in (-1, 1) for z in (.75, 2.05)]; M.torno(P(x+.12, 2.28, 1.35), ((.05, 0), (.05, .06)), '#f0c04a', 8)
        elif t == 1:
            for k in range(5): c = ('#d8583a', '#e0a83a', '#4a9a5a', '#4a90c8', '#8a5ab8')[k]; cx(M, x-1.08+k*.54, 2.35, 1.05, .50, .40, 2.0, c); [cx(M, x-1.08+k*.54, 2.13, z, .30, .03, .04, '#3a2a3a') for z in (1.7, 1.8, 1.9)]
        else: chapa('mural%d_%d' % (sem, i), mural(), P(x, 2.52, 1.95), 2.3, 1.55, N, .30); cx(M, x, 2.1, .46, 2.0, .45, .09, MADC); [cx(M, x+l*.8, 2.1, .22, .12, .42, .44, '#8a6a5a') for l in (-1, 1)]
        cx(M, x, .25, 3.92, .05, .05, .62, '#3a2a3a'); M.torno(P(x, .25, 3.28), ((.05, 0), (.17, .05), (.20, .30), (.05, .42)), '#3a2a3a', 8); bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=.155, location=P(x, .25, 3.46)); bpy.context.object.scale = (1.35, 1.35, .9); bpy.context.object.data.materials.append(bpy.data.materials.get('lanterna_g') or tinta('lanterna_g', '#ffd27a'))
        # jardineiras e venezianas
        for z0, h in ((5.3, 1.7), (8.5, 1.6)):
            if g.random() < .66: cx(B, x, -.36, z0-.10, 1.5, .36, .30, '#a8603c'); moita(F, P(x, -.40, z0+.05), (.82 if giro % 180 == 0 else .30, .30 if giro % 180 == 0 else .82, .32), g, 64, 16, .11); [folha(F, P(x+g.uniform(-.75, .75), -.58, z0-g.uniform(.05, .65)), N, .10, g) for _ in range(26)]
            if g.random() < .60:
                c = ('#3f8a86', '#c8584a')[int(z0 > 7)]
                for l in (-1, 1): cx(B, x+l*1.13, -.10, z0+h/2, .52, .09, h, c); [cx(B, x+l*1.13, -.16, z0+.16+k*.21, .42, .05, .06, tom(c, .72)) for k in range(int(h/.21))]
    # estandartes de elemento nas pilastras do primeiro andar
    for k, i in enumerate((-4, -2, 2, 4)):
        e = ELEM[(k+sem) % 6]; x = i*bay; cx(M, x, -.42, 8.05, 1.25, .08, .08, '#f0c04a'); [M.torno(P(x+l*.66, -.42, 7.98), ((.03, 0), (.09, .07), (.03, .14)), '#f0c04a', 8) for l in (-1, 1)]; chapa('est%d_%d' % (sem, k), estandarte(*e), P(x, -.42, 6.55), 1.05, 2.9, N, 0., .05)
    # telhado telha a telha, com beiral, musgo e mansardas
    for r in range(9):
        q = r/9; y, z = -.6+4.8*q, 11.56+3.9*q; w = L_-2*q
        for x in np.arange(-w, w, .62): livre(x) and T.cx(P(x+.31*(r % 2), y+.24, z+.12), (.56, .62, .075), ('#2f7f8c', '#4a9ca4', '#236672', '#3a8c94', '#5f9a78')[min(4, int(g.integers(9))//2)], giro*G, .03, .10)
    for x in (-13.2, -6.6, 6.6, 13.2):
        cx(B, x, .9, 13.0, 1.7, 1.9, 1.7, '#f0d2a0'); J = tinta('jan_m', '#ffdf90') if not bpy.data.materials.get('jan_m') else bpy.data.materials['jan_m']; malha('jm', [P(x+a*.45, -.07, 12.55+b*1.05) for a, b in ((-1, 0), (1, 0), (1, .75), (0, 1.1), (-1, .75))], [(0, 1, 2, 3, 4)], J, liso=False); [cx(B, x+l*.55, -.10, 12.98, .13, .10, 1.0, '#c4b4b0') for l in (-1, 1)]; cx(B, x, -.10, 12.45, 1.3, .2, .10, '#c4b4b0'); cx(B, x, -.10, 13.0, .05, .05, .95, '#7a4a30')
        for l in (-1, 1): T.face([P(x, -.30, 14.95), P(x, 2.6, 14.95), P(x+l*1.15, 2.6, 13.7), P(x+l*1.15, -.30, 13.7)][::l], ('#4a9ca4', '#236672')[l > 0])
        T.face([P(x-1.0, -.06, 13.8), P(x+1.0, -.06, 13.8), P(x, -.06, 14.85)], '#f0d2a0')
    # hera: sobe das pilastras e pende da cornija
    for _ in range(15):
        x = int(g.integers(-5, 6))*bay+g.normal(0, .15)
        if not livre(x): continue
        alt = g.uniform(3., 10.5); z = 0.; X = x; w = g.uniform(.22, .5)
        while z < alt:
            k = (1-z/alt)**.5; y = -.44 if z < 4. else -.10; [folha(F, P(X+g.normal(0, w*(.35+k)), y-g.uniform(0, .13), z+g.uniform(0, .2)), N+R3@V((g.normal(0, .5), 0, .45)), .125*g.uniform(.7, 1.3), g) for _ in range(int(5+11*k))]; z += .16; X += g.normal(0, .045)
    for _ in range(30):
        x, z = g.uniform(-L_+1, L_-1), (4.35, 11.3)[int(g.random() < .45)]; c = g.uniform(.4, 1.9); livre(x) and [folha(F, P(x+g.normal(0, .16)*(1-u*.6), -.42-(z > 9)*.12, z-u*c), N+R3@V((g.normal(0, .5), 0, .3)), .115*(1-.3*u), g) for u in g.uniform(0, 1, int(34*c))]
    # canteiro ao pé da parede
    for i in range(-5, 6):
        x = i*bay; livre(x) and (cx(B, x, -.95, .16, 1.5, .62, .32, '#a89a9c'), moita(F, P(x, -.95, .32), (.72 if giro % 180 == 0 else .30, .30 if giro % 180 == 0 else .72, .52), g, 90, 16))
    [K.fim() for K in (B, T, F, M)]
def jardins(g, hora):
    """um canto por elemento: fogo, gelo, gravidade e areia, com pedestal e símbolo"""
    B, F, K = Bloco('jardim', 0, .014, 8), Bloco('jardim_f', 0, 0., 8), Bloco('cristal', 0, .012, 8); Z = V((0, 0, 0)); cor = np.array((*srgb('#b0a4a8')[:3], 1))
    C = dict(fogo=(-8.6, 8.4), gelo=(8.6, 8.4), gravidade=(8.6, -8.4), areia=(-8.6, -8.4))
    for e, (x, y) in C.items():
        [B.cx((x+1.9*math.cos(a), y+1.9*math.sin(a), .17), (.62, .34, .36), ('#a89a9c', '#c4b4b0', '#948890')[i % 3], a+math.pi/2, .03) for i, a in enumerate(np.linspace(0, 2*math.pi, 19)[:-1])]
        B.torno((x, y, 0), ((1.75, 0), (1.75, .16)), dict(fogo='#4a3038', gelo='#cfeaf6', gravidade='#6a5aa0', areia='#ecc878')[e], 30)
    x, y = C['fogo']; ch = RU.braseiro(V((x, y, .1)), g, cor, 1); [K.cx((x+1.2*math.cos(a), y+1.2*math.sin(a), .3), (.34, .30, .34), ('#3a2430', '#c8402a', '#5a3038')[i % 3], a, .08) for i, a in enumerate(np.linspace(0, 6, 11))]
    x, y = C['gelo']
    for i in range(17):
        a, r = g.uniform(0, 6.28), g.uniform(0, 1.35)**1.; h = (3.4-1.7*r)*g.uniform(.7, 1.1); w = .16+.10*h/3; c = V((x+r*math.cos(a), y+r*math.sin(a), .1)); t = V((math.cos(a)*.28*r, math.sin(a)*.28*r, 1)); q = [c+V((math.cos(b)*w, math.sin(b)*w, 0)) for b in np.linspace(0, 6.283, 7)[:-1]]
        for j in range(6): u, v = q[j], q[(j+1) % 6]; U, V_ = u+t*h*.78, v+t*h*.78; k = ('#e8faff', '#a8def4', '#6fbce4', '#5aa4d8', '#8ccff0', '#c8f0fc')[j]; K.face([u, v, V_, U], k); K.face([U, V_, c+t*h], k)
    x, y = C['gravidade']
    for i, (dx, dy, z, s_) in enumerate(((0, 0, 3.1, 1.15), (-1.3, .5, 1.7, .5), (1.2, .7, 2.2, .42), (.7, -1.2, 1.35, .36), (-.8, -1., 4.7, .40), (1.3, -.2, 4.4, .30))): # ilhas de pedra que flutuam
        c = V((x+dx, y+dy, z)); n = 9; an = [[c+V((math.cos(b)*r*s_*g.uniform(.85, 1.15), math.sin(b)*r*s_*g.uniform(.85, 1.15), h*s_)) for b in np.linspace(0, 6.283, n+1)[:-1]] for r, h in ((1., 0), (.86, -.45), (.5, -.95), (.12, -1.5))]
        for l in range(3): [K.face([an[l+1][j], an[l+1][(j+1) % n], an[l][(j+1) % n], an[l][j]], ('#9a8cb8', '#7a6c9c', '#b4a6cc', '#645688')[int(g.integers(4))]) for j in range(n)]
        K.face(an[0], '#6fa044'); moita(F, c, (s_*.98, s_*.98, .20*s_+.08), g, int(70*s_)+20, int(12*s_), .13); [folha(F, c+V((math.cos(a)*s_*1.02, math.sin(a)*s_*1.02, -g.uniform(0, .8)*s_)), (math.cos(a), math.sin(a), 0), .09, g) for a in g.uniform(0, 6.28, int(50*s_))]
        if i == 0: B.torno(tuple(c), ((.17, 0), (.11, .5), (.09, 1.3)), '#7a4a3a', 8); [moita(F, c+V((g.normal(0, .5), g.normal(0, .5), 1.7+g.uniform(-.2, .6))), (.55, .55, .45), g, 90, 14, .14) for _ in range(6)]
    x, y = C['areia']; [K.torno((x+a, y+b, .12), ((r, 0), (r*.7, r*.35), (r*.25, r*.62), (.02, r*.7)), c, 16) for a, b, r, c in ((0, 0, 1.2, '#f2d48a'), (.9, .5, .6, '#e6c070'), (-.8, .6, .55, '#ecca7c'))]
    K.torno((x, y, .9), ((.62, 0), (.62, .10), (.50, .14), (.08, .92), (.50, 1.70), (.62, 1.74), (.62, 1.84)), '#f6e2a8', 14); K.torno((x, y, .82), ((.80, 0), (.80, .14)), '#b98a3a', 14); K.torno((x, y, 2.72), ((.80, 0), (.80, .14)), '#b98a3a', 14); [K.cx((x+.68*math.cos(a), y+.68*math.sin(a), 1.80), (.09, .09, 1.9), '#8a5a2a', a) for a in (.4, 2.5, 4.6)]
    [k.fim() for k in (B, F, K)]; ch.em(0, bpy.context.scene.camera.location); L = ((*C['fogo'], 2.2, '#ff8a3a', 420), (*C['gelo'], 2.0, '#7ad0ff', 200), (*C['gravidade'], 1.9, '#a07aff', 200))
    for a, b, z, c, e in L: MT.luz_ponto('jardim', V((a, b, z)), c, e*(1. if hora != 'noite' else 1.3), .3)
    return [ch]
def poco(g, p=(0, 0, 0)):
    """o poço da diretora: boca de pedra, tampa de tábua presa por quatro correntes, círculo de sal e lama que escorre pela fresta"""
    B, K = Bloco('poco', 0, .014, 6), Bloco('sal', 0, 0., 6); o = V(p)
    for r in range(4): # fiadas de pedra desencontradas
        for i in range(18): a = (i+.5*(r % 2))/18*2*math.pi; B.cx(o+V((1.22*math.cos(a), 1.22*math.sin(a), .13+r*.235)), (.37, .41, .22), ('#a89a9c', '#c4b4b0', '#8c8090', '#b4a4a8')[int(g.integers(4))], a+math.pi/2, .025, .10)
    for i in range(20): a = i/20*2*math.pi; B.cx(o+V((1.22*math.cos(a), 1.22*math.sin(a), 1.02)), (.41, .54, .13), ('#d8c8c0', '#c4b4b0')[i % 2], a+math.pi/2, .02)
    for i in range(9): x = -1.0+i*.25; w = 2*math.sqrt(max(.05, 1.12**2-x*x)); B.cx(o+V((x, 0, 1.13)), (.235, w, .09), ('#8a5434', '#7a4628', '#96603c')[i % 3], 0, .012, .10)
    [B.cx(o+V((0, y, 1.20)), (2.1, .16, .06), '#4a4050') for y in (-.5, .5)]; B.torno(tuple(o+V((0, 0, 1.19))), ((.26, 0), (.26, .07), (.20, .10)), '#6a5c70', 16)
    for q in range(4): # correntes esticadas até os pinos do chão
        a = math.pi/4+q*math.pi/2; A, C = o+V((.2*math.cos(a), .2*math.sin(a), 1.27)), o+V((2.55*math.cos(a), 2.55*math.sin(a), .10)); M = o+V((1.42*math.cos(a), 1.42*math.sin(a), 1.17)); pts = [A.lerp(M, t) for t in np.linspace(0, 1, 9)]+[M.lerp(C, t) for t in np.linspace(.09, 1, 11)]; B.torno(tuple(C-V((0, 0, .1))), ((.20, 0), (.20, .08), (.09, .12), (.09, .26), (.14, .30)), '#4a4050', 10)
        for i, c in enumerate(pts): # elo = anel de caixinhas
            t = (pts[min(i+1, 19)]-pts[max(i-1, 0)]).normalized(); u = V((-math.sin(a), math.cos(a), 0)); w = t.cross(u); e = u if i % 2 else w; L = 10; an = [c+t*.105*math.cos(b)+e*.060*math.sin(b) for b in np.linspace(0, 6.283, L+1)[:-1]]; f = e.cross(t)
            for j in range(L): x, y = an[j], an[(j+1) % L]; n = ((x+y)/2-c).normalized()*.020; k = f*.020; [B.face([x+m1, y+m1, y+m2, x+m2], cor) for m1, m2, cor in ((n+k, n-k, '#9a90a8'), (n+k, -n+k, '#7c728c'), (-n-k, n-k, '#5a5068'))]
    for i in range(1500): a, r = g.uniform(0, 6.283), 2.05+g.normal(0, .075); t = .022*g.uniform(.6, 1.6); c = o+V((r*math.cos(a), r*math.sin(a), .014)); b = g.uniform(0, 6.28); K.face([c+V((math.cos(b+q)*t, math.sin(b+q)*t, 0)) for q in (0, 2.1, 4.2)], ('#ffffff', '#e8f4ff', '#cfe4f4')[i % 3])
    N_ = 120; K.v += [tuple(o+V((r*math.cos(a), r*math.sin(a), .010))) for a in np.linspace(0, 2*math.pi, N_, endpoint=False) for r in (1.97+.05*math.sin(a*9), 2.14+.05*math.sin(a*7+1))]; b = len(K.v)-2*N_; K.c += [rgb('#f4faff')]*(2*N_); K.f += [(b+2*i, b+2*i+1, b+2*((i+1) % N_)+1, b+2*((i+1) % N_)) for i in range(N_)]
    for a, h, w in ((-1.9, .80, .13), (-1.25, .52, .09), (-.75, .95, .11), (2.2, .7, .12), (3.6, .6, .1)): # lama escorrendo
        d, u = V((math.cos(a), math.sin(a), 0)), V((-math.sin(a), math.cos(a), 0)); q = [(1.47, 1.10, 1.), (1.48, 1.0, .85), (1.46, 1.05-h*.5, .55), (1.46, 1.05-h*.85, .75), (1.45, 1.05-h, .35)]; [K.face([o+d*r0+u*w*k0+V((0, 0, z0)), o+d*r0-u*w*k0+V((0, 0, z0)), o+d*r1-u*w*k1+V((0, 0, z1)), o+d*r1+u*w*k1+V((0, 0, z1))], '#6a3a20') for (r0, z0, k0), (r1, z1, k1) in zip(q, q[1:])]
    im = Image.new('RGBA', (900, 420)); d_ = ImageDraw.Draw(im); d_.rounded_rectangle((10, 10, 890, 410), 30, fill='#7a4628', outline='#3a1f2a', width=16); d_.text((450, 150), 'NÃO', font=RC(170), fill='#ffe8b8', anchor='mm'); d_.text((450, 300), 'ABRA', font=RC(150), fill='#ff8a5a', anchor='mm'); chapa('aviso', im, tuple(o+V((-.02, -1.50, .62))), .98, .46, (0, -1, 0), .85)
    [k.fim() for k in (B, K)]
def fundo(g, hora):
    """torres, pontes e morros atrás do telhado, comidos pela névoa"""
    B = Bloco('longe', 0, .05, 9)
    for i in range(18):
        a = i/18*2*math.pi+g.uniform(-.09, .09); r = g.uniform(34, 58); h = g.uniform(17, 33); w = g.uniform(1.8, 3.4); c = (r*math.sin(a), r*math.cos(a), 0)
        if abs(math.sin(a)) < .16 and math.cos(a) > 0: continue
        B.torno(c, ((w, 0), (w, h*.62), (w*1.2, h*.64), (w*1.2, h*.68), (w*.92, h*.69), (w*.92, h), (w*1.25, h+.4), (.05, h+w*3.6)), ('#e8c89c', '#d8b494', '#e4c0a8')[i % 3], 12); b = V(c); d = -V((b.x, b.y, 0)).normalized(); u = V((-d.y, d.x, 0))
        for z in np.arange(h*.36, h*.98, 2.6): q = b+d*w*1.02+V((0, 0, z)); malha('jl', [tuple(q+u*x+V((0, 0, y))) for x, y in ((-.3, 0), (.3, 0), (.3, .9), (0, 1.25), (-.3, .9))], [(0, 1, 2, 3, 4)], bpy.data.materials['jan_m'], liso=False)
        B.torno((c[0], c[1], h+w*3.5), ((.10, 0), (.10, 1.5)), '#f0c04a', 6)
    B.fim(); v = ((60, '#6f9a6a', 11, 1), (80, '#7fa8a0', 17, 4), (110, '#9ab4c8', 27, 7))
    for r, c, h, s_ in v: a = np.linspace(0, 2*math.pi, 121); z = [h*(.55+.25*math.sin(3*t+s_)+.14*math.sin(7*t+s_*2)+.06*math.sin(17*t)) for t in a]; malha('morro', [(r*math.sin(t), r*math.cos(t), k) for t, q in zip(a, z) for k in (-2, q)], [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(120)], MT.liso('morro%d' % r, c), liso=False)
def varais(g):
    """bandeirinhas de elemento de lado a lado, com barriga"""
    B = Bloco('varal', 0, 0., 4); cor = [e[1] for e in ELEM]+['#e0a83a']
    for a, b in (((-15.6, 16.2, 11.), (3.0, 15.0, 9.2)), ((15.6, 16.2, 11.), (-3.0, 15.0, 9.2)), ((-16.4, 4., 10.6), (-3, 15.2, 13.2)), ((16.4, 4., 10.6), (3, 15.2, 13.2)), ((-16.4, -6, 10.6), (16.4, -10, 10.6)), ((-16.4, -13, 10.6), (16.4, -4, 10.6))):
        a, b = V(a), V(b); n = int((b-a).length/.62); q = [a.lerp(b, t)-V((0, 0, 6.4*t*(1-t)*(b-a).length/28)) for t in np.linspace(0, 1, n+1)]
        for i, (p, r) in enumerate(zip(q, q[1:])): B.face([p+V((0, 0, .02)), r+V((0, 0, .02)), r-V((0, 0, .02)), p-V((0, 0, .02))], '#5a3a40'); m = p.lerp(r, .5); u = (r-p)*.42; w = V((g.normal(0, .10), g.normal(0, .10), 0)); B.face([m-u, m+u, m+w-V((0, 0, .62))], cor[i % 7])
    B.fim()
def chao_vivo(g):
    F, B = Bloco('mato', 0, 0., 5), Bloco('coisas', 0, .008, 5); n = 1.05
    for _ in range(620): # tufos só nas juntas das lajes, mais densos perto das paredes
        x, y = g.uniform(-16, 16, 2); r = max(abs(x), abs(y))
        if math.hypot(x, y) < 4.3 or g.random() > (r/16)**1.5+.10: continue
        if g.random() < .5: x = round(x/n)*n
        else: y = round(y/n)*n
        for _ in range(int(g.integers(4, 10))): a = g.uniform(0, 6.28); h = g.uniform(.07, .24); p = V((x+g.normal(0, .06), y+g.normal(0, .06), 0)); d = V((math.cos(a), math.sin(a), 0)); F.face([p-d*.016, p+d*.016, p+V((g.normal(0, .06), g.normal(0, .06), h))], VERDE[int(g.integers(1, 4))])
        if g.random() < .16: folha(F, (x, y, .16), (0, 0, 1), .045, g, FLOR)
    for _ in range(900): x, y = g.uniform(-16, 16, 2); (math.hypot(x, y) > 3.6 or g.random() < .10) and folha(F, (x, y, .012+g.uniform(0, .03)), (g.normal(0, .25), g.normal(0, .25), 1), g.uniform(.05, .11), g, ('#e8a83a', '#d8743a', '#9ab84a', '#c8503a'))
    def livros(x, y, k):
        for i in range(k): B.cx((x+g.normal(0, .02), y+g.normal(0, .02), .035+i*.07), (.34, .25, .06), ('#c8403a', '#3a7ab0', '#e0a83a', '#4a9a5a', '#8a5ab8')[int(g.integers(5))], g.uniform(-.4, .4))
    [livros(*p) for p in ((-9.0, 6.1, 4), (9.4, 6.3, 6), (-5.0, 12.3, 3), (5.9, 11.9, 5), (-8.9, -4.6, 4))]; livros(-4.1, 13.6, 7)
    def mochila(x, y, c, a): B.cx((x, y, .27), (.40, .26, .52), c, a, .05); B.cx((x-math.sin(a)*-.15, y-math.cos(a)*.15, .20), (.30, .10, .26), tom(c, .75), a, .03); B.cx((x, y, .55), (.12, .05, .08), '#3a2a3a', a)
    mochila(-8.6, 4.6, '#d8583a', .5); mochila(8.7, 4.5, '#3f8ac0', -.4); mochila(-6.2, 12.0, '#4a9a5a', .1); mochila(3.9, 13.4, '#e0a83a', .3)
    for x, y, k in ((-14.6, 13.2, 3), (13.9, 13.5, 2), (14.6, -12.9, 3)): [(B.cx((x+(i % 2)*.85, y+(i//2)*.1, .38+(i//2)*.76), (.78, .74, .74), '#a8703a', g.uniform(-.2, .2), .02), B.cx((x+(i % 2)*.85, y-.385+(i//2)*.1, .38+(i//2)*.76), (.70, .03, .10), '#7a4a28')) for i in range(k)]
    for x, y in ((-7.0, 14.6), (7.2, 14.6), (-14.7, 6.5), (14.7, 7.4), (-14.7, -7.), (14.7, -6.4)): B.torno((x, y, 0), ((.30, 0), (.46, .42), (.52, .50), (.44, .50)), '#c86a44', 16); moita(F, (x, y, .62), (.55, .55, .62), g, 130, 20, .13)
    F.fim(); B.fim()
def monta(cam, patio=False, roda=None, hora='tarde', rachado=0., extra=None, poco_=True):
    g = np.random.default_rng(12); PT.HORAS['tarde'].update(alto='#3c80d6', meio='#f0b0b4', baixo='#ffe2a6', amb='#a8a0d8', famb=.50, forca=4.9, sol='#ffd89c', nevoa='#f4cfae'); V_ = []
    def mais(): [vestido(q, i == 0, i+1, hora) for i, q in enumerate((0, 90, 180, 270))]; V_.extend(jardins(g, hora)); fundo(g, hora); varais(g); chao_vivo(g); poco_ and poco(g); extra and extra()
    r = PT.monta(cam, hora=hora, rachado=rachado, extra=mais); fl.nevoa(PT.HORAS[hora]['nevoa'], 22., 130.); return dict(vivo=lambda f: [c.em(f, cam.location) for c in V_])
if __name__ == '__main__':
    aq, W, am, h = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; c = [float(x) for x in sys.argv[5:]] or [0, -10, 1.6, 0, 4, 5.5, 24]; limpar(); cam = MT.camera(W); t = time.time(); MT.mira(cam, V(c[:3]), V(c[3:6]), c[6]); bpy.context.view_layer.update(); r = monta(cam, hora=h); r['vivo'](5); print('monta', round(time.time()-t, 1), flush=True); sc = bpy.context.scene; sc.cycles.samples = am; sc.cycles.use_denoising = am >= 16; sc.cycles.denoiser = 'OPENIMAGEDENOISE'; sc.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; sc.cycles.denoising_prefilter = 'ACCURATE'; sc.render.filepath = aq; t = time.time(); bpy.ops.render.render(write_still=True); print('OK', round(time.time()-t, 1))
