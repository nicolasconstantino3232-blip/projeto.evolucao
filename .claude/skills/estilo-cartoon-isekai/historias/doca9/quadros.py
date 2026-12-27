"""python quadros.py <pasta> [quadros] [rapido]: STORYBOARD de Doca 9, episódio 1. Cada quadro é uma câmera dentro da mesma cidade 3D.
Saída: NN.exr (cor + profundidade) e pontos.json com os poderes de cada quadro na tela; acaba.py desenha os poderes por cima. Quadros 14 e 15 ficam em fora.py"""
import sys, os, time, json; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'blender'))
from base import *; import doca9 as d9, cenarios as ce, elenco_doca9 as E9, roupas_doca9 as RO, modelo as M, modelo2 as M2; from movimento import MAO as MA, corre; from modelo import pil_img, linha; from PIL import Image, ImageDraw; from bpy_extras.object_utils import world_to_camera_view as wcv
D = sys.argv[1]; Q = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [q for q in range(1, 17) if q not in (14, 15)]+[17]; RAP = 'rapido' in sys.argv; os.makedirs(D, exist_ok=True); t0 = time.time(); PI = math.pi
def escrita(d, x, y, h, cor, w=None, txt='TÉO'):
    """a letra do Téo: a mesma no remendo do teto e na etiqueta"""
    w = w or h*.13; T = dict(T=[[(0, .98), (.62, 1.03)], [(.33, 1.0), (.27, .5), (.31, -.03)]], E=[[(.10, 1.), (.04, .5), (.09, 0)], [(.09, 1.), (.52, 1.05)], [(.05, .52), (.42, .56)], [(.09, .02), (.56, -.05)]], O=[[(.34, 1.02), (.04, .72), (.06, .2), (.36, -.03), (.62, .28), (.60, .76), (.30, 1.04), (.22, .98)]], ac=[[(.22, 1.16), (.44, 1.36)]])
    for c in txt:
        for P in T['E' if c == 'É' else c]+(T['ac'] if c == 'É' else []): linha(d, [(x+a*h*.9, y+h-b*h) for a, b in P], cor, w)
        x += h*.74
# ---------- mundo ----------
limpar(); LARG = 360 if RAP else 720; cam = d9.camera(LARG, 8 if RAP else 28); sc = bpy.context.scene; d9.cidade(True); d9.ar(); r = sc.render; r.threads = int(os.environ.get('NUCLEOS', 4)); fo = r.image_settings; fo.media_type = 'MULTI_LAYER_IMAGE'; fo.file_format = 'OPEN_EXR_MULTILAYER'; fo.color_depth = '16'; fo.exr_codec = 'DWAA'; sc.view_layers[0].use_pass_z = True; sc.cycles.transparent_max_bounces = 16
teo, lia, mag, con = RO.teo_doca(), RO.lia_doca(), RO.magna_doca(), E9.Conferente(); E9.enferruja(teo, .42); E9.enferruja(lia, .36); POVO = [RO.morador(i).alivia() for i in range(4)]; E9.liga_na_luz(); E9.luz_unica(); GR = {}
def grupo(nome):
    """tudo que for criado até o próximo grupo() só aparece nos quadros que pedirem"""
    global ANT; bpy.context.view_layer.update(); GR.setdefault(ATUAL[0], []).extend([o for o in sc.objects if o not in ANT]) if ATUAL[0] else None; ANT = set(sc.objects); ATUAL[0] = nome
ATUAL = [None]; ANT = set(sc.objects); B = d9.Bloco; g = np.random.default_rng(3); MT = d9.MT
# ---------- parede da Casca com o buraco ----------
grupo('parede'); PX, HY, HZ = -2.2, -26., 64.35; b = B()
for y in np.arange(-62, -20.4, 2.3):
    for z in np.arange(0, 82, 2.5):
        if abs(y+1.1-HY) < 2.1 and abs(z+1.2-HZ) < 2.3: continue
        w, h = g.uniform(2.3, 3.0), g.uniform(2.5, 3.2); x = PX-g.uniform(.02, .16); q = g.uniform(.55, 1.1); b.caixa(('chapa', 'zinco', 'lata', 'ferro')[g.integers(4)], (x-.04, y-.1, z-.1), (x, y+w, z+h), (q, q, q), (g.normal(0, .02), 0, 0)); [b.rolo('ferro', (x-.02, y+k, z+h-.25), (x+.03, y+k, z+h-.25), .045, 7, 1.5) for k in (.2, w/2, w-.3)]
for y in np.arange(-60, -20, 6.): b.caixa('ferro', (PX+.0, y-.14, 26), (PX+.34, y+.14, 82), .8); [b.rolo('ferro', (PX+.17, y, z), (PX+.17, y+6, z+6), .07, 6, .8) for z in np.arange(28, 78, 12) if not (y < HY < y+6 and z-1 < HZ < z+8)]
g2 = np.random.default_rng(12); n = 30; an = np.sort((np.arange(n)+g2.uniform(-.36, .36, n))/n*2*PI); ra = .50*(1+.20*np.sin(an*2+.6)*.6+.16*np.sin(an*3+2)*.7+.20*np.where(np.arange(n) % 2, 1, -.5)*g2.uniform(.1, 1.2, n)); RB = [(math.cos(a)*q*.92, math.sin(a)*q*1.08) for a, q in zip(an, ra)]   # borda rasgada
def quadrado(a, L=1.32): c, s = math.cos(a), math.sin(a); k = L/max(abs(c), abs(s)); return c*k, s*k
def anel(b, x, m, cor=1., L=1.32, dobra_=.10): P = [(x, HY+u, HZ+v) for u, v in RB]+[(x, HY+u*1.22, HZ+v*1.22) for u, v in RB]+[(x, HY+u, HZ+v) for u, v in (quadrado(a, L) for a in an)]; P = [(p[0]-dobra_*(1 if i < n else 0), *p[1:]) for i, p in enumerate(P)]; b.poe(m, P, [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for k in (0, 1) for i in range(n)], cor)
anel(b, PX, 'chapa', (1.05, 1., .95)); anel(b, PX-.03, 'ferro', .6); b.caixa('zinco', (PX-.05, HY-1.9, HZ+1.2), (PX+.03, HY+1.9, HZ+2.4), .9); b.caixa('lata', (PX-.05, HY-1.9, HZ-2.4), (PX+.03, HY+1.7, HZ-1.2), .9); [b.caixa('zinco', (PX-.05, HY+u, HZ-1.4), (PX+.025, HY+u+.95, HZ+1.4), .8) for u in (-2.1, 1.2)]; [b.rolo('ferro', (PX, HY+u, HZ+v), (PX+.035, HY+u, HZ+v), .035, 8, 1.8) for u in np.arange(-1.2, 1.3, .4) for v in (-1.22, 1.22)]
b.caixa('zinco', (PX, -30.2, 62.92), (PX+1.95, -21.6, 63.), 1.); [b.rolo('ferro', (PX+1.9, y, 63), (PX+1.9, y, 64.0), .03, 6) for y in np.arange(-30, -21.5, 1.4)]; [b.rolo('ferro', (PX+1.9, -30.1, z), (PX+1.9, -21.7, z), .025, 6) for z in (63.5, 64.)]; [b.rolo('borr', (PX+1.9, y, 64), (PX+1.7, y, 79), .03, 6) for y in (-21.7,)]
b.obj('parede'); MB = ce.aceso('ceu_buraco', '#86ccff', 1.15, .1); ce.malha('luz_buraco', [(PX-.35, HY-1.2, HZ-1.2), (PX-.35, HY+1.2, HZ-1.2), (PX-.35, HY+1.2, HZ+1.2), (PX-.35, HY-1.2, HZ+1.2)], [(0, 1, 2, 3)], MB)
im = Image.new('RGBA', (512, 512), (0, 0, 0, 0)); d = ImageDraw.Draw(im)   # palma queimada
for esc, cor in ((1.16, '#ff7a28'), (1., '#140a0a')):
    c = lambda x, y: (256+(x-256)*esc, 256+(y-256)*esc); d.ellipse((*c(160, 250), *c(350, 440)), fill=cor)
    for x0, y0, x1, y1, w in ((185, 300, 130, 130, 44), (232, 280, 215, 80, 46), (280, 280, 300, 84, 45), (325, 300, 378, 130, 40), (180, 380, 78, 300, 46)): p, q = c(x0, y0), c(x1, y1); d.line((*p, *q), fill=cor, width=int(w*esc)); [d.ellipse((u[0]-w*esc/2, u[1]-w*esc/2, u[0]+w*esc/2, u[1]+w*esc/2), fill=cor) for u in (p, q)]
def decalque(nome, im, P, em=0.):
    s = No(nome); t = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=pil_img(nome, im)); sh = s.n('ShaderNodeBsdfDiffuse', {0: t.outputs[0]}).outputs[0]
    if em: sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeEmission', {0: t.outputs[0], 1: em}).outputs[0]}).outputs[0]
    return ce.malha(nome, P, [(0, 1, 2, 3)], s.fim(s.n('ShaderNodeMixShader', {0: t.outputs[1], 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: sh}).outputs[0]), [(0, 0), (1, 0), (1, 1), (0, 1)])
tapa = lambda y, z, w, h, x=PX+.045: [(x, y-w/2, z-h/2), (x, y+w/2, z-h/2), (x, y+w/2, z+h/2), (x, y-w/2, z+h/2)]
decalque('palma', im, tapa(HY-.80, HZ+.30, .30, .30, PX+.014), .35); im = Image.new('RGBA', (900, 420), (0, 0, 0, 0)); escrita(ImageDraw.Draw(im), 60, 130, 230, '#e9e2cc'); decalque('marca', im, tapa(HY-.55, HZ+1.62, .95, .44)); decalque('marca2', im, tapa(HY+1.9, HZ-1.0, .7, .33, PX+.03))
P = [V((PX-.02, HY-.40, HZ-.36)), V((PX+.10, HY-.44, HZ-.42)), V((PX+.13, HY-.40, HZ-.56)), V((PX+.10, HY-.47, HZ-.70))]; pan = Tabua('pano_rasgado', ce.aceso('pano_verm', '#d83426', .55), None, 18, 12, 2.2); pan.mover(P, [(.045, .006), (.06, .007), (.05, .006), (.012, .004)], (1, 0, 0), .5)
# ---------- mercado ----------
grupo('mercado'); b = B(); X0, Y0 = 8., -10.
for i, (x, y, c) in enumerate(((X0-3.0, Y0+5.0, '#c84a3a'), (X0+3.4, Y0+1.6, '#d89a3a'), (X0+4.0, Y0+6., '#4a8a94'), (X0-3.6, Y0+10, '#d89a3a'), (X0+3.4, Y0+11, '#c84a3a'))):
    b.caixa('lata', (x-1.3, y-.4, 0), (x+1.3, y+.4, .95), (1, .9, .8)); [b.rolo('ferro', (x+u, y+v, 0), (x+u, y+v, 2.5), .04, 6) for u in (-1.35, 1.35) for v in (-.7, .7)]; cc = srgb(c)[:3]; [b.caixa('pano', (x-1.6+.4*k, y-1.1, 2.42), (x-1.2+.4*k, y+1., 2.47), cc if k % 2 else (.85, .8, .68), (.16, 0, 0), (x, y, 2.45)) for k in range(8)]
    for _ in range(14): u, h = g.uniform(-1.2, 1.1), g.uniform(.08, .34); b.caixa(('chapa', 'lata', 'ferro', 'cont')[g.integers(4)], (x+u, y-.35, .95), (x+u+g.uniform(.1, .3), y+.1, .95+h), g.uniform(.8, 1.4))
    [b.rolo('ferro', (x+u, y-.6, 2.3), (x+u, y-.6, 2.3-g.uniform(.3, .7)), .05, 8, 1.5) for u in np.arange(-1.1, 1.2, .3)]; b.rolo('lamp', (x, y-.5, 2.15), (x, y-.5, 2.28), .09, 10); ce.luz((x, y-.8, 1.9), '#ffb060', 90, .1)
b.rolo('ferro', (X0+1.25, Y0-.4, 0), (X0+1.25, Y0-.4, 1.5), .10, 10); b.caixa('lata', (X0+.95, Y0-.55, 1.1), (X0+1.65, Y0+.05, 2.0), (1., .8, .3)); b.rolo('breu', (X0+1.18, Y0-.57, 1.72), (X0+1.18, Y0-.54, 1.72), .13, 16); b.rolo('farol', (X0+1.18, Y0-.585, 1.72), (X0+1.18, Y0-.565, 1.72), .105, 16); [b.rolo('verm', (X0+1.45, Y0-.57, z), (X0+1.45, Y0-.54, z), .04, 10) for z in (1.62, 1.78)]; d9.cabo(b, (X0+1.3, Y0, 2.), (X0+5, Y0+7, 9), .8, .05); d9.cabo(b, (X0+1.3, Y0, 2.), (X0-5, Y0+16, 11), 1.2, .05)
for _ in range(16): por_ = d9.KIT['bag'][g.integers(14)]; d9.por(por_, (X0+g.choice([-1, 1])*g.uniform(4.6, 7), Y0+g.uniform(-2, 14), 0), g.uniform(0, 6))
b.obj('mercado'); ce.letreiro('MERCADO', (X0-1.7, Y0+4.6, 3.85), 2.3, .62, '#ffb03c', luzes=70); ce.letreiro('CARGA', (X0+3.7, Y0+.6, 3.3), 1.5, .55, '#3cc8ff', luzes=60); ce.luz((X0, Y0-3, 4.2), '#ffd0a0', 420, .5)
# ---------- muro das estátuas ----------
grupo('muro'); b = B(); MY = -46.
for x in np.arange(-6, 6, 1.5):
    for z in np.arange(0, 5.2, 1.4): b.caixa(('chapa', 'zinco', 'ferro', 'lata')[g.integers(4)], (x-.1, MY+g.uniform(0, .08), z-.1), (x+g.uniform(1.6, 2.1), MY+.2, z+g.uniform(1.4, 1.9)), g.uniform(.5, 1.), (0, g.normal(0, .03), 0))
b.obj('muro'); fr = d9.metal('estatua', 'rusty_metal_04', .9, None, brilho=.14, claro=1.3); PO = [(mag, dict(pos=(-1.75, MY-.02, .15), giro=.2, maoE=(-.42, -.30, 1.62), maoD=(.20, -.42, 1.30), dedosE=MA['aberta'], dedosD=MA['aberta'], queixo=-.2)), (lia, dict(pos=(-.62, MY+.02, .95), giro=-.25, maoE=(-.30, -.46, 1.15), maoD=(.30, -.40, 1.55), dedosE=MA['garra'], dedosD=MA['aberta'], cabeca=.25)), (teo, dict(pos=(.55, MY, .10), giro=.1, maoE=(-.12, -.22, 1.62), maoD=(.14, -.20, 1.60), dedosE=.5, dedosD=.5, queixo=.35, inclina=.12)), (mag, dict(pos=(1.55, MY+.03, 1.15), giro=-.35, maoE=(-.35, -.45, 1.25), maoD=(.42, -.25, 1.70), dedosE=MA['aberta'], dedosD=MA['aberta'], queixo=-.3)), (teo, dict(pos=(-2.75, MY+.04, 1.35), giro=.4, maoD=(.32, -.45, 1.35), dedosD=MA['garra'], cabeca=-.3)), (lia, dict(pos=(2.6, MY, .0), giro=-.2, maoE=(-.28, -.42, 1.45), dedosE=MA['aberta'], queixo=-.1)), (lia, dict(pos=(.55, MY+.03, 2.1), giro=.05, maoE=(-.4, -.35, 1.6), maoD=(.4, -.35, 1.6), dedosE=MA['aberta'], dedosD=MA['aberta'])), (mag, dict(pos=(-.9, MY+.05, 2.5), giro=.3, maoD=(.3, -.42, 1.3), dedosD=MA['aberta']))]
for h, p in PO: h.pose(rosto=dict(olho=.1, boca='o'), **p); E9.congela(h, fr, 'estatua')
# ---------- contêiner ----------
def conteiner(nome, p, aberto=2.1, cabos=None):
    b = B(); w, h, L = 1.5, 3.0, 7.; x, y, z = p
    b.caixa('ferro', (x-w, y, z), (x+w, y+L, z+.14), .7); b.caixa('cont', (x-w, y, z+h-.1), (x+w, y+L, z+h)); b.caixa('breu', (x-w, y+L-.1, z), (x+w, y+L, z+h)); [b.caixa('cont', (x+s*w-.05, y, z), (x+s*w+.05, y+L, z+h), .7) for s in (-1, 1)]; [b.caixa('cont', (x+s*(w+.05)-.05, y+k, z+.1), (x+s*(w+.05)+.05, y+k+.16, z+h-.1), .85) for s in (-1, 1) for k in np.arange(.1, L, .32)]
    [b.caixa('ferro', *q, 1.1) for q in (((x-w-.1, y-.05, z), (x-w+.12, y+.12, z+h)), ((x+w-.12, y-.05, z), (x+w+.1, y+.12, z+h)), ((x-w, y-.05, z+h-.16), (x+w, y+.12, z+h+.03)), ((x-w, y-.05, z-.02), (x+w, y+.12, z+.16)))]
    for s in (-1, 1):
        R_ = Matrix.Rotation(s*aberto, 3, 'Z'); q = lambda u, v, k: V((x+s*w, y-.04, z))+R_@V((-s*u, -v, k)); c = lambda m, u0, u1, v0, v1, k0, k1, co: b.poe(m, [q(u, v, k) for k in (k0, k1) for v in (v0, v1) for u in (u0, u1)], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], co)
        c('cont', 0, w-.02, 0, .06, .1, h-.1, .85); [c('cont', u, u+.14, .06, .10, .14, h-.14, 1.) for u in np.arange(.08, w-.15, .3)]; [c('ferro', u, u+.05, .10, .15, .1, h-.1, 1.7) for u in (.45, 1.05)]
    if cabos: [d9.cabo(b, (x+sx*w, y+sy, z+h), (sx*1.1, y+L/2+(sy-L/2)*.3, cabos), 0, .035, 2) for sx in (-1, 1) for sy in (.1, L-.1)]
    return b.obj(nome)
def etiqueta(p, larg=1.35, giro=0., queda=.8):
    W, H = 1100, 640; im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.polygon([(90, 0), (W-90, 0), (W, 90), (W, H), (0, H), (0, 90)], fill='#ecdcae', outline='#5a4030', width=14); d.ellipse((W/2-34, 30, W/2+34, 98), fill='#3a2a20'); f = ce.fonte(118); d.text((W/2, 200), 'DEVOLUÇÃO:', font=f, fill='#2a1e1c', anchor='mm'); d.line((70, 285, W-70, 285), fill='#5a4030', width=8); escrita(d, W/2-290, 345, 235, '#b02a22', 32); g_ = np.random.default_rng(2); x = 60
    a = larg/2; h = larg*H/W; R_ = Matrix.Rotation(giro, 3, 'Z'); o = decalque('etiqueta', im, [V(p)+R_@V(q) for q in ((-a, 0, -h), (a, 0, -h), (a, 0, 0), (-a, 0, 0))], .55); b = B(); b.rolo('borr', V(p)-V((0, 0, larg*.05)), V(p)+V((0, 0, queda)), .012, 6); b.obj('barbante'); return o
grupo('desce'); conteiner('cont_desce', (0, 1.5, 13.), .0, 26.9); [ce.luz(p, '#ff2a1c', e, .4) for p, e in (((0, -5.5, 25.5), 5200), ((7, 26, 22), 7000), ((-7, 26, 22), 7000), ((0, -6, 8), 1500))]
grupo('chao'); conteiner('cont_chao', (0, 3., 0.)); [ce.luz(p, c, e, .3) for p, c, e in (((0, -3.5, 6.5), '#ffcf9a', 1100), ((-5, 0, 4.), '#ff9a4a', 420), ((5, -1, 4.), '#5fd0e0', 260))]
grupo('etiq'); etiqueta((.18, 2.75, 2.35), 1.45, -.10, .52)
grupo('briga'); bus = bpy.data.objects.new('bus', d9.KIT['onibus'][0]); sc.collection.objects.link(bus); b = B()
for i in range(26): a = g.uniform(0, 6.28); q = V((math.cos(a)*g.uniform(1.2, 3.4), g.uniform(-4.5, .5), g.uniform(.6, 4.6))); w = g.uniform(.12, .5); b.caixa(('chapa', 'zinco', 'lata')[g.integers(3)], q-V((w, .03, w*.7)), q+V((w, .03, w*.7)), 1.1, tuple(g.uniform(-1.5, 1.5, 3)))
pecas = b.obj('sucata_voando')
grupo('laje'); b = B(); [b.caixa('chapa', (-30, y, -.02), (30, y+3, .02)) for y in ()]
grupo('fim')
LUZQ = []
def lampada(p, cor, e, raio=.12): LUZQ.append(ce.luz(p, cor, e, raio)); return LUZQ[-1]
LONGE = (0, 0, -400)
def limpa(gr):
    for h in (teo, lia, mag, *POVO): h.raiz.location = LONGE
    con.raiz.location = LONGE; bus.location = LONGE; [bpy.data.objects.remove(o) for o in LUZQ]; LUZQ.clear()
    for k, L in GR.items():
        for o in L: o.hide_render = k not in gr
def atras():
    """fileiras de torres do lado de -y, só para o quadro 13 (a câmera olha para o lado de trás da cidade)"""
    if 'atras' in GR: return
    a0 = set(sc.objects); g_ = np.random.default_rng(41)
    for y, h0, h1, st, xm in ((-58, 13, 22, 10.5, 38), (-76, 25, 36, 12, 50), (-98, 36, 50, 13.5, 64)):
        for x in np.arange(-xm, xm+1, st): d9.torre(g_, x+g_.uniform(-1, 1), y, math.pi, st*.93, g_.uniform(h0, h1), 9., 'F', .45 if y > -60 else .25)
    GR['atras'] = [o for o in sc.objects if o not in a0]
def trapo():
    """o pano vermelho preso na borda do buraco: fita com contorno, de frente para a câmera"""
    if 'trapo' in bpy.data.objects: return
    pan_ = [o for o in sc.objects if o.name.startswith('pano_rasgado')]; [setattr(o, 'hide_render', True) for o in pan_]
    c = [(-.02, -.40, -.34, .050), (.05, -.425, -.44, .066), (.09, -.405, -.55, .060), (.08, -.45, -.66, .040), (.06, -.485, -.75, .004)]
    for nm, k, dx, m in (('trapo', 1., .012, ce.aceso('trapo_v', '#e23a28', .62)), ('trapo_c', 1.34, .0, ce.liso('trapo_c', '#1c0c10', False))):
        vs = [(PX+x+dx, HY+y+s_*w*k, HZ+z+(.012*(k-1)*3 if j == 0 else -.02*(k-1)*3 if j == 4 else 0)) for j, (x, y, z, w) in enumerate(c) for s_ in (-1, 1)]; ce.malha(nm, vs, [(2*j, 2*j+1, 2*j+3, 2*j+2) for j in range(4)], m)
def mira(de, para, lente, rola=0., pele='#f0d0b0', lado=(-.72, .35, .62), brilho=.6):
    """lado = de onde vem a luz do desenho, visto da câmera (direita, para a câmera, cima)"""
    d9.mira(cam, de, para, lente, rola); R_ = cam.matrix_basis.to_3x3(); E9.luz_desenho(R_@V((lado[0], lado[2], lado[1])), pele); E9.brilho_gente(brilho)
def em(h, pos, giro, **q):
    """pose com as mãos em pontos do mundo: maoDw, maoEw"""
    R_ = Matrix.Rotation(-giro, 3, 'Z')
    for c in 'ED':
        if 'mao'+c+'w' in q: q['mao'+c] = tuple(R_@(V(q.pop('mao'+c+'w'))-V(pos)))
    return h.pose(pos=pos, giro=giro, **q)   # sem recalcular a cidade: quem precisa de posição usa mao(), que faz a conta à parte
EF = []
def ef(tipo, *a): EF.append([tipo]+[V(x) if isinstance(x, (tuple, V)) and len(x) == 3 else x for x in a])
def mao(h, c): i = 'ED'.index(c); return h.raiz.matrix_basis@h.maos[i][0].matrix_basis@V((0, 0, .11))
BRAVO, MEDO, SUSTO = dict(boca='dentes', sobr=-.8, sobry=-.1, olho=1.05), dict(boca='grito', olho=1.2, sobr=.6, sobry=.7), dict(boca='o', olho=1.2, sobry=.8)
FO, AZ, RX, RO = '#ff8a2c', '#6fc8ff', '#9a5cff', '#ff2a1c'
# ---------- os quadros ----------
def q1():
    limpa(('parede',)); trapo(); mira((.12, -32.9, 65.9), (-.42, -22.5, 62.7), 19, .03, '#c4d4e8', (-.9, -.1, .2), .62); em(teo, (-1.02, -25.9, 63.), -PI/2-.25, maoDw=(-1.50, -25.58, 64.32), maoEw=(-1.32, -26.35, 63.9), dedosD=MA['aberta'], peE=(-.12, .05, 0), peD=(.12, -.08, 0), cabeca=-.05, pano=(.12, .05, .03)); lampada((PX+.25, HY, HZ), AZ, 190, .4); lampada((-1.55, -25.58, 64.42), FO, 30, .05); lampada((.6, -29.5, 66.2), '#8fb4d8', 90, .3); lampada((-1., -34, 70), '#5a84b0', 500, 1.); ef('buraco', (PX, HY, HZ), .6, V((1, .28, -.42))); ef('fogo', tuple(mao(teo, 'D')), .13)
def q2():
    limpa(('parede',)); trapo(); mira((-.36, -28.20, 64.90), (-1.97, -25.86, 64.46), 16.6, -.02, '#b4c8e0', (-.8, .1, .3), .52); em(teo, (-1.42, -25.05, 62.98), -PI/2+.42, maoDw=(-1.98, -25.42, 64.50), dedosD=MA['cinco'], cotD=(.7, .6, -1), maoEw=(-1.30, -25.40, 63.95), queixo=.02, olhar=.10, rosto=dict(boca='traco', sobr=.3, sobry=.4, px=-.5)); lampada((PX+.2, HY, HZ), AZ, 60, .3); lampada((-1.95, -25.50, 64.60), FO, 12, .04); lampada((-1.0, -27.4, 65.8), '#ffcf9a', 34, .3); ef('brilho_buraco', (PX, HY, HZ), .55); ef('fogo', tuple(mao(teo, 'D')), .10)
def q3():
    limpa(()); mira((9.75, -5.5, 16.8), (12.4, 8., 10.9), 18, -.12, '#ffe0c0', (.3, .3, .8), .74); P = (10.6, -1.6, 14.6); em(teo, P, PI-1.05, maoD=(.10, .02, 1.80), cotD=(1, .2, .2), dedosD=MA['punho'], maoE=(-.52, .10, 1.12), dedosE=MA['aberta'], inclina=-.18, quadril=(0, 0, .885), peE=(-.14, .30, .20), peD=(.16, .10, .34), bicoE=.7, bicoD=.7, olhar=-.85, queixo=-.05, rosto=dict(boca='riso', sobry=.5, olho=1.1, px=-.6), pano=(0, .34, .16)); h = mao(teo, 'D'); b = B(); d9.cabo(b, h+V((-3.2, -19, 11.8)), h+V((0, 0, .10)), 0, .028, 3, 'ferro', 2.); d9.cabo(b, h+V((0, 0, .10)), h+V((6., 38, -24)), 0, .028, 3, 'ferro', 2.); b.rolo('chapa', h+V((-.05, 0, .11)), h+V((.05, 0, .11)), .10, 14, 1.4); b.caixa('ferro', h+V((-.02, -.02, -.02)), h+V((.02, .02, .10)), 1.6); o = b.obj('cabo_teo'); LUZQ.append(o); ef('faisca', tuple(h+V((0, 0, .2))), 1.); ef('riscos', .7); lampada(tuple(h+V((0, -.3, .4))), '#ffc070', 40); lampada((13.5, 3, 15), '#ffb468', 900, .5)
def q4():
    limpa(('mercado',)); mira((X0+.55, Y0-5.5, 1.35), (X0+.30, Y0+.2, 1.72), 21, .02, '#f4d2ae', (-.6, .5, .5)); em(lia, (X0+.55, Y0-.95, 0), -.25, maoDw=(X0+1.05, Y0-.98, 1.52), cotD=(.8, .5, -.6), dedosD=MA['aberta'], abreD=.8, maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1), olhar=-.55, cabeca=.08, rosto=dict(boca='sorriso', sobr=-.5, sobry=.1, px=-1.)); em(teo, (X0-.55, Y0-.75, 0), .35, maoE=(-.34, -.30, 1.40), dedosE=MA['aberta'], maoD=(.16, .05, 1.62), cotD=(1, .2, .3), dedosD=.5, peE=(-.16, .05, 0), peD=(.14, -.10, 0), cabeca=-.10, olhar=.45, rosto=dict(boca='riso', sobry=.6, px=.9)); em(mag, (X0-.42, Y0+3.2, 0), .15, maoE=(-.40, -.20, 1.62), maoD=(.40, -.25, 1.60), dedosE=MA['aberta'], dedosD=MA['aberta'], rosto=dict(boca='traco')); a = mao(lia, 'D'); ef('raio', tuple(a), (X0+1.20, Y0-.62, 1.72), 9.); ef('raio', tuple(a), (X0+1.45, Y0-.62, 1.92), 6.); lampada(tuple(a+V((.0, -.15, 0))), AZ, 26, .05); ef('vapor', (X0-2.6, Y0+4.5, 1.2), 1.1); ef('vapor', (X0+3., Y0+1.4, 1.2), .9); b = B(); [b.caixa(('chapa', 'lata', 'zinco')[i % 3], V((X0-.42+u, Y0+3.0, z)), V((X0-.42+u+w, Y0+3.04, z+w*.8)), 1.3, (.3*i, .5*i, .2)) for i, (u, z, w) in enumerate(((-.9, 2.3, .5), (.5, 2.5, .42), (-.2, 2.75, .36), (.9, 1.9, .3)))]; LUZQ.append(b.obj('ima')); ef('ima', (X0-.80, Y0+3.1, 1.7), (X0-.1, Y0+3.1, 2.7)); ef('ima', (X0-.02, Y0+3.1, 1.68), (X0-.9, Y0+3.1, 2.5)); lampada((X0-.4, Y0+2.3, 2.6), '#ffd8b0', 40, .2)
def q5():
    limpa(('muro',)); mira((-.15, MY-5.6, 1.15), (-.05, MY, 2.0), 20, -.02, '#f0c49c', (.5, .1, .4)); em(teo, (.72, MY-2.05, 0), PI+.62, maoD=(.20, -.42, 1.30), cotD=(.8, .3, -.8), dedosD=MA['cinco'], palmaD=0, maoE=(-.25, -.02, .85), olhar=.55, queixo=-.12, rosto=dict(boca='o', olho=1.1, sobr=.5, sobry=.5), peE=(-.10, .10, 0), peD=(.10, -.10, 0)); a = mao(teo, 'D'); ef('fogo', tuple(a+V((0, 0, .05))), .20); lampada(tuple(a+V((0, .1, .25))), FO, 330, .08); lampada((-4.5, MY-4, 4.5), '#4a7ab0', 260, .5); lampada((2.4, MY-4.2, 2.6), '#ffb47a', 60, .3); lampada((-2.2, MY-3.4, 4.6), '#ffd0a0', 260, .3)
def q6():
    limpa(('desce',)); mira((-1.5, -15.2, .85), (.15, 3.6, 12.6), 17, -.03, '#e08a78', (.2, -.2, .9), .5)
    for i, (x, y) in enumerate(((-2.5, -8.4), (1.75, -8.0), (2.7, -5.8), (-3.3, -5.6), (1.5, -4.4), (-1.75, -4.0), (.25, -3.0), (3.6, -3.2), (-.35, -5.2), (-3.0, -2.6))): em((mag, lia, teo)[i % 3], (x, y, 0), PI+.18*x, queixo=-.42, maoE=(-.26, -.02, .84) if i % 2 else (-.16, -.30, 1.62), dedosE=.3); LUZQ.extend(E9.congela((mag, lia, teo)[i % 3], VULTO[i % len(VULTO)], 'multidao'))
    em(teo, (-.62, -9.4, 0), PI-.12, queixo=-.45, maoE=(-.26, -.02, .84), maoD=(.25, -.02, .84), pano=(.05, .08, .02)); em(lia, (.42, -9.0, 0), PI+.18, queixo=-.45, maoD=(.34, -.32, 1.70), cotD=(1, .1, -.3), dedosD=MA['aponta'], maoE=(-.25, -.02, .84)); ef('sirene', (0, -6, 29.5), RO); ef('sirene', (8, 28.4, 28.2), RO); ef('sirene', (-8, 28.4, 28.2), RO); mag.raiz.location = LONGE
def q7():
    limpa(('chao', 'etiq')); mira((.40, -4.3, 1.35), (.10, 3., 1.80), 23, .0, '#f0cba4', (.3, .3, .7)); em(teo, (-.60, .30, 0), PI-.42, queixo=-.10, maoE=(-.26, -.04, .86), maoD=(.27, -.30, 1.20), dedosD=MA['solta'], pano=(.02, .04, 0), rosto=SUSTO); em(lia, (.98, .10, 0), PI+.62, queixo=-.08, maoE=(-.12, -.22, 1.40), dedosE=MA['aberta'], olhar=.3, rosto=SUSTO); lampada((.2, .8, 3.1), '#ffe0b4', 120, .2); lampada((0, 7., 1.6), '#3a6a90', 60, .3)
def q8():
    limpa(('chao',)); mira((.0, -3.75, 1.02), (.10, 2., 1.95), 20, -.05, '#e4b49c', (-.6, .4, .3), .5); con.pose((.12, 3.05, .14), .04, 3.45, .62, .12, maoE=(-1.18, -.62, 2.86), maoD=(.66, -1.05, 2.36), alvo=(-.62, -1, -.42), cabeca=(-.10, -.45, 0), abre=.5, agarra=.62); em(teo, (-.62, -.35, 0), .22, maoE=(-.34, -.26, 1.25), maoD=(.26, -.32, 1.30), dedosE=MA['aberta'], dedosD=MA['aberta'], inclina=-.08, rosto=dict(MEDO, px=1.), olhar=.35, peE=(-.18, -.10, 0), peD=(.14, .12, 0)); em(lia, (.72, -.75, 0), -.75, maoE=(-.42, -.22, 1.12), dedosE=MA['aberta'], maoD=(.24, -.10, 1.0), dedosD=MA['punho'], rosto=dict(BRAVO, px=-.8), olhar=-.35, inclina=-.04); bpy.context.view_layer.update(); ef('laser', tuple(con.boca), tuple(con.mira), 2.6); lampada(tuple(con.boca+V((0, -.4, 0))), RO, 130, .05); lampada((0, 6.5, 2.5), '#4a88b0', 220, .3); lampada((-1.2, -1.2, 3.9), '#ffc89a', 130, .2); lampada((-.1, .75, 3.35), '#ffe8d4', 40, .15)
def q9():
    limpa(('chao', 'briga')); mira((-.75, -10.4, .72), (.05, 2.2, 3.95), 19, .07, '#e0c4d0', (.5, .1, .6), .58); em(mag, (-1.45, -5.6, 0), PI-.35, maoE=(-.46, -.18, 1.66), maoD=(.42, -.26, 1.68), cotE=(-1, .2, -.2), cotD=(1, .2, -.2), dedosE=MA['garra'], dedosD=MA['garra'], peE=(-.26, .16, 0), peD=(.24, -.20, 0), quadril=(0, .02, .84), torce=.12, queixo=-.25, pano=(0, .1, 0)); con.pose((1.15, 1.9, 0), -.25, 3.4, .2, .0, maoE=(-1.0, -.7, 2.6), maoD=(.7, -1.0, 1.9), alvo=(-.35, -1, -.1)); bus.location = (.35, 1.6, 5.15); bus.rotation_euler = (.30, -.42, .85); pecas.location = (.4, 1.6, 1.2); a, c = mao(mag, 'E'), mao(mag, 'D'); bpy.context.view_layer.update(); w = bus.matrix_world; [ef('arco', tuple(o), tuple(w@V(p)), 5.) for o, p in ((c, (-1.2, 0, .1)), (a, (-3.9, .4, .6)), (c, (2.6, 0, .1)))]; lampada(tuple(a.lerp(c, .5)+V((0, .3, .2))), RX, 40, .1); lampada(tuple(w@V((0, -1.6, -.4))), RX, 620, .4); lampada((-1.5, -5, 5.5), '#ffd0a0', 420, .4); bpy.context.view_layer.update(); ef('laser', tuple(con.boca), tuple(con.mira), 2.2)
def q10():
    limpa(('chao', 'briga')); mira((-.20, -4.75, 1.42), (.0, -.6, 1.70), 24, .04, '#c8b4bc', (-.5, .4, .4), .52); em(mag, (-.62, -.9, 0), .95, maoDw=(.28, -1.25, 1.36), cotD=(.5, .8, -1), dedosD=MA['aberta'], maoE=(-.32, .02, 1.02), dedosE=MA['garra'], inclina=-.14, rosto=dict(boca='grito', olho=1.2, sobr=.7, sobry=.7, px=.6), olhar=.15, peE=(-.18, .12, 0), peD=(.12, -.10, 0)); con.pose((1.25, -.55, 0), -PI/2+.42, 3.35, .85, -.05, maoE=(-.52, -.92, 1.42), maoD=(.34, -.78, 1.62), alvo=(-.42, -1, -.42), cabeca=(-.10, -.55, 0), abre=.35, agarra=.8); bus.location = (-2.6, 1.6, .9); bus.rotation_euler = (.5, .22, .3); pecas.location = (0, 0, -300); a = mao(mag, 'D'); bpy.context.view_layer.update(); ef('leitura', tuple(con.boca), tuple(a)); lampada(tuple(con.boca.lerp(a, .5)+V((0, -.25, .1))), RO, 46, .05); ef('some', tuple(a), RX); lampada((-1.5, -3.2, 3), '#7a98c8', 170, .4); lampada((.2, -2.6, 3.4), '#ffc8a0', 60, .2); lampada((-.2, -2.7, 2.0), '#ffe0c8', 46, .2)
def q11():
    limpa(()); mira((.30, -3.1, 28.95), (-.02, 6., 28.25), 19, .09, '#e6bfa6', (-.5, .5, .5), .55); Z = 27.42; p = corre(6.4, dict(BRAVO, boca='grito'), camera=.05); em(lia, (-.50, .55, Z), .06, **{k: v for k, v in p.items() if k not in ('pos', 'giro')}); p = corre(2.2, MEDO, camera=-.55); em(teo, (.50, 1.55, Z), -.05, **{**{k: v for k, v in p.items() if k not in ('pos', 'giro')}, 'pano': (0, .30, .16)}); con.pose((-.10, 6.3, Z-.35), .02, 3.4, .85, .1, maoE=(-1.55, -1.7, 2.05), maoD=(1.35, -1.6, 2.35), alvo=(-.2, -1, -.12), cabeca=(-.05, -.6, 0), abre=.5, agarra=.7); bpy.context.view_layer.update(); ef('laser', tuple(con.boca), tuple(con.mira), 3.); lampada(tuple(con.boca+V((0, -.5, 0))), RO, 200, .05); ef('fogo', tuple(mao(teo, 'E')), .08); ef('raio_mao', tuple(mao(lia, 'D')), .11); lampada(tuple(mao(lia, 'D')), AZ, 16); lampada(tuple(mao(teo, 'E')), FO, 18); lampada((.2, -1.6, 30.4), '#ffd0a0', 60, .2); ef('riscos', .8)
def q12():
    limpa(()); mira((.05, -8.75, 28.55), (-.02, -4.8, 28.98), 25, -.04, '#f0cfae', (.1, .35, .8), .56); Z = 27.42; m = (0, -5.05, 29.02); em(lia, (-.46, -5.0, Z), .42, maoDw=(m[0]-.045, m[1], m[2]-.10), cotD=(.4, .5, -1), dedosD=(.5, .7, .8, .8, .3), palmaD=1.2, maoE=(-.40, -.10, .98), dedosE=MA['punho'], rosto=dict(BRAVO, px=.7), olhar=.25, peE=(-.14, .10, 0), peD=(.12, -.06, 0), queixo=-.05); em(teo, (.46, -5.0, Z), -.42, maoEw=(m[0]+.045, m[1], m[2]-.10), cotE=(-.4, .5, -1), dedosE=(.5, .7, .8, .8, .3), palmaE=-1.2, maoD=(.40, -.10, .98), dedosD=MA['punho'], rosto=dict(BRAVO, px=-.7), olhar=-.25, peE=(-.12, -.06, 0), peD=(.14, .10, 0), queixo=-.05, pano=(.10, .12, .10)); con.pose((.0, .5, Z), .0, 3.5, .30, .0, maoE=(-1.25, -1.0, 2.95), maoD=(1.15, -1.0, 2.75), alvo=(-.45, -1, -.5), cabeca=(0, -.30, 0), abre=.55, agarra=.55); ef('uniao', m, .27); lampada((m[0], m[1]-.35, m[2]+.15), '#fff0c8', 26, .08); lampada((0, -1.6, Z+4.4), '#b8c8e8', 90, .3); lampada((m[0]-.5, m[1]-.6, m[2]), AZ, 34, .08); lampada((m[0]+.5, m[1]-.6, m[2]), FO, 40, .08); bpy.context.view_layer.update(); lampada(tuple(con.boca), RO, 40)
def q13():
    atras(); limpa(('parede', 'atras')); mira((.30, -1.55, 28.9), (-.9, -13., 34.2), 14, .04, '#e8d8d0', (-.1, -.5, .6), .5); Z = 27.42; em(lia, (.42, -5.35, Z), -.30, maoEw=(.05, -5.85, 28.98), maoD=(.42, .10, 1.05), queixo=-.45, dedosD=MA['aberta'], peE=(-.20, .16, 0), peD=(.16, -.14, 0), quadril=(0, .04, .85), inclina=.12, pano=(0, .10, .04)); em(teo, (-.42, -5.30, Z), .30, maoDw=(-.05, -5.85, 28.98), maoE=(-.42, .10, 1.05), queixo=-.45, dedosE=MA['aberta'], peE=(-.16, -.14, 0), peD=(.20, .16, 0), quadril=(0, .04, .85), inclina=.12, pano=(0, .30, .16)); ef('feixe', (0, -5.95, 29.05), (PX, HY-1.5, HZ), 30); ef('rasgo', (PX, HY-1.5, HZ), 6.5); lampada((PX+3, HY, HZ-2), '#a8dcff', 42000, 1.5); lampada((0, -7., 29.7), '#ffe0a0', 260, .1); lampada((PX+2, HY+5, HZ-8), '#ff9a40', 9000, 1.)
def q16():
    limpa(('parede',)); trapo(); mira((PX-.90, HY-.02, HZ+.06), (PX+1, HY+.0, HZ+.02), 11.5, .0, '#f0c4a0', (.2, .2, -.6), .62); em(teo, (PX+.80, HY-.12, 62.98), -PI/2, maoDw=(PX+.34, HY-.46, HZ+.02), dedosD=MA['cinco'], cotD=(1, .5, -.6), maoEw=(PX+.25, HY+.36, HZ-.24), dedosE=.5, queixo=.04, rosto=dict(boca='traco', sobr=.4, sobry=.3)); ef('fogo', (PX+.32, HY-.46, HZ+.10), .08); lampada((PX+.45, HY-.42, HZ+.2), FO, 9, .04); lampada((PX+.1, HY-.1, HZ+.5), AZ, 7, .1)
def q17(): # o mesmo Téo visto de dentro do buraco, para a janela do quadro 15
    limpa(('parede',)); mira((PX-2.25, HY-.3, HZ+.2), (PX+1, HY+.0, HZ), 24, .0, '#d8a888', (.2, .2, -.6), .5); em(teo, (PX+1.15, HY+.05, 62.98), -PI/2, maoDw=(PX+.62, HY+.34, HZ+.10), dedosD=MA['cinco'], cotD=(1, .5, -.6), maoE=(-.26, -.10, .95), queixo=.04, rosto=dict(boca='traco', sobr=.4, sobry=.3)); ef('fogo', tuple(mao(teo, 'D')), .13); lampada((PX+.6, HY+.36, HZ+.32), FO, 14, .04); lampada((PX+.1, HY-.1, HZ+.5), AZ, 14, .1)
VULTO = [ce.liso('vulto%d' % i, c, False) for i, c in enumerate(('#6a4a3a', '#3f4a5e', '#5a3a44', '#4e5444'))]
def ponto(p): q = wcv(sc, cam, V(p)); return [q.x*r.resolution_x/r.resolution_y, 1-q.y, q.z]
def faz(n, D, dono):
    t = time.time(); EF.clear(); globals()['q%d' % n](); arq = f'{D}/pontos_{dono}.json'; J = json.load(open(arq)) if os.path.exists(arq) else {}
    if n in (16, 17): [setattr(o, 'hide_render', True) for o in GR['parede'] if n == 17 or o.name.startswith('luz_buraco')]
    r.filepath = f'{D}/{n:02d}.exr'; bpy.context.view_layer.update(); e_ = []
    for e in EF:
        q = [e[0]]
        for i, x in enumerate(e[1:]):
            if isinstance(x, V): q.append(ponto(x) if not (e[0] in ('buraco', 'laser') and i in (1, 2)) else ponto(e[1]+x.normalized()*(e[3] if e[0] == 'laser' else 6.)))
            else: q.append(x)
        e_.append(q)
    J[str(n)] = dict(lente=cam.data.lens/24, e=e_, hora=time.time()); bpy.ops.render.render(write_still=True); json.dump(J, open(arq+'.t', 'w')); os.replace(arq+'.t', arq); print('quadro', n, round(time.time()-t), flush=True)
print('mundo', round(time.time()-t0), flush=True)
if 'servidor' in sys.argv: # deixa a cidade montada: cada pedido é um arquivo fila/<n> com "pasta largura amostras"; relê os quadros do disco
    import traceback; fila = os.path.join(D, 'fila'); os.makedirs(fila, exist_ok=True); print('pronto', flush=True)
    while not os.path.exists(fila+'/sair'):
        L = sorted(x for x in os.listdir(fila) if x.isdigit())
        if not L: time.sleep(.3); continue
        p = f'{fila}/{L[0]}'
        try: os.rename(p, p+f'.em{os.getpid()}')
        except OSError: continue
        p += f'.em{os.getpid()}'; pasta, w, am = open(p).read().split(); os.makedirs(pasta, exist_ok=True); r.resolution_x, r.resolution_y = int(w), round(int(w)*16/9); sc.cycles.samples = int(am)
        try: txt = open(os.path.abspath(__file__)).read(); exec(compile(txt[txt.index('LUZQ = []'):txt.index('def ponto(p)')].replace('LUZQ = []', '', 1), 'quadros', 'exec'), globals()); faz(int(L[0]), pasta, os.getpid())
        except Exception: traceback.print_exc(); sys.stderr.flush(); print('ERRO', L[0], flush=True)
        os.remove(p)
else:
    for n in Q: faz(n, D, f'{Q[0]:02d}')
