"""MOTOR DE LUTA: movimento contínuo, sem parar em cada pose.
1. Cada canal passa pelas chaves com VELOCIDADE (curva cúbica), em vez de frear em todas. É isso que tira a dureza.
2. Cadeia do golpe: pé, quadril, tronco, ombro e só então a mão. Cada parte tem o próprio atraso.
3. Pé de apoio pregado no MUNDO; o corpo viaja por cima dele. Passo é arco, com giro no fim.
4. Golpe e bloqueio têm ALVO no corpo do outro: a mão chega no ponto certo, no quadro certo.
5. Quem apanha responde com mola: cabeça primeiro, depois tronco, depois quadril; passa do ponto e volta.
Medidas locais do personagem: x = lado, -y = frente, z = altura."""
import math, numpy as np
from base import *; from modelo import PADRAO, R as RAIO; from movimento import MAO, respira, corre, mist
VAZ = lambda *a: np.array(a, float)
ATR = dict(quadril=0, torce=.6, inclina=.8, tomba=.8, queixo=1.4, cabeca=1.6, olhar=.4, maoE=1.2, maoD=1.2, cotE=1., cotD=1., punhoE=1.8, punhoD=1.8, palmaE=1.2, palmaD=1.2, dedosE=.5, dedosD=.5, vira=0., lugar=0.)
def trilho(K, f):
    """K = [(quadro, valor)], cúbica monótona por componente: atravessa as chaves do meio em movimento, só para nos extremos"""
    if f <= K[0][0]: return K[0][1]
    if f >= K[-1][0]: return K[-1][1]
    i = max(j for j, k in enumerate(K) if k[0] <= f); h = K[i+1][0]-K[i][0]; u = (f-K[i][0])/h
    def inc(j):
        if j <= 0 or j >= len(K)-1: return 0*K[j][1]
        h0, h1 = K[j][0]-K[j-1][0], K[j+1][0]-K[j][0]; d0, d1 = (K[j][1]-K[j-1][1])/h0, (K[j+1][1]-K[j][1])/h1; w0, w1 = 2*h1+h0, h1+2*h0
        with np.errstate(all='ignore'): m = (w0+w1)/(w0/d0+w1/d1)
        return np.where(d0*d1 > 1e-12, np.nan_to_num(m), 0.)
    a, b = K[i][1], K[i+1][1]; return (2*u**3-3*u*u+1)*a+(u**3-2*u*u+u)*h*inc(i)+(3*u*u-2*u**3)*b+(u**3-u*u)*h*inc(i+1)
class Lutador:
    def __init__(s, nome, lugar, guarda, lado=1):
        s.nome = nome; s.corrida = None; s.K = {}; s.passos = {'E': [], 'D': []}; s.alvos = []; s.levas = []; s.caras = [(-99, {})]; s.G = guarda; s.ar = []
        for c, v in guarda.items(): s.K[c] = [(-30, np.atleast_1d(np.array(v, float)))]
        s.K['lugar'] = [(-30, VAZ(*lugar))]; s.K['vira'] = [(-30, VAZ(0.))]
    def em(s, f, **c):
        """chave: quem não é citado continua no próprio caminho"""
        for k, v in c.items(): v = s.G[k] if isinstance(v, str) and v == 'guarda' else v; s.K[k].append((f, np.atleast_1d(np.array(v, float))))
        return s
    def segura(s, f, *cs):
        """crava o valor atual do canal em f, para o próximo movimento nascer dali"""
        for c in cs: s.K[c].append((f, s.K[c][-1][1]))
        return s
    def passo(s, c, a, b, frente, lado, alto=.07, vira=None): s.passos[c].append((a, b, frente, lado, alto, vira)); return s
    def alvo(s, membro, f, ponto, antes=3, fica=1, depois=6): s.alvos.append((membro, f, ponto, antes, fica, depois)); return s
    def soco(s, c, f, carga=4, alto=1.42, forca=1., alvo=None, volta=5, **mais):
        """golpe reto da mão c com contato em f. Em série, use carga=0: a volta de um lado já é a carga do outro"""
        g = 1 if c == 'E' else -1; m = 'mao'+c
        if carga: s.em(f-carga, **{'torce': -.40*g*forca+.1, m: (-g*.15, -.12, 1.26), 'inclina': .14})
        s.em(f, **{'torce': .82*g*forca, 'inclina': .27, 'quadril': (0, -.06, .775), m: (-g*.02, -.82, alto), 'palma'+c: -.2*g, 'cot'+c: (-g*.7, .1, -.7), **mais}).em(f+volta, **{m: 'guarda', 'palma'+c: 'guarda', 'cot'+c: 'guarda'})
        if alvo: s.alvo(m, f, alvo, 3, 1, 4)
        return s
    def apara(s, c, f, dor=1.):
        """antebraço c sobe no caminho do golpe e cede um pouco"""
        g = 1 if c == 'E' else -1; m = 'mao'+c; return s.em(f-4, **{m: 'guarda'}).em(f, **{m: (-g*.11, -.29, 1.45), 'cot'+c: (-g*.8, -.3, -1), 'inclina': .10}).em(f+6, **{m: 'guarda', 'cot'+c: 'guarda', 'inclina': .16}).leva(f, (-.03, 0, .06*g*dor), (-.05*dor, 0, .06*g*dor), (0, .012*dor, -.004))
    def leva(s, f, cab=(0, 0, 0), tronco=(0, 0, 0), quadril=(0, 0, 0)): s.levas.append((f, np.array(cab, float), np.array(tronco, float), np.array(quadril, float))); return s
    def cara(s, f, **r): s.caras.append((f, r)); return s
def Rz(a): return Matrix.Rotation(a, 3, 'Z')
class Luta:
    chao = staticmethod(lambda x, y: 0.)
    def __init__(s, a, b, n):
        s.L = (a, b); s.n = n; a.outro, b.outro = b, a
        for l in s.L:
            l.K = {c: [(f, v) for f, v in sorted(dict(k).items())] for c, k in l.K.items()}
            l.passos = {c: sorted(p) for c, p in l.passos.items()}; l.caras.sort(key=lambda x: x[0])
        for l in s.L: l.giros = s._giros(l)
        s.P = {a.nome: [], b.nome: []}; s._roda()
    def lugar(s, l, f): return V(trilho(l.K['lugar'], f))
    def _giros(s, l):
        """o corpo encara o outro, com um pouco de atraso, mais o giro próprio do golpe"""
        G = []; g = None
        for f in range(-30, s.n+4):
            d = s.lugar(l.outro, f)-s.lugar(l, f); q = math.atan2(d.x, -d.y)
            g = q if g is None else g+(((q-g+math.pi) % (2*math.pi))-math.pi)*.30; G.append(g)
        return G
    def giro(s, l, f): f = lim(f, -30, s.n+2)+30; i = int(f); return mix(l.giros[i], l.giros[min(i+1, len(l.giros)-1)], f-i)+float(trilho(l.K['vira'], f-30)[0])
    def pe(s, l, c, f):
        """onde o pé está no mundo: plantado, ou viajando em arco"""
        sg = -1 if c == 'E' else 1
        def planta(p): q = s.lugar(l, p[1]); g = s.giro(l, p[1]); q = q+Rz(g)@V((p[3], -p[2], 0)); return V((q.x, q.y, s.chao(q.x, q.y))), g+(p[5] if p[5] is not None else sg*.35)
        P = l.passos[c]; i = max([j for j, p in enumerate(P) if p[0] <= f], default=0); p = P[i]; w, a = planta(p)
        if f >= p[1] or i == 0: return w, a, 0.
        w0, a0 = planta(P[i-1]); u = (f-p[0])/(p[1]-p[0]); e = u*u*(3-2*u); da = ((a-a0+math.pi) % (2*math.pi))-math.pi; q = w0.lerp(w, e); q.z += p[4]*math.sin(math.pi*u)**.9; return q, a0+da*e, .55*math.sin(math.pi*min(1, u*1.35)) if u < .74 else -.22*math.sin(math.pi*(u-.74)/.26)
    def junta(s, l, q, onde):
        """ponto do corpo no mundo, a partir da pose já pronta. onde = cabeca, queixo, peito, barriga, maoE, maoD, ombro"""
        h = V(q['quadril']); Q = Matrix.Rotation(q['torce'], 3, 'Z')@Matrix.Rotation(q['tomba'], 3, 'Y')@Matrix.Rotation(q['inclina'], 3, 'X'); T = lambda v: V(q['pos'])+Rz(q['giro'])@v
        if onde.startswith('mao'): return T(V(q[onde]))
        if onde.startswith('ante'): c = onde[-1]; l_ = -1 if c == 'E' else 1; o = h+Q@V((l_*.142, -.006, .398)); j, m = junta(o, V(q['mao'+c]), .276, .258, Q@V(q['cot'+c])); return T(m.lerp(j, .35))
        z = dict(cabeca=(0, -.012, .67), queixo=(0, -.10, .56), peito=(0, -.085, .32), barriga=(0, -.085, .13), costas=(0, .06, .3))[onde]; return T(h+Q@V(z))
    def _crua(s, l, f):
        g = lambda c: trilho(l.K[c], f-ATR.get(c, 0)); p = dict(PADRAO)
        for c in l.G: v = g(c); p[c] = float(v[0]) if len(v) == 1 else tuple(float(x) for x in v)
        o_ = s.lugar(l, f); p['pos'] = (o_.x, o_.y, o_.z+s.chao(o_.x, o_.y)); p['giro'] = s.giro(l, f); Ri = Rz(-p['giro'])
        # quique da guarda: o peso vai de um pé para o outro
        t = f*.32+(0 if l is s.L[0] else 1.9); q = p['quadril']; p['quadril'] = (q[0]+.010*math.sin(t*.5), q[1]+.014*math.sin(t*.5+.6), q[2]+.013*math.sin(t)-.006)
        for c in 'ED': m = p['mao'+c]; p['mao'+c] = (m[0]+.006*math.sin(t*.5+1), m[1]+.009*math.sin(t+.9), m[2]+.012*math.sin(t+.5))
        for c in 'ED': w, a, e = s.pe(l, c, f); p['pe'+c] = tuple(Ri@(w-V(p['pos']))); p['virap'+c] = a-p['giro']; p['bico'+c] = e
        p['rosto'] = [r for a, r in l.caras if a <= f][-1]
        if l.corrida and f < l.corrida[0]: # entra correndo com o ciclo aprovado e emenda no golpe
            q = corre(f+l.corrida[1], rosto=p['rosto'], camera=0.); w = suave((f-l.corrida[0]+5)/5)
            for k in q:
                if k in p and k not in ('rosto', 'pos', 'giro', 'aponta', 'pano'): p[k] = mist(q[k], p[k], w)
        return p
    def _roda(s):
        M = {l.nome: [np.zeros(3) for _ in range(6)] for l in s.L}; ant = {}
        for f in range(-20, s.n+2):
            cru = {l.nome: s._crua(l, f) for l in s.L}
            for l in s.L: # molas de quem apanhou
                p = cru[l.nome]; m = M[l.nome]
                for fi, a, b, c in l.levas:
                    for at, i, v in ((0, 0, a), (1, 1, b), (1, 2, c)):
                        if f == fi+at: m[3+i] = m[3+i]+v
                for i, (k, am) in enumerate(((.20, .74), (.15, .74), (.13, .76))): m[3+i] = (m[3+i]-m[i]*k)*am; m[i] = m[i]+m[3+i]
                p['queixo'] += float(m[0][0]); p['cabeca'] += float(m[0][1]); p['olhar'] += float(m[0][2]); p['inclina'] += float(m[1][0]); p['tomba'] += float(m[1][1]); p['torce'] += float(m[1][2]); q = p['quadril']; p['quadril'] = tuple(float(x) for x in np.array(q)+m[2])
            for rodada in (0, 1): # alvo depende do outro já posto
                for l in s.L:
                    p = cru[l.nome]; o = cru[l.outro.nome]; Ri = Rz(-p['giro'])
                    for mb, fc, ponto, an, fi, de in l.alvos:
                        if not fc-an < f < fc+fi+de: continue
                        w = ((f-fc+an)/an)**1.6 if f < fc else 1. if f <= fc+fi else 1-suave((f-fc-fi)/de); quem, onde, des = (ponto+((0, 0, 0),))[:3]
                        if (quem == 'chao') : t = V(onde)
                        else: b, q = (l.outro, o) if quem == 'outro' else (l, p); t = s.junta(b, q, onde)+Rz(q['giro'])@V(des)
                        loc = Ri@(t-V(p['pos'])); k = {'E': 'E', 'D': 'D'}[mb[-1]]
                        if rodada == 0 and (mb, fc) not in p.setdefault('_base', {}): p['_base'][(mb, fc)] = V(p[mb])
                        p[mb] = tuple(p['_base'][(mb, fc)].lerp(loc, w))
            for l in s.L:
                p = cru[l.nome]; p.pop('_base', None)
                for c in 'ED': # tornozelo não passa do comprimento da perna: o calcanhar sobe
                    h = V(p['quadril'])+V(((-1 if c == 'E' else 1)*.07, 0, -.055)); t = V(p['pe'+c]); d = (t+V((0, .012, .075))-h); fa = d.length-.775
                    if fa > 0 and t.z+p['pos'][2]-s.chao(p['pos'][0], p['pos'][1]) < .05: p['bico'+c] = max(p['bico'+c], min(1.0, fa*7))
                if f >= 0: s.P[l.nome].append(p)
    def pose(s, l, t):
        """pose em tempo quebrado (câmera lenta, congelada)"""
        P = s.P[l.nome]; t = lim(t, 0, len(P)-1.001); i = int(t); u = t-i; a, b = P[i], P[i+1]; r = {}
        for k in a:
            if k in ('rosto', 'aponta'): r[k] = (a if u < .5 else b)[k]
            elif hasattr(a[k], '__len__') or hasattr(b[k], '__len__'): r[k] = tuple(float(x) for x in mist(a[k], b[k], u))
            else: r[k] = mix(float(a[k]), float(b[k]), u)
        return r
