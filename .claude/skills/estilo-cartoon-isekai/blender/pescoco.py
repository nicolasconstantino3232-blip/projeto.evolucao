"""PESCOÇO POR ALVO: diz onde a boca tem que chegar e para onde ela olha; sai o ângulo de cada osso do pescoço.
Conta pura (sem o Blender redesenhar): serve para mordida, varrida e sopro caírem no ponto exato do golpe."""
from base import *; import numpy as np, math; from scipy.optimize import least_squares
G = math.pi/180; OSS = ('p0', 'p1', 'p2', 'p3', 'cab')
class Pescoco:
    def __init__(s, d, pos, giro, esc, fixo, parado=40.):
        # a matriz de base (W0) leva a escala junto: quem crava pata conta com ela
        s.d, s.pos, s.giro, s.esc, s.fixo = d, V(pos), giro*G, esc, fixo; d.esc = esc; d.raiz.scale = (esc,)*3; d._ossos(); hasattr(d, 'rest_asa') or d._marca_asa(); s.B = dict(d._le('Idle Stand', parado)); s.Mz = Matrix.Rotation(s.giro, 3, 'Z')
        import dragao as DR; s.OS = DR.OS; L = [n for n in d.ordem if n == s.OS['cab'] or s.OS['cab'] in d.sub[n]]; s.cad = L+[s.OS['queixo']]; s.e = esc/4.4
    def mundo(s, M, pos=None): return Matrix.Translation(V(pos) if pos is not None else s.pos)@s.Mz.to_4x4()@s.d.W0@M
    def ossos(s, ang, extra={}, pos=None):
        """ang = 10 números (x e z de p0 p1 p2 p3 cab), em graus → matriz no mundo de cada osso da cadeia"""
        d = s.d; os_ = {k: (ang[2*i]*G, 0., ang[2*i+1]*G) for i, k in enumerate(OSS)}; os_.update({k: tuple(x*G for x in v) for k, v in extra.items()}); M = {}
        for n in s.cad: p = d.pai[n]; M[n] = (d.rest[n] if p is None else M[p]@d.rel[n])@s.B[n]
        for n in d.ordem:
            k = next((q for q in os_ if s.OS[q] == n), None)
            if k is None or n not in M: continue
            h = M[n].translation.copy(); X = Matrix.Translation(h)@(d.R0.inverted()@Euler(os_[k]).to_matrix()@d.R0).to_4x4()@Matrix.Translation(-h)
            for c in d.sub[n]:
                if c in M: M[c] = X@M[c]
        return {n: s.mundo(m, pos) for n, m in M.items()}
    def boca(s, ang, extra={}, pos=None):
        """(ponta da boca, para onde o focinho aponta)"""
        W = s.ossos(ang, extra, pos); m = W[s.OS['cab']]; r = m.to_3x3().normalized(); return m.translation+r@V((0, 1.02, .08))*s.e, r@V((0, 1, 0))
    def alvo(s, p, rumo, base, extra={}, pos=None, solto=.012):
        """p = onde a boca chega; rumo = (giro, sobe) em graus: 0,0 = para -Y na horizontal, giro + = para +X, sobe - = para baixo. base = 10 ângulos de partida"""
        p = V(p); g, e = rumo[0]*G, rumo[1]*G; dr = V((math.sin(g)*math.cos(e), -math.cos(g)*math.cos(e), math.sin(e))); b = np.array(base, float); w = np.array([1, 1, 1, 1, 1, 1, 1, 1, .7, .7])
        def f(a): q, r = s.boca(a, extra, pos); return np.concatenate([(np.array(q-p))*3., (np.array(r-dr))*.9, (a-b)*w*solto*.35, np.maximum(0, np.abs(a)-np.array([95, 60, 60, 60, 55, 60, 60, 60, 100, 60]))*.05])
        J = lambda a: np.stack([(f(a+h)-f(a-h))/1.6 for h in np.eye(10)*.8], 1)   # matrizes em precisão simples: passo de derivada grande
        r = min((least_squares(f, b_, J, max_nfev=80) for b_ in (b, b*.6+np.array([20, g*30, 5, g*20, 0, 0, -10, 0, -30, 0]))), key=lambda q: q.cost); q, u = s.boca(r.x, extra, pos); return r.x, (q-p).length, math.degrees(u.angle(dr))
