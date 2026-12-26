"""O MONSTRO DENTRO DA FLORESTA, de noite: primeiro só o olho aceso, depois um relâmpago mostra o corpo, depois ele vem.
python cena_terror.py <Classe> <pasta> <ini> <fim> [passo] [largura] [amostras]   (NUCLEOS=n). Pula quadro que já existe."""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import floresta as fl, ambiente as amb, monstros as MO, classicos as TE
N = 90; RAIO = 36
#            escala, de onde sai (x, y), até onde vem, giro ini/fim, câmera ini (x, y, z), câmera fim, mira ini/fim (altura), lente, troncos perto
CENA = dict(
 GalhoSeco=(1.0, (.55, 4.6), (.25, 2.7), (.10, 0.), (-.9, -2.6, 1.0), (-.35, -1.6, .85), (1.7, 1.95), 30, [(-1.75, 2.2, .30), (1.75, 4.4, .24)]),
 TocoDeOlhos=(1.05, (0, 3.0), (0, 3.0), (0, 0), (1.3, -2.8, 1.5), (.25, -.9, 1.1), (1.25, 1.2), 30, [(-2.3, 3.6, .34)]),
 MaeDasRaizes=(1.1, (.4, 5.4), (0, 3.2), (.25, -.05), (-.8, -2.4, .7), (-.2, -1.5, .75), (1.2, 1.35), 28, [(2.1, 3.2, .36)]),
 CervoOco=(1.0, (-.5, 6.0), (0, 3.4), (.2, 0), (.7, -2.3, .75), (.1, -1.7, .8), (2.1, 2.15), 28, [(-2.2, 3.0, .40), (2.5, 4.6, .3)]),
 Toca=(1.15, (0, 3.6), (0, 2.9), (0, 0), (-1.0, -3.0, 1.2), (0, -1.6, .8), (1.1, 1.1), 28, [(-2.6, 4.4, .34), (2.6, 4.2, .3)]),
 CorujaVelha=(1.0, (.2, 3.6), (0, 3.0), (.1, 0), (1.0, -2.4, 1.0), (.2, -1.2, 1.1), (1.75, 1.95), 30, [(-1.8, 3.2, .34)]),
 GuiaDeFolhas=(1.05, (.7, 6.4), (.1, 3.3), (0, 0), (-.8, -2.6, 1.2), (-.2, -1.7, 1.05), (1.45, 1.7), 30, [(1.8, 2.6, .32), (-2.3, 4.6, .3)]),
 Goblin=(1.25, (.5, 4.8), (.05, 1.5), (.1, 0), (-.8, -2.0, .75), (-.2, -1.2, .95), (1.0, 1.35), 30, [(-1.7, 2.0, .3), (1.9, 3.4, .28)]),
 Troll=(1.05, (-.3, 6.6), (0, 3.6), (.1, 0), (.9, -2.4, .7), (.1, -1.7, .75), (1.7, 1.8), 27, [(-2.5, 2.6, .36), (2.7, 4.8, .3)]),
 Cavaleiro=(1.05, (.3, 5.6), (0, 2.7), (0, 0), (-.9, -2.3, .8), (-.1, -1.6, .8), (1.6, 1.75), 29, [(1.9, 2.8, .32), (-2.2, 4.6, .3)]),
 Dragao=(1.0, (.3, 4.8), (.1, 4.0), (.50, .42), (1.2, -2.6, .7), (.1, -1.6, .75), (1.9, 1.95), 25, [(-2.9, 3.2, .4)]),
 Lacraia=(1.0, (.3, 2.9), (0, 2.6), (.12, -.05), (-1.1, -2.6, .7), (-.25, -1.9, .8), (1.7, 1.9), 26, [(2.3, 4.0, .38)]))
def quadro(q, f):
    """tudo que muda no quadro f: posição, giro, ossos a mais, câmera, mira, luz"""
    e, a, b, g, c0, c1, m, _, _ = CENA[q]; u = suave(rampa(f, 26, N-6)); x, y = mix(a[0], b[0], u), mix(a[1], b[1], u); anda = math.hypot(b[0]-a[0], b[1]-a[1]) > .9; p = f/13*math.pi if anda and 26 < f < N-6 else 0; v = suave(f/(N-1)); t = lambda k: .012*math.sin(f*k)+.008*math.sin(f*k*2.3+1)
    cam = V([mix(i, j, v) for i, j in zip(c0, c1)])+V((t(.11), 0, t(.13))); mira = V((x*.75, y, mix(m[0], m[1], v)+fl.altura(x, y))); r = f-RAIO; raio = (1. if r in (0, 1, 5) else .55 if r in (2, 6) else .25*math.exp(-(r-6)/6) if r > 6 else .1 if r > 0 else 0)
    return dict(pos=(x, y, fl.altura(x, y)-.02+(.03*abs(math.sin(p)) if p else 0)), giro=mix(g[0], g[1], u)+(.05*math.sin(p) if p else 0), esc=e, cam=cam, mira=mira, raio=raio, lua=mix(.30, 1., suave(rampa(f, 24, 60))), brilho=mix(.55, 1., suave(f/40))*(1+.10*math.sin(f*1.7)+.06*math.sin(f*3.1)), p=p)
def bote(q, f):
    """o susto do fim: o que cada um faz nos últimos quadros"""
    k = suave(rampa(f, 62, 72)); t = .03*math.sin(f*2.6)*k
    return dict(GalhoSeco=dict(h=(.05*k, .38*k+t, 0), oe=(-.55*k, 0, 0)), MaeDasRaizes=dict(h=(-.10*k, .55*k+t, 0), n=(.15*k, 0, 0)), CervoOco=dict(h=(.18*k, t, 0), q2=(.38*k, 0, 0), oe=(-.5*k, .15*k, 0), od=(-.5*k, -.15*k, 0)), Goblin=dict(h=(0, .30*k+t, 0), od=(-.9*k, 0, 0), t=(.12*k, 0, 0)), Troll=dict(ma=(.30*k, 0, 0), h=(-.08*k, t, 0), od=(-1.0*k, -.2*k, 0), oe=(-.2*k, .2*k, 0)), Cavaleiro=dict(od=(-.7*k, -.1*k, 0), ad=(-.35*k, 0, 0), h=(.06*k, t*.5, 0)), Dragao=dict(ma=(.30*k, 0, 0), h=(-.05*k, t, 0), n3=(-.06*k, 0, 0), we=(0, .30*k, 0), wd=(0, -.30*k, 0)), Toca=dict(c=(-.10*k, t, 0), ma=(.22*k, 0, 0)), CorujaVelha=dict(h=(0, .55*k+t, 0), ma=(.25*k, 0, 0), ae=(0, .45*k, 0), ad=(0, -.45*k, 0)), GuiaDeFolhas=dict(h=(.12*k, t, 0), br0=(-.25*k, 0, 0)), Lacraia=dict(h=(.10*k, t*2, 0), s11=(.12*k, 0, 0), s9=(.08*k, 0, 0))).get(q, {})
def ossos(m, q, f):
    o = dict(m.anima(f)); L = quadro(q, f); p = L['p']
    for n, v in bote(q, f).items(): a = tuple(o.get(n, ()))+(0.,)*7; v = tuple(v)+(0.,)*7; o[n] = tuple(i+j for i, j in zip(a[:7], v[:7]))
    if p: # passo: perna que vai, joelho que dobra
        for c, s in (('e', 1), ('d', -1)):
            w = math.sin(p)*s
            for n, k in (('l'+c, .32), ('p'+c, .25)):
                if n in m.B: a = tuple(o.get(n, ()))+(0.,)*7; o[n] = (a[0]-w*k, *a[1:7])
            if 'j'+c in m.B: a = tuple(o.get('j'+c, ()))+(0.,)*7; o['j'+c] = (a[0]+.35*max(0, w), *a[1:7])
    return o
if __name__ == '__main__':
    q, D = sys.argv[1:3]; A_, B_ = int(sys.argv[3]), int(sys.argv[4]); PS = int(sys.argv[5]) if len(sys.argv) > 5 else 1; W = int(sys.argv[6]) if len(sys.argv) > 6 else 648; AM = int(sys.argv[7]) if len(sys.argv) > 7 else 6; os.makedirs(D, exist_ok=True); limpar(); t0 = time.time(); sc = bpy.context.scene
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; e = CENA[q]; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24; c.lens = e[7]; r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = W, W*16//9; r.use_persistent_data = True; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('NUCLEOS', 2)); r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95; sc.view_settings.view_transform = 'Standard'; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    k = sc.cycles; k.samples = AM; k.use_denoising = True; k.max_bounces = 3; k.diffuse_bounces = 1; k.glossy_bounces = 1; k.transparent_max_bounces = 16; k.sample_clamp_indirect = 3.; k.caustics_reflective = k.caustics_refractive = False
    fl.montar(sum(map(ord, q)) % 50, perto=e[8], folhas_n=16000, livre=2.3, ceu_=False, denso=.85, area=(-6, 6, -4, 13)); amb.clima('terror', o); m = getattr(TE, q)(); m.lz.data.energy = 0; pot = m.pot*5; lz = m.lz.data; lz.shadow_soft_size = .08; bpy.data.objects['cheia'].data.energy *= .6
    tr = bpy.data.lights.new('contra', 'AREA'); tr.size = 1.6; tr.color = srgb('#8ad0e8')[:3]; ot = bpy.data.objects.new('contra', tr); sc.collection.objects.link(ot); ra = bpy.data.lights.new('raio', 'SUN'); ra.color = srgb('#cfe8ff')[:3]; ra.angle = .02; oa = bpy.data.objects.new('raio', ra); oa.rotation_euler = V((.5, .75, -.9)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(oa); lua = bpy.data.lights['astro'].energy
    print(q, 'monta', round(time.time()-t0, 1), flush=True)
    for f in range(A_, B_, PS):
        r.filepath = f'{D}/{f:05d}.jpg'
        if os.path.exists(r.filepath): continue
        t = time.time(); L = quadro(q, f); m.pose(pos=L['pos'], giro=L['giro'], osso=ossos(m, q, f), esc=L['esc']); o.location = L['cam']; o.rotation_euler = (L['mira']-L['cam']).to_track_quat('-Z', 'Y').to_euler(); amb.vento(f, 0.); lz.energy = pot*L['brilho']; bpy.data.lights['astro'].energy = lua*L['lua']; ra.energy = 7*L['raio']; h = m.alt*L['esc']; ot.location = V(L['pos'])+V((1.5, 2.0, h*1.05)); ot.rotation_euler = (V(L['pos'])+V((0, 0, h*.6))-ot.location).to_track_quat('-Z', 'Y').to_euler(); tr.energy = 330*L['lua']*(h/3)**2
        for s_, v in MO.LUZES: s_.default_value = v*(.75+.35*L['brilho'])
        bpy.ops.render.render(write_still=True); print(q, f, round(time.time()-t, 1), flush=True)
