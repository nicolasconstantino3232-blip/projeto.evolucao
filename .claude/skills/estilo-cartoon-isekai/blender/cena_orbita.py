"""VOLTA DA CÂMERA EM TORNO DE QUEM CARREGA O PODER, por dentro da floresta (5 s).
python cena_orbita.py lia|frente|fundo <pasta> <ini> <fim> [passo]
lia: só ela (transparente) + pontos.json; frente: máscara do que passa na frente dela; fundo: floresta com luz do poder, sombra de verdade e borrão de câmera"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import modelo as M, floresta as fl, ambiente as amb; from movimento import *; import cena_poderes as CP; from modelo import pil_img; from PIL import Image
W, H, N, LENTE = 720, 1280, 150, 27.; OURO = (1., .62, .16)
def cam(f):
    """entra por entre as árvores em espiral, fecha no corpo, desce para o ângulo de herói. Devolve posição, alvo, inclinação"""
    u = f/(N-1); s = .35*u+.65*u*u*(3-2*u); a = math.radians(-70+355*s); R = 3.55+4.6*(1-min(1, u/.42))**2+.55*math.sin(u*math.pi); z = 1.55-.95*suave(u/.75)+.12*math.sin(u*9); return V((R*math.cos(a), R*math.sin(a), z+fl.altura(0, 0))), V((0, 0, .98+.10*suave(u)+fl.altura(0, 0))), .10*math.sin(u*2*math.pi+.6)
def poder(f): return .10+.90*suave((f-18)/105)+.06*math.sin(f*1.7)*suave(f/60)
def pose(f): p = respira(anima(CP.Kf, 252+f*(36/N)), f, .8); p['pos'] = (0, 0, fl.altura(0, 0)+.02+.20*suave((f-55)/70)); p['giro'] = .0; return p
def soltas(f, n=110):
    """folhas arrancadas do chão que sobem em espiral em volta dela, cada vez mais rápido"""
    L = []
    for i in range(n):
        g = np.random.default_rng(i+50); f0 = g.uniform(8, 120); w = max(0, f-f0); v = 70*g.uniform(.6, 1.3); u = (w % v)/v; R = g.uniform(.75, 2.1)*(1-.25*u); a = g.uniform(0, 6.283)+w*g.uniform(.05, .10); L.append(V((R*math.cos(a), R*math.sin(a), fl.altura(0, 0)+.03+(2.7*u**1.25 if w > 0 else 0))))
    return L
def livre(x, y, r): return all(math.hypot(x-c.x, y-c.y) > r+.62 for c in (cam(f)[0] for f in range(0, N, 3)))
def anel(): # troncos que cruzam a lente: entre a câmera e ela na chegada, e bem rentes por fora
    L = []; g = np.random.default_rng(8)
    for f, d, r in ((10, .52, .16), (34, .60, .13), (58, 1.5, .30), (84, 1.42, .34), (112, 1.55, .26)): c = cam(f)[0]; L.append((c.x*d, c.y*d, r))
    return [p for p in L if livre(p[0], p[1], p[2]-.25) and math.hypot(*p[:2]) > 1.7]
if __name__ == '__main__':
    MODO, D = sys.argv[1:3]; A, B = int(sys.argv[3]), int(sys.argv[4]); PS = int(sys.argv[5]) if len(sys.argv) > 5 else 1; os.makedirs(D, exist_ok=True); limpar(); sc = bpy.context.scene; c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; o.rotation_mode = 'QUATERNION'; c.lens = LENTE; c.sensor_fit = 'VERTICAL'; c.sensor_height = 24; ant = None
    for f in range(-2, N+2):
        p, al, ro = cam(f); q = ((al-p).to_track_quat('-Z', 'Y'))@Euler((0, 0, ro)).to_quaternion()
        if ant and ant.dot(q) < 0: q = -q
        ant = q; o.location = p; o.rotation_quaternion = q; o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f)
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = W, H; sc.view_settings.view_transform = 'Standard'; r.use_persistent_data = True; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('NUCLEOS', 2)); sc.cycles.transparent_max_bounces = 12; w = bpy.data.worlds.new('w'); sc.world = w; r.use_motion_blur = MODO != 'lia'; r.motion_blur_shutter = .45
    if MODO != 'frente':
        dela = None; a = M.lia(); dela = {z.name for z in sc.objects if z.type == 'MESH'}; mo, pu, de = Mola(), Punhos(), Dedos(); an = None
        for t in M.LZ.values(): t.default_value = srgb('#c9bfd0')
    if MODO == 'fundo':
        fl.montar_volta(anel(), lambda x, y, r: livre(x, y, r) and not (86 < math.degrees(math.atan2(y, x)) < 104), n=125); [setattr(z, 'visible_shadow', False) for z in list(sc.objects) if z.name in dela]; amb.VENTO.clear(); amb.clima('noite', o)
        for x in list(sc.objects): # o céu desta cena é um cilindro parado no mundo
            if x.name.startswith(('ceu', 'nuvem', 'bruma')): bpy.data.objects.remove(x)
        T = 4096; ce = np.asarray(amb.pinta_ceu('noite', 1080, 1920), float); luaq = np.zeros_like(ce[:, 330:1080]); luaq[500:] = ce[:-500, 330:1080]; luaq = np.asarray(Image.fromarray(luaq.clip(0, 255).astype('uint8')).resize((407, 1920), Image.LANCZOS), float);   # a tela do cilindro é mais larga que alta: encolhe para a lua ficar redonda
        col = np.repeat(np.median(ce[:, :60], 1, keepdims=True), T, 1); col = cv = col.copy(); g = np.random.default_rng(3)
        for _ in range(900): q1, q2, q3 = int(g.integers(4, T-4)), int(g.random()**1.3*1100), int(g.choice([1, 2, 2, 3])); cv[q2:q2+q3, q1:q1+q3] += 150*g.uniform(.4, 1)
        cv[:, 2796:2796+407] = np.maximum(cv[:, 2796:2796+407], luaq)
        for i in range(3): n = np.asarray(amb.pinta_nuvens('noite', i, 2048, 1536).resize((1024, 1920)), float); n = np.concatenate([n]*4, 1); al = n[..., 3:]/255; cv = cv*(1-al)+n[..., :3]*al
        im = pil_img('panorama', Image.fromarray(cv.clip(0, 255).astype('uint8'))); q = No('cilindro'); m = q.fim(q.n('ShaderNodeEmission', {0: q.n('ShaderNodeTexImage', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=im).outputs[0], 1: 1.05}).outputs[0]); K = 72; R = 55.; vs = [(R*math.cos(t), R*math.sin(t), z) for t in np.linspace(0, 6.2832, K+1) for z in (-26, 62)]; uv = [(1-i/K, z) for i in range(K+1) for z in (0, 1)]; cl = malha('ceu', vs, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(K)], m, uv); cl.visible_shadow = False; cl.visible_diffuse = False
        # a lua do cilindro e a luz da lua vêm do mesmo lado
        t = (1-(2796+219)/T)*6.2832; bpy.data.objects['astro'].rotation_euler = V((math.cos(t), math.sin(t), .62)).to_track_quat('Z', 'Y').to_euler(); bpy.data.lights['astro'].energy = 6.; cor0 = srgb('#4a62a8')
        for x in sc.objects:
            if x.type == 'MESH' and x.name.startswith(('tronco', 'folha', 'samam')): x.visible_shadow = True
        Ls = [] # o corpo dela é a luz: três pontos em volta para o chão e os troncos receberem ouro com sombra
        for k, (dx, dz, e) in enumerate(((0, .30, .55), (0, 1.15, 2.6))): l = bpy.data.lights.new('poder%d' % k, 'POINT'); l.color = OURO; l.shadow_soft_size = .10; x = bpy.data.objects.new(l.name, l); x.location = (dx, 0, dz); sc.collection.objects.link(x); Ls.append((l, e))
        sc.cycles.samples = 14; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 1; sc.cycles.diffuse_bounces = 0; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; r.resolution_percentage = 75
    elif MODO == 'frente':
        q = No('br'); m = q.fim(q.n('ShaderNodeEmission', {0: (1, 1, 1, 1)}).outputs[0]); [fl.tronco(x, y, rr, abs(x*3+y+7), m, H=16., toco=False) for x, y, rr in anel()]; sc.cycles.samples = 12; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.resolution_percentage = 50; c.clip_end = 100.
    else: r.film_transparent = True; sc.cycles.samples = 12; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 0; r.image_settings.file_format = 'PNG'; PT = {}
    if MODO == 'frente': q = No('ou')
    from bpy_extras.object_utils import world_to_camera_view as wv
    for f in range(B):
        if MODO != 'frente': p = pose(f); h = V(p['quadril']); v = h-an if an else V((0, 0, 0)); an = h; p['pano'] = mo.passo(v+V((0, 0, .02*math.sin(f*.9)*poder(f)))); p = pu.passo(p, f == 0); p = de.passo(p, f, f == 0)
        if f < A or (f-A) % PS: continue
        sc.frame_set(f); k = poder(f)
        if MODO != 'frente': a.pose(**p)
        if MODO == 'frente': # só conta como frente o tronco que está entre a câmera e ela
            P = cam(f)[0]
            for x in sc.objects:
                if x.name.startswith('tronco'): b = sum((V(z) for z in x.bound_box), V())/8; x.hide_render = (V((b.x, b.y, 0))-V((P.x, P.y, 0))).length > math.hypot(P.x, P.y)
        if MODO == 'fundo':
            for l, e in Ls: l.energy = 260*k*e
            am = np.array(cor0[:3])*(1-.55*k)+np.array((.42, .17, .04))*.55*k; sc.world.node_tree.nodes['Background'].inputs[0].default_value = (*am, 1); sc.world.node_tree.nodes['Background'].inputs[1].default_value = .42+.10*k   # ambiente puxa para a cor do poder: a sombra fica da cor da luz
            for t in M.LZ.values(): t.default_value = tuple(np.array(srgb('#c9bfd0'))*(.75+.25*k))
        ex = 'jpg' if MODO == 'fundo' else 'png'; r.filepath = f'{D}/{f:05d}.{ex}'
        if MODO == 'lia' or not os.path.exists(r.filepath): bpy.ops.render.render(write_still=True)
        if MODO == 'lia': bpy.context.view_layer.update(); R_ = a.raiz.matrix_world; tl = lambda x: (lambda z: [z.x*W, (1-z.y)*H, z.z])(wv(sc, o, x)); mm = [tl(R_@(x[0].location+x[0].rotation_quaternion@V((0, 0, .08)))) for x in a.maos]; PT[f] = dict(maoE=mm[0], maoD=mm[1], peito=tl(R_@a.L(0, 0, .28)), cabeca=tl(R_@a.cb.location), pe=tl(V((0, 0, fl.altura(0, 0)))), quadril=tl(R_@a.L(0, 0, 0)), cam=list(cam(f)[0]), poder=k, folhas=[tl(q) for q in soltas(f)])
    if MODO == 'lia': json.dump(PT, open(f'{D}/pontos_{A}.json', 'w'))
