"""LUTA COM CINCO PODERES (13 s). Camadas separadas; os efeitos entram depois em poderes.py.
python cena_poderes.py fundo <pasta>              floresta à noite, uma imagem só
python cena_poderes.py besouro <pasta>            poses do besouro (parado, corre, dor, voa)
python cena_poderes.py lia <pasta> <ini> <fim> [passo]   Lia + pontos.json com mãos, peito, pés na tela"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import modelo as M, floresta as fl, ambiente as amb; from movimento import *; from PIL import Image
W, H = 720, 1280; FIM = 390; CAM = ((.15, -5.9, 1.12), 34.); LIA = (-.60, 0., .04); BES = (1.02, 1.9, .02); GB = -.78
g_ = dict(quadril=(0, 0, .85), torce=.22, peE=(-.10, .12, 0), peD=(.10, -.14, 0), maoE=(-.18, -.28, 1.14), maoD=(.14, -.32, 1.12), dedosE=.9, dedosD=.9, cotE=(-1, .2, -.6), cotD=(1, .2, -.6), rosto=dict(sobr=.7, boca='traco', olho=.8), pos=(0, 0, 0))
Kf = [(0, g_, 'calma'), (18, dict(quadril=(0, .02, .83)), 'calma'),
 # raio: mão ao céu, carrega, lança
 (34, dict(quadril=(0, .05, .86), torce=.55, maoD=(.24, .02, 1.78), cotD=(1, .3, 0), dedosD=MAO['garra'], abreD=.8, maoE=(-.24, -.22, 1.02), queixo=-.18, rosto=dict(sobr=.9, boca='dentes', olho=.8)), 'passa'), (58, dict(quadril=(0, .09, .82), maoD=(.26, .08, 1.80), dedosD=MAO['aberta']), 'calma'),
 (64, dict(quadril=(0, -.12, .82), torce=-.55, inclina=.16, maoD=(.04, -.56, 1.30), dedosD=MAO['aberta'], abreD=1, maoE=(-.34, .10, .98), queixo=0., rosto=dict(sobr=1, boca='grito', olho=1.)), 'bate'), (84, dict(quadril=(0, -.10, .83)), 'calma'),
 # fogo: concha ao lado do quadril, empurra com as duas
 (106, dict(quadril=(0, .06, .77), torce=.62, inclina=.12, maoE=(-.27, -.16, .98), maoD=(-.12, -.27, .90), dedosE=MAO['garra'], dedosD=MAO['garra'], abreE=.6, abreD=.6, cotD=(1, -.2, -.3), rosto=dict(sobr=.9, boca='traco', olho=.8)), 'calma'), (125, dict(quadril=(0, .09, .74)), 'calma'),
 (131, dict(quadril=(0, -.14, .82), torce=-.15, inclina=.20, maoE=(-.10, -.55, 1.20), maoD=(.10, -.56, 1.22), dedosE=MAO['aberta'], dedosD=MAO['aberta'], abreE=1, abreD=1, rosto=dict(sobr=1, boca='grito', olho=1.1)), 'bate'), (148, {}, 'calma'),
 # gelo: joelho alto, pisa e bate a palma no chão
 (164, dict(quadril=(0, .04, .93), torce=.1, inclina=-.08, peD=(.09, -.24, .36), maoE=(-.36, -.10, 1.50), maoD=(.34, -.12, 1.56), cotE=(-1, 0, -.3), cotD=(1, 0, -.3), rosto=dict(sobr=.8, boca='dentes', olho=.8)), 'passa'),
 (171, dict(quadril=(0, -.06, .60), torce=-.25, inclina=.62, peD=(.12, -.30, 0), maoD=(.08, -.62, .13), dedosD=MAO['aberta'], maoE=(-.42, .16, .92), queixo=-.42, rosto=dict(sobr=1, boca='grito', olho=1.)), 'bate'), (198, dict(quadril=(0, -.05, .62)), 'calma'),
 # escudo: palmas à frente, aguenta a chifrada
 (212, dict(quadril=(0, 0, .82), torce=0., inclina=.10, queixo=0., peD=(.10, -.16, 0), peE=(-.10, .18, 0), maoE=(-.13, -.46, 1.28), maoD=(.13, -.46, 1.32), dedosE=MAO['aberta'], dedosD=MAO['aberta'], abreE=1, abreD=1, rosto=dict(sobr=.4, boca='dentes', olho=1.1, sobry=.4)), 'passa'), (223, {}, 'calma'),
 (227, dict(quadril=(0, .16, .74), inclina=.30, maoE=(-.13, -.34, 1.18), maoD=(.13, -.34, 1.20), rosto=dict(modo='x', boca='dentes')), 'bate'), (240, dict(quadril=(0, .03, .82), inclina=.12, maoE=(-.12, -.48, 1.28), maoD=(.12, -.48, 1.30), rosto=dict(sobr=1, boca='grito', olho=1.)), 'calma'),
 # poder máximo: junta, flutua, solta
 (256, dict(quadril=(0, .02, .76), torce=0., inclina=.18, queixo=.12, maoE=(-.36, -.04, .94), maoD=(.36, -.04, .94), dedosE=1., dedosD=1., abreE=0, abreD=0, cotE=(-1, .4, .1), cotD=(1, .4, .1), rosto=dict(sobr=1, boca='dentes', olho=.5)), 'calma'),
 (280, dict(quadril=(0, 0, .86), inclina=-.10, queixo=-.16, pos=(0, 0, .16), maoE=(-.44, .02, 1.04), maoD=(.44, .02, 1.04), peE=(-.12, .10, .03), peD=(.12, -.02, .08), bicoE=.5, bicoD=.4, rosto=dict(sobr=1, boca='grito', olho=.9)), 'calma'), (290, dict(quadril=(0, .10, .80), pos=(0, 0, .10), torce=.4, maoE=(-.26, -.14, 1.02), maoD=(-.08, -.24, .98), dedosE=MAO['garra'], dedosD=MAO['garra']), 'calma'),
 (296, dict(quadril=(0, -.14, .80), pos=(0, 0, 0), torce=-.1, inclina=.24, peE=(-.12, .30, 0), peD=(.12, -.26, 0), bicoE=0., bicoD=0., queixo=0., maoE=(-.07, -.57, 1.20), maoD=(.07, -.57, 1.22), dedosE=MAO['aberta'], dedosD=MAO['aberta'], abreE=1, abreD=1, rosto=dict(sobr=1, boca='grito', olho=1.1)), 'bate'), (330, dict(quadril=(0, -.10, .81)), 'calma'),
 (348, dict(quadril=(0, .02, .84), inclina=.05, peE=(-.09, .06, 0), peD=(.09, -.05, 0), maoE=(-.25, -.10, .86), maoD=(.24, -.12, .88), dedosE=.3, dedosD=.3, abreE=0, abreD=0, cotE=(-1, .4, -.1), cotD=(1, .4, -.1), rosto=dict(boca='o', olho=1.2, sobry=.9)), 'calma'),
 (366, dict(quadril=(0, 0, .885), inclina=0., tomba=.05, maoD=(.34, -.24, 1.34), cotD=(.5, .3, -1), dedosD=MAO['dois'], abreD=.9, maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1), cabeca=-.10, rosto=dict(modo='feliz', boca='riso')), 'passa'), (390, {}, 'calma')]
if __name__ == '__main__':
    MODO, D = sys.argv[1:3]; os.makedirs(D, exist_ok=True); limpar(); sc = bpy.context.scene; c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.location = CAM[0]; o.rotation_euler = (math.pi/2, 0, 0); c.lens = CAM[1]; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = W, H; sc.view_settings.view_transform = 'Standard'; r.use_persistent_data = True; sc.cycles.transparent_max_bounces = 16
    tela = lambda v: [W/2+(v[0]-CAM[0][0])/(v[1]-CAM[0][1])*CAM[1]/24*H, H/2-(v[2]-CAM[0][2])/(v[1]-CAM[0][1])*CAM[1]/24*H]
    w = bpy.data.worlds.new('w'); sc.world = w
    if MODO in ('fundo', 'forma'):
        P = [(.2, -1.75, .95, .30), (2.2, 1.0, .8, .26)]; amb.reserva(P); fl.montar(3, perto=[(-2.6, 2.6, .50)], folhas_n=30000, livre=2.4, denso=.7, ceu_=False, clareira=9.); amb.clima('noite', o); amb.vento(60); [amb.poca(*p, s=i) for i, p in enumerate(P)]
        if MODO == 'forma': # posição e normal 3D de cada ponto da tela: é o que deixa a luz dos poderes fazer sombra certa
            for x in list(sc.objects):
                if x.name.startswith(('ceu', 'nuvem', 'bruma')): bpy.data.objects.remove(x)
            PS_, NS = amb.mapa('Position', D), amb.mapa('Normal', D); PS_ = np.where(np.abs(PS_).sum(-1, keepdims=True) < 1e-6, np.nan, PS_)
            np.savez_compressed(f'{D}/forma.npz', P=PS_, N=NS, arv=np.array([tuple(a)[:3] for a in fl.ARV], np.float32)); sys.exit()
        sc.cycles.samples = 40; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2; r.image_settings.file_format = 'PNG'; r.filepath = f'{D}/fundo.png'; bpy.ops.render.render(write_still=True)
    elif MODO == 'besouro':
        from besouro import Besouro; b = Besouro(); amb.clima('noite', o)
        for x in list(sc.objects):
            if x.name.startswith(('ceu', 'nuvem', 'bruma')): bpy.data.objects.remove(x)
        sc.cycles.samples = 10; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2; r.film_transparent = True; r.threads_mode = 'FIXED'; r.threads = 2; r.resolution_x = 1360   # mais largo que a tela: o bicho pode andar sem aparecer cortado
        parte, de = (int(x) for x in (sys.argv[3:5] or (0, 1)))
        L = [('parado', k, dict(f=k*.997, anda=.22, raiva=.45)) for k in range(9)]+[('corre', k, dict(f=k*.997, anda=1., raiva=1.)) for k in range(9)]+[('dor', k, dict(f=k*2, anda=.6, raiva=1.3, vira=(.10, -.07, .05)[k])) for k in range(3)]+[('voa', k, dict(f=k*3, anda=1.4, raiva=1.6-.3*k, vira=.35+.55*k)) for k in range(6)]
        for n, k, p in L[parte::de]: b.pose(pos=(BES[0], BES[1], BES[2]+(.05 if n == 'dor' else .75 if n == 'voa' else 0)), giro=GB, **p); r.filepath = f'{D}/{n}{k}.png'; os.path.exists(r.filepath) or bpy.ops.render.render(write_still=True)
        json.dump(dict(cabeca=tela((BES[0]+math.sin(GB)*1.3, BES[1]-math.cos(GB)*1.3, .55)), corpo=tela((BES[0], BES[1], .75)), chao=tela((BES[0], BES[1], 0))), open(f'{D}/pontos.json', 'w'))
    else:
        A, B = int(sys.argv[3]), int(sys.argv[4]); PS = int(sys.argv[5]) if len(sys.argv) > 5 else 1; a = M.lia(); r.film_transparent = True; r.threads_mode = 'FIXED'; r.threads = 1; sc.cycles.samples = 6; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; mo, pu, de = Mola(), Punhos(), Dedos(); PT = {}
        for t in M.LZ.values(): t.default_value = srgb('#b4bbe0')
        ant = None; tmp = f'{D}/_{A}.png'
        for f in range(B):
            p = respira(anima(Kf, f), f, .6); h = V(p['quadril']); v = h-ant if ant else V((0, 0, 0)); ant = h; p['pano'] = mo.passo(v); p = pu.passo(p, f == 0); p = de.passo(p, f, f == 0); p = pisca(p, f, (12, 90, 356))
            if f < A or (f-A) % PS: continue
            base = V(p['pos']); p['pos'] = tuple(V(LIA)+base); p['giro'] = .92; rap = any(x-5 <= f <= x+1 for x in (64, 131, 171, 227, 296)); N = 5 if rap else 1; ac = 0
            for k in range(N): # borra só nos golpes
                q = p if N == 1 else {**p, **{z: x for z, x in anima(Kf, f+(k/N-.4)*.7).items() if z.startswith(('mao', 'quadril', 'pe', 'incl', 'torce'))}}; a.pose(**q); r.filepath = tmp; bpy.ops.render.render(write_still=True); i = np.asarray(Image.open(tmp), float)/255; ac = ac+np.concatenate([i[..., :3]**2.2*i[..., 3:], i[..., 3:]], 2)
            ac /= N; al = ac[..., 3:]; Image.fromarray((np.concatenate([(ac[..., :3]/np.maximum(al, 1e-4)).clip(0, 1)**(1/2.2), al], 2)*255).astype('uint8')).save(f'{D}/{f:05d}.png'); bpy.context.view_layer.update(); R = a.raiz.matrix_world; m = [tela(R@(x[0].location+x[0].rotation_quaternion@V((0, 0, .08)))) for x in a.maos]; PT[f] = dict(maoE=m[0], maoD=m[1], peito=tela(R@a.L(0, -.08, .28)), cabeca=tela(R@a.cb.location), pe=tela(R@V((0, 0, -base.z))), quadril=tela(R@a.L(0, 0, 0)))
        os.remove(tmp); json.dump(PT, open(f'{D}/pontos_{A}.json', 'w'))
