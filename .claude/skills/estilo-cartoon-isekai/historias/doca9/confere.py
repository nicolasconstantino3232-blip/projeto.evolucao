"""CONFERE o prólogo por programa, antes de renderizar. python confere.py <pasta> <parte> [passo]
parte = surge  → objeto que aparece, some ou pula de lugar dentro do quadro (o erro do varal e do guindaste)
        colide → quem se mexe atravessando o que está parado ou outra pessoa (o erro do guindaste e das casas)
        pe     → pé de apoio que escorrega ou anda para trás (o erro da caminhada)"""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]; PARTE = sys.argv[2].split(','); STEP = int(sys.argv[3]) if len(sys.argv) > 3 else 6; SO = sys.argv[4].split(',') if len(sys.argv) > 4 else None; X = open(H+'/antes.py').read(); sys.argv = ['antes.py', sys.argv[1], '0', '0']; __file__ = H+'/antes.py'
exec(compile(X[:X.index('# ==== fim da')], 'antes', 'exec'), globals()); from mathutils.bvhtree import BVHTree; import collections; VLU = bpy.context.view_layer
def cena(f, novo): c, a, b = next(q for q in CENAS if q[1] <= f < q[2]); EF.clear(); EXTRA.clear(); FN_[c]((f-a)/30, f/30, f, novo); VLU.update(); return c
FN_ = {k: globals()[k] for k, *_ in CENAS}; MESH = {}
def bvh(o):
    m = o.data; k = (m.name, id(m)) if len(m.vertices) > 3000 or m.users > 1 else None
    if k not in MESH or k is None: n = len(m.vertices); a = np.empty(n*3); m.vertices.foreach_get('co', a); q = (a.reshape(-1, 3), [tuple(p.vertices) for p in m.polygons]); MESH[k] = q
    v, p = MESH[k]; W = np.array(o.matrix_world); w = v@W[:3, :3].T+W[:3, 3]; return BVHTree.FromPolygons(w.tolist(), p), w.min(0), w.max(0), o.name
def bate(A, B_): return len(A[0].overlap(B_[0])) if bool((A[1] < B_[2]).all() and (B_[1] < A[2]).all()) else 0
def partes(h): return [bvh(o) for o in h.raiz.children_recursive if o.type == 'MESH' and not o.hide_render and len(o.data.polygons) > 4]
def visiveis(): return [o for o in sc.objects if o.type == 'MESH' and not o.hide_render]
if 'surge' in PARTE:
    OB = [o for o in sc.objects if o.type == 'MESH' and o.parent is None]; BB = {o.name: (np.array([v[:] for v in o.bound_box]).mean(0), float(np.ptp(np.array([v[:] for v in o.bound_box]), 0).max())/2) for o in OB}; C0 = np.array([BB[o.name][0] for o in OB]); R0 = np.array([BB[o.name][1] for o in OB])
    def foto(): # posição na tela, tamanho na tela, visível
        W = np.array([o.matrix_world for o in OB]); p = np.einsum('nij,nj->ni', W[:, :3, :3], C0)+W[:, :3, 3]; s_ = np.abs(np.linalg.norm(W[:, :3, :3], axis=1)).max(1); V_ = np.array(cam.matrix_world.inverted()); q = p@V_[:3, :3].T+V_[:3, 3]; z = -q[:, 2]; k = cam.data.lens/24; x, y = q[:, 0]/np.maximum(z, .01)*k, q[:, 1]/np.maximum(z, .01)*k; r_ = R0*s_/np.maximum(z, .01)*k; ok = ~np.array([o.hide_render for o in OB]); dentro_ = (z > .1) & (np.abs(x)-r_*.6 < .5625/2) & (np.abs(y)-r_*.6 < .5) & (r_ > .004); return x, y, r_, z, ok & dentro_, ok, dentro_
    AL = collections.OrderedDict()
    for c, a, b in CENAS:
        if SO and c not in SO: continue
        an = None
        for f in range(a, b, STEP):
            cena(f, f == a); q = foto()
            if an is not None:
                nas = np.where(q[4] & ~an[5] & an[6])[0]; mor = np.where(an[4] & ~q[5] & q[6])[0]; pul = np.where(q[4] & an[4] & (np.hypot(q[0]-an[0], q[1]-an[1]) > .10*STEP/3+.35*np.minimum(q[2], 1)))[0]
                for L_, n_ in ((nas, 'SURGE'), (mor, 'SOME'), (pul, 'PULA')):
                    for i in L_: AL.setdefault((c, n_, OB[i].name.split('.')[0]), []).append((f, round(float(q[2][i]), 3), round(float(q[3][i]), 1)))
            an = q
        print('visto', c, flush=True)
    for k, v in AL.items(): m = max(v, key=lambda w: w[1]); print(*k, 'vezes', len(v), 'maior: quadro', m[0], '%.1f s' % (m[0]/30), 'raio na tela', m[1], 'distância', m[2], 'quadros', sorted({w[0] for w in v})[:10])
if 'colide' in PARTE:
    G_ = lambda g, *n: [o for o in GR[g] if o.type == 'MESH' and not o.hide_render and (not n or o.name.startswith(n))]
    ACH = collections.OrderedDict(); marca = lambda f, x, n: ACH.setdefault(x, []).append((f, n))
    def cruza(f, A, B_, nome, lim_=0):
        for a in A:
            for b in B_:
                n = bate(a, b)
                if n > lim_: marca(f, nome+' '+a[3].split('.')[0]+' × '+b[3].split('.')[0], n)
    PAR = {}
    for c, a, b in CENAS:
        if SO and c not in SO: continue
        for f in range(a, b, STEP):
            cena(f, f == a); T = f/30; pes_ = [h for h in TODOS if h.raiz.location.z > -300]; pp = {h.nome: partes(h) for h in pes_}
            for i, h in enumerate(pes_): # pessoa contra pessoa: mão encostada pode (até 60 triângulos), corpo dentro de corpo não
                for h2 in pes_[:i]:
                    n = sum(bate(x, y) for x in pp[h.nome] for y in pp[h2.nome]); n > 60 and marca(f, 'PESSOA '+h.nome+' × '+h2.nome, n)
            if c in ('rosto', 'porto', 'noite', 'olhos', 'abraco', 'ferve'):
                if c not in PAR: PAR[c] = [bvh(o) for o in G_('porto', 'guind', 'chapa_placa', 'postes', 'carga9')]+([bvh(o) for o in G_('porto', 'cais')])
                cruza(f, [bvh(o) for o in [NAV[0]]+VEL_ if not o.hide_render], PAR[c], 'BARCO'); cruza(f, [bvh(o) for o in VEL_ if not o.hide_render], [bvh(NAV[0])], 'BARCO'); cruza(f, [bvh(o) for o in GAIV if not o.hide_render], PAR[c]+[bvh(NAV[0])], 'GAIVOTA'); c != 'ferve' and cruza(f, [bvh(g_[0]) for g_ in GEN if g_[0].location.z > -100], [q for q in PAR[c] if 'cais' not in q[3]], 'GENTE'); cruza(f, [x for L_ in pp.values() for x in L_], [q for q in PAR[c] if 'cais' not in q[3]], 'PESSOA')
            if c == 'seco':
                if c not in PAR: PAR[c] = [bvh(o) for o in G_('seco') if not o.name.startswith(('terra', 'poca', 'lanterna', 'gente', 'm_gente')) and o not in FILA_+LAN]
                F_ = [bvh(o) for o in FILA_]; cruza(f, F_, PAR[c], 'FILA'); [cruza(f, [F_[i]], F_[:i], 'FILA') for i in range(1, len(F_))]; cruza(f, [x for L_ in pp.values() for x in L_], F_+PAR[c], 'PESSOA')
            if c in ('crianca', 'adulto', 'velho', 'fecha', 'alivio'):
                if c not in PAR: PAR[c] = [bvh(p[0]) for p in PECAS if not p[0].hide_render], [bvh(o) for o, _ in CASA if not o.hide_render]+[bvh(o) for o in GR['obra'] if o.name.startswith(('sobras', 'bagulho')) and not o.hide_render]
                PC_, CS_ = PAR[c]; GU = [bvh(o) for o in GUI]; cruza(f, GU, PC_+CS_, 'GUINDASTE'); viv = [o for o in (PAREDE, ONIB, GANCHO) if not o.hide_render]; tr = [bvh(o) for o in (TRIPE, BANCA) if not o.hide_render]; cruza(f, [bvh(o) for o in viv], PC_+CS_+tr, 'CARGA'); FI = [bvh(o) for o, q in FIL2 if not o.hide_render]; cruza(f, FI, PC_+CS_+tr+[bvh(o) for o in viv], 'GENTE'); cruza(f, [x for L_ in pp.values() for x in L_], CS_+tr+FI, 'PESSOA')
                for o, n_ in ((PASSA, 'CONTÊINER'), (CHAPA, 'CHAPA')): (not o.hide_render) and [cruza(f, [bvh(o)], [y for y in L_ if n_ == 'CONTÊINER' or 'mao' not in y[3]], n_+' ('+k_+')', 6) for k_, L_ in pp.items()]
                CA = [bvh(o) for o, *_ in CASCA if not o.hide_render and o.location.y > 84]; CA and cruza(f, GU, CA, 'GUINDASTE')
            v0 = cam.matrix_world.translation; d0 = cam.matrix_world.to_3x3()@V((0, 0, -1)); VLU.update(); hit = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), v0, d0, distance=.35); hit[0] and hit[4] and not hit[4].hide_render and (print('CAM', f, hit[4].name, [round(q, 2) for q in v0], [round(q, 2) for q in hit[1]], [round(q, 2) for q in hit[4].location]), marca)[1](f, 'CÂMERA encostada em '+hit[4].name.split('.')[0], 1)
        print('visto', c, flush=True)
    for k, v in ACH.items(): m = max(v, key=lambda w: w[1]); print(k, '| quadros', len(v), 'de', v[0][0], 'a', v[-1][0], '| pior', m[0], 'com', m[1])
if 'pe' in PARTE:
    for (a, b, H_) in ((648, 792, (mae_s, cri_s, POVO[0])),):
        Q = {h.nome: [] for h in H_}
        for f in range(a, b): cena(f, f == a); [Q[h.nome].append([(o.matrix_world@V((0, 0, .02)))[:] for o in h.pes]) for h in H_]
        for h in H_:
            q = np.array(Q[h.nome]); esc = 0.; cont = 0
            for i in (0, 1):
                z = q[:, i, 2]-np.array([alt(x, y) for x, y, _ in q[:, i]]); v = np.hypot(*np.diff(q[:, i, :2], axis=0).T)*30; ch = (z[1:] < .032*h.raiz.scale.x+.004) & (z[:-1] < .032*h.raiz.scale.x+.004); esc = max(esc, float(np.percentile(v[ch], 90)) if ch.any() else 0); cont += int(ch.sum()); d = q[1:, i, :2]-q[:-1, i, :2]; ar = z[1:] > .06*h.raiz.scale.x; fr = d@np.array((-.93, -.37)); print('PÉ', h.nome, 'ED'[i], '| no chão: velocidade (m/s) mediana %.3f, pior 10%% %.3f' % (np.median(v[ch]) if ch.any() else -1, np.percentile(v[ch], 90) if ch.any() else -1), '| no ar: anda para a frente em', round(float((fr[ar] > 0).mean())*100) if ar.any() else None, '% dos quadros')
print('FIM')
