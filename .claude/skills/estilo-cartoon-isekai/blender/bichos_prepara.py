"""Prepara os outros bichos baixados (Sketchfab, CC BY 4.0): cervo "Walk Deer", de Eseyeyo, com a caminhada do autor; capivara "Capybara", de artoire, com o esqueleto do autor (a caminhada é nossa, em bichos3d.py).
python bichos_prepara.py cervo|capivara <modelo.glb> <saida.npz>      (metros, frente = -Y, chão em z = 0)"""
import sys, os, numpy as np, bpy, scipy.sparse as sp, scipy.sparse.csgraph as cg; from cavalo_prepara import solda, quadras, viz, normais, suave
def abre(arq): bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=arq); return bpy.context.scene
def tri(o): m = o.data; m.calc_loop_triangles(); n = len(m.loop_triangles); F = np.empty(n*3, int); m.loop_triangles.foreach_get('vertices', F); K = np.empty(n*3, int); m.loop_triangles.foreach_get('loops', K); uv = np.empty(len(m.loops)*2); m.uv_layers[0].data.foreach_get('uv', uv); return F.reshape(-1, 3), uv.reshape(-1, 2)[K].reshape(-1, 3, 2)
def cervo(arq, sai):
    sc = abre(arq); o = max((o for o in sc.objects if o.type == 'MESH'), key=lambda o: len(o.data.vertices)); f0, f1 = [int(x) for x in bpy.data.actions[0].frame_range]; L = []
    for f in range(f0, f1+1): sc.frame_set(f); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh(); v = np.empty(len(m.vertices)*3); m.vertices.foreach_get('co', v); W = np.array(e.matrix_world); L.append(v.reshape(-1, 3)@W[:3, :3].T+W[:3, 3]); e.to_mesh_clear()
    F, uv = tri(o); V, G, uv = solda(np.array(L)/20, F, uv); V = V*20; n = V.shape[1]; k = len(V)-1; u = np.linspace(0, 1, k+1)[:, None, None]; V = V-(V[-1]-V[0])[None]*u*1.; V = V[:k]   # fecha a volta sem tranco
    _, l = cg.connected_components(viz(G, n), False); g = np.argsort(-np.bincount(l)); olho = l != g[0]; s = .0088; V = np.stack([V[..., 0], V[..., 1]-10, V[..., 2]], -1)*s; v0 = V[0]; A = viz(G, n).tocoo(); D = sp.csr_matrix((np.linalg.norm(v0[A.row]-v0[A.col], axis=1), (A.row, A.col)), (n, n))
    z = V[..., 2].min(0); b = np.where((z < 4*s)&~olho)[0]; mm = V[:, b].mean(0); PA = dict(fe=b[(mm[:, 1] < 0)&(mm[:, 0] > 0)], fd=b[(mm[:, 1] < 0)&(mm[:, 0] <= 0)], te=b[(mm[:, 1] > 0)&(mm[:, 0] > 0)], td=b[(mm[:, 1] > 0)&(mm[:, 0] <= 0)]); AP = dict(fe=(18, 37), fd=(-1, 18), te=(1, 22), td=(22, 42)); PASSO = 88*s; PES = []; dist = []
    for q, (a, c) in AP.items():
        d = cg.dijkstra(D, indices=PA[q], min_only=True); dist.append(d); w = suave((.62-d)/.50); w[olho] = 0; J = np.arange(a, c+1); y = np.array([V[j % k, PA[q], 1].mean() for j in J]); al = J*PASSO/k; al = al+(y-al).mean(); dy = np.full(k, np.nan); dz = np.zeros(k)
        for j, x in zip(J, al-y): dy[j % k] = x
        T = np.arange(3*k); y3 = np.tile(dy, 3); ok = np.isfinite(y3); dy = np.interp(T, T[ok], y3[ok])[k:2*k]; h = np.array([V[j, PA[q], 2].min() for j in range(k)]); ap = np.isin(np.arange(k), J % k); dz = np.where(ap, -h, np.maximum(0, .006-h)); print(q, 'conserto (cm) max', round(np.abs(dy).max()*100, 1), 'altura', round(np.abs(dz).max()*100, 1)); V[..., 1] += dy[:, None]*w; V[..., 2] += dz[:, None]*w; PES.append((a/k, c/k, float(V[:, PA[q], 0].mean()), float(al[0]), float(al[-1])))
    v0 = V[0]; alto = v0[:, 2] > 150.5*s; M = viz(G, n).tocsr(); id_ = np.where(alto)[0]; _, c = cg.connected_components(M[id_][:, id_], False); chifre = np.zeros(n, bool)
    for q in np.unique(c): m = id_[c == q]; chifre[m] = v0[m, 2].max() > 165*s
    FQ, UQ = quadras(v0, G, uv); t = np.array([len(f) for f in FQ]); print('pontos', n, 'faces', len(FQ), 'quadriláteros', (t == 4).mean().round(2), 'chifre', chifre.sum(), 'passada', round(PASSO, 2))
    np.savez_compressed(sai, V=V.astype(np.float32), f=np.concatenate(FQ).astype(np.int32), t=t.astype(np.int8), uv=np.concatenate([np.array(u) for u in UQ]).astype(np.float32), olho=olho, chifre=chifre, perna=np.min(dist, 0).clip(0, 9).astype(np.float32), qual=np.argmin(dist, 0).astype(np.int8), PASSO=PASSO, pes=np.array(PES), N0=normais(v0, G).astype(np.float32))
def capivara(arq, sai):
    sc = abre(arq); sc.frame_set(240); O = [o for o in sc.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers)]; arm = next(o for o in sc.objects if o.type == 'ARMATURE'); print([(o.name, len(o.data.vertices), [m.name for m in o.data.materials]) for o in O]); no = [b.name for b in arm.data.bones]; ix = {x: i for i, x in enumerate(no)}; Mr = np.array([np.array(arm.matrix_world@b.matrix_local) for b in arm.data.bones]); pai = np.array([ix[b.parent.name] if b.parent else -1 for b in arm.data.bones]); pp = np.array([np.array((arm.matrix_world@arm.pose.bones[x].matrix)) for x in no])
    P, B, W, F, U, MA, n0 = [], [], [], [], [], [], 0
    for q, o in enumerate(O):
        f, uv = tri(o); v = np.array([tuple(o.matrix_world@x.co) for x in o.data.vertices]); gi = [ix.get(g.name, 0) for g in o.vertex_groups]; bi, we = np.zeros((len(v), 4), int), np.zeros((len(v), 4))
        for i, x in enumerate(o.data.vertices):
            for k, g in enumerate(sorted(x.groups, key=lambda g: -g.weight)[:4]): bi[i, k] = gi[g.group]; we[i, k] = g.weight
        P.append(v); B.append(bi); W.append(we/np.maximum(we.sum(1, keepdims=True), 1e-9)); F.append(f+n0); U.append(uv); MA.append(np.full(len(f), q)); n0 += len(v)
    P, B, W, F, U, MA = [np.concatenate(x) for x in (P, B, W, F, U, MA)]; e = [o for o in sc.objects if o.type == 'MESH' and o.name.startswith('Eyes')]; EY = []
    for o in e: v = np.array([tuple(o.matrix_world@x.co) for x in o.data.vertices]); f, uv = tri(o); EY.append((v, f)); print('olho', o.name, v.min(0).round(1), v.max(0).round(1), o.parent.name, o.parent_bone)
    X = np.einsum('nk,nkij->nij', W, (pp@np.linalg.inv(Mr))[B]); Q = np.einsum('nij,nj->ni', X, np.concatenate([P, np.ones((len(P), 1))], 1))[:, :3]; dg = bpy.context.evaluated_depsgraph_get(); ev = O[0].evaluated_get(dg); m = ev.to_mesh(); t = np.array([tuple(O[0].matrix_world@x.co) for x in m.vertices]); print('minha pele contra a do Blender', np.abs(Q[:len(t)]-t).max().round(3), 'caixa', Q.min(0).round(1), Q.max(0).round(1)); im = []
    for i in bpy.data.images:
        if i.size[0] > 8: p = os.path.splitext(sai)[0]+'_'+i.name.replace('.', '_')+'.png'; print(i.name, tuple(i.size)); im.append(i.name); i.filepath_raw = p; i.file_format = 'PNG'; i.save()
    for o in O:
        for m in o.data.materials: print(o.name, m.name, [(x.image.name, [l.to_socket.name for s_ in x.outputs for l in s_.links]) for x in m.node_tree.nodes if x.type == 'TEX_IMAGE' and x.image])
    np.savez_compressed(sai, P=P.astype(np.float32), B=B.astype(np.int8), W=W.astype(np.float32), F=F.astype(np.int32), U=U.astype(np.float32), MA=MA.astype(np.int8), Mr=Mr, pai=pai, no=np.array(no), pp=pp, ov=np.concatenate([v for v, f in EY]).astype(np.float32), of=np.concatenate([f+sum(len(x[0]) for x in EY[:i]) for i, (v, f) in enumerate(EY)]).astype(np.int32))
if __name__ == '__main__': dict(cervo=cervo, capivara=capivara)[sys.argv[1]](*sys.argv[2:4])
