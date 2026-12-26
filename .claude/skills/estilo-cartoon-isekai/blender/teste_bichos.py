"""python teste_bichos.py <saida.png> <lobo|leao|aguia> [largura]  — vistas de lado, 3/4 e frente"""
import sys, time, bichos as B; from base import *
limpar(); sc = bpy.context.scene; t = time.time(); q = sys.argv[2]; L = int(sys.argv[3]) if len(sys.argv) > 3 else 1500; b = {'lobo': 'Lobo', 'leao': 'Leao', 'aguia': 'Aguia'}[q]; b = getattr(B, b)(); print('monta', round(time.time()-t, 1), sum(len(o.data.polygons) for o in b.objetos()))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#9cc0d8'); cd = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cd); sc.collection.objects.link(o); sc.camera = o; cd.type = 'ORTHO'; r = sc.render; r.engine = 'CYCLES'; r.resolution_x = L; r.resolution_y = L*3//5; k = sc.cycles; k.samples = 12; k.use_denoising = False; k.max_bounces = 0; r.threads_mode = 'FIXED'; r.threads = 4; sc.view_settings.view_transform = 'Standard'
import numpy as np; from PIL import Image; I = []; P0 = {'lobo': [dict(giro=math.pi/2, **B.parado()), dict(giro=math.pi/2, f=0, **B.galope(0)), dict(giro=.7, **B.galope(4)), dict(zoom=1, giro=.45, **B.parado(boca=.3))], 'leao': [dict(giro=math.pi/2, **B.parado()), dict(giro=.6, **B.parado(boca=.75, cab=.25)), dict(zoom=1, giro=.2, **B.parado()), dict(zoom=1, giro=.35, **B.parado(boca=.8, cab=.2))]}.get(q)
if q == 'aguia': P0 = [dict(giro=.6, plana=1., rola=.35), dict(giro=.5, bate=0.), dict(giro=.3, bate=.35), dict(zoom=1, giro=.9, bate=.1)]
if len(sys.argv) > 4: # ROSTO: só a cabeça, de quatro lados
    P0 = [dict(zoom=1, giro=g, **(B.parado(boca=b_, cab=.0) if q != 'aguia' else dict(plana=1.))) for g, b_ in ((.05, .05), (.6, .05), (math.pi/2, .4), (.45, .9 if q == 'leao' else .4))]
for i, p in enumerate(P0):
    z = p.pop('zoom', 0); b.pose(**p); t = time.time(); C = V((0, 0, .75)) if not z else None
    if q == 'aguia': C = V((0, 0, .05)) if not z else V((.30*math.sin(p['giro']), 0, .05))
    if z and q != 'aguia': h = b.D['cabeca']; g = p['giro']; C = V((h[0]*math.sin(g), -h[0]*math.cos(g), h[1]-.05))
    cd.ortho_scale = ({'aguia': 2.9}.get(q, 2.7)) if not z else (1.15 if q != 'aguia' else .62) if len(sys.argv) > 4 else 1.05; ALTO = .09 if len(sys.argv) > 4 else 0; o.location = C+V((0, -6, .5+ALTO)); o.rotation_euler = (math.radians(90-4.76), 0, 0); r.filepath = f'{sys.argv[1]}.{i}.png'; bpy.ops.render.render(write_still=True); I.append(np.asarray(Image.open(r.filepath).convert('RGB'))); print('quadro', round(time.time()-t, 1))
Image.fromarray(np.vstack([np.hstack(I[:2]), np.hstack(I[2:4])])).save(sys.argv[1])
