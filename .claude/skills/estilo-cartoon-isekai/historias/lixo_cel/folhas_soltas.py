"""FOLHAS QUE O MOVIMENTO EMPURRA: cada uma pesa pouco, plana, gira e para. A vassoura arrasta, o sopro leva, algumas têm papel na história (caminho desenhado)."""
from pecas_cel import *
TONS = ['#e2762a', '#c94a24', '#f0a836', '#a8382c', '#d9922e', '#8f5a2a', '#7f9440']
def m_folha():
    k = No('folha_solta'); c = k.n('ShaderNodeAttribute', attribute_name='cor').outputs['Color']; l = k.n('ShaderNodeVectorMath', {0: k.n('ShaderNodeNewGeometry').outputs['Normal'], 1: tuple(V((-.62, -.52, .80)).normalized())}, operation='DOT_PRODUCT').outputs['Value']; m = k.n('ShaderNodeMapRange', {0: l, 1: .10, 2: .16}).outputs[0]
    return k.fim(k.n('ShaderNodeEmission', {0: k.mistura(m, k.mistura(1., c, srgb('#9a7a9c'), 'MULTIPLY'), c)}).outputs[0])
FORMA = np.array([(0, -1.0), (.34, -.52), (.50, -.05), (.34, .48), (0, 1.0), (-.34, .48), (-.50, -.05), (-.34, -.52)])
POUSO = np.array([(.80, -.36, -.48), (.55, .20, .81), (-.20, -.91, .36)]); POUSO = np.linalg.qr(POUSO)[0]; POUSO[:, 2] *= -1 if POUSO[2, 2] < 0 else 1   # folha pousada: meio deitada, face virada para a câmera
class Folhas:
    def __init__(s, n, semente=3):
        s.n = n; g = np.random.default_rng(semente); s.tam = g.uniform(.050, .078, n); s.tam[0] = .105; s.dob = g.uniform(.10, .38, n); vs, fs, co = [], [], []
        for i in range(n):
            b = len(vs); vs += [(0, 0, 0)]*27; c = np.array(srgb(TONS[int(g.integers(len(TONS)))])[:3])*g.uniform(.85, 1.12); c = np.array(srgb(('#f6b83a', '#9cc23c')[i])[:3]) if i < 2 else c; e = np.array(srgb('#3a1626')[:3]); co += [(*e, 1)]*8+[(*e, 1)]*8+[(*c, 1)]*9+[(*(c*.62), 1)]*2
            fs += [(b+j, b+(j+1) % 8, b+8+(j+1) % 8, b+8+j) for j in range(8)]+[(b+16, b+17, b+18, b+19, b+20), (b+16, b+20, b+21, b+22, b+23)]
        s.o = malha('folhas_soltas', vs, fs, m_folha(), liso=False, cor=co); x, y = FORMA[:, 0], FORMA[:, 1]; z = lambda q, d: np.abs(q)*d[:, None]
        s.b = [np.stack([np.broadcast_to(x*k, (n, 8)), np.broadcast_to(y*k, (n, 8)), z(x*k, s.dob)], -1) for k in (1.20, .98, .98)]
    def poe(s, P, R):
        """P (n, 3), R (n, 3, 3)"""
        L = [(q*s.tam[:, None, None])@R.transpose(0, 2, 1)+P[:, None] for q in s.b]; v = np.concatenate([L[0], L[1], L[2], np.repeat(P[:, None], 3, 1)], 1); s.o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); s.o.data.update()
def contorno(ms, donos, faixa=.10, passo=.07):
    """onde o bicho deitado encontra o chão, visto de frente: [(x, y da borda da frente)]. donos = pedaços do nome dos ossos que contam"""
    dg = bpy.context.evaluated_depsgraph_get(); L = []
    for o in ms:
        g = {q.index for q in o.vertex_groups if any(d in q.name for d in donos)}
        if not g: continue
        n = len(o.data.vertices); ok = np.array([bool(v.groups) and max(v.groups, key=lambda q: q.weight).group in g for v in o.data.vertices]); e = o.evaluated_get(dg).data; v = np.empty(len(e.vertices)*3); e.vertices.foreach_get('co', v); M = np.array(o.matrix_world); v = (v.reshape(-1, 3)@M[:3, :3].T+M[:3, 3])[:n]; L.append(v[ok & (np.abs(v[:, 2]) < faixa)])
    v = np.concatenate(L); x0, x1 = v[:, 0].min(), v[:, 0].max(); X = np.arange(x0, x1+passo, passo); Y = np.array([v[np.abs(v[:, 0]-x) < passo][:, 1].min() if (np.abs(v[:, 0]-x) < passo).any() else np.nan for x in X]); k = np.isfinite(Y); Y = np.interp(X, X[k], Y[k]); return X, np.array([Y[max(0, i-3):i+4].min() for i in range(len(Y))])
def monte(X, Y, n=760, alto=.29, larg=.80, semente=8):
    """folhas que o vento juntou em volta de quem dorme ali há dias: tapam a linha onde o corpo encontra o chão. não se mexe"""
    g = np.random.default_rng(semente); x0, x1 = X[0]-.30, X[-1]+.30; yb = lambda x: np.interp(x, X, Y); ondas = lambda x: .72+.28*np.sin(x*4.1+1)*np.sin(x*1.7+.4); po = lambda x: np.clip(np.minimum(x-x0, x1-x)/.35, 0, 1)**.7; la = lambda x: larg*(.52+.30*np.sin(x*5.3+.6)*np.cos(x*2.1)+.18*np.sin(x*11.+2)); h = lambda x, d: alto*ondas(x)*po(x)*np.clip(1-d/la(x), 0, 1)**1.15
    N, K = 60, 9; xs = np.linspace(x0, x1, N); ds = np.linspace(0, 1, K); v = [(x, yb(x)+.35-(.35+la(x)*.80)*d, max(-.02, h(x, max(0, (.35+la(x)*.80)*d-.35))-.045)) for x in xs for d in ds]; k = No('monte_base'); malha('monte_base', v, [(i*K+j, (i+1)*K+j, (i+1)*K+j+1, i*K+j+1) for i in range(N-1) for j in range(K-1)], k.fim(k.n('ShaderNodeEmission', {0: srgb('#4a2030')}).outputs[0]))
    F = Folhas(n, semente); F.tam = g.uniform(.070, .118, n); x = g.uniform(x0, x1, n); d = la(x)*np.where(g.random(n) < .13, g.uniform(.9, 2.1, n), g.beta(1.0, 1.7, n)); P = np.stack([x, yb(x)-d+g.normal(0, .02, n), h(x, d)+g.uniform(.004, .030, n)], 1); inc = .30+.55*g.random(n); R = eixo_ang(np.stack([np.ones(n), g.normal(0, .55, n), 0*x], 1), inc)@eixo_ang(np.tile([0, 0, 1.], (n, 1)), g.uniform(0, 6.28, n)); F.poe(P, R); return F
def eixo_ang(w, a):
    n = np.linalg.norm(w, axis=1, keepdims=True); w = w/np.maximum(n, 1e-9); c, k = np.cos(a), np.sin(a); x, y, z = w.T; C = 1-c
    return np.stack([np.stack([c+x*x*C, x*y*C-z*k, x*z*C+y*k], -1), np.stack([y*x*C+z*k, c+y*y*C, y*z*C-x*k], -1), np.stack([z*x*C-y*k, z*y*C+x*k, c+z*z*C], -1)], 1)
def simula(n, N, chao0, base, sopro=None, quem=None, semente=5, chuva=None, livre=None):
    """base (N, 3) = cerdas no mundo por quadro · sopro = (quadro, boca, rumo, força m/s: levanta mais do que leva, para a folha cair de volta na cena) · quem = {folha: [(quadro, posição)]} caminho desenhado · chuva = (quadro, quantas): as últimas ficam presas nas copas até o tranco do sopro · livre (N, 2, 3) = câmera e rosto por quadro: folha não passa na frente do rosto. devolve P (N, n, 3) e R (N, n, 3, 3)"""
    g = np.random.default_rng(semente); P = np.zeros((n, 3)); m = len(chao0); P[:m, :2] = chao0; P[:m, 2] = g.uniform(.012, .04, m); k = n-m; P[m:] = np.stack([g.uniform(-2.2, 2.4, k), g.uniform(.6, 6.5, k), g.uniform(.4, 5.5, k)], 1); v = np.zeros((n, 3)); R = eixo_ang(g.normal(size=(n, 3)), g.uniform(-.35, .35, n))@eixo_ang(np.tile([0, 0, 1.], (n, 1)), g.uniform(0, 6.28, n)); w = np.zeros((n, 3)); fase = g.uniform(0, 6.28, n); voa = P[:, 2] > .1; OP, OR = [], []; S = 4; dt = 1/30/S; quem = quem or {}; g_f = g.uniform(.45, 1.15, n); lado = g.normal(0, .22, n); hora = np.full(n, -1.)
    if chuva: f0_, nc = chuva; hora[-nc:] = f0_+np.sort(g.uniform(0, 34, nc)); P[-nc:] = np.stack([g.uniform(-1.9, 1.7, nc), g.uniform(-.2, 3.6, nc), g.uniform(4.3, 5.0, nc)], 1); voa[-nc:] = True
    for f in range(N):
        OP.append(P.copy()); OR.append(R.copy())
        for q in range(S):
            t = (f+q/S)/30; b0, b1 = base[f], base[min(N-1, f+1)]; b = b0+(b1-b0)*q/S; vb = (b1-b0)*30; ar = np.stack([.22*np.sin(t*.9+fase*.3), .10*np.cos(t*.7+fase*.3), 0*fase], 1)
            if sopro is not None:
                f0, bo, ru, fo = sopro; ti = (f+q/S)-f0
                if 0 <= ti < 60: d = P-bo; al = d@ru; la = np.linalg.norm(d-al[:, None]*ru, axis=1); chega = 1/(1+np.exp(-(ti-al/20*30)/1.1)); dura = np.exp(-np.maximum(0, ti-al/20*30)/9.); ar = ar+(ru*fo*g_f[:, None]+np.stack([lado*fo, 0*lado, 9.5*g_f], 1))*(chega*dura*np.exp(-(la/(.9+.46*np.maximum(al, 0)))**2)*(al > -.2))[:, None]
            solta = voa; ra = np.where(solta, 4.2, 15.)[:, None]; a = (ar-v)*ra*np.where(solta, 1., np.linalg.norm(ar, axis=1) > 1.4)[:, None]; pl = np.stack([1.5*np.sin(t*5.2+fase), 1.1*np.cos(t*4.3+fase*1.7), 0*fase], 1)*solta[:, None]; a = a+pl+np.array([0, 0, -9.8*.52])*solta[:, None]; v = v+a*dt
            d = P-b; perto = (np.abs(d[:, 0]) < .20) & (np.abs(d[:, 1]) < .17) & (P[:, 2] < .16) & (b[2] < .05) & (np.linalg.norm(vb) > .5) # a cerda leva a folha junto
            if perto.any(): u = g.uniform(.72, 1.12, (n, 1)); v = np.where(perto[:, None], vb*u+np.stack([g.normal(0, .25, n), g.normal(0, .25, n), g.uniform(.1, 1.5, n)], 1), v); w = np.where(perto[:, None], g.normal(0, 7, (n, 3)), w)
            if livre is not None and f > 20: ca, fa = livre[f]; e_ = fa-ca; Lr = np.linalg.norm(e_); e_ = e_/Lr; d = P-ca; al = d@e_; pe = d-al[:, None]*e_; dp = np.linalg.norm(pe, axis=1); fo_ = np.clip(1-dp/(.36*np.clip(al/Lr, .2, 1)+.06), 0, 1)*((al > 0) & (al < Lr-.10)); v = v+(pe/np.maximum(dp, 1e-6)[:, None])*(fo_*90*dt)[:, None]
            v[hora > f] = 0.; P = P+v*dt; bate = P[:, 2] < .014; P[bate, 2] = .014; fr = bate & (np.linalg.norm(ar, axis=1) < 1.4); v[bate, 2] = np.maximum(v[bate, 2], 0.); v[fr] *= np.array([.80, .80, 0.]); w[fr] *= .72; voa = (P[:, 2] > .035) | (np.linalg.norm(v[:, :2], axis=1) > 1.2)
            w = w+(np.stack([2.2*np.sin(t*4+fase), 2.2*np.cos(t*3.3+fase), 1.*np.sin(t*2+fase)], 1)-w*.8)*dt*3*voa[:, None]; an = np.linalg.norm(w, axis=1)*dt; R = eixo_ang(w, an)@R
            dei = fr & (np.linalg.norm(v, axis=1) < .8) # pousou: deita no chão
            if dei.any(): nz = R[:, :, 2]; s_ = np.sign(nz[:, 2:3])+(nz[:, 2:3] == 0); ex = np.cross(nz*s_, [0, 0, 1.]); ang = np.linalg.norm(ex, axis=1); R = np.where(dei[:, None, None], eixo_ang(ex+1e-9, np.arcsin(np.clip(ang, 0, 1))*.22)@R, R)
        for i, K in quem.items():
            if K[0][0] <= f+1 <= K[-1][0]: a_ = max(j for j in range(len(K)) if K[j][0] <= f+1); c_ = K[min(a_+1, len(K)-1)]; u = 0 if c_[0] == K[a_][0] else (f+1-K[a_][0])/(c_[0]-K[a_][0]); u = u*u*(3-2*u) if len(K) < 4 else u; q_ = np.array(K[a_][1])*(1-u)+np.array(c_[1])*u; v[i] = (q_-P[i])*30; P[i] = q_; voa[i] = True; R[i] = POUSO if q_[2] > .3 and a_ > 2 and np.linalg.norm(v[i]) < 1.2 else R[i]
            elif f+1 == K[-1][0]+1: v[i] *= .3
    return np.array(OP), np.array(OR)
