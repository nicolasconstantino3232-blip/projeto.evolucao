"""python teste_corrida.py <pasta>: ciclo de 10 quadros de lado, para comparar com a referência"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import modelo as M; from movimento import *
D = sys.argv[1]; os.makedirs(D, exist_ok=True); limpar(); sc = bpy.context.scene; b = M.teo(); w = bpy.data.worlds.new('w'); sc.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#6d7f78')
q = No('chao'); m = q.fim(q.n('ShaderNodeEmission', {0: srgb('#5a6b64')}).outputs[0]); malha('chao', [(-9, -4, 0), (9, -4, 0), (9, 9, 0), (-9, 9, 0)], [(0, 1, 2, 3)], m)
c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.location = (0, -6.4, .95); o.rotation_euler = (math.radians(90), 0, 0); c.lens = 80; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
r = sc.render; r.engine = 'CYCLES'; sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = 12; sc.cycles.use_denoising = False; sc.cycles.transparent_max_bounces = 16; sc.cycles.max_bounces = 0; r.resolution_x, r.resolution_y = 550, 830; r.image_settings.file_format = 'JPEG'
for f in range(10): b.pose(**{**corre(f), 'giro': -1.32, 'pano': (0, .08, .02)}); r.filepath = f'{D}/{f:02d}.jpg'; bpy.ops.render.render(write_still=True)
