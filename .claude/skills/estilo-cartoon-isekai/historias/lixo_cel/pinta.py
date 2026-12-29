"""ACABAMENTO: o cenário vira pintura (Kuwahara em 8 setores: manchas lisas de borda firme), a gente entra nítida por cima, com luz que vaza do fundo, névoa, brilho e cor.
fundo = render do cenário, direto em 1440 de largura com 4 amostras (ampliado de 720 a borda fica em degraus); gente = render dos bonecos com transparência (1440)."""
import numpy as np, cv2
def lin(x): return np.where(x <= .04045, x/12.92, ((np.maximum(x, 0)+.055)/1.055)**2.4)
def srg(x): x = np.maximum(x, 0); return np.where(x <= .0031308, x*12.92, 1.055*x**(1/2.4)-.055)
_K = {}
def _setores(r, n=8):
    if (r, n) in _K: return _K[r, n]
    y, x = np.mgrid[-r:r+1, -r:r+1].astype(np.float32); d = np.sqrt(x*x+y*y); a = np.arctan2(y, x); g = np.exp(-d*d/(2*(r*.5)**2))*(d <= r+.3); L = []
    for i in range(n): q = np.abs((a-i*2*np.pi/n+np.pi) % (2*np.pi)-np.pi); w = np.clip(1.25-q/(np.pi/n), 0, 1)*g; w[r, r] = g[r, r]*.6; L.append((w/w.sum()).astype(np.float32))
    _K[r, n] = L; return L
def kuwahara(im, r=4, q=7.):
    """cada ponto pega a média do setor mais liso em volta: folha e pedra viram pincelada, contorno continua firme"""
    im = im.astype(np.float32); s2 = im*im; N = D = 0
    for w in _setores(r):
        m = cv2.filter2D(im, -1, w, borderType=cv2.BORDER_REFLECT); v = np.maximum(cv2.filter2D(s2, -1, w, borderType=cv2.BORDER_REFLECT)-m*m, 0).sum(2); p = 1/(1+(v*255*4)**(q*.5)); p = p[..., None]; N = N+m*p; D = D+p
    return N/np.maximum(D, 1e-9)
def tira_ponto(im):
    """ponto solto muito mais claro que os vizinhos é erro de sorteio da luz: vira a mediana"""
    m = cv2.medianBlur(im.astype(np.float32), 3); L = im.max(2)-m.max(2); return np.where((L > .16)[..., None], m, im)
def brilho(im, corte=.78, forca=.35, raios=(6, 22, 60)):
    h, w = im.shape[:2]; a = np.maximum(im-corte, 0)*im; a = cv2.resize(a, (w//4, h//4), interpolation=cv2.INTER_AREA); s = sum(cv2.GaussianBlur(a, (0, 0), k*w/1440/4+.3) for k in raios)/len(raios); return im+cv2.resize(s, (w, h))*forca*4
def vinheta(im, f=.30):
    h, w = im.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = ((x/w-.5)*1.25)**2+((y/h-.5)*1.05)**2; return im*(1-f*np.clip(d*2.1-.16, 0, 1))[..., None]
def junta(fundo, gente=None, W=1440, desf=0., raio=4, foco=None, vaza=.18):
    """fundo e gente em sRGB 0..1 (gente com alfa já multiplicado). desf = desfoque do fundo em pixels de 720; foco = mapa 0..1 de desfoque"""
    H = W*16//9; f = kuwahara(tira_ponto(fundo), raio) if raio else fundo   # raio 0 = o fundo já veio pintado
    if desf > .3:
        b = cv2.GaussianBlur(f, (0, 0), desf); f = b if foco is None else f+(b-f)*foco[..., None]
    f = cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC)
    if gente is not None:
        g = gente if gente.shape[1] == W else cv2.resize(gente, (W, H), interpolation=cv2.INTER_LANCZOS4); a = g[..., 3:4].clip(0, 1); c = g[..., :3]
        if vaza: # a claridade do fundo morde a borda do boneco, como em lente de verdade
            b = cv2.GaussianBlur(cv2.resize(f, (W//4, H//4)), (0, 0), 7); dentro = cv2.GaussianBlur(cv2.resize(a[..., 0], (W//4, H//4)), (0, 0), 3.2); k = (cv2.resize(1-dentro, (W, H))*a[..., 0])[..., None]; c = c+cv2.resize(b, (W, H))*k*vaza
            halo = cv2.resize(cv2.GaussianBlur(cv2.resize(a[..., 0], (W//4, H//4)), (0, 0), 5), (W, H))[..., None]; f = f*(1-.22*halo)   # escurece de leve atrás: o boneco descola
        f = f*(1-a)+c
    return f
def cor(im, sat=1.10, contraste=1.05, sombra=(.020, .012, .040)):
    L = im@np.array([.299, .587, .114], np.float32); im = L[..., None]+(im-L[..., None])*sat; im = (im-.42)*contraste+.42; s = np.clip(1-L*3.2, 0, 1)[..., None]; return im+s*np.array(sombra, np.float32)[::1]
def final(im, semente=0, grao=.010):
    im = vinheta(cor(brilho(im))); g = np.random.default_rng(semente).standard_normal((im.shape[0]//2, im.shape[1]//2, 1)).astype(np.float32); return np.clip(im+cv2.resize(g, (im.shape[1], im.shape[0]))[..., None]*grao, 0, 1)
