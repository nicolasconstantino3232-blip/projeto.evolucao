"""OBJETOS DE CENA em desenho: saco de prêmio, chuva de moedas, microfones de repórter, celular, pegadas."""
from pecas_cel import *
def raiz(n): o = bpy.data.objects.new(n, None); bpy.context.scene.collection.objects.link(o); return o
def eixos(z, face): z = V(z).normalized(); y = -V(face); y = (y-z*y.dot(z)).normalized(); return Matrix((y.cross(z), y, z)).transposed().to_4x4()
class Saco:
    """boca para cima; origem no nó"""
    def __init__(s):
        s.raiz = raiz('saco'); pa, co, ou = tinta2('saco_pano', '#b9824a', '#74466a'), tinta2('saco_corda', '#f0d9a0', '#a8809a'), tinta2('saco_ouro', '#ffcf3e', '#d07f24'); tubo_('saco', [(0, 0, -.335), (0, 0, -.32), (0, 0, -.25), (0, 0, -.14), (0, 0, -.05), (0, 0, -.012), (0, 0, .02), (0, 0, .062)], [.04, .108, .152, .142, .078, .036, .040, .072], pa, 18, 26, .0055, s.raiz, .86); tubo_('corda', [(math.cos(a)*.041, math.sin(a)*.036, -.004+.006*math.sin(a*2)) for a in np.linspace(0, 6.283, 20)], [.0095, .0095], co, 8, 20, .004, s.raiz); tubo_('selo', [(0, -.128, -.19), (0, -.140, -.19), (0, -.152, -.19)], [.052, .056, .050], ou, 22, 4, .0045, s.raiz); tubo_('cifra', [(.018, -.158, -.170), (0, -.158, -.162), (-.018, -.158, -.172), (0, -.158, -.190), (.018, -.158, -.208), (0, -.158, -.218), (-.018, -.158, -.210)], [.0055, .0055], tinta2('saco_cifra', '#8a4a1c', '#6a3a2c'), 8, 22, .001, s.raiz); tubo_('cifra_', [(0, -.158, -.148), (0, -.158, -.232)], [.0048, .0048], tinta2('saco_cifra', '#8a4a1c', '#6a3a2c'), 8, 3, .001, s.raiz)
    def poe(s, p, z=(0, 0, 1), face=(0, -1, 0)): s.raiz.matrix_world = Matrix.Translation(V(p))@eixos(z, face)
class Moedas:
    """n moedas caindo do alto e quicando no chão; caminho calculado, gira de verdade"""
    def __init__(s, n, centro, larg, f0=0, dur=20, semente=4, r=.052):
        g = np.random.default_rng(semente); m, m2 = tinta2('moeda', '#ffd23e', '#d98a26'), tinta2('moeda_alto', '#fff0a0', '#ffd23e'); s.n = n; K = 14; an = np.linspace(0, 2*math.pi, K, endpoint=False); s.o = []; s.g = []; c = V(centro)
        for i in range(n):
            vs = [(math.cos(a)*q*r, z, math.sin(a)*q*r) for z, q in ((-.0075, .9), (-.0075, 1), (.0075, 1), (.0075, .9)) for a in an]; fs = [(k*K+j, k*K+(j+1) % K, (k+1)*K+(j+1) % K, (k+1)*K+j) for k in range(3) for j in range(K)]+[tuple(range(K-1, -1, -1)), tuple(range(3*K, 4*K))]; o = malha('moeda', vs, fs, m, liso=False); tracar(o, TR(), .0045); s.o.append(o)
            s.g.append((c.x+g.normal(0, larg[0]), c.y+g.normal(0, larg[1]), c.z+g.uniform(0, .9), f0+g.uniform(0, dur), g.uniform(9, 19)*g.choice([-1, 1]), g.uniform(0, 6.28), g.normal(0, .5), g.normal(0, .35)))
    def poe(s, f):
        for o, (x, y, z0, t0, w, a0, vx, vy) in zip(s.o, s.g):
            t = (f-t0)/30; o.hide_render = t < 0
            if t < 0: continue
            G_ = 9.8; z = z0; v = -1.2; tt = t; bat = 0; px, py = x, y; vh = 1.
            while True: # quica duas vezes e deita
                q = (v+math.sqrt(v*v+2*G_*max(0, z-.05)))/G_
                if tt < q or bat > 2: break
                tt -= q; px += vx*vh*q; py += vy*vh*q; z = .05; v = (G_*q-v)*.38; bat += 1; vh *= .6
            if bat > 2: o.matrix_world = Matrix.Translation((px, py, .012))@Matrix.Rotation(PI/2, 4, 'X')@Matrix.Rotation(a0, 4, 'Y')
            else: h = max(.05, z+v*tt-.5*G_*tt*tt); o.matrix_world = Matrix.Translation((px+vx*vh*tt, py+vy*vh*tt, h))@Matrix.Rotation(a0, 4, 'Z')@Matrix.Rotation(w*t, 4, 'X')
PI = math.pi
class Microfone:
    """espuma na origem, cabo para baixo, com o braço de quem segura. cor = da emissora"""
    def __init__(s, cor, manga, pele='#c98a62', letra=None):
        s.raiz = raiz('mic'); q = cor.strip('#'); tubo_('mic_cabo', [(0, 0, -.02), (0, 0, -.235)], [.017, .014], tinta2('mic_preto', '#34324a', '#1e1a34'), 12, 4, .005, s.raiz); tubo_('mic_espuma', [(0, 0, -.05), (0, 0, -.035), (0, 0, .01), (0, 0, .045), (0, 0, .055)], [.018, .040, .050, .034, .006], tinta2('mic_'+q, cor, '#8a7ab0'), 16, 14, .0055, s.raiz)
        L = .034; vs = [(x*L, y*L, -.098+z*.030) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]; c = malha('mic_cubo', vs, [(0, 1, 3, 2)[::-1], (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6)[::-1], (0, 2, 6, 4)[::-1], (1, 3, 7, 5)], tinta2('mic_cubo_'+q, '#f8f4ec', '#b4a8d0'), liso=False, pai=s.raiz); tracar(c, TR(), .0045); tubo_('mic_faixa', [(-.022, -.0365, -.098), (.022, -.0365, -.098)], [.010, .010], tinta2('mic_f'+q, cor, cor), 8, 3, .001, s.raiz)
        pe = tinta2('mic_pele'+pele[1:], pele, '#8a5a6e'); tubo_('mic_punho', [(0, .004, -.135), (0, .004, -.150), (0, .004, -.190), (0, .004, -.215)], [.020, .040, .043, .026], pe, 14, 10, .0055, s.raiz)
        for k in range(4): z = -.146-k*.0185; tubo_('mic_dedo', [(.034, .012, z), (.024, -.030, z-.001), (-.012, -.042, z-.002), (-.034, -.018, z-.002)], [.0098, .0104, .0100, .0080], pe, 8, 12, .0036, s.raiz)
        tubo_('mic_braco', [(0, .015, -.20), (.01, .03, -.30), (.05, .06, -.75)], [.028, .046, .070], tinta2('mic_m'+manga[1:], manga, '#6a5a9a'), 14, 8, .006, s.raiz)
    def poe(s, p, z=(0, 0, 1), face=(0, -1, 0)): s.raiz.matrix_world = Matrix.Translation(V(p))@eixos(z, face)
class Celular:
    """tela para -y"""
    def __init__(s):
        s.raiz = raiz('celular'); a, b, h = .040, .082, .007; f = lambda a, b, y: [(x*a, y, z*b) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; c = malha('cel_corpo', f(a, b, -h)+f(a, b, h), [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], tinta2('cel_corpo', '#2c2a44', '#191630'), liso=False, pai=s.raiz); tracar(c, TR(), .0042); malha('cel_tela', f(a*.88, b*.90, -h-.001), [(0, 1, 2, 3)], tinta2('cel_tela', '#9fe6ff', '#9fe6ff'), liso=False, pai=s.raiz); malha('cel_lente', f(.010, .010, h+.001), [(3, 2, 1, 0)], tinta2('cel_lente', '#e8f0ff', '#9aa8d0'), liso=False, pai=s.raiz)
    def poe(s, p, z=(0, 0, 1), face=(0, -1, 0)): s.raiz.matrix_world = Matrix.Translation(V(p))@eixos(z, face)
def pegada(nome, x, y, giro, lado, cor='#6a4a2c'):
    """marca de bota no chão: sola e salto separados"""
    P = [[(.045*math.cos(a)*(1+.18*math.sin(a)), -.070+.080*math.sin(a)) for a in np.linspace(0, 6.283, 18, endpoint=False)], [(.036*math.cos(a), .070+.037*math.sin(a)) for a in np.linspace(0, 6.283, 14, endpoint=False)]]; c, s_ = math.cos(giro), math.sin(giro); vs, fs = [], []
    for p in P: b = len(vs); vs += [(x+c*u*lado-s_*v, y+s_*u*lado+c*v, .004) for u, v in p]; f = tuple(range(b, b+len(p))); fs.append(f if lado > 0 else f[::-1])
    return malha(nome, vs, fs, tinta2('pegada', cor, cor), liso=False)
