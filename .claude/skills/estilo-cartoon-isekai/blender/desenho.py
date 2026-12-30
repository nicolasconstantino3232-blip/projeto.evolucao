"""DESENHO A DESENHO: cada parte do corpo tem a própria coluna de desenhos, no próprio tempo, como na folha de animação de papel.
Nasceu porque o usuário reprovou o movimento "bugado" do gesto.py e aprovou a corrida, que foi feita com o ângulo de cada junta desenhado.
1. Nada de mola no corpo: passar do ponto só acontece se o desenho mandar.
2. Braço por ÂNGULO de ombro e cotovelo: a mão anda em arco. Mão presa em objeto (cabo, porta, chão) usa alvo e não desgruda.
3. Pé de apoio pregado no chão: sai girando na ponta, chega girando no calcanhar.
4. Cada trecho diz como chega: c atravessa · s sai e chega macio · a acelera até bater · d sai rápido e assenta · h segura.
5. mede() reprova tranco, junta que vira, pé que escorrega e mão dentro do corpo, antes de gastar render.
Quadros a 30 por segundo. Ângulos em graus, medidas em metros."""
from base import *; from modelo import PADRAO; import numpy as np, math
G = math.pi/180; VT = lambda v: np.atleast_1d(np.array(v, float)); Rz = lambda a: Matrix.Rotation(a, 3, 'Z'); Rx = lambda a: Matrix.Rotation(a, 3, 'X')
DEDOS = dict(aberta=(0, 0, 0, 0, 0), solta=(.18, .26, .34, .42, .25), meia=(.45, .5, .55, .6, .4), punho=(1, 1, 1, 1, 1), cabo=(.80, .82, .84, .86, .72), aponta=(0, 1, 1, 1, .9), garra=(.45, .45, .45, .45, .3))
class Coluna:
    """desenhos de uma parte: [(quadro, valor, como chega)]"""
    def __init__(s, K): s.K = sorted([(float(f), VT(v), m) for f, v, m in K], key=lambda k: k[0]); s._tang()
    def _tang(s):
        K = s.K; n = len(K); d = [(K[i+1][1]-K[i][1])/max(K[i+1][0]-K[i][0], 1e-6) for i in range(n-1)]; s.m = []
        for i in range(n):
            if i in (0, n-1) or n < 3: s.m.append(0*K[i][1]); continue
            a, b = d[i-1], d[i]; h0, h1 = K[i][0]-K[i-1][0], K[i+1][0]-K[i][0]; w1, w2 = 2*h1+h0, h1+2*h0; s.m.append(np.where(a*b > 0, (w1+w2)/(w1/np.where(a == 0, 1, a)+w2/np.where(b == 0, 1, b)), 0.))
    def em(s, f):
        K = s.K
        if f <= K[0][0]: return K[0][1].copy()
        if f >= K[-1][0]: return K[-1][1].copy()
        i = next(j for j in range(len(K)-1) if K[j][0] <= f < K[j+1][0]); a, b = K[i], K[i+1]; h = b[0]-a[0]; u = (f-a[0])/h; D = (b[1]-a[1])/h; m = b[2]
        if m == 'h': return a[1].copy()
        m0, m1 = dict(c=(s.m[i], s.m[i+1]), s=(0*D, 0*D), a=(0*D, 2*D), A=(0*D, 3*D), d=(2*D, 0*D), D=(3*D, 0*D), l=(D, D), ca=(s.m[i], 2*D), cs=(s.m[i], 0*D), sc=(0*D, s.m[i+1]))[m]
        return a[1]*(2*u**3-3*u*u+1)+b[1]*(3*u*u-2*u**3)+m0*h*(u**3-2*u*u+u)+m1*h*(u**3-u*u)
class Folha:
    """folha de animação de uma pessoa. col('brD', (0, (10, 0, 0, 20)), (12, (60, ...), 'd')) · o primeiro desenho não tem modo.
    corpo   lugar (x, y, z no mundo) · giro · quad (dx, dy, dz a partir de em pé) · tronco (inclina, tomba, torce)
    cabeça  cab (queixo, tomba, olhar): 0 = reta, qualquer que seja o tronco
    braço   brE, brD (frente: 0 caído, 90 na horizontal, 170 para cima, negativo para trás · lado: + afasta do corpo, - cruza na frente · roda: + dobra para dentro · dobra 5..150)
    mão     muE, muD (flexão, lado, palma) · deE, deD (cinco dedos ou nome)
    cotovelo poE, poD: para onde o cotovelo aponta (no tronco) enquanto a mão está presa
    no ar   ar 0..1 = quanto os pés largaram o chão · voE, voD (x, y, z do pé no corpo, bico em graus): z a partir da sola em pé. lugar leva o corpo pelo ar
    objeto  vara: (base x y z, ponta x y z) no corpo ou no mundo; prende(c, quadro0, quadro1, altura) gruda a mão nela"""
    BASE = dict(lugar=(0, 0, 0), giro=0., quad=(0, 0, 0), tronco=(0, 0, 0), cab=(0, 0, 0), brE=(6, 9, 8, 18), brD=(6, 9, 8, 18), muE=(0, 0, 0), muD=(0, 0, 0), deE=DEDOS['solta'], deD=DEDOS['solta'], abE=0., abD=0., poE=(-.75, .35, -.60), poD=(.75, .35, -.60), solto=0., ar=0., voE=(-.09, .05, .0, 0.), voD=(.09, .05, .0, 0.), vento=(0, 0, 0))
    def __init__(s, h, lugar=(0, 0, 0), giro=0.): s.h = h; s.C = {}; s.k0 = dict(s.BASE, lugar=lugar, giro=giro); s.pp = {}; s.ro = [(-1e9, {})]; s.pis = []; s.pr = []; s.va = None; s.larg = .078
    def col(s, nome, *K):
        L = []
        for i, k in enumerate(K):
            f, v = k[0], k[1]; v = DEDOS[v] if isinstance(v, str) else ((v,)*5 if nome[:2] == 'de' and not hasattr(v, '__len__') else v); L.append((f, v, k[2] if len(k) > 2 else 'c'))
        s.C.setdefault(nome, []).extend(L); return s
    def pes(s, c, *P):
        """P[0] = onde o pé começa ((x, y), giro); depois passos (sai, chega, (x, y), giro, altura)"""
        s.pp[c] = P; return s
    def rosto(s, *R): s.ro += [(f, r) for f, r in R]; return s
    def pisca(s, *f): s.pis += f; return s
    def fala(s, L):
        """L = [(quadro, boca ou None)] da dublagem: por cima do rosto já desenhado troca só a boca; None devolve o rosto. chamar depois de rosto() e antes de assa()"""
        or_ = lambda f: dict([r for a, r in sorted(s.ro, key=lambda k: k[0]) if a <= f+1e-6][-1]); fim = [f for f, m in L if m is None]; b = lambda f: next((m for a, m in reversed(L) if a <= f), None); N = {f: dict(or_(f), boca=b(f)) if b(f) else or_(f) for f in range(min(f for f, _ in L), max(fim)+1)}; s.ro = [(a, r) for a, r in s.ro if a not in N or a < min(N)]+list(N.items()); s.ro.sort(key=lambda k: k[0]); return s
    def vara(s, *K, pela_mao=()):
        """objeto comprido na mão: (quadro, 'corpo' ou 'mundo', base, ponta, modo). pela_mao = [(quadro0, quadro1, altura)]: nesse trecho quem faz o arco é a mão, e a base gira em volta dela"""
        s.va = K; s.vm = pela_mao; return s
    def prende(s, c, f0, f1, alt, folga=5, pol=1):
        """mão c agarrada na vara de f0 a f1. alt = metros da base, ou [(quadro, alt), ...] se a mão escorrega"""
        s.pr.append((c, f0, f1, Coluna([(f, a, 'c') for f, a in alt]) if hasattr(alt, '__len__') else Coluna([(0, alt, 'c')]), folga, pol)); return s
    # ---------- cálculo ----------
    CALC, BOLA = V((0, .050, 0)), V((0, -.105, 0))
    def _pe(s, c, f):
        """(origem do pé no mundo, giro, bico em rad, peso no chão 0..1)"""
        P = s.pp[c]; (x, y), g = P[0][:2]; a = (V((x, y, 0)), g*G)
        for p in P[1:]:
            f0, f1, (x, y), g = p[:4]; alt = p[4] if len(p) > 4 else .09; b = (V((x, y, 0)), g*G)
            if f < f0: return a[0], a[1], 0., 1.
            if f < f1:
                n = f1-f0; k = min(4.5, n*.26); q = min(3.5, n*.20); foi = min(1., (a[0]-b[0]).length/.30); sobe, desce = 52*G*foi, -20*G*foi
                if f < f0+k: u = (f-f0)/k; e = sobe*u*u*(3-2*u)*.8+sobe*.2*u; return a[0]+Rz(a[1])@(s.BOLA-Rx(e)@s.BOLA), a[1], e, 1-u
                if f > f1-q: u = (f1-f)/q; e = desce*u; return b[0]+Rz(b[1])@(s.CALC-Rx(e)@s.CALC), b[1], e, 1-u
                u = (f-f0-k)/(n-k-q); A = a[0]+Rz(a[1])@(s.BOLA-Rx(sobe)@s.BOLA); B = b[0]+Rz(b[1])@(s.CALC-Rx(desce)@s.CALC); w = u*u*(3-2*u); w = .55*w+.45*u; o = A.lerp(B, w); e = sobe+(desce-sobe)*min(1, u*1.12)**1.5 if foi > .01 else 0.; o.z += alt*math.sin(math.pi*u**.8)**1.0*(1.-.25*u); dg = ((b[1]-a[1]+math.pi) % (2*math.pi))-math.pi; gi = a[1]+dg*u*u*(3-2*u)
                R = Rz(gi)@Rx(e); lo = min((o+R@q_).z for q_ in (s.CALC+V((0, .014, 0)), s.BOLA, V((0, -.166, .018)))); o.z += max(0., .004-lo); return o, gi, e, 0.
            a = b
        return a[0], a[1], 0., 1.
    def _braco(s, c, a):
        """ângulos → (matriz no tronco). coluna -x = eixo da dobra"""
        l = -1 if c == 'E' else 1; fr, ld, ro, _ = [float(q)*G for q in a]; so = math.hypot(fr, ld); W = Rz(l*math.atan2(ld, fr)) if so > 1e-6 else Rz(0.); return W@Rx(-so)@W.transposed()@Rz(-l*ro)
    def _vara(s, f, pos, gi, L):
        """(base, ponta) no mundo"""
        K = s.va; w = []
        for q in K:
            b, t = V(q[2]), V(q[3])
            if q[1] == 'corpo': b, t = [pos+Rz(gi)@L(v) for v in (b, t)]
            w.append((q[0], b, t, q[4] if len(q) > 4 else 'c'))
        comp = (w[0][2]-w[0][1]).length; al = next((a for f0, f1, a in s.vm if f0 <= f < f1), 0.); m = Coluna([(q[0], (*(q[1]+(q[2]-q[1]).normalized()*al), *(q[2]-q[1]).normalized()), q[3]) for q in w]).em(f); d = V(m[3:]).normalized(); o = V(m[:3])-d*al; o.z = max(o.z, 0.); return o, o+d*comp
    def assa(s, n, sub=1):
        """calcula todos os desenhos de uma vez: 0..n quadros"""
        T = {k: Coluna(s.C[k]) if k in s.C else Coluna([(0, v, 'c')]) for k, v in s.k0.items()}; s.T = T; N = n*sub+1; Y = []; ab = np.zeros(N+40)
        for i in range(-20, N+20): # o quadril desce o quanto a perna precisar, com antecedência e sem degrau
            f = i/sub; pos, gi = V(T['lugar'].em(f)), T['giro'].em(f)[0]*G; q = V(T['quad'].em(f)); h = V((q.x, q.y, .885+q.z)); so = max(T['solto'].em(f)[0], T['ar'].em(f)[0]); tz = T['tronco'].em(f)[2]*G
            for j, c in enumerate('ED'):
                l = -1 if c == 'E' else 1; o, g, e, _ = s._pe(c, f); t = Rz(-gi)@(o-pos)+Rz(g-gi)@Rx(e)@V((0, .012, .075)); a = h+Rz(tz*.4)@V((l*.070, 0, -.055)); hz = math.hypot(t.x-a.x, t.y-a.y); L = .7835; alto = t.z+math.sqrt(max(0., L*L-hz*hz)); ab[i+20] = max(ab[i+20], (a.z-alto)*(1-so))
        r = int(5*sub); m = np.array([ab[max(0, i-r):i+r+1].max() for i in range(len(ab))]); k = np.hanning(2*r+3)[1:-1]; k /= k.sum(); s.ab = np.convolve(np.pad(m, r, 'edge'), k, 'valid')
        pano = np.zeros(3); vp = np.zeros(3); ant = None; va = np.zeros(3)
        for i in range(-20, N):
            f = i/sub; Q = {k: T[k].em(f) for k in T}; pos, gi = V(Q['lugar']), float(Q['giro'][0])*G; q = Q['quad']; h = V((q[0], q[1], .885+q[2]-s.ab[i+20])); inc, tom, tor = [x*G for x in Q['tronco']]; R = Matrix.Rotation(tor, 3, 'Z')@Matrix.Rotation(tom, 3, 'Y')@Matrix.Rotation(inc, 3, 'X'); L = lambda v: h+R@(v if isinstance(v, V) else V(v)); p = dict(pos=tuple(pos), giro=gi, quadril=tuple(h), inclina=inc, tomba=tom, torce=tor, queixo=Q['cab'][0]*G, cabeca=Q['cab'][1]*G, olhar=Q['cab'][2]*G)
            # pano e cabelo: única coisa que atrasa sozinha
            x = np.array(pos+Rz(gi)@L((0, 0, .45))); v = (x-ant)*30*sub if ant is not None else 0*x; ac = (v-va)*30*sub if ant is not None else 0*x; ant, va = x, v; al = np.array(Rz(-gi)@V(-.020*v-.0016*np.clip(ac, -30, 30))); dt = 1/(30*sub); w = 2*math.pi*2.0; vp = vp+dt*(w*w*(np.clip(al, -.14, .14)-pano)-2*.55*w*vp); pano = pano+dt*vp; ve = V(Q['vento']); fo_ = ve.length; p['pano'] = tuple(pano+np.array(Rz(-gi)@(ve*(1+.20*math.sin(f*.46)+.09*math.sin(f*.81+1))+V((.12, .05, .22))*fo_*math.sin(f*.60+.7))))   # vento do mundo: o pano ondula uma vez a cada 10 a 14 quadros. Mais rápido que isso, a capa pula de tamanho a cada desenho
            vr = s._vara(f, pos, gi, L) if s.va else None; s_ = Rz(-gi)
            for c in 'ED':
                l = -1 if c == 'E' else 1; A = R@s._braco(c, Q['br'+c]); om = L((l*.142, -.006, .398)); do = max(5., float(Q['br'+c][3]))*G; j = om+A@V((0, 0, -.276)); mao = j+A@(Rx(-do)@V((0, 0, -.258))); polo = A@V((0, 1, 0)); base = None; mu = Q['mu'+c]; de = Q['de'+c]
                for c_, f0, f1, alt, fo, pol in s.pr: # mão presa: a vara manda, o braço obedece
                    if c_ != c or not f0-fo < f < f1+fo: continue
                    u = min(1., (f-f0+fo)/fo, (f1+fo-f)/fo); u = u*u*(3-2*u); b, t = [s_@(z-pos) for z in vr]; d = (t-b).normalized(); al = float(alt.em(f)[0]); w_ = b-om; pe_ = -w_.dot(d); fora = (w_+d*pe_).length; g = b+d*max(al, pe_-math.sqrt(max(0., .500**2-fora**2)));   # braço não chega ali: a mão sobe pelo cabo
                    s.longe = max(getattr(s, 'longe', 0.), fora if f0 <= f <= f1 else 0.); X = d*(-l*pol); m0 = mao; polo = (polo.normalized().lerp((R@V(Q['po'+c])).normalized(), u)).normalized()
                    for _ in range(4): # a mão fecha em volta do cabo e o punho procura a linha do antebraço
                        co, _m = junta(om, g if _ == 0 else mv, .276, .258, polo); z = ((g if _ == 0 else mv)-co).normalized(); z = (z-X*z.dot(X)).normalized(); B = Matrix((X, z.cross(X), z)).transposed(); dz = ((g if _ == 0 else mv)-co).normalized(); wa = z.angle(dz, 0.)
                        if wa > .92: B = Matrix.Rotation(wa-.92, 3, z.cross(dz).normalized())@B   # punho não quebra: o cabo cruza a palma na diagonal
                        mv = g-B@V((0, -.026, .058))
                    quero = mv; ex = (junta(om, quero, .276, .258, polo)[1]-quero).length; s.solta = getattr(s, 'solta', [])+([(i, c, round(ex, 3))] if u > .98 and ex > .012 and i >= 0 else []); mao = m0.lerp(quero, u); base = (B, u); de = de+(VT(DEDOS['cabo'])-de)*u
                j, mao = junta(om, mao, .276, .258, polo); t1 = (j-om).normalized(); d = (mao-j).normalized(); ei = t1.cross(d)
                if ei.length < .06: fl = -(polo-t1*polo.dot(t1)).normalized(); ei = t1.cross(fl)   # braço quase reto: vale para onde o cotovelo aponta
                ei.normalize(); la = (ei-d*ei.dot(d)).normalized(); B0 = Matrix((la, -la.cross(d), d)).transposed()@Rz(mu[2]*G)@Rx(mu[0]*G)@Matrix.Rotation(mu[1]*G, 3, 'Y')
                if base: B0 = B0.to_quaternion().slerp(base[0].to_quaternion(), base[1]).to_matrix()
                p['mao'+c], p['cot'+c], p['eixo'+c], p['base'+c], p['dedos'+c], p['abre'+c] = tuple(mao), tuple(R.transposed()@polo), ei, B0, tuple(float(x) for x in de), float(Q['ab'+c][0]); p['_cot'+c] = j; p['_om'+c] = om
                o, g, e, pe = s._pe(c, f); w_ = s_@(o-pos); no_ar = float(Q['ar'][0]); vo = Q['vo'+c]; w_, e, pe, g = (w_.lerp(V(vo[:3]), no_ar), e+(vo[3]*G-e)*no_ar, pe if no_ar < .01 else 0., g+(gi+l*.18-g)*no_ar) if no_ar > 0 else (w_, e, pe, g); p['pe'+c], p['virap'+c], p['bico'+c], p['_chao'+c] = tuple(w_), g-gi, e, pe; p['eixoP'+c] = Rz((g-gi)*.5+tor*.2)@V((-1, 0, 0))
            p['_vara'] = vr; ro = dict([r for a, r in s.ro if a <= f+1e-6][-1])
            for q_ in s.pis:
                if -1 <= f-q_ < 4: ro['olho'] = min(ro.get('olho', 1.), (.55, .1, .1, .1, .5)[int(f-q_+1)]); ro['modo'] = 'pisca' if 0 <= f-q_ < 3 else ro.get('modo', '')
            p['rosto'] = ro
            if i >= 0: Y.append(p)
        s.Y = Y; s.sub = sub; return s
    def pose(s, i, **mais):
        p = {k: v for k, v in s.Y[i].items() if k[0] != '_'}; p.update(mais); s.h.pose(**p); s.vr = s.Y[i]['_vara']; return s.h
    # ---------- prova ----------
    def mede(s, nome='', cala=False):
        """defeitos que o olho chama de bugado. devolve lista (quadro, parte, defeito, valor)"""
        Y = s.Y; F = []; W = lambda p, v: np.array(V(p['pos'])+Rz(p['giro'])@V(v)); k = s.sub; tr = {}
        for c in 'ED':
            for n, q in (('mão', 'mao'), ('cotovelo', '_cot'), ('pé', 'pe')): tr[n+c] = np.array([W(p, p[q+c]) for p in Y])
        tr['quadril'] = np.array([W(p, p['quadril']) for p in Y]); tr['cabeça'] = np.array([W(p, V(p['quadril'])+Matrix.Rotation(p['tomba'], 3, 'Y')@Matrix.Rotation(p['inclina'], 3, 'X')@V((0, 0, .7))) for p in Y]); s.tr = tr
        if Y[0].get('_vara'): tr['vara base'] = np.array([p['_vara'][0][:] for p in Y]); tr['vara ponta'] = np.array([p['_vara'][1][:] for p in Y])
        for n, x in tr.items(): # tranco: o quadro foge da curva dos vizinhos dos dois lados
            v = np.diff(x, axis=0)*k; a = np.linalg.norm(np.diff(v, axis=0), axis=1); lim_ = dict(quadril=.030, cabeça=.045).get(n, .115)
            for i in range(1, len(a)-1):
                if a[i] > lim_ and a[i] > 2.2*max(a[i-1], a[i+1]): F.append((i+1, n, 'tranco', round(float(a[i]), 3)))
        for c in 'ED':
            e = np.array([p['eixo'+c] for p in Y]); b = [p['base'+c].to_quaternion() for p in Y]
            for i in range(1, len(Y)):
                g = math.degrees(math.acos(max(-1, min(1, float(e[i]@e[i-1])))))*k; q = math.degrees(b[i].rotation_difference(b[i-1]).angle); q = min(q, 360-q)*k
                if g > 34: F.append((i, 'cotovelo'+c, 'vira', round(g)))
                if q > 65: F.append((i, 'mão'+c, 'gira de repente', round(q)))
                o, o1 = tr['pé'+c][i], tr['pé'+c][i-1]
                if Y[i]['_chao'+c] == 1 and Y[i-1]['_chao'+c] == 1 and np.linalg.norm(o-o1) > .002: F.append((i, 'pé'+c, 'escorrega', round(float(np.linalg.norm(o-o1)), 4)))
            for i, p in enumerate(Y):
                R = Matrix.Rotation(p['torce'], 3, 'Z')@Matrix.Rotation(p['tomba'], 3, 'Y')@Matrix.Rotation(p['inclina'], 3, 'X')
                for n, q in (('mão', p['mao'+c]), ('cotovelo', p['_cot'+c])):
                    t = R.transposed()@(V(q)-V(p['quadril'])); r = 1.12 if n == 'mão' else 1.
                    if -.05 < t.z < .43 and (t.x/(.158*r))**2+(t.y/(.092*r+(.03 if n == 'mão' else 0)))**2 < 1: F.append((i, n+c, 'dentro do corpo', round((t.x/.158)**2+(t.y/.092)**2, 2)))
                d = (V(p['mao'+c])-V(p['_cot'+c])).normalized(); w = math.degrees(math.acos(max(-1, min(1, d.dot(p['base'+c]@V((0, 0, 1)))))))
                if w > 72: F.append((i, 'punho'+c, 'dobrado demais', round(w)))
        F += [(i, 'mão'+c, 'longe do cabo', v) for i, c, v in getattr(s, 'solta', [])]
        if not cala:
            print(nome, 'defeitos:', len(F)); J = {}
            for f, n, d, v in F: J.setdefault((n, d), []).append((f, v))
            for (n, d), L in J.items(): print('  ', n, d, len(L), 'x · quadros', [l[0] for l in L][:14], '· pior', max(l[1] for l in L))
        return F
class FolhaBicho:
    """folha de animação do dragão: cada osso é uma coluna, em graus. A onda do pescoço e do rabo é desenhada: o osso seguinte chega depois.
    corpo: pos, giro, parado (quadro da pose de base), bate (peso, quadro da asa), olhos, some · ossos: c0 c1 c2 bacia p0 p1 p2 p3 cab queixo r0 r3 r6 asaE asaD dobE dobD braE braD antE antD"""
    OSSOS = 'c0 c1 c2 bacia p0 p1 p2 p3 cab queixo r0 r3 r6 asaE asaD dobE dobD braE braD antE antD'.split()
    def __init__(s, d, pos=(0, 0, 0), giro=0., parado=40., fixo={}): s.fixo = fixo; s.crava = None; s.d = d; s.C = {}; s.k0 = dict({o: (0, 0, 0) for o in s.OSSOS}, pos=pos, giro=giro, parado=parado, bate=(0, 20.), olhos=1., some=0.)
    def col(s, nome, *K): s.C.setdefault(nome, []).extend([(k[0], k[1], k[2] if len(k) > 2 else 'c') for k in K]); return s
    def onda(s, nomes, atraso, *K, cresce=1.):
        """o mesmo desenho passando de osso em osso: cada um começa 'atraso' quadros depois do anterior"""
        for i, n in enumerate(nomes): s.col(n, *[(k[0]+atraso*i, tuple(v*cresce**i for v in k[1]), *k[2:]) for k in K])
        return s
    def assa(s, n): s.T = {k: Coluna(s.C[k]) if k in s.C else Coluna([(0, v, 'c')]) for k, v in s.k0.items()}; s.N = n; return s
    def em(s, f):
        q = {k: s.T[k].em(f) for k in s.T}; b, qa = q['bate']; k = dict(pos=tuple(float(v) for v in q['pos']), giro=float(q['giro'][0])*G, acao='Idle Stand', quadro=float(q['parado'][0]), osso={o: tuple(float(v)*G for v in q[o]) for o in s.OSSOS if np.abs(q[o]).max() > .05}, some=max(0., float(q['some'][0])), olhos=max(0., float(q['olhos'][0])))
        k['osso'].update(s.fixo); k['crava'] = s.crava
        if b > .01: k['asas'] = ('Fly', float(qa), min(1., float(b)))
        return k
    def pose(s, f, **mais): k = s.em(f); k.update(mais); return s.d.pose(**k)
    def planta(s, patas):
        """patas = [(ombro, cotovelo, punho), …]: guarda onde a pata está na pose desenhada (quadro 0) e a mantém ali. O corpo vai e vem, o braço dobra sozinho"""
        s.crava = None; k = s.em(0); s.d.pose(**k); bpy.context.view_layer.update(); W = s.d.arm.matrix_world; P = {b.name: W@b.matrix for b in s.d.arm.pose.bones}; s.guarda = [(o, c, p, P[c].translation.copy(), {n: P[n].copy() for n in s.d.sub[p]}) for o, c, p in patas]
        def crava(d, M, W):
            I = W.inverted()
            for o, c, p, cot, G_ in s.guarda:
                O, C, Q = M[o].translation.copy(), M[c].translation.copy(), M[p].translation.copy(); T = I@G_[p].translation; a, b = (C-O).length, (Q-C).length; e = T-O; D = min(e.length, (a+b)*.998); e.normalize(); x = (a*a-b*b+D*D)/(2*D); h = math.sqrt(max(0., a*a-x*x)); po = (I@cot)-O; po = (po-e*po.dot(e)).normalized(); K = O+e*x+po*h
                R = (C-O).rotation_difference(K-O).to_matrix().to_4x4(); X = Matrix.Translation(O)@R@Matrix.Translation(-O)
                for n in d.sub[o]: M[n] = X@M[n]
                C2, Q2 = M[c].translation.copy(), M[p].translation.copy(); R = (Q2-C2).rotation_difference(O+e*D-C2).to_matrix().to_4x4(); X = Matrix.Translation(C2)@R@Matrix.Translation(-C2)
                for n in d.sub[c]: M[n] = X@M[n]
                for n, g in G_.items(): M[n] = I@g
        s.crava = crava; return s
