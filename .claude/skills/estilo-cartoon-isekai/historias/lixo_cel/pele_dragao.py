"""MAPA DO CORPO DO DRAGÃO: para cada ponto da pele, onde ele fica no bicho. É o que deixa pintar placa na barriga, escama em fileira e asa em degradê, em vez de textura sorteada.
marca(objeto, armadura) grava na malha: esp (metros ao longo da espinha, 0 = ponta do rabo), volta (0 dorso .. 1 barriga), arco (metros a partir do dorso), tronco (1 = rabo, corpo, pescoço), pata (0 ombro .. 1 garra), dedo (distância até o osso da asa), borda (0 perto do braço da asa .. 1 na ponta da pele), oco (1 aberto .. 0 dobra funda), cabeca, longe_olho"""
import numpy as np, bpy, os
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
AQ = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(AQ, '..', '..', 'assets', 'bichos', 'dragao_pele.npz')
def _linha(v, P):
    """ponto mais perto numa linha quebrada: (distância, metros ao longo, direção, ponto)"""
    P = np.array(P, float); L = np.linalg.norm(np.diff(P, axis=0), axis=1); ac = np.r_[0, np.cumsum(L)]; m = np.full(len(v), 1e9); s = np.zeros(len(v)); q = np.zeros_like(v); d = np.zeros_like(v)
    for i in range(len(L)):
        t = (P[i+1]-P[i])/L[i]; u = np.clip(((v-P[i])@t), 0 if i else -1e9, L[i] if i < len(L)-1 else 1e9); c = P[i]+u[:, None]*t; e = np.linalg.norm(v-c, axis=1); k = e < m; m[k] = e[k]; s[k] = ac[i]+u[k]; q[k] = c[k]; d[k] = t
    return m, s, d, q
def calcula(o, arm):
    bs = arm.data.bones; v = np.array([x.co[:] for x in o.data.vertices]); n = np.array([x.normal[:] for x in o.data.vertices]); G = {g.index: g.name for g in o.vertex_groups}; peso = lambda f: np.array([sum(q.weight for q in x.groups if f(G[q.group])) for x in o.data.vertices]); h = lambda k: np.array(bs[k].head_local); t = lambda k: np.array(bs[k].tail_local); acha = lambda *p: sorted([b.name for b in bs if any(b.name.startswith(q) for q in p)], key=lambda x: int(x.rsplit('_', 1)[1]))
    rabo = [b for b in acha('DEF-tail')]; esp = [b for b in acha('DEF-Spine')]; pes = [b for b in acha('DEF-neck')]; P = [t(rabo[-1])]+[h(b) for b in rabo[::-1]]+[h(b) for b in esp[1:]]+[h(b) for b in pes]+[t(pes[-1])]
    R = {}; _, s, d, q = _linha(v, P); up = np.array([0, 0, 1.])-d*d[:, 2:3]; up = np.where(np.linalg.norm(up, axis=1, keepdims=True) < .25, np.array([0, 1., 0]), up)   # pescoço em pé: o dorso dele é o lado de trás
    k = np.clip(np.linalg.norm(np.array([0, 0, 1.])-d*d[:, 2:3], axis=1, keepdims=True), 0, 1); up = (np.array([0, 0, 1.])-d*d[:, 2:3])*k+np.array([0, 1., 0])*np.clip(d[:, 2:3], 0, 1)*(1.1-k); up /= np.maximum(np.linalg.norm(up, axis=1, keepdims=True), 1e-6); w = v-q; w -= d*(w*d).sum(1, keepdims=True); r = np.linalg.norm(w, axis=1); a = np.arccos(np.clip((w*up).sum(1)/np.maximum(r, 1e-6), -1, 1))
    R['esp'] = s; R['volta'] = a/np.pi; ord_ = np.argsort(s); tr = 1-peso(lambda g: any(x in g for x in ('arm', 'palm', 'f_', 'finger', 'thumb', 'toe', 'thigh', 'shin', 'foot', 'neck.004', 'lid', 'Bone', 'eye', 'brow', 'jaw', 'Teeth')) or 'Wing' in g); R['tronco'] = np.clip(tr, 0, 1)
    raio = np.interp(s, np.linspace(0, s.max(), 60), [np.median(r[(abs(s-x) < s.max()/50) & (tr > .6)]) if ((abs(s-x) < s.max()/50) & (tr > .6)).sum() > 4 else .2 for x in np.linspace(0, s.max(), 60)]); R['arco'] = a*raio
    pata = np.zeros(len(v))
    for L_, R_ in (('L', 'E'), ('R', 'D')):
        for pre in (('DEF-upper_arm', 'DEF-forearm', 'DEF-palm'), ('DEF-thigh', 'DEF-shin', 'DEF-foot', 'DEF-toe', 'DEF-palm')):
            B = [b for b in acha(*pre) if '.'+L_ in b]; at = pre[0] == 'DEF-thigh'; B = [b for b in B if ('palm' not in b) or (('.001' in b.split('_')[0][-5:] or '.002_' in b) == at)]; corr = [b for b in B if 'palm' not in b]; Q = [h(b) for b in corr]+[t(corr[-1])]; w_ = peso(lambda g: g in B or (any(x in g for x in ('f_', 'finger', 'thumb', 'toe')) and '.'+L_ in g)); _, x, _, _ = _linha(v, Q); tot = np.linalg.norm(np.diff(np.array(Q), axis=0), axis=1).sum(); pata = np.maximum(pata, np.clip(x/(tot*1.12), 0, 1)*np.clip(w_*1.2, 0, 1))
    R['pata'] = np.maximum(pata, np.clip(peso(lambda g: any(x in g for x in ('palm', 'f_', 'finger', 'thumb', 'toe')))*1.3, 0, 1)); dm = np.full(len(v), 1e9); bo = np.zeros(len(v))
    for L_ in 'LR':
        B = [b for b in acha('DEF-Wing_Fold', 'DEF-Wing_Base') if '.'+L_ in b]; lado = (v[:, 0] > 0) == (h(B[0])[0] > 0)
        for b in B: m, x, _, _ = _linha(v, [h(b), t(b)]); u = np.clip(x/np.linalg.norm(t(b)-h(b)), 0, 1); m = np.where(lado, m, 1e9); dm = np.minimum(dm, m)
    R['dedo'] = dm; R['asa'] = np.clip(peso(lambda g: 'Wing' in g and 'Base' not in g)*1.25, 0, 1); pr = [_linha(v, [h(b) for b in acha('DEF-Wing_Fold_1.'+L_, 'DEF-Wing_Fold_2')if '.'+L_ in b]+[t([b for b in acha('DEF-Wing_Fold_2') if '.'+L_ in b][-1])])[0] for L_ in 'LR']; R['borda'] = np.clip(np.minimum(*pr)/7., 0, 1); R['cabeca'] = np.clip(peso(lambda g: any(x in g for x in ('neck.004', 'lid', 'Bone', 'eye', 'brow', 'jaw', 'Teeth'))), 0, 1)
    ol = [h(b) for b in acha('DEF-eye_master')]; R['longe_olho'] = np.min([np.linalg.norm(v-e, axis=1) for e in ol], axis=0)
    T = BVHTree.FromObject(o, _reto(o)); g = np.random.default_rng(1); D = g.normal(size=(40, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True); oc = np.zeros(len(v))
    for i in range(len(v)):
        ni = n[i]; p = V(v[i]+ni*.03); L = 0; c = 0.
        for x in D: x = x if x@ni > 0 else -x; k = float(x@ni); H = T.ray_cast(p, V(x), 2.2); L += k; c += k*(1. if H[0] is None else min(1., (H[3]/2.2)**.7))
        oc[i] = c/L
    R['oco'] = oc; return R
class _Reto: pass
def _reto(o):
    """a malha sem o esqueleto nem o contorno: a mesma forma dos pontos lidos"""
    for m in o.modifiers: m.show_viewport = False
    bpy.context.view_layer.update(); return bpy.context.evaluated_depsgraph_get()
def marca(o, arm):
    if os.path.exists(CACHE): R = dict(np.load(CACHE))
    else:
        R = calcula(o, arm); np.savez_compressed(CACHE, **{k: x.astype(np.float32) for k, x in R.items()})
        for m in o.modifiers: m.show_viewport = True
    for k, x in R.items(): a = o.data.attributes.get(k) or o.data.attributes.new(k, 'FLOAT', 'POINT'); a.data.foreach_set('value', x.astype(np.float32))
    return R
def alisa(o, voltas=14, f=.55):
    """tira os calombos do peito, da barriga e do lado do corpo. Os pontos repetidos na costura andam juntos, senão a pele abre no meio"""
    me = o.data; n = len(me.vertices); v = np.empty(n*3); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); at = lambda k: np.array([x.value for x in me.attributes[k].data]); passo = lambda x, a, b: np.clip((x-a)/(b-a), 0, 1)
    _, u, inv = np.unique(np.round(v, 4), axis=0, return_index=True, return_inverse=True); inv = inv.ravel(); m = len(u); p = v[u].copy(); e = np.empty(len(me.edges)*2, int); me.edges.foreach_get('vertices', e); e = np.unique(np.sort(inv[e.reshape(-1, 2)], axis=1), axis=0); e = e[e[:, 0] != e[:, 1]]; gr = np.bincount(e.ravel(), minlength=m)[:, None]
    w = passo(at('tronco'), .55, .95)*passo(at('volta'), .34, .52)*(1-passo(at('cabeca'), 0, .3))*(1-passo(at('pata'), 0, .12))*passo(at('esp'), 11.5, 13.)*passo(at('longe_olho'), 1.5, 2.6); pw = np.zeros(m); np.maximum.at(pw, inv, w); pw = pw[:, None]
    for _ in range(voltas):
        for q in (f, -f*1.04): # vai e volta: tira o calombo sem murchar o corpo
            s = np.zeros_like(p); np.add.at(s, e[:, 0], p[e[:, 1]]); np.add.at(s, e[:, 1], p[e[:, 0]]); p += (s/np.maximum(gr, 1)-p)*pw*q
    me.vertices.foreach_set('co', p[inv].ravel()); me.update()
