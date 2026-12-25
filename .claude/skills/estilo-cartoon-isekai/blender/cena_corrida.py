"""CORRIDA DE LADO NA FLORESTA em duas camadas (rápido e com borrão certo em cada uma). CLIMA = tarde | noite | dia
python cena_corrida.py gente <pasta> <começo> <fim> <clima>          personagem, folhas voando e pó, com 9 subquadros
python cena_corrida.py fundo <pasta> <começo> <fim> <clima> <gente>  floresta; a gente entra como cartão que só faz sombra e reflexo
python cena_corrida.py junta <fundo> <gente> <saída> <clima>         junta: raios, brilho, luz de borda e cor"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np; from PIL import Image
lin = lambda x: (np.asarray(x, float)/255)**2.2
GRADE = {'tarde': ((1.05, .98, .90), 1.05, .50, .85), 'noite': ((.90, .98, 1.12), 1.04, .55, .55), 'dia': ((1.0, 1.0, .98), 1.04, .40, .26)}   # cor, contraste, canto escuro, raios
if sys.argv[1] == 'junta':
    import cv2; from posicoes import SOL
    F, G, S, C = sys.argv[2:6]; os.makedirs(S, exist_ok=True); cor, con, vin, ra = GRADE[C]; (sx, sy), rs, borda = SOL[C]; H, W = 960, 540; borda = np.array(borda); yy, xx = np.mgrid[0:H, 0:W]; d = np.hypot(xx-sx*W, yy-sy*H)/W; perto = np.clip(1-d/.42, 0, 1)[..., None]; canto = 1-vin*np.clip(np.hypot((xx/W-.5)*1.15, (yy/H-.47)*1.05)-.34, 0, 1)[..., None]*1.5
    for n in sorted(x for x in os.listdir(G) if x.endswith('.npz')):
        if not os.path.exists(f'{F}/{n[:5]}.jpg'): continue
        b = lin(Image.open(f'{F}/{n[:5]}.jpg').convert('RGB').resize((W, H), 3)); g = np.load(f'{G}/{n}')['a'].astype(float); a = g[..., 3]
        vaza = np.clip(a-cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, -4 if sx > .5 else 4], [0, 1, 3]]), (W, H)), (0, 0), 1.1), 0, 1)[..., None]; pes = g[..., :3]+borda*vaza*.62   # luz de borda do lado do astro
        im = b*(1-a[..., None])+pes; fonte = np.clip(b-.42, 0, 1)*perto*(1-a[..., None]); raio = np.zeros_like(im); f = cv2.resize(fonte, (W//2, H//2))
        for k in range(22): z = 1+.075*k; raio += cv2.resize(cv2.warpAffine(f, np.float32([[z, 0, (1-z)*sx*W/2], [0, z, (1-z)*sy*H/2]]), (W//2, H//2)), (W, H))*(1-k/22)/9
        im = im+cv2.GaussianBlur(raio, (0, 0), 3)*borda*ra*2.2+cv2.GaussianBlur(np.clip(im-.60, 0, 1), (0, 0), 13)*.55; im = im*canto*np.array(cor); im = np.clip(im, 0, 4)**con; im = np.where(im > .72, .72+.28*(1-np.exp(-(im-.72)/.28)), im)
        Image.fromarray((im.clip(0, 1)**(1/2.2)*255).astype('uint8')).save(f'{S}/{n[:5]}.jpg', quality=95)
    sys.exit()
from base import *; import modelo as M, floresta as fl, ambiente as amb; from movimento import *
MODO, D, A, B, C = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; PASSO = int(os.environ.get('PASSO', 1)); OBT = .40; X0 = 5.; os.makedirs(D, exist_ok=True)
limpar(); sc = bpy.context.scene; t0 = time.time(); xis = lambda g: X0-g*VEL_CORRIDA*.97
def camera(g): return (xis(g)+.06+.03*math.sin(g*.05), -4.3, 1.02+.012*math.sin(g*1.256)), (math.radians(89.6), 0, .004*math.sin(g*.63))
c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; c.lens = 36; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24
r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = 540, 960; sc.view_settings.view_transform = 'Standard'; r.use_persistent_data = True; r.threads_mode = 'FIXED'; sc.cycles.transparent_max_bounces = 16
w = bpy.data.worlds.new('w'); sc.world = w; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#6f8cc8'); w.node_tree.nodes['Background'].inputs[1].default_value = .5
if MODO == 'fundo':
    G = sys.argv[6]; P = [(X0+.6-1.75*i+.25*math.sin(i*5), -.66+.10*math.sin(i*2.3), .70+.16*math.sin(i*3.1), .36) for i in range(9)]+[(X0+.2-3.1*i, 1.7+.5*math.sin(i*4), 1.0, .42) for i in range(5)]; amb.reserva(P)
    fl.montar(11, folhas_n=30000, livre=0, largura=2., area=(-13, 9, -2.6, 13), denso=.62, ceu_=False, clareira=9.); amb.clima(C, o); [amb.poca(*p, s=i) for i, p in enumerate(P)]
    r.threads = int(os.environ.get('NUCLEOS', 3)); r.resolution_x, r.resolution_y = 450, 800; sc.cycles.samples = 6; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 2; sc.cycles.diffuse_bounces = 0; sc.cycles.transparent_max_bounces = 10; sc.cycles.glossy_bounces = 1; sc.cycles.caustics_reflective = False; r.use_motion_blur = True; r.motion_blur_shutter = OBT; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 95
    # cartão com a gente do quadro: invisível para a câmera, visível para o sol e para a poça
    q = No('cartao'); tx = q.n('ShaderNodeTexImage', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, extension='CLIP'); m = q.fim(q.n('ShaderNodeMixShader', {0: tx.outputs[1], 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: tx.outputs[0]}).outputs[0]}).outputs[0]); h = 24/36*4.3/2; l = h*9/16; ca = malha('cartao', [(-l, -h, -4.3), (l, -h, -4.3), (l, h, -4.3), (-l, h, -4.3)], [(0, 1, 2, 3)], m, [(0, 0), (1, 0), (1, 1), (0, 1)]); ca.parent = o; ca.visible_camera = False; ca.visible_diffuse = False
    for f in range(A-1, B+2): o.location, o.rotation_euler = camera(f); o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
    for x in sc.objects:
        if x.type == 'MESH' and x.name not in (ca.name,) and not x.name.startswith(('ceu', 'nuvem')): x.cycles.use_motion_blur = False
    print('monta', time.time()-t0, flush=True)
    for f in range(A, B, PASSO):
        if os.path.exists(f'{D}/{f:05d}.jpg'): continue
        while not os.path.exists(f'{G}/{f+1:05d}.npz') and not (f == B-1 and os.path.exists(f'{G}/{f:05d}.png')): time.sleep(2)   # a gente pode estar renderizando ao lado
        t0 = time.time(); sc.frame_set(f); amb.vento(f, xis(f)); v = m.node_tree.nodes[[k.name for k in m.node_tree.nodes if k.type == 'TEX_IMAGE'][0]]; velho = v.image; v.image = bpy.data.images.load(f'{G}/{f:05d}.png'); velho and bpy.data.images.remove(velho); r.filepath = f'{D}/{f:05d}.jpg'; bpy.ops.render.render(write_still=True); print(f, time.time()-t0, flush=True)
else:
    a = M.teo(); fo = amb.Folhagem(C, xis, ini=-45, fim=B+5); r.film_transparent = True; r.threads = 1; sc.cycles.samples = 4; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; tmp = f'{D}/../sub{C}{A}.png'; SUB = 13; mo = Mola()
    for t in M.LZ.values(): t.default_value = srgb(amb.CLIMAS[C]['pele'])
    for f in range(B):
        pn = mo.passo((0, -.055-.01*math.sin(f*1.256), .02*math.cos(f*1.256)))
        if f < A or (f-A) % PASSO: continue
        ac = 0
        for k in range(SUB):
            g = f+.36*(k/SUB-.5+.5/SUB); R = dict(boca='o' if (f//10) % 2 == 0 else 'dentes', olho=1.1, sobr=-.6, sobry=.4); a.pose(**{**corre(g, R), 'pos': (xis(g), 0, .055), 'giro': -1.32, 'pano': pn}); fo.em(g); o.location, o.rotation_euler = camera(g); r.filepath = tmp; bpy.ops.render.render(write_still=True); i = Image.open(tmp); al = np.asarray(i, float)[..., 3:]/255; ac = ac+np.concatenate([lin(i.convert('RGB'))*al, al], 2)
        ac = ac/SUB; np.savez_compressed(f'{D}/{f:05d}.npz', a=ac.astype(np.float16)); al = ac[..., 3:]; Image.fromarray((np.concatenate([(ac[..., :3]/np.maximum(al, 1e-4)).clip(0, 1)**(1/2.2), al], 2)*255).astype('uint8')).save(f'{D}/{f:05d}.png')
    os.remove(tmp)
