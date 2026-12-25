"""FOGO, FUMAÇA E AURA POR SIMULAÇÃO DE FLUIDO (2D, numpy + OpenCV), pintados em tons de desenho.
sim = Fluido(W, H); a cada passo: sim.fonte(mascara, calor, fumaca, vel), sim.sopro(mascara, forca) e sim.passo(); depois pinta_fogo(tela, sim.T, sim.D)"""
import numpy as np, cv2
from poderes import hx, FOGO, LUZ, GELO, RAIO
class Fluido:
    def __init__(s, W, H, esfria=.965, sobe=.055, redemoinho=.34, some=.985, arrasto=.992, sem=0):
        s.W, s.H = W, H; z = lambda: np.zeros((H, W), np.float32); s.u, s.v, s.T, s.D, s.S = z(), z(), z(), z(), z(); s.esfria, s.sobe, s.red, s.some, s.arr = esfria, sobe, redemoinho, some, arrasto
        s.yy, s.xx = np.mgrid[0:H, 0:W].astype(np.float32); kx = np.fft.rfftfreq(W)*2*np.pi; ky = np.fft.fftfreq(H)*2*np.pi; s.k2 = 2*np.cos(kx)[None]+2*np.cos(ky)[:, None]-4; s.k2[0, 0] = 1; s.g = np.random.default_rng(sem); b = 14; e = lambda n: np.clip(np.minimum(np.arange(n), np.arange(n)[::-1])/b, 0, 1); s.borda = (e(H)[:, None]*e(W)[None]).astype(np.float32)
    def disco(s, c, r, mole=.35): d = np.hypot(s.xx-c[0], s.yy-c[1])/max(r, .5); return np.clip((1-d)/mole+.5, 0, 1)*(d < 1.4)
    def ruido(s, esc, forca=1.): n = cv2.resize(s.g.normal(0, 1, (s.H//esc+3, s.W//esc+3)).astype(np.float32), (s.W, s.H), interpolation=cv2.INTER_CUBIC); return n*forca
    def fonte(s, m, calor=1., fumaca=.0, vel=None, mist=1.):
        m = m.astype(np.float32); s.T = np.maximum(s.T, m*calor); s.D = np.maximum(s.D, m*fumaca)
        if vel is not None: k = m*mist; s.u = s.u*(1-k)+k*vel[0]; s.v = s.v*(1-k)+k*vel[1]
    def sopro(s, m, f): s.S += m.astype(np.float32)*f
    def passo(s):
        for q in ("u", "v", "T", "D", "S"): setattr(s, q, getattr(s, q).astype(np.float32))
        A = lambda q, u, v, i=cv2.INTER_LINEAR: cv2.remap(q, s.xx-u, s.yy-v, i, borderMode=cv2.BORDER_CONSTANT)
        s.v -= s.sobe*s.T; w = np.gradient(s.v, axis=1)-np.gradient(s.u, axis=0); a = cv2.GaussianBlur(np.abs(w), (0, 0), 1.2); gy, gx = np.gradient(a); n = np.sqrt(gx*gx+gy*gy)+1e-4; s.u += s.red*gy/n*w; s.v -= s.red*gx/n*w
        dv = s.u-np.roll(s.u, 1, 1)+s.v-np.roll(s.v, 1, 0)-s.S; p = np.fft.irfft2(np.fft.rfft2(dv)/s.k2, (s.H, s.W)).astype(np.float32); s.u -= np.roll(p, -1, 1)-p; s.v -= np.roll(p, -1, 0)-p; s.S[:] = 0; s.u = np.clip(s.u*s.borda*s.arr, -26, 26); s.v = np.clip(s.v*s.borda*s.arr, -26, 26)
        u, v = s.u, s.v; um, vm = A(u, u*.5, v*.5), A(v, u*.5, v*.5); s.u, s.v = A(u, um, vm), A(v, um, vm); C = cv2.INTER_CUBIC; s.T = np.clip(A(s.T, um, vm, C), 0, 1.6)*s.esfria; s.T = np.maximum(s.T-.004, 0); s.D = np.clip(A(s.D, um, vm, C), 0, 1.6)*s.some
def _deg(x, a, l=.035): return np.clip((x-a)/l+.5, 0, 1)
def pinta_fogo(t, T, D, cor=FOGO, forca=1., fumo=('#1d1420', '#3b2c3c', '#6d5866'), brilho=1.):
    """quatro tons com borda macia de 2 px + degradê dentro de cada tom; fumaça com volume iluminado de cima e de dentro"""
    G = lambda q: cv2.resize(q, (t.W, t.H), interpolation=cv2.INTER_CUBIC); T, D = G(T.astype(np.float32)), G(D.astype(np.float32)); fim = np.asarray(cor.get('fim', cor['fora']))
    if D.max() > .02:
        l = 0
        for z, k in ((9, 26), (22, 46)): gy, gx = np.gradient(cv2.GaussianBlur(D, (0, 0), z*t.esc)); l = l+(gy-gx*.3)*k*t.esc   # volume grande + volume médio, sem granulado
        n = np.clip(.46+l*.62, 0, 1); a = np.clip((D-.10)/.16, 0, 1)*np.clip(D*1.5+.25, 0, .93)*forca; c = hx(fumo[0])+(hx(fumo[1])-hx(fumo[0]))*_deg(n, .34, .16)[..., None]+(hx(fumo[2])-hx(fumo[1]))*_deg(n, .66, .16)[..., None]; q = cv2.GaussianBlur(T, (0, 0), 12*t.esc); c = c+np.asarray(cor['fora'])*np.clip(q*1.3, 0, .8)[..., None]; t.tinta[..., :3] = t.tinta[..., :3]*(1-a[..., None])+c*a[..., None]; t.tinta[..., 3] = 1-(1-t.tinta[..., 3])*(1-a)
    a = _deg(T, .15, .05); M = lambda x, y, k: x+(np.asarray(y)-x)*k[..., None]; c = np.broadcast_to(fim*.9, (*T.shape, 3)); c = M(c, np.asarray(cor['fora'])*.8, _deg(T, .27, .05)); c = M(c, np.asarray(cor['fora'])*1.15, np.clip((T-.27)/.2, 0, 1)); c = M(c, np.asarray(cor['meio'])*.95, _deg(T, .47, .05)); c = M(c, np.asarray(cor['meio'])*1.25, np.clip((T-.47)/.22, 0, 1)); c = M(c, np.asarray(cor['nucleo'])*1.1, _deg(T, .80, .10)); a = a*forca
    t.tinta[..., :3] = t.tinta[..., :3]*(1-a[..., None])+c*a[..., None]; t.tinta[..., 3] = 1-(1-t.tinta[..., 3])*(1-a); t.halo += c.astype(np.float32)*(a*np.clip(T, 0, 1)*brilho)[..., None]
def pinta_nevoa(t, D, cor='#bfeaff', forca=.6):
    D = cv2.resize(D.astype(np.float32), (t.W, t.H), interpolation=cv2.INTER_CUBIC); gy, gx = np.gradient(cv2.GaussianBlur(D, (0, 0), 9*t.esc)); n = np.clip(.62+(gy-gx*.4)*22*t.esc, .3, 1); a = np.clip(D*1.25, 0, 1)*forca; t.tinta[..., :3] = t.tinta[..., :3]*(1-a[..., None])+hx(cor)*n[..., None]*a[..., None]; t.tinta[..., 3] = 1-(1-t.tinta[..., 3])*(1-a)
