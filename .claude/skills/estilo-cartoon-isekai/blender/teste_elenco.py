import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import elenco
limpar(); sc = bpy.context.scene; a = elenco.teo(); b = elenco.bras()
a.pose(pos=(-.42, 0, 0), giro=.25, maoE=(-.42, -.16, 1.18), dedosE=.05, palmaE=.4, maoD=(.20, -.08, .84), dedosD=.7, cotD=(1, .1, 0), peD=(.13, -.02, 0), torce=-.08, cabeca=.07, rosto=dict(boca='riso', olho=1.05, sobry=.3))
b.pose(pos=(.46, .15, 0), giro=-.4, quadril=(0, 0, .82), maoE=(-.36, -.1, .8), maoD=(.3, -.22, 1.02), dedosD=.9, rosto=dict(boca='traco', olho=.7, sobr=.6))
q = No('chao'); m = q.fim(q.n('ShaderNodeBsdfDiffuse', {0: srgb('#5b6a86')}).outputs[0]); malha('chao', [(-9, -9, 0), (9, -9, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], m)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#7d92b8'); w.node_tree.nodes['Background'].inputs[1].default_value = .7
l = bpy.data.lights.new('s', 'SUN'); l.energy = 2.2; l.angle = .1; o = bpy.data.objects.new('s', l); o.rotation_euler = (.8, -.35, 0); sc.collection.objects.link(o)
c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.location = (0, -5.2, 1.15); o.rotation_euler = (math.radians(87.5), 0, 0); c.lens = 62; c.sensor_fit = 'HORIZONTAL'; c.sensor_width = 24
r = sc.render; r.resolution_x, r.resolution_y = 720, 900; r.filepath = sys.argv[1]; r.engine = sys.argv[2] if len(sys.argv) > 2 else 'CYCLES'; sc.view_settings.view_transform = 'Standard'
if r.engine == 'CYCLES': sc.cycles.samples = 24; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 16; sc.cycles.max_bounces = 3
t = time.time(); bpy.ops.render.render(write_still=True); print('render', time.time()-t)
