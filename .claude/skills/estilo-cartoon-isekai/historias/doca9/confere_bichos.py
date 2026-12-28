"""Confere os bichos da cidade verde: ninguém atravessa ninguém, nem carro, tronco, parede ou pedra. python confere_bichos.py [passo]   (só malha, sem render)"""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); PASSO = int(sys.argv[1]) if len(sys.argv) > 1 else 12; sys.argv = ['cidade_verde.py', '/tmp', '0', '1', '1', '270', '1']
X = open(os.path.join(AQ, 'cidade_verde.py')).read(); __file__ = os.path.join(AQ, 'cidade_verde.py'); exec(compile(X[:X.index('# ==== fim da parte relida ====')], 'verde', 'exec'), globals()); from mathutils.bvhtree import BVHTree; import collections, time
def malha(o):
    m = o.data; n = len(m.vertices); v = np.empty(n*3); m.vertices.foreach_get('co', v); W = np.array(o.matrix_world); return v.reshape(-1, 3)@W[:3, :3].T+W[:3, 3]
def faces(o): m = o.data; m.calc_loop_triangles(); t = np.empty(len(m.loop_triangles)*3, int); m.loop_triangles.foreach_get('vertices', t); return t.reshape(-1, 3)
bpy.context.view_layer.update(); PELES = {id(b): [p[1] for p in b.P if p[0] == 'pele'] for b in CAV+CER+CAP}; DO = lambda P: next((getattr(P, k) for k in ('o', 'ob', 'obj') if hasattr(P, k)), None); VIVO = {DO(p[1]) for b in CAV+CER+CAP for p in b.P}|{o for b in CAV+CER+CAP for o in b.objetos()}
mole = ('capim', 'tufo', 'flor', 'folha', 'hera', 'mato', 'agua', 'polen', 'trilha', 'espuma', 'gota', 'reflexo', 'ceu', 'solo', 'chao', 'praia', 'areia', 'rio', 'margem', 'samamb', 'junco'); FIXO = {}; pulou = collections.Counter()
for o in sc.objects:
    if o.type != 'MESH' or o in VIVO or not len(o.data.polygons): continue
    if any(k in o.name.lower() for k in mole): pulou[o.name.split('.')[0]] += 1; continue
    v = malha(o); f = faces(o); c = v[f]; m = (c[..., 2].min(1) < 6)&(c[..., 1].max(1) > 40)&(c[..., 1].min(1) < 190)&(np.abs(c[..., 0].mean(1)) < 60)
    if m.any(): FIXO[o.name] = (v, f[m], c[m].min(1), c[m].max(1))
print('peças fixas perto do caminho:', len(FIXO), collections.Counter(k.split('.')[0] for k in FIXO).most_common(40)); print('pulou (mole):', dict(pulou)); mal = collections.Counter(); T0 = time.time()
for nome, a, b in CENAS[2:]:
    for q in range(a, b, PASSO):
        EF.clear(); EXTRA.clear(); FN[nome]((q-a)/30, b-a, q, q == a); bpy.context.view_layer.update(); A = []
        for i, B_ in enumerate(VIVOS[nome]):
            for P in PELES[id(B_)][:1]:
                o = DO(P)
                if o is None or o.hide_render: continue
                v = malha(o); f = faces(o); ch = np.array([piso(*v[k, :2]) for k in v[:, 2].argsort()[:1]])[0]; f = f[v[f][..., 2].min(1) > ch+.12]; A.append((i, BVHTree.FromPolygons(v.tolist(), f.tolist()), v.min(0), v.max(0)))
        for k, (i, t, lo, hi) in enumerate(A):
            for j, t2, l2, h2 in A[:k]:
                if (lo < h2).all() and (l2 < hi).all() and (n := len(t.overlap(t2))): mal[(nome, 'bicho', i, j)] += 1; mal[(nome, 'bicho', i, j)] == 1 and print('  ', nome, q, 'bicho', i, 'com', j, n)
            for no, (v, f, fl, fh) in FIXO.items():
                m = (fl < hi).all(1)&(fh > lo).all(1)
                if m.any() and (n := len(t.overlap(BVHTree.FromPolygons(v.tolist() if len(v) < 5000 else v[np.unique(f[m])].tolist(), (f[m] if len(v) < 5000 else np.unique(f[m], return_inverse=True)[1].reshape(-1, 3)).tolist())))): mal[(nome, no, i)] += 1; mal[(nome, no, i)] == 1 and print('  ', nome, q, 'bicho', i, 'com', no, n, 'faces')
    print(nome, 'visto', round(time.time()-T0, 1), 's', flush=True)
# prova de que o teste enxerga: o mesmo bicho contra ele mesmo empurrado meio metro tem que acusar
o = DO(PELES[id(CAP[0])][0]); v = malha(o); f = faces(o); w = v+[.3, 0, 0]; print('controle (tem que ser > 0):', len(BVHTree.FromPolygons(v.tolist(), f.tolist()).overlap(BVHTree.FromPolygons(w.tolist(), f.tolist()))), 'bichos por cena', {k: len(x) for k, x in VIVOS.items()})
print('RESULTADO', dict(mal) or 'ninguém atravessa nada')
