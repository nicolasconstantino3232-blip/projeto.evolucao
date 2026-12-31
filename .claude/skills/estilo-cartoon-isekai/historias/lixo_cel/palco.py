"""PALCO: cada plano da abertura é uma classe com n (quadros), monta(), poe(f), camera(f) → (de, para, lente[, rola]). O palco cuida do resto.
python palco.py <plano> calcula|rascunho|fundo|gente|sombra|brasa|mede <pasta> [i0 i1 passo]   (env LISTA, NUCLEOS, AM, LARG)"""
import sys, os, json, time; from prova_mov import *; import dragao_cel, folhas_soltas as FS, horizonte as HZ
W0, H0 = 1440, 2560; FOLGA = 1.06
class Plano:
    n = 60; chaves = 1; patio = True; brasa = ()   # chaves = de quantos em quantos quadros o cenário é redesenhado. 1 = todos: com a câmera dando a volta, montar entre chaves quebra os galhos
    def __init__(s, p): s.p = p
    def monta(s): pass
    def calcula(s, pa): pass
    def carrega(s, pa): pass
    def frente(s): return []      # raízes de quem tapa os efeitos de trás
    def folha(s): return []       # [(nome, Folha)] para medir
    def marca(s, f): return {}    # pontos do mundo que os efeitos seguem: nome → (x, y, z)
    def luz_brasa(s, f): return V((0, 0, 1)), 0.   # lugar e força da luz colorida do quadro
class Palco:
    def __init__(s, P, cenario):
        limpar(); s.cam = camera(W0); s.A = monta(s.cam, patio=P.patio, roda=getattr(P, 'roda', None)) if cenario else None; s.sc = bpy.context.scene; s.antes = set(bpy.data.objects); s.pl = P(s); s.pl.monta(); s.gente = [o for o in bpy.data.objects if o not in s.antes and o.type in ('MESH', 'CURVE', 'CURVES') and not o.hide_render and 'cenario' not in o]
    def mira(s, f, folga=1.): c = s.pl.camera(f); mira(s.cam, c[0], c[1], c[2]/folga, c[3] if len(c) > 3 else 0.); bpy.context.view_layer.update()
    def poe(s, f): s.pl.poe(f); s.mira(f)
    def saida(s, W, H, am, alfa, exr=False):
        r = s.sc.render; r.resolution_x, r.resolution_y = W, H; s.sc.cycles.samples = am; r.film_transparent = alfa; i = r.image_settings
        if exr: i.media_type = 'MULTI_LAYER_IMAGE'; i.file_format = 'OPEN_EXR_MULTILAYER'; i.color_depth = '16'; i.exr_codec = 'DWAB'; s.sc.view_layers[0].use_pass_z = True
        else: i.media_type = 'IMAGE'; i.file_format = 'PNG'; i.color_mode = 'RGBA' if alfa else 'RGB'
    def bate(s, aq): s.sc.render.filepath = aq; bpy.ops.render.render(write_still=True)
def chaves_calmas(pc, longe=True):
    """quais quadros do cenário desenhar: até 8 de distância (4 se longe=False, para plano em que a luz muda) se a câmera andou no máximo 10 cm entre eles, 2 se andou até 16 cm, senão todos. Os do meio nascem dos vizinhos (fundo_vivo.meio)"""
    d = [0.]
    for a, b in zip(pc, pc[1:]): d.append(d[-1]+(b-a).length)
    i, K, n = 0, [0], len(pc)
    while i < n-1: i = next((i+g for g, m in (((8, .10), (6, .10), (5, .10)) if longe else ())+((4, .10), (3, .10), (2, .16)) if i+g < n and d[i+g]-d[i] <= m), i+1); K.append(i)
    return K
def roda(P, q, pa, faixa):
    os.makedirs(pa, exist_ok=True); t0 = time.time(); C = Palco(P, q == 'fundo'); pl = C.pl; pl.calcula(pa) if q == 'calcula' else pl.carrega(pa); print('monta', round(time.time()-t0, 1), 'n', pl.n, flush=True); i0, i1, st = faixa; L = [i for i in range(i0, min(i1, pl.n), st)]
    if q == 'fundo': L = sorted({*range(0, pl.n, pl.chaves), pl.n-1})
    if q == 'fundo' and os.environ.get('PULA', '1') == '1':   # com a câmera calma, os quadros do meio são montados pelos dois vizinhos; com ela rápida, desenha todos
        pc = [V([l[3] for l in j['M'][:3]]) for j in json.load(open(pa+'/pontos.json'))]; L = chaves_calmas(pc, getattr(P, 'luz_firme', True)) if pl.chaves == 1 else L
    if q == 'brasa': L = list(pl.brasa)
    if 'PARTE' in os.environ: a, b = map(int, os.environ['PARTE'].split('/')); L = L[a::b]   # PARTE=1/4: divide os quadros entre processos
    if 'LISTA' in os.environ: L = [int(x) for x in os.environ['LISTA'].split(',') if x]
    anota = lambda W, H: dict(M=[list(r) for r in C.cam.matrix_world], lente=C.cam.data.lens, W=W, H=H); am = lambda d: int(os.environ.get('AM', d)); LG = int(os.environ.get('LARG', W0))
    if q == 'mede': [f.mede(n) for n, f in pl.folha()]
    if q == 'pontos':
        R = []
        for i in range(pl.n): C.poe(i); R.append(dict(anota(W0, H0), p={k: [round(float(x), 4) for x in v] for k, v in pl.marca(i).items()}))
        json.dump(R, open(pa+'/pontos.json', 'w'))
    if q == 'rascunho':
        C.saida(360, 640, am(2), True); bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -.004)); k = No('chao_rasc'); bpy.context.object.data.materials.append(k.fim(k.n('ShaderNodeEmission', {0: srgb('#9a86a8')}).outputs[0]))
        for i in L: C.poe(i); C.bate(f'{pa}/r{i:04d}.png')
    if q == 'fundo':
        [setattr(o, 'hide_render', True) for o in C.gente]; [setattr(m.cycles, 'emission_sampling', 'NONE') for m in bpy.data.materials]; [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type != 'SUN']; vl = C.sc.view_layers[0]; vl.use_pass_diffuse_direct = vl.use_pass_diffuse_color = True; C.saida(LG, LG*16//9, am(4), False, exr=True); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith(('chama_viva', 'clarao'))]   # a chama do braseiro entra na montagem, com desenho novo em todo quadro (chamas2d)
        for i in L:
            aq = f'{pa}/f{i:04d}'
            if os.path.exists(aq+'.json'): continue
            t = time.time(); C.mira(i, FOLGA if pl.chaves > 1 else 1.); C.A.get('vivo') and C.A['vivo'](i, C.cam.location); C.bate(aq+'.exr'); json.dump(dict(anota(LG, LG*16//9), semchama=1), open(aq+'.json', 'w')); print('fundo', i, round(time.time()-t, 1), flush=True)
    if q == 'xfrente': # recorte de quem está na frente: efeito que nasce atrás passa por trás dele
        def filhos(o): return [o]+[x for c in o.children for x in filhos(c)]
        fr = {o.name for r_ in pl.frente() for o in filhos(r_)}; [setattr(o, 'hide_render', True) for o in C.gente if o.name not in fr]; C.saida(W0//2, H0//2, am(3), True)
        for i in L:
            aq = f'{pa}/x{i:04d}'
            if os.path.exists(aq+'.png'): continue
            C.poe(i); [setattr(o, 'hide_render', True) for o in C.gente if o.name not in fr]   # a pose pode reacender peça escondida (bicho)
            if hasattr(pl, 'frente_em'): fr = {o.name for r_ in pl.frente_em(i) for o in filhos(r_)}; [setattr(o, 'hide_render', o.name not in fr) for o in C.gente]   # quem tapa o efeito muda ao longo do plano
            C.bate(aq+'.png')
    if q in ('gente', 'sombra', 'brasa'):
        BR = None
        if q == 'gente': bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -.004)); bpy.context.object.is_holdout = True; C.saida(LG, LG*16//9, am(8), True)
        else:
            for m in bpy.data.materials: m.cycles.emission_sampling = 'NONE'
            C.saida(W0*3//8, H0*3//8, am(3), False); k = No('branco_sol'); m = k.fim(k.n('ShaderNodeBsdfDiffuse', {0: (1, 1, 1, 1)}).outputs[0]); bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(m)
            if q == 'sombra': SO = sol(); SO.data.energy = math.pi; SO.data.color = (1, 1, 1)
            else: bpy.ops.object.light_add(type='POINT'); BR = bpy.context.object; BR.data.shadow_soft_size = .10; BR.data.color = (1, 1, 1); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'LIGHT' and o != BR]
            [setattr(o, 'visible_camera', False) for o in C.gente]; r = C.sc.render; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = 0, 1, 0, 1
        for i in L:
            aq = f'{pa}/{q[0]}{i:04d}'
            if os.path.exists(aq+'.json'): continue
            t = time.time(); C.poe(i)
            if q != 'gente': C.sc.render.border_max_y = HZ.borda(C.cam.matrix_world, C.cam.data.lens)
            if BR: BR.location, BR.data.energy = pl.luz_brasa(i)
            C.bate(aq+'.png'); json.dump(anota(C.sc.render.resolution_x, C.sc.render.resolution_y), open(aq+'.json', 'w')); print(q, i, round(time.time()-t, 1), flush=True)
    print('FEITO', q, flush=True)
if __name__ == '__main__':
    import planos; n, q, pa = sys.argv[1:4]
    if n not in planos.PLANOS: import parte2_planos; planos.PLANOS.update(parte2_planos.P2)
    if n not in planos.PLANOS: import parte3_planos; planos.PLANOS.update(parte3_planos.P3)
    if n not in planos.PLANOS: import parte4_planos; planos.PLANOS.update(parte4_planos.P4)   # planos das partes novas
    roda(planos.PLANOS[n], q, pa, [int(x) for x in (sys.argv[4:7] or (0, 9999, 1))])
