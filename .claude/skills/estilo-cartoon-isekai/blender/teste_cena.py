import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import modelo as M, floresta as fl
limpar(); sc = bpy.context.scene; t = time.time()
a = M.teo(); b = M.lia(); g = np.random.default_rng(1)
fl.montar(3, perto=[(1.75, 1.9, .52), (-2.1, 3.4, .42)])
fl.coracao(g, [(-1.0, -.75, .62, .5, .34, '#6fa02e'), (-1.25, -1.0, .34, .9, .30, '#2f6a2c'), (1.05, -.9, .40, -.6, .33, '#3f7a2c'), (1.3, -.6, .72, -.3, .30, '#8fb43a')], fl.mat_folha('coracao', .4, .10)); fl.nevoa('#6f8f9c', 6, 34)
a.pose(pos=(-.40, 0, fl.altura(-.40, 0)+.02), giro=.22, maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1), maoD=(.42, -.16, 1.25), palmaD=0, dedosD=.05, cotD=(1, .2, -.5), torce=-.06, cabeca=.06, rosto=dict(boca='riso', sobry=.4))
b.pose(pos=(.44, .10, fl.altura(.44, .1)+.02), giro=-.35, maoE=(-.02, -.17, 1.12), maoD=(.03, -.20, 1.05), cotE=(-1, .1, -.6), cotD=(1, .1, -.6), dedosE=.5, dedosD=.5, inclina=-.03, cabeca=-.07, rosto=dict(boca='traco', olho=.6, sobr=.5, px=-.8))
for t0 in M.LZ.values(): t0.default_value = srgb('#e4dcee')
w = bpy.data.worlds.new('w'); sc.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#6f8cc8'); w.node_tree.nodes['Background'].inputs[1].default_value = .55
def luz(tipo, nome, loc, rotc, e, cor, **k):
    l = bpy.data.lights.new(nome, tipo); l.energy = e; l.color = srgb(cor)[:3]; [setattr(l, x, y) for x, y in k.items()]; o = bpy.data.objects.new(nome, l); o.location = loc; o.rotation_euler = rotc; sc.collection.objects.link(o); return o
luz('SUN', 'sol', (0, 0, 0), (.75, -.55, 0), 2.6, '#ffe6c0', angle=.03); luz('AREA', 'frente', (-1.5, -5, 4), (.9, 0, -.3), 160, '#ffe9d2', size=3)
c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.location = (0, -4.7, 1.12); o.rotation_euler = (math.radians(89.5), 0, 0); c.lens = 32; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
r = sc.render; r.resolution_x, r.resolution_y = 720, 1280; r.filepath = sys.argv[1]; r.engine = 'CYCLES'; sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = 32; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 24; sc.cycles.max_bounces = 3
print('monta', time.time()-t); t = time.time(); bpy.ops.render.render(write_still=True); print('render', time.time()-t)
