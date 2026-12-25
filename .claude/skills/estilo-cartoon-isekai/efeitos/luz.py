"""LUZ QUE FAZ SOMBRA DA PRÓPRIA COR. Usa forma.npz (posição 3D e normal de cada ponto do cenário).
Cada foco clareia o cenário com a cor dele e, onde um corpo ou tronco tapa, deixa a sombra tingida nessa mesma cor."""
import numpy as np, cv2
def tom(c, k=.10): c = np.asarray(c, np.float32); q = (c/c.max())**1.7; return q*k            # versão escura e saturada da cor da luz
class Mundo:
    def __init__(s, arq, cam, lente, W=720, H=1280):
        z = np.load(arq); s.W, s.H, s.cam, s.k = W, H, np.array(cam), lente/24*H; s.P = np.nan_to_num(z['P'], nan=99.); s.vale = np.isfinite(z['P'][..., 0]).astype(np.float32); s.N = z['N']; s.arv = z['arv']; ch = (s.P[..., 2] < .32)&(s.vale > 0); zc = cv2.GaussianBlur(np.where(ch, s.P[..., 2], 0).astype(np.float32), (0, 0), 9)/(cv2.GaussianBlur(ch.astype(np.float32), (0, 0), 9)+1e-3); s.Ps = s.P.copy(); s.Ps[..., 2] = np.where(ch, zc*.6, s.P[..., 2]); s.ch = ch; v = s.cam-s.P; s.N = np.where((np.sum(s.N*v, -1) < 0)[..., None], -s.N, s.N).astype(np.float32)
    def mundo(s, p, y): d = y-s.cam[1]; return np.array([s.cam[0]+(p[0]-s.W/2)/s.k*d, y, s.cam[2]-(p[1]-s.H/2)/s.k*d])
    def sombra(s, L, corpos, tronco=True):
        """0..1: quanto de cada ponto do cenário está tapado da luz L. corpos = [(alfa meia resolução, borrado, x, y do eixo)]"""
        P = s.Ps; v = L-P; sh = np.zeros(P.shape[:2], np.float32); v = np.where(np.abs(v) < 1e-5, 1e-5, v)
        for alfa, mole, ax, ay in corpos:
            e = np.array([L[0]-ax, L[1]-ay]); q = np.hypot(*e)
            if q < .10: continue
            e /= q; tg = np.array([-e[1], e[0]]); tg = tg if tg[0] >= 0 else -tg; de = v[..., 0]*e[0]+v[..., 1]*e[1]; t = ((ax-P[..., 0])*e[0]+(ay-P[..., 1])*e[1])/np.where(np.abs(de) < 1e-4, 1e-4, de); ok = (t > 0) & (t < 1); hx_ = P+t[..., None]*v; lado = (hx_[..., 0]-ax)*tg[0]+(hx_[..., 1]-ay)*tg[1]; dist = ay-s.cam[1]; sx = (s.W/2+(ax+lado-s.cam[0])/dist*s.k)/2; sy = (s.H/2-(hx_[..., 2]-s.cam[2])/dist*s.k)/2
            m = [cv2.remap(a, sx.astype(np.float32), sy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT) for a in (alfa, mole)]; b = np.clip(t*1.1-.15, 0, .8); sh = np.maximum(sh, (m[0]*(1-b)+m[1]*b)*ok)
        if tronco:
            a, b = v[..., 0], v[..., 1]; l2 = a*a+b*b+1e-6
            for x, y, r in s.arv:
                if np.hypot(x-L[0], y-L[1]) > 9: continue
                dx, dy = x-P[..., 0], y-P[..., 1]; t = (dx*a+dy*b)/l2; d = np.abs(dx*b-dy*a)/np.sqrt(l2); sh = np.maximum(sh, np.clip((r*1.05-d)/(.05+.10*np.clip(t, 0, 1))+.5, 0, 1)*((t > .03) & (t < 1) & (np.hypot(dx, dy) > r*1.35)))
        return sh*s.vale
    def acende(s, im, focos, corpos, fundo_y, forca=1.):
        """focos = [(ponto na tela, cor, força, raio em px)]; fundo_y(ponto) = profundidade do foco no mundo"""
        lit = np.zeros((*s.P.shape[:2], 3), np.float32); esc = np.zeros_like(s.vale); cor = np.zeros_like(lit); F = sorted(focos, key=lambda z: -z[2])[:3]
        for p, c, f, r in F:
            if f < .03: continue
            y = fundo_y(p); L = s.mundo(p, y); Ls = L.copy(); Ls[2] = max(L[2], 2.7 if y > 1.8 else 2.05); L[2] = max(L[2], .5); R = r/s.k*(y-s.cam[1])*2.3; v = L-s.P; d = np.sqrt((v**2).sum(-1)); at = np.exp(-(d/R)**1.5)*f; lam = np.clip((s.N*v).sum(-1)/d, 0, 1)*.5+.5; sh = s.sombra(Ls, corpos); lit += ((at*lam*(1-.92*sh))[..., None]*c*s.vale[..., None]); w = np.clip(np.exp(-(d/(R*1.7))**2)*f*1.9, 0, 1)*sh*np.where(s.ch, 1, .6); cor = np.where((w > esc)[..., None], tom(c), cor); esc = np.maximum(esc, w)
        g = lambda x: cv2.resize(x.astype(np.float32), (s.W, s.H), interpolation=cv2.INTER_LINEAR); lit, esc = g(lit), g(esc)[..., None]*.86; cor = g(cv2.GaussianBlur(cor*(np.ones_like(cor)), (0, 0), 1.))
        ar = np.zeros_like(im) # brilho do ar em volta da fonte
        yy, xx = np.mgrid[0:s.H, 0:s.W].astype(np.float32)
        for (x, y), c, f, r in F: ar += (np.exp(-(((xx-x)/r)**2+((yy-y)/r)**2)*1.5)*f)[..., None]*c
        im = im*(1+lit*12.*forca+ar*.7)+lit*.055+ar*.035; return im*(1-esc)+(im*(.05+cor*1.6)+cor*.30)*esc
    def lua(s, im, L, corpos, c, peso):
        sh = cv2.GaussianBlur(s.sombra(np.array(L), corpos, False), (0, 0), 1.)*peso; sh = cv2.resize(sh, (s.W, s.H))[..., None]; return im*(1-sh)+(im*.25+tom(c, .020))*sh
def corpo(cor, a, focos, forca=1., grosso=26., mole=.10):
    """volume no personagem: lado virado para a luz ganha a cor; o lado oposto cai em sombra da mesma cor, com borda de desenho"""
    if not focos: return cor
    H, W = a.shape; b = cv2.GaussianBlur(a, (0, 0), grosso); gx, gy = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3); m = np.sqrt(gx*gx+gy*gy)+1e-5; k = np.clip(m/(.055*26/grosso), 0, 1); nx, ny = -gx/m*k, -gy/m*k; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); som = np.zeros((H, W), np.float32); ct = np.zeros(3, np.float32); soma = 0.
    for (x, y), c, f, r in sorted(focos, key=lambda z: -z[2])[:2]:
        vx, vy = x-xx, y-yy; d = np.sqrt(vx*vx+vy*vy)+20; l = (nx*vx+ny*vy)/d; at = np.exp(-(d/(r*1.6))**2)*f; cor = cor*(1+(at*np.clip(.30+l, 0, 1.2)*2.0*forca)[..., None]*c)+(at*np.clip(l-.2, 0, 1)*.10*forca)[..., None]*c; som = np.maximum(som, np.clip((-l-.16)/mole, 0, 1)*np.clip(np.exp(-(d/(r*2.6))**2)*f*1.4, 0, 1)); ct += tom(c, .10)*f; soma += f
    som = (cv2.GaussianBlur(som, (0, 0), 1.2)*.72)[..., None]; return cor*(1-som)+(cor*.34+ct/max(soma, 1e-3)*.8)*som
