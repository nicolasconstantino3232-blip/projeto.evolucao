"""CORRIDA DE LADO NA FLORESTA em duas camadas (rápido e com borrão certo em cada uma):
python cena_corrida.py fundo <pasta> <começo> <fim> [passo]   floresta com borrão da câmera
python cena_corrida.py gente <pasta> <começo> <fim> [passo]   personagem com 9 subquadros: borra só o que se mexe no corpo
python cena_corrida.py junta <fundo> <gente> <saída>"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image
lin = lambda x: (np.asarray(x, float)/255)**2.2
if sys.argv[1] == 'junta':
    F, G, S = sys.argv[2:5]; os.makedirs(S, exist_ok=True)
    for n in sorted(os.listdir(G)):
        if not os.path.exists(f'{F}/{n[:5]}.jpg'): continue
        b = lin(Image.open(f'{F}/{n[:5]}.jpg').convert('RGB').resize((540, 960), 3)); yy = np.linspace(0, 1, 960)[:, None, None]; b = b*(1-.62*np.clip((yy-.72)/.28, 0, 1)**1.3)*(1-.30*np.clip(.5-yy, 0, 1))*np.array([1.04, .97, .92]); b = b**1.10; g = np.load(f'{G}/{n}')['a'].astype(float); Image.fromarray(((b*(1-g[..., 3:])+g[..., :3]).clip(0, 1)**(1/2.2)*255).astype('uint8')).save(f'{S}/{n[:5]}.jpg', quality=95)
    sys.exit()
from base import *; import modelo as M, floresta as fl; from movimento import *
MODO, D, A, B = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); PASSO = int(sys.argv[5]) if len(sys.argv) > 5 else 1; OBT = .55; X0 = 5.; os.makedirs(D, exist_ok=True)
limpar(); sc = bpy.context.scene; t0 = time.time(); xis = lambda g: X0-g*VEL_CORRIDA*.97
def camera(g): return (xis(g)+.06+.03*math.sin(g*.05), -4.3, 1.02+.012*math.sin(g*1.256)), (math.radians(89.6), 0, .004*math.sin(g*.63))
c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; c.lens = 36; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 540, 960; sc.view_settings.view_transform = 'Standard'; r.use_persistent_data = True; r.threads_mode = 'FIXED'; sc.cycles.transparent_max_bounces = 16
w = bpy.data.worlds.new('w'); sc.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#6f8cc8'); w.node_tree.nodes['Background'].inputs[1].default_value = .5
if MODO == 'fundo':
    fl.montar(11, folhas_n=30000, livre=0, largura=2., area=(-13, 9, -2.6, 13)); fl.nevoa('#4f6494', 4.5, 24); r.threads = 3; r.resolution_x, r.resolution_y = 450, 800; sc.cycles.samples = 5; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 1; r.use_motion_blur = True; r.motion_blur_shutter = OBT; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95
    def luz(tipo, loc, rotc, e, cor, pai=None, **k): l = bpy.data.lights.new(tipo, tipo); l.energy = e; l.color = srgb(cor)[:3]; [setattr(l, x, y) for x, y in k.items()]; q = bpy.data.objects.new(tipo, l); q.location = loc; q.rotation_euler = rotc; sc.collection.objects.link(q); q.parent = pai
    luz('SUN', (0, 0, 0), (.75, -.55, 0), 2.4, '#ffe2b8', angle=.03); luz('AREA', (-1.5, .4, 2.4), (.9, 0, -.3), 150, '#ffe9d2', o, size=3)
    q = No('contato'); u = q.n('ShaderNodeVectorMath', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, operation='LENGTH').outputs['Value']; m = q.fim(q.n('ShaderNodeMixShader', {0: q.conta('MULTIPLY', q.conta('SUBTRACT', 1., u, use_clamp=True), .8), 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: srgb('#120a12')}).outputs[0]}).outputs[0]); an = np.linspace(0, 6.283, 40)[:-1]; so = malha('contato', [(0, 0, 0)]+[(math.cos(x)*.62, math.sin(x)*.26, 0) for x in an], [(0, 1+i, 1+(i+1) % 39) for i in range(39)], m, [(0, 0)]+[(math.cos(x), math.sin(x)) for x in an])
    for f in range(A-1, B+2):
        l, e = camera(f); o.location = l; o.rotation_euler = e; so.location = (xis(f), 0, .13); s = 1-.25*math.cos(f*1.256); so.scale = (s, s, 1)
        for x, k in ((o, 'location'), (o, 'rotation_euler'), (so, 'location'), (so, 'scale')): x.keyframe_insert(k, frame=f)
    for x in sc.objects:
        if x.type == 'MESH': x.cycles.use_motion_blur = False   # só a câmera borra:
    print('monta', time.time()-t0, flush=True)
    for f in range(A, B, PASSO): t0 = time.time(); sc.frame_set(f); r.filepath = f'{D}/{f:05d}.jpg'; bpy.ops.render.render(write_still=True); print(f, time.time()-t0, flush=True)
else:
    a = M.teo(); r.film_transparent = True; r.threads = 1; sc.cycles.samples = 4; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; tmp = f'{D}/../sub{A}.png'; SUB = 9; mo = Mola()
    for t in M.LZ.values(): t.default_value = srgb('#d9cfe2')
    for f in range(B):
        pn = mo.passo((0, -.055-.01*math.sin(f*1.256), .02*math.cos(f*1.256)))
        if f < A or (f-A) % PASSO: continue
        ac = 0
        for k in range(SUB):
            g = f+.36*(k/SUB-.5+.5/SUB); R = dict(boca='o' if (f//10) % 2 == 0 else 'dentes', olho=1.1, sobr=-.6, sobry=.4); a.pose(**{**corre(g, R), 'pos': (xis(g), 0, .055), 'giro': -1.32, 'pano': pn}); o.location, o.rotation_euler = camera(g); r.filepath = tmp; bpy.ops.render.render(write_still=True); i = Image.open(tmp); al = np.asarray(i, float)[..., 3:]/255; ac = ac+np.concatenate([lin(i.convert('RGB'))*al, al], 2)
        np.savez_compressed(f'{D}/{f:05d}.npz', a=(ac/SUB).astype(np.float16))
    os.remove(tmp)
