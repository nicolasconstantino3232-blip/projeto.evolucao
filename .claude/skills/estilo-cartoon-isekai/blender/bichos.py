"""ANIMAIS EM 3D COM PELO E PENA, no acabamento dos personagens (luz pintada, cor quente, sombra lilás).
Corpo = massa esculpida em volta de um esqueleto; milhares de mechas nascem na pele e seguem os ossos.
Frente do bicho = -Y, z para cima. Lobo(), Leao(), Aguia() -> .pose(**p). Precisa de scikit-image."""
from base import *
from skimage.measure import marching_cubes
A3 = lambda x, u, z: np.array([x, -u, z], float)          # (lado, frente, alto) -> mundo
RX = lambda t: np.array([[1, 0, 0], [0, np.cos(t), np.sin(t)], [0, -np.sin(t), np.cos(t)]])   # + = focinho para cima
RZ = lambda t: np.array([[np.cos(t), -np.sin(t), 0], [np.sin(t), np.cos(t), 0], [0, 0, 1.]])
RY = lambda t: np.array([[np.cos(t), 0, np.sin(t)], [0, 1, 0], [-np.sin(t), 0, np.cos(t)]])
uni = lambda v: v/(np.linalg.norm(v, axis=-1, keepdims=True)+1e-9)
hxl = lambda h: np.array(srgb(h)[:3])
passo = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
def ruido(P, e, s=0):
    """manchas suaves no espaço, -1 a 1"""
    g = np.random.default_rng(s); r = 0
    for k in range(7): d = g.normal(0, 1, 3); r = r+np.sin(P@d*e+g.uniform(0, 6.28))
    return r/3.2
LUZB = [(-.62, -.55, .56)]
def mat_bicho(nome='bicho', brilho=0.):
    """cor do vértice x luz em degraus macios; a normal vem da pele, por isso o pelo todo pega luz como um volume só"""
    if bpy.data.materials.get(nome): return bpy.data.materials[nome]
    import modelo as M; s = No(nome); c = s.n('ShaderNodeAttribute', attribute_name='cor').outputs[0]; n = s.n('ShaderNodeAttribute', attribute_name='nrm').outputs[1]; L = s.n('ShaderNodeCombineXYZ', dict(zip('XYZ', V(LUZB[0]).normalized()))).outputs[0]
    d = s.n('ShaderNodeVectorMath', {0: n, 1: L}, operation='DOT_PRODUCT').outputs['Value']; t = s.rampa(s.conta('ADD', s.conta('MULTIPLY', d, .5), .5), [(.0, srgb('#6a5c90')), (.34, srgb('#8478aa')), (.47, srgb('#c8bcc8')), (.58, (1, 1, 1)), (.86, (1, 1, 1)), (.97, (1.0, 1.0, 1.0))]); c = s.mistura(1., c, t, 'MULTIPLY')
    b = s.n('ShaderNodeVectorMath', {0: n, 1: s.n('ShaderNodeCombineXYZ', dict(zip('XYZ', V((.55, .55, .62)).normalized()))).outputs[0]}, operation='DOT_PRODUCT').outputs['Value']; c = s.mistura(s.conta('MULTIPLY', s.n('ShaderNodeMapRange', {0: b, 1: .72, 2: .92}, interpolation_type='SMOOTHSTEP').outputs[0], .42), c, s.mistura(1., c, (1.7, 1.55, 1.3, 1), 'MULTIPLY'))
    a = s.n('ShaderNodeRGB', label='ambiente'); a.outputs[0].default_value = (1, 1, 1, 1); M.LZ[nome] = a.outputs[0]; c = s.mistura(1., c, a.outputs[0], 'MULTIPLY'); sh = s.n('ShaderNodeEmission', {0: c}).outputs[0]
    if brilho: sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeMixShader', {0: brilho, 1: s.n('ShaderNodeBsdfDiffuse', {0: (0, 0, 0, 1)}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {1: .18}).outputs[0]}).outputs[0]}).outputs[0]
    return s.fim(sh)
class Pele:
    """malha que muda a cada quadro, com cor e normal por vértice"""
    def __init__(s, nome, n, faces, cor, mat):
        s.n = n; s.o = malha(nome, np.zeros((n, 3)), faces, mat, cor=np.concatenate([np.clip(cor, 0, 1.4), np.ones((n, 1))], 1)); s.a = s.o.data.attributes.new('nrm', 'FLOAT_VECTOR', 'POINT')
    def poe(s, P, N): m = s.o.data; m.vertices.foreach_set('co', P.astype(np.float32).ravel()); m.attributes['nrm'].data.foreach_set('vector', N.astype(np.float32).ravel()); m.update()
def esculpe(prims, k=.03, vox=.013):
    """prims: (osso, a, b, ra, rb, (achata x, z)). devolve vértices, faces, normais e pesos por osso"""
    A = np.array([p[1] for p in prims]); B = np.array([p[2] for p in prims]); r = max(max(p[3], p[4]) for p in prims)+.05; lo = np.minimum(A, B).min(0)-r; hi = np.maximum(A, B).max(0)+r; g = [np.arange(l, h, vox) for l, h in zip(lo, hi)]; X = np.stack(np.meshgrid(*g, indexing='ij'), -1).astype(np.float32); 
    def dist(P, p): _, a, b, ra, rb, e = p; e = np.array([e[0], 1, e[1]]); q = (P-a)/e; ba = (b-a)/e; t = np.clip((q@ba)/(ba@ba+1e-9), 0, 1); return (np.linalg.norm(q-t[..., None]*ba, axis=-1)-(ra+(rb-ra)*t))*min(1, e.min()*1.15)
    def massa(P, k_=k):
        gr = {}
        for p in prims: ca = 'c' if p[0] == 'cabeca' else 'p' if p[0][:2] in ('f3', 't3') else ''; q = .011 if ca == 'c' else .006 if ca else k_; gr[ca] = gr.get(ca, 0)+np.exp(-np.clip(dist(P, p)/q, -40, 40))
        L = [-(.011 if ca == 'c' else .006 if ca else k_)*np.log(x+1e-30) for ca, x in gr.items()]; return L[0] if len(L) == 1 else -.018*np.log(sum(np.exp(-np.clip(x/.018, -40, 40)) for x in L)+1e-30)
    S = massa(X).astype(np.float32); v, f, n, _ = marching_cubes(S, 0, spacing=(vox,)*3); v = v+lo; n = uni(n); f = f[:, ::-1]
    if np.mean(massa(v+n*.01)) < 0: n = -n
    ossos = sorted({p[0] for p in prims}); D = np.full((len(v), len(ossos)), 9.); 
    for p in prims: j = ossos.index(p[0]); D[:, j] = np.minimum(D[:, j], dist(v, p))
    W = np.exp(-(D-D.min(1, keepdims=True))/.028); W[W < .02] = 0; W /= W.sum(1, keepdims=True); ao = np.clip(massa(v+n*.045)/.045, 0, 1)            # quanto o lugar é aberto: axila e pescoço ficam escuros
    return v, f, n, W, ossos, ao
class Bicho:
    def __init__(s, nome): s.nome = nome; s.P = []; s.mat = mat_bicho(); s.lus = mat_bicho('bicho_olho', .10); s.g = np.random.default_rng(5)
    # ---- corpo
    def corpo(s, prims, cor, k=.03, vox=.013): v, f, n, W, os_, ao = esculpe(prims, k, vox); c = cor(v, n)*(.62+.38*ao[:, None]); p = Pele(s.nome, len(v), f, c*.80, s.mat); s.P.append(('pele', p, v, n, W, os_)); b = (v, f, n, W, os_, ao); s.b = getattr(s, 'b', b); return b
    def pelo(s, b, N, comp, larg, fluxo, cor, sobe=.25, niveis=4, curva=.5, ponta=1.18, raiz=.60, vento=0., var=.10, bico=1.0):
        """N mechas sorteadas pela área. comp/larg/sobe podem ser funções (posição, normal) -> valor; comp 0 = sem pelo"""
        v, f, n, W, os_, ao = b; g = s.g; t = v[f]; ar = np.linalg.norm(np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]), axis=1); q = lambda x, P, M: np.broadcast_to(x(P, M) if callable(x) else x, len(P)).astype(float); ce = t.mean(1); nc = uni(n[f].mean(1)); lo = q(comp, ce, nc); la = q(larg, ce, nc); d = ar*(lo > .004)/np.maximum(lo*la, 1e-5); i = g.choice(len(f), N, p=d/d.sum()); u = np.sort(g.random((N, 2)), axis=1); u = np.stack([u[:, 0], u[:, 1]-u[:, 0], 1-u[:, 1]], 1); I = f[i]
        m = lambda x: (x[I]*u.reshape(N, 3, *[1]*(x.ndim-1))).sum(1); P, M, W_, ao_ = m(v), uni(m(n)), m(W), m(ao); F = fluxo(P, M); F = uni(F); F = F+A3(0, -.15, -1.)*passo(-(F*M).sum(1), .55, .9)[:, None]; F = F+g.normal(0, .13, F.shape); F = uni(F-M*(F*M).sum(1, keepdims=True)); L = q(comp, P, M)*g.uniform(.72, 1.25, N); R = q(larg, P, M)*g.uniform(.75, 1.25, N); K = max(8, niveis); C0 = cor(P, M)*(.62+.38*ao_[:, None]); C = C0*(1+g.normal(0, var*.6, (N, 1))); w = np.linspace(0, 1, K); mi = passo(w, .02, .55)[None, :, None]; T = (raiz+(ponta-raiz)*w**.8)[None, :, None]; pe_ = C0[:, None]*max(raiz, .55 if raiz < .57 else .80)   # a raiz tem a cor da pele: a mecha nasce sem borda
        c = np.repeat((pe_*(1-mi)+C[:, None]*T*mi)[:, :, None], 3, 2).reshape(-1, 3); fa = np.array([[j*3+k, j*3+k+1, j*3+k+4, j*3+k+3] for j in range(K-1) for k in (0, 1)]); fa = (fa[None]+np.arange(N)[:, None, None]*K*3).reshape(-1, 4); s.P.append(('pelo', Pele(s.nome+'_pelo', N*K*3, fa, c, s.mat), P, M, W_, os_, F, L, R, q(sobe, P, M)*g.uniform(.6, 1.4, N), K, curva, vento, g.uniform(0, 6.28, N), bico))
    def olho(s, x, u, z, r, eixo, iris, cor_iris, branco, palp, brabo, fundo=.42, pup=.38):
        """acha a pele e encaixa o globo nela; pálpebra de cima inclinada dá a expressão"""
        v = s.b[0]; c0 = A3(0, *s.D['cabeca']) if hasattr(s, 'D') else np.zeros(3)
        for l in (-1, 1):
            q = v-c0; m = (np.abs(q[:, 0]-l*x) < .012) & (np.abs(q[:, 2]-z) < .012) & (-q[:, 1] > .02); y = q[m, 1].min() if m.any() else -u; ex = uni(A3(l*eixo[0], *eixo[1:])); c = c0+np.array([l*x, y, z])-ex*r*fundo
            s.bola('cabeca', c, r, lambda a, d: np.where((a < pup)[:, None], hxl('#0a0610'), np.where((a < iris)[:, None], hxl(cor_iris)*(.60+1.0*np.clip((a-pup)/(iris-pup), 0, 1))[:, None], np.where((a < iris+.10)[:, None], hxl('#1a0e14'), hxl(branco)))), True, eixo=ex, m=26); s.bola('cabeca', c+ex*r*.92+np.array([-.22*r, 0, .34*r]), r*.20, np.ones(3)*1.3); s.bola('cabeca', c+ex*r*.93+np.array([.24*r, 0, -.26*r]), r*.10, np.ones(3)*1.1)
            esc_ = hxl('#140c16'); pc = hxl(palp); s.bola('cabeca', c, r*1.035, esc_, eixo=-ex, corta=np.pi-1.02, m=30); s.bola('cabeca', c, r*1.05, pc, eixo=-ex, corta=np.pi-1.16, m=30)   # canto do olho e pele em volta
            ec = uni(A3(-l*brabo, .30, 1.)); s.bola('cabeca', c, r*1.06, esc_, eixo=ec, corta=1.20, m=30); s.bola('cabeca', c, r*1.075, lambda a, d: pc*(1.12-.30*a/1.1)[:, None], eixo=ec, corta=1.09, m=30); s.bola('cabeca', c, r*1.055, esc_, eixo=uni(A3(l*.10, .05, -1.)), corta=.84, m=30); s.bola('cabeca', c, r*1.065, pc*1.08, eixo=uni(A3(l*.10, .05, -1.)), corta=.74, m=30)
    def traco(s, osso, P, r, cor='#2a1218'):
        """risco de tinta que passa pelos pontos"""
        P = np.array([np.asarray(q, float) for q in P]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; u = np.linspace(0, d[-1], 13); Q = np.stack([np.interp(u, d, P[:, k]) for k in range(3)], 1); Q[1:-1] = (Q[:-2]+2*Q[1:-1]+Q[2:])/4; m = 7; v = []; nn = []; fc = []
        for i, q in enumerate(Q):
            t = uni(Q[min(i+1, 12)]-Q[max(i-1, 0)]); a = uni(np.cross(t, A3(.3, .5, .8))); b = np.cross(t, a); e = r*(1 if 0 < i < 12 else .35)
            for k in range(m): g = 2*np.pi*k/m; w = a*np.cos(g)+b*np.sin(g); v.append(q+w*e); nn.append(w)
        for i in range(12): fc += [(i*m+k, i*m+(k+1) % m, (i+1)*m+(k+1) % m, (i+1)*m+k) for k in range(m)]
        s.solida(osso, np.array(v), fc, np.array(nn), hxl(cor))
    def solida(s, osso, v, f, n, cor, lustro=False): s.P.append(('dura', Pele(s.nome+'_d', len(v), f, np.broadcast_to(cor, (len(v), 3)), s.lus if lustro else s.mat), np.asarray(v), np.asarray(n), osso))
    def bola(s, osso, c, r, cor, lustro=False, e=(1, 1, 1), eixo=None, corta=None, m=20):
        """esfera ou calota; cor pode depender do ângulo até o eixo"""
        a, b = np.meshgrid(np.linspace(0, np.pi, m), np.linspace(0, 2*np.pi, m*2), indexing='ij'); d = np.stack([np.sin(a)*np.cos(b), np.sin(a)*np.sin(b), np.cos(a)], -1).reshape(-1, 3)
        if eixo is not None: z = uni(np.array(eixo, float)); x = uni(np.cross([.01, 0, 1.], z)); d = d@np.stack([x, np.cross(z, x), z])
        ang = np.repeat(np.linspace(0, np.pi, m), m*2); f = [(i*m*2+j, (i+1)*m*2+j, (i+1)*m*2+j+1, i*m*2+j+1) for i in range(m-1) for j in range(m*2-1) if corta is None or i*np.pi/(m-1) < corta]; s.solida(osso, np.array(c)+d*r*np.array(e), f, d, cor(ang, d) if callable(cor) else np.array(cor), lustro)
    def cone(s, osso, a, b, r, cor, curva=(0, 0, 0), m=8): a, b = np.array(a), np.array(b); z = uni(b-a); x = uni(np.cross(z, [.3, 1, .1])); y = np.cross(z, x); v = []; n = []; [(v.append(a+(b-a)*t+np.array(curva)*np.sin(t*np.pi)+(x*np.cos(q)+y*np.sin(q))*r*(1-t)**.7), n.append(x*np.cos(q)+y*np.sin(q))) for t in np.linspace(0, 1, 6) for q in np.linspace(0, 2*np.pi, m, endpoint=False)]; s.solida(osso, np.array(v), [(i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j) for i in range(5) for j in range(m)], np.array(n), np.array(cor), True)
    # ---- movimento
    def aplica(s, J, R0, t0, f=0.):
        """J = {osso: (origem em repouso, giro, origem nova)}"""
        for p in s.P:
            if p[0] == 'dura': _, o, v, n, b = p; a, R, q = J[b]; o.poe(((v-a)@R.T+q)@R0.T+t0, n@R.T@R0.T); continue
            _, o, v, n, W, os_ = p[:6]; Rs = np.stack([J[b][1] for b in os_]); ts = np.stack([J[b][2]-J[b][1]@J[b][0] for b in os_]); M = np.einsum('nb,bij->nij', W, Rs); X = np.einsum('nij,nj->ni', M, v)+W@ts; N = uni(np.einsum('nij,nj->ni', M, n)); X, N = X@R0.T+t0, N@R0.T
            if p[0] == 'pele': o.poe(X, N); continue
            F, L, R, so, K, cu, ve, fa, bi = p[6:]; F = uni(np.einsum('nij,nj->ni', M, F))@R0.T
            if ve: F = uni(F+ve*np.stack([np.sin(f*.23+X[:, 2]*5+fa*.25), .3*np.cos(f*.17+fa), .5*np.sin(f*.29+X[:, 0]*6+fa*.2)], 1))
            S = uni(np.cross(F, N)); w = np.linspace(0, 1, K)[None, :, None]; al = so[:, None, None]*(1-cu*w); d = F[:, None]*np.cos(al)+N[:, None]*np.sin(al); pr = 1.12*np.sin(np.pi*w**(.60*min(1., bi+.2))); ce = X[:, None]+d*L[:, None, None]*w+N[:, None]*.0015; ce = ce+np.array([0, 0, -1.])*(L[:, None, None]*w)**2*.35; ce = ce+S[:, None]*(L[:, None, None]*.11*(np.sin(w*3.6+fa[:, None, None])-np.sin(fa)[:, None, None])); q = S[:, None]*(R[:, None, None]*pr); P = np.stack([ce-q, ce+N[:, None]*(R[:, None, None]*pr*.30*np.clip(L/.08, .15, 1)[:, None, None]), ce+q], 2).reshape(-1, 3); ti = (.04+.26*np.clip((L-.035)/.07, 0, 1))[:, None, None]; nn = N[:, None]+d*.22*w*np.clip(L/.08, .15, 1)[:, None, None]; o.poe(P, uni(np.stack([nn-S[:, None]*ti, nn, nn+S[:, None]*ti], 2).reshape(-1, 3)))
    def objetos(s): return [p[1].o for p in s.P]
    def mostra(s, sim):
        for o in s.objetos(): o.hide_render = not sim
def dobra2(a, c, l1, l2, lado):
    """joelho no plano (frente, alto)"""
    d = c-a; D = min(np.hypot(*d), (l1+l2)*.998); u = d/np.hypot(*d); x = (l1*l1-l2*l2+D*D)/(2*D); h = np.sqrt(max(0, l1*l1-x*x)); return a+u*x+np.array([-u[1], u[0]])*h*lado, a+u*D
class Quadrupede(Bicho):
    """D = medidas: bacia, meio, peito, nuca, cabeca, frente/tras = [ombro, cotovelo, punho, pata, dedo], xf, xt, rabo = pontos"""
    def ossos(s, p):
        D = s.D; d3 = lambda q, x=0.: A3(x, *q); J = {}; ap, ac = p.get('bacia', 0.), p.get('torax', 0.); yb = p.get('curva', 0.); Rp = RZ(-yb*.5)@RX(ap); Rc = RZ(yb*.5)@RX(ac); Pp = d3(D['bacia'])+A3(0, *p.get('solta', (0, 0))); me = Pp+Rp@(d3(D['meio'])-d3(D['bacia'])); Pc = me+Rc@(d3(D['peito'])-d3(D['meio'])); J['bacia'] = (d3(D['bacia']), Rp, Pp); J['peito'] = (d3(D['peito']), Rc, Pc); Rm = RX((ap+ac)/2); J['meio'] = (d3(D['meio']), Rm, me)
        Rn = Rc@RZ(p.get('vira', 0.)*.5)@RX(p.get('pesc', 0.)); nb = Pc+Rc@(d3(D['nuca'])-d3(D['peito'])); J['pesc'] = (d3(D['nuca']), Rn, nb); Rh = RZ(p.get('vira', 0.)+yb*.5)@RX(p.get('cab', 0.))@RY(p.get('tomba', 0.)); h = nb+Rn@(d3(D['cabeca'])-d3(D['nuca'])); Rh = Rh*s.cabecao; J['cabeca'] = (d3(D['cabeca']), Rh, h); q = d3(D['cabeca'])+A3(0, *D['queixo']); J['queixo'] = (q, Rh@RX(-p.get('boca', 0.)), h+Rh@(q-d3(D['cabeca'])))
        for sd in (-1, 1): e = d3(D['cabeca'])+A3(sd*D['orelha'][0], *D['orelha'][1:]); J[f'orelha{sd}'] = (e, Rh@RX(p.get('orelha', 0.))@RY(sd*abs(p.get('orelha', 0.))*.3), h+Rh@(e-d3(D['cabeca'])))
        T = D['rabo']; pt = Pp+Rp@(d3(T[0])-d3(D['bacia'])); ar = p.get('rabo', [0]*len(T)); lr = p.get('abana', [0]*len(T)); a = 0; l = 0
        for i in range(len(T)-1): a += ar[i]; l += lr[i]; R = Rp@RZ(l)@RX(-a); J[f'rabo{i}'] = (d3(T[i]), R, pt); pt = pt+R@(d3(T[i+1])-d3(T[i]))
        for nome, tras in (('f', False), ('t', True)):
            q = np.array(D['tras' if tras else 'frente'], float); x = D['xt' if tras else 'xf']; b, Rb, Pb = J['bacia' if tras else 'peito']; l = [np.hypot(*(q[i+1]-q[i])) for i in range(4)]; an = [np.arctan2(*(q[i+1]-q[i])[::-1]) for i in range(4)]
            for sd in (-1, 1):
                c = p['pes'][nome+('e' if sd < 0 else 'd')]; r = Pb+Rb@(d3(q[0], sd*x)-b); a0 = np.array([-r[1], r[2]]); a0 = a0+np.array([c.get('omb', 0.), 0]); pa = q[3]+np.array([c['u'], c['z']]); m = an[2]+c.get('dobra', 0.); pu = pa-l[2]*np.array([np.cos(m), np.sin(m)]); co, pu = dobra2(a0, pu, l[0], l[1], 1 if tras else -1); pa = pu+l[2]*np.array([np.cos(m), np.sin(m)]); K = [a0, co, pu, pa]; g = [np.arctan2(*(K[i+1]-K[i])[::-1]) for i in range(3)]+[an[3]+c.get('dedo', 0.)]; xx = r[0]+c.get('x', 0.)*sd
                for i in range(4): xi = xx if i else r[0]; J[f'{nome}{i}{sd}'] = (d3(q[i], sd*x), RX(g[i]-an[i]), A3(xi, *K[i]))
        return J
    def pose(s, pos=(0, 0, 0), giro=0., incl=0., rola=0., f=0., **p): s.aplica(s.ossos(p), RZ(giro)@RX(incl)@RY(rola)*s.esc, np.array(pos, float), f)
    def pernas(s, rf, rt, pata=1.18):
        P = []; D = s.D; s.garras = []
        for nome, q, x, r in (('f', D['frente'], D['xf'], rf), ('t', D['tras'], D['xt'], rt)):
            for sd in (-1, 1):
                for i in range(4): P.append((f'{nome}{i}{sd}', A3(sd*x*(1-.12*(i == 0)), *q[i]), A3(sd*x, *q[i+1]), r[i][0], r[i][1], (pata, .86) if i == 3 else (.82, 1) if i == 0 else (.92, 1)))
                for k in (-1, 0, 1): P.append((f'{nome}3{sd}', A3(sd*x+k*r[3][1]*.72, q[4][0]-.02, q[4][1]-.004), A3(sd*x+k*r[3][1]*.92, q[4][0]+r[3][1]*(.62-.30*abs(k)), q[4][1]-.010), r[3][1]*.50, r[3][1]*.47, (1, .95))); y = q[4][0]+r[3][1]*(.62-.30*abs(k)); s.garras.append((f'{nome}3{sd}', A3(sd*x+k*r[3][1]*.92, y+r[3][1]*.34, q[4][1]-.008), A3(sd*x+k*r[3][1]*.96, y+r[3][1]*.86, q[4][1]-.030), r[3][1]*.15))
        return P
def pe_galope(f, T, fase, duty, r, c, h, fr):
    """caminho da pata: apoio reto para trás, volta dobrada pelo ar"""
    x = (f/T-fase) % 1.
    if x < duty: q = x/duty; return dict(u=c+r*(1-2*q), z=0., dobra=(.35-.75*q)*(1 if fr else .8), dedo=max(0, q-.7)*-1.8, omb=.04*(1-2*q))
    q = (x-duty)/(1-duty); e = q*q*(3-2*q); return dict(u=c-r*np.cos(np.pi*e), z=h*np.sin(np.pi*q**.85)**1.1, dobra=-(1.75 if fr else 1.25)*np.sin(np.pi*min(1, q*1.12))**1.2+.35*q, dedo=-1.0*np.sin(np.pi*q)+.25*q, omb=-.04*np.cos(np.pi*e))
def galope(f, T=12., r=.40, raiva=.5):
    """galope de verdade: traseiras quase juntas, depois dianteiras; a coluna arqueia quando as patas se cruzam embaixo e estica no voo"""
    w = 2*np.pi*f/T; ar = np.cos(w-2*np.pi*.88); P = dict(te=pe_galope(f, T, 0., .26, r, .10, .26, False), td=pe_galope(f, T, .09, .26, r, .10, .26, False), fe=pe_galope(f, T, .42, .25, r, .04, .30, True), fd=pe_galope(f, T, .54, .25, r, .04, .30, True)); sub = np.sin(w-2*np.pi*.20)
    return dict(pes=P, bacia=.05-.19*ar, torax=.0+.15*ar, solta=(.02*ar, .02+.05*np.sin(w*1.-2*np.pi*.62)), pesc=-.28-.16*ar, cab=-.02+.07*sub, orelha=.75, boca=.22+.06*sub, rabo=[-.45+.20*sub, .12*np.sin(w-1.6), .16*np.sin(w-2.4), .2*np.sin(w-3.2)], abana=[.05*np.sin(w/2)]*4)
def salto(q, T0=0.):
    """q 0..1: agacha, estica, recolhe"""
    a = passo(q, 0, .30); b = passo(q, .30, .62); P = {}; es = a*(1-.35*b)
    for k in ('fe', 'fd', 'te', 'td'): fr = k[0] == 'f'; m = .03*(k[1] == 'd'); P[k] = dict(u=(.46*es+m if fr else -.46*es-m), z=(.10+.34*a if fr else .10*a+.12*b), dobra=(-.9*(1-a)+.15 if fr else -.5*a), dedo=-.5*a)
    return dict(pes=P, bacia=-.05+.22*a, torax=.10+.12*a, solta=(0, -.10*(1-a)), pesc=-.18+.1*a, cab=.10*a, orelha=.8, boca=.35, rabo=[-.75*a, .1, .1, .1])
def parado(**k): z = dict(u=0., z=0.); return dict(dict(pes=dict(fe=z, fd=z, te=z, td=z)), **k)
# ------------------------------------------------------------------ LOBO
class Lobo(Quadrupede):
    esc = 1.0; cabecao = 1.20
    D = dict(bacia=(-.40, .84), meio=(-.06, .84), peito=(.26, .82), nuca=(.38, .92), cabeca=(.59, 1.09), queixo=(.05, -.055), orelha=(.082, -.02, .105), frente=[(.30, .78), (.18, .53), (.24, .26), (.275, .055), (.35, .036)], tras=[(-.42, .80), (-.28, .52), (-.53, .30), (-.465, .055), (-.385, .036)], xf=.115, xt=.105, rabo=[(-.52, .92), (-.70, .82), (-.88, .66), (-1.02, .50), (-1.10, .38)])
    def __init__(s, n=1.):
        super().__init__('lobo'); D = s.D; c = lambda x, u, z: A3(x, D['cabeca'][0]+u, D['cabeca'][1]+z); T = D['rabo']
        P = [('peito', A3(0, .30, .80), A3(0, .04, .79), .185, .165, (.80, 1.08)), ('meio', A3(0, .04, .80), A3(0, -.26, .84), .155, .115, (.80, 1)), ('bacia', A3(0, -.26, .85), A3(0, -.46, .84), .125, .11, (.92, 1)), ('peito', A3(0, .36, .74), A3(0, .40, .86), .11, .12, (.85, 1)), ('pesc', A3(0, .34, .90), A3(0, .57, 1.06), .155, .118, (.88, 1)), ('peito', A3(0, .24, .98), A3(0, .10, .95), .07, .06, (.9, 1))]
        P += s.pernas([(.105, .066), (.060, .042), (.037, .034), (.040, .040)], [(.135, .076), (.072, .042), (.037, .034), (.039, .039)], 1.08); P += [(f'rabo{i}', A3(0, *T[i]), A3(0, *T[i+1]), (.04, .055, .055, .035)[i], (.055, .055, .035, .012)[i], (1, 1)) for i in range(4)]
        P += [('cabeca', c(0, -.01, .015), c(0, .09, .025), .108, .092, (1, .95)), ('cabeca', c(0, .10, .004), c(0, .285, -.018), .080, .052, (.90, .98)), ('cabeca', c(0, .13, .036), c(0, .285, .012), .038, .034, (1, 1))]
        for q in (-1, 1): P += [('cabeca', c(q*.055, .02, -.035), c(q*.045, .09, -.030), .070, .050, (.9, 1)), ('cabeca', c(q*.040, .115, .058), c(q*.062, .070, .060), .026, .030, (1, 1)), ('cabeca', c(q*.022, .27, -.040), c(q*.034, .16, -.052), .022, .024, (1, 1))]
        ESC, CIN, CLA, CRE = [hxl(h) for h in ('#39415c', '#7682a4', '#b4bed2', '#f0eadc')]
        def cor(p, n):
            u, z, x = -p[:, 1], p[:, 2], np.abs(p[:, 0]); r = .012*ruido(p, 6, 1); hu, hz = u-D['cabeca'][0], z-D['cabeca'][1]; ca = passo(u, .46, .58)*passo(z, .86, .96); al = np.clip(n[:, 2]*.5+.5, 0, 1); q = np.where(u < -.5, al, passo(z+r+.30*passo(-u, .16, .30)*passo(z, .36, .56), .60, .96)*.86+al*.14); C = CRE+(CLA-CRE)*passo(q, .18, .38)[:, None]; C = C+(CIN-C)*passo(q, .34, .56)[:, None]; C = C+(ESC-C)*passo(q+r, .72, .92)[:, None]; pe = passo(z, .66, .40)[:, None]*(1-passo(-u, .60, .72))[:, None]*passo(np.abs(n[:, 0]), .15, .5)[:, None]; C = C+(CLA*.92-C)*pe*.85; C = C+(CRE-C)*passo(z, .16, .06)[:, None]*.8; pt = passo(-u, .92, 1.02)[:, None]; C = C+(ESC-C)*pt
            H = CIN+(ESC-CIN)*(passo(hz, .055, .10)*passo(-hu, -.12, -.02))[:, None]; ma = passo(hz+.10*hu, .018, -.022)*passo(hu, -.02, .04); H = H+(CRE-H)*np.maximum(ma, passo(hz, -.02, -.07))[:, None]; po = passo(hu, .10, .16)*passo(x, .030, .012)*passo(hz, -.03, .0); H = H+(ESC*1.25-H)*po[:, None]*.75; so = np.exp(-((x-.045)/.022)**2-((hu-.125)/.03)**2-((hz-.082)/.018)**2); H = H+(CRE-H)*so[:, None]; sb = np.exp(-((hz-(.052+.42*(x-.045)))/.0085)**2)*passo(x, .018, .030)*passo(x, .100, .082)*passo(hu, .06, .09); H = H+(ESC*.6-H)*np.clip(sb*1.3, 0, 1)[:, None]; ol = np.exp(-((x-.060)/.022)**2-((hu-.125)/.036)**2-((hz-.028)/.024)**2); H = H+(ESC*.55-H)*np.clip(ol*1.5, 0, 1)[:, None]
            return C+(H-C)*ca[:, None]
        def flu(p, n):
            F = np.zeros_like(p); u, z = -p[:, 1], p[:, 2]; F[:, 1] = 1; F[:, 2] = -.35; pe = passo(z, .66, .45)*(u > -.60); F[:, 1] = F[:, 1]*(1-pe); F[:, 2] = F[:, 2]-pe; ra = (u < -.55) & ((z > .39) | (u < -.75)); F[ra] = A3(0, -.75, -.65); pg = passo(u, .30, .40)*passo(z, 1.05, .8); F[:, 2] -= pg*1.2; hu = u-D['cabeca'][0]; ca = (hu > -.02) & (z > 1.0); F[ca] = A3(0, -1., -.10); F[ca, 0] = np.sign(p[ca, 0])*.55; return F
        def co(p, n):
            u, z, x = -p[:, 1], p[:, 2], np.abs(p[:, 0]); hu, hz = u-D['cabeca'][0], z-D['cabeca'][1]; L = .066+.095*passo(u, .10, .36)*passo(z, .56, .70)+.03*passo(z, .95, 1.); L = L*(1-.62*passo(z, .55, .32)); L = np.where((u < -.56) & ((z > .39) | (u < -.75)), .165*(1-.6*passo(-u, 1.07, 1.10)), L); ca = (hu > -.10) & (hz > -.14); Lc = .070-.050*passo(hu, .0, .11); Lc = np.where((x > .06) & (hu < .06) & (hz < .03), .150, Lc); Lc = Lc*(1-.62*passo(hu, .13, .20)); L = np.where(ca, Lc, L); ol = (np.abs(x-.058) < .026) & (np.abs(hz-.034) < .024) & (hu > .08); return np.where(ol | (hu > .325), 0, np.where(z < .045, .016, L))
        la = lambda p, n: .0044+.118*co(p, n); b = s.corpo(P, cor, .024, .0115); s.pelo(b, int(34000*n), co, la, flu, cor, sobe=lambda p, n: .13+1.6*np.minimum(co(p, n), .12), niveis=8, var=.09, raiz=.80, ponta=1.10)
        [s.cone(o, a, b_, r_, hxl('#2a2430')) for o, a, b_, r_ in s.garras]
        # queixo, dentes, língua
        q = [('queixo', c(0, .05, -.078), c(0, .265, -.085), .040, .024, (1.0, .72)), ('queixo', c(0, .02, -.070), c(0, .07, -.082), .050, .042, (1.1, .7))]; b2 = s.corpo(q, lambda p, n: np.broadcast_to(CRE*.97, p.shape), .012, .008); s.pelo(b2, int(1800*n), lambda p, n: .030*(n[:, 2] < .35)*(1-.4*passo(-p[:, 1], .7, .85)), .0045, flu, lambda p, n: np.broadcast_to(CRE, p.shape), .22, 3)
        bo = hxl('#4a1226'); s.bola('queixo', c(0, .165, -.071), 1., bo, e=(.030, .115, .012)); s.bola('cabeca', c(0, .165, -.050), 1., bo*.8, e=(.036, .125, .014)); s.bola('queixo', c(0, .180, -.062), 1., hxl('#e8687c'), e=(.019, .095, .008)); br = hxl('#fff8e8')
        for l in (-1, 1):
            s.cone('cabeca', c(l*.027, .280, -.048), c(l*.029, .286, -.092), .0085, br); s.cone('queixo', c(l*.021, .262, -.075), c(l*.022, .270, -.040), .007, br); [s.cone('cabeca', c(l*(.030+.004*i), .245-.028*i, -.056), c(l*(.031+.004*i), .245-.028*i, -.074), .006, br) for i in range(5)]; [s.cone('queixo', c(l*(.023+.004*i), .235-.028*i, -.074), c(l*(.024+.004*i), .235-.028*i, -.058), .0055, br) for i in range(5)]
            # orelha: concha de verdade, com pelo claro por dentro
            e = lambda t, w: c(l*(.080+.030*t+w*(.044*(1-t)**.75)*1.0), -.015-.030*t+(.020*(1-abs(w)**2))*-1*(1-t), .085+.150*t); K, m = 8, 7; v = [e(i/K, j/m*2-1) for i in range(K+1) for j in range(m+1)]; fc = [(i*(m+1)+j, i*(m+1)+j+1, (i+1)*(m+1)+j+1, (i+1)*(m+1)+j) for i in range(K) for j in range(m)]; ct = np.array([(CIN*.9 if abs(j/m*2-1) > .7 else hxl('#b88a92')*(.62+.5*i/K)) for i in range(K+1) for j in range(m+1)]); s.solida(f'orelha{l}', v, fc, np.tile(uni(A3(l*.3, .8, .45)), (len(v), 1)), ct); vb = np.array(v)+A3(0, -.012, .002); s.solida(f'orelha{l}', vb, fc, np.tile(uni(A3(l*.5, -.5, .6)), (len(v), 1)), ESC*1.05)
            qo = [(f'orelha{l}', c(l*(.080+.030*t), -.034-.030*t, .085+.150*t), c(l*(.080+.030*(t+.24)), -.034-.030*(t+.24), .085+.150*(t+.24)), .040*(1-t)**.8+.004, .040*(1-t-.24)**.8+.004 if t < .75 else .004, (1, 1)) for t in (0, .25, .5, .75)]; qo = [(a, p1, p2, r1*.45, r2*.45, (2.0, 1)) for a, p1, p2, r1, r2, _ in qo]; bb = s.corpo(qo, lambda p, n: np.where((n[:, 1] < -.45)[:, None], hxl('#c0909c'), ESC*1.15), .006, .006); s.pelo(bb, int(900*n), lambda p, n: np.where((n[:, 1] < -.45) & (p[:, 2] > D['cabeca'][1]+.105), 0, .030), .004, lambda p, n: np.broadcast_to(A3(l*.15, -.15, 1), p.shape), lambda p, n: np.where((np.abs(n[:, 0]) > .8)[:, None], CIN, ESC*1.3), .16, 3)
        s.olho(.057, .128, .040, .0285, (.80, .60, .04), 1.02, '#ffb21e', '#2a1c18', '#5a6688', .42, .66)
        s.bola('cabeca', c(0, .318, .004), 1., hxl('#241c2c'), True, e=(.036, .026, .027)); [s.bola('cabeca', c(l*.017, .338, -.003), 1., hxl('#08050c'), e=(.0085, .008, .0065)) for l in (-1, 1)]; s.traco('cabeca', [c(0, .334, -.020), c(0, .322, -.045)], .0035)
# ------------------------------------------------------------------ LEÃO
class Leao(Quadrupede):
    esc = 1.10; cabecao = 1.22
    D = dict(bacia=(-.50, .90), meio=(-.08, .92), peito=(.32, .90), nuca=(.44, 1.02), cabeca=(.66, 1.22), queixo=(.03, -.085), orelha=(.125, -.03, .125), frente=[(.36, .86), (.24, .56), (.30, .25), (.32, .065), (.42, .045)], tras=[(-.50, .86), (-.34, .55), (-.60, .32), (-.52, .065), (-.42, .045)], xf=.165, xt=.150, rabo=[(-.62, .98), (-.82, .92), (-1.02, .74), (-1.14, .54), (-1.24, .40)])
    def __init__(s, n=1.):
        super().__init__('leao'); D = s.D; c = lambda x, u, z: A3(x, D['cabeca'][0]+u, D['cabeca'][1]+z); T = D['rabo']
        P = [('peito', A3(0, .34, .88), A3(0, .04, .87), .235, .205, (.86, 1.02)), ('meio', A3(0, .04, .87), A3(0, -.32, .91), .195, .150, (.86, 1)), ('bacia', A3(0, -.32, .92), A3(0, -.56, .90), .165, .145, (.94, 1)), ('pesc', A3(0, .40, .98), A3(0, .64, 1.18), .200, .150, (.95, 1)), ('peito', A3(0, .44, .80), A3(0, .46, .94), .13, .15, (.95, 1)), ('peito', A3(0, .28, 1.08), A3(0, .12, 1.05), .08, .07, (1.1, 1))]
        P += s.pernas([(.150, .094), (.086, .060), (.054, .052), (.060, .060)], [(.172, .100), (.092, .052), (.042, .042), (.050, .050)], 1.18); P += [(f'rabo{i}', A3(0, *T[i]), A3(0, *T[i+1]), (.042, .030, .026, .024)[i], (.030, .026, .024, .02)[i], (1, 1)) for i in range(4)]
        P += [('cabeca', c(0, -.02, .02), c(0, .08, .03), .146, .118, (.94, .98)), ('cabeca', c(0, .09, .052), c(0, .262, .016), .052, .047, (1.0, 1)), ('cabeca', c(0, .10, -.02), c(0, .20, -.03), .092, .070, (1.05, .9))]
        for q in (-1, 1): P += [('cabeca', c(q*.040, .195, -.048), c(q*.046, .235, -.052), .048, .044, (1, .92)), ('cabeca', c(q*.050, .135, .085), c(q*.088, .085, .080), .034, .036, (1, .8)), ('cabeca', c(q*.082, .07, -.015), c(q*.070, .12, -.045), .055, .045, (1, 1))]
        OC, CL, ES, BR = [hxl(h) for h in ('#d08a3a', '#f6d69a', '#9a5a26', '#fff2d8')]
        def cor(p, n):
            u, z, x = -p[:, 1], p[:, 2], np.abs(p[:, 0]); hu, hz = u-D['cabeca'][0], z-D['cabeca'][1]; r = .06*ruido(p, 7, 2); al = n[:, 2]*.5+.5; C = CL+(OC-CL)*passo(al+r+passo(z, .55, .9)*.25, .22, .60)[:, None]; C = C+(ES-C)*(passo(al+r, .86, 1.05)*.5)[:, None]; C = C+(CL*.98-C)*(passo(z, .30, .10)*.6)[:, None]; ca = passo(hu, -.10, .0)*passo(hz, -.20, -.14); H = OC*1.05+(OC-OC)*0; fo = passo(hz, .02, -.03)*passo(hu, .10, .16); H = H+(BR-H)*fo[:, None]; so = np.exp(-((x-.052)/.030)**2-((hz-.012)/.018)**2-((hu-.16)/.04)**2); H = H+(BR-H)*np.clip(so*1.3, 0, 1)[:, None]; H = H+(ES-H)*(np.exp(-(x/.016)**2)*passo(hz, .06, .10))[:, None]*.6; ol = np.exp(-((x-.072)/.028)**2-((hu-.150)/.045)**2-((hz-.044)/.022)**2); H = H+(hxl('#3a1c14')-H)*np.clip(ol*1.5, 0, 1)[:, None]; sb = np.exp(-((hz-(.080+.40*(x-.062)))/.011)**2)*passo(x, .022, .036)*passo(x, .122, .10)*passo(hu, .05, .09); H = H+(ES*.55-H)*np.clip(sb*1.25, 0, 1)[:, None]; tr = np.exp(-((x-.047-(.04-hz)*-.12)/.008)**2)*passo(hz, .035, .02)*passo(hz, -.05, -.02)*passo(hu, .14, .17); H = H+(ES*.7-H)*(tr*.7)[:, None]
            return C+(H-C)*ca[:, None]
        def flu(p, n):
            F = np.zeros_like(p); u, z = -p[:, 1], p[:, 2]; F[:, 1] = 1; F[:, 2] = -.30; pe = passo(z, .70, .50)*(u > -.7); F[:, 1] *= 1-pe; F[:, 2] -= pe; F[u < -.68] = A3(0, -.6, -.75); hu = u-D['cabeca'][0]; ca = (hu > -.02) & (z > 1.0); F[ca] = A3(0, -.8, .35); F[ca, 0] = np.sign(p[ca, 0])*.5; bo = (hu > .16) & (z < 1.21) & ca if False else (hu > .16) & (z < 1.21) & (z > 1.0); F[bo] = A3(0, -.3, -.7); F[bo, 0] = np.sign(p[bo, 0])*.9; return F
        def co(p, n): u, z, x = -p[:, 1], p[:, 2], np.abs(p[:, 0]); hu, hz = u-D['cabeca'][0], z-D['cabeca'][1]; L = np.where(hu > .02, np.where(hz > -.2, .022, .04), np.where(z < .3, .022, .034)); ol = (np.abs(x-.068) < .032) & (np.abs(hz-.046) < .028) & (hu > .08); return np.where(ol | ((hu > .262) & (hz > -.03) & (x < .04)), 0, L)
        b = s.corpo(P, cor, .028, .0135); s.pelo(b, int(26000*n), co, lambda p, n: .0042+.22*co(p, n), flu, cor, sobe=.10, niveis=8, var=.045, raiz=.80, ponta=.96)
        [s.cone(o, a, b_, r_, hxl('#4a3428')) for o, a, b_, r_ in s.garras]
        # juba em três camadas, de trás para a frente
        J1, J2, J3 = hxl('#5a2414'), hxl('#8a3c18'), hxl('#c8702a'); dj = lambda p: (-p[:, 1]-D['cabeca'][0], p[:, 2]-D['cabeca'][1], np.abs(p[:, 0]))
        def fj(p, n):
            hu, hz, x = dj(p); pf = passo(hz, -.10, -.34); R = np.stack([p[:, 0], np.zeros(len(p)), hz-.0], 1); R = R/(np.linalg.norm(R, axis=1)[:, None]+1e-6); F = n*.42+R*(.85*(1-pf))[:, None]+A3(0, -.95, 0)*(1-.45*pf)[:, None]; F[:, 2] -= 1.15*pf+.30*passo(x, .06, .14)*(1-pf); F[:, 0] *= .62+.38*pf; F[:, 0] += .05*np.sin(p[:, 2]*46+p[:, 1]*30); return F
        def cj(k):
            def f(p, n):
                hu, hz, x = dj(p); r = .035*ruido(p, 12, 4+k); borda = np.hypot(x/1.0, hz-.02); m = {0: passo(hu, -.52, -.40)*passo(hu, -.02, -.10)*passo(hz, -.62, -.48), 1: passo(hu, -.36, -.26)*passo(hu, -.05, -.11)*passo(hz, -.46, -.36), 2: passo(hu+r, -.12, -.05)*np.maximum(passo(hu, .070, .050)*passo(borda, .095, .12), passo(hu, .100, .085)*passo(hz, .098, .112)*passo(x, .085, .06))}[k]; m = m*np.where(k == 0, passo(p[:, 2]-.55*x, .70, .80), 1.); return np.where(m > .25, (.25, .26, .215)[k]*(.65+.35*m)*(1+.12*passo(hz, -.05, -.30))*(1-.30*passo(hz, .06, .14)*(k == 2)), 0)
            return f
        cjj = lambda a, b_: lambda p, n: a+(b_-a)*np.clip(.5+.6*ruido(p, 16, 9), 0, 1)[:, None]
        s.pelo(b, int(3400*n), cj(0), .0200, fj, cjj(J1*.8, J2), .55, 7, 1.1, 1.35, .55, .10, .14, .8); s.pelo(b, int(3600*n), cj(1), .0190, fj, cjj(J1*1.2, J2*1.25), .75, 7, 1.1, 1.4, .55, .10, .14, .8); s.pelo(b, int(2800*n), cj(2), .0160, fj, cjj(J2*1.1, J3*1.15), .95, 7, 1.0, 1.35, .60, .07, .12, .8)
        tb = [('rabo3', A3(0, *T[3]), A3(0, *T[4]), .03, .03, (1, 1))]; b3 = s.corpo(tb, lambda p, n: np.broadcast_to(J1, p.shape), .01, .01); s.pelo(b3, int(300*n), .13, .012, lambda p, n: np.broadcast_to(A3(0, -.55, -.8), p.shape), cjj(J1, J2), .45, 5, .9)
        q = [('queixo', c(0, .04, -.105), c(0, .200, -.112), .060, .046, (1.15, .68))]; b2 = s.corpo(q, lambda p, n: np.broadcast_to(BR*.95, p.shape), .012, .009); s.pelo(b2, int(1500*n), lambda p, n: .034*(n[:, 2] < .30), .005, lambda p, n: np.broadcast_to(A3(0, -.4, -.9), p.shape), lambda p, n: np.broadcast_to(BR, p.shape), .3, 4); s.pelo(b2, int(420*n), lambda p, n: .14*(n[:, 2] < -.2), .010, lambda p, n: np.broadcast_to(A3(0, -.35, -1), p.shape), cjj(J2, J3), .5, 5, .6)
        bo = hxl('#4c0f20'); br = hxl('#fff6e0'); s.bola('queixo', c(0, .125, -.090), 1., bo, e=(.050, .100, .016)); s.bola('cabeca', c(0, .125, -.066), 1., bo*.75, e=(.064, .110, .020)); s.bola('queixo', c(0, .140, -.078), 1., hxl('#e8707c'), e=(.034, .085, .012))
        for l in (-1, 1):
            s.cone('cabeca', c(l*.040, .222, -.066), c(l*.041, .226, -.140), .0145, br); s.cone('queixo', c(l*.034, .200, -.098), c(l*.035, .206, -.044), .012, br); [s.cone('cabeca', c(l*.009*(1+2*i), .240, -.070), c(l*.009*(1+2*i), .240, -.088), .007, br) for i in range(2)]; [s.cone('queixo', c(l*.008*(1+2*i), .214, -.094), c(l*.008*(1+2*i), .214, -.078), .006, br) for i in range(2)]; [s.cone('cabeca', c(l*.056, .175-.035*i, -.074), c(l*.056, .175-.035*i, -.100), .010, br) for i in range(3)]
            eo = [(f'orelha{l}', c(l*.112, -.005, .105), c(l*.148, -.010, .150), .042, .033, (1, 1))]; eo = [(a, p1, p2, r1, r2, (1.1, 1.05)) for a, p1, p2, r1, r2, _ in eo]; bb = s.corpo(eo, lambda p, n: np.where((n[:, 1] < -.55)[:, None], hxl('#6a3428'), OC), .008, .008); s.pelo(bb, int(900*n), lambda p, n: np.where(n[:, 1] < -.7, 0, .034), .005, lambda p, n: n*.6+A3(0, .25, .4), lambda p, n: np.where((n[:, 1] < -.3)[:, None], BR, OC), .5, 3)
            for i in range(4): a = c(l*(.052+.008*i), .238-.012*i, -.040-.010*(i % 2)); s.cone('cabeca', a, a+A3(l*(.17+.02*i), -.03-.02*i, .03-.035*i), .0016, np.ones(3), A3(0, 0, .02), 4)
        s.olho(.060, .152, .050, .0305, (.36, .93, .0), 1.0, '#ff9f16', '#f4e8d4', '#b06a2a', .46, .58, .34)
        nz = hxl('#7a3438'); s.corpo([('cabeca', c(-.026, .280, .020), c(.026, .280, .020), .019, .019, (1, .8)), ('cabeca', c(-.018, .286, .012), c(0, .288, -.010), .016, .011, (1, 1)), ('cabeca', c(.018, .286, .012), c(0, .288, -.010), .016, .011, (1, 1))], lambda p, n: nz*(1+.35*np.clip(n[:, 2], 0, 1))[:, None], .010, .004); [s.bola('cabeca', c(l*.020, .300, .006), 1., hxl('#1a0a10'), e=(.0095, .007, .0060)) for l in (-1, 1)]
        s.traco('cabeca', [c(0, .296, -.018), c(0, .284, -.060)], .0050); [s.traco('cabeca', [c(0, .284, -.060), c(l*.024, .286, -.082), c(l*.055, .268, -.088), c(l*.088, .215, -.076)], .0048) for l in (-1, 1)]

# ------------------------------------------------------------------ ÁGUIA
class Aguia(Bicho):
    """cada pena da asa é uma peça: 10 rêmiges na mão, 13 no braço e três fileiras de coberteiras em cima e embaixo"""
    esc = 1.28; D = dict(cabeca=(.31, .08))
    def __init__(s, n=1.):
        super().__init__('aguia'); BR, ES, ME, OU, AM = [hxl(h) for h in ('#fbf4e4', '#3a241a', '#6e4526', '#b07a3e', '#ffb41e')]
        P = [('corpo', A3(0, .14, -.005), A3(0, -.24, -.005), .118, .062, (1, .95)), ('corpo', A3(0, .12, -.045), A3(0, -.02, -.055), .095, .085, (1.05, 1)), ('corpo', A3(0, .16, .03), A3(0, .27, .07), .092, .066, (1, 1)), ('cabeca', A3(0, .29, .078), A3(0, .345, .082), .064, .053, (.95, .95))]
        for l in (-1, 1): P += [('cabeca', A3(l*.022, .385, .104), A3(l*.046, .335, .106), .011, .014, (1, .8)), (f'pe{l}', A3(l*.055, -.06, -.07), A3(l*.060, -.04, -.165), .050, .026, (1, 1))]
        def cor(p, n): u, z = -p[:, 1], p[:, 2]; r_ = .5+.5*ruido(p, 22, 3); C = ES+(ME-ES)*np.clip(r_, 0, 1)[:, None]; C = C+(OU-C)*(passo(u, .10, .22)*.55)[:, None]; w_ = passo(u+.02*ruido(p, 30, 5), .205, .235)[:, None]; C = C+(BR-C)*w_; ol = np.exp(-((np.abs(p[:, 0])-.045)/.014)**2-((u-.365)/.024)**2-((z-.088)/.012)**2)[:, None]; return C+(hxl('#4a3a30')-C)*np.clip(ol*1.2, 0, 1)
        b = s.corpo(P, cor, .016, .0085); flu = lambda p, n: np.broadcast_to(A3(0, -1, -.12), p.shape)*1.
        def co(p, n): u, z = -p[:, 1], p[:, 2]; L = np.where(u > .24, .040, .062); L = L*(1-.5*passo(u, .32, .37)); return np.where((np.abs(np.abs(p[:, 0])-.045) < .016) & (np.abs(z-.090) < .013) & (u > .33) | (u > .392), 0, L)
        s.pelo(b, int(7500*n), co, lambda p, n: .004+.13*co(p, n), flu, cor, sobe=.16, niveis=6, curva=.8, raiz=.62, ponta=1.22, var=.10, bico=2.0)
        q = [('cabeca', A3(0, .385, .078), A3(0, .440, .080), .034, .025, (.80, 1)), ('cabeca', A3(0, .440, .080), A3(0, .472, .062), .024, .015, (.72, 1)), ('cabeca', A3(0, .472, .062), A3(0, .478, .030), .014, .004, (.72, 1)), ('cabeca', A3(0, .37, .060), A3(0, .435, .056), .022, .010, (.85, .8))]; bk = esculpe(q, .006, .0045); s.solida('cabeca', bk[0], bk[1], bk[2], AM*(1.05-.55*passo(-bk[0][:, 1], .448, .485))[:, None], True)
        for l in (-1, 1): s.cone('cabeca', A3(l*.020, .425, .090), A3(l*.022, .412, .094), .0045, hxl('#5a3410')); s.cone('cabeca', A3(l*.026, .375, .066), A3(l*.018, .455, .060), .0028, hxl('#a86a10'))
        s.olho(.043, .365, .013, .0165, (.80, .60, .02), .98, '#ffd21e', '#3a2410', '#d8ccb0', .50, .60, .40)
        for l in (-1, 1):
            f = f'pe{l}'; t = [(f, A3(l*.060, -.04, -.15), A3(l*.060, -.030, -.235), .017, .014, (1, 1))]; D_ = [(-.022, .075), (.004, .088), (.030, .072)]; t += [(f, A3(l*.060, -.030, -.235), A3(l*(.060+x), -.030+y*.6, -.236), .014, .012, (1, 1)) for x, y in D_]+[(f, A3(l*(.060+x), -.030+y*.6, -.236), A3(l*(.060+x*1.4), -.030+y, -.250), .012, .010, (1, 1)) for x, y in D_]+[(f, A3(l*.060, -.030, -.235), A3(l*.060, -.080, -.246), .013, .010, (1, 1))]; k = esculpe(t, .006, .006); s.solida(f, k[0], k[1], k[2], AM*.95, True); [s.cone(f, A3(l*(.060+x*1.4), -.030+y, -.250), A3(l*(.060+x*1.5), -.030+y+.030, -.285), .0085, hxl('#241a20'), A3(0, .012, .006)) for x, y in D_]; s.cone(f, A3(l*.060, -.080, -.246), A3(l*.060, -.100, -.285), .008, hxl('#241a20'))
        # penas: (lado, lugar no braço 0..3, abertura, comprimento, largura, camada, cor, arqueia)
        L = []; g = s.g
        for l in (-1, 1):
            for i in range(10): t = i/9; L.append((l, 2+t*.98, .20+1.18*t**1.1, .40+.13*np.sin(np.pi*(.25+.62*t)), .030-.006*t, -.35-.02*i, ES*.72 if i % 2 else ES*.85, 1.))
            for i in range(14): t = i/13; L.append((l, .12+t*1.85, .02+.16*t, .30+.05*t, .034, -.30+.004*i, ES*(1.05+.15*(i % 2)), .35))
            for (m, a, c1, w_, cam, co_, inv) in ((17, .205, .0, .030, .35, ME*.80, 0), (21, .140, .03, .024, .70, ME*1.10, 0), (24, .090, .05, .019, 1.05, OU*.92, 0), (34, .070, .06, .016, 2.2, ME*1.25, 0), (34, .066, .06, .016, 3.06, ME*1.0, 0), (34, .070, .06, .016, -2.2, ME*1.1, 1), (17, .200, 0, .030, -.85, ME*1.15, 1), (21, .125, 0, .024, -1.2, ME*.80, 1)):
                for i in range(m): t = i/(m-1); L.append((l, .06+t*2.84, .04+.16*min(t*1.5, 1)+1.0*max(0, t-.70)/.30*.85, a*(1.05-.20*t)*g.uniform(.92, 1.08), w_, cam+.01*i, co_*g.uniform(.86, 1.14), .2))
        s.pen = L; K, M = 9, 5; cr = np.array([-1, -.5, 0, .5, 1]); w = np.linspace(0, 1, K); C = []
        for p in L:
            q = np.tile(p[6], (K, M, 1))*(.80+.30*w)[:, None, None]; q[:, 2] *= .62; q[:, 0] *= 1.22; q[:, 4] *= .84
            if p[7] == .2: q[-3:] *= 1.22
            C.append(q)
        for i in range(11): q = np.tile(BR, (K, M, 1))*(.80+.20*w)[:, None, None]; q[:, 2] *= .80; q[:, 4] *= .90; C.append(q)
        N = len(L)+11; fa = np.array([[i*M+j, i*M+j+1, (i+1)*M+j+1, (i+1)*M+j] for i in range(K-1) for j in range(M-1)]); s.asa = Pele('penas', N*K*M, (fa[None]+np.arange(N)[:, None, None]*K*M).reshape(-1, 4), np.array(C).reshape(-1, 3), s.mat); s.K, s.M, s.cr, s.w = K, M, cr, w; s.P.append(('asa', s.asa))
        ab = []; s.osso_asa = []
        for l in (-1, 1): # carne do braço, por baixo das coberteiras
            o = Pele('braco', 26*10, [(i*10+j, i*10+(j+1) % 10, (i+1)*10+(j+1) % 10, (i+1)*10+j) for i in range(25) for j in range(10)], np.tile(ME*1.1, (260, 1)), s.mat); s.osso_asa.append(o); s.P.append(('asa', o))
    def pose(s, pos=(0, 0, 0), giro=0., incl=0., rola=0., bate=0., f=0., fecha=0., garra=0., cauda=.45, cab=0., vira=0., plana=0.):
        """bate = fase da batida (0..1): 0 asa em cima, .5 embaixo; cotovelo e ponta chegam depois. plana 1 = asa parada aberta. fecha 1 = mergulho"""
        R0 = RZ(giro)@RX(incl)@RY(rola)*s.esc; t0 = np.array(pos, float); h = 2*np.pi*bate; k = 1-plana; so = np.clip(-np.sin(h+.25), 0, 1)*k   # so = subindo
        c0 = A3(0, .27, .07); J = dict(corpo=(np.zeros(3), np.eye(3), np.zeros(3)), cabeca=(c0, RZ(vira)@RX(-incl*.75+cab), c0))
        for l in (-1, 1): q = A3(l*.055, -.05, -.07); J[f'pe{l}'] = (q, RX(-1.25+1.75*garra), q)
        P2 = s.P; s.P = [p for p in P2 if p[0] != 'asa']; s.aplica(J, R0, t0, f); s.P = P2; fo = np.clip(fecha+.42*so, 0, 1); V_ = []; Nn = []; back = A3(0, -1, 0)
        el = [(.16+.80*np.cos(h))*k+.10*plana, (.10+.80*np.cos(h-.55))*k+.04*plana, (.10+.98*np.cos(h-1.10))*k+.12*plana]; el = [e*(1-fecha)-(.10, .0, -.05)[i]*fecha for i, e in enumerate(el)]; sw = [(-.18, .30, -.12)[i]*(1-fo)+(-.95, .55, -1.20)[i]*fo for i in range(3)]; tor = (.42*np.sin(h)*k)*(1-fecha); B = {}
        for l in (-1, 1):
            p = A3(l*.085, .10, .045); jo = [p]; D = []; Bk = []; No_ = []
            for i, L in enumerate((.25, .31, .22)): d = A3(l*np.cos(el[i])*np.cos(sw[i]), np.sin(sw[i]), np.sin(el[i])*np.cos(sw[i])); p = p+d*L; jo.append(p); nn = uni(np.cross(d, back)*(l)); nn = nn if nn[2] > 0 or abs(el[i]) > 1.4 else -nn; b = uni(np.cross(nn, d)*l); b = b if b@back > 0 else -b; tt = tor*(.4+.4*i); b, nn = b*np.cos(tt)+nn*np.sin(tt), nn*np.cos(tt)-b*np.sin(tt); D.append(d); Bk.append(b); No_.append(nn)
            B[l] = (np.array(jo), np.array(D), np.array(Bk), np.array(No_))
        def lugar(l, u): jo, D, Bk, No_ = B[l]; i = min(int(u), 2); t = u-i; m = np.clip(u-.5, 0, 2); a = min(int(m), 1); e = m-a; mm = lambda X: uni(X[a]*(1-e)+X[a+1]*e); return jo[i]*(1-t)+jo[i+1]*t, mm(D), mm(Bk), mm(No_)
        w = s.w[:, None, None]; cr = s.cr[None, :, None]; perf = (np.minimum(1, .45+3*s.w)*np.clip(1-((s.w-.72)/.29).clip(0)**2.2, 0, 1)**.5)[:, None, None]
        def pena(o, d, lado, n, L, W, arq, cam): c = o+d*L*w+n*(cam*.010+arq*L*w*w); return c+lado*W*cr*perf+n*W*.22*(1-cr*cr)*perf, np.broadcast_to(uni(n+lado*cr*.35), (s.K, s.M, 3))
        for (l, u, ab, L, W, cam, _, arq) in s.pen:
            o, d, b, n = lugar(l, u); a = ab*(1-.75*fo)+(.10 if u > 2 else 0)*fo; di = uni(b*np.cos(a)+d*np.sin(a)); la = uni(np.cross(n, di)); v, m = pena(o-b*(.030 if abs(cam) < 2 else .040 if cam < 3.05 else .018), di, la, n, L, W*(1-.25*fo), arq*(.16*np.sin(h)*k+.10*plana+.05), cam); V_.append(v); Nn.append(m if cam > -.8 else -m)
        for i in range(11): a = (i-5)/5*cauda*(1-.7*fecha); di = uni(A3(np.sin(a), -np.cos(a), -.10+.12*np.sin(h-1)*k-.35*garra)); n = uni(np.cross(di, np.cross(A3(0, 0, 1), di))); la = uni(np.cross(n, di)); v, m = pena(A3(.25*np.sin(a)*.12, -.22, .010), di, la, n, .34-.02*abs(i-5)/5, .030, 0, -.12*abs(i-5)); V_.append(v); Nn.append(m)
        P = np.array(V_).reshape(-1, 3); s.asa.poe(P@R0.T+t0, uni(np.array(Nn).reshape(-1, 3)@R0.T))
        for o, l in zip(s.osso_asa, (-1, 1)):
            v = []; nn = []
            for i in range(26): u = i/25*2.95; c, d, b, n = lugar(l, u); r_ = .034-.009*u; [(v.append(c+(b*np.cos(q)*1.25+n*np.sin(q)*.75)*r_), nn.append(b*np.cos(q)+n*np.sin(q))) for q in np.linspace(0, 2*np.pi, 10, endpoint=False)]
            o.poe(np.array(v)@R0.T+t0, uni(np.array(nn)@R0.T))
