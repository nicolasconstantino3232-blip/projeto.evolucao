"""Prepara o cavalo baixado: "Horse Run Cycle On Place", de Amitesh Nandan (Sketchfab, CC BY 4.0). Solda a malha, junta em quadriláteros, crava o casco no chão, acha crina e rabo e simula os fios com vento e gravidade.
python cavalo_prepara.py <modelo.glb> <saida.npz>      (malha em metros, frente = -Y, chão em z = 0, 12 poses por passada)"""
import sys, os, numpy as np, bpy, bmesh, scipy.sparse as sp, scipy.sparse.csgraph as cg; from scipy.interpolate import CubicSpline; from scipy.spatial import cKDTree
ESC, X0, YC, NF = .0988, 1.2, 1.13, 48; uni = lambda v: v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def le(arq):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=arq); sc = bpy.context.scene; o = max((o for o in sc.objects if o.type == 'MESH' and 'Disc' not in o.name), key=lambda o: len(o.data.vertices)); f0, f1 = [int(x) for x in bpy.data.actions[0].frame_range]; L = []
    for f in range(f0, f1):
        sc.frame_set(f); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh(); v = np.empty(len(m.vertices)*3); m.vertices.foreach_get('co', v); W = np.array(e.matrix_world); L.append(v.reshape(-1, 3)@W[:3, :3].T+W[:3, 3]); e.to_mesh_clear()
    m = o.data; m.calc_loop_triangles(); n = len(m.loop_triangles); F = np.empty(n*3, int); m.loop_triangles.foreach_get('vertices', F); K = np.empty(n*3, int); m.loop_triangles.foreach_get('loops', K); uv = np.empty(len(m.loops)*2); m.uv_layers[0].data.foreach_get('uv', uv)
    img = next(i for i in bpy.data.images if i.size[0] > 8); px = np.array(img.pixels[:], np.float32).reshape(img.size[1], img.size[0], 4)[..., :3]; img.filepath_raw = os.path.splitext(SAI)[0]+'.png'; img.file_format = 'PNG'; img.save(); return np.array(L), F.reshape(-1, 3), uv.reshape(-1, 2)[K].reshape(-1, 3, 2), px
def solda(V, F, uv):
    K = np.round(V.transpose(1, 0, 2).reshape(V.shape[1], -1)/2e-3).astype(np.int64); _, i0, inv = np.unique(K, axis=0, return_index=True, return_inverse=True); G = inv.ravel()[F]; ok = (G[:, 0] != G[:, 1])&(G[:, 1] != G[:, 2])&(G[:, 2] != G[:, 0]); return V[:, i0], G[ok], uv[ok]
def quadras(P, G, uv):
    """triângulos de volta a quadriláteros, para a malha alisar sem vinco"""
    F, U, k = [], [], 0   # o glTF parte cada quadrilátero em dois triângulos seguidos
    while k < len(G):
        a = list(G[k]); b = list(G[k+1]) if k+1 < len(G) else []; com = [x for x in a if x in b]
        if len(com) == 2:
            so = next(x for x in b if x not in com); ia = next(t for t in range(3) if a[t] not in com); q = [a[ia], a[(ia+1) % 3], so, a[(ia+2) % 3]]; u = [uv[k][ia], uv[k][(ia+1) % 3], uv[k+1][b.index(so)], uv[k][(ia+2) % 3]]; F.append([int(x) for x in q]); U.append([tuple(x) for x in u]); k += 2
        else: F.append([int(x) for x in a]); U.append([tuple(x) for x in uv[k]]); k += 1
    return F, U
def viz(G, n): return sp.csr_matrix((np.ones(len(G)*6), (np.r_[G[:, 0], G[:, 1], G[:, 2], G[:, 1], G[:, 2], G[:, 0]], np.r_[G[:, 1], G[:, 2], G[:, 0], G[:, 0], G[:, 1], G[:, 2]])), (n, n))
def normais(P, G): f = np.cross(P[G[:, 1]]-P[G[:, 0]], P[G[:, 2]]-P[G[:, 0]]); N = np.zeros_like(P); [np.add.at(N, G[:, k], f) for k in range(3)]; return uni(N)
def suave(x): x = np.clip(x, 0, 1); return x*x*(3-2*x)
if __name__ == '__main__':
    arq, SAI = sys.argv[1:3]; V, F, uv, px = le(arq); V, G, uv = solda(V, F, uv); n = V.shape[1]; V = np.stack([(V[..., 1]-YC)*ESC, -(V[..., 0]-X0)*ESC, (V[..., 2]-.10)*ESC], -1); _, parte = cg.connected_components(viz(G, n), False); corpo = parte == np.bincount(parte).argmax()
    # a córnea opaca sai: por baixo dela está o olho pintado pelo artista
    ce = V[2]; fora = np.zeros(n, bool)
    for p in np.unique(parte[~corpo]):
        m = parte == p; par = [q for q in np.unique(parte[~corpo]) if q != p and np.linalg.norm(ce[parte == q].mean(0)-ce[m].mean(0)) < .01]
        if par and np.ptp(ce[m][:, 0]) >= max(np.ptp(ce[parte == q][:, 0]) for q in par): fora |= m
    uvv = np.zeros((n, 2)); ct = np.zeros(n); [np.add.at(uvv, G[:, k], uv[:, k]) for k in range(3)]; [np.add.at(ct, G[:, k], 1) for k in range(3)]; uvv /= ct[:, None]; ilha = lambda x0, y0, x1, y1: (uv[..., 0].min(1)*1024 > x0)&(uv[..., 0].max(1)*1024 < x1)&((1-uv[..., 1]).min(1)*1024 > y0)&((1-uv[..., 1]).max(1)*1024 < y1)
    frabo = ilha(365, 868, 645, 1024); rabo = np.unique(G[frabo]); boca = np.unique(G[ilha(735, 0, 1024, 262)|ilha(498, 200, 625, 312)&(uv[..., 0].min(1)*1024 > 498)]); olho = np.zeros(n, bool); olho[~corpo&~fora] = True; print('vértices', n, 'rabo', len(rabo), 'boca', len(boca), 'olho', olho.sum(), 'córnea', fora.sum())
    # ---------- casco no chão ----------
    baixo = np.where(corpo&(V[..., 2].min(0) < .066))[0]; mx = V[:, baixo, 1].mean(0); PA = {}
    for nome, a in (('t', mx > -.0), ('f', mx <= 0)):
        c = V[:, baixo, 0].mean(0); PA[nome+'e'] = baixo[a&(c > 0)]; PA[nome+'d'] = baixo[a&(c <= 0)]
    A = viz(G, n).tocoo(); D = sp.csr_matrix((np.linalg.norm(V[2][A.row]-V[2][A.col], axis=1), (A.row, A.col)), (n, n)); fi12 = np.arange(12)/12; APO = dict(td=(8, 9), te=(9, 10, 11), fd=(12,), fe=(1, 2, 3)); vel = []
    for k, q in APO.items(): y = np.array([V[j % 12, PA[k], 1].mean() for j in q]); vel += list(np.diff(y))
    PASSO = 12*float(np.median(vel)); print('passada', round(PASSO, 3), 'm; por quadro', np.round(vel, 3)); PES = {}
    for k, q in APO.items():
        d = cg.dijkstra(D, indices=PA[k], min_only=True); w = suave((.92-d)/.72); w[~corpo] = 0; y = np.array([V[j % 12, PA[k], 1].mean() for j in q]); alvo = np.array(q)*PASSO/12; c0 = (y-alvo).mean(); dy = np.zeros(12); dz = np.zeros(12)
        for j, a in zip(q, y): dy[j % 12] = alvo[q.index(j)]+c0-a
        for j in range(12): z = V[j, PA[k], 2].min(); dz[j] = -z if j in [x % 12 for x in q] else max(0, .004-z)
        for a, b in ((q[0]-1, q[0]), (q[-1]+1, q[-1])): dy[a % 12] = dy[b % 12]*.5
        V[..., 1] += dy[:, None]*w; V[..., 2] += dz[:, None]*w; t0, t1 = q[0]-.35, q[-1]+.45; PES[k] = (t0/12, t1/12, float(V[:, PA[k], 0].mean()), float(t0*PASSO/12+c0), float(t1*PASSO/12+c0)); print(k, 'conserto do escorregão (cm)', np.round(dy*100, 1), 'altura', np.round(dz*100, 1))
    dist = {k: cg.dijkstra(D, indices=PA[k], min_only=True) for k in PA}; perna = np.min([dist[k] for k in PA], 0)
    # ---------- cor da textura em cada ponto e média em volta ----------
    ix = np.clip((uvv*1024).astype(int), 0, 1023); lum = px[ix[:, 1], ix[:, 0]]@np.array([.3, .59, .11]); M = viz(G, n)+sp.eye(n); M = sp.diags(1/np.asarray(M.sum(1)).ravel())@M; me = lum.copy()
    for _ in range(14): me = M@me
    # ---------- fios: 48 poses, vento contra, gravidade, batendo no pescoço ----------
    S = CubicSpline(np.arange(13)/12, np.concatenate([V, V[:1]]), bc_type='periodic'); V48 = S(np.arange(NF)/NF); T = PASSO/8.0; ve = 8.0; g = np.random.default_rng(4); r2 = V[2]; mid = corpo&(np.abs(r2[:, 0]) < .004); X = -r2[:, 1]/ESC+X0; Z = r2[:, 2]/ESC+.1; cr = np.where(mid&(X > 5.2)&(X < 13.3)&(Z > 15.6+np.maximum(0, X-5.2)*.36))[0]; cr = cr[np.argsort(X[cr])]; print('crista', len(cr), X[cr].round(1))
    no48 = np.array([normais(v, G) for v in V48]); rb = [i for i in rabo]; xr = X[rb]; quem = np.array(rb)
    def eixo_rabo(v, m=9): x = -v[quem, 1]; b = np.linspace(xr.min(), xr.max(), m+1); return np.array([v[quem[(xr >= b[i])&(xr <= b[i+1]+1e-6)]].mean(0) if ((xr >= b[i])&(xr <= b[i+1])).any() else np.full(3, np.nan) for i in range(m)])[::-1]
    ER = np.array([eixo_rabo(v) for v in V48]); assert np.isfinite(ER).all(); print('eixo do rabo', ER[8].round(2).tolist())
    s_ = np.linspace(0, 1, len(cr)); NG = 44; ug = np.linspace(0, 1, NG)
    def raiz(j): # posição, tangente e para cima da crista
        p = np.stack([np.interp(ug, s_, V48[j][cr][:, k]) for k in range(3)], 1); t = uni(np.gradient(p, axis=0)); up = np.stack([np.interp(ug, s_, no48[j][cr][:, k]) for k in range(3)], 1); up[:, 0] = 0; return p, t, uni(up-t*(up*t).sum(1, keepdims=True))
    GUI = [(i, l_) for i in range(NG) for l_ in (-1, 0, 1)]; gi = np.array([a for a, b in GUI]); gl = np.array([b for a, b in GUI]); K = 12; comp = np.interp(ug, [0, .12, .5, .85, .93, 1.], [.34, .50, .64, .56, .40, .32])[gi]*(1-.10*np.abs(gl)); NT = 40; Kt = 16; ct_ = np.linspace(.92, 1.22, NT)[g.permutation(NT)]; ut = g.uniform(.0, .42, NT); at = g.uniform(0, 2*np.pi, NT)
    def ancora(j):
        p, t, up = raiz(j); la = np.array([1., 0, 0]); d = uni(up[gi]*.34+la*gl[:, None]*.85-t[gi]*.80); e = ER[j]; m = len(e); q = np.stack([np.interp(ut*(m-1), np.arange(m), e[:, k]) for k in range(3)], 1); tg = np.gradient(e, axis=0); tt = uni(np.stack([np.interp(ut*(m-1), np.arange(m), tg[:, k]) for k in range(3)], 1)); b = uni(np.cross(tt, [1, 0, 0])); a = uni(np.cross(b, tt)); of = a*np.cos(at)[:, None]+b*np.sin(at)[:, None]; return np.concatenate([p[gi], q+of*.022]), np.concatenate([d, uni(tt+of*.22)])
    KM = max(K, Kt); LG = np.concatenate([comp, ct_]); nn = np.r_[np.full(len(GUI), K), np.full(NT, Kt)]; seg = LG/(KM-1); R0, D0 = ancora(0); P = R0[:, None]+D0[:, None]*seg[:, None, None]*np.arange(KM)[None, :, None]; Q = P.copy(); SUB = 7; dt = T/NF/SUB; fas = g.uniform(0, 2*np.pi, (len(LG), 3)); arv = [cKDTree(v[corpo]) for v in V48]; nc = [m[corpo] for m in no48]; pc = [v[corpo] for v in V48]; SAIDA = np.zeros((NF, len(LG), KM, 3)); ANT = SAIDA.copy(); ehr = np.arange(len(LG)) >= len(GUI); rig = np.clip(1-np.arange(KM)/4., 0, 1)[None, :, None]; VT = 5
    for vol in range(VT):
        for j in range(NF):
            P0 = P.copy(); Ra, Da = ancora(j); Rb, Db = ancora((j+1) % NF)
            for k in range(SUB):
                u = (j+k/SUB)/NF*2*np.pi; a_ = (k+1)/SUB; R_ = Ra+(Rb-Ra)*a_; D_ = uni(Da+(Db-Da)*a_); ar = np.arange(KM)[None]/KM; raj = 1+.30*np.sin(u+fas[:, :1]*.35-ar*3.2)+.16*np.sin(2*u+fas[:, 1:2]-ar*5.); W = np.zeros_like(P); W[..., 1] = ve*raj*np.where(ehr, .92, .52)[:, None]*(.35+.65*np.minimum(1, ar*2.2)); W[..., 0] = 1.0*np.sin(u+fas[:, 2:3]*.5-ar*4)*np.where(ehr, 1., .8)[:, None]+.5*np.sin(2*u+fas[:, :1]-ar*6); W[..., 2] = 1.1*np.sin(u+fas[:, 1:2]*.4-ar*3.6)+np.where(ehr, .6, -.5)[:, None]
                ve_ = (P-Q)/dt; Q = P.copy(); ac = (W-ve_)*np.where(ehr, 4.2, 5.0)[:, None, None]; ac[..., 2] -= 9.8; ve_ = np.clip(ve_, -9, 9)*np.where(ehr, .955, .965)[:, None, None]; P = P+ve_*dt+ac*dt*dt; al = R_[:, None]+D_[:, None]*seg[:, None, None]*np.arange(KM)[None, :, None]; P += (al-P)*rig**2*.16
                for _ in range(5):
                    P[:, 0] = R_; P[:, 1] = R_+D_*seg[:, None]; d = P[:, 1:]-P[:, :-1]; l = np.linalg.norm(d, axis=-1, keepdims=True); c = d*(1-seg[:, None, None]/np.maximum(l, 1e-9)); c[:, 0] *= 1.; P[:, 1:] -= c*np.where(np.arange(KM-1) == 0, 1., .55)[None, :, None]; P[:, 2:-1] += c[:, 2:]*.45
                P[:, 2:-1] += (.5*(P[:, 1:-2]+P[:, 3:])-P[:, 2:-1])*.10   # fio tem alguma dureza: não faz cotovelo
                ja = (j+int(a_ > .5)) % NF; q = P[:, 2:].reshape(-1, 3); di, i = arv[ja].query(q, distance_upper_bound=.12); ok = np.isfinite(di); h = ((q[ok]-pc[ja][i[ok]])*nc[ja][i[ok]]).sum(1); e = np.maximum(0, .014-h); q[ok] += nc[ja][i[ok]]*e[:, None]; P[:, 2:] = q.reshape(P[:, 2:].shape); Q[:, 2:] += (P[:, 2:]-Q[:, 2:])*0
            if vol == VT-2: ANT[j] = P0
            if vol == VT-1: SAIDA[j] = P0
    print('uma volta contra a outra (cm)', round(float(np.abs(SAIDA-ANT).max()*100), 1)); w_ = suave((np.arange(NF)-NF*.4)/(NF*.6))[:, None, None, None]; SAIDA = SAIDA*(1-w_)+ANT*w_
    st = np.abs(np.diff(np.concatenate([SAIDA, SAIDA[:1]]), axis=0)).max((2, 3))*100; print('passo por fase', st.max(1).round(0).astype(int).tolist()); print('piores fios', np.argsort(-st.max(0))[:12].tolist(), 'crina', len(GUI)); np.save('/tmp/claude-0/s/638701535923/scratchpad/fios.npy', SAIDA)
    print('fios: salto na emenda (cm)', round(float(np.abs(SAIDA[1]-SAIDA[0]).max()*100), 1), 'maior passo', round(float(np.abs(np.diff(SAIDA, axis=0)).max()*100), 1))
    FQ, UQ = quadras(V[2], G, uv); fica = ~fora; tira = set(np.where(fora)[0]); srabo = set(rb); FQ2, UQ2 = [], []
    for f, u in zip(FQ, UQ):
        if not (set(f)&tira) and not (all(i in srabo for i in f)): FQ2.append(f); UQ2.append(u)
    usa = np.unique(np.concatenate([np.array(f) for f in FQ2])); mapa = np.full(n, -1); mapa[usa] = np.arange(len(usa)); FQ2 = [[int(mapa[i]) for i in f] for f in FQ2]; tam = np.array([len(f) for f in FQ2]); print('faces', len(FQ2), 'quadriláteros', (tam == 4).mean().round(2), 'pontos', len(usa))
    ch = np.zeros(n, bool); ch[boca] = True; cab = (X > 12.2)&corpo
    np.savez_compressed(SAI, V=V[:, usa].astype(np.float32), f=np.concatenate(FQ2).astype(np.int32), t=tam.astype(np.int8), uv=np.concatenate([np.array(u) for u in UQ2]).astype(np.float32), olho=olho[usa], boca=ch[usa], perna=perna[usa].astype(np.float32), qual=np.argmin([dist[k][usa] for k in ('fe', 'fd', 'te', 'td')], 0).astype(np.int8), rep=np.stack([V[2][usa][:, 0], X[usa], Z[usa]], 1).astype(np.float32), N2=no48[8][usa].astype(np.float32), me=me[usa].astype(np.float32), fios=SAIDA.astype(np.float32), ncrina=len(GUI), gi=gi, gl=gl, ng=NG, PASSO=PASSO, pes=np.array([PES[k] for k in ('fe', 'fd', 'te', 'td')])); print('PES', {k: np.round(v, 3) for k, v in PES.items()}, 'salvo', round(os.path.getsize(SAI)/1e6, 2), 'MB')
