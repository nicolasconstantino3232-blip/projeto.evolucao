"""LENTE E FILME: a segunda metade das 18 técnicas (a primeira é blender/cinema.py). Tudo em cima do quadro linear + profundidade, sem Blender.
c = Cam(json da câmera: M 4x4 mundo→..., lente, W, H).  Ordem certa: ar_iluminado → raios → particulas → movimento → revela (bloom + cor) → quadro_pintado.pinta"""
import cv2, numpy as np
G = lambda i, s: cv2.GaussianBlur(i, (0, 0), s); cor = lambda h: np.array([int(h[k:k+2], 16)/255 for k in (1, 3, 5)], np.float32)**2.2
class Cam:
    """M = matriz da câmera (4x4, colunas direita, cima, trás, posição), lente em mm com sensor vertical de 24 mm"""
    def __init__(s, M, lente, W, H): s.M = np.array(M, np.float32); s.f = lente/24*H; s.W, s.H = W, H; s.R, s.p = s.M[:3, :3], s.M[:3, 3]; s._d = None
    def raio(s, k=1):
        if s._d is None or s._k != k: x, y = np.meshgrid((np.arange(0, s.W, k)+.5*k-s.W/2)/s.f, -(np.arange(0, s.H, k)+.5*k-s.H/2)/s.f); d = np.stack([x, y, -np.ones_like(x)], -1).astype(np.float32); s._n = np.linalg.norm(d, axis=-1); s._d = d/s._n[..., None]@s.R.T; s._k = k
        return s._d, s._n
    def tela(s, P): q = (np.atleast_2d(np.asarray(P, np.float32))-s.p)@s.R; z = -q[:, 2]; k = np.where(z > .02, z, 1e9); return s.W/2+q[:, 0]/k*s.f, s.H/2-q[:, 1]/k*s.f, z
def ar_iluminado(im, Z, c, luzes, dens=.010, k=3):
    """14 · LUZ VOLUMÉTRICA: soma exata da luz que cada lâmpada espalha no ar ao longo do raio até a parede. luzes = [(x, y, z, '#cor', força)]. Fica atrás de quem está na frente da lâmpada"""
    d, n = c.raio(k); D = cv2.resize(Z, (d.shape[1], d.shape[0]), interpolation=cv2.INTER_NEAREST).clip(.05, 120)*n; o = np.zeros((*D.shape, 3), np.float32)
    for x, y, z, h, f in luzes: v = np.array((x, y, z), np.float32)-c.p; t0 = d@v; q = np.sqrt(np.maximum((v**2).sum()-t0**2, 0)+.03); o += ((np.arctan((D-t0)/q)+np.arctan(t0/q))/q)[..., None]*(cor(h)*f*dens)
    return im+cv2.resize(G(o, 1.), (im.shape[1], im.shape[0]), interpolation=cv2.INTER_LINEAR)
def raios(im, Z, xy, tinta='#ffb870', forca=.35, longe=90., passos=6, alc=.75):
    """14 · RAIOS DE SOL: só a luz que passa entre os prédios (ou pelo portão) se estica para longe do sol"""
    h, w = Z.shape; k = 3; m = ((Z > longe)[::k, ::k]*np.minimum(im[::k, ::k].max(-1), 3.)).astype(np.float32); x, y = xy[0]/k, xy[1]/k; o = m; s = alc/2**passos
    for i in range(passos): e = 1-s*2**i; o = (o+cv2.warpAffine(o, np.float32([[1/e, 0, x*(1-1/e)], [0, 1/e, y*(1-1/e)]]), (o.shape[1], o.shape[0]), flags=cv2.INTER_LINEAR, borderValue=0))*.5
    return im+cv2.resize(o, (w, h))[..., None]*cor(tinta)*forca
def particulas(im, Z, c, t, tipo='poeira', n=260, caixa=((-4, 0, 0), (4, 14, 5)), tinta='#ffdca0', forca=1., foco=3., sem=1):
    """13 · PARTÍCULAS no espaço da cena: somem atrás das coisas, crescem perto da lente e desfocam fora do foco. tipo: poeira (boia), brasa (sobe e pisca), petala (cai girando), faisca (use pts próprios)"""
    g = np.random.default_rng(sem); a, b = np.array(caixa, float); P = g.uniform(a, b, (n, 3)); f = g.uniform(0, 6.283, (n, 3)); r = g.uniform(.4, 1.3, n); v = dict(poeira=(.05, .02, .015), brasa=(.08, .05, .75), petala=(.35, .12, -.55))[tipo]
    P = P+np.array(v)*t*(.6+.8*g.random((n, 1)))+.16*np.sin(t*(.5+g.random((n, 3)))*(3 if tipo == 'brasa' else 1.4)+f); P = a+(P-a) % (b-a); x, y, z = c.tela(P); br = {'poeira': .45+.35*np.sin(t*1.3+f[:, 0]), 'brasa': (.6+.4*np.sin(t*9+f[:, 0]))*(1-((P[:, 2]-a[2])/(b[2]-a[2]))**2), 'petala': np.ones(n)}[tipo]; px = dict(poeira=.0052, brasa=.0075, petala=.026)[tipo]; o = np.zeros_like(im); co = cor(tinta); H, W = Z.shape
    for i in np.argsort(-z):
        if z[i] < .15 or not (-40 < x[i] < W+40 and -40 < y[i] < H+40): continue
        xi, yi = int(min(max(x[i], 0), W-1)), int(min(max(y[i], 0), H-1))
        if Z[yi, xi] < z[i]: continue
        q = px*r[i]*c.f/z[i]; bo = min(26., abs(1/z[i]-1/foco)*c.f*.012); R_ = max(.7, q)+bo; al = br[i]*min(1., (max(.7, q)/R_)**2*1.6)*(.5 if q < .7 else 1.); m = int(R_*2+3); x0, x1, y0, y1 = max(0, xi-m), min(W, xi+m+1), max(0, yi-m), min(H, yi+m+1)
        if x1 <= x0 or y1 <= y0: continue
        Y, X = np.ogrid[y0:y1, x0:x1]; dx, dy = X-x[i], Y-y[i]
        if tipo == 'petala': an = f[i, 1]+t*2; dx, dy = dx*np.cos(an)+dy*np.sin(an), (dy*np.cos(an)-dx*np.sin(an))/max(.25, abs(np.sin(t*2.4+f[i, 2])))
        e = 1/(1+np.exp((np.sqrt(dx*dx+dy*dy)-R_)*(2.2 if bo < 3 else 1.1))); e = (e*al).astype(np.float32)[..., None]
        if tipo == 'petala': im[y0:y1, x0:x1] = im[y0:y1, x0:x1]*(1-e)+co*e*(.55+.45*abs(np.sin(t*2.4+f[i, 2])))
        else: o[y0:y1, x0:x1] += e*co
    return im+o*forca*(1.5 if tipo == 'brasa' else .8)
def movimento(im, Z, c0, c1, corpos=(), obt=.5, n=9, maxpx=46.):
    """17 · DESFOQUE DE MOVIMENTO: cada ponto borra na direção em que ele mesmo andou. c0/c1 = câmera agora e no próximo quadro; corpos = [(ponto agora, ponto depois, raio m)] de braço, perna, arma, bicho"""
    H, W = Z.shape; d, k = c0.raio(1); P = d*(Z*k)[..., None].clip(0, 400)+c0.p; q = (P-c1.p)@c1.R; z = np.maximum(-q[..., 2], .05); vx, vy = W/2+q[..., 0]/z*c1.f-(np.arange(W)+.5), H/2-q[..., 1]/z*c1.f-(np.arange(H)[:, None]+.5); vx, vy = vx.astype(np.float32), vy.astype(np.float32); Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
    for a, b, r in corpos: (x0,), (y0,), (z0,) = c0.tela(a); (x1,), (y1,), (z1,) = c1.tela(b); R_ = max(3., r*c0.f/max(z0, .1)); w = np.exp(-(((X-x0)**2+(Y-y0)**2)/(R_*R_))**1.5)*(np.abs(Z-z0) < r*2.2+.12); vx = vx*(1-w)+(x1-x0)*w; vy = vy*(1-w)+(y1-y0)*w
    L = np.sqrt(vx*vx+vy*vy)*obt; e = obt*np.minimum(1, maxpx/np.maximum(L, 1e-3)); vx, vy = G((vx*e).astype(np.float32), 2.), G((vy*e).astype(np.float32), 2.)
    if max(np.abs(vx).max(), np.abs(vy).max()) < .6: return im
    o = np.zeros_like(im); [o.__iadd__(cv2.remap(im, X+vx*s, Y+vy*s, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)) for s in np.linspace(-.5, .5, n, dtype=np.float32)]; return o/n
def firme(im, Z, c, ant, alfa=.34, folga=1.1, vivos=(), raio=.95):
    """IMAGEM FIRME: tira o tremor de quem foi renderizado com poucas amostras. Traz o quadro anterior para a câmera de agora (pela profundidade) e mistura, só onde a cor antiga cabe na vizinhança da nova; corpo que se mexeu fica com o quadro novo. ant = (imagem firme anterior, Z anterior, câmera anterior) ou None no começo de cada plano. vivos = [(x, y)] de cada personagem: em volta dele o filtro não age, senão olho, boca e pincelada viram fantasma"""
    if ant is None: return im
    A, ZA, ca = ant; H, W = Z.shape; d, k = c.raio(1); P = d*(np.minimum(Z, 400)*k)[..., None]+c.p; q = (P-ca.p)@ca.R; z = -q[..., 2]; k_ = np.maximum(z, .05); x, y = (W/2+q[..., 0]/k_*ca.f-.5).astype(np.float32), (H/2-q[..., 1]/k_*ca.f-.5).astype(np.float32); v = cv2.remap(A, x, y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); zv = cv2.remap(np.minimum(ZA, 400), x, y, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    m = cv2.blur(im, (5, 5)); s = np.sqrt(np.maximum(cv2.blur(im*im, (5, 5))-m*m, 0))*folga+.012*m+.002; v = np.clip(v, m-s, m+s); ok = ((np.abs(zv-z) < .06*k_+.05) & (x > 0) & (y > 0) & (x < W-1) & (y < H-1)).astype(np.float32); w = (cv2.blur(ok, (3, 3))*ok*(1-alfa))[..., None]
    for vx, vy in vivos: w = w*np.clip((np.hypot(P[..., 0]-vx, P[..., 1]-vy)-raio)/.25, 0, 1)[..., None]   # gente é sempre o quadro novo
    return im*(1-w)+v*w
def revela(im, bloom=.22, corte=.72, sat=1.12, expo=1., somb='#2a2466', luzes='#ffd8a0', split=.10, vinh=.20, aberra=.0011, grao=.010, sem=0):
    """18 · BLOOM + COR: brilho que vaza da luz em 4 tamanhos, sombra fria e luz quente, franja de lente nas bordas, vinheta e grão. Devolve 0..1 pronto para a tela"""
    im = np.maximum(im, 0)*expo; H, W = im.shape[:2]; y = im.max(-1, keepdims=True); b = im*np.clip((y-corte)/(y+1e-4), 0, 1); p = cv2.resize(b, (W//4, H//4), interpolation=cv2.INTER_AREA); s = sum(w*G(p, r) for w, r in ((.42, 1.6), (.30, 5.), (.18, 14.), (.10, 38.))); im = im+cv2.resize(s, (W, H), interpolation=cv2.INTER_LINEAR)*bloom*3.2*np.array((1.05, .97, .95), np.float32)
    m = im.max(-1, keepdims=True); c_ = np.where(m > .70, .70+(1-np.exp(-(m-.70)/.60))*.30, m); im = im*c_/(m+1e-5); w_ = np.clip((m-1.4)/7., 0, 1)**.8*.75; im = im*(1-w_)+w_*np.array((1., .95, .84), np.float32); L = im@np.array((.25, .62, .13), np.float32); u = L[..., None]**.55; im = im*(1-split)+(im*(cor(somb)*2.6*(1-u)+cor(luzes)*1.25*u)*1.35)*split*1.6; L = im@np.array((.25, .62, .13), np.float32); im = np.maximum(L[..., None]+(im-L[..., None])*sat, 0)
    o = np.clip(im, 0, 1)**(1/2.2)
    if aberra: M = lambda k: np.float32([[k, 0, W/2*(1-k)], [0, k, H/2*(1-k)]]); o = o.astype(np.float32); o[..., 0], o[..., 2] = cv2.warpAffine(o[..., 0], M(1+aberra), (W, H), borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(o[..., 2], M(1-aberra), (W, H), borderMode=cv2.BORDER_REPLICATE)
    Y, X = np.ogrid[-1:1:H*1j, -1:1:W*1j]; o = o*(1-vinh*np.clip((X*X*.75+Y*Y*.75)-.35, 0, 1))[..., None]; g = np.random.default_rng(sem).normal(0, 1, (H//2+1, W//2+1)).astype(np.float32); return np.clip(o+cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]*grao, 0, 1).astype(np.float32)
def le(arq):
    """EXR do Blender → (cor linear HxWx3, profundidade HxW)"""
    import OpenEXR; C = {}; [C.update({k: v.pixels for k, v in p.channels.items()}) for p in OpenEXR.File(arq, separate_channels=True).parts]; q = lambda *f: next(C[k] for k in C if any(k.endswith(x) for x in f)).astype(np.float32)
    return np.stack([q('Combined.'+x) for x in 'RGB'], -1), q('Depth.Z', 'Depth.V', 'Depth', '.Z')
