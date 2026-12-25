"""python quadros.py <pasta> [lista de quadros] [rapido]: desenha os 12 quadros do storyboard"""
import sys, os, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'blender'))
from base import *; import modelo as M, floresta as fl, ambiente as amb; from besouro import Besouro; from movimento import *
D = sys.argv[1]; Q = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else range(1, 13); RAP = 'rapido' in sys.argv; os.makedirs(D, exist_ok=True)
limpar(); sc = bpy.context.scene; teo, lia, bes = M.teo(), M.lia(), Besouro(); A = lambda x, y: fl.altura(x, y)+.03
if RAP: q = No('c'); malha('c', [(-20, -9, 0), (20, -9, 0), (20, 30, 0), (-20, 30, 0)], [(0, 1, 2, 3)], q.fim(q.n('ShaderNodeEmission', {0: srgb('#4a5a54')}).outputs[0])); mt_ = M.chapado('tora', '#7a5140', None, '#a9a0b4'); mr_ = M.chapado('pedra', '#7f8088', None, '#a9a0b4')
else: fl.montar(3, perto=[(2.3, 1.9, .52), (-2.4, 3.4, .42)], folhas_n=30000, denso=.7, ceu_=False, clareira=9.); from texturas import textura; mt_ = fl.mat_casca(5); mr_ = textura('rocha', 2, 1.1)
c = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', c); sc.collection.objects.link(cam); sc.camera = cam; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
c.lens = 24; CLIMA = os.environ.get('CLIMA', 'tarde'); amb.clima(CLIMA, cam)
def camera(de, para, lente, rola=0.): cam.location = de; q = (V(para)-V(de)).to_track_quat('-Z', 'Y'); cam.rotation_euler = (q.to_matrix()@Matrix.Rotation(rola, 3, 'Z')).to_euler(); c.lens = lente
tora = M.Tabua('tora', mt_, None, 40, 30, 2.1, 0); pedra = None
def esfera_pedra():
    g = np.random.default_rng(2); vs = []; 
    for i in range(13):
        for j in range(18): a, b = math.pi*i/12, 2*math.pi*j/18; r = 1+.12*math.sin(b*3+i)+.08*math.cos(a*5+j); vs.append((math.sin(a)*math.cos(b)*r*.30, math.sin(a)*math.sin(b)*r*.26, math.cos(a)*r*.26))
    return malha('pedra', vs, [(i*18+j, (i+1)*18+j, (i+1)*18+(j+1) % 18, i*18+(j+1) % 18) for i in range(12) for j in range(18)], mr_)
pedra = esfera_pedra(); LONGE = (60, 0, 0); MA = MAO
def limpa():
    for o in (teo.raiz, lia.raiz, bes.raiz, tora.o, pedra): o.location = LONGE; o.rotation_euler = (0, 0, 0)
    pedra.scale = (1, 1, 1)
def alav(x, y, ang, comp=2.6, curto=.45): # apoio na pedra; lado longo para -x
    pedra.location = (x, y, A(x, y)+.14); p = V((x, y, A(x, y)+.42)); d = V((-math.cos(ang), 0, math.sin(ang))); tora.o.location = (0, 0, 0); tora.mover([p-d*curto, p, p+d*comp*.5, p+d*comp], [(.085, .085), (.10, .10), (.09, .09), (.075, .075)], (0, -1, 0), .9); return p+d*comp
def q1():
    camera((-.1, -4.0, .75), (.05, 0, 1.02), 30, .05); p = corre(6.4, dict(boca='grito', olho=1.15, sobr=-.7, sobry=.6), camera=.0); lia.pose(**{**p, 'pos': (-.25, -.9, A(0, -.9)), 'giro': .12, 'olhar': .1}); bes.pose(3, (.45, 2.6, .05), .12)
def q2():
    camera((.1, -.35, 3.6), (.05, .15, 0), 34, .12); lia.pose(quadril=(0, 0, .885), maoE=(-.46, .02, 1.42), maoD=(.44, -.02, .98), cotE=(-1, .2, 0), cotD=(1, .2, 0), dedosE=MA['solta'], dedosD=MA['solta'], abreE=.5, peE=(-.16, 0, 0), peD=(.20, -.02, 0), cabeca=.12, rosto=dict(olho=.1, boca='o')); lia.raiz.rotation_euler = (-1.5708, 0, 0); lia.raiz.location = (0, -.75, .20)
def q3():
    camera((.14, -2.9, 1.42), (.14, 0, 1.30), 42); lia.pose(pos=(0, 0, A(0, 0)), giro=.12, maoD=(.30, -.34, 1.26), cotD=(.6, .3, -1), dedosD=MA['aberta'], abreD=.8, maoE=(-.22, -.10, .84), queixo=-.02, olhar=.28, cabeca=-.06, rosto=dict(boca='o', olho=1.15, px=.8, sobry=.8))
def q4():
    camera((.02, -4.9, 1.15), (.02, 0, 1.02), 32); lia.pose(pos=(-.50, 0, A(-.5, 0)), giro=.45, quadril=(-.03, .05, .86), inclina=-.14, maoE=(-.34, -.28, 1.22), maoD=(.30, -.30, 1.25), cotE=(-1, .2, -.6), cotD=(1, .2, -.6), dedosE=MA['aberta'], dedosD=MA['aberta'], abreE=1, abreD=1, peD=(.16, .10, 0), rosto=dict(boca='grito', olho=1.2, sobry=1)); teo.pose(pos=(.62, .25, A(.62, .25)), giro=-.42, tomba=-.16, maoE=(-.36, -.16, 1.42), dedosE=MA['aberta'], abreE=.9, cotE=(-1, .3, -.8), maoD=(.155, -.105, .895), dedosD=.45, cotD=(1, .15, .1), rosto=dict(boca='riso', sobry=.6))
def q5():
    camera((0, -3.9, 2.3), (0, .1, .66), 31); g = A(0, -.35); pedra.location = (.10, -.35, g+.03); pedra.scale = (.28,)*3; tora.o.location = (0, 0, 0); tora.mover([(.26, -.35, g+.10), (.10, -.35, g+.125), (-.12, -.35, g+.15), (-.34, -.35, g+.18)], [(.02, .02)]*4, (0, -1, 0), .5); teo.pose(pos=(.50, .30, A(.5, .3)), giro=-.55, quadril=(0, .05, .70), inclina=.42, maoE=(-.10, -.52, .62), dedosE=MA['aponta'], cotE=(-1, .3, .3), maoD=(.20, -.16, .72), dedosD=.5, rosto=dict(boca='fala', sobr=.4, py=-.8)); lia.pose(pos=(-.55, .45, A(-.55, .45)), giro=.45, inclina=.22, maoE=(-.17, -.20, .80), maoD=(.17, -.20, .80), dedosE=.5, dedosD=.5, queixo=.15, rosto=dict(boca='o', olho=1.1, py=-.9, sobr=-.6))
def q6():
    camera((.12, -1.9, 1.50), (.22, 0, 1.45), 44, -.06); lia.pose(pos=(.02, 0, A(0, 0)), giro=.15, olhar=.25, maoE=(-.2, -.1, .84), rosto=dict(boca='dentes', olho=1.2, sobr=-1, sobry=.8, px=1)); bes.pose(2, (1.42, 7.4, .05), -.15)
def q7():
    camera((-.6, -4.1, .35), (.22, .3, 1.0), 27, .08); bes.pose(1, (.1, 1.1, .08), .32)
def q8():
    camera((.25, -5.4, 1.05), (.25, 0, 1.0), 31); p = corre(5.3, dict(boca='dentes', olho=1.1, sobr=-.6, sobry=.4)); lia.pose(**{**p, 'pos': (-.30, .1, A(-.3, .1)), 'giro': -1.32}); bes.pose(5, (1.75, 1.0, .05), -1.25)
def q9():
    camera((-.9, -5.2, 1.15), (.12, .2, .95), 32, -.05); lia.pose(pos=(-.55, -.25, A(-.5, -.2)), giro=1.75, quadril=(-.03, .04, .87), inclina=-.28, torce=-.6, peD=(.04, -.74, .82), bicoD=-.5, virapD=0, maoE=(-.34, .16, 1.10), maoD=(.42, .16, .98), dedosE=MA['garra'], dedosD=MA['garra'], olhar=-.7, rosto=dict(modo='x', boca='dentes')); bes.pose(0, (1.45, .25, .05), -1.45)
def q10():
    camera((.05, -5.0, 1.45), (.05, 0, .92), 31); f = alav(.16, .9, .20, 1.7, .6); teo.pose(pos=(.72, .1, A(.7, .1)), giro=-.4, maoE=(-.20, -.30, 1.36), dedosE=MA['aberta'], cotE=(-1, .3, -.8), rosto=dict(boca='o', olho=1.2, sobry=.8)); lia.pose(pos=(-.50, -.2, A(-.5, -.2)), giro=.10, maoD=(.36, -.24, 1.42), cotD=(.6, .3, -1), dedosD=MA['aponta'], maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1), cabeca=-.08, rosto=dict(boca='riso', sobr=.5, sobry=.5))
def q11():
    camera((-.15, -6.2, .8), (-.10, .2, 1.30), 25, .07); f = alav(.10, .2, -.16, 1.35, .7); bes.pose(0, (.22, .75, 1.85), .5, .75, .3); lia.pose(pos=(f.x+.12, .15, f.z-.72), giro=.75, quadril=(0, .05, .66), inclina=.35, peE=(-.12, .02, .06), peD=(.13, -.10, .06), maoE=(-.52, -.05, 1.25), maoD=(.50, -.10, 1.28), cotE=(-1, -.2, 0), cotD=(1, -.2, 0), dedosE=1., dedosD=1., rosto=dict(boca='grito', sobr=1))
def q12():
    camera((0, -5.4, 1.15), (0, .4, 1.05), 31); bes.pose(2, (.10, 2.6, 1.40), -.7, 3.14159, .8); lia.pose(pos=(-.55, -.2, A(-.5, -.2)), giro=.3, maoD=(.10, -.34, 1.20), palmaD=3.14, cotD=(1, .2, -.35), dedosD=MA['joinha'], maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1), rosto=dict(modo='feliz', boca='riso')); teo.pose(pos=(.42, -.3, A(.4, -.3)), giro=-.2, olhar=-.6, maoE=(-.30, -.28, 1.30), maoD=(.30, -.28, 1.30), cotE=(-1, .2, -.6), cotD=(1, .2, -.6), dedosE=MA['garra'], dedosD=MA['garra'], rosto=dict(boca='grito', olho=1.2, sobr=-.8, sobry=.9, py=.8))
r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = (360, 640) if RAP else (540, 960); sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = 6 if RAP else 14; sc.cycles.use_denoising = not RAP; sc.cycles.transparent_max_bounces = 16; sc.cycles.max_bounces = 0 if RAP else 2; r.use_persistent_data = True; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95
for n in Q:
    t = time.time(); amb.vento(n*90); limpa(); globals()['q%d' % n]()
    for x in M.LZ.values(): x.default_value = srgb(amb.CLIMAS[CLIMA]['pele'])
    r.filepath = f'{D}/{n:02d}.jpg'; bpy.ops.render.render(write_still=True); print('quadro', n, time.time()-t, flush=True)
