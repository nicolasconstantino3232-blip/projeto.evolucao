"""python teste_movimento.py <pasta> <começo> <fim>: fala com gesto, corrida, chute e pulo, em fundo liso"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import modelo as M; from movimento import *
D, A, B = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); PASSO = int(sys.argv[4]) if len(sys.argv) > 4 else 1
cint = dict(maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1))
F0 = [(0, dict(quadril=(.02, 0, .88), maoE=(-.26, -.04, .83), maoD=(.26, -.04, .83), rosto=dict(boca='traco')), 'calma'),
 (12, dict(quadril=(.045, 0, .855), tomba=-.05, torce=.12, maoD=(.24, -.10, .90), rosto=dict(boca='traco', sobry=.3)), 'calma'),
 (24, dict(quadril=(-.03, 0, .885), tomba=.07, torce=-.16, maoD=(.40, -.20, 1.30), dedosD=0., palmaD=-.2, cotD=(1, .3, -.8), cabeca=-.09, rosto=dict(boca='fala', sobry=.6)), 'passa'),
 (44, dict(maoD=(.32, -.26, 1.22), dedosD=.15, rosto=dict(boca='fala', sobry=.3)), 'calma'),
 (58, dict(quadril=(.04, 0, .87), tomba=-.07, torce=.18, maoE=(-.30, -.30, 1.10), maoD=(.24, -.32, 1.02), palmaE=.9, palmaD=-.9, dedosE=.05, dedosD=.05, cotE=(-1, .3, -.8), cabeca=.10, rosto=dict(boca='riso', sobr=.3)), 'passa'),
 (78, dict(**cint, quadril=(-.03, 0, .885), tomba=.04, torce=-.05, maoD=(.155, -.105, .895), palmaE=0., palmaD=0., dedosD=.45, cotD=(1, .15, .1), cabeca=-.05, queixo=-.06, rosto=dict(modo='feliz')), 'passa'), (96, {}, 'calma')]
CH = [(0, dict(quadril=(0, 0, .87), torce=.25, peE=(-.09, -.10, 0), peD=(.10, .16, 0), maoE=(-.17, -.30, 1.18), maoD=(.15, -.24, 1.12), dedosE=.95, dedosD=.95, cotE=(-1, .2, -.6), cotD=(1, .2, -.6), rosto=dict(sobr=.8, boca='traco', olho=.7)), 'calma'),
 (24, dict(quadril=(.05, .10, .74), torce=.75, inclina=.22, peD=(.13, .34, .02), bicoD=.6, maoE=(-.10, -.34, 1.02), maoD=(.30, .12, .98), queixo=-.1, rosto=dict(sobr=1, boca='dentes', olho=.6)), 'calma'),
 (30, dict(quadril=(-.03, -.10, .90), torce=-.85, inclina=-.30, tomba=.12, virapE=-1.0, peD=(.04, -.86, 1.18), bicoD=-.7, virapD=0, maoE=(-.36, .20, 1.12), maoD=(.42, .16, .96), rosto=dict(sobr=1, boca='grito', olho=1.1)), 'bate'),
 (36, dict(peD=(-.06, -.80, 1.24), torce=-1.0), 'solta'),
 (50, dict(quadril=(-.01, -.06, .80), torce=-.35, inclina=.10, tomba=0., peD=(.12, -.30, 0), bicoD=0., virapE=-.4, virapD=.2, maoE=(-.22, -.22, 1.02), maoD=(.28, -.12, .95)), 'calma'),
 (66, dict(quadril=(0, -.13, .87), torce=.05, inclina=0., rosto=dict(sobr=.6, boca='sorriso', olho=.7)), 'passa'), (80, {}, 'calma')]
PU = [(0, dict(rosto=dict(boca='traco')), 'calma'), (14, dict(quadril=(0, .06, .60), inclina=.55, maoE=(-.25, .36, .80), maoD=(.25, .36, .80), cotE=(-1, .6, .2), cotD=(1, .6, .2), queixo=-.35, rosto=dict(sobr=.6, boca='dentes', olho=.7)), 'calma'),
 (20, dict(quadril=(0, -.02, 1.05), inclina=-.05, peE=(-.07, .03, .13), peD=(.07, .03, .13), bicoE=.9, bicoD=.9, maoE=(-.26, -.12, 1.86), maoD=(.26, -.12, 1.86), cotE=(-1, -.3, 0), cotD=(1, -.3, 0), dedosE=0., dedosD=0., queixo=-.1, rosto=dict(boca='riso', olho=1.1, sobry=.8)), 'bate'),
 (28, dict(quadril=(0, 0, 1.36), maoE=(-.34, -.08, 2.18), maoD=(.34, -.08, 2.18), peE=(-.09, .22, .82), peD=(.09, -.12, .78), inclina=.08), 'solta'), (36, dict(quadril=(0, 0, 1.08), peE=(-.10, .03, .18), peD=(.10, -.06, .18), bicoE=.3, bicoD=.3, maoE=(-.46, -.1, 1.62), maoD=(.46, -.1, 1.62)), 'bate'),
 (39, dict(quadril=(0, .02, .84), peE=(-.10, 0, 0), peD=(.10, -.04, 0), bicoE=0., bicoD=0.), 'calma'), (43, dict(quadril=(0, .07, .60), inclina=.45, maoE=(-.36, -.16, .74), maoD=(.36, -.16, .74), queixo=-.2, rosto=dict(modo='x', boca='dentes')), 'solta'),
 (58, dict(quadril=(0, 0, .885), inclina=0., queixo=0., maoE=(-.27, -.03, .84), maoD=(.27, -.03, .84), rosto=dict(boca='sorriso')), 'passa'), (72, {}, 'calma')]
_d = dict(quadril=(0, 0, .885), maoD=(.40, -.22, 1.30), cotD=(.5, .3, -1), maoE=(-.22, -.05, .84), dedosD=MAO['punho'], dedosE=MAO['solta'], rosto=dict(boca='traco'))
DE = [(0, _d, 'calma')]+[(q, dict(dedosD=MAO[n], abreD=a, maoD=(.40, -.22, 1.30+z), rosto=dict(boca=b, sobry=.3)), 'solta') for q, n, a, z, b in ((10, 'um', 0, .012, 'o'), (22, 'dois', .9, .018, 'fala'), (34, 'tres', .8, .022, 'riso'), (46, 'quatro', .7, .026, 'fala'), (58, 'cinco', 1, .034, 'riso'))]+[
 (80, dict(dedosD=MAO['punho'], abreD=0, rosto=dict(boca='dentes', sobr=.6)), 'calma'), (96, dict(dedosD=MAO['joinha'], maoD=(.13, -.34, 1.20), palmaD=3.14, cotD=(1, .2, -.35), rosto=dict(modo='feliz')), 'passa'), (112, {}, 'calma'), (124, dict(dedosD=MAO['aponta'], maoD=(.38, -.26, 1.31), palmaD=0., cotD=(.5, .3, -1), rosto=dict(boca='riso', sobry=.4)), 'passa'), (142, dict(dedosD=MAO['aberta'], abreD=.8, maoD=(.41, -.22, 1.32)), 'passa'), (150, {}, 'calma')]
def cena(f):
    """devolve (quem, pose, giro da câmera, x do mundo)"""
    if f < 96:
        p = respira(anima(F0, f), f); r = dict(p['rosto'])
        if 24 <= f < 76: r['boca'] = fala(f)
        return 'lia', pisca({**p, 'rosto': r, 'giro': -.18}, f, (8, 52)), 0
    if f < 156: g = f-96; return 'teo', {**corre(g), 'giro': -1.25+.55*suave((g-20)/35)}, g
    if f < 236: g = f-156; return 'lia', {**respira(anima(CH, g), g, .6), 'giro': -1.05}, 0
    if f >= 308:
        g = f-308; p = respira(anima(DE, g), g, .6)
        if 62 <= g < 80: p['dedosD'] = tuple(max(0, .75*math.sin((g-62)*.42-k*.55)) if (g-62)*.42 > k*.55 else 0 for k in (3, 2, 1, 0))+(0.,)  # onda de dedos
        return 'lia', {**pisca(p, g, (30, 88)), 'giro': -.10}, 0
    g = f-236; return 'teo', {**respira(anima(PU, g), g, .5), 'giro': .35}, 0
FIM = 464
if __name__ == '__main__':
    limpar(); sc = bpy.context.scene; P = dict(teo=M.teo(), lia=M.lia()); mo = {k: Mola() for k in P}; pu = {k: Punhos() for k in P}; de = {k: Dedos() for k in P}; ant = {}
    w = bpy.data.worlds.new('w'); sc.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#6d7f78'); q = No('chao'); m = q.fim(q.n('ShaderNodeEmission', {0: srgb('#5a6b64')}).outputs[0]); malha('chao', [(-9, -4, 0), (9, -4, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], m)
    q = No('risca'); m = q.fim(q.n('ShaderNodeEmission', {0: srgb('#80938b')}).outputs[0]); ri = [malha('r%d' % i, [(-.03, -4, .002), (.03, -4, .002), (.03, 9, .002), (-.03, 9, .002)], [(0, 1, 2, 3)], m) for i in range(14)]; q = No('som'); m = q.fim(q.n('ShaderNodeEmission', {0: srgb('#3f4d49')}).outputs[0]); so = malha('sombra', [(math.cos(a)*.27, math.sin(a)*.13, .004) for a in np.linspace(0, 6.283, 40)[:-1]], [tuple(range(39))], m)
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.location = (0, -6.4, 1.05); o.rotation_euler = (math.radians(89.3), 0, 0); c.lens = 58; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
    r = sc.render; r.engine = 'CYCLES'; sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = 12; sc.cycles.use_denoising = False; sc.cycles.transparent_max_bounces = 16; sc.cycles.max_bounces = 0; r.resolution_x, r.resolution_y = 540, 960; r.threads_mode = 'FIXED'; r.threads = 1; r.use_persistent_data = True; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 93; os.makedirs(D, exist_ok=True)
    for f in range(0, B):
        k, p, corr = cena(f); h = V(p['quadril']); v = (h-ant[k][1]) if k in ant and ant[k][0] == f-1 else V((0, 0, 0)); ant[k] = (f, h)
        if corr: v = v+V((0, -.06, 0))
        p['pano'] = mo[k].passo(v); p = pu[k].passo(p, v.length == 0 and f in (0, 96, 156, 236, 308)); p = de[k].passo(p, f, f in (0, 96, 156, 236, 308))
        if f < A or (f-A) % PASSO: continue
        for n, x in P.items(): x.raiz.location = (0, 0, 0) if n == k else (50, 0, 0)
        P[k].pose(**p)
        for n, x in P.items():
            if n != k: x.raiz.location = (50, 0, 0)
        an = p['giro']; dx = -corr*VEL_CORRIDA if corr else 0
        for i, z in enumerate(ri): z.location.x = (i*1.2+dx) % 16.8-8.4
        a = Matrix.Rotation(an, 3, 'Z')@V((h.x, h.y, 0)); so.location = (a.x, a.y, 0); s = lim(1.25-(h.z-.85)*.9, .45, 1.2); so.scale = (s, s, 1)
        perto = f >= 308; o.location = (.17, -6.4, 1.38) if perto else (0, -6.4, 1.05); o.rotation_euler = (math.radians(90 if perto else 89.3), 0, 0); c.lens = 140 if perto else 54
        r.filepath = f'{D}/{f:05d}.jpg'; bpy.ops.render.render(write_still=True)
