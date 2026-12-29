"""GESTO: movimento com massa. O animador marca poucas poses (chaves em segundos); a física faz o resto.
1. Cada canal atravessa as chaves com velocidade (coreografia.trilho), nunca freia em todas.
2. Cadeia: quadril primeiro, depois tronco, ombro, mão, dedo por dedo; cabeça e olhar têm tempo próprio.
3. Toda parte é uma massa presa numa mola (f = pressa em Hz, z = amortecimento): passa um pouco do ponto e assenta.
4. Pé de apoio pregado no MUNDO; passo em arco, calcanhar sai primeiro e chega primeiro.
5. Aceleração do corpo empurra tronco, cabeça, cabelo e pano para o lado contrário.
Ator = gente · Fera = dragão, com pescoço e rabo em corrente"""
from base import *; from modelo import PADRAO; from coreografia import trilho; import numpy as np, math
PI = math.pi; VT = lambda v: np.atleast_1d(np.array(v, float)); Rz = lambda a: Matrix.Rotation(a, 3, 'Z')
#            atraso s, pressa Hz, amortecimento
MOLA = dict(lugar=(0, 9., 1.), vira=(0, 5., .85), rola=(0, 9., 1.), quadril=(0, 6., .80), torce=(.03, 4.2, .62), inclina=(.035, 4., .62), tomba=(.035, 4., .60), queixo=(.06, 3.6, .55), cabeca=(.07, 3.4, .52), olhar=(.0, 5., .70), maoE=(.05, 5.6, .68), maoD=(.05, 5.6, .68), cotE=(.04, 3.4, .6), cotD=(.04, 3.4, .6), punhoE=(.08, 4.6, .5), punhoD=(.08, 4.6, .5), palmaE=(.06, 4.6, .6), palmaD=(.06, 4.6, .6), dedosE=(.05, 6., .62), dedosD=(.05, 6., .62), abreE=(.05, 6., .7), abreD=(.05, 6., .7), pano=(0, 2.1, .30), peE=(0, 9., .9), peD=(0, 9., .9), bicoE=(0, 9., .9), bicoD=(0, 9., .9), virapE=(0, 9., .9), virapD=(0, 9., .9), solto=(0, 12., 1.), vb=(.04, 5.2, .66), vt=(.05, 4.4, .58))
def _sua(t, a, b): u = min(1., max(0., (t-a)/(b-a))); return u*u*(3-2*u)
class _Mola:
    def __init__(s, x, f, z): s.y = x.copy(); s.v = 0*x; s.w = 2*PI*f; s.z = z
    def anda(s, x, dt, n=3):
        h = dt/n
        for _ in range(n): s.v = s.v+h*(s.w*s.w*(x-s.y)-2*s.z*s.w*s.v); s.y = s.y+h*s.v
        return s.y
class _Trilhos:
    def __init__(s): s.K = {}; s.emp = []
    def em(s, t, **c):
        for k, v in c.items(): s.K.setdefault(k, []).append((t, VT(v)))
        return s
    def segura(s, t, *cs):
        for c in cs: s.K[c].append((t, s.K[c][-1][1]))
        return s
    def empurra(s, t, **c):
        """pancada: soma velocidade ao canal no instante t; a mola devolve"""
        for k, v in c.items(): s.emp.append((t, k, VT(v)))
        return s
    def _pronto(s): s.K = {c: sorted({round(t, 4): v for t, v in k}.items()) for c, k in s.K.items()}
class Ator(_Trilhos):
    HZ = 60
    def __init__(s, h, pos, giro, **base):
        super().__init__(); s.h = h; s.pp = {'E': [], 'D': []}; s.caras = [(-99, {})]; s.pis = []; b = {k: PADRAO[k] for k in MOLA if k in PADRAO}; b.update(base); s.folego = 1.; s.guia = None; s.encosta = None
        for c in ('dedosE', 'dedosD'): b[c] = b[c] if hasattr(b[c], '__len__') else (b[c],)*5
        for c, v in b.items(): s.K[c] = [(-9., VT(v))]
        s.K['lugar'] = [(-9., VT(pos))]; s.K['vira'] = [(-9., VT(giro))]; s.K['rola'] = [(-9., VT(0.))]; s.K['solto'] = [(-9., VT(0.))]
        for c, l in (('E', -1), ('D', 1)): q = V(b['pe'+c]); w = V(pos)+Rz(giro)@q; s.pp[c].append((-9., -9., (w.x, w.y, w.z), giro+l*.22, 0.))
    def em(s, t, **c):
        for k in ('dedosE', 'dedosD'):
            if k in c and not hasattr(c[k], '__len__'): c[k] = (c[k],)*5
        return super().em(t, **c)
    def passo(s, c, t0, t1, xy, yaw, alto=.09): s.pp[c].append((t0, t1, (*xy, 0.) if len(xy) == 2 else tuple(xy), yaw, alto)); return s
    def cara(s, t, **r): s.caras.append((t, r)); return s
    def pisca(s, *t): s.pis += t; return s
    def _pe(s, c, t):
        P = s.pp[c]; i = max(j for j, p in enumerate(P) if p[0] <= t); t0, t1, w, a, al = P[i]; w = V(w)
        if t >= t1 or i == 0: return w, a, 0.
        _, _, w0, a0, _ = P[i-1]; w0 = V(w0); u = (t-t0)/(t1-t0); e = u*u*(3-2*u); d = ((a-a0+PI) % (2*PI))-PI; q = w0.lerp(w, e); q.z += al*math.sin(PI*u**.85); return q, a0+d*e, (.75*math.sin(PI*min(1, u*1.5)) if u < .667 else -.30*math.sin(PI*(u-.667)/.333))
    def roda(s, T):
        s._pronto(); [p.sort() for p in s.pp.values()]; s.caras.sort(key=lambda x: x[0]); dt = 1/s.HZ; ini = -.8; s.t0 = ini; M = {}; s.S = []; va = ca = None; hv = np.zeros(3); fl = [p*2.1 for p in range(5)]
        for i in range(int((T+.2-ini)*s.HZ)+1):
            t = ini+i*dt; y = {}
            for c, K in s.K.items():
                at, f, z = MOLA.get(c, (0, 5., .8)); x = trilho(K, t-at)
                if c in ('dedosE', 'dedosD'): x = np.array([trilho(K, t-at-.018*k)[k] for k in range(5)])   # um dedo depois do outro
                if c not in M: M[c] = _Mola(np.array(x, float), f, z)
                for te, k, v in s.emp:
                    if k == c and te <= t < te+dt: M[c].v = M[c].v+v
                y[c] = M[c].anda(np.array(x, float), dt).copy()
            # inércia: quem acelera deixa tronco, cabeça e cabelo para trás
            R = Rz(-float(y['vira'][0])); p = np.array(R@V(y['lugar']))+y['quadril']; v = (p-ca)/dt if ca is not None else np.zeros(3); a = (v-va)/dt if va is not None else np.zeros(3); a = np.clip(a, -40, 40); ca, va = p, v; hv = hv+(a-hv)*.25
            y['inclina'] = y['inclina']+.0045*hv[1]; y['tomba'] = y['tomba']-.0040*hv[0]; y['queixo'] = y['queixo']-.0050*hv[1]+.0035*hv[2]; y['cabeca'] = y['cabeca']-.0045*hv[0]
            g = np.array([-.020*v[0]-.0022*hv[0], -.030*v[1]-.0026*hv[1], -.022*v[2]-.0020*hv[2]]); q = M.setdefault('_pano', _Mola(np.zeros(3), 2.1, .30)); y['pano'] = y['pano']+np.clip(q.anda(g, dt), -.16, .16)
            # vivo: respirar, balançar o peso, dedo que nunca fica morto
            k = s.folego; r = math.sin(t*2*PI*.42*(1+.9*(k-1))); y['quadril'] = y['quadril']+np.array([.006*math.sin(t*1.1), .004*math.sin(t*.8+1), .0035*k*r]); y['inclina'] = y['inclina']-.012*k*r; y['queixo'] = y['queixo']+.010*k*math.sin(t*2*PI*.42*(1+.9*(k-1))-.9); y['cabeca'] = y['cabeca']+.012*math.sin(t*1.3+.5)
            for c in 'ED': y['mao'+c] = y['mao'+c]+np.array([.003*math.sin(t*1.7), .003*math.sin(t*1.3+1), .006*k*math.sin(t*2*PI*.42*(1+.9*(k-1))-.6)]); y['dedos'+c] = y['dedos'+c]+.03*np.sin(t*1.9+np.array(fl))
            for c in 'ED':
                w, an, bi = s._pe(c, t); so = float(y['solto'][0]); L_ = R@(w-V(y['lugar'])); y['pe'+c] = np.array(L_)*(1-so)+(y['pe'+c]+y['quadril'])*so; y['mao'+c] = y['mao'+c]+so*(y['quadril']-np.array((0, 0, .86))); y['virap'+c] = (an-y['vira'])*(1-so)+y['virap'+c]*so; b_ = bi
                h = V(y['quadril'])+V(((-1 if c == 'E' else 1)*.07, 0, -.055)); fa = (V(y['pe'+c])+V((0, .012, .075))-h).length-.775
                if fa > 0: b_ = max(b_, min(1., fa*7))   # perna esticou: o calcanhar sobe
                y['bico'+c] = np.array([b_])*(1-so)+y['bico'+c]*so
            s.S.append(y)
        return s
    def em_t(s, t):
        x = (t-s.t0)*s.HZ; i = int(max(0, min(len(s.S)-2, math.floor(x)))); u = min(1, max(0, x-i)); a, b = s.S[i], s.S[i+1]; return {k: a[k]*(1-u)+b[k]*u for k in a}
    def mundo(s, v): return s.h.raiz.matrix_world@V(v)
    def pose(s, t, rosto=None):
        y = s.em_t(t); p = {k: (float(v[0]) if len(v) == 1 else tuple(float(x) for x in v)) for k, v in y.items()}; ro = dict([r for a, r in s.caras if a <= t][-1]); ro.update(rosto or {})
        for q in s.pis:
            d = t-q
            if -.05 <= d < .16: ro['olho'] = min(ro.get('olho', 1.), [.55, .1, .1, .5][min(3, max(0, int((d+.05)/.052)))])
        pos, gi, ro_ = V(p.pop('lugar')), p.pop('vira'), p.pop('rola'); [p.pop(k, None) for k in ('solto',)]; vb, vt = p.pop('vb', None), p.pop('vt', None); h = s.h; G = Rz(gi)
        if vb is not None: vb, vt = V(vb), V(vt); s.vara = (pos+G@vb, pos+G@vt)
        if s.guia: p.update(s.guia(t, s, p, pos, gi))
        vd = p.pop('vd', None); h.pq = dict(pos=tuple(pos), giro=gi, rosto=ro, **p); h.pose(**h.pq)
        if abs(ro_) > 1e-3: c = V(p['quadril']); R = G@Matrix.Rotation(ro_, 3, 'X'); h.raiz.rotation_euler = R.to_euler(); h.raiz.location = pos+G@c-R@c; bpy.context.view_layer.update(); W = h.raiz.matrix_world; L_ = lambda v: W@V(v); P_ = [(h.cb.matrix_world.translation, .20), (W@c, .10), (W@h.L(0, .02, .40), .11), (W@h.L(0, .05, .22), .10), (L_(p['maoE']), .05), (L_(p['maoD']), .05), (L_(p['peE']), .02), (L_(p['peD']), .02)]; lo = min(q.z-e for q, e in P_); w_ = 0. if s.encosta is None else _sua(t, s.encosta[0]-.07, s.encosta[0]+.05)*(1-_sua(t, s.encosta[1]-.05, s.encosta[1]+.07)); h.raiz.location.z -= lo*w_+min(0., lo)*(1-w_)   # cambalhota: sempre encostada no chão, nunca dentro dele
        bpy.context.view_layer.update(); return h
class Fera(_Trilhos):
    """dragão: pos, giro, cada osso com chave própria; pescoço e rabo puxam em corrente (o de trás imita o da frente com atraso)"""
    HZ = 60; COR = dict(c0=0., c1=.02, p0=.03, p1=.07, p2=.11, p3=.15, cab=.19, queixo=.0, r0=.05, r3=.16, r6=.27, braE=0., braD=0., antE=.05, antD=.05, asaE=.03, asaD=.03, dobE=.09, dobD=.09, bacia=0.)
    def __init__(s, d, pos, giro, **osso):
        super().__init__(); s.d = d; s.K['pos'] = [(-9., VT(pos))]; s.K['giro'] = [(-9., VT(giro))]; s.K['corre'] = [(-9., VT(0.))]; s.K['bate'] = [(-9., VT((.0, 20.)))]; s.K['some'] = [(-9., VT(0.))]; s.K['olhos'] = [(-9., VT(1.))]
        for k in s.COR: s.K[k] = [(-9., VT(osso.get(k, (0, 0, 0))))]
    def roda(s, T):
        s._pronto(); dt = 1/s.HZ; s.t0 = -.8; M = {}; s.S = []
        for i in range(int((T+.2-s.t0)*s.HZ)+1):
            t = s.t0+i*dt; y = {}
            for c, K in s.K.items():
                if c in s.COR: f, z = (4.2, .50) if c[0] in 'pc' else (2.4, .34) if c[0] == 'r' else (3.2, .55) if c[:3] in ('asa', 'dob') else (5.5, .60); x = trilho(K, t-s.COR[c])
                else: f, z = dict(pos=(4., .85), giro=(2.6, .8), queixo=(6., .6)).get(c, (12., 1.)); x = trilho(K, t)
                if c not in M: M[c] = _Mola(np.array(x, float), f, z)
                for te, k, v in s.emp:
                    if k == c and te <= t < te+dt: M[c].v = M[c].v+v
                y[c] = M[c].anda(np.array(x, float), dt).copy()
            r = math.sin(t*2*PI*.33); y['c1'] = y['c1']+np.array([-.020*r, 0, 0]); y['p1'] = y['p1']+np.array([.016*math.sin(t*2*PI*.33-.6), 0, .020*math.sin(t*.9)]); y['cab'] = y['cab']+np.array([.018*math.sin(t*2*PI*.33-1.1), 0, .024*math.sin(t*1.1+.7)])
            for k, a, f in (('r0', .05, 0.), ('r3', .10, .9), ('r6', .16, 1.8)): y[k] = y[k]+np.array([.4*a*math.sin(t*1.7-f), 0, a*math.sin(t*1.25-f)])
            s.S.append(y)
        return s
    em_t = Ator.em_t
    def pose(s, t, **mais):
        y = s.em_t(t); o = {k: tuple(float(v) for v in y[k]) for k in s.COR if np.abs(y[k]).max() > 1e-3}; c = float(y['corre'][0]); b, q = y['bate']; k = dict(pos=tuple(float(v) for v in y['pos']), giro=float(y['giro'][0]), acao='Idle Stand', quadro=40+(t*24) % 60, osso=o, some=float(max(0, y['some'][0])), olhos=float(max(0, y['olhos'][0])))
        if c > .01: k['mist'] = ('Run', 6, min(1., c))
        if b > .01: k['asas'] = ('Fly', float(q), min(1., float(b)))
        k.update(mais); return s.d.pose(**k)
