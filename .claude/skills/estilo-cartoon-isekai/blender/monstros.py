"""BESTIÁRIO DA FLORESTA ENCANTADA (originais). Cada monstro = massa esculpida + peças presas em ossos; recebe a luz da cena (M20) e só ~5% dele acende (M22).
m = Cogumudo(); m.pose(pos=(0,0,0), giro=0., osso=dict(cab=(rx, ry, rz, dx, dy, dz)))  ·  m.vive(f) = respiração e tiques próprios. Frente = -Y, z para cima. Precisa de scikit-image."""
from base import *
from besouro import traco_leve
from skimage.measure import marching_cubes
A = np.array; uni = lambda v: v/(np.linalg.norm(v, axis=-1, keepdims=True)+1e-9); hxl = lambda h: A(srgb(h)[:3]); ps = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
def ruido(P, e, s=0, n=9):
    g = np.random.default_rng(s); r = 0.
    for k in range(n): r = r+np.sin(P@(uni(g.normal(0, 1, 3))*g.uniform(.6, 1.5))*e+g.uniform(0, 6.28))
    return r/n**.5/1.2
def rot(x, y, z): return A(Euler((x, y, z)).to_matrix())
def curva(P, n=16): return A([tuple(q) for q in spline([V(p) for p in P], n)])
LUZES = []   # (soquete, valor): para piscar ou apagar o que acende
def mat(nome, pal, esc=3., estica=(1, 1, 1), relevo=.5, topo=None, corte=.60, brilho=0., rug=.35, aresta=None, glow=None, forca=3., transl=0., sulco=0., veia=None, escama=0., ferrugem=0.):
    """pele de monstro pintada: 3 a 4 tons em mancha, fresta escura, quina clara, musgo no topo. O desenho usa a posição de repouso, então não escorrega quando ele se mexe."""
    m = bpy.data.materials.get(nome)
    if m: return m
    s = No(nome); q0 = s.n('ShaderNodeAttribute', attribute_name='rep').outputs[1]; q = s.n('ShaderNodeVectorMath', {0: q0, 1: estica}, operation='MULTIPLY').outputs[0]; n = s.n('ShaderNodeTexNoise', {'Vector': q, 'Scale': esc, 'Detail': 6., 'Roughness': .6}).outputs[0]; k = len(pal); alt = n
    c = s.rampa(n, [(.32+.36*i/max(1, k-1), srgb(h)) for i, h in enumerate(pal)])
    if sulco: w = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: q0, 1: (1, 1, .16)}, operation='MULTIPLY').outputs[0], 'Scale': sulco, 'Detail': 4., 'Distortion': .6}).outputs[0]; w = s.conta('MULTIPLY', s.conta('ABSOLUTE', s.conta('SUBTRACT', w, .5)), 9.); w = s.n('ShaderNodeClamp', {0: w}).outputs[0]; alt = w; c = s.mistura(w, s.mistura(1., c, (.22, .17, .20, 1), 'MULTIPLY'), c)
    if escama: # placas: borda funda, miolo claro
        w = s.n('ShaderNodeTexVoronoi', {'Vector': s.n('ShaderNodeVectorMath', {0: q0, 1: (1, 1, .75)}, operation='MULTIPLY').outputs[0], 'Scale': escama, 'Randomness': .55}, feature='DISTANCE_TO_EDGE').outputs[0]; alt = s.rampa(w, [(.0, (0, 0, 0)), (.16, (1, 1, 1))]); c = s.mistura(s.rampa(w, [(.02, (0, 0, 0)), (.10, (1, 1, 1))]), s.mistura(1., c, (.25, .28, .30, 1), 'MULTIPLY'), c); c = s.mistura(s.conta('MULTIPLY', s.rampa(w, [(.22, (0, 0, 0)), (.40, (1, 1, 1))]), .45), c, s.mistura(1., c, (1.9, 1.8, 1.5, 1), 'MULTIPLY'))
    fe = None
    if ferrugem: fe = s.rampa(s.n('ShaderNodeTexNoise', {'Vector': q0, 'Scale': 5.5, 'Detail': 7., 'Roughness': .7}).outputs[0], [(ferrugem, (0, 0, 0)), (ferrugem+.07, (1, 1, 1))]); c = s.mistura(fe, c, s.rampa(s.n('ShaderNodeTexNoise', {'Vector': q0, 'Scale': 22., 'Detail': 3.}).outputs[0], [(.35, srgb('#2c120a')), (.52, srgb('#6a2e12')), (.68, srgb('#a8602a'))]))
    if veia: w = s.n('ShaderNodeTexNoise', {'Vector': q0, 'Scale': veia[1], 'Detail': 3., 'Distortion': 1.2}).outputs[0]; w = s.rampa(s.conta('ABSOLUTE', s.conta('SUBTRACT', w, .5)), [(.0, (1, 1, 1)), (.016, (.55, .55, .55)), (.032, (0, 0, 0))]); c = s.mistura(s.conta('MULTIPLY', w, .75), c, srgb(veia[0]))
    co = s.n('ShaderNodeAttribute', attribute_name='cor').outputs[0]; c = s.mistura(1., c, co, 'MULTIPLY'); ge = s.n('ShaderNodeNewGeometry'); po = ge.outputs['Pointiness']; c = s.mistura(s.rampa(po, [(.40, (1, 1, 1)), (.485, (0, 0, 0))]), c, s.mistura(1., c, (.30, .22, .34, 1), 'MULTIPLY'))
    if aresta: c = s.mistura(s.rampa(s.conta('ADD', po, s.conta('MULTIPLY', s.conta('SUBTRACT', n, .5), .06)), [(.520, (0, 0, 0)), (.56, (1, 1, 1))]), c, srgb(aresta))
    if topo: nz = s.n('ShaderNodeSeparateXYZ', {0: ge.outputs['Normal']}).outputs[2]; mm = s.rampa(s.conta('ADD', nz, s.conta('MULTIPLY', s.conta('SUBTRACT', n, .5), 1.1)), [(corte, (0, 0, 0)), (corte+.05, (1, 1, 1))]); n2 = s.n('ShaderNodeTexNoise', {'Vector': q0, 'Scale': 16., 'Detail': 3.}).outputs[0]; c = s.mistura(mm, c, s.rampa(n2, [(.36, srgb(topo[0])), (.60, srgb(topo[1]))]))
    b = s.n('ShaderNodeBump', {'Height': alt, 'Strength': relevo, 'Distance': .05}).outputs[0]; sh = s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': b}).outputs[0]
    if transl: sh = s.n('ShaderNodeMixShader', {0: transl, 1: sh, 2: s.n('ShaderNodeBsdfTranslucent', {0: c}).outputs[0]}).outputs[0]
    if brilho: sh = s.n('ShaderNodeMixShader', {0: brilho if fe is None else s.conta('MULTIPLY', brilho, s.conta('SUBTRACT', 1., fe)), 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': rug, 'Normal': b}).outputs[0]}).outputs[0]
    lz = s.n('ShaderNodeAttribute', attribute_name='luz').outputs[0]; f = s.n('ShaderNodeValue', label='brasa'); f.outputs[0].default_value = forca; LUZES.append((f.outputs[0], forca)); sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeEmission', {0: lz, 1: f.outputs[0]}).outputs[0]}).outputs[0]
    amb = s.n('ShaderNodeEmission', {0: c, 1: .10}).outputs[0]; return s.fim(s.n('ShaderNodeAddShader', {0: sh, 1: amb}).outputs[0])
def cristal(nome, c1, c2, forca=1.2):
    m = bpy.data.materials.get(nome)
    if m: return m
    s = No(nome); q = s.n('ShaderNodeAttribute', attribute_name='rep').outputs[1]; n = s.n('ShaderNodeTexNoise', {'Vector': q, 'Scale': 6., 'Detail': 3.}).outputs[0]; co = s.n('ShaderNodeAttribute', attribute_name='cor').outputs[0]; w = s.n('ShaderNodeLayerWeight', {0: .45}).outputs[1]; c = s.mistura(w, s.mistura(1., s.rampa(n, [(.35, srgb(c1)), (.65, srgb(c2))]), co, 'MULTIPLY'), LIN2(c2)); f = s.n('ShaderNodeValue', label='brasa'); f.outputs[0].default_value = forca; LUZES.append((f.outputs[0], forca))
    return s.fim(s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeEmission', {0: c, 1: f.outputs[0]}).outputs[0], 1: s.n('ShaderNodeMixShader', {0: .35, 1: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {'Roughness': .08}).outputs[0]}).outputs[0]}).outputs[0])
LIN2 = lambda h: tuple(min(1, x*1.5+.12) for x in srgb(h)[:3])+(1,)
def gosma(nome, c1, c2, dentro=.55):
    m = bpy.data.materials.get(nome)
    if m: return m
    s = No(nome); w = s.n('ShaderNodeLayerWeight', {0: .38}).outputs[1]; c = s.mistura(w, srgb(c1), srgb(c2)); lz = s.n('ShaderNodeAttribute', attribute_name='luz').outputs[0]; e = s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeEmission', {0: c, 1: .42}).outputs[0], 1: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]}).outputs[0]
    f = s.conta('ADD', s.conta('MULTIPLY', w, .75), 1-dentro); sh = s.n('ShaderNodeMixShader', {0: s.n('ShaderNodeClamp', {0: f}).outputs[0], 1: s.n('ShaderNodeBsdfTransparent', {0: LIN2(c2)}).outputs[0], 2: e}).outputs[0]
    return s.fim(s.n('ShaderNodeAddShader', {0: s.n('ShaderNodeMixShader', {0: .16, 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {'Roughness': .06}).outputs[0]}).outputs[0], 1: s.n('ShaderNodeEmission', {0: lz, 1: 1.6}).outputs[0]}).outputs[0])
def aceso(nome, cor, f=4.):
    m = bpy.data.materials.get(nome)
    if m: return m
    s = No(nome); v = s.n('ShaderNodeValue', label='brasa'); v.outputs[0].default_value = f; LUZES.append((v.outputs[0], f)); return s.fim(s.n('ShaderNodeEmission', {0: s.mistura(1., srgb(cor), s.n('ShaderNodeAttribute', attribute_name='cor').outputs[0], 'MULTIPLY'), 1: v.outputs[0]}).outputs[0])
def dist(P, p):
    """cápsula ou elipsoide: (osso, a, b, ra, rb, (ex, ey, ez))"""
    _, a, b, ra, rb, e = p; e = np.broadcast_to(A(e, float), 3).astype(np.float32); q = (P-A(a, np.float32))/e; ba = (A(b, float)-A(a, float))/e; t = np.clip((q@ba.astype(np.float32))/(ba@ba+1e-9), 0, 1); return (np.linalg.norm(q-t[..., None]*ba.astype(np.float32), axis=-1)-(ra+(rb-ra)*t))*e.min()**.6
C_ = lambda o, a, b, ra, rb=None, e=1.: (o, a, b, ra, ra if rb is None else rb, e); E_ = lambda o, c, r: (o, c, c, 1., 1., r) if np.ndim(r) else (o, c, c, r, r, 1.)
class Monstro:
    traco = .008; cor_luz = '#ffd070'; pot = 14.; foco = (0, -.5, .5)
    def __init__(s, n=1.):
        s.T = None; s.n = n; s.B = {'r': (None, A([0, 0, 0.]))}; s.M = {}; s.raiz = None; s.g = np.random.default_rng(4); s.massas = []; s.monta(); s._fecha()
    def osso(s, nome, piv, pai='r'): s.B[nome] = (pai, A(piv, float))
    def poe(s, mt, v, f, cor=(1, 1, 1), osso='r', luz=(0, 0, 0), liso=True, traco=True):
        """junta a peça no pacote do material; osso = nome ou matriz de pesos {nome: vetor}"""
        v = np.asarray(v, float); v = v if s.T is None else v*s.T[2]@s.T[0].T+s.T[1]; d = s.M.setdefault((mt.name, liso, traco), dict(m=mt, v=[], f=[], c=[], l=[], w=[], n=0)); k = d['n']; d['v'].append(v); d['f'] += [tuple(int(i)+k for i in q) for q in f]; d['c'].append(np.broadcast_to(A(cor, float), (len(v), 3))); d['l'].append(np.broadcast_to(A(luz, float), (len(v), 3))); d['w'].append((len(v), osso)); d['n'] += len(v)
    def massa(s, mt, prims, k=.05, vox=.02, tira=(), kt=.03, desl=None, cor=None, luz=None, traco=True, mist=.05):
        """prims somadas com fusão macia, 'tira' escava, desl(P) empurra a pele. cor(P, N, dt) pinta; dt = distância até a parte escavada"""
        vox = vox/s.n; r = [A(p[5])*max(p[3], p[4]) if np.ndim(p[5]) else np.ones(3)*max(p[3], p[4]) for p in prims]; lo = np.min([np.minimum(p[1], p[2])-q for p, q in zip(prims, r)], 0)-.08-vox*3; hi = np.max([np.maximum(p[1], p[2])+q for p, q in zip(prims, r)], 0)+.08+vox*3
        def cheio(P): x = 0; [x := x+np.exp(-np.clip(dist(P, p)/k, -40, 40)) for p in prims]; return -k*np.log(x+1e-30)
        cav = lambda P: np.min([dist(P, p) for p in tira], 0) if tira else np.full(P.shape[:-1], 9.)
        def F(P):
            d = cheio(P); d = d-desl(P) if desl else d
            if tira: c = -cav(P); d = kt*np.logaddexp(d/kt, c/kt)
            return d
        X = np.stack(np.meshgrid(*[np.arange(a, b, vox, dtype=np.float32) for a, b in zip(lo, hi)], indexing='ij'), -1); v, f, n, _ = marching_cubes(F(X).astype(np.float32), 0, spacing=(vox,)*3); v = v+lo; e = .004; n = uni(np.stack([F(v+d)-F(v-d) for d in np.eye(3)*e], -1)); os_ = sorted({p[0] for p in prims}); D = np.full((len(v), len(os_)), 9.)
        for p in prims: j = os_.index(p[0]); D[:, j] = np.minimum(D[:, j], dist(v, p))
        W = np.exp(-(D-D.min(1, keepdims=True))/mist); W[W < .02] = 0; W /= W.sum(1, keepdims=True); dt = cav(v); f = f if np.mean(np.einsum('ij,ij->i', np.cross(v[f[:, 1]]-v[f[:, 0]], v[f[:, 2]]-v[f[:, 0]]), n[f[:, 0]])) > 0 else f[:, ::-1]
        c = cor(v, n, dt) if cor else np.ones((len(v), 3)); l = luz(v, n, dt) if luz else np.zeros((len(v), 3)); s.poe(mt, v, f, c, dict(zip(os_, W.T)), l, True, traco); return F
    def tubo(s, mt, P, R, osso='r', lados=10, cor=(1, 1, 1), luz=(0, 0, 0), n=16, gomo=0., traco=True, liso=True, achata=1., frente=(0, -1, .01), ponta=True):
        """chifre, galho, dedo, dente, cipó. osso pode ser lista: os pesos correm ao longo do tubo"""
        c = curva(P, n) if len(P) > 2 else A([A(P[0])*(1-i/n)+A(P[1])*i/n for i in range(n+1)]); u = np.linspace(0, 1, n+1); r = np.interp(u, np.linspace(0, 1, len(R)), R); r = r*(1+gomo*np.sin(u*n*1.571*2)); v = []
        for i, p in enumerate(c): t = uni(c[min(i+1, n)]-c[max(i-1, 0)]); a = uni(np.cross(t, A(frente, float))); b = np.cross(a, t); q = np.arange(lados)/lados*2*np.pi; v += list(p+np.outer(np.cos(q)*r[i], a)+np.outer(np.sin(q)*r[i]*achata, b))
        f = [(i*lados+j, i*lados+(j+1) % lados, (i+1)*lados+(j+1) % lados, (i+1)*lados+j) for i in range(n) for j in range(lados)]; k = len(v); v += [c[0], c[-1]]; f += [(k, (j+1) % lados, j) for j in range(lados)]+[(k+1, n*lados+j, n*lados+(j+1) % lados) for j in range(lados)]; U = np.r_[np.repeat(u, lados), 0, 1]
        if isinstance(osso, (list, tuple)): x = U*(len(osso)-1); osso = {o: np.clip(1-np.abs(x-i), 0, 1) for i, o in enumerate(osso)}
        c_ = np.stack([np.interp(U, np.linspace(0, 1, len(cor)), A(cor)[:, i]) for i in range(3)], 1) if np.ndim(cor) == 2 else cor; s.poe(mt, v, f, c_, osso, luz, liso, traco); return c
    def bola(s, mt, c, r, osso='r', cor=(1, 1, 1), luz=(0, 0, 0), m=16, eixo=None, corta=None, traco=True):
        """esfera, elipsoide ou calota; cor e luz podem ser função (ângulo até o eixo, direção)"""
        a, b = np.meshgrid(np.linspace(0, corta or np.pi, m), np.arange(m*2)/m*np.pi, indexing='ij'); d = np.stack([np.sin(a)*np.cos(b), np.sin(a)*np.sin(b), np.cos(a)], -1).reshape(-1, 3); a = a.ravel(); n = m*2
        if eixo is not None: z = uni(A(eixo, float)); x = uni(np.cross([0, 0, 1.], z)) if abs(z[2]) < .99 else A([1., 0, 0]); w = d@np.stack([x, np.cross(z, x), z])
        else: w = d
        g = lambda q: q(a, d) if callable(q) else q; s.poe(mt, A(c)+w*r, [(i*n+j, (i+1)*n+j, (i+1)*n+(j+1) % n, i*n+(j+1) % n) for i in range(m-1) for j in range(n)], g(cor), osso, g(luz), True, traco)
    def olho(s, c, r, eixo, osso, iris='#ffc030', pup='fenda', branco=None, forca=1., deitada=False, tam=.42):
        """olho grande: íris que acende, pupila em fenda, ponto de luz"""
        I, B = hxl(iris), hxl(branco) if branco else hxl(iris)*.55
        def pinta(a, d):
            x, y = (d[:, 1], d[:, 0]) if deitada else (d[:, 0], d[:, 1]); q = np.hypot(x/.16, y/.62) if pup == 'fenda' else np.hypot(x, y)/tam; ir = a < .92; o = np.where(ir[:, None], I*(.55+.9*ps(a, .2, .85))[:, None], B); o = np.where(((a > .86) & (a < .98))[:, None], I*.18, o); return np.where((q < 1)[:, None] & (a < 1.5)[:, None], .003, o)
        m = mat('m_olho', ('#ffffff',), relevo=0., brilho=.12, rug=.1, forca=2.2); s.bola(m, c, r, osso, pinta, lambda a, d: pinta(a, d)*.55*forca, 34, eixo, traco=False); e = uni(A(eixo, float)); L = aceso('m_ponto', '#ffffff', 2.); s.bola(L, A(c)+e*r*.90+A([-.26*r, 0, .36*r]), r*.17, osso, m=8, traco=False)
    def folha(s, mt, base, dir_, comp, larg, osso='r', cai=.4, vinco=.25, cor=(1, 1, 1), luz=(0, 0, 0), dente=0., cima=(0, 0, 1), n=12, traco=False):
        """folha, pétala ou pena com nervura funda e ponta que cai"""
        d = uni(A(dir_, float)); x = uni(np.cross(d, A(cima, float))); z = np.cross(x, d); v, c = [], []; co = np.broadcast_to(A(cor, float), 3)
        for i in range(n+1):
            u = i/n; w = larg*(np.sin(np.pi*u**.72)**.85 if 0 < i < n else .03)*(1+dente*(1 if i % 2 else -1)*.5); p = A(base)+d*comp*u+z*comp*(-cai*u*u+.10*np.sin(u*3.1))
            for j in (-1, -.5, 0, .5, 1): v.append(p+x*w*j+z*abs(j)*w*vinco); c.append(co*(.62 if j == 0 else 1.)*(.72+.4*u))
        s.poe(mt, v, [(i*5+j, i*5+j+1, i*5+j+6, i*5+j+5) for i in range(n) for j in range(4)], c, osso, luz, True, traco)
    def rocha(s, mt, c, r, seed=0, osso='r', cor=(1, 1, 1), n=34, m=40, gira=(0, 0, 0)):
        """pedra lascada: esfera cortada por planos. devolve função direção -> ponto na superfície (para runas)"""
        g = np.random.default_rng(seed); N = uni(g.normal(0, 1, (n, 3))); D = g.uniform(.74, 1., n); Rm = rot(*gira); r = np.broadcast_to(A(r, float), 3)
        def sup(d): d = uni(A(d, float)); q = np.maximum(d@N.T, 1e-3); x = q/D; t = 1/(np.log(np.exp(x*26).sum(-1))/26); return (A(c)+(d*t[..., None]*r)@Rm.T)
        a, b = np.meshgrid(np.linspace(0, np.pi, m), np.arange(m*2)/m*np.pi, indexing='ij'); d = np.stack([np.sin(a)*np.cos(b), np.sin(a)*np.sin(b), np.cos(a)], -1).reshape(-1, 3); k = m*2; v = sup(d); v = v+uni(v-A(c))*(ruido(v, 14, seed)*.006*r.mean()*3)[:, None]; s.poe(mt, v, [(i*k+j, (i+1)*k+j, (i+1)*k+(j+1) % k, i*k+(j+1) % k) for i in range(m-1) for j in range(k)], cor, osso, liso=True); return sup
    def pedra_cristal(s, mt, base, dir_, comp, r, osso='r', lados=6, cor=(1, 1, 1)):
        d = uni(A(dir_, float)); x = uni(np.cross(d, [.3, .2, 1.])); y = np.cross(d, x); q = np.arange(lados)/lados*2*np.pi+s.g.uniform(0, 1); e = np.cos(q)[:, None]*x+np.sin(q)[:, None]*y; b = A(base); v = np.r_[b+e*r*.80, b+d*comp*.70+e*r*s.g.uniform(.85, 1.1, (lados, 1)), [b+d*comp]]; f = [(j, (j+1) % lados, lados+(j+1) % lados, lados+j) for j in range(lados)]+[(lados+j, lados+(j+1) % lados, 2*lados) for j in range(lados)]; v2, f2 = [], []
        for t in f: k = len(v2); v2 += [v[i] for i in t]; f2.append(tuple(range(k, k+len(t))))
        s.poe(mt, v2, f2, cor, osso, liso=False, traco=False)
    def toca(s, F, c, d, ate=2.):
        """ponto em que o raio que sai do meio do corpo fura a pele"""
        c, d = A(c, float), uni(A(d, float)); t = np.linspace(0, ate, 400); q = F((c+d*t[:, None]).astype(np.float32)); i = np.flatnonzero(q > 0); return c+d*t[i[0] if len(i) else -1]
    def dente(s, p, d, h, r, osso, mt=None, curva_=0., cor=(1, 1, 1), chato=False):
        p, d = A(p, float), uni(A(d, float)); s.tubo(mt or DENTE(), [p-d*h*.15, p+d*h*.55+A([0, -curva_*h, 0]), p+d*h], [r, r*.92, r*.62] if chato else [r, r*.62, r*.04], osso, 7, n=6, traco=False, cor=[tuple(A(cor)*.45), cor, cor])
    def mao(s, mt, o, p, d, nrm, comp, r, abre=.5, curva_=.5, garra=.0, cor=(1, 1, 1), n=4, unha=None, polegar=1):
        """mão ossuda; cada dedo tem osso próprio (o+'d0'...). d = para onde aponta, nrm = costas da mão"""
        p, d, u = A(p, float), uni(A(d, float)), uni(A(nrm, float)); x = uni(np.cross(d, u)); u = np.cross(x, d); L = comp; un = unha or mat('mm_unha', ('#100a0a', '#2a1e1a'), 8., brilho=.06)
        for k in range(n+(polegar != 0)):
            po = k == n; a = (k-(n-1)/2)/max(1, n-1)*2; e = uni(d+x*a*abre*.8) if not po else uni(d*.45+x*polegar*1.1-u*.25); b = p+d*L*.30+x*a*L*.15 if not po else p+x*polegar*L*.12+d*L*.06; l = L*(.72, .86, .82, .62, .6)[k % 5] if not po else L*.52; nm = f'{o}d{k}'; s.osso(nm, b, o)
            P = [b-e*L*.10, b+e*l*.34+u*l*.16*curva_, b+e*l*.70-u*l*.10*curva_, b+e*l*(1-.14*curva_)-u*l*.55*curva_]; s.tubo(mt, P, [r*1.05, r*.80, r*1.02, r*.70, r*.88, r*.62, r*.40], nm, 9, n=18, cor=cor)
            if garra: t = uni(P[3]-P[2]); s.tubo(un, [P[3]-t*r*.8, P[3]+t*garra*.5-u*garra*.05, P[3]+t*garra*.95-u*garra*.30], [r*.52, r*.36, .001], nm, 7, n=8)
        s.tubo(mt, [p-d*L*.10, p+d*L*.12, p+d*L*.36], [r*1.5, r*2.5, r*2.2], o, 12, n=8, achata=.62, frente=tuple(u), cor=cor)
    def cogumelo(s, base, dir_, h, r, chapeu, osso='r', pinta='#ffe9b0', luz=0.):
        d = uni(A(dir_, float)); t = A(base)+d*h; x = uni(np.cross(d, [.2, .3, 1.])); y = np.cross(d, x); mp = mat('m_pe', ('#c9b79a', '#efe2c4', '#fff6e0'), 6.); s.tubo(mp, [base, A(base)+d*h*.5+x*h*.08, t], [r*.26, r*.20, r*.24], osso, 8, n=8, traco=False); mc = mat('m_chap'+chapeu, (chapeu, chapeu), 8., brilho=.10, forca=1.6); H = hxl(chapeu); v, c, l = [], [], []; P = [(0, .62), (.35, .57), (.68, .40), (.92, .14), (1., -.06), (.90, -.10), (.45, .02), (.18, .06)]
        for i, (a, b) in enumerate(P): [(v.append(t+(x*np.cos(q)+y*np.sin(q))*r*a+d*r*b), c.append((1, 1, 1) if i < 5 else (.55, .5, .5)), l.append(H*luz)) for q in np.arange(16)/8*np.pi]
        s.poe(mc, v, [(i*16+j, (i+1)*16+j, (i+1)*16+(j+1) % 16, i*16+(j+1) % 16) for i in range(7) for j in range(16)], c, osso, l, traco=False); mb = mat('m_pinta'+pinta, (pinta,), forca=1.2)
        for k in range(6): q = k*2.4; a = (.0, .42, .60, .52, .74, .70)[k]; s.bola(mb, t+(x*np.cos(q)+y*np.sin(q))*r*a+d*r*(.62-.62*a**2.2), r*(.13-.012*k), osso, luz=hxl(pinta)*(.25+luz), m=7, traco=False)
    def _fecha(s):
        s.raiz = bpy.data.objects.new(type(s).__name__, None); bpy.context.scene.collection.objects.link(s.raiz); tl = bpy.data.materials.get('traco_leve') or traco_leve(); s.obj = []; s.ordem = list(s.B)
        for (nm, ls, tr), d in s.M.items():
            v = np.concatenate(d['v']); W = np.zeros((len(v), len(s.ordem)), np.float32); k = 0
            for n, o in d['w']:
                for nome, w in (o.items() if isinstance(o, dict) else [(o, 1.)]): W[k:k+n, s.ordem.index(nome)] = w
                k += n
            o = malha(type(s).__name__+'_'+nm, v, d['f'], d['m'], liso=ls, cor=np.c_[np.concatenate(d['c']), np.ones(len(v))], pai=s.raiz); a = o.data.attributes.new('rep', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', v.astype(np.float32).ravel()); a = o.data.attributes.new('luz', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.concatenate(d['l']), np.ones(len(v))].astype(np.float32).ravel()); tr and tracar(o, tl, s.traco); s.obj.append((o, v, W))
        l = bpy.data.lights.new('brilho', 'POINT'); l.color = srgb(s.cor_luz)[:3]; l.energy = s.pot; l.shadow_soft_size = .15; s.lz = bpy.data.objects.new('brilho', l); bpy.context.scene.collection.objects.link(s.lz); s.lz.parent = s.raiz; s.lz.location = s.foco; s.M = None; s.pose()
    def pose(s, pos=(0, 0, 0), giro=0., osso={}, esc=1.):
        T = {}
        for n in s.ordem:
            pai, piv = s.B[n]; q = tuple(osso.get(n, ()))+(0.,)*7; R = rot(*q[:3])*(1+q[6]); t = piv+A(q[3:6])-R@piv; T[n] = (R, t) if pai is None else (T[pai][0]@R, T[pai][0]@t+T[pai][1])
        for o, v, W in s.obj:
            P = np.zeros_like(v)
            for i, n in enumerate(s.ordem):
                w = W[:, i]
                if w.any(): R, t = T[n]; P += (v@R.T+t)*w[:, None]
            o.data.vertices.foreach_set('co', P.astype(np.float32).ravel()); o.data.update()
        s.raiz.location = pos; s.raiz.rotation_euler = (0, 0, giro); s.raiz.scale = (esc,)*3; return s
    def vive(s, f, **k): return s.pose(osso=s.anima(f), **k)
    def anima(s, f): return {}
DENTE = lambda: mat('m_dente', ('#b9a27c', '#ecdcb8', '#fff6e0'), 9., brilho=.12)
sen = lambda f, T, a=0.: math.sin(f/T*2*math.pi+a)
# ================= 1. COGUMUDO =================
class Cogumudo(Monstro):
    """cogumelo gordo e teimoso; solta esporos quando se assusta"""
    nome, nivel, poder = 'COGUMUDO', 2, 'Esporo do sono'; cor_luz = '#ffb84a'; pot = 6.; foco = (0, -.9, .5); alt = 1.45
    def monta(s):
        s.osso('corpo', (0, 0, .15)); s.osso('cab', (0, 0, .62), 'corpo'); s.osso('be', (-.36, -.05, .52), 'corpo'); s.osso('bd', (.36, -.05, .52), 'corpo'); s.osso('pe', (-.17, -.05, .1)); s.osso('pd', (.17, -.05, .1)); mb = mat('cg_corpo', ('#b99a72', '#dcc49a', '#f1e2bd', '#fff2d4'), 3.2, (1, 1, .5), .5, aresta='#fff8e6')
        boca = [E_('corpo', (0, -.40, .335), (.21, .20, .085))]; s.massa(mb, [E_('corpo', (0, 0, .36), (.40, .35, .33)), E_('corpo', (0, 0, .62), (.27, .25, .22)), C_('be', (-.34, -.04, .50), (-.50, -.12, .33), .085, .075), E_('be', (-.53, -.15, .28), (.105, .10, .10)), C_('bd', (.34, -.04, .50), (.50, -.12, .33), .085, .075), E_('bd', (.53, -.15, .28), (.105, .10, .10)), E_('pe', (-.19, -.07, .07), (.16, .21, .09)), E_('pd', (.19, -.07, .07), (.16, .21, .09))], .05, .016, boca, .02, lambda P: .010*ruido(P*A([1, 1, .3]), 26, 2), lambda P, N, d: np.where((d < .012)[:, None], hxl('#4a1226')*.8, np.ones(3)*(.80+.25*ps(P[:, 2], .0, .5))[:, None]))
        s.bola(mat('cg_ling', ('#c4405a', '#e8707a'), 5., brilho=.2), (0, -.30, .285), (.13, .13, .05), 'corpo', traco=False)
        for i, x in enumerate((-.15, -.09, -.03, .03, .09, .15)): y = -.355+.30*x*x*4; s.tubo(DENTE(), [(x, y, .425-.8*x*x), (x, y-.012, .385-.8*x*x)], [.026, .017], 'corpo', 8, n=4, traco=False); i in (1, 4) and s.tubo(DENTE(), [(x*1.1, y+.01, .255), (x*1.1, y-.01, .315)], [.026, .008], 'corpo', 8, n=4, traco=False)
        for l in (-1, 1): s.olho((l*.135, -.232, .575), .083, (l*.18, -1, -.02), 'cab', '#ffb02a', 'bola', '#fff4d8', .35); s.tubo(mat('cg_sob', ('#8a2430', '#b03038'), 6.), [(l*.035, -.325, .640), (l*.13, -.335, .678), (l*.225, -.270, .672)], [.016, .030, .010], 'cab', 8, n=8, traco=False)
        mc = mat('cg_chap', ('#8c1a2c', '#b92836', '#dc4238', '#f0623e'), 2.6, relevo=.35, brilho=.10, aresta='#ff9a6a', forca=1.2); n = 72; v, f, c = [], [], []; P = [(0, .50), (.12, .495), (.26, .46), (.40, .39), (.53, .28), (.62, .15), (.665, .02), (.66, -.07), (.61, -.105), (.54, -.075)]; P = curva([(a, 0, b) for a, b in P], 40)[:, [0, 2]]
        for i, (a, b) in enumerate(P): q = np.arange(n)/n*2*np.pi; w = 1+.035*np.sin(q*3+1)*(a/.66)+.02*np.sin(q*7); v += list(np.stack([a*w*np.sin(q), -a*w*np.cos(q)*.96, .70+b+.045*np.sin(q*2+.5)*(a/.66)**2-.05*(a/.66)**3*np.cos(q)], 1))
        s.poe(mc, v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(40) for j in range(n)][n:] + [(j, n+j, n+(j+1) % n) for j in range(0)], osso='cab'); ml = mat('cg_lam', ('#d8b58a', '#f4dcae'), 4., transl=.3); v, c = [], []
        for i in range(8): u = i/7; q = np.arange(240)/240*2*np.pi; v += list(np.stack([(.20+.38*u)*np.sin(q), -(.20+.38*u)*np.cos(q)*.96, .655+.03*u-.022*np.abs(np.sin(q*30))*np.sin(np.pi*min(1, u+.15)**.7)], 1)); c += [np.ones(3)*(.45+.6*a) for a in np.abs(np.sin(q*30))]
        s.poe(ml, v, [(i*240+j, (i+1)*240+j, (i+1)*240+(j+1) % 240, i*240+(j+1) % 240) for i in range(7) for j in range(240)], c, 'cab', traco=False); mp = mat('cg_pint', ('#ffe2a0', '#fff6d8'), 5., forca=1.); V_ = lambda a, q: (.665*np.sin(a)*np.sin(q), -.64*np.sin(a)*np.cos(q), .70+.50*np.cos(a)**.9)
        for a, q, r in ((.25, .6, .085), (.72, -.45, .115), (.80, .65, .095), (1.10, .05, .075), (1.15, -1.1, .09), (1.05, 1.35, .10), (.85, 2.3, .11), (.9, -2.1, .12), (1.2, 3.1, .08), (1.22, .95, .05), (1.25, -.55, .05), (.45, 3.1, .07), (.50, -1.5, .06)): p = A(V_(a, q)); d = uni((p-A([0, 0, .62]))*A([1, 1, 1.4])); s.bola(mp, p-d*r*.12, (r, r, r*.38), 'cab', luz=hxl('#ffc860')*.35, eixo=None, m=12, traco=False) if False else s._pinta(mp, p, d, r, 'cab')
        for x, y, h, r in ((-.42, .10, .16, .11), (-.33, .22, .10, .075)): s.cogumelo((x, y, .98-.25*abs(x)), (x*.7, y*.5, 1), h, r, '#d83a3a', 'cab')
    def _pinta(s, m, p, d, r, o):
        x = uni(np.cross(d, [.1, .9, .3])); y = np.cross(d, x); v = [p+d*r*.24]; [v.append(p+(x*np.cos(q)+y*np.sin(q))*r*a*(1+.08*np.sin(q*3+r*90))+d*r*b) for a, b in ((.45, .21), (.80, .11), (1., -.10)) for q in np.arange(18)/9*np.pi]; s.poe(m, v, [(0, 1+j, 1+(j+1) % 18) for j in range(18)]+[(1+i*18+j, 1+(i+1)*18+j, 1+(i+1)*18+(j+1) % 18, 1+i*18+(j+1) % 18) for i in range(2) for j in range(18)], osso=o, luz=hxl('#ffb84a')*.30, traco=False)
    def anima(s, f): b = sen(f, 40); return dict(corpo=(0, .04*sen(f, 80), 0, 0, 0, .008*b, .012*b), cab=(.05*sen(f, 40, .8), .07*sen(f, 80, .6), 0, 0, 0, .014*sen(f, 40, .5)), be=(0, .25+.18*sen(f, 40), 0), bd=(0, -.25-.18*sen(f, 40, .4), 0))
# ================= 2. CARVALHÃO =================
class Carvalhao(Monstro):
    """árvore velha que levanta; a luz âmbar mora dentro do tronco"""
    nome, nivel, poder = 'CARVALHÃO', 24, 'Raiz que agarra'; cor_luz = '#ff9a30'; pot = 60.; foco = (0, -1.3, 1.9); traco = .013; alt = 3.9
    def monta(s):
        s.osso('tr', (0, 0, .8)); s.osso('be', (-.55, 0, 2.35), 'tr'); s.osso('ae', (-1.15, -.10, 1.75), 'be'); s.osso('bd', (.55, 0, 2.35), 'tr'); s.osso('ad', (1.15, -.10, 1.75), 'bd'); s.osso('pe', (-.3, 0, .8)); s.osso('pd', (.3, 0, .8)); m = mat('cv_casca', ('#2c1a1c', '#4a2c26', '#6d4430', '#8e6040'), 2.4, (1, 1, .28), .9, ('#33591f', '#7aa83a'), .74, aresta='#b98a5a', sulco=7.)
        ang = lambda P: np.arctan2(P[..., 0], -P[..., 1]); casca = lambda P: .040*(np.abs(np.sin(ang(P)*6.5+ruido(P*A([1, 1, .5]), 3., 3)*1.6+P[..., 2]*.9))-.55)+.020*ruido(P*A([1, 1, .3]), 12, 5)
        R = []
        for l, o in ((-1, 'pe'), (1, 'pd')): R += [C_(o, (l*.20, 0, .95), (l*.38, -.02, .55), .30, .22), C_(o, (l*.38, -.02, .55), (l*.46, -.08, .16), .22, .17)]+[C_(o, (l*.44, -.06, .20), (l*.46+math.sin(a)*q, -.08-math.cos(a)*q, .035), .12, .035) for a, q in ((-.7, .46), (0, .55), (.8, .5), (l*2.0, .45), (3.0, .38))]
        for l, a, b in ((-1, 'be', 'ae'), (1, 'bd', 'ad')): R += [C_(a, (l*.45, 0, 2.30), (l*1.12, -.08, 1.80), .19, .14), C_(b, (l*1.12, -.08, 1.80), (l*1.22, -.38, 1.05), .15, .185), E_(b, (l*1.22, -.42, .95), (.21, .19, .20))]
        face = [E_('tr', (-.20, -.50, 2.16), (.135, .26, .085)), E_('tr', (.20, -.50, 2.16), (.135, .26, .085)), E_('tr', (0, -.52, 1.70), (.30, .26, .105)), E_('tr', (-.20, -.52, 1.77), (.10, .24, .07)), E_('tr', (.20, -.52, 1.77), (.10, .24, .07))]
        L = hxl('#ff8a1e'); s.massa(m, [C_('tr', (0, 0, .95), (0, .02, 1.7), .46, .47), C_('tr', (0, .02, 1.7), (0, .05, 2.55), .47, .36), E_('tr', (0, -.36, 2.31), (.36, .15, .075)), E_('tr', (0, -.44, 1.98), (.075, .15, .13)), E_('tr', (0, -.40, 1.52), (.24, .13, .09))]+R, .07, .030, face, .03, casca, lambda P, N, d: np.where((d < .03)[:, None], .22, (.78+.3*ps(P[:, 2], .2, 2.6))[:, None]*np.ones(3)), lambda P, N, d: L*(.95*ps(-d, -.012, .05)*(P[:, 1] > -.44)*(P[:, 1] < 0))[:, None])
        br = aceso('cv_fogo', '#ff9a28', 3.2); s.bola(br, (0, -.12, 1.95), (.30, .16, .42), 'tr', lambda a, d: np.where((ruido(d, 5, 2) > 0)[:, None], A([1, .8, .45]), A([1, .45, .2])), m=20, traco=False)
        for l in (-1, 1): s.bola(aceso('cv_pup', '#fff2a8', 6.), (l*.19, -.315, 2.155), (.055, .03, .055), 'tr', m=10, traco=False)
        mo = mat('cv_dente', ('#6d4430', '#a5784e', '#d0a878'), 5., (1, 1, .3)); [s.tubo(mo, [(x, -.40+x*x*.5, 1.80+.7*abs(x)*.2), (x*1.02, -.455+x*x*.5, 1.80-h)], [.040, .004], 'tr', 6, n=4, traco=False) for x, h in ((-.24, .10), (-.14, .13), (-.04, .10), (.07, .13), (.17, .11), (.25, .09))]; [s.tubo(mo, [(x, -.40+x*x*.5, 1.59+abs(x)*.25), (x*1.02, -.455+x*x*.5, 1.59+h+abs(x)*.25)], [.042, .004], 'tr', 6, n=4, traco=False) for x, h in ((-.19, .10), (-.08, .09), (.03, .12), (.13, .09), (.22, .08))]
        for l, b in ((-1, 'ae'), (1, 'ad')): # mão de galho
            for a, c, k in ((-.8, .50, 0), (-.25, .62, 1), (.30, .60, 2), (.85, .46, 3), (2.4, .36, 4)): d = A([math.sin(a)*.75, -.28-.25*math.cos(a), -math.cos(a)*.55 if k < 4 else -.35]); p = A([l*1.22, -.46, .93])+d*.17; s.tubo(m, [p, p+d*c*.45+A([0, -.09, .05]), p+d*c*.95+A([0, -.02, -.06])], [.070, .052, .008], b, 9, n=12)
        fo = mat('cv_folha', ('#2f6a22', '#5a9a2c', '#a8cf46'), 1.5, relevo=.1, transl=.35); g = s.g
        for P, r, pts in (([(-.12, .05, 2.75), (-.30, .08, 3.2), (-.72, .02, 3.55)], .13, 1), ([(.10, .06, 2.75), (.22, .05, 3.25), (.10, .10, 3.75)], .14, 1), ([(.22, .05, 2.7), (.55, .12, 3.05), (.95, .02, 3.32)], .11, 1), ([(-.02, .15, 2.7), (-.12, .35, 3.2), (-.25, .45, 3.65)], .10, 1), ([(-.62, .02, 2.32), (-.92, .15, 2.62), (-1.15, .12, 2.95)], .07, 1), ([(.68, .02, 2.28), (.95, .16, 2.50), (1.22, .10, 2.72)], .06, 1)):
            o = 'be' if P[0][0] < -.5 else 'bd' if P[0][0] > .5 else 'tr'; c = s.tubo(m, P, [r, r*.7, r*.22], o, 10, n=14)
            for q in range(3): i = 6+q*3; d = uni(A([g.uniform(-1, 1), g.uniform(-.8, .4), .7])); s.tubo(m, [c[i], c[i]+d*.16+A([0, 0, .03]), c[i]+d*.34], [r*.38, r*.22, .006], o, 6, n=6, traco=False); [s.folha(fo, c[i]+d*g.uniform(.12, .36), uni(d+g.normal(0, .8, 3)), g.uniform(.13, .22), .055, o, .5, cor=np.ones(3)*g.uniform(.7, 1.2)) for _ in range(26)]
            [s.folha(fo, c[-1]+g.normal(0, .10, 3), uni(g.normal(0, 1, 3)+A([0, -.3, .4])), g.uniform(.14, .24), .06, o, .5, cor=np.ones(3)*g.uniform(.7, 1.25)) for _ in range(55)]
        for x, z, r in ((-.44, 1.42, .15), (-.40, 1.22, .11), (.45, 1.05, .13), (.47, 2.45, .09)): s.cogumelo((x*.95, -.16, z), (np.sign(x)*.55, -.75, .55), .07, r, '#e08a3a', 'tr', luz=.25)
        for k in range(16): x = g.uniform(-1.05, 1.05); z = 2.28-.38*max(0, abs(x)-.45); s.tubo(mat('cv_barba', ('#5d7f3a', '#8fb058'), 5.), [(x, -.10-.15*(abs(x) < .4), z), (x+.02, -.14-.15*(abs(x) < .4), z-.14), (x-.01, -.12-.15*(abs(x) < .4), z-g.uniform(.2, .42))], [.018, .024, .003], 'tr' if abs(x) < .5 else 'be' if x < 0 else 'bd', 5, n=6, traco=False) if abs(x) > .5 else None
    def anima(s, f): return dict(tr=(.02*sen(f, 90), .035*sen(f, 120), .03*sen(f, 90, 1)), be=(0, .08*sen(f, 90, .5), 0), bd=(0, -.08*sen(f, 90, .9), 0), ae=(.10*sen(f, 90, 1.2), 0, 0), ad=(.10*sen(f, 90, 1.7), 0, 0))
# ================= 3. GELUX =================
class Gelux(Monstro):
    """gosma que engoliu aventureiros; dá para ver o que sobrou lá dentro"""
    nome, nivel, poder = 'GELUX', 1, 'Engolir e dividir'; cor_luz = '#4affc8'; pot = 7.; foco = (0, -.8, .35); alt = 1.25
    def monta(s):
        s.osso('c', (0, 0, .0)); s.osso('t', (0, 0, .45), 'c'); G = gosma('gx_pele', '#1fae9a', '#8dffd8'); L = hxl('#6affd0')
        s.massa(G, [E_('c', (0, 0, .20), (.62, .55, .24)), E_('t', (0, 0, .48), (.47, .43, .42)), C_('t', (.02, .02, .80), (.10, .04, 1.02), .13, .035)]+[E_('c', (math.sin(a)*r, -math.cos(a)*r*.9, .05), (q, q, .07)) for a, r, q in ((.3, .62, .16), (1.4, .66, .13), (2.4, .62, .17), (3.6, .6, .15), (4.7, .68, .14), (5.6, .60, .19), (.95, .74, .08))], .07, .018, desl=lambda P: .012*ruido(P, 7, 8), luz=lambda P, N, d: L*(.10*ps(P[:, 2], .5, 0))[:, None])
        s.massa(mat('gx_osso', ('#a8a07a', '#e6dfb8', '#fffbe0'), 6.), [E_('t', (.17, .02, .46), (.13, .14, .12)), E_('t', (.165, -.06, .38), (.085, .08, .06))], .03, .010, [E_('t', (.12, -.13, .46), .038), E_('t', (.215, -.13, .46), .038), E_('t', (.165, -.155, .405), (.016, .04, .025))], .008, None, lambda P, N, d: np.where((d < .008)[:, None], .12, 1.)*np.ones(3)); [s.tubo(mat('gx_osso', ()), [(.165+x, -.125, .355), (.165+x, -.125, .325)], [.011, .009], 't', 6, n=2, traco=False) for x in (-.045, -.015, .015, .045)]
        fe = mat('gx_ferro', ('#7088a0', '#b8ccdc', '#eef6ff'), 5., brilho=.4, rug=.2); ou = mat('gx_ouro', ('#b87818', '#f0b830', '#ffe890'), 6., brilho=.35, rug=.2); s.tubo(fe, [(-.24, .05, .12), (-.05, .08, .74)], [.034, .030, .004], 'c', 4, n=8, achata=.25, liso=False); s.tubo(ou, [(-.34, .035, .185), (-.18, .06, .135)], [.022, .022], 'c', 8, n=4); s.tubo(mat('gx_cabo', ('#5a2c20', '#7a3c28'), 8.), [(-.26, .045, .15), (-.295, .04, .03)], [.020, .018], 'c', 8, n=4); s.bola(ou, (-.30, .038, .02), .028, 'c', m=8)
        for x, y, z in ((.02, -.18, .16), (.30, -.10, .17), (-.05, .1, .10), (.12, .15, .22), (.33, .12, .30)): a = s.g.uniform(-1, 1); s.tubo(ou, [(x, y, z), (x+.012*a, y-.012, z+.006)], [.042, .042], 'c', 16, n=2, traco=False)
        [s.bola(gosma('gx_bolha', '#9affe0', '#eafff8', .9), (x, y, z), r, 't', m=10, traco=False) for x, y, z, r in ((-.25, -.18, .62, .035), (-.12, .0, .78, .05), (.26, -.05, .70, .03), (.05, -.12, .30, .028), (-.33, .02, .42, .045), (.05, .02, .60, .03))]
        ol = mat('gx_olho', ('#0c2430',), relevo=0., brilho=.25, rug=.08); pt = aceso('m_ponto', '#ffffff', 2.)
        for l in (-1, 1): s.bola(ol, (l*.155, -.425, .515), (.052, .03, .078), 't', m=14, traco=False); s.bola(pt, (l*.155-.016, -.453, .545), .017, 't', m=8, traco=False); s.bola(mat('gx_boch', ('#ff9aa8',), forca=.6), (l*.265, -.372, .405), (.048, .018, .026), 't', luz=hxl('#ff8a9a')*.4, m=8, traco=False)
        s.tubo(ol, [(-.075, -.436, .425), (-.04, -.447, .395), (.04, -.447, .395), (.075, -.436, .425)], [.007, .013, .013, .007], 't', 8, n=12, traco=False); s.tubo(DENTE(), [(.034, -.450, .398), (.036, -.452, .362)], [.014, .003], 't', 6, n=3, traco=False)
        for x, y, r in ((-.78, -.32, .10), (.82, -.12, .07), (.62, -.52, .05)): s.massa(G, [E_('r', (x, y, r*.55), (r, r, r*.8))], .02, .012)
    def anima(s, f): b = sen(f, 36); return dict(c=(0, 0, 0, 0, 0, 0, .03*b), t=(.05*sen(f, 36, 1), .08*sen(f, 72), 0, 0, 0, -.035*b))
# ================= 4. ARACNYX =================
class Aracnyx(Monstro):
    """aranha com cristais crescendo nas costas"""
    nome, nivel, poder = 'ARACNYX', 12, 'Teia de cristal'; cor_luz = '#d060ff'; pot = 22.; foco = (0, .4, 1.9); alt = 1.75
    def monta(s):
        s.osso('c', (0, 0, .62)); s.osso('ab', (0, .30, .70), 'c'); s.osso('q', (0, -.52, .55), 'c'); m = mat('ar_pele', ('#1a1230', '#2c1f4a', '#453068', '#6a4a8c'), 3., relevo=.6, brilho=.14, aresta='#a080d0', forca=2.4); mp = mat('ar_pata', ('#1a1230', '#33244f', '#5a3f7c'), 5., relevo=.5, brilho=.16, aresta='#b898e0', forca=2.4); g = s.g; ro = hxl('#d868ff')
        def pinta(P, N, d): v = np.abs(np.sin(P[:, 1]*8-np.abs(P[:, 0])*5)); q = (v > .955)*(P[:, 1] > .35)*(P[:, 2] > .62); return ro*(q*.9)[:, None]
        s.massa(m, [E_('ab', (0, .80, .92), (.56, .66, .50)), E_('ab', (0, 1.32, .82), (.16, .24, .15)), E_('c', (0, -.12, .64), (.36, .44, .25)), E_('c', (0, -.45, .64), (.29, .26, .21))], .06, .022, desl=lambda P: .014*ruido(P, 11, 3), luz=pinta, cor=lambda P, N, d: np.ones(3)*(.7+.45*ps(P[:, 2], .4, 1.3))[:, None])
        cr = cristal('ar_cris', '#7a2cd8', '#f08cff', .85); cc = cristal('ar_cris2', '#2c60e0', '#8ce8ff', .8)
        for i in range(30): a = i*2.4; t = .10+.95*math.sqrt(i/30); d = uni(A([math.sin(a)*math.sin(t), math.cos(a)*math.sin(t)*.8+.12, math.cos(t)])); p = A([0, .80, .92])+d*A([.56, .66, .50])*.93; h = (.62-.40*t)*g.uniform(.6, 1.2); s.pedra_cristal(cc if i % 5 == 3 else cr, p, d+g.normal(0, .13, 3)+A([0, .10, .1]), h, .040+.085*h, 'ab')
        for i, (x, z, r) in enumerate(((.075, .70, .070), (.185, .735, .052), (.265, .69, .036), (.105, .815, .036), (.185, .82, .026), (.06, .605, .026))):
            for l in (-1, 1): y = -.45-math.sqrt(max(.0, 1-(x/.31)**2-((z-.64)/.24)**2))*.27; s.bola(mat('ar_olho', ('#ffffff',), relevo=0., brilho=.25, rug=.06, forca=2.), (l*x, y+.01, z), r, 'c', lambda a, d: np.where((a < .45)[:, None], hxl('#ffe0ff'), hxl('#7a1ab0')), lambda a, d: np.where((a < .45)[:, None], hxl('#ff9cff'), hxl('#8a20d0')*.7), 16, (l*x*2.0, -1, .15), traco=False)
        for l in (-1, 1): s.massa(mp, [C_('q', (l*.11, -.62, .56), (l*.13, -.74, .42), .085, .065)], .02, .014); s.tubo(cr, [(l*.13, -.75, .42), (l*.12, -.80, .30), (l*.06, -.77, .19)], [.045, .032, .003], 'q', 8, n=10, traco=False); s.tubo(mp, [(l*.20, -.60, .55), (l*.30, -.86, .58), (l*.24, -1.0, .36)], [.05, .042, .018], 'q', 8, n=12)
        for k, (a, r, z) in enumerate(((.55, 1.25, 1.18), (1.20, 1.22, 1.30), (1.85, 1.22, 1.30), (2.50, 1.38, 1.20))):
            for l, c in ((-1, 'e'), (1, 'd')):
                o, o2 = f'p{c}{k}', f'j{c}{k}'; d = A([l*math.sin(a), -math.cos(a), 0]); b = A([0, -.12, .60])+d*A([.30, .36, 0]); j = b+d*r*.42+A([0, 0, z-.60]); t = b+d*r*.95+A([0, 0, -.18]); e = b+d*r*1.12; e[2] = 0; s.osso(o, b, 'c'); s.osso(o2, j, o); s.tubo(mp, [b, b*.6+j*.4+A([0, 0, .10]), j], [.075, .090, .060], [o, o, o2], 10, n=14, luz=(0, 0, 0)); s.bola(mp, j, .072, o2, m=10); s.tubo(mp, [j, j*.55+t*.45+d*.10, t, e], [.062, .066, .040, .006], o2, 10, n=16)
                for q in (.35, .62): p = b*(1-q)+j*q+A([0, 0, .13]); s.pedra_cristal(cr, p, uni(d*.3+A([0, 0, 1])), .15*g.uniform(.8, 1.3), .026, o)
                for q in np.linspace(.1, .85, 9): p = j*(1-q)+t*q+d*.05; s.tubo(mp, [p, p+d*.09+A([0, 0, -.03+g.normal(0, .02)])], [.008, .001], o2, 4, n=2, traco=False)
        for i in range(170): d = uni(A([g.normal(), g.normal()*.8+.3, g.normal()-.35])); p = A([0, .80, .92])+d*A([.56, .66, .50])*.99; s.tubo(mp, [p, p+d*.07+A([0, .05, 0])], [.008, .001], 'ab', 4, n=2, traco=False, cor=(1.5, 1.4, 1.6))
    def anima(s, f):
        o = dict(c=(.02*sen(f, 50), 0, 0, 0, 0, .018*sen(f, 50)), ab=(.05*sen(f, 50, .8), 0, .04*sen(f, 100)), q=(.10*sen(f, 25), 0, 0))
        for k in range(4):
            for i, c in enumerate('ed'): w = max(0, sen(f, 60, k*1.9+i*2.7)-.75)*1.2; o[f'p{c}{k}'] = (0, (1 if c == 'e' else -1)*w*.5, 0); o[f'j{c}{k}'] = (0, (1 if c == 'e' else -1)*w*.6, 0)
        return o
# ================= 5. RUNAGOLEM =================
class Runagolem(Monstro):
    """ruína antiga que se montou sozinha; as runas são o coração"""
    nome, nivel, poder = 'RUNAGOLEM', 18, 'Punho sísmico'; cor_luz = '#40e0ff'; pot = 40.; foco = (0, -1.4, 1.5); traco = .012; alt = 2.75
    def monta(s):
        s.osso('q', (0, 0, .85)); s.osso('t', (0, 0, 1.15), 'q'); s.osso('h', (0, -.25, 2.05), 't'); m = mat('go_pedra', ('#3a4048', '#59616a', '#7c858a', '#a0a69e'), 2.2, relevo=.55, topo=('#3a6a22', '#86b83e'), corte=.80, aresta='#d0d4c4'); lu = aceso('go_runa', '#46e4ff', 3.4); es = mat('go_esc', ('#20262e', '#343c44'), 3.); g = s.g
        T = s.rocha(m, (0, 0, 1.62), (.82, .56, .56), 3, 't', m=56); s.rocha(m, (0, .02, 1.02), (.50, .40, .30), 5, 'q'); s.bola(es, (0, 0, 1.25), (.40, .32, .30), 't', m=12, traco=False); H = s.rocha(m, (0, -.42, 2.12), (.30, .29, .27), 8, 'h', m=44)
        for l, c in ((-1, 'e'), (1, 'd')):
            s.osso('o'+c, (l*.80, 0, 1.85), 't'); s.osso('a'+c, (l*1.08, -.05, 1.25), 'o'+c); s.rocha(m, (l*.92, 0, 1.86), (.40, .40, .36), 11+l, 'o'+c); s.rocha(m, (l*1.06, -.03, 1.42), (.23, .24, .28), 21+l, 'o'+c, m=30); F = s.rocha(m, (l*1.14, -.14, .80), (.36, .38, .44), 31+l, 'a'+c, m=46); s.bola(es, (l*1.10, -.08, 1.18), .17, 'a'+c, m=10, traco=False)
            [s.rocha(m, (l*1.14+(k-1.5)*.17, -.36, .48), (.10, .13, .13), 41+k+l, 'a'+c, m=20) for k in range(4)]; s.osso('p'+c, (l*.32, 0, .85)); s.rocha(m, (l*.36, .0, .62), (.26, .28, .28), 51+l, 'p'+c, m=30); s.rocha(m, (l*.40, -.08, .22), (.34, .42, .25), 61+l, 'p'+c, m=36)
            R = lambda sup, L_, o, e=.020: [s.tubo(lu, [sup(A(p))+uni(A(p))*.004 for p in P], [e]*2, o, 6, n=14, traco=False, achata=.5) for P in L_]
            R(F, [[(-.25, -1, .5), (0, -1, .75), (.25, -1, .5)], [(0, -1, .75), (0, -1, 0)], [(-.3, -1, .1), (0, -1, -.15), (.3, -1, .1)]], 'a'+c); s.bola(aceso('go_olho', '#aaf6ff', 6.), H(A([l*.42, -1, .12]))*.985+A([0, .285-.02, 0])*0, (.062, .035, .030), 'h', m=10, traco=False)
        a = np.linspace(0, 2*np.pi, 15); s.tubo(lu, [T(A([.34*math.cos(q), -1, .05+.40*math.sin(q)]))+A([0, -.008, 0]) for q in a], [.026]*2, 't', 6, n=60, traco=False); [s.tubo(lu, [T(A(p))+A([0, -.008, 0]) for p in P], [.022]*2, 't', 6, n=14, traco=False) for P in ([(0, -1, .33), (-.17, -1, -.08), (.0, -1, -.24)], [(0, -1, .33), (.17, -1, -.08), (0, -1, -.24)], [(-.17, -1, .06), (.17, -1, .06)], [(-.38, -1, .05), (-.75, -1, .18), (-1.1, -1, .05)], [(.38, -1, .05), (.75, -1, .18), (1.1, -1, .05)], [(0, -1, -.36), (.0, -1, -.80)])]
        s.tubo(lu, [H(A(p))+A([0, -.006, 0]) for p in ((-.32, -1, -.42), (-.1, -1, -.50), (.1, -1, -.50), (.32, -1, -.42))], [.012]*2, 'h', 6, n=10, traco=False); ca = mat('cv_casca', ('#2c1a1c', '#4a2c26', '#6d4430', '#8e6040'), 2.4, (1, 1, .28), .9, aresta='#b98a5a', sulco=7.); fo = mat('go_folha', ('#3a8a5a', '#66c078', '#c0f0a0'), 1.5, relevo=.1, transl=.35); c = s.tubo(ca, [(.42, .22, 2.05), (.50, .26, 2.40), (.36, .24, 2.66)], [.07, .05, .02], 't', 8, n=10); [s.folha(fo, c[-1]+g.normal(0, .13, 3)*A([1.2, 1, .8]), uni(g.normal(0, 1, 3)+A([0, 0, .3])), .16, .05, 't', .4, cor=np.ones(3)*g.uniform(.7, 1.3)) for _ in range(120)]
        cp = mat('go_capim', ('#4a8a2a', '#9ad04a'), 3., transl=.3)
        for i in range(150): l = g.choice([-1, 1]); x, y = l*.92+g.uniform(-.27, .27), g.uniform(-.27, .27); p = A([x, y, 2.17-.9*((x-l*.92)**2+y*y)]); s.folha(cp, p, uni(A([g.normal(0, .5), g.normal(0, .5), 1])), g.uniform(.10, .22), .012, 'oe' if l < 0 else 'od', .5, n=5)
        for i in range(12): l = (-1, 1)[i % 2]; p = A([l*.92+g.uniform(-.22, .22), g.uniform(-.28, .05), 2.27]); [s.folha(mat('go_flor', ('#fff0a0', '#ffffff'), 3., forca=.8), p, (math.cos(q), math.sin(q), .4), .045, .022, 'oe' if l < 0 else 'od', .1, luz=hxl('#ffe890')*.2, n=4) for q in np.arange(5)*1.257]
    def anima(s, f): b = sen(f, 80); return dict(t=(.02*b, 0, .03*sen(f, 160), 0, 0, .012*b), h=(.05*sen(f, 80, 1), 0, .15*sen(f, 160)), oe=(.05*sen(f, 80, .6), .03*b, 0), od=(.05*sen(f, 80, 1.1), -.03*b, 0), ae=(.10*sen(f, 80, 1), 0, 0), ad=(.10*sen(f, 80, 1.5), 0, 0))
TODOS = [Cogumudo, Carvalhao, Gelux, Aracnyx, Runagolem]
