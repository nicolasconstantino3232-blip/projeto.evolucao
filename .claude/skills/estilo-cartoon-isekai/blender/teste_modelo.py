import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import modelo as M
limpar(); sc = bpy.context.scene; t = time.time()
def lenco(s, C, E, mt):
    a = M.Peca('len', M.chapado('len', '#b5382f', None, '#c9aab8'), mt, 40, 16, 2.6, .0034, E); b = M.Peca('lenp', M.chapado('lenp', '#a02f30', None, '#c9aab8'), mt, 14, 16, 3, .0034, E)
    def f(p): a.mover([s.L(.078*math.sin(q), -.068*math.cos(q)-.006, .470-.016*math.cos(q)) for q in np.linspace(0, 2*math.pi, 21)], [(.022, .022), (.027, .024), (.022, .022)], (0, 0, 1), 1); o = s.L(.028, -.085, .452); b.mover([o, o+s.Q@V((.012, -.012, -.05)), o+s.Q@V((.022, -.006, -.12))], [(.018, .010), (.030, .008), (.036, .006)], s.Q@V((0, -1, 0)), .8)
    return f
p = M.Personagem('teo', pele='#a86f47', sombra='#dcc0ba', cabelo='#3b1420', risco='#86505a', saia=M.saia_pontas(), cinto='#5a3a2c', cab=dict(semente=7, alto=(.10, 0), ondas=(10, .22), franja=.38), extra=lenco)
P = dict(maoE=(-.155, -.105, .895), maoD=(.155, -.105, .895), dedosE=.45, dedosD=.45, cotE=(-1, .15, .1), cotD=(1, .15, .1), rosto=dict(modo='feliz'))
if len(sys.argv) > 2 and sys.argv[2] == 'giro': pass
p.pose(**P); w = bpy.data.worlds.new('w'); sc.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#6d7f78')
c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.location = (0, -6, .90); o.rotation_euler = (math.radians(90), 0, 0); c.type = 'PERSP'; c.lens = 72; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
r = sc.render; r.engine = 'CYCLES'; sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = 24; sc.cycles.use_denoising = False; sc.cycles.transparent_max_bounces = 24; sc.cycles.max_bounces = 0; r.resolution_x, r.resolution_y = 460, 1020
L = {'a': P, 'b': {**P, 'giro': .75, 'olhar': -.25, 'rosto': dict(olho=1, boca='fala')}, 'c': dict(giro=1.45, rosto=dict(sobr=.8, boca='dentes', olho=.6), maoE=(-.2, -.2, .9), maoD=(.2, -.2, .95), inclina=.18), 'd': dict(giro=3.14)}
for k, q in L.items(): p.pose(**q); r.filepath = sys.argv[1]+k+'.png'; bpy.ops.render.render(write_still=True)
print('tempo', time.time()-t)
