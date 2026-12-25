"""PODERES DESENHADOS (numpy + OpenCV), em luz linear. Cada efeito soma cor em `t.luz` (acende) ou pinta em `t.tinta` (cobre),
e chama t.ilumina(...) para o cenário e o personagem receberem a luz dele. Tudo é função do quadro: mesmo quadro, mesmo desenho.

t = Tela(W, H); raio(t, a, b, f); bola_fogo(t, c, r, f); ...; imagem = t.junta(imagem)
"""
import numpy as np, cv2
hx = lambda h: (np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)/255)**2.2
RAIO = dict(nucleo=hx('#ffffff'), meio=hx('#8fe0ff'), fora=hx('#2a6bff')); FOGO = dict(nucleo=hx('#fff3b8'), meio=hx('#ffb52e'), fora=hx('#ff4a12'), fim=hx('#7a1408'))
GELO = dict(nucleo=hx('#f4fdff'), meio=hx('#9be4f5'), fora=hx('#3f8fd6'), fim=hx('#1d4a94')); LUZ = dict(nucleo=hx('#fffbe0'), meio=hx('#ffd45a'), fora=hx('#ff9a1c')); ROXO = dict(nucleo=hx('#fff0ff'), meio=hx('#d79bff'), fora=hx('#7a34ff'))
lim = lambda x, a=0., b=1.: max(a, min(b, x)); sua = lambda x: (lambda t: t*t*(3-2*t))(lim(x)); rampa = lambda f, a, b: lim((f-a)/max(1e-6, b-a)); sai = lambda x: 1-(1-lim(x))**3
rg = lambda *s: np.random.default_rng([int(abs(x))+7 for x in s])
I = lambda p: tuple(int(round(v*16)) for v in p)   # subpixel

class Tela:
    def __init__(s, W, H):
        s.W, s.H = W, H; s.luz = np.zeros((H, W, 3), np.float32); s.tinta = np.zeros((H, W, 4), np.float32); s.nitido = np.zeros((H, W, 3), np.float32); s.focos = []; s.dx = np.zeros((H, W), np.float32); s.dy = np.zeros((H, W), np.float32); s.torto = False; s.yy, s.xx = np.mgrid[0:H, 0:W].astype(np.float32); s.esc = H/1280
    def mascara(s, polis, sub=4):
        m = np.zeros((s.H, s.W), np.uint8); [cv2.fillPoly(m, [np.array([I(q) for q in p], np.int32)], 255, cv2.LINE_AA, sub) for p in polis]; return m.astype(np.float32)/255
    def soma(s, m, cor, f=1., nitido=False): (s.nitido if nitido else s.luz)[...] += m[..., None]*np.asarray(cor, np.float32)*f
    def pinta(s, m, cor, a=1.): m = (m*a)[..., None]; s.tinta[..., :3] = s.tinta[..., :3]*(1-m)+np.asarray(cor, np.float32)*m; s.tinta[..., 3:] = s.tinta[..., 3:]*(1-m)+m
    def ilumina(s, p, cor, forca, raio): s.focos.append((p, np.asarray(cor, np.float32), forca, raio*s.esc))
    def entorta(s, c, r, larg, forca):
        """refração: empurra o cenário numa coroa (onda de choque, calor)"""
        x, y = s.xx-c[0], (s.yy-c[1]); d = np.hypot(x, y)+1e-3; k = np.exp(-((d-r)/larg)**2)*forca; s.dx += x/d*k; s.dy += y/d*k; s.torto = True
    def reluz(s, im, chao=None, forca=1.):
        """luz dos poderes batendo na camada; chao = altura da linha do chão na tela (a mancha achata)"""
        g = np.zeros_like(im)
        for (x, y), c, f, r in s.focos:
            d2 = ((s.xx-x)/r)**2+((s.yy-y)/r)**2; g += (np.exp(-d2*1.3)*f)[..., None]*c
            if chao is not None: d2 = ((s.xx-x)/(r*1.35))**2+((s.yy-chao)/(r*.34))**2; g += (np.exp(-d2)*f*.9*(s.yy > chao-r*.5))[..., None]*c
        return im*(1+g*2.6*forca)+g*.045*forca
    def junta(s, im):
        if s.torto: im = cv2.remap(im.astype(np.float32), s.xx-s.dx, s.yy-s.dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        a = s.tinta[..., 3:]; im = im*(1-a)+s.tinta[..., :3]; L = s.luz+s.nitido; e = s.esc; p = lambda x, k: cv2.resize(cv2.GaussianBlur(cv2.resize(x, None, fx=1/4, fy=1/4, interpolation=cv2.INTER_AREA), (0, 0), k*e/4), (s.W, s.H))
        base = L+np.clip(s.tinta[..., :3]-.55*a, 0, 1)*.5; return im+L+p(base, 9)*.75+p(base, 26)*.55+p(base, 70)*.35

def _fita(P, w):
    """linha com espessura que varia: vira polígono de tinta, com cara de pincel"""
    P = np.asarray(P, float); d = np.gradient(P, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1); n /= np.linalg.norm(n, axis=1, keepdims=True)+1e-6; w = np.asarray(w)[:, None]*.5; return np.concatenate([P+n*w, (P-n*w)[::-1]])
def _quebrada(a, b, g, amp, n=5):
    P = np.array([a, b], float); q = np.linalg.norm(P[1]-P[0])*amp
    for _ in range(n): m = (P[:-1]+P[1:])/2; d = P[1:]-P[:-1]; nn = np.stack([-d[:, 1], d[:, 0]], 1); nn /= np.linalg.norm(nn, axis=1, keepdims=True)+1e-6; m = m+nn*g.normal(0, 1, (len(m), 1))*q; q *= .52; R = np.empty((len(P)+len(m), 2)); R[0::2] = P; R[1::2] = m; P = R
    return P
# ---------- RAIO ----------
def raio(t, a, b, f, larg=9., forca=1., ramos=5, amp=.10, cor=RAIO, troca=2, sem=0):
    """relâmpago de desenho: muda de forma a cada 2 quadros, grosso no meio, ramos que afinam. forca cai = some"""
    g = rg(f//troca, sem, 3); e = t.esc; P = _quebrada(a, b, g, amp); n = len(P); u = np.linspace(0, 1, n); w = larg*e*forca*(.55+.45*np.sin(u*np.pi))*(.8+.5*g.random(n)); F, M, N = [_fita(P, w*2.3)], [_fita(P, w*1.15)], [_fita(P, w*.5)]
    for _ in range(ramos):
        i = int(g.uniform(.1, .8)*n); d = np.array(b, float)-np.array(a, float); an = g.choice([-1, 1])*g.uniform(.4, 1.1); v = np.array([d[0]*np.cos(an)-d[1]*np.sin(an), d[0]*np.sin(an)+d[1]*np.cos(an)])*g.uniform(.14, .34); R = _quebrada(P[i], P[i]+v, g, .16, 4); k = larg*e*forca*.55*np.linspace(1, .05, len(R)); F.append(_fita(R, k*2)); M.append(_fita(R, k)); N.append(_fita(R, k*.35))
    t.soma(t.mascara(F), cor['fora'], .8); t.soma(t.mascara(M), cor['meio'], .9); t.soma(t.mascara(N), cor['nucleo'], 1.3, True); return P
def faiscas_eletricas(t, c, r, f, n=6, forca=1., cor=RAIO, sem=0):
    """arcos curtos que pulam em volta de um ponto (mão carregada, corpo eletrizado)"""
    g = rg(f//2, sem, 11)
    for k in range(n): a = g.uniform(0, 6.283); q = g.uniform(.35, 1)*r; p = np.array(c)+(np.cos(a)*q, np.sin(a)*q); b = a+g.uniform(.6, 1.6)*g.choice([-1, 1]); z = np.array(c)+(np.cos(b)*r*g.uniform(.6, 1.25), np.sin(b)*r*g.uniform(.6, 1.25)); raio(t, p, z, f, 3.6, forca, 1, .20, cor, 2, sem+k*5+1)
def esfera_energia(t, c, r, f, cor=RAIO, forca=1.):
    """orbe: miolo branco, casca colorida, anéis que giram; pulsa"""
    r = max(1., r*(1+.07*np.sin(f*1.3))); d = np.hypot(t.xx-c[0], t.yy-c[1])/r; t.soma(np.clip((1-d)*3.5, 0, 1), cor['meio'], .8*forca); t.soma(np.clip((.62-d)*4, 0, 1), cor['nucleo'], 1.*forca, True); t.soma(np.exp(-(d*.75)**2), cor['fora'], .55*forca)
    for k in range(3): an = f*.31*(1 if k % 2 else -1)+k*1.05; q = np.linspace(0, 4.4, 40)+f*.4+k; x, y = np.cos(q)*r*1.45, np.sin(q)*r*.42; P = np.stack([c[0]+x*np.cos(an)-y*np.sin(an), c[1]+x*np.sin(an)+y*np.cos(an)], 1); t.soma(t.mascara([_fita(P, np.sin(np.linspace(0, np.pi, 40))*r*.13)]), cor['meio'], 1.1*forca, True)
def suga(t, c, r, f, ini, n=26, cor=RAIO, forca=1.):
    """partículas puxadas para a mão enquanto carrega: entram em espiral e viram risco"""
    P = []
    for k in range(n):
        g = rg(k, ini, 5); v = 13+g.random()*9; u = ((f-ini+g.random()*v) % v)/v; a0 = g.uniform(0, 6.283); q = lambda z: (lambda rr, a: (c[0]+np.cos(a)*rr, c[1]+np.sin(a)*rr*.9))(r*(1-z)**1.4*g0, a0+z*1.9); g0 = g.uniform(.7, 1.3)
        if f-ini < u*v: continue
        P.append(_fita([q(max(0, u-.10)), q(max(0, u-.05)), q(u)], np.array([.4, 2.2, 3.6])*t.esc*(.5+u)))
    if P: t.soma(t.mascara(P), cor['meio'], 1.2*forca, True)
# ---------- FOGO ----------
def _lingua(c, an, comp, larg, f, k):
    """uma língua de chama em S que ondula e afina"""
    u = np.linspace(0, 1, 14); d = np.array([np.cos(an), np.sin(an)]); n = np.array([-d[1], d[0]]); on = np.sin(u*4.2-f*.75+k*1.9)*u*larg*.75; P = np.array(c)+np.outer(u*comp, d)+np.outer(on, n); return _fita(P, larg*np.sin(np.clip(u*1.02+.10, 0, 1)*np.pi)**.75*(1-u*.35))
def chama(t, c, r, f, dire=-np.pi/2, n=9, abre=1.1, comp=2.2, forca=1., sem=0):
    """fogo em 4 camadas recortadas (E8): vermelho, laranja, amarelo, creme. Redesenha a cada 2 quadros"""
    g = rg(f//2, sem, 21); L = [(dire+(k/(n-1)-.5)*2*abre+g.normal(0, .10), g.uniform(.55, 1)*comp*r*(1-.45*abs(k/(n-1)-.5)*2), g.uniform(.55, .95)*r) for k in range(n)]; ang = np.linspace(0, 6.283, 22)[:-1]
    for esc, cor, a in ((1.12, FOGO['fim'], .55), (1., FOGO['fora'], .95), (.72, FOGO['meio'], 1.), (.42, FOGO['nucleo'], 1.)):
        m = t.mascara([_lingua(c, an, q*esc, w*esc, f, k) for k, (an, q, w) in enumerate(L)]+[np.stack([c[0]+np.cos(ang)*r*.82*esc, c[1]+np.sin(ang)*r*.82*esc], 1)]); t.pinta(m, cor*(1.15 if esc < .8 else 1), a*forca)
    t.soma(np.exp(-(np.hypot(t.xx-c[0], t.yy-c[1])/(r*2.4))**2), FOGO['fora'], .30*forca)
def bola_fogo(t, a, c, r, f):
    """bola com cauda para trás; a = de onde veio, c = onde está"""
    d = np.array(a, float)-np.array(c, float); an = np.arctan2(d[1], d[0]); q = min(1, np.linalg.norm(d)/(r*3)); chama(t, c, r, f, an, 9, .55, 1.6+2.6*q, 1.); an2 = np.linspace(0, 6.283, 30)[:-1]; t.pinta(t.mascara([np.stack([c[0]+np.cos(an2)*r*.62, c[1]+np.sin(an2)*r*.62], 1)]), FOGO['nucleo']*1.3)
def brasas(t, c, f, ini, n=40, forca=1., vida=34, cor=FOGO, sobe=1., abre=1., sem=0):
    """losangos que sobem balançando (E7). Rajada que nasce em ini"""
    P, Q = [], []
    for k in range(n):
        g = rg(k, ini, 31+sem); w = f-ini-g.uniform(0, 5); v = vida*g.uniform(.5, 1.2)
        if w < 0 or w > v: continue
        a = g.uniform(0, 6.283); vel = g.uniform(3, 15)*t.esc*abre; h = 9*(1-np.exp(-w/9)); x = c[0]+np.cos(a)*vel*h+np.sin(w*.3+k)*5*t.esc; y = c[1]+np.sin(a)*vel*h*.75-sobe*g.uniform(.6, 2.4)*w*t.esc; z = g.uniform(2, 5.5)*t.esc*(1-w/v)**.6; (P if k % 3 else Q).append([(x, y-z*1.5), (x+z, y), (x, y+z*1.5), (x-z, y)])
    if P: t.soma(t.mascara(P), cor['fora'], 1.3*forca, True)
    if Q: t.soma(t.mascara(Q), cor['meio'], 1.3*forca, True)
def explosao(t, c, f, ini, r=150., dur=26, cor=FOGO, sem=0):
    """clarão, bolas que incham e viram fumaça desenhada, estilhaços"""
    w = f-ini
    if w < 0 or w > dur: return
    e = t.esc; g = rg(ini, sem, 41); u = w/dur; ang = np.linspace(0, 6.283, 64)[:-1]; B = [(g.uniform(0, 6.283), g.uniform(.15, 1.), g.uniform(.22, .50), g.uniform(-.1, .15)) for _ in range(20)]
    fim = cor.get('fim', cor['fora']); frio = sua(rampa(u, .30, .85)); some = 1-rampa(u, .72, 1.); esq = lambda k, fum: np.asarray(k)*(1-frio)+hx(fum)*frio
    # cada bola tem casca, corpo, luz e miolo deslocados para cima: dá volume e deixa ver uma bola na frente da outra
    for an, d, z, y in sorted(B, key=lambda b: -b[1]):
        inc = sai(w/6)*(1+.30*u)*(1-.55*rampa(u, .6, 1.)); rr = r*e*z*inc; x0 = c[0]+np.cos(an)*d*r*e*sai(w/9); y0 = c[1]+np.sin(an)*d*r*e*.8*sai(w/9)-u*r*e*(.45+y); quente = 1-rampa(u, .10+d*.12, .55+d*.15)
        def bola(q, dy, a0=0): return [np.stack([x0-rr*dy*.25+np.cos(ang)*rr*q*(1+.05*np.sin(ang*3+an*9)+.03*np.sin(ang*7+an*4)), y0-rr*dy+np.sin(ang)*rr*q*(1+.05*np.cos(ang*4+an*7)+.03*np.sin(ang*6+an*5))], 1)]
        t.pinta(t.mascara(bola(1.07, 0)), hx('#24121c'), .9*some); t.pinta(t.mascara(bola(1., 0)), esq(fim, '#2f2331'), some); t.pinta(t.mascara(bola(.80, .14)), esq(cor['fora'], '#4c3a48'), some)
        if quente > 0: t.pinta(t.mascara(bola(.60*quente**.5, .22)), cor['meio']*1.05, some); t.pinta(t.mascara(bola(.34*quente, .30)), cor['nucleo']*1.15, some)
    if w < 5: estrela(t, c, f, ini, r*1.5, cor)
def estrela(t, c, f, ini, r=190., cor=LUZ, n=14, dur=6):
    """espinhos longos e desiguais no contato; afinam e somem"""
    w = f-ini
    if w < 0 or w >= dur: return
    g = rg(ini, 51); k = 1-w/dur; P = []
    for i in range(n): a = i/n*6.283+g.uniform(-.2, .2); q = r*t.esc*g.uniform(.45, 1)*(.6+.4*sai(w/3)); z = .075*k*g.uniform(.6, 1.2)+.02; ini_ = r*t.esc*.10*w/2; P.append([(c[0]+np.cos(a-z*2)*r*t.esc*.16, c[1]+np.sin(a-z*2)*r*t.esc*.16), (c[0]+np.cos(a)*q, c[1]+np.sin(a)*q), (c[0]+np.cos(a+z*2)*r*t.esc*.16, c[1]+np.sin(a+z*2)*r*t.esc*.16)])
    t.soma(t.mascara(P), cor['nucleo'], 1.2*k**.5, True); d = np.hypot(t.xx-c[0], t.yy-c[1])/(r*t.esc*.26); t.soma(np.exp(-d**2), cor['meio'], 1.4*k)
def onda(t, c, f, ini, r=420., dur=14, cor=LUZ, achata=1., forca=26., larg=15.):
    """anel que abre rápido, afina e entorta o cenário. achata=.28 para correr no chão"""
    w = f-ini
    if w < 0 or w > dur: return
    k = sai(w/dur); q = max(2, r*t.esc*k); a = np.linspace(0, 6.283, 90); g = rg(ini, 61); on = 1+.02*np.sin(a*9+ini)+.015*np.sin(a*17); z = larg*t.esc*(1-w/dur)**1.3+.5; A = np.stack([c[0]+np.cos(a)*(q+z)*on, c[1]+np.sin(a)*(q+z)*on*achata], 1); B = np.stack([c[0]+np.cos(a)*(q-z*.6)*on, c[1]+np.sin(a)*(q-z*.6)*on*achata], 1); m = np.clip(t.mascara([A])-t.mascara([B]), 0, 1); t.soma(m, cor['meio'], .95*(1-w/dur)**.6, True)
    if achata > .6: t.entorta(c, q, 36*t.esc, forca*t.esc*(1-w/dur))
# ---------- GELO ----------
def gelo(t, a, b, f, ini, n=11, alt=150., quebra=None):
    """cristais que brotam em fila de a até b (linha do chão). Cada um: face clara, face escura, quina branca. quebra = quadro em que estilhaça"""
    a, b = np.array(a, float), np.array(b, float); L = []
    for k in range(n):
        g = rg(k, ini, 71); u = k/(n-1); w = f-ini-u*11
        if w < 0 or (quebra and f >= quebra+int(g.integers(0, 4))): continue
        nasce = 1-.86*np.exp(-w/1.9)*np.cos(w*1.1); h = alt*t.esc*(.42+.75*u)*g.uniform(.7, 1.15)*nasce
        for j in range(3): x = a+(b-a)*u+np.array([g.normal(0, 16)*t.esc, g.uniform(-9, 9)*t.esc]); L.append((x[1], x, h*(1, .66, .5)[j]*g.uniform(.85, 1.1), (.10+.22*u)*np.array([1, -1, 2.0])[j]+g.normal(0, .12), h*.16*(1, .9, .8)[j]))
    for _, x, h, inc, z in sorted(L, key=lambda q: q[0]):
        topo = x+np.array([np.sin(inc), -np.cos(inc)])*h; e = np.array([-1., 0])*z; m = np.array([.18, .04])*z; ombro = .72; pe, pd, pm = x+e, x-e, x+m; oe, od, om = pe+(topo-x)*ombro, pd+(topo-x)*ombro, pm+(topo-x)*ombro
        t.pinta(t.mascara([[pe+(-3*t.esc, 2), oe+(-3*t.esc, 0), topo+(0, -4*t.esc), od+(3*t.esc, 0), pd+(3*t.esc, 2)]]), hx('#143a78'), .95); t.pinta(t.mascara([[pe, oe, topo, om, pm]]), GELO['meio'], .94); t.pinta(t.mascara([[pm, om, topo, od, pd]]), GELO['fora'], .94); t.pinta(t.mascara([[oe, topo, om]]), GELO['nucleo'], .95); t.soma(t.mascara([_fita([pm, om, topo], np.array([1., 2.4, 1.2])*t.esc)]), GELO['nucleo'], .8, True); t.soma(t.mascara([[pe+(topo-x)*.12+(z*.35, 0), pe+(topo-x)*.55+(z*.35, 0), pe+(topo-x)*.55+(z*.6, 0), pe+(topo-x)*.12+(z*.5, 0)]]), GELO['nucleo'], .45)
def cacos(t, c, f, ini, n=34, forca=1., cor=GELO, r=60.):
    """estilhaços que giram e caem com peso"""
    w = f-ini
    if w < 0 or w > 30: return
    A, B = [], []
    for k in range(n):
        g = rg(k, ini, 81); an = g.uniform(-3.0, -.14); v = g.uniform(5, 19)*t.esc; x = c[0]+g.normal(0, r*t.esc)+np.cos(an)*v*w; y = c[1]+g.normal(0, r*.5*t.esc)+np.sin(an)*v*w+.62*t.esc*w*w; z = g.uniform(5, 19)*t.esc*(1-w/34); rr = g.uniform(0, 6)+w*g.normal(0, .35); P = [(x+np.cos(rr+q)*z*s, y+np.sin(rr+q)*z*s) for q, s in ((0, 1), (1.9, .5), (3.3, .8), (4.6, .45))]; (A if k % 2 else B).append(P)
    t.pinta(t.mascara(A), cor['meio'], .95*forca); t.pinta(t.mascara(B), cor['nucleo'], .95*forca); t.soma(t.mascara(B), cor['meio'], .3)
def neve(t, c, f, ini, r=170., dur=40, n=50):
    P = []
    for k in range(n):
        g = rg(k, ini, 91); w = f-ini-g.uniform(0, 10)
        if 0 < w < dur: x = c[0]+g.normal(0, r)*t.esc+np.sin(w*.12+k)*9*t.esc; y = c[1]+g.normal(0, r*.4)*t.esc-w*g.uniform(.2, 1.4)*t.esc; z = g.uniform(1.2, 3.4)*t.esc*np.sin(np.pi*w/dur); P.append([(x, y-z), (x+z, y), (x, y+z), (x-z, y)])
    if P: t.soma(t.mascara(P), GELO['nucleo'], .9, True)
# ---------- ESCUDO ----------
def escudo(t, c, r, f, ini, fim, bate=None, ponto=None, cor=RAIO):
    """cúpula de hexágonos: abre do centro, acende onde apanha e a luz corre pelos favos"""
    if f < ini or f > fim: return
    ab = sai(rampa(f, ini, ini+8)); some = 1-rampa(f, fim-8, fim); R = r*t.esc*ab; X, Y = (t.xx-c[0])/R, (t.yy-c[1])/(R*1.12); d2 = X*X+Y*Y; dentro = d2 < 1; z = np.sqrt(np.clip(1-d2, 0, 1)); d = np.sqrt(d2)
    u = X/(1+z*.9)*7.5; v = Y/(1+z*.9)*7.5; s3 = np.sqrt(3); ax = np.mod(u, 3)-1.5; ay = np.mod(v, s3)-s3/2; bx = np.mod(u-1.5, 3)-1.5; by = np.mod(v-s3/2, s3)-s3/2; usa = ax**2+ay**2 < bx**2+by**2; hxx = np.abs(np.where(usa, ax, bx)); hy = np.abs(np.where(usa, ay, by)); bd = np.maximum(hxx*s3/2+hy*.5, hy)/(s3/2); linha = np.clip((bd-.88)/.07, 0, 1)*dentro; borda = np.exp(-((d-.985)/.018)**2); fres = np.clip(d, 0, 1)**4*dentro; at = 0.
    if bate is not None and f >= bate: p = ponto; q = np.hypot(t.xx-p[0], t.yy-p[1])/(r*t.esc); w = f-bate; at = np.exp(-((q-w*.085)/.13)**2)*np.exp(-w/9.)*2.4+np.exp(-(q/.28)**2)*np.exp(-w/5.)*2.
    t.soma(dentro*(.035+.05*np.sin(f*.3)**2)+fres*.30, cor['fora'], some); t.soma(linha*(.13+.35*fres+at), cor['meio'], some); t.soma(borda, cor['meio'], .85*some, True); t.soma(borda*np.clip(-Y-X*.4, 0, 1), cor['nucleo'], .8*some, True)
    if np.ndim(at): t.soma(dentro*at*.35, cor['nucleo'], some)
# ---------- AURA E FEIXE ----------
def aura(t, alfa, f, forca, cor=LUZ, centro=None):
    """contorno de energia que sobe do corpo: usa o recorte do personagem, estica para cima e recorta em línguas"""
    a = alfa.astype(np.float32); H, W = a.shape; g = np.zeros_like(a)
    for k in range(9): dy = -k*8.5*t.esc*forca; dx = np.sin(f*.55+k*.8+t.yy/(26*t.esc))*(2+k*1.5)*t.esc; q = 1+.028*k*forca; mx = (t.xx-centro[0])/q+centro[0]-dx; my = (t.yy-dy-centro[1])/q+centro[1]; g = np.maximum(g, cv2.remap(a, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR)*(1-k/10.5))
    g = cv2.GaussianBlur(g, (0, 0), 3*t.esc); fio = .5+.5*np.sin(t.xx/(7.5*t.esc)+np.sin(t.yy/(34*t.esc)+f*.7)*2.4); c1 = np.clip((g-.20-.16*fio)/.05, 0, 1)*(1-a); c2 = np.clip((g-.52-.16*fio)/.05, 0, 1)*(1-a); t.soma(c1, cor['fora'], .62*forca); t.soma(c2, cor['meio'], .75*forca); bo = np.clip(cv2.dilate(a, np.ones((5, 5)))-a, 0, 1); t.soma(bo, cor['nucleo'], .9*forca, True)
def feixe(t, a, b, f, larg, forca=1., cor=LUZ):
    """rajada de energia: miolo branco, casca colorida com borda viva, fios em espiral, boca acesa"""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b-a); d = (b-a)/L; n = np.array([-d[1], d[0]]); s = (t.xx-a[0])*d[0]+(t.yy-a[1])*d[1]; q = (t.xx-a[0])*n[0]+(t.yy-a[1])*n[1]; u = np.clip(s/L, 0, 1); tr = (.9+.07*np.sin(s/(21*t.esc)-f*2.1)+.05*np.sin(s/(9*t.esc)+f*1.7)); w = larg*t.esc*tr*(.42+.58*np.clip(s/(90*t.esc), 0, 1)**.6)*(1+.45*u); den = (s > -4)*(s < L); m = lambda k: np.clip((w*k-np.abs(q))/(2.2*t.esc), 0, 1)*den
    t.soma(m(1.), cor['fora'], .95*forca); t.soma(m(.74), cor['meio'], .95*forca); t.soma(m(.44), cor['nucleo'], 1.3*forca, True)
    for k in range(3): x = np.linspace(0, 1, 90); am = larg*t.esc*(1+.4*x)*1.05*np.sin(x*17-f*1.15+k*2.094); P = a+np.outer(x*L, d)+np.outer(am, n); t.soma(t.mascara([_fita(P, 5*t.esc*(.3+.7*np.abs(np.cos(x*17-f*1.15+k*2.094))))]), cor['meio'], .9*forca, True)
    r = np.hypot(t.xx-a[0], t.yy-a[1])/(larg*t.esc*1.15); t.soma(np.exp(-r**2), cor['nucleo'], 1.2*forca)
# ---------- CÂMERA E IMPACTO ----------
def riscos(t, c, f, n=46, forca=1., cor=hx('#ffffff'), livre=.42):
    """linhas de velocidade vindo da borda para o centro da ação"""
    g = rg(f//2, 101); D = np.hypot(t.W, t.H); P = []
    for k in range(n): a = g.uniform(0, 6.283); r0 = D*livre*g.uniform(.75, 1.25); z = g.uniform(.004, .014); P.append([(c[0]+np.cos(a)*r0, c[1]+np.sin(a)*r0), (c[0]+np.cos(a-z)*D, c[1]+np.sin(a-z)*D), (c[0]+np.cos(a+z)*D, c[1]+np.sin(a+z)*D)])
    t.soma(t.mascara(P), cor, .55*forca, True)
def impacto(im, figura, c, passo, cores=('#3a0d22', '#fff0cf', '#ffe9a8', '#e8641c')):
    """os 3 quadros de impacto (E1). passo 0: fundo vinho e figura creme com raios; 1: invertido; 2: meio a meio. figura = recorte 0..1"""
    H, W = figura.shape; yy, xx = np.mgrid[0:H, 0:W]; a = np.arctan2(yy-c[1], xx-c[0]); d = np.hypot(xx-c[0], yy-c[1]); g = rg(5, passo, 111); ra = np.zeros((H, W))
    for k in range(30): z = g.uniform(-3.14, 3.14); l = g.uniform(.012, .05); ra = np.maximum(ra, (np.abs(np.angle(np.exp(1j*(a-z)))) < l)*(d > H*g.uniform(.10, .24)))
    v, cr, am, la = map(hx, cores); lum = np.clip(im.mean(-1)*3.2, 0, 1); bd = np.clip(cv2.morphologyEx(figura.astype(np.float32), cv2.MORPH_GRADIENT, np.ones((5, 5))), 0, 1); som = np.where(lum > .22, 1., .0)
    F, B = (cr, v) if passo == 0 else (la, am); fig = figura[..., None]; o = B+(F-B)*(ra*.85)[..., None]; o = o*(1-fig)+fig*(F*(.35+.65*som[..., None])+B*(.65-.65*som[..., None])); o = o*(1-bd[..., None])+bd[..., None]*(v*.4); return im*.5+o*.5 if passo == 2 else o
def camera(im, f, treme=0., zoom=1., c=(.5, .5), sem=0, gira=0.):
    """aproxima e treme sem mostrar a borda"""
    H, W = im.shape[:2]; g = rg(f, sem, 121); dx, dy = g.normal(0, 1, 2)*treme*H/1280; z = zoom*(1+abs(treme)*.0035); M = cv2.getRotationMatrix2D((c[0]*W, c[1]*H), gira+g.normal(0, .035)*treme, z); x = np.clip(W/2-c[0]*W, -W*(z-1)*(1-c[0]), W*(z-1)*c[0]); y = np.clip(H/2-c[1]*H, -H*(z-1)*(1-c[1]), H*(z-1)*c[1]); M[0, 2] += x+dx; M[1, 2] += y+dy; return cv2.warpAffine(im.astype(np.float32), M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def revela(im):
    """de luz linear para tela, com as altas luzes dobrando devagar (não estoura em branco chapado)"""
    im = np.maximum(im, 0); im = np.where(im > .70, .70+.30*(1-np.exp(-(im-.70)/.42)), im); return (np.clip(im, 0, 1)**(1/2.2)*255).astype(np.uint8)
