"""SALÃO DO TESTE: a parede de pedra com uma placa por elemento, colunas, tapete e luz alta. monta(cam). Placa(x, e) = a placa acesa, no passe da gente. A placa riscada, sem nome, fica em RISCO."""
from refeitorio import *
YP, PASSO, ZP = 2.2, 1.36, 1.42   # face da parede, distância entre placas, altura da fileira que se toca
NOMES = ['planta', 'fogo', 'gelo', 'som', 'areia', 'gravidade', 'sombra', 'cola', 'ferrugem', 'cheiro', 'sal', 'magnetismo']
COR_E = dict(fogo=('#e8502a', '#ffd060'), areia=('#d9a03a', '#fff0c0'), planta=('#4a9a4a', '#e0f8a0'), gelo=('#3a96d8', '#e8fbff'), sombra=('#5a3f9a', '#e0c8ff'), som=('#d8508a', '#ffe0f0'), gravidade=('#7a4ae0', '#e8d8ff'), cola=('#d8d0b8', '#ffffff'), ferrugem=('#a85a34', '#ffc890'), cheiro=('#7aa84a', '#eaffb0'), sal=('#a8b8c8', '#ffffff'), magnetismo=('#c83a4a', '#ffd8d8'))
RISCO = (0., 3.98)
def sinal(d, e, x, y, r, c):
    if e in ('fogo', 'areia', 'planta', 'gelo', 'sombra', 'som'): return icone(d, e, x, y, r, c)
    w = int(r*.2)
    if e == 'gravidade': d.ellipse((x-r*.42, y-r*.42, x+r*.42, y+r*.42), fill=c); d.arc((x-r*1.1, y-r*.45, x+r*1.1, y+r*.45), 0, 360, fill=c, width=w); [d.ellipse((x+r*a-w*.8, y+r*b-w*.8, x+r*a+w*.8, y+r*b+w*.8), fill=c) for a, b in ((-.7, -.8), (.75, .8))]
    elif e == 'cola': d.polygon([(x-r*.18, y-r), (x+r*.18, y-r), (x+r*.30, y-r*.45), (x+r*.58, y-r*.25), (x+r*.58, y+r), (x-r*.58, y+r), (x-r*.58, y-r*.25), (x-r*.30, y-r*.45)], fill=c)
    elif e == 'ferrugem': [d.polygon([(x+r*math.cos(a+q)*k, y+r*math.sin(a+q)*k) for q, k in ((-.22, .62), (-.15, 1), (.15, 1), (.22, .62))], fill=c) for a in np.arange(8)*math.pi/4]; d.arc((x-r*.72, y-r*.72, x+r*.72, y+r*.72), 0, 360, fill=c, width=int(r*.36))
    elif e == 'cheiro': [d.line([(x+r*(q+.18*math.sin(t*6)), y+r*(1-2*t)) for t in np.linspace(0, 1, 24)], fill=c, width=w, joint='curve') for q in (-.55, 0, .55)]
    elif e == 'sal': [d.polygon([(x+r*a, y+r*(b-.42)), (x+r*(a+.38), y+r*(b-.1)), (x+r*a, y+r*(b+.3)), (x+r*(a-.38), y+r*(b-.1))], fill=c) for a, b in ((0, -.5), (-.5, .45), (.5, .45))]
    else: d.arc((x-r*.75, y-r*.9, x+r*.75, y+r*.6), 180, 360, fill=c, width=int(r*.42)); [d.rectangle((x+s_*r*.54-r*.21, y-r*.16, x+s_*r*.54+r*.21, y+r*.9), fill=c) for s_ in (-1, 1)]
def desenho_placa(e, acesa):
    W, H = 700, 840; im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); a, b = COR_E.get(e, ('#8fe6f4', '#ffffff')); fd, ln, ic = (a, b, b) if acesa else ('#8f7f86', '#5f525e', '#6c5e6a')
    d.rounded_rectangle((12, 12, W-12, H-12), 80, fill='#5a4c58' if not acesa else E.mul(a, .55)); d.rounded_rectangle((44, 44, W-44, H-44), 60, fill=fd, outline=ln, width=16)
    if e == 'risco': [d.line(q, fill=b if acesa else '#4a3f4a', width=26) for q in ((130, 180, 560, 640), (150, 620, 590, 190), (110, 400, 600, 450), (240, 110, 420, 730))]; return im
    sinal(d, e, W/2, 345, 190, ic); d.text((W/2, 690), e.upper(), font=RC(118 if len(e) < 8 else 84), fill=ic, anchor='mm'); return im
def lugar(i): return ((i-3.5)*PASSO, YP-.10, ZP)
def placa(nome, e, acesa, c, w=.98, h=1.18): return chapa(nome, desenho_placa(e, acesa), c, w, h, brilho=1.0 if acesa else .0)
class Placa:
    """a versão acesa, que aparece no passe da gente: acende(0..1)"""
    def __init__(s, e, c=None, w=.98): c = c or lugar(NOMES.index(e)); s.c = V(c); s.o = placa('acesa_'+e, e, True, (c[0], c[1]-.012, c[2]), w, w*1.2)
    def acende(s, k): s.o.hide_render = k < .5
def monta(cam, patio=False, roda=None):
    g = np.random.default_rng(8); fl.NBAIXA[:] = [1., .95, .9]; P = Bloco('piso', 0, 0., 7); n = .62
    for i in range(-14, 14):
        for j in range(-16, 4): P.cx(((i+.5)*n, (j+.5)*n, -.03), (n-.014, n-.014, .06), ('#a8968e', '#8a7a80')[(i+j) % 2], q=.01, var=.08)
    P.face([(-10, -11, -.05), (10, -11, -.05), (10, 3, -.05), (-10, 3, -.05)], '#4a3a48'); P.cx((0, -3.2, .006), (2.3, 9.8, .02), '#a83a3a').cx((0, -3.2, .010), (1.9, 9.8, .02), '#c85048'); P.fim(); A = Bloco('muro', 0, .014, 9); z = 0
    while z < 9.2: # pedras grandes, com junta desencontrada
        h = g.uniform(.44, .62); x = -9.2-g.uniform(0, .6)
        while x < 9.2: w = g.uniform(.7, 1.4); A.cx((x+w/2, YP+.3+g.uniform(-.03, .03), z+h/2), (w-.02, .6, h-.02), ('#9a8894', '#87768a', '#a8969a', '#7c6c80')[int(g.integers(4))], q=.03); x += w
        z += h
    for x in (-7.2, 7.2, -5.85, 5.85): A.torno((x*1.0, YP-.42, 0), ((.40, 0), (.40, .34), (.29, .42), (.26, 6.6), (.36, 6.9), (.44, 7.05), (.44, 7.3)), '#b8a49a')
    A.cx((0, YP-.30, 7.55), (15.6, .9, .5), '#b8a49a'); A.cx((0, YP-.02, .22), (13, .5, .44), '#6d5e70'); A.cx((0, YP-.10, ZP-.82), (11.4, .24, .12), '#c8b4a4')
    for i, e in enumerate(NOMES[:8]): placa('pl'+e, e, False, lugar(i))
    for j, z in enumerate((ZP+1.28, ZP+2.56, ZP+3.84)): # as de cima: outros elementos, em volta da riscada
        for i in range(8):
            if j == 1 and i in (3, 4): continue
            placa(f'pc{j}{i}', NOMES[(i*5+j*3+9) % 12], False, (lugar(i)[0], YP-.10, z))
    placa('risco', 'risco', False, (RISCO[0], YP-.12, RISCO[1]), 1.02, 1.22); [A.cx((l*.60, YP-.10, RISCO[1]), (.10, .24, 1.36), '#c8a45a') for l in (-1, 1)]; [A.cx((0, YP-.10, RISCO[1]+l*.67), (1.32, .24, .10), '#c8a45a') for l in (-1, 1)]; A.fim()
    for l in (-1, 1): # vitrais altos de lado e braseiros
        x = l*8.8; B = Bloco('lat%d' % l, 0, .014, 3); B.face([(x, -11, 0), (x, 3, 0), (x, 3, 9.2), (x, -11, 9.2)][::l], '#8a7888'); [B.torno((x-l*.3, q, 0), ((.40, 0), (.40, .34), (.29, .42), (.26, 6.6), (.44, 7.05), (.44, 9.2)), '#a8949a') for q in (-8, -4.4, -.8)]; B.fim(); [chapa(f'vit{l}{q}', janela_luz(), (x-l*.05, q, 4.4), 1.7, 4.2, (-l, 0, 0), brilho=1.2) for q in (-6.2, -2.6, 1.)]; e, c, cl = ELEM[(0, 3)[l > 0]]; chapa(f'est{l}', estandarte(e, c, cl), (l*6.5, YP-.45, 4.9), 1.0, 2.5, pregas=.03)
    l_ = bpy.data.lights.new('astro', 'SUN'); l_.energy = 3.9; l_.color = srgb('#ffe6b8')[:3]; l_.angle = .02; o = bpy.data.objects.new('astro', l_); D = V((.62, .62, -.62)); o.rotation_euler = D.to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o)
    for q in bpy.data.objects:
        if q.name.startswith(('lat', 'vit', 'est')): q.visible_shadow = False
    vs, fs = [], []; u = D.cross(V((0, 0, 1))).normalized(); v = u.cross(D).normalized(); c0 = V((0, 1, 2.4))-D*9 # fachos: a luz entra pelos vitrais e deixa a parede meio na sombra
    for a in np.arange(-15, 15, 3.4): b = len(vs); vs.extend(tuple(c0+u*(a+x)+v*z) for x, z in ((0, -12), (1.35, -12), (1.35, 12), (0, 12))); fs.append((b, b+1, b+2, b+3))
    s = No('gobo3'); go = malha('caixilho', vs, fs, s.fim(s.n('ShaderNodeBsdfDiffuse', {0: (0, 0, 0, 1)}).outputs[0]), liso=False); go.visible_camera = False; go.data.materials[0]['amb'] = 1
    fl.nevoa('#c8b4d8', 7., 46.); MT.ambiente_chapado(.62, '#a89cd0'); MT.traco_sem_sombra(); return dict(vivo=None)
if __name__ == '__main__':
    aq, W, am = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); c = [float(x) for x in sys.argv[4:]] or [0, -6.5, 2.2, 0, 2, 2.9, 24]; limpar(); cam = MT.camera(W); monta(cam); [Placa(e) for e in ('fogo', 'gravidade')]; MT.mira(cam, V(c[:3]), V(c[3:6]), c[6]); sc = bpy.context.scene; sc.cycles.samples = am; sc.render.filepath = aq; bpy.ops.render.render(write_still=True); print('OK')
