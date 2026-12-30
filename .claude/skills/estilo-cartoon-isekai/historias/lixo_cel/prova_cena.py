"""Cena da prova de movimento: python prova_cena.py calcula|rascunho|fundo|gente|sombra pasta [i0 i1 passo] [largura] [amostras]"""
import sys, os, json, time; from prova_mov import *; import dragao_cel, folhas_soltas as FS
AQ_ = os.path.dirname(os.path.abspath(__file__)); W0, H0 = 1440, 2560; FOLGA = 1.06   # o fundo é desenhado 6% maior: a câmera pode tremer sem faltar borda
PATA = {'DEF-upper_arm.L_040': (-32.9, -44.0, -29.2), 'DEF-forearm.L_042': (-29.7, 9.4, 0.), 'DEF-forearm.L.002_044': (79.8, 0., 12.8), 'DEF-upper_arm.R_061': (-24.2, 44.2, 48.2), 'DEF-forearm.R_063': (-32.1, -12.5, 0.), 'DEF-forearm.R.002_065': (79.1, 0., -7.9)}   # deitado, antebraço no chão, palma no piso (calculado, não chutado)
def dragao_mov(d, E):
    """dorme deitado, uma folha pousa no focinho, o nariz coça, puxa o ar em duas vezes, espirra, e fica olhando sem graça. E = quadro do espirro"""
    P0 = (1.05, 7.7, -1.0); B = FolhaBicho(d, pos=P0, giro=-4., parado=40., fixo={k: tuple(math.radians(x) for x in v) for k, v in PATA.items()}); so = dict(p0=44, p1=26, p2=6, p3=-26, cab=-46); at = lambda x, y, z: (P0[0]+x, P0[1]+y, P0[2]+z)
    co = E-24   # nariz começa a coçar
    # dormindo: o peito enche primeiro, a cabeça sobe depois. 46 quadros por respiração
    q = 0
    while q+23 < co-4: B.col('c1', (q, (0, 0, 0)), (q+22, (-3.2, 0, 0), 's')); B.col('pos', (q, P0), (q+22, at(0, .03, .05), 's')); [B.col(n, (q+j*4, (so[n], 0, z), 's'), (q+22+j*4, (so[n]+a, 0, z), 's')) for j, (n, a, z) in enumerate((('p0', -1.8, 0), ('p1', 1.4, 0), ('p2', 1.2, 0), ('p3', 1.0, 0), ('cab', .8, 14))) if q+22+j*4 < co+4]; q += 46
    # coça: três tremidas curtas do focinho, cada vez maiores
    B.col('cab', (co, (-46, 0, 14)), (co+2, (-49, 0, 19), 'd'), (co+4, (-45, 0, 10)), (co+6, (-50, 0, 20)), (co+8, (-46, 0, 12)))
    # dois puxões de ar e o espirro: a onda sobe da base do pescoço, cabeça por último; o corpo recua e depois é jogado para a frente
    B.col('pos', (co+5, at(0, 0, 0)), (co+12, at(0, .16, .12), 's'), (co+15, at(0, .10, .08), 's'), (E-3, at(0, .34, .26), 's'), (E+2, at(0, -.42, -.02), 'a'), (E+6, at(0, -.46, -.05), 'd'), (E+20, at(0, -.04, .03), 's'), (E+30, at(0, 0, 0), 's'), (E+50, at(0, .02, .04), 's'), (E+74, at(0, 0, 0), 's'))
    B.col('c1', (co+5, (0, 0, 0)), (co+12, (-8, 0, 0), 's'), (co+15, (-5, 0, 0), 's'), (E-3, (-15, 0, 0), 's'), (E+2, (9, 0, 0), 'a'), (E+7, (10, 0, 0), 'd'), (E+21, (-4, 0, 0), 's'), (E+38, (0, 0, 0), 's'))
    for j, (n, p1, p2, gol, rec, fim) in enumerate((('p0', 20, -8, 30, 14, 30), ('p1', 12, -12, 17, 8, 20), ('p2', 0, -8, 0, 0, 4), ('p3', -18, -10, -24, -14, -22), ('cab', -48, -58, -60, -30, -44))):
        k = j*1.1; z = 14 if n == 'cab' else 0; B.col(n, *([(co+6+k, (so[n], 0, z))] if n != 'cab' else []), (co+12+k, (p1, 0, z*.6), 's'), (co+15+k, (p1+(so[n]-p1)*.16, 0, z*.6), 's'), (E-3+k*.5, (p2, 0, z*.3), 's'), (E+2+k*.7, (gol-.20*(gol-p2), 0, 0), 'a'), (E+6+k, (gol+4, 0, 0), 'd'), (E+11+k, (gol+1, 0, 0), 's'), (E+20+k*1.5, (rec, 0, -z*.5), 's'), (E+38+k, (rec-2, 0, -z*.7), 's'), (E+62+k, (fim, 0, -z*1.2), 's'))
    B.col('queixo', (co+6, (2, 0, 0)), (co+12, (16, 0, 0), 'd'), (co+15, (9, 0, 0)), (E-3, (32, 0, 0), 's'), (E-1, (14, 0, 0), 'a'), (E+2, (54, 0, 0), 'D'), (E+8, (47, 0, 0)), (E+17, (6, 0, 0), 's'), (E+24, (1, 0, 0), 'd'))
    B.col('olhos', (co-3, 0.), (co+1, .55, 'd'), (co+9, .6), (co+12, 1.), (E-6, 1.), (E-3, 0., 'l'), (E+14, 0.), (E+18, 1.), (E+44, 1.), (E+46, 0.), (E+49, 1.)); B.col('r0', (0, (0, 0, 6)), (E, (0, 0, 8)), (E+6, (-6, 0, -4), 'd'), (E+26, (0, 0, 6), 's')); B.col('r3', (0, (0, 0, 10)), (E+3, (0, 0, 12)), (E+10, (-8, 0, -8), 'd'), (E+34, (0, 0, 10), 's'))
    # asas: descansam caídas, abrem no puxão de ar, batem para trás no espirro
    for l, s_ in (('E', 1), ('D', -1)): B.col('asa'+l, (0, (10, s_*16, 0)), (23, (8, s_*14, 0), 's'), (46, (10, s_*16, 0), 's'), (69, (8, s_*14, 0), 's'), (92, (10, s_*16, 0), 's'), (co+6, (10, s_*16, 0), 's'), (E-2, (0, s_*2, 0), 's'), (E+4, (22, s_*24, 0), 'd'), (E+12, (20, s_*22, 0)), (E+34, (9, s_*15, 0), 's'))
    B.assa(400); return B.planta([('DEF-upper_arm.L_040', 'DEF-forearm.L_042', 'DEF-forearm.L.002_044'), ('DEF-upper_arm.R_061', 'DEF-forearm.R_063', 'DEF-forearm.R.002_065')])
class Cena:
    def __init__(s, cenario=True):
        limpar(); s.cam = camera(W0); s.A = monta(s.cam, patio=True) if cenario else None; s.sc = bpy.context.scene; s.NI = nina(); luz_gente(); s.DG = dragao_cel.Dragao(); s.DG.luz(); s.VS = Vassoura(); s.F = nina_mov(s.NI); s.F.assa(s.F.N); s.E = s.F.E-4; s.B = dragao_mov(s.DG, s.E); s.N = s.F.N; s.ff = FS.Folhas(230); d = lambda o: [o]+[c for q in o.children for c in d(q)]; s.gente = [o for o in d(s.NI.raiz)+d(s.DG.raiz)+d(s.VS.raiz)+[s.ff.o] if o.type == 'MESH']; s.fora = [o for o in bpy.data.objects if o.type in ('MESH', 'VOLUME', 'CURVES', 'CURVE') and o not in s.gente and not o.hide_render]; s.P = s.R = None
    def calcula(s, aq):
        """guarda o que as folhas precisam: cerdas, focinho e topo do cabelo em cada quadro; depois simula"""
        N = s.N; ba = np.array([s.F.Y[i]['_vara'][0][:] for i in range(N+1)]); fo, bo, ru, ca, li, rf = [], [], [], [], [], []
        for i in range(N+1):
            s.B.pose(i); bpy.context.view_layer.update(); r_ = s.DG.boca(.16)[1]; b, p_, c_ = s.DG.ponta(); rf.append(np.array([c_.col[1], c_.col[0], -c_.col[2]]).T@np.array(Matrix.Rotation(-.30, 3, 'Y'))); bo.append(b[:]); ru.append(r_[:]); fo.append(p_[:]); s.F.pose(i); bpy.context.view_layer.update(); ca.append((s.NI.cb.matrix_world.translation+s.NI.cb.matrix_world.to_3x3()@V((.02, -.05, .345)))[:]); li.append((s.camera_em(i, False)[0][:], (s.NI.cb.matrix_world.translation+V((0, 0, .02)))[:]))
        fo, bo, ru, ca = map(np.array, (fo, bo, ru, ca)); g = np.random.default_rng(9); L = [loc(x, y)[:2] for x, y in zip(np.concatenate([g.uniform(-.75, .60, 96), g.uniform(-1.6, 2.4, 40)]), np.concatenate([g.uniform(-1.02, -.40, 96), g.uniform(-2.2, 1.6, 40)]))]; E = s.E; b2 = s.F.V0+28
        m0 = loc(.35, -.62, .05); pou = E-28; quem = {0: [(b2+15, m0[:]), (b2+19, (.45, 2.0, .75)), (b2+24, (.75, 3.0, 1.35)), (b2+29, tuple(fo[pou-6]+[.0, -.10, .42])), (b2+33, tuple(fo[pou-3]+[.10, .0, .20])), (pou, tuple(fo[pou]))]+[(i, tuple(fo[i])) for i in range(pou+1, E+1)]}
        c1 = E+34; quem[1] = [(E+6, tuple(bo[E]+ru[E]*1.2)), (E+12, (-.9, 1.4, 2.15)), (E+19, (-.62, 1.2, 2.45)), (E+27, tuple(ca[E+27]+[.16, -.06, .30])), (c1, tuple(ca[c1]))]+[(i, tuple(ca[i])) for i in range(c1+1, N+1)]
        rumo = np.array([-.22, -1., -.34]); rumo /= np.linalg.norm(rumo); P, R = FS.simula(230, N+1, L, ba, (E+1, bo[E+2], rumo, 3.0), quem, chuva=(E+8, 60), livre=np.array(li))
        for i in range(pou-5, E+1): k = min(1, (i-pou+6)/6); R[i, 0] = np.linalg.qr(R[i, 0]*(1-k)+rf[i]*k)[0]*(1, 1, 1) if k < 1 else rf[i]   # deita no focinho e vai com ele
        np.savez_compressed(aq, P=P.astype(np.float32), R=R.astype(np.float32), fo=fo, bo=bo, ru=ru, ca=ca, ba=ba); print('folhas', P.shape, 'boca', bo[E].round(2), 'focinho', fo[pou].round(2), 'cabelo', ca[-1].round(2)); s.P, s.R = P, R; s.D = dict(fo=fo, bo=bo, ca=ca, ba=ba)
    def carrega(s, aq): d = np.load(aq); s.P, s.R = d['P'], d['R']; s.D = d
    def camera_em(s, f, treme=True):
        E = s.E; C = Coluna([(0, (-.10, -3.05, 1.02, -.02, 1.5, 1.30, 27), 'c'), (70, (.28, -2.80, 1.02, .12, 1.5, 1.30, 27), 's'), (E-20, (.42, -2.68, 1.02, .22, 1.5, 1.32, 27), 's'), (E+12, (.36, -2.72, 1.02, .16, 1.5, 1.30, 27), 's'), (E+30, (.30, -2.62, 1.05, .08, 1.5, 1.32, 27), 's'), (s.N-6, (.12, -1.72, 1.36, .06, 1.5, 1.55, 27), 's')]).em(f); de, pa = V(C[:3]), V(C[3:6]); t = f-E-3
        if treme and t > 0: a = .030*math.exp(-t/6.); pa = pa+V((a*math.sin(t*2.1), 0, a*math.cos(t*2.7)))
        return de, pa, float(C[6])
    def mira(s, f, treme=True, folga=1.): de, pa, le = s.camera_em(f, treme); mira(s.cam, de, pa, le/folga); bpy.context.view_layer.update()
    def poe(s, f):
        s.F.pose(f); q = s.D['ba']; v = (q[min(f+1, s.N)]-q[max(f-1, 0)])/2; ch = 1. if q[f][2] < .03 else 0.; ve = -v[:2]*.62*ch; n = np.linalg.norm(ve); ve = ve*min(1, .10/max(n, 1e-6)); s.VS.poe(*s.F.vr, tuple(ve), giro=-.30); s.B.pose(f); s.ff.poe(s.P[f], s.R[f]); s.mira(f)
    def saida(s, W, H, am, alfa, exr=False):
        r = s.sc.render; r.resolution_x, r.resolution_y = W, H; s.sc.cycles.samples = am; r.film_transparent = alfa; i = r.image_settings
        if exr: i.media_type = 'MULTI_LAYER_IMAGE'; i.file_format = 'OPEN_EXR_MULTILAYER'; i.color_depth = '16'; i.exr_codec = 'DWAB'; s.sc.view_layers[0].use_pass_z = True
        else: i.media_type = 'IMAGE'; i.file_format = 'PNG'; i.color_mode = 'RGBA' if alfa else 'RGB'
    def bate(s, aq): s.sc.render.filepath = aq; bpy.ops.render.render(write_still=True)
if __name__ == '__main__':
    q, pa = sys.argv[1:3]; os.makedirs(pa, exist_ok=True); i0, i1, st = [int(x) for x in (sys.argv[3:6] or (0, 9999, 1))]; t0 = time.time(); C = Cena(cenario=q in ('fundo',)); aq = pa+'/folhas.npz'; C.calcula(aq) if q == 'calcula' else C.carrega(aq); print('monta', round(time.time()-t0, 1), 'N', C.N, 'E', C.E, flush=True); L = [i for i in range(i0, min(i1, C.N+1), st)]; L = [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else L
    import numpy as np
    def anota(f, W, H, folga=1.): return dict(M=[list(r) for r in C.cam.matrix_world], lente=C.cam.data.lens, W=W, H=H)
    if q == 'rascunho':
        C.saida(360, 640, 2, True)
        for i in L: C.poe(i); C.bate(f'{pa}/r{i:04d}.png')
    if q == 'fundo': # chaves do cenário, sem ninguém. a borda sobra 6% para a câmera poder tremer
        [setattr(o, 'hide_render', True) for o in C.gente]; [setattr(m.cycles, 'emission_sampling', 'NONE') for m in bpy.data.materials]; [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type != 'SUN']; vl = C.sc.view_layers[0]; vl.use_pass_diffuse_direct = vl.use_pass_diffuse_color = True; LG = int(os.environ.get('LARG', W0)); C.saida(LG, LG*16//9, int(os.environ.get('AM', 4)), False, exr=True)
        for i in L:
            aq = f'{pa}/f{i:04d}'
            if os.path.exists(aq+'.json'): continue
            t = time.time(); C.mira(i, treme=False, folga=FOLGA); C.bate(aq+'.exr'); json.dump(anota(i, LG, LG*16//9), open(aq+'.json', 'w')); print('fundo', i, round(time.time()-t, 1), flush=True)
    if q == 'monte': # folhas acumuladas em volta do dragão: só elas aparecem, o resto da cena recorta
        C.poe(0); X, Y = FS.contorno(C.DG.m, ('thigh', 'shin', 'Spine', 'foot')); MO = FS.monte(X, Y); print('contorno', X[0].round(2), X[-1].round(2), Y.min().round(2), Y.max().round(2)); [setattr(o, 'is_holdout', True) for o in C.gente]; bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -.004)); bpy.context.object.is_holdout = True; C.saida(W0, H0, int(os.environ.get('AM', 6)), True); r = C.sc.render; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = .25, 1, .24, .50
        for i in L:
            aq = f'{pa}/m{i:04d}.png'
            if os.path.exists(aq): continue
            t = time.time(); C.poe(i); C.bate(aq); print('monte', i, round(time.time()-t, 1), flush=True)
    if q in ('gente', 'sombra', 'brasa'):
        if q == 'gente': bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, -.004)); PL = bpy.context.object; PL.is_holdout = True; C.saida(W0, H0, int(os.environ.get('AM', 8)), True)
        else: # chão branco só com o sol: o que escurece é sombra de quem se mexe. ninguém da cena emite luz neste passe, senão a sombra sai manchada
            for m in bpy.data.materials: m.cycles.emission_sampling = 'NONE'
            C.saida(W0*3//8, H0*3//8, int(os.environ.get('AM', 3)), False); k = No('branco_sol'); m = k.fim(k.n('ShaderNodeBsdfDiffuse', {0: (1, 1, 1, 1)}).outputs[0]); bpy.ops.mesh.primitive_plane_add(size=60); PL = bpy.context.object; PL.data.materials.append(m); SO = sol(); SO.data.energy = math.pi; SO.data.color = (1, 1, 1)
            if q == 'brasa': # a luz do espirro: chão branco aceso só por ela, com a sombra que ela faz
                SO.hide_render = True; bpy.ops.object.light_add(type='POINT'); BR = bpy.context.object; BR.data.energy = 120.; BR.data.shadow_soft_size = .10; BR.data.color = (1, 1, 1); [setattr(o, 'visible_shadow', False) for o in C.DG.m]; [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.type == 'LIGHT' and o != BR]
            [setattr(o, 'visible_camera', False) for o in C.gente]; r = C.sc.render; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = 0, 1, 0, .40
        for i in L:
            aq = f'{pa}/{q[0]}{i:04d}'
            if os.path.exists(aq+'.json'): continue
            t = time.time(); C.poe(i); BR = globals().get('BR'); BR and setattr(BR, 'location', V(C.D['bo'][i])+V((-.05, -.35, .15))); C.bate(aq+'.png'); json.dump(anota(i, C.sc.render.resolution_x, C.sc.render.resolution_y), open(aq+'.json', 'w')); print(q, i, round(time.time()-t, 1), flush=True)
    print('FEITO', q, flush=True)
