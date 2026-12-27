"""BICHOS SOLTOS EM TAMANHO REAL: Cavalo(), Cervo(), Capivara(). Pelo curto = pele lisa com músculo, contorno de tinta, casco, crina e rabo em mechas que o vento leva.
Frente = -Y, z para cima, metros. A luz é a da cena (sol, sombra, água), não uma luz pintada: assim o bicho mora no lugar.
b = Cavalo('baio'); b.pose(pos, giro, **galope(fase))   fase em voltas (1.0 = uma passada). A pata de apoio fica cravada se o corpo andar PASSADA[...] metros por volta
prova: python manada.py <saida.png> <cavalo|cervo|capivara> <vistas|galope|andar> [largura]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bichos as BI; from bichos import *; from scipy.interpolate import CubicSpline; import floresta as fl
PI2 = 2*np.pi; _cache = {}; ESCULTOR = '2'   # troque quando mudar esculpe2
def risco(p, L, w, x0=.3, n=None):
    """0 a 1: quão perto o ponto está da linha (frente, alto) riscada no lado do corpo"""
    q = np.stack([-p[:, 1], p[:, 2]], 1); d = np.full(len(p), 9.)
    for a, b in zip(L[:-1], L[1:]): a, b = np.array(a), np.array(b); t = np.clip((q-a)@(b-a)/((b-a)@(b-a)), 0, 1); d = np.minimum(d, np.linalg.norm(q-a-t[:, None]*(b-a), axis=1))
    return np.exp(-(d/w)**2)*(passo(np.abs(n[:, 0]), x0, x0+.25) if n is not None else 1.)
def _mexe(s, k=None):
    """grava no passe 'mexe' quanto cada ponto andou desde o quadro anterior (metros)"""
    v = s.n('ShaderNodeAttribute', attribute_name='vel').outputs[0]; v = s.n('ShaderNodeVectorMath', {0: v, 'Scale': k}, operation='SCALE').outputs[0] if k is not None else v; s.n('ShaderNodeOutputAOV', {0: v}, aov_name='mexe')
def mat_couro():
    """pelo curto: cor da pele, brilho de músculo de raspão, um pouco de luz própria para a sombra não ficar preta"""
    if bpy.data.materials.get('couro_bicho'): return bpy.data.materials['couro_bicho']
    s = No('couro_bicho'); c = s.n('ShaderNodeAttribute', attribute_name='cor').outputs[0]; p = s.n('ShaderNodeAttribute', attribute_name='rep').outputs[1]; n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 5., 'Detail': 4.}).outputs[0]; c = s.mistura(1., c, s.rampa(n, [(.30, (.86, .85, .88, 1)), (.62, (1.07, 1.05, 1., 1))]), 'MULTIPLY')
    pi_ = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: (95., 13., 42.)}, operation='MULTIPLY').outputs[0], 'Scale': 1., 'Detail': 3., 'Roughness': .6}).outputs[0]; c = s.mistura(1., c, s.rampa(pi_, [(.34, (.80, .78, .84, 1)), (.47, (.98, .98, .98, 1)), (.60, (1.0, 1., 1., 1)), (.72, (1.16, 1.12, 1.03, 1))]), 'MULTIPLY')
    d = s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]; g = s.n('ShaderNodeBsdfGlossy', {0: (1, .93, .82, 1), 'Roughness': .55}).outputs[0]; f = s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeLayerWeight', {0: .35}).outputs[1], 1: .1, 2: .9, 3: .015, 4: .075}).outputs[0]; sh = s.n('ShaderNodeMixShader', {0: f, 1: d, 2: g}).outputs[0]
    sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeEmission', {0: s.mistura(1., c, (.80, .84, 1., 1), 'MULTIPLY'), 1: .16}).outputs[0]}).outputs[0]; _mexe(s); return s.fim(fl.com_nevoa(s, sh))
def mat_tinta():
    """contorno: casca do avesso, só o lado de trás aparece"""
    if bpy.data.materials.get('tinta_bicho'): return bpy.data.materials['tinta_bicho']
    s = No('tinta_bicho'); _mexe(s, s.n('ShaderNodeNewGeometry').outputs['Backfacing']); e = fl.com_nevoa(s, s.n('ShaderNodeEmission', {0: srgb('#1c1018')}).outputs[0]); return s.fim(s.n('ShaderNodeMixShader', {0: s.n('ShaderNodeNewGeometry').outputs['Backfacing'], 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: e}).outputs[0])
class Pele2:
    """malha que muda a cada quadro, com a casca do contorno por fora"""
    def __init__(s, nome, n, faces, cor, tinta=True, rep=None):
        if rep is not None and rep[1] is not None:   # faces viradas para fora, senão o contorno cobre a cor
            fora = 0.
            for q in list(faces)[::max(1, len(faces)//400)]: a, b, c = (rep[0][i] for i in list(q)[:3]); fora += float(np.cross(b-a, c-a)@rep[1][q[0]])
            if fora < 0: faces = [tuple(q)[::-1] for q in faces] if not isinstance(faces, np.ndarray) else faces[:, ::-1]
        c4 = np.concatenate([np.clip(cor, 0, 1.4), np.ones((n, 1))], 1); s.o = malha(nome, np.zeros((n, 3)), faces, mat_couro(), cor=c4); s.h = None; a_ = s.o.data.attributes.new('rep', 'FLOAT_VECTOR', 'POINT'); a_.data.foreach_set('vector', np.asarray(rep[0] if rep is not None else np.zeros((n, 3)), np.float32).ravel())
        if tinta: s.h = malha(nome+'_tinta', np.zeros((n, 3)), faces, mat_tinta()); s.h.visible_shadow = False; s.h.visible_glossy = False
    Q = None; mede = False
    def poe(s, P, N, esp=.006):
        if Pele2.mede: s.Q = P; return   # só anota onde estava no quadro anterior
        v = None if s.Q is None else (P-s.Q).astype(np.float32).ravel(); s.Q = None
        for o, X in ((s.o, P), (s.h, P+N*esp if s.h else None)):
            if not o: continue
            m = o.data; m.vertices.foreach_set('co', X.astype(np.float32).ravel())
            if v is not None: a = m.attributes.get('vel') or m.attributes.new('vel', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', v)
            m.update()
def esculpe2(prims, k=.045, kc=.016, kp=.008, vox=.0125, mole=.040):
    """massa em volta dos ossos, uma suavidade para o tronco, outra para a cabeça e outra para a pata"""
    A = np.array([p[1] for p in prims]); B = np.array([p[2] for p in prims]); r = max(max(p[3], p[4]) for p in prims)+.06; lo = np.minimum(A, B).min(0)-r; hi = np.maximum(A, B).max(0)+r; lo[0], hi[0] = -vox*np.ceil(-lo[0]/vox), vox*np.ceil(hi[0]/vox); X = np.stack(np.meshgrid(*[np.arange(l, h, vox) for l, h in zip(lo, hi)], indexing='ij'), -1).astype(np.float32)
    def dist(P, p): _, a, b, ra, rb, e = p; e = np.array([e[0], 1, e[1]], np.float32); q = (P-a.astype(np.float32))/e; ba = ((b-a)/e).astype(np.float32); t = np.clip((q@ba)/(ba@ba+1e-9), 0, 1); return (np.sqrt(((q-t[..., None]*ba)**2).sum(-1))-(ra+(rb-ra)*t))*min(1, e.min()*1.15)
    gr_ = lambda o: 'c' if o == 'cabeca' else 'p' if o[0] in 'ft' and o[1] in '23' else ''
    def massa(P, so=None):
        gr = {}
        for p in prims: ca = gr_(p[0]); q = {'c': kc, 'p': kp, '': k}[ca]; gr[ca] = gr.get(ca, 0)+np.exp(-np.clip(dist(P, p)/q, -40, 40))
        L = [-{'c': kc, 'p': kp, '': k}[ca]*np.log(x+1e-30) for ca, x in gr.items()]; return -.020*np.log(sum(np.exp(-np.clip(x/.020, -40, 40)) for x in L)+1e-30)
    S = massa(X).astype(np.float32); v, f, n, _ = marching_cubes(S, 0, spacing=(vox,)*3); v = v+lo; n = uni(n); f = f[:, ::-1]
    if np.mean(massa(v+n*.01)) < 0: n = -n
    os_ = sorted({p[0] for p in prims}); D = np.full((len(v), len(os_)), 9.)
    for p in prims: j = os_.index(p[0]); D[:, j] = np.minimum(D[:, j], dist(v, p))
    lado = np.array([(-1 if o.endswith('-1') else 1 if o[0] in 'ft' and o[1].isdigit() else 0) for o in os_]); D = D+np.where((lado[None]*v[:, :1]) < -.01, .3, 0)   # a perna de um lado não puxa a do outro
    W = np.exp(-(D-D.min(1, keepdims=True))/mole); W[W < .02] = 0; W /= W.sum(1, keepdims=True); ao = np.clip(massa(v+n*.07)/.07, 0, 1); return v, f, n, W, os_, ao
class Solto(Quadrupede):
    """bicho de casco: a ponta da pata (coroa do casco) é o alvo; o casco tem giro próprio e fica chapado no chão"""
    esc = 1.; cabecao = 1.; tinta = .006; sola = None
    def ossos(s, p):
        pes = p['pes']; z_ = dict(u=0., z=0.); J = super().ossos({**p, 'pes': {k: z_ for k in ('fe', 'fd', 'te', 'td')}}); D = s.D; d3 = lambda q, x=0.: A3(x, *q); Pp, Pc = J['bacia'], J['peito']
        for nome, tras in (('f', False), ('t', True)):
            q = np.array(D['tras' if tras else 'frente'], float); x = D['xt' if tras else 'xf']; b, Rb, Pb = Pp if tras else Pc; l = [np.hypot(*(q[i+1]-q[i])) for i in range(4)]; an = [np.arctan2(*(q[i+1]-q[i])[::-1]) for i in range(4)]
            for sd in (-1, 1):
                c = pes[nome+('e' if sd < 0 else 'd')]; r = Pb+Rb@(d3(q[0], sd*x)-b); a0 = np.array([-r[1]+c.get('omb', 0.), r[2]]); a3 = an[3]+c.get('dedo', 0.); co4 = q[4]+np.array([c['u'], c['z']+c.get('chao', 0.)]); so = s.sola.get(nome) if s.sola else None; th_ = c.get('casco', 0.)
                if so: co4[1] = max(co4[1], c.get('chao', 0.)-min(y_*np.sin(th_)-so[2]*np.cos(th_) for y_ in so[:2]))
                pa = co4-l[3]*np.array([np.cos(a3), np.sin(a3)]); m = an[2]+c.get('dobra', 0.); pu = pa-l[2]*np.array([np.cos(m), np.sin(m)]); co, pu2 = dobra2(a0, pu, l[0], l[1], 1 if tras else -1); d_ = pu2-pu; pa = pa+d_; co4 = co4+d_; s.falta = max(getattr(s, 'falta', 0), float(np.hypot(*d_))) if c['z'] < 1e-4 else getattr(s, 'falta', 0)
                K = [a0, co, pu2, pa, co4]; g = [np.arctan2(*(K[i+1]-K[i])[::-1]) for i in range(4)]; xx = sd*x+c.get('x', 0.)*sd
                for i in range(4): J[f'{nome}{i}{sd}'] = (d3(q[i], sd*x), RX(g[i]-an[i]), A3(xx if i else r[0], *K[i]))
                J[f'{nome}4{sd}'] = (d3(q[4], sd*x), RX(c.get('casco', 0.)), A3(xx, *co4))
        return J
    def corpo2(s, chave, prims, cor, **k):
        if chave not in _cache:
            import hashlib, tempfile; d_ = os.environ.get('CACHE_BICHO', tempfile.gettempdir()); a_ = f"{d_}/{chave}_{hashlib.md5((repr([(p[0], [round(float(x), 5) for q in p[1:] for x in np.atleast_1d(q)]) for p in prims])+repr(k)+ESCULTOR).encode()).hexdigest()[:12]}.npz"
            if os.path.exists(a_): z = np.load(a_); _cache[chave] = (z['v'], z['f'], z['n'], z['W'], [str(o) for o in z['o']], z['ao'])
            else: v, f, n, W, o, ao = _cache[chave] = esculpe2(prims, **k); np.savez(a_, v=v, f=f, n=n, W=W, o=np.array(o), ao=ao)
        v, f, n, W, os_, ao = _cache[chave]; c = cor(v, n)*(.50+.50*ao[:, None]); o = Pele2(s.nome, len(v), f, c, True, (v, n)); s.P.append(('pele', o, v, n, W, os_)); s.b = (v, f, n, W, os_, ao); return s.b
    def solida(s, osso, v, f, n, cor, lustro=False, tinta=False): v, n = np.asarray(v, float), np.asarray(n, float); s.P.append(('dura', Pele2(s.nome+'_d', len(v), f, np.broadcast_to(cor, (len(v), 3)), tinta, (v, n)), v, n, osso))
    def acha(s, u, z, lado, w=.02):
        """ponto da pele naquela altura e comprimento, do lado de fora"""
        v = s.b[0]; m = (np.abs(-v[:, 1]-u) < w) & (np.abs(v[:, 2]-z) < w) & (v[:, 0]*lado > 0); i = np.flatnonzero(m); i = i[np.argmax(np.abs(v[i, 0]))]; return v[i], s.b[2][i]
    def casco(s, osso, x, D4, sola, r=.062, cor='#2a2024', alt=None, fenda=0.):
        """casco: tronco de cone que abre para a frente, sola chapada no chão"""
        m = 18; alt = alt or D4[1]; v, n = [], []; s.sola = {**(s.sola or {}), osso[0]: (r*1.12+sola, -r*.92+sola, alt)}
        for t in (0., .08, .55, 1.):
            for k in range(m): a = PI2*k/m; ra = r*(.80+.20*t); y = np.cos(a)*ra*(1.12 if np.cos(a) > 0 else .92)+sola*t; q = np.sin(a)*ra*(1-.35*fenda*max(0, np.cos(a))); v.append(A3(x+q, D4[0]+y, D4[1]+.012-(alt+.012)*t)); n.append(uni(A3(np.sin(a), np.cos(a), .25)))
        f = [(i*m+k, i*m+(k+1) % m, (i+1)*m+(k+1) % m, (i+1)*m+k) for i in range(3) for k in range(m)]+[tuple(range(3*m, 4*m)), tuple(range(m))[::-1]]; s.solida(osso, v, f, n, hxl(cor), tinta=True)
    def orelha(s, sd, x, u, z, h, w, cor, dentro, abre=.5):
        """folha dobrada: concha com o lado de dentro claro"""
        v, n = [], []; K, m = 8, 7
        for i in range(K+1):
            t = i/K; la = w*np.sin(np.pi*min(1., .22+t*.80))**.8*(1-t**4)
            for j in range(m): q = (j/(m-1)-.5)*2; v.append(A3(sd*x+la*q*.9+sd*h*.18*t*abre, u-abs(q)**1.6*la*.9+.012, z+h*t)); n.append(uni(A3(q, .6, .1)))
        fc = [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(K) for j in range(m-1)]; v = np.array(v); C = np.array([hxl(dentro)*(.7+.5*(i/K)) if 1 <= j <= m-2 and i < K-1 else hxl(cor) for i in range(K+1) for j in range(m)]); s.P.append(('dura', Pele2(s.nome+'_o', len(v), fc, C, False), v, np.array(n), f'orelha{sd}')); b = v+A3(0, -.012, 0); s.P.append(('dura', Pele2(s.nome+'_o', len(v), fc, np.broadcast_to(hxl(cor), (len(v), 3)), True, (b, -np.array(n))), b, -np.array(n), f'orelha{sd}'))
    def olho2(s, u, z, r, cor='#1a0f0c', cilio='#120a0c', w=.02):
        for sd in (-1, 1):
            c, nn = s.acha(u, z, sd, w); c = c-nn*r*.45; ex = uni(nn*np.array([1., .8, .6])+A3(0, .25, .10)); s.bola('cabeca', c, r, lambda a, d: np.where((a < .55)[:, None], hxl('#07040a'), hxl(cor)), eixo=ex, m=16); s.bola('cabeca', c+ex*r*.90+np.array([0, 0, .36*r])+A3(0, .28*r, 0), r*.24, np.ones(3)*1.35, m=8); ec = uni(A3(-sd*.1, .10, 1.)+ex*.18); s.bola('cabeca', c, r*1.16, hxl(cilio), eixo=ec, corta=1.12, m=18); s.bola('cabeca', c, r*1.12, hxl(cilio), eixo=-ec, corta=.62, m=18)
    # ---- mechas: crina, rabo, topete
    def mechas(s, raiz, comp, larg, cor, lado=0., K=10, sobe=1., sem=1, peso=1.):
        """raiz = índices de vértice da pele; cada mecha é uma fita que sai da pele, cai e obedece ao vento"""
        g = np.random.default_rng(sem); n = len(raiz); f = np.array([[j*3+k, j*3+k+1, j*3+k+4, j*3+k+3] for j in range(K-1) for k in (0, 1)]); f = (f[None]+np.arange(n)[:, None, None]*K*3).reshape(-1, 4); w = np.linspace(0, 1, K); t = (.62+.55*w)[None, :, None]*(1+g.normal(0, .14, (n, 1, 1))); c = np.repeat((np.broadcast_to(cor, (n, 3))[:, None]*t)[:, :, None], 3, 2)*np.array([.86, 1.08, .92])[None, None, :, None]; fi_ = np.stack([np.repeat(g.uniform(0, 9, n), K*3), np.tile(np.repeat(w*.35, 3), n), np.tile([0, .012, .024], n*K)], 1); o = Pele2(s.nome+'_crina', n*K*3, f, c.reshape(-1, 3)*1.12, True, (fi_, None)); L = np.broadcast_to(comp, n)*g.uniform(.78, 1.18, n); la = np.broadcast_to(lado, n)+g.normal(0, .22, n); s.P.append(('mecha', o, np.asarray(raiz), L, np.broadcast_to(larg, n)*g.uniform(.7, 1.3, n), la, g.uniform(0, PI2, n), g.uniform(.6, 1.4, n), K, sobe, peso))
    def aplica(s, J, R0, t0, f=0.):
        XB = None; vento, bal = s.vento, s.bal
        for p in s.P:
            if p[0] == 'dura': _, o, v, n, b = p; a, R, q = J[b]; o.poe(((v-a)@R.T+q)@R0.T+t0, uni(n@R.T@R0.T), s.tinta); continue
            if p[0] == 'pele':
                _, o, v, n, W, os_ = p; Rs = np.stack([J[b][1] for b in os_]); ts = np.stack([J[b][2]-J[b][1]@J[b][0] for b in os_]); M = np.einsum('nb,bij->nij', W, Rs); X = np.einsum('nij,nj->ni', M, v)+W@ts; N = uni(np.einsum('nij,nj->ni', M, n)); X, N = X@R0.T+t0, N@R0.T; o.poe(X, N, s.tinta); XB = (X, N); continue
            _, o, ra, L, la, lado, fa, ri, K, sobe, peso = p; P0, N0 = XB[0][ra], XB[1][ra]; tr = R0@A3(0, -1., 0); la_ = R0@np.array([1., 0, 0]); P = P0-N0*.012; Q = [P]; ds = []; pr = None
            for k in range(1, K):
                u = k/(K-1); on = PI2*(f*ri.round()*1.-u*.62)+fa; d = N0*(1.15*sobe*(1-u)**2)+tr*(vento*(.55+.75*u))[..., None] if hasattr(vento, 'shape') and np.ndim(vento) else N0*(1.15*sobe*(1-u)**2)+tr*vento*(.55+.75*u); d = d+la_*(lado*(1.-.55*vento)*(.9-.5*u))[:, None]; d = d-np.array([0, 0, 1.])*peso*(.25+1.25*u)*(1-.62*vento); d = d+(la_*(np.sin(on)*.55)[:, None]+np.array([0, 0, 1.])*(np.cos(on*1.)*.50+bal*.5)[:, None])*(u**.8)*(.10+.62*vento); d = uni(d); pr = d if pr is None else uni(pr*.45+d*.55); P = P+pr*(L/(K-1))[:, None]; Q.append(P); ds.append(pr)
            Q = np.stack(Q, 1); T = np.stack([ds[0]]+ds, 1); S = uni(np.cross(T, N0[:, None]+np.array([0, 0, .25]))); w = np.linspace(0, 1, K)[None, :, None]; pf = np.clip(np.sin(np.pi*(.16+.84*w**.75)), 0, 1)**.7*la[:, None, None]; nn = uni(np.cross(S, T)); V3 = np.stack([Q-S*pf, Q+nn*pf*.34, Q+S*pf], 2).reshape(-1, 3); NN = uni(np.stack([nn-S*.7, nn, nn+S*.7], 2)).reshape(-1, 3); o.poe(V3, NN, s.tinta*.38)
    def vive(s, antes, agora):
        """pose com velocidade: os dois argumentos são dicionários de pose() (quadro anterior e este)"""
        Pele2.mede = True; s.pose(**antes); Pele2.mede = False; s.pose(**agora)
    def mostra(s, sim):
        if getattr(s, 'visto', None) != sim: s.visto = sim; [setattr(o, 'hide_render', not sim) for o in s.objetos()]
    def pose(s, pos=(0, 0, 0), giro=0., incl=0., rola=0., f=0., vento=0., bal=0., **p): s.vento, s.bal = vento, bal; s.falta = 0.; s.aplica(s.ossos(p), RZ(giro)@RX(incl)@RY(rola)*s.esc, np.array(pos, float), f)
    def objetos(s): return [o for p in s.P for o in (p[1].o, p[1].h) if o]
# ---------- passadas ----------
class Perna:
    """um ciclo: apoio (reto, cravado) e voo (curvas). u, z = coroa do casco; dobra = canela; dedo = quartela; casco = giro do casco"""
    def __init__(s, duty, r, c, u, z, dobra, dedo, casco, ini=-1.6, fim=-1.6):
        s.d, s.r, s.c = duty, r, c; q = lambda L: np.array(L, float).T; a = q(u); s.u = CubicSpline(a[0], a[1], bc_type=((1, ini), (1, fim))); a = q(z); s.z = CubicSpline(a[0], a[1], bc_type=((1, a[1, 1]/a[0, 1]*1.2), (1, -.5*a[1, -2]/(1-a[0, -2])))); s.a = []
        for L in (dobra, dedo, casco): a = q(L); assert a[0, 0] == 0 and a[0, -1] == 1; a[1, -1] = a[1, 0]; s.a.append(CubicSpline(a[0], a[1], bc_type='periodic'))
    def __call__(s, x):
        x = x % 1.; do, de, ca = (float(k(x)) for k in s.a)
        if x < s.d: q = x/s.d; return dict(u=s.c+s.r*(1-2*q), z=0., dobra=do, dedo=de, casco=ca if q > .78 else ca*max(0, 1-q*8), omb=.05*(1-2*q))
        q = (x-s.d)/(1-s.d); return dict(u=s.c+float(s.u(q)), z=max(0., float(s.z(q))), dobra=do, dedo=de, casco=ca, omb=-.05*np.cos(np.pi*q))
_v = lambda d, L: [(d+(1-d)*q, a) for q, a in L]
def _galope(e=1.):
    """galope transverso, à direita: posterior, posterior, anterior, anterior, voo com as quatro recolhidas"""
    A = 5.0*e; df, dt = .24, .23; rf, rt = A*df/2, A*dt/2
    F = Perna(df, rf, .03*e, [(0, -rf), (.12, -.68*e), (.30, -.42*e), (.50, .08*e), (.70, .54*e), (.86, .76*e), (1, rf)], [(0, 0), (.12, .18*e), (.30, .50*e), (.50, .60*e), (.70, .44*e), (.86, .20*e), (1, 0)], [(0, .48), (.12, .02), (df, -.62)]+_v(df, [(.12, -1.25), (.30, -1.95), (.50, -1.60), (.70, -.50), (.87, .58)])+[(1, .48)], [(0, .22), (.12, .42), (.19, .05), (df, -.75)]+_v(df, [(.12, -1.9), (.30, -2.6), (.50, -2.3), (.70, -1.0), (.87, .34)])+[(1, .22)], [(0, .08), (.03, 0), (.12, 0), (.18, -.02), (df, -.62)]+_v(df, [(.12, -1.9), (.30, -2.7), (.50, -2.4), (.70, -1.0), (.87, .30)])+[(1, .08)])
    T = Perna(dt, rt, .12*e, [(0, -rt), (.13, -.66*e), (.32, -.34*e), (.52, .14*e), (.72, .58*e), (.88, .73*e), (1, rt)], [(0, 0), (.13, .20*e), (.32, .40*e), (.52, .36*e), (.72, .22*e), (.88, .10*e), (1, 0)], [(0, .34), (.11, -.02), (dt, -.70)]+_v(dt, [(.13, -1.10), (.32, -1.35), (.52, -.90), (.72, -.10), (.88, .46)])+[(1, .34)], [(0, .18), (.11, .40), (.18, .0), (dt, -.72)]+_v(dt, [(.13, -1.6), (.32, -2.0), (.52, -1.4), (.72, -.35), (.88, .32)])+[(1, .18)], [(0, .06), (.03, 0), (.11, 0), (.17, -.02), (dt, -.60)]+_v(dt, [(.13, -1.6), (.32, -2.1), (.52, -1.4), (.72, -.35), (.88, .26)])+[(1, .06)])
    return F, T, A
def _andar(e=1., pas=1.62, alt=1.):
    """passo de quatro batidas: posterior, anterior do mesmo lado, e o outro lado"""
    d = .62; r = pas*d/2*e; F = Perna(d, r, .02*e, [(0, -r), (.18, -.93*r), (.5, .10*r), (.82, .96*r), (1, r)], [(0, 0), (.22, .11*alt*e), (.5, .16*alt*e), (.8, .07*alt*e), (1, 0)], [(0, .30), (.31, .0), (.55, -.24), (d, -.42)]+_v(d, [(.25, -1.05), (.5, -1.10), (.8, -.05)])+[(1, .30)], [(0, .12), (.31, .14), (.52, -.10), (d, -.60)]+_v(d, [(.25, -1.5), (.5, -1.5), (.8, -.15)])+[(1, .12)], [(0, .10), (.05, 0), (.31, 0), (.50, 0), (d, -.50)]+_v(d, [(.25, -1.5), (.5, -1.5), (.8, -.10)])+[(1, .10)], -.5, -.3)
    T = Perna(d, r, .04*e, [(0, -r), (.18, -.90*r), (.5, .12*r), (.82, .96*r), (1, r)], [(0, 0), (.22, .09*alt*e), (.5, .12*alt*e), (.8, .06*alt*e), (1, 0)], [(0, .16), (.31, -.04), (.55, -.28), (d, -.45)]+_v(d, [(.25, -.85), (.5, -.70), (.8, .02)])+[(1, .16)], [(0, .10), (.31, .12), (.52, -.10), (d, -.60)]+_v(d, [(.25, -1.2), (.5, -1.0), (.8, -.05)])+[(1, .10)], [(0, .08), (.05, 0), (.31, 0), (.50, 0), (d, -.50)]+_v(d, [(.25, -1.2), (.5, -1.0), (.8, -.05)])+[(1, .08)], -.5, -.3)
    return F, T, pas*e
def galope(fi, e=1., P=None, vento=1.):
    F, T, _ = P or GAL; c = lambda a: np.cos(PI2*(fi-a)); ar = c(.93)
    return dict(pes=dict(te=T(fi), td=T(fi-.13), fe=F(fi-.40), fd=F(fi-.53)), solta=(0, (-.035+.050*c(.90))*e), bacia=.01+.065*c(.14)+.13*ar, torax=.0+.075*c(.14)-.05*ar, pesc=-.30+.11*c(.20), cab=.26+.05*c(.30), orelha=-.45, rabo=[0]*8, f=fi, vento=vento, bal=c(.75))
def andar(fi, P=None, e=1., pesc=0., cab=0., vento=.10):
    F, T, _ = P or AND; c = lambda a, k=1: np.cos(PI2*k*(fi-a)); return dict(pes=dict(te=T(fi), fe=F(fi-.25), td=T(fi-.5), fd=F(fi-.75)), solta=(0, (-.022+.010*c(.12, 2))*e), bacia=.012*c(.1, 2), torax=.010*c(.35, 2), curva=.05*c(.1), pesc=pesc+.045*c(.30, 2), cab=cab+.02*c(.42, 2), orelha=.10*c(.3), rabo=[0]*8, abana=[.10*c(.2)]*8, f=fi, vento=vento, bal=0.)
GAL = _galope(); AND = _andar(); AND_cervo = _andar(.76, 1.60, .9); AND_capivara = _andar(.36, 1.55, .9); GAL_cervo = _galope(.74)
ANDA_cervo = lambda fi, **k: andar(fi, AND_cervo, .76, **{**dict(pesc=.02, cab=-.04), **k}); ANDA_capivara = lambda fi, **k: andar(fi, AND_capivara, .36, **k)
PASSADA = dict(galope=GAL[2], andar=AND[2], cervo=AND_cervo[2], capivara=AND_capivara[2])   # metros por volta, com esc=1
# ---------- CAVALO ----------
PELAGEM = dict(baio=('#a2572a', '#6a3218', '#c98a52', '#17100f', '#17100f', 0), alazao=('#c06a2c', '#8a4218', '#e0a060', '#b8622a', '#e8b870', 1), tordilho=('#e2ddd6', '#b4b0b8', '#f6f0e4', '#8c8894', '#f4eee2', 0), preto=('#2c2430', '#17121c', '#4a3c46', '#0f0b10', '#120e14', 1), palomino=('#e6bd80', '#bd8a4c', '#f8e2b4', '#d0a468', '#fff6e2', 1), pampa=('#8a4422', '#5a2814', '#b87440', '#efe6d6', '#1a1112', 2))
class Cavalo(Solto):
    D = dict(bacia=(-.42, 1.26), meio=(-.06, 1.22), peito=(.30, 1.22), nuca=(.42, 1.36), cabeca=(.99, 1.90), queixo=(.1, -.1), orelha=(.058, -.02, .06), frente=[(.60, 1.10), (.43, .92), (.46, .505), (.46, .175), (.53, .078)], tras=[(-.53, 1.20), (-.34, .95), (-.71, .60), (-.64, .185), (-.565, .078)], xf=.165, xt=.150, rabo=[(-.78, 1.38), (-.88, 1.30)])
    def __init__(s, pelo='baio', sem=0, esc=1.):
        super().__init__('cavalo'); s.esc = esc; s.cabecao = 1. if esc > .9 else 1.12; D = s.D; s.g = np.random.default_rng(50+sem); th = .86; ax, up = np.array([np.cos(th), -np.sin(th)]), np.array([np.sin(th), np.cos(th)]); h = lambda x, a, b=0.: A3(x, *(np.array(D['cabeca'])+ax*a+up*b)); s.h_ = h
        P = [('peito', A3(0, .36, 1.165), A3(0, .04, 1.165), .285, .300, (.80, 1.10)), ('meio', A3(0, .04, 1.17), A3(0, -.28, 1.215), .300, .262, (.84, 1.02)), ('bacia', A3(0, -.28, 1.245), A3(0, -.55, 1.235), .250, .215, (.92, 1.02)), ('peito', A3(0, .34, 1.475), A3(0, .08, 1.44), .080, .070, (.62, 1.)), ('bacia', A3(0, -.34, 1.445), A3(0, -.66, 1.355), .078, .070, (1.1, .9))]
        for q in (-1, 1):
            P += [('bacia', A3(q*.110, -.54, 1.24), A3(q*.105, -.63, 1.07), .160, .118, (.9, 1)), ('peito', A3(q*.090, .50, 1.13), A3(q*.105, .46, .98), .112, .098, (1, 1)), ('peito', A3(q*.140, .34, 1.39), A3(q*.165, .53, 1.14), .100, .104, (.75, 1)), ('peito', A3(q*.175, .28, 1.20), A3(q*.175, .40, 1.00), .13, .11, (.62, 1))]
            x = q*D['xf']; P += [(f'f0{q}', A3(x, .60, 1.10), A3(x, .43, .92), .098, .084, (.80, 1)), (f'f1{q}', A3(x, .435, .93), A3(x, .455, .55), .074, .044, (.86, 1)), (f'f1{q}', A3(x*1.06, .470, .88), A3(x*1.03, .486, .70), .056, .038, (.9, 1)), (f'f1{q}', A3(x, .40, .86), A3(x, .425, .66), .050, .034, (.9, 1)), (f'f2{q}', A3(x, .468, .535), A3(x, .468, .470), .046, .044, (.95, 1)), (f'f2{q}', A3(x, .465, .48), A3(x, .462, .19), .033, .030, (.95, 1)), (f'f2{q}', A3(x, .430, .47), A3(x, .432, .21), .017, .018, (.8, 1)), (f'f2{q}', A3(x, .452, .178), A3(x, .456, .168), .042, .042, (.95, 1)), (f'f3{q}', A3(x, .465, .165), A3(x, .525, .088), .033, .043, (1, 1))]
            x = q*D['xt']; P += [(f't0{q}', A3(x*.92, -.52, 1.18), A3(x, -.37, .97), .185, .118, (.72, 1)), (f't0{q}', A3(x*.95, -.66, 1.08), A3(x, -.52, .90), .118, .078, (.85, 1)), (f't1{q}', A3(x, -.355, .955), A3(x, -.665, .635), .098, .043, (.80, 1)), (f't1{q}', A3(x, -.44, .93), A3(x, -.60, .74), .072, .042, (.85, 1)), (f't1{q}', A3(x, -.52, .90), A3(x, -.735, .690), .050, .020, (.8, 1)), (f't2{q}', A3(x, -.700, .655), A3(x, -.690, .560), .044, .040, (.85, 1)), (f't2{q}', A3(x, -.742, .675), A3(x, -.728, .55), .022, .022, (.8, 1)), (f't2{q}', A3(x, -.685, .57), A3(x, -.645, .20), .037, .032, (.92, 1)), (f't2{q}', A3(x, -.722, .56), A3(x, -.678, .22), .017, .018, (.8, 1)), (f't2{q}', A3(x, -.650, .188), A3(x, -.646, .176), .043, .043, (.95, 1)), (f't3{q}', A3(x, -.635, .175), A3(x, -.572, .088), .034, .044, (1, 1))]
        P += [('pesc', A3(0, .46, 1.32), A3(0, .90, 1.80), .205, .105, (.58, 1)), ('pesc', A3(0, .34, 1.50), A3(0, .93, 1.93), .070, .050, (.55, 1)), ('pesc', A3(0, .60, 1.16), A3(0, .93, 1.70), .110, .078, (.66, 1)), ('pesc', A3(0, .93, 1.83), A3(0, 1.0, 1.88), .090, .080, (.72, 1))]
        P += [('cabeca', h(0, .0, .0), h(0, .17, .010), .092, .088, (.82, 1)), ('cabeca', h(0, .15, .022), h(0, .47, .006), .070, .050, (.74, 1)), ('cabeca', h(0, .46, -.004), h(0, .555, -.014), .056, .050, (.92, 1)), ('cabeca', h(0, .22, -.070), h(0, .52, -.050), .040, .032, (.80, 1))]
        for q in (-1, 1): P += [('cabeca', h(q*.038, .055, -.070), h(q*.034, .175, -.062), .080, .064, (.50, 1)), ('cabeca', h(q*.066, .12, .050), h(q*.056, .20, .038), .026, .018, (1, 1)), ('cabeca', h(q*.034, .52, .014), h(q*.036, .555, .006), .022, .022, (1, 1)), ('cabeca', h(q*.030, .22, .030), h(q*.026, .42, .018), .022, .016, (1, 1))]
        co, es, cl, pt, cr, tipo = [hxl(c) if isinstance(c, str) else c for c in PELAGEM[pelo]]; g = s.g; man = g.uniform(0, 9)
        def cor(p, n):
            u, z, x = -p[:, 1], p[:, 2], np.abs(p[:, 0]); r = ruido(p, 5, 1); C = np.repeat(co[None], len(p), 0); C = C+(es-C)*(passo(z+.03*r, 1.30, 1.52)*passo(n[:, 2], -.1, .7))[:, None]*.75; C = C+(cl-C)*(passo(-n[:, 2], .15, .85)*passo(z, .75, .9))[:, None]*.8; pe = passo(z+.03*r, .74, .52)[:, None]; C = C+(pt-C)*pe
            ri = sum(k*risco(p, L, w, .25, n) for L, w, k in (([(.20, 1.46), (.15, 1.30), (.20, 1.13), (.32, 1.02)], .013, .9), ([(.42, 1.42), (.52, 1.28), (.57, 1.15), (.54, 1.02)], .012, .8), ([(.56, 1.22), (.76, 1.44), (.93, 1.68)], .012, .7), ([(-.17, 1.30), (-.25, 1.12), (-.20, .99)], .014, .8), ([(-.44, 1.40), (-.58, 1.22), (-.60, 1.02)], .012, .7), ([(.34, 1.10), (.42, .98), (.40, .86)], .010, .7), ([(-.40, 1.02), (-.50, .88), (-.62, .74)], .010, .7)))
            for k in range(5): ri = ri+.26*risco(p, [(.06-.055*k, 1.30), (.03-.055*k, 1.16), (.07-.055*k, 1.02)], .010, .3, n)
            C = C*(1-.50*np.clip(ri, 0, 1)[:, None])
            if tipo == 2: m = passo(ruido(p, 2.3, 7)+.25*np.sin(u*3+man), .05, .16)[:, None]; C = C+(hxl('#f2eadc')-C)*m
            H = p-A3(0, *D['cabeca']); a = -H[:, 1]*ax[0]+H[:, 2]*ax[1]; b = -H[:, 1]*up[0]+H[:, 2]*up[1]; ca = passo(u, .86, .98)*passo(z, 1.2, 1.35); fo = passo(a, .40, .53)[:, None]*ca[:, None]; C = C+(hxl('#2a1c20')-C)*fo*(.85 if tipo != 1 else .55); na = np.exp(-((x-.040)/.013)**2-((a-.545)/.020)**2-((b-.022)/.022)**2)*ca; C = C+(hxl('#0d0709')-C)*np.clip(na*1.7, 0, 1)[:, None]; bo = np.exp(-((b+.052-.10*(.55-a)*0)/.006)**2)*passo(a, .43, .47)*ca; C = C*(1-.75*np.clip(bo, 0, 1)[:, None])
            if tipo: es_ = np.exp(-(x/(.020+.012*np.sin(a*9)))**2)*passo(a, .08, .12)*passo(a, .50, .44)*passo(b, .02, .05)*ca; C = C+(hxl('#f6f0e6')-C)*np.clip(es_*1.4, 0, 1)[:, None]
            ol = np.exp(-((x-.085)/.03)**2-((a-.150)/.040)**2-((b-.036)/.030)**2)*ca; C = C*(1-.45*np.clip(ol, 0, 1)[:, None]); return C
        s.corpo2('cavalo', P, cor); v, n = s.b[0], s.b[2]; e0 = h(0, .150, .036); s.olho2(-e0[1], e0[2], .024)
        for q in (-1, 1): o_ = h(0, -.045, .080); s.orelha(q, .056, -o_[1], o_[2], .165, .036, '#%02x%02x%02x' % tuple(int(255*np.clip(c, 0, 1)**(1/2.2)) for c in co*.9), '#4a3030'); s.casco(f'f4{q}', q*D['xf'], D['frente'][4], .030); s.casco(f't4{q}', q*D['xt'], D['tras'][4], .028, .060)
        u, z, x = -v[:, 1], v[:, 2], np.abs(v[:, 0]); li = np.interp(u, [.30, .50, .93, 1.02], [1.545, 1.66, 1.985, 2.02]); cr_ = np.flatnonzero((x < .030) & (u > .30) & (u < 1.01) & (n[:, 2] > .2) & (z > li-.07)); i = g.choice(cr_, 330); ld = 1 if g.random() < .5 else -1; s.mechas(i, .30+.20*np.sin(np.pi*np.clip((-v[i, 1]-.28)/.74, 0, 1)), .025, cr, lado=ld*g.uniform(.5, 1.5, 330), sobe=.80, sem=sem+1)
        to = np.flatnonzero((x < .032) & (u > .99) & (u < 1.07) & (n[:, 2] > .2) & (z > 1.9)); len(to) and s.mechas(g.choice(to, 34), .24, .018, cr, lado=.2, sobe=.3, sem=sem+2, peso=1.3)
        ra = np.flatnonzero((x < .045) & (u < -.69) & (z > 1.27) & (z < 1.44)); s.mechas(g.choice(ra, 200), g.uniform(.55, 1.02, 200), .026, cr, sobe=1.25, sem=sem+3, K=12, peso=1.15)
# ---------- CERVO ----------
class Cervo(Solto):
    """tipo: 'macho' (galhada), 'femea' ou 'filhote' (pintado, menor)"""
    tinta = .005
    D = dict(bacia=(-.34, 1.00), meio=(-.04, .97), peito=(.26, .97), nuca=(.34, 1.08), cabeca=(.615, 1.56), queixo=(.1, -.1), orelha=(.050, -.045, .045), frente=[(.45, .90), (.325, .75), (.355, .425), (.350, .135), (.400, .056)], tras=[(-.42, .98), (-.26, .78), (-.585, .515), (-.525, .145), (-.470, .056)], xf=.105, xt=.098, rabo=[(-.59, 1.12), (-.69, 1.02)])
    def __init__(s, tipo='macho', sem=0):
        super().__init__('cervo'); tipo = ('macho', 'femea', 'filhote')[tipo % 3] if isinstance(tipo, int) else tipo; s.esc = dict(macho=1.06, femea=.96, filhote=.60)[tipo]; s.cabecao = dict(macho=1., femea=1., filhote=1.22)[tipo]; D = s.D; s.g = g = np.random.default_rng(70+sem); th = .62; ax, up = np.array([np.cos(th), -np.sin(th)]), np.array([np.sin(th), np.cos(th)]); h = lambda x, a, b=0.: A3(x, *(np.array(D['cabeca'])+ax*a+up*b))
        P = [('peito', A3(0, .28, .940), A3(0, .02, .945), .180, .182, (.74, 1.14)), ('meio', A3(0, .02, .955), A3(0, -.24, 1.000), .180, .155, (.80, 1.05)), ('bacia', A3(0, -.24, 1.005), A3(0, -.45, 1.010), .165, .140, (.90, 1.05)), ('peito', A3(0, .28, 1.130), A3(0, .08, 1.115), .050, .045, (.7, 1)), ('bacia', A3(0, -.30, 1.115), A3(0, -.50, 1.075), .050, .045, (1.1, .9)), ('bacia', A3(0, -.55, 1.105), A3(0, -.655, 1.000), .034, .020, (1.2, .8))]
        for q in (-1, 1):
            P += [('bacia', A3(q*.070, -.42, 1.00), A3(q*.072, -.49, .88), .110, .080, (.85, 1)), ('peito', A3(q*.080, .27, 1.07), A3(q*.095, .39, .90), .066, .066, (.72, 1)), ('peito', A3(q*.100, .22, .95), A3(q*.105, .31, .82), .085, .070, (.62, 1))]
            x = q*D['xf']; P += [(f'f0{q}', A3(x, .45, .90), A3(x, .325, .75), .070, .060, (.78, 1)), (f'f1{q}', A3(x, .328, .755), A3(x, .352, .46), .056, .028, (.84, 1)), (f'f1{q}', A3(x*1.05, .355, .72), A3(x*1.02, .372, .58), .036, .022, (.9, 1)), (f'f2{q}', A3(x, .360, .445), A3(x, .358, .400), .030, .027, (.92, 1)), (f'f2{q}', A3(x, .356, .40), A3(x, .350, .145), .021, .019, (.95, 1)), (f'f2{q}', A3(x, .348, .140), A3(x, .350, .130), .027, .027, (.95, 1)), (f'f3{q}', A3(x, .353, .128), A3(x, .396, .062), .021, .026, (1.05, 1))]
            x = q*D['xt']; P += [(f't0{q}', A3(x*.92, -.40, .96), A3(x, -.28, .80), .125, .080, (.70, 1)), (f't0{q}', A3(x*.95, -.48, .88), A3(x, -.42, .74), .075, .050, (.80, 1)), (f't1{q}', A3(x, -.272, .785), A3(x, -.550, .545), .066, .027, (.78, 1)), (f't1{q}', A3(x, -.42, .74), A3(x, -.605, .575), .036, .014, (.8, 1)), (f't2{q}', A3(x, -.577, .555), A3(x, -.570, .480), .029, .026, (.85, 1)), (f't2{q}', A3(x, -.612, .575), A3(x, -.600, .47), .014, .015, (.8, 1)), (f't2{q}', A3(x, -.568, .48), A3(x, -.527, .155), .024, .020, (.92, 1)), (f't2{q}', A3(x, -.527, .150), A3(x, -.525, .140), .028, .028, (.95, 1)), (f't3{q}', A3(x, -.520, .138), A3(x, -.474, .062), .022, .026, (1.05, 1))]
        P += [('pesc', A3(0, .37, 1.04), A3(0, .58, 1.47), .128, .070, (.62, 1)), ('pesc', A3(0, .30, 1.13), A3(0, .565, 1.55), .045, .040, (.7, 1)), ('pesc', A3(0, .46, .96), A3(0, .605, 1.42), .060, .048, (.72, 1))]
        P += [('cabeca', h(0, .0, .0), h(0, .095, .004), .068, .062, (.86, 1)), ('cabeca', h(0, .08, -.004), h(0, .255, -.020), .050, .031, (.80, 1)), ('cabeca', h(0, .245, -.020), h(0, .285, -.022), .032, .029, (.95, 1)), ('cabeca', h(0, .06, -.046), h(0, .22, -.040), .038, .022, (.85, 1))]
        for q in (-1, 1): P += [('cabeca', h(q*.042, .070, .024), h(q*.034, .115, .016), .022, .016, (1, 1)), ('cabeca', h(q*.016, .275, -.012), h(q*.017, .290, -.016), .014, .014, (1, 1))]
        co, es, cl, nz = [hxl(c) for c in ('#a9673a', '#6e4227', '#f0dfc0', '#1a1216')]
        if tipo == 'filhote': co = hxl('#b87744')
        PT = np.stack([g.uniform(-.50, .30, 90), g.uniform(.88, 1.12, 90)], 1) if tipo == 'filhote' else None
        def cor(p, n):
            u, z, x = -p[:, 1], p[:, 2], np.abs(p[:, 0]); r = ruido(p, 7, 1); C = np.repeat(co[None], len(p), 0); m = lambda c, k: C+(c-C)*np.clip(k, 0, 1)[:, None]; C = m(es, passo(z+.02*r, 1.06, 1.17)*passo(n[:, 2], .0, .8)*.75); C = m(cl, passo(-n[:, 2]+.08*r, .25, .85)*passo(z, .60, .72)*passo(-u, -.95, -.85)); C = m(cl, passo(-u+.015*r, .555, .600)*passo(z, .80, .88)); C = m(cl, passo(.105-x, 0, .02)*passo(-n[:, 0]*np.sign(p[:, 0]), .1, .6)*passo(z, .40, .62)*(z < .95)*.8); C = m(es*.8, passo(z+.02*r, .52, .30)*.55)
            H = p-A3(0, *D['cabeca']); a = -H[:, 1]*ax[0]+H[:, 2]*ax[1]; b = -H[:, 1]*up[0]+H[:, 2]*up[1]; ca = passo(u, .54, .60)*passo(z, 1.28, 1.36); C = m(cl, passo(b, -.045, -.075)*ca*(a > -.05)); C = m(cl, passo(n@uni(A3(0, 1., -.3)), .45, .75)*passo(z, 1.12, 1.20)*passo(z, 1.46, 1.38)*.75); C = m(es*.9, passo(b, .015, .035)*passo(a, .02, .07)*passo(a, .25, .20)*ca*.6); C = m(cl, passo(a, .222, .240)*ca); C = m(nz, passo(a+.35*b, .262, .272)*passo(b, -.045, -.035)*ca); C = m(cl, np.exp(-((x-.060)/.022)**2-((a-.088)/.036)**2-((b-.018)/.028)**2)*1.5*ca); C = m(nz, np.exp(-((b+.052)/.005)**2)*passo(a, .20, .23)*ca)
            if PT is not None: d = np.min(np.hypot(u[:, None]-PT[None, :, 0], z[:, None]-PT[None, :, 1]), 1); C = m(np.array([1., .97, .9]), passo(d, .019, .012)*passo(np.abs(n[:, 0])+n[:, 2]*.6, .35, .55))
            ri = sum(k*risco(p, L, w, .25, n) for L, w, k in (([(.17, 1.12), (.13, 1.0), (.17, .87), (.26, .80)], .009, .8), ([(.33, 1.12), (.41, 1.00), (.44, .88)], .009, .6), ([(-.14, 1.04), (-.20, .92), (-.16, .83)], .010, .7), ([(-.34, 1.10), (-.46, .98), (-.47, .84)], .009, .6))); return C*(1-.42*np.clip(ri, 0, 1)[:, None])
        s.corpo2('cervo', P, cor, k=.032, kc=.012, kp=.006, vox=.0095, mole=.030); e0 = h(0, .092, .014); s.olho2(-e0[1], e0[2], .0205, w=.016)
        for q in (-1, 1): o_ = h(0, -.030, .045); s.orelha(q, .046, -o_[1], o_[2], .155, .044, '#8a5430', '#e8c8a8', 1.9); s.casco(f'f4{q}', q*D['xf'], D['frente'][4], .020, .033, fenda=1.); s.casco(f't4{q}', q*D['xt'], D['tras'][4], .020, .032, fenda=1.)
        if tipo == 'macho':
            for q in (-1, 1):
                b0 = h(q*.026, .010, .050); K = [b0+A3(q*a, f_, z_) for a, f_, z_ in ((0, 0, 0), (.05, -.05, .09), (.13, -.11, .22), (.19, -.10, .37), (.18, -.03, .51), (.13, .04, .61))]; s.galho(K, .0165, .0055)
                for i, d_ in ((.35, (.02, .15, .06)), (2.0, (.03, .15, .10)), (3.1, (.02, .15, .13)), (4.0, (.10, .02, .14))): j = int(i); a = K[j]+(K[j+1]-K[j])*(i-j); s.galho([a, a+A3(q*d_[0]*.5, d_[1]*.6, d_[2]*.30), a+A3(q*d_[0], d_[1], d_[2])], .0115, .0035)
    def galho(s, P, r0, r1, m=9, cor=('#7a5c40', '#e6d6b4')):
        P = np.array(P); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; K = 14; w = np.linspace(0, d[-1], K); Q = CubicSpline(d, P)(w); T = np.gradient(Q, axis=0); v, n, c = [], [], []
        for i in range(K):
            t = uni(T[i]); a = uni(np.cross(t, [.2, .3, 1.])); b = np.cross(t, a); e = r0+(r1-r0)*(i/(K-1))**.8
            for k in range(m): an = PI2*k/m; o = a*np.cos(an)+b*np.sin(an); v.append(Q[i]+o*e*(1+.10*np.sin(3*an+i))); n.append(o); c.append(hxl(cor[0])+(hxl(cor[1])-hxl(cor[0]))*passo(i/(K-1), .45, 1.))
        f = [(i*m+k, i*m+(k+1) % m, (i+1)*m+(k+1) % m, (i+1)*m+k) for i in range(K-1) for k in range(m)]+[tuple(range((K-1)*m, K*m))]; v, n = np.array(v), np.array(n); s.P.append(('dura', Pele2(s.nome+'_g', len(v), f, np.array(c), True, (v, n)), v, n, 'cabeca'))
# ---------- CAPIVARA ----------
class Capivara(Solto):
    tinta = .005
    D = dict(bacia=(-.28, .36), meio=(.0, .36), peito=(.22, .36), nuca=(.30, .42), cabeca=(.44, .505), queixo=(.1, -.1), orelha=(.055, -.03, .06), frente=[(.30, .33), (.22, .25), (.25, .135), (.245, .055), (.285, .022)], tras=[(-.32, .34), (-.21, .25), (-.37, .150), (-.345, .055), (-.290, .022)], xf=.115, xt=.120, rabo=[(-.5, .4), (-.52, .38)])
    def __init__(s, sem=0, esc=1.):
        super().__init__('capivara'); s.esc = esc; s.cabecao = 1. if esc > .7 else 1.18; D = s.D; th = .16; ax, up = np.array([np.cos(th), -np.sin(th)]), np.array([np.sin(th), np.cos(th)]); h = lambda x, a, b=0.: A3(x, *(np.array(D['cabeca'])+ax*a+up*b))
        P = [('peito', A3(0, .24, .375), A3(0, .06, .370), .165, .185, (.95, 1.02)), ('meio', A3(0, .06, .370), A3(0, -.16, .375), .190, .198, (.96, 1.02)), ('bacia', A3(0, -.16, .380), A3(0, -.34, .365), .198, .165, (.95, 1.03)), ('pesc', A3(0, .24, .42), A3(0, .42, .49), .145, .112, (.86, 1))]
        for q in (-1, 1):
            x = q*D['xf']; P += [(f'f0{q}', A3(x*.9, .29, .32), A3(x, .22, .25), .080, .060, (.85, 1)), (f'f1{q}', A3(x, .222, .25), A3(x, .250, .14), .052, .034, (1, 1)), (f'f2{q}', A3(x, .250, .14), A3(x, .246, .058), .033, .027, (1, 1)), (f'f3{q}', A3(x, .246, .040), A3(x, .300, .024), .030, .025, (1.25, .85))]+[(f'f3{q}', A3(x+k*.020, .290, .022), A3(x+k*.030, .330-.008*abs(k), .014), .013, .010, (1, 1)) for k in (-1, 0, 1)]
            x = q*D['xt']; P += [(f't0{q}', A3(x*.85, -.29, .34), A3(x, -.22, .25), .120, .085, (.75, 1)), (f't1{q}', A3(x, -.215, .25), A3(x, -.365, .155), .066, .032, (.95, 1)), (f't2{q}', A3(x, -.367, .150), A3(x, -.347, .058), .032, .026, (1, 1)), (f't3{q}', A3(x, -.350, .040), A3(x, -.280, .024), .030, .026, (1.25, .85))]+[(f't3{q}', A3(x+k*.020, -.290, .022), A3(x+k*.030, -.250-.008*abs(k), .014), .013, .010, (1, 1)) for k in (-1, 0, 1)]
        P += [('cabeca', h(0, -.01, .0), h(0, .11, .004), .096, .088, (.84, 1)), ('cabeca', h(0, .10, .004), h(0, .235, -.010), .080, .070, (.80, 1.04)), ('cabeca', h(0, .10, -.055), h(0, .20, -.052), .050, .038, (.9, 1))]
        for q in (-1, 1): P += [('cabeca', h(q*.052, .055, .060), h(q*.046, .095, .056), .022, .016, (1, 1)), ('cabeca', h(q*.024, .275, .035), h(q*.024, .290, .028), .016, .015, (1, 1))]
        co, es, cl, nz = [hxl(c) for c in ('#94643a', '#5c3a22', '#c69a62', '#2a1a16')]
        def cor(p, n):
            u, z, x = -p[:, 1], p[:, 2], np.abs(p[:, 0]); r = ruido(p, 12, 1); C = np.repeat(co[None], len(p), 0); m = lambda c, k: C+(c-C)*np.clip(k, 0, 1)[:, None]; C = m(es, passo(z+.03*r, .44, .56)*passo(n[:, 2], .1, .9)*.7); C = m(cl, passo(-n[:, 2], .0, .8)*passo(z, .12, .20)*.7); C = m(es*.8, passo(z+.01*r, .15, .07)); H = p-A3(0, *D['cabeca']); a = -H[:, 1]*ax[0]+H[:, 2]*ax[1]; b = -H[:, 1]*up[0]+H[:, 2]*up[1]; ca = passo(u, .46, .52)*passo(z, .34, .38); C = m(es, passo(a, .17, .29)*ca*.8); C = m(nz, np.exp(-((x-.026)/.010)**2-((b-.028)/.014)**2)*passo(a, .262, .275)*1.6*ca); C = m(nz, np.exp(-((b+.040)/.005)**2)*passo(a, .15, .19)*ca*.8); C = m(cl, np.exp(-((x-.072)/.022)**2-((a-.075)/.034)**2-((b-.050)/.028)**2)*ca*.7); return C*(1+.10*r[:, None])
        s.corpo2('capivara', P, cor, k=.030, kc=.014, kp=.005, vox=.0075, mole=.024); e0 = h(0, .078, .046); s.olho2(-e0[1], e0[2], .0145, w=.012)
        for q in (-1, 1): o_ = h(0, -.012, .074); s.orelha(q, .056, -o_[1], o_[2], .052, .026, '#5c3a22', '#8a5a44', .8)
# ---------- água que espirra e espuma ----------
def mat_respingo():
    s = No('respingo'); c = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; sh = s.n('ShaderNodeMixShader', {0: .45, 1: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 2: s.n('ShaderNodeBsdfTranslucent', {0: c}).outputs[0]}).outputs[0]; sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeEmission', {0: c, 1: .30}).outputs[0]}).outputs[0]; _mexe(s); return s.fim(fl.com_nevoa(s, sh))
def mat_espuma():
    s = No('espuma'); p = s.n('ShaderNodeNewGeometry').outputs['Position']; n = s.n('ShaderNodeTexNoise', {'Vector': p, 'Scale': 7., 'Detail': 4.}).outputs[0]; o = s.n('ShaderNodeAttribute', attribute_name='op').outputs[2]; al = s.n('ShaderNodeMapRange', {0: s.conta('ADD', n, s.conta('MULTIPLY', o, .62)), 1: .78, 2: .92}).outputs[0]; e = s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeBsdfDiffuse', {0: srgb('#eefaf8')}).outputs[0], 1: s.n('ShaderNodeEmission', {0: srgb('#d6f0f0'), 1: .22}).outputs[0]}).outputs[0]
    return s.fim(s.n('ShaderNodeMixShader', {0: al, 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: fl.com_nevoa(s, e)}).outputs[0])
class Respingos:
    """uma malha só com as gotas, as línguas de água e os anéis de espuma de todas as pisadas. poe(t, [(t0, (x, y), (fx, fy), força, semente)...])"""
    def __init__(s, zw, M=130, N=190, L=7, K=6, S=30):
        s.zw, s.M, s.N, s.L, s.K, s.S = zw, M, N, L, K, S; g = np.random.default_rng(3); T6 = np.array([(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]); f = [(T6[None]+np.arange(M*N)[:, None, None]*6).reshape(-1, 3)]; o = M*N*6; f = [tuple(x) for x in f[0]]; f += [(o+i*K*2+2*k, o+i*K*2+2*k+1, o+i*K*2+2*k+3, o+i*K*2+2*k+2) for i in range(M*L) for k in range(K-1)]; s.nv = o+M*L*K*2; p = np.array([hxl(c) for c in ('#ffffff', '#f2fbfb', '#dcf1f3', '#b4dfe6')]); c = np.concatenate([np.repeat(p[g.integers(0, 4, M*N)], 6, 0), np.repeat(p[g.integers(0, 3, M*L)], K*2, 0)]); s.o = malha('respingos', np.full((s.nv, 3), -60.), f, mat_respingo(), cor=np.hstack([c, np.ones((s.nv, 1))])); s.o.data.attributes.new('vel', 'FLOAT_VECTOR', 'POINT'); s.o.visible_shadow = False
        s.e = malha('espumas', np.full((M*S*4, 3), -60.), [(i*S*4+j*S+k, i*S*4+j*S+(k+1) % S, i*S*4+(j+1)*S+(k+1) % S, i*S*4+(j+1)*S+k) for i in range(M) for j in range(3) for k in range(S)], mat_espuma()); s.e.data.attributes.new('op', 'FLOAT', 'POINT'); s.e.visible_shadow = False
    def mostra(s, sim): s.o.hide_render = s.e.hide_render = not sim
    def _pos(s, t, ev):
        M, N, L, K = s.M, s.N, s.L, s.K; A = np.full((M*N, 6, 3), -60., np.float32); R_ = np.full((M*L, K, 2, 3), -60., np.float32)
        for i, (t0, p, fr, fo, sem) in enumerate(ev):
            q = t-t0
            if q < 0 or q > 1.0: continue
            g = np.random.default_rng(int(sem)); fr = np.array([fr[0], fr[1], 0.]); la = np.array([-fr[1], fr[0], 0.]); p0 = np.array([p[0], p[1], s.zw]); a = g.uniform(0, PI2, N); w = g.random(N); ho = (.5+2.4*w**1.5)*fo; de = np.arange(N) % 11; nd = (N*2)//3; a[:nd] = g.uniform(0, PI2, 11)[de[:nd]]+g.normal(0, .07, nd); sb = (1.3+3.9*g.random(N)**1.6)*fo**.6; se = np.arange(N)//11/(nd/11); ho[:nd] = (g.uniform(.8, 2.3, 11)[de]*(.30+.85*se))[:nd]*fo; sb[:nd] = (g.uniform(2.0, 4.4, 11)[de]*(.30+.80*se))[:nd]*fo**.6   # dois terços das gotas saem em 11 fios, o resto solto
            v = fr*(np.cos(a)*ho*.9+1.3*fo)[:, None]+la*(np.sin(a)*ho)[:, None]+np.array([0, 0, 1.])*sb[:, None]; c = p0+v*q-np.array([0, 0, 4.9])*q*q+(fr*(np.cos(a)*.10)[:, None]+la*(np.sin(a)*.10)[:, None]); vi = v-np.array([0, 0, 9.8])*q; d = uni(vi); r = (.0035+.0145*g.random(N)**2.2)*(1.25-.6*q)*np.where(np.arange(N) < nd, 1.35-.75*np.clip(se, 0, 1), 1.)*(c[:, 2] > s.zw-.03); x = uni(np.cross(d, [.3, .2, 1.])); y = np.cross(d, x); l = r*1.6+.0105*np.linalg.norm(vi, axis=1)*(1-.5*q); A[i*N:(i+1)*N] = np.stack([c+x*r[:, None], c-x*r[:, None], c+y*r[:, None], c-y*r[:, None], c+d*l[:, None], c-d*l[:, None]], 1)
            if q < .62: # línguas: lâminas que sobem, dobram e se desfazem
                a = g.uniform(0, PI2, L); ho = g.uniform(.7, 2.1, L)*fo; v = fr*(np.cos(a)*ho+1.2*fo)[:, None]+la*(np.sin(a)*ho)[:, None]+np.array([0, 0, 1.])*(g.uniform(.8, 2.1, L)*fo**.6)[:, None]; u = np.linspace(0, 1, K); qq = q*(.25+.75*u); c = p0+v[:, None]*qq[None, :, None]-np.array([0, 0, 4.9])*(q*q*(.35+.65*u))[None, :, None]; c[..., 2] = np.maximum(c[..., 2], s.zw-.02); lg = uni(np.cross(v, [0, 0, 1.])); wd = g.uniform(.03, .07, L)[:, None]*np.sin(np.pi*(.18+.78*u))[None]*np.clip(1.15-q/.55, 0, 1)*np.clip(q/.05, .3, 1)*fo**.5; R_[i*L:(i+1)*L] = np.stack([c-lg[:, None]*wd[..., None], c+lg[:, None]*wd[..., None]], 2)
        return np.concatenate([A.reshape(-1, 3), R_.reshape(-1, 3)])
    def poe(s, t, ev, dt=1/30):
        ev = sorted([x for x in ev if 0 <= t-x[0] < 1.9], key=lambda x: -x[0])[:s.M]; P = s._pos(t, ev); Q = s._pos(t-dt, ev); m = s.o.data; m.vertices.foreach_set('co', P.ravel()); V_ = np.where((P[:, 2:] < -30) | (Q[:, 2:] < -30), 0, P-Q).astype(np.float32); m.attributes['vel'].data.foreach_set('vector', V_.ravel()); m.update()
        E = np.full((s.M, 4, s.S, 3), -60., np.float32); O = np.zeros((s.M, 4, s.S), np.float32); a = np.linspace(0, PI2, s.S, endpoint=False)
        for i, (t0, p, fr, fo, sem) in enumerate(ev):
            q = t-t0; g = np.random.default_rng(int(sem)+9); r0 = (.10+.95*q**.62)*fo**.5; w = .05+.16*min(1, q*2); wo = 1+.09*np.sin(a*3+g.uniform(0, 6))+.05*np.sin(a*7+g.uniform(0, 6)); ce_ = np.array(p)+np.array(fr)*.25*q
            for j, (k, o) in enumerate(((r0-w*1.6, 0.), (r0-w*.4, .8), (r0+w*.25, 1.), (r0+w, 0.))): k = np.maximum(k, .01)*wo; E[i, j] = np.stack([ce_[0]+np.cos(a)*k, ce_[1]+np.sin(a)*k, np.full(s.S, s.zw+.012+.0006*i)], -1); O[i, j] = o*np.clip(1-q/1.9, 0, 1)**.8
        m = s.e.data; m.vertices.foreach_set('co', E.ravel()); m.attributes['op'].data.foreach_set('value', O.ravel()); m.update()
class Manada:
    """várias montarias no mesmo rumo. L = [(bicho, lado, atrás, fase, sentido da crina)]; caminho(s) -> (x, y) e v em m/s"""
    BATE = dict(te=0., td=.13, fe=.40, fd=.53)
    def __init__(s, L, caminho, v, zc, zw=None): s.L, s.c, s.v, s.zc, s.zw = L, caminho, v, zc, zw
    def onde(s, i, d):
        b, la, at, fa = s.L[i][:4]; d = d-at; p = np.array(s.c(d)); q = np.array(s.c(d+.4)); fr = (q-p)/np.linalg.norm(q-p); no = np.array([-fr[1], fr[0]]); return p+no*(la+.10*np.sin(d*.23+fa*9)), fr
    def fase(s, i, d): b, la, at, fa = s.L[i][:4]; return (d-at)/(PASSADA['galope']*b.esc)+fa
    def quadro(s, d, dd, k=1.):
        """d = metros andados pelo primeiro; dd = metros por quadro"""
        for i, x in enumerate(s.L):
            def P(d): p, fr = s.onde(i, d); fi = s.fase(i, d); q = galope(fi, vento=k); q['cab'] += .04*np.sin(d*.11+i); q['pesc'] += .05*np.sin(d*.07+i*2); return dict(pos=(p[0], p[1], s.zc), giro=np.arctan2(fr[0], -fr[1]), **q)
            x[0].vive(P(d-dd), P(d)); x[0].mostra(True)
    def pisadas(s, d, ate=1.9):
        """cada casco que bateu (ou saiu) da água nos últimos segundos: (há quanto tempo em s, ponto, rumo, força, semente)"""
        E = []
        for i, x in enumerate(s.L):
            b = x[0]; A = PASSADA['galope']*b.esc
            for k, of in s.BATE.items():
                pe = GAL[0] if k[0] == 'f' else GAL[1]; q4 = b.D['frente' if k[0] == 'f' else 'tras'][4][0]; xl = b.D['xf' if k[0] == 'f' else 'xt']*(-1 if k[1] == 'e' else 1)
                for sai in (0, 1):
                    f0 = s.fase(i, d)-of-(pe.d if sai else 0)
                    for n in range(int(np.floor(f0)), int(np.floor(f0-ate*s.v/A))-1, -1):
                        dh = d-(f0-n)*A; h = (f0-n)*A/s.v
                        if not 0 <= h <= ate: continue
                        p, fr = s.onde(i, dh); no = np.array([-fr[1], fr[0]]); u = (q4+pe.c+(pe.r if not sai else -pe.r))*b.esc; E.append((h, tuple(p+fr*u-no*xl*b.esc), tuple(fr if not sai else -fr*.2), (.95 if not sai else .55)*b.esc, i*7919+n*97+dict(te=3, td=17, fe=31, fd=53)[k]+sai*13+500000))
        return E
# ---------- prova ----------
def _palco(larg, alt, lente=50, am=int(os.environ.get('AM', 14))):
    limpar(); sc = bpy.context.scene; fl.NEVOA.clear(); w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#a8cbe8'); w.node_tree.nodes['Background'].inputs[1].default_value = .75; cd = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cd); sc.collection.objects.link(o); sc.camera = o; cd.sensor_width = 36; cd.lens = lente; l = bpy.data.lights.new('sol', 'SUN'); l.energy = 4.2; l.color = (1, .92, .78); l.angle = .02; s = bpy.data.objects.new('sol', l); s.rotation_euler = V((.55, -.45, .75)).to_track_quat('Z', 'Y').to_euler(); sc.collection.objects.link(s); malha('chao', [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], (lambda q: q.fim(q.n('ShaderNodeBsdfDiffuse', {0: srgb('#8fae62')}).outputs[0]))(No('chao')))
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = larg, alt; sc.view_settings.view_transform = 'Standard'; k = sc.cycles; k.samples = am; k.use_denoising = True; k.max_bounces = 3; k.transparent_max_bounces = 16; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('NUCLEOS', 4)); return sc, o
def _mira(o, de, para): o.location = de; o.rotation_euler = (V(para)-V(de)).to_track_quat('-Z', 'Y').to_euler()
if __name__ == '__main__':
    import time; t = time.time(); sai, quem, modo = sys.argv[1:4]; LG = int(sys.argv[4]) if len(sys.argv) > 4 else 1400; K_ = dict(cavalo=lambda i: Cavalo(('baio', 'alazao', 'tordilho', 'pampa')[i % 4], i), cervo=lambda i: Cervo(i), capivara=lambda i: Capivara(i))[quem]; G_ = globals()
    if modo == 'vistas':
        sc, o = _palco(LG, int(LG*.52), 62); L = [K_(i) for i in range(3)]; e = L[0].D['cabeca'][1]/1.90; par = dict(pes={k: dict(u=0., z=0.) for k in ('fe', 'fd', 'te', 'td')}, rabo=[0]*8)
        for b, x, a in zip(L, (-2.3, .55, 2.55), (math.pi/2, .62, math.pi+.55)): b.pose((x*e, 0, 0), a, **par)
        _mira(o, (0, -13.5*e, 1.7*e), (0, 0, 1.02*e))
    else:
        sc, o = _palco(LG, int(LG*.60), 60); N = 12; F_, A_ = (galope, GAL) if modo == 'galope' else (G_.get('ANDA_'+quem, andar), G_.get('AND_'+quem, AND)); L = []
        for i in range(N): b = K_(0); e = b.D['cabeca'][1]/1.90; b.pose(((i % 4-1.5)*3.3*e, 0, (2-i//4)*2.75*e), math.pi/2, **F_(i/N)); L.append(b); print('pose', i, 'falta', round(b.falta, 3))
        [malha('linha', [(-9*e, -.8, k*2.75*e-.002), (9*e, -.8, k*2.75*e-.002), (9*e, .8, k*2.75*e-.002), (-9*e, .8, k*2.75*e-.002)], [(0, 1, 2, 3)], bpy.data.materials['chao']) for k in (1, 2)]; _mira(o, (0, -23*e, 3.75*e), (0, 0, 3.75*e))
    print('monta', round(time.time()-t, 1)); t = time.time(); sc.render.filepath = sai; bpy.ops.render.render(write_still=True); print('render', round(time.time()-t, 1))
