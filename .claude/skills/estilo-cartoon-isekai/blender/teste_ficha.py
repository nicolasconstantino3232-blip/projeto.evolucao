"""FICHA DO PERSONAGEM: frente, 3/4, perfil, costas e dois closes. python teste_ficha.py <modulo>:<funcao> <saida.jpg> [vistas] [amostras]"""
import sys, os, importlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import modelo as M
from PIL import Image
limpar(); sc = bpy.context.scene; md, fn = sys.argv[1].split(':'); p = getattr(importlib.import_module(md), fn)(); vs = sys.argv[3] if len(sys.argv) > 3 else 'ABCDEF'; am = int(sys.argv[4]) if len(sys.argv) > 4 else 12
w = bpy.data.worlds.new('w'); sc.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#8fa7a0')
c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.rotation_euler = (math.radians(90), 0, 0); c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
r = sc.render; r.engine = 'CYCLES'; sc.view_settings.view_transform = 'Standard'; sc.cycles.samples = am; sc.cycles.use_denoising = False; sc.cycles.transparent_max_bounces = 24; sc.cycles.max_bounces = 0
P = dict(maoE=(-.205, -.06, .86), maoD=(.205, -.06, .86), dedosE=.35, dedosD=.35, cotE=(-1, .3, .1), cotD=(1, .3, .1), rosto=dict(boca='sorriso'))
V_ = dict(A=(P, 0), B=({**P, 'giro': .7, 'olhar': -.15, 'maoD': (.16, -.27, 1.18), 'cotD': (1, .3, -.6), 'dedosD': (0, 0, .95, .95, .9), 'rosto': dict(boca='riso')}, 0), C=({**P, 'giro': 1.5, 'peE': (-.078, .22, .03), 'bicoE': -.5, 'peD': (.078, -.18, 0), 'maoE': (-.2, -.2, .92), 'maoD': (.2, .16, .9)}, 0), D=({**P, 'giro': 3.14}, 0), E=({**P, 'giro': .45, 'rosto': dict(boca='sorriso', px=-.3)}, 1), F=({**P, 'giro': -.55, 'rosto': dict(boca='grito', olho=1.1, sobr=.8)}, 1))
I = []
for k in vs:
    q, z = V_[k]; p.pose(**q); o.location = (0, -6, 1.50 if z else .93); c.lens = 72 if not z else 215; r.resolution_x, r.resolution_y = (480, 1000) if not z else (900, 1000); r.filepath = sys.argv[2]+k+'.png'; bpy.ops.render.render(write_still=True); I.append(Image.open(r.filepath).convert('RGB')); os.remove(r.filepath)
t = Image.new('RGB', (sum(i.width for i in I), 1000)); x = 0
for i in I: t.paste(i, (x, 0)); x += i.width
t.save(sys.argv[2], quality=93)
