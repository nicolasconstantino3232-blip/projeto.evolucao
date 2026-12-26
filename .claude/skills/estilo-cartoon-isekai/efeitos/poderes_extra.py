"""DEZESSEIS PODERES. python poderes_extra.py <camadas dos cenários> <gestos> <poder> <saída> [ini fim passo]
Cada um: preparação (quadros 0-18), golpe, consequência. Todo poder acende o cenário e deixa sombra da própria cor (luz.py)."""
import sys, os, json, cv2, numpy as np; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); from poderes import *; from luz import Mundo, corpo; from PIL import Image
CC, GT, NP, SAI = sys.argv[1:5]; FX = [int(x) for x in sys.argv[5:8]] or [0, 217 if NP == 'animais' else 75]
cor3 = lambda n, m, o, fim='#101020': dict(nucleo=hx(n), meio=hx(m), fora=hx(o), fim=hx(fim))
VERDE = cor3('#f4ffe0', '#8dff7a', '#1fae4a'); CIANO = cor3('#ffffff', '#7af0ff', '#1a7cff'); MAGENTA = cor3('#fff0ff', '#ff8af0', '#b01aff'); VIOLETA = cor3('#fbf0ff', '#b48aff', '#5a1fe0'); VERM = cor3('#fff0e8', '#ff7a6a', '#e01a2a'); LAVA = cor3('#fff3b8', '#ffa52e', '#ff3a0a')
# poder: (cenário, nome, cor da placa, aproximação, centro x, centro y em pixels do cenário a partir do meio)
INFO = {'invisibilidade': ('cidade', 'INVISIBILIDADE', '#8fe6ff', 1.42, 30, 40), 'clones': ('cidade', 'CLONES', '#ffb04a', 1.12, 20, 40), 'camuflagem': ('pantano', 'CAMUFLAGEM', '#b8f06a', 1.50, -45, -20), 'agua': ('pantano', 'CONTROLE DA ÁGUA', '#6ad8ff', 1.12, -35, -20), 'regeneracao': ('abandonada', 'REGENERAÇÃO', '#8dff7a', 1.42, 25, 40), 'magnetismo': ('abandonada', 'MAGNETISMO', '#ff8a7a', 1.22, 25, 10), 'velocidade': ('deserto', 'SUPERVELOCIDADE', '#7af0ff', 1.12, 0, 40), 'telecinese': ('deserto', 'TELECINESE', '#ff9cf2', 1.22, 10, 20),
 'voz': ('neve', 'SUPER VOZ', '#a8f4ff', 1.18, 70, 60), 'tempo': ('neve', 'PARAR O TEMPO', '#ffe08a', 1.25, 0, 40), 'transformacao': ('vulcao', 'TRANSFORMAÇÃO', '#ffb04a', 1.15, -40, 60), 'armadura': ('vulcao', 'ARMADURA DE LAVA', '#ff9a3c', 1.38, -90, 60), 'teleporte': ('gruta', 'TELEPORTE', '#d49aff', 1.15, 0, 30), 'sombras': ('gruta', 'REI DAS SOMBRAS', '#b48aff', 1.05, -10, -20), 'portal': ('reino', 'PORTAL', '#ffc84a', 1.12, 75, 10), 'voo': ('reino', 'VOO', '#a8e4ff', 1.10, 10, -10), 'animais': ('reino', 'FORMA ANIMAL', '#9dff8a', 1.10, 10, 10)}
CEN, NOMEP, CORP, ZB, CX, CY = INFO[NP]
_a = sys.argv; sys.argv = ['acaba.py', CC, CEN, SAI]; _s = open(f'{AQ}/acaba.py').read(); A = {'__file__': f'{AQ}/acaba.py', '__name__': 'acaba'}; exec(_s[:_s.index('for f in range(*(')], A); sys.argv = _a
W, H, Q, PROF = A['W'], A['H'], 217 if NP == 'animais' else 75, A['I']['prof']; F0 = A['F']; bg, zp, Wb, Hb = A['bg'], A['zp'], A['Wb'], A['Hb']; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); A['NOME'], A['CORN'], A['ROTULO'], A['Q'] = NOMEP, CORP, 'PODER', Q; ESC = W/720
le = lambda p: (lambda i: np.concatenate([(i[..., :3]/255.)**2.2*i[..., 3:]/255., i[..., 3:]/255.], 2).astype(np.float32))(np.asarray(Image.open(p).convert('RGBA'), np.float32))
PT = json.load(open(f'{GT}/{NP}/pontos.json')); NG = max(int(k) for k in PT); blur = lambda m, s: cv2.GaussianBlur(m.astype(np.float32), (0, 0), s*ESC); lum = lambda c: c@np.array([.3, .6, .1], np.float32); rp = rampa
class Vista:
    """câmera de verdade sobre a imagem com distância: anda, aproxima, e sabe onde cada ponto do personagem cai na tela"""
    def __init__(s, tx, ty, tz, z): s.t = (tx, ty, tz); s.z = z; s.rx = (xx-W/2)/z+CX*ESC; s.ry = (yy-H/2)/z+CY*ESC
    def puxa(s, img, q, k=1.): tx, ty, tz = s.t; return cv2.remap(img, ((s.rx*(1-tz/q)+F0*tx/q+Wb/2)*k).astype(np.float32), ((s.ry*(1-tz/q)-F0*ty/q+Hb/2)*k).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    def ponto(s, p, q=PROF): tx, ty, tz = s.t; d = q-tz; return np.array([((p[0]-Wb/2)*q-F0*tx)/d-CX*ESC, ((p[1]-Hb/2)*q+F0*ty)/d-CY*ESC])*s.z+(W/2, H/2)
    def longe(s):
        ub, vb, zo = A['ub'], A['vb'], A['zo']; tx, ty, tz = s.t; d = zo-tz; x = np.round(((ub*zo-F0*tx)/d-CX*ESC)*s.z+W/2-.5).astype(int); y = np.round(((vb*zo+F0*ty)/d-CY*ESC)*s.z+H/2-.5).astype(int); r = np.zeros(H*W, np.float32); ok = (x >= 0) & (x < W-2) & (y >= 0) & (y < H-2) & (d > .3); k = y[ok]*W+x[ok]; r[np.stack([k+i+j*W for i in (0, 1) for j in (0, 1)], 1).ravel()] = np.repeat(zo[ok], 4); r = r.reshape(H, W)
        for _ in range(40):
            b = r == 0
            if not b.any(): break
            r = np.where(b, cv2.dilate(r, np.ones((5, 5))), r)
        return cv2.medianBlur(r, 3)
class Chao(Mundo):
    """forma 3D do cenário tirada da distância: é o que deixa a luz do poder fazer sombra"""
    def __init__(s, v, zm, pe):
        s.W, s.H = W, H; s.k = F0*v.z; s.c = (W-2*CX*ESC*v.z, H-2*CY*ESC*v.z); z = zm[::2, ::2]; x = xx[::2, ::2]-s.c[0]/2; y = yy[::2, ::2]-s.c[1]/2; d = PROF-v.t[2]; s.alt = (pe[1]-s.c[1]/2)/s.k*d; s.cam = np.array([0., 0., s.alt]); P = np.stack([x/s.k*z, z, s.alt-y/s.k*z], -1).astype(np.float32); G = cv2.GaussianBlur(P, (0, 0), 2.2); n = np.cross(np.gradient(G, axis=1), np.gradient(G, axis=0)); n /= np.linalg.norm(n, axis=-1, keepdims=True)+1e-6; n = np.where((np.sum(n*(s.cam-P), -1) < 0)[..., None], -n, n); s.P = s.Ps = P; s.N = n.astype(np.float32); s.vale = (z < 40).astype(np.float32); s.ch = (P[..., 2] < .5) & (n[..., 2] > .55); s.arv = []; s.prof = d; s.xp = (pe[0]-s.c[0]/2)/s.k*d
    def mundo(s, p, y): return np.array([(p[0]-s.c[0]/2)/s.k*y, y, s.alt-(p[1]-s.c[1]/2)/s.k*y])
    def sombra(s, L, corpos, tronco=True): a = (s.W, s.H); s.W, s.H = s.c; r = super().sombra(L, corpos, tronco); s.W, s.H = a; return r
class Papel:
    """peças opacas desenhadas (pedra, metal, folha) com traço escuro; entram de uma vez só"""
    def __init__(s): s.c = np.zeros((H, W, 3), np.uint8); s.a = np.zeros((H, W), np.uint8); s.tem = False
    def poli(s, P, cor, a=255):
        P = (np.asarray(P, float)*16).round().astype(np.int32)
        if np.abs(P).max() > 9e4: return
        s.tem = True; cv2.fillPoly(s.c, [P], tuple(int(v*255) for v in (np.clip(cor, 0, 1)**(1/2.2))), cv2.LINE_AA, 4); cv2.fillPoly(s.a, [P], int(a), cv2.LINE_AA, 4)
    def linha(s, P, cor, g, fecha=False): P = (np.asarray(P, float)*16).round().astype(np.int32); g = max(1, int(round(g*ESC))); cv2.polylines(s.c, [P], fecha, tuple(int(v*255) for v in (np.clip(cor, 0, 1)**(1/2.2))), g, cv2.LINE_AA, 4); cv2.polylines(s.a, [P], fecha, 255, g, cv2.LINE_AA, 4)
    def cola(s, t):
        if s.tem: a = s.a.astype(np.float32)[..., None]/255; c = (s.c.astype(np.float32)/255)**2.2; t.tinta[..., :3] = t.tinta[..., :3]*(1-a)+c*a; t.tinta[..., 3:] = t.tinta[..., 3:]*(1-a)+a
TRA = hx('#0c0a14')
def pedra(p, c, r, an, cor, s=0, brilho=None):
    g = rg(s, 77); n = 7; a = np.linspace(0, 6.283, n, endpoint=False)+g.uniform(-.25, .25, n)+an; R_ = r*g.uniform(.78, 1.12, n); P = np.stack([c[0]+np.cos(a)*R_, c[1]+np.sin(a)*R_*.9], 1); m = np.array([c[0]-r*.12, c[1]-r*.22]); I_ = P*.45+m*.55
    if brilho is not None: p.poli((P-c)*1.16+c, brilho)
    p.poli((P-c)*1.07+c, TRA)
    for i in range(n): j = (i+1) % n; v = (P[i]+P[j])/2-c; l = np.clip(.55-v[1]/r*.38-v[0]/r*.16, .16, 1.1); p.poli([P[i], P[j], I_[j], I_[i]], np.asarray(cor)*l)
    p.poli(I_, np.asarray(cor)*1.12)
def metal(p, c, r, an, vira, tipo, brilho=None):
    """porca, engrenagem, parafuso, chapa, cano: gira no espaço (vira achata a peça)"""
    a = lambda n: np.linspace(0, 6.283, n, endpoint=False); q = max(.18, abs(np.cos(vira))); lado = lambda P: (lambda x, y: np.stack([c[0]+x*np.cos(an)-y*np.sin(an), c[1]+x*np.sin(an)+y*np.cos(an)], 1))(P[:, 0], P[:, 1]*q); fur = None; A1, A2, A3 = hx('#4c5a70'), hx('#98a8bc'), hx('#eef4fa')
    if tipo == 0: P = np.stack([np.cos(a(6)), np.sin(a(6))], 1)*r; fur = .45
    elif tipo == 1: z = a(32); k = np.where(np.arange(32) % 4 < 2, 1.12, .84); P = np.stack([np.cos(z)*k, np.sin(z)*k], 1)*r; fur = .34
    elif tipo == 2: P = np.array([(-1.3, -.2), (.7, -.2), (.7, -.5), (1.25, -.5), (1.25, .5), (.7, .5), (.7, .2), (-1.3, .2)])*r; q = 1.; A2 = hx('#b08a5a'); A1 = hx('#5a3e28')
    elif tipo == 3: P = np.array([(-1.2, -.8), (.3, -.95), (1.25, -.4), (1., .85), (-.4, .7), (-1.1, .95)])*r; A2 = hx('#a86a44'); A1 = hx('#5c3222')
    else: P = np.array([(-1.6, -.26), (1.6, -.26), (1.6, .26), (-1.6, .26)])*r; q = 1.
    f = lado(P); e = np.array([0, r*.26])
    if brilho is not None: p.linha(f, brilho, 7, True); p.linha(f+e, brilho, 7, True)
    p.linha(f+e, TRA, 4, True); p.poli(f+e, A1); p.linha(f, TRA, 3, True); p.poli(f, A2); p.poli((f-c)*.80+c-(r*.05, r*.07), A2*1.35); m = lado(P*.80); p.linha([m[0]*.7+m[1]*.3, m[1]*.85+m[2]*.15], A3, 2.4)
    if fur: b = lado(np.stack([np.cos(a(18)), np.sin(a(18))], 1)*r*fur); p.poli(b, TRA); p.poli(b+(0, r*.10), hx('#1c2230'))
_CEL = {}
def celulas(tam, s=0):
    """placas irregulares: (id aleatório 0..1, distância até a borda, sombra da placa)"""
    if (tam, s) in _CEL: return _CEL[tam, s]
    g = rg(s, 88); h, w = H//2+80, W//2+80; ny, nx = int(h/tam)+3, int(w/tam)+3; best = np.full((h, w), 1e9, np.float32); seg = best.copy(); ids = np.zeros((h, w), np.int32); Y, X = np.mgrid[0:h, 0:w].astype(np.float32); V_ = g.random(ny*nx).astype(np.float32); D = np.zeros((h, w, 2), np.float32); X = X+3*np.sin(Y*.05); cx = np.zeros(ny*nx); cy = cx.copy()
    for i in range(ny*nx): cx[i] = (i % nx-1+g.uniform(-.38, .38)+.5*(i//nx % 2))*tam; cy[i] = (i//nx-1+g.uniform(-.38, .38))*tam
    for i in range(ny*nx):
        a, b, c, d = [int(max(0, v)) for v in (cy[i]-2.4*tam, cy[i]+2.4*tam, cx[i]-2.4*tam, cx[i]+2.4*tam)]
        if b == 0 or d == 0: continue
        q = np.hypot(X[a:b, c:d]-cx[i], Y[a:b, c:d]-cy[i]); m = q < best[a:b, c:d]; seg[a:b, c:d] = np.where(m, best[a:b, c:d], np.minimum(seg[a:b, c:d], q)); best[a:b, c:d] = np.where(m, q, best[a:b, c:d]); ids[a:b, c:d] = np.where(m, i, ids[a:b, c:d])
    bo = (seg-best)/tam; so = (Y-cy[ids])/tam*.6+(X-cx[ids])/tam*.35; _CEL[tam, s] = [cv2.resize(q.astype(np.float32), (W+160, H+160), interpolation=cv2.INTER_LINEAR if n else cv2.INTER_NEAREST) for n, q in enumerate((V_[ids], bo, so))]; return _CEL[tam, s]
def presa(tam, c, s=0): dx, dy = int(80-np.clip(c[0]-W/2, -79, 79)), int(80-np.clip(c[1]-H/2, -79, 79)); return [q[dy:dy+H, dx:dx+W] for q in celulas(tam, s)]
class Quadro: pass
def gente(f):
    f = int(np.clip(f, 0, NG)); return cv2.resize(E.v.puxa(le(f'{GT}/{NP}/{f:03d}.png'), np.full((H, W), PROF, np.float32)), (W, H)).clip(0, 1)
def move(im, dx=0., dy=0., sx=1., sy=None, c=None, vira=False, gira=0.):
    sy = sx if sy is None else sy; c = E.pe if c is None else c; k = -1 if vira else 1; g = np.deg2rad(gira); M = np.array([[np.cos(g)*sx*k, -np.sin(g)*sy, 0], [np.sin(g)*sx*k, np.cos(g)*sy, 0]], np.float32); M[:, 2] = np.asarray(c)+(dx, dy)-M[:, :2]@np.asarray(c); return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR)
def sobre(b, i, k=1.): return b*(1-i[..., 3:]*k)+i[..., :3]*k
def fumaca(t, c, f, ini, r=120., dur=24, cor=('#8a86a8', '#e8e6f4'), n=11, s=0):
    """nuvem pintada: bolas que se fundem, luz de cima, e ela se desfaz abrindo buracos"""
    w = f-ini
    if w < 0 or w > dur or c[0] < -r*2 or c[0] > W+r*2: return
    g = rg(ini, s, 131); u = w/dur; L = []; ab = sai(min(1, w/8)); R_ = r*ESC
    n = max(5, n-3)
    for k in range(n): a = k*2.4+g.uniform(-.3, .3); d = R_*np.sqrt((k+.3)/n)*.95*ab; q = R_*g.uniform(.44, .72)*(.45+.55*ab)*(1+.25*u); L.append((c[0]+np.cos(a)*d*(1+.35*u), c[1]+np.sin(a)*d*.66-u*52*ESC, q))
    x0, x1 = [int(np.clip(c[0]+q*R_*2.4, 0, W)) for q in (-1, 1)]; y0, y1 = [int(np.clip(c[1]+q*R_*2.2-30*ESC, 0, H)) for q in (-1, 1)]
    if x1-x0 < 4 or y1-y0 < 4: return
    B_ = max(1.5, R_*.15); h = np.zeros((y1-y0, x1-x0), np.float32)
    for x, y, q in L: h = np.maximum(h, np.sqrt(np.clip(1-((xx[y0:y1, x0:x1]-x)**2+(yy[y0:y1, x0:x1]-y)**2)/(q*q), 0, 1)))
    ru_ = np.roll(RUI, (int(w*1.5*ESC), s*97), (0, 1))[y0:y1, x0:x1]; h = cv2.GaussianBlur(h, (0, 0), B_*.5)+.07*ru_; som = max(0., (u-.30)/.70); a = np.clip((h-.26-som*.8-som*.40*ru_)/(.10+.25*som), 0, 1)*(1-rampa(u, .30, 1.)*.75)*.93; gy, gx = np.gradient(cv2.GaussianBlur(h, (0, 0), B_*.55)); n_ = .52+(gy*.9+gx*.45)*R_*.50; k1 = np.clip((n_-.40)/.20, 0, 1)[..., None]; k2 = np.clip((n_-.80)/.10, 0, 1)[..., None]; es, cl = hx(cor[0]), hx(cor[1]); m_ = (es+cl)*.5; c_ = es*.80+(m_-es*.80)*k1; c_ = c_+(cl-c_)*np.clip((n_-.55)/.30, 0, 1)[..., None]; c_ = c_+(np.minimum(cl*1.12, 1)-c_)*k2; a = a[..., None]; T_ = t.tinta[y0:y1, x0:x1]; T_[..., :3] = T_[..., :3]*(1-a)+c_*a; T_[..., 3:] = T_[..., 3:]*(1-a)+a
def agua(im, m, f, tom=('#0d5f7a', '#4fd0e8')):
    """água de desenho: entorta o que está atrás, borda escura, faixa clara e brilho branco"""
    h = blur(m, 6); a = np.clip((h-.42)/.10, 0, 1); gy, gx = np.gradient(blur(np.minimum(h, 1.3), 5)); k = 520*ESC; r = cv2.remap(im.astype(np.float32), (xx+gx*k).astype(np.float32), (yy+gy*k).astype(np.float32), 1, borderMode=cv2.BORDER_REFLECT); n = (gy*.9+gx*.45)*30*ESC; c = r*.55+hx(tom[0])*.45; ond = np.sin(yy*.05/ESC+xx*.02+f*.6+6*gx*40)*.5+.5; c = c+(hx(tom[1])-c)*(np.clip(n*1.4+.10+.12*ond, 0, .75))[..., None]; c = c+np.clip((n-.62)/.10, 0, 1)[..., None]*.85; bo = np.clip(1-np.abs(h-.50)/.07, 0, 1)*.55; c = c*(1-bo[..., None])+hx('#063244')*bo[..., None]; c = c+(np.clip(1-np.abs(h-.60)/.035, 0, 1)*.30)[..., None]*hx('#c8f8ff'); return im*(1-a[..., None])+c*a[..., None]
def bolas(L): # campo de gotas que se fundem
    m = np.zeros((H, W), np.float32)
    for x, y, r in L:
        if r > .8 and -200 < x < W+200 and -200 < y < H+200: cv2.circle(m, (int(x*8), int(y*8)), int(r*8), 1., -1, cv2.LINE_AA, 3)
    return m
sua_ = lambda f, a, b: sua(rp(f, a, b)); pul = lambda f, a, b, c, d: sua(rp(f, a, b))*(1-sua(rp(f, c, d)))
# ================= OS PODERES (E.f quadro, E.im cenário, E.g personagem, E.t na frente, E.b atrás) =================
def invisibilidade(E):
    f, a = E.f, E.g[..., 3]; n = E.rui; d = np.hypot(xx-E.mD[0], yy-E.mD[1])/(620*ESC)+n*.16; some = np.clip((sua(rp(f, 18, 36))*1.3-d)/.05, 0, 1)*(f > 18); volta = np.clip((sua(rp(f, 50, 63))*1.3-d)/.05, 0, 1)*(f > 50); m = some*(1-volta); q = lambda k: np.exp(-((k*1.3-d)/.028)**2)*(.02 < k < .99); fio = (q(sua(rp(f, 18, 36)))+q(sua(rp(f, 50, 63))))*a
    b = blur(a, 9); gy, gx = np.gradient(b); k = 700*ESC*(1+.15*np.sin(f*.5)); vid = cv2.remap(E.im.astype(np.float32), (xx+gx*k).astype(np.float32), (yy+gy*k).astype(np.float32), 1, borderMode=cv2.BORDER_REFLECT); bo = np.clip(a-blur(a, 3.4), 0, 1)*2; vid = vid*1.12+hx('#9fdcff')*.020+(bo*(.5+.5*np.sin(yy*.03+xx*.02-f*.5)))[..., None]*hx('#a8ecff')*.55; lin = np.clip(.16-lum(E.g[..., :3])*2.2, 0, .16)*a; vid = vid*(1-lin[..., None]*1.6)
    E.im = E.im*(1-(a*m)[..., None])+vid*(a*m)[..., None]; E.g = E.g*(1-m)[..., None]; hexa = (celulas(9, 2)[0][80:80+H, 80:80+W] > .35)*1.; E.t.soma(fio*hexa, CIANO['meio'], 1.6, True); E.t.soma(fio, CIANO['fora'], .7)
    for i in (18, 50): estrela(E.t, E.mD, f, i, 150, CIANO, 12, 6); onda(E.t, E.mD, f, i, 330, 13, CIANO, 1., 20)
    E.luz(E.mD, CIANO, .8*(pul(f, 14, 18, 24, 36)+pul(f, 48, 51, 55, 64)), 330)
    if f > 26: # a chuva bate no corpo que ninguém vê
        g = rg(f, 3); top = np.argmax(a > .5, 0); L = []
        for _ in range(26): x = int(g.integers(0, W)); y = top[x]; (y > 0) and L.extend([[(x, y), (x+s*g.uniform(4, 10)*ESC, y-g.uniform(5, 14)*ESC), (x+s*2, y-1)] for s in (-1, 1)])
        L and E.t.soma(E.t.mascara(L), hx('#dcecff'), .8*(m.max()), True)
def clones(E):
    f = E.f; g0 = E.g; faiscas_eletricas(E.t, E.pei, 60, f, 3, pul(f, 6, 14, 22, 26), CIANO) if f < 26 else None; L = [(-150, -34, .86, 5, 1), (152, -38, .86, 9, 0), (-262, -66, .74, 2, 0), (268, -70, .74, 7, 1)]
    for i, (dx, dy, s, at, vi) in sorted(enumerate(L), key=lambda z: z[1][2]):
        q = f-24-i*2
        if q < 0: continue
        k = sai(rp(q, 0, 9)); z = ZB*ESC; h = gente(max(26, f-at)); d = .55+.45*s; 
        for r_ in range(3 if q < 9 else 0): j = move(gente(24), dx*z*k*(.3+.2*r_), dy*z*k, 1+(s-1)*k, vira=bool(vi)); E.b.pinta(j[..., 3], hx('#ffb04a'), .18)
        j = move(h, dx*z*k, dy*z*k, 1+(s-1)*k, vira=bool(vi)); E.im = sobre(E.im, np.concatenate([j[..., :3]*d, j[..., 3:]], 2), k**.5); c = E.pe+np.array([dx*z, dy*z-70*z*s]); fumaca(E.t if i < 2 else E.b, c, f, 27+i*2, 96*s*z, 20, ('#a07ab8', '#f2dcff'), 10, i)
        if 27+i*2 <= f < 40: E.luz(c, LUZ, .45*(1-rp(f, 27+i*2, 40)), 260, PROF+.5)
    fumaca(E.b, E.pei+(0, 60*ESC), f, 24, 130*ZB*ESC, 18, ('#a07ab8', '#f2dcff')); estrela(E.b, E.pei, f, 24, 300, LUZ, 16, 6); onda(E.b, E.pe, f, 24, 420, 14, LUZ, .24); E.luz(E.pei, LUZ, 1.*pul(f, 10, 24, 26, 40), 380); E.treme = 9*(1-rp(f, 24, 34))*(f >= 24)
def camuflagem(E):
    f, a = E.f, E.g[..., 3]; V_, bo, so = presa(11, E.pei, 4); u = (E.pe[1]-yy)/max(1, E.pe[1]-E.cab[1]+110*ESC); k = np.clip((sua(rp(f, 16, 44))*1.5-u-V_*.35)/.10, 0, 1)*(1-np.clip((sua(rp(f, 66, 74))*1.5-(1-u)-V_*.35)/.10, 0, 1)); L = lum(E.g[..., :3]); c = E.g[..., :3]
    f2 = blur(E.im, 1.)*(np.clip(.72+L*1.6, .6, 1.25))[..., None]*(1-.16*np.clip(1-bo*5, 0, 1))[..., None]; tra = np.clip(1-L*30, 0, 1)*a*.55; f2 = f2*(1-tra[..., None]); d = np.hypot(xx-E.cab[0], yy-E.cab[1]+20*ESC); olho = np.clip(blur(((c.min(-1) > .50) & (d < 95*ZB*ESC)).astype(np.float32), 2.5)*4, 0, 1); k = k*(1-olho)
    arco = np.stack([.5+.5*np.sin(V_*19+f*.9+p) for p in (0, 2.1, 4.2)], -1).astype(np.float32)**2; tr = np.exp(-((k-.5)/.33)**2)*a; E.g = np.concatenate([c*(1-k[..., None])+f2*a[..., None]*k[..., None]+(arco*.55+.10)*tr[..., None]*.8, a[..., None]], 2)
    y = E.pe[1]-(sua(rp(f, 16, 44))*1.35-.1)*(E.pe[1]-E.cab[1]+110*ESC)
    if 16 <= f < 46: E.luz((E.pe[0], y), VERDE, .5*pul(f, 16, 20, 40, 46), 300); E.t.soma(np.exp(-((yy-y)/(5*ESC))**2)*blur(a, 5), VERDE['meio'], .9); brasas(E.t, (E.pe[0], y), f, 16+(f-16)//8*8, 12, 1, 16, VERDE, .6, .8)
    if 44 <= f < 66: # mosca passeia sem perceber
        w = (f-44)/22; p = Papel(); x, y = E.cab[0]+(-260+360*w)*ESC, E.cab[1]+(-60+40*np.sin(w*9))*ESC; z = np.linspace(0, 6.283, 14); [p.poli(np.stack([x+s*7*ESC+np.cos(z)*8*ESC, y-7*ESC-abs(np.sin(f*2.))*5*ESC+np.sin(z)*4*ESC], 1), hx('#dff4ff')) for s in (-1, 1)]; p.poli(np.stack([x+np.cos(z)*8*ESC, y+np.sin(z)*6*ESC], 1), TRA); p.cola(E.t)
def controle_agua(E):
    f = E.f; z = ZB*ESC; L, L2 = [], []; topo = (E.mE+E.mD)/2+(0, -105*z); so = sua(rp(f, 8, 30)); tiro = rp(f, 51, 60)
    if f < 52:
        for s in (-1, 1):
            for i in range(110):
                u = i/109
                if u > so*1.02: break
                w = (1-u)**1.2; an = u*8.5+f*.20+(0 if s > 0 else 3.14); x = E.pe[0]+s*330*w*w*z+np.cos(an)*(150*np.clip(u*4, 0, 1)*(1-.55*u))*z; y = E.pe[1]+40*z*(1-u)+(topo[1]-E.pe[1]-40*z)*u+np.sin(an)*26*z; x = x*(1-u**5)+topo[0]*u**5; (L if np.sin(an) > -.15 or u < .15 else L2).append((x, y, (27-9*u+5*np.sin(u*22-f*.8))*z*min(1, (so*1.02-u)*7+.25)))
            for k in range(7): b = (f*.05+k*.37) % 1; L.append((E.pe[0]+s*(290+60*np.sin(k*7))*z, E.pe[1]+(35-150*b*(1-b)*2)*z, 9*z*so))
        r = 92*z*sua(rp(f, 22, 46)); L += [(topo[0]+np.cos(k*1.05+f*.2)*r*.36, topo[1]+np.sin(k*1.05+f*.2)*r*.30, r*.78) for k in range(6)]
    if 50 <= f < 64: # esfera voa para a câmera
        c = topo+(np.array([W/2, H*.52])-topo)*sai(tiro); r = z*(92+620*tiro**2.2); L += [(c[0]+np.cos(k*.9+f)*r*.34, c[1]+np.sin(k*.9+f)*r*.3, r*.8) for k in range(7)] if tiro < 1 else []
        L += [(topo[0]+(c[0]-topo[0])*u, topo[1]+(c[1]-topo[1])*u, 26*z*u) for u in np.linspace(0, 1, 12)] if tiro < .8 else []
    E.im = agua(E.im, bolas(L2), f) if L2 else E.im; fr = bolas(L)
    if f >= 59: # escorre pela lente
        g = rg(5, 9); w = f-59; k = 1-rp(w, 0, 15)
        for i in range(70): x, y0, r = g.uniform(0, W), g.uniform(-.1, 1)*H, g.uniform(8, 44)*z*k; [cv2.circle(fr, (int(x+6*np.sin(j+w*.3)), int(y0+w*w*.5*g.uniform(.6, 1.6)*ESC-j*r*.55)), int(max(1, r*(1-j*.16))), 1., -1, cv2.LINE_AA) for j in range(5)]
    E.fim = lambda im: agua(im, fr, f); E.luz(topo, CIANO, .75*pul(f, 14, 36, 54, 66), 380); suga(E.t, topo, 190*z, f, 14, 16, CIANO, pul(f, 14, 24, 44, 50)); E.treme = 3*pul(f, 10, 20, 44, 50)+15*pul(f, 51, 53, 58, 70); onda(E.b, E.pe, f, 10, 420, 18, CIANO, .22); onda(E.t, topo, f, 51, 520, 12, CIANO, 1., 30)
def regeneracao(E):
    f, a = E.f, E.g[..., 3]; z = ZB*ESC; cura = sua(rp(f, 22, 46)); lin_y = E.pe[1]+20*z-cura*(E.pe[1]-E.cab[1]+130*z); p = Papel(); g = rg(3, 4)
    for q, (dx, dy, an, c) in enumerate([(-22, -8, .9, 34), (12, 22, 1.1, 40), (-14, 48, .7, 26)]+[(-20, 12, .8, 22), (24, 2, 1.2, 18)]): # arranhões no tronco e no rosto
        o = E.pei if q < 3 else E.cab+(0, 6*z); m = o+np.array([dx, dy])*z; k = np.clip((m[1]-lin_y+30*z)/(60*z), 0, 1); k = 1-k if f > 20 else 1.
        for j in range(2 if q < 3 else 1):
            if k > .05: v = np.array([np.cos(an), np.sin(an)])*c*z*.5*k; o2 = m+(j*9*z, 0); n_ = np.array([-v[1], v[0]])*.14; p.poli([o2-v, o2+n_, o2+v, o2-n_], hx('#7a1424') if q < 3 else hx('#b03a3a'))
    p.cola(E.t); m = E.t.tinta[..., 3:]*a[..., None]; E.g = np.concatenate([E.g[..., :3]*(1-m)+E.t.tinta[..., :3]*a[..., None], E.g[..., 3:]], 2); E.t.tinta[:] = 0
    if 18 < f < 60:
        k = pul(f, 18, 26, 48, 60); fx = np.exp(-((yy-lin_y)/(16*z))**2)*a; ab = np.clip((yy-lin_y)/(200*z), 0, 1); rast = np.where(yy > lin_y, np.exp(-(yy-lin_y)/(90*z)), 0)*a; ve = np.clip(np.sin(xx*.09/ESC+3*np.sin(yy*.02/ESC-f*.3)), 0, 1)**3; E.t.soma(fx, VERDE['meio'], 1.4); E.t.soma(rast*(.25+.75*ve), VERDE['fora'], .9*k); aura(E.b, a, f, .8*k, VERDE, E.pei); onda(E.b, E.pe, f, 22, 380, 18, VERDE, .24); onda(E.b, E.pe, f, 34, 380, 18, VERDE, .24)
        P = []
        for i in range(16): h = rg(i, 6); v = 26; u = ((f+h.random()*v) % v)/v; x = E.pe[0]+h.uniform(-150, 150)*z+8*np.sin(f*.2+i); y = E.pe[1]-u*430*z+20*z; r = h.uniform(6, 13)*z*np.sin(np.pi*u); P += [[(x-r, y-r*.32), (x+r, y-r*.32), (x+r, y+r*.32), (x-r, y+r*.32)], [(x-r*.32, y-r), (x+r*.32, y-r), (x+r*.32, y+r), (x-r*.32, y+r)]]
        E.t.soma(E.t.mascara(P), VERDE['meio'], .95*k, True); E.luz((E.pe[0], np.clip(lin_y, 0, H)), VERDE, .95*k, 420)
    p = Papel() # a vida se espalha: flores nascem em volta
    for i in range(13):
        h = rg(i, 12); x = E.pe[0]+(-190+31*i+h.uniform(-9, 9))*z; y = E.pe[1]+h.uniform(-14, 34)*z; k = sai(rp(f, 30+abs(i-6)*1.6, 46+abs(i-6)*1.6))
        if k <= 0 or abs(i-6) < 1: continue
        al = h.uniform(30, 62)*z*k; ba = np.sin(f*.12+i)*5*z*k; c_ = [(x+ba*u*u, y-al*u) for u in np.linspace(0, 1, 6)]; p.linha(c_, TRA, 6*z/ESC); p.linha(c_, hx('#3f9a3a'), 3.4*z/ESC); m = np.array(c_[-1]); r = 10*z*k
        for j in range(5): b = j*1.257+i; c2 = m+np.array([np.cos(b), np.sin(b)*.8])*r; q = np.linspace(0, 6.283, 12); p.poli(np.stack([c2[0]+np.cos(q)*r*.78, c2[1]+np.sin(q)*r*.7], 1), TRA); p.poli(np.stack([c2[0]+np.cos(q)*r*.62, c2[1]+np.sin(q)*r*.55], 1), hx(('#ff8ab4', '#ffe066', '#c0a0ff')[i % 3]))
        q = np.linspace(0, 6.283, 12); p.poli(np.stack([m[0]+np.cos(q)*r*.5, m[1]+np.sin(q)*r*.45], 1), hx('#fff4c0'))
    p.cola(E.b); vida = .16+.84*cura; c = np.array([E.cab[0], E.cab[1]-122*z]); L_, h_ = 88*z, 9*z; p = Papel(); cx = lambda x0, x1, e: [(c[0]+x0-e, c[1]-h_-e), (c[0]+x1+e, c[1]-h_-e), (c[0]+x1+e, c[1]+h_+e), (c[0]+x0-e, c[1]+h_+e)]; p.poli(cx(-L_, L_, 4*z), TRA); p.poli(cx(-L_, L_, 0), hx('#3a2030')); cv_ = hx('#ff3a4a')*(1-cura)+hx('#5af06a')*cura; p.poli(cx(-L_, -L_+2*L_*vida, 0), cv_); p.poli([(c[0]-L_, c[1]-h_), (c[0]-L_+2*L_*vida, c[1]-h_), (c[0]-L_+2*L_*vida, c[1]-h_*.3), (c[0]-L_, c[1]-h_*.3)], np.minimum(cv_*1.6+.1, 1)); p.cola(E.t); estrela(E.t, E.mE, f, 56, 150, VERDE, 12, 6)
def magnetismo(E):
    f = E.f; z = ZB*ESC; pf, pt = Papel(), Papel(); ergue, junta = sua(rp(f, 14, 38)), rp(f, 50, 56)**2; alvo = E.pei+(0, -8*z) if f < 56 else (E.mE+E.mD)/2; alvo = np.array([E.pei[0]+6*z, E.pei[1]-215*z]); N = 22
    for i in range(N):
        g = rg(i, 21); a = i/N*6.283*3+f*(.10+.05*ergue)+g.uniform(0, 1); R_ = g.uniform(150, 235)*z; x0, y0 = E.pe[0]+g.uniform(-290, 290)*z, E.pe[1]+g.uniform(-6, 70)*z; ox, oy = E.pei[0]+np.cos(a)*R_, E.pei[1]+(np.sin(a)*46+g.uniform(-125, 95))*z; k = np.clip(ergue*1.5-g.random()*.5, 0, 1); k = k*k*(3-2*k); x, y = x0+(ox-x0)*k, y0+(oy-y0)*k-60*z*np.sin(np.pi*k); x, y = x+(alvo[0]-x)*junta, y+(alvo[1]-y)*junta; r = g.uniform(11, 22)*z*(1-.35*junta); tre = np.sin(f*2.3+i)*2.5*z*(8 <= f < 20)
        if f >= 56: an_ = i*2.4; u = np.sqrt(i/N); x, y = alvo[0]+np.cos(an_)*u*48*z, alvo[1]+np.sin(an_)*u*48*z+3*z*np.sin(f*.3)
        metal((pt if np.sin(a) < 0 and f < 50 else pf), (x+tre, y), r, a*1.3+i if f < 56 else i*1.7+f*.06, f*.12*g.uniform(.5, 1.5)+i, i % 5, (hx('#ff5a4a') if i % 2 else hx('#5a9cff')) if k > .1 else None)
    pt.cola(E.b); pf.cola(E.t); k = pul(f, 14, 22, 52, 58)
    if k > 0: # linhas de campo entre as mãos
        P = [[], []]
        for i in range(9):
            for s in (-1, 1): q = np.linspace(0, np.pi, 40); R_ = (46+i*34)*z; an = f*.05*s; x = E.pei[0]+s*np.sin(q)**1.3*R_*1.15; y = E.pei[1]-np.cos(q)*R_*(.95+.05*np.sin(f*.4+i)); u = ((q/np.pi*3-f*.09*s+i*.3) % 1); P[s > 0].append(_fita_(np.stack([x, y], 1), 2.6*z*u*np.sin(q)))
        E.b.soma(E.b.mascara(P[0]), hx('#ff4a3a'), .9*k, True); E.b.soma(E.b.mascara(P[1]), hx('#3a8cff'), .9*k, True); E.luz(E.mE, VERM, .55*k, 300); E.luz(E.mD, CIANO, .55*k, 300); [faiscas_eletricas(E.t, m, 34*z, f, 2, k, c) for m, c in ((E.mE, VERM), (E.mD, CIANO))]
    if f >= 56: onda(E.t, alvo, f, 56, 420, 14, CIANO, 1., 30); estrela(E.t, alvo, f, 56, 270, LUZ, 16, 7); brasas(E.t, alvo, f, 56, 44, 1, 20, LUZ, -1.2, 1.3); faiscas_eletricas(E.t, alvo, 78*z, f, 4, 1-rp(f, 60, 75)*.6, CIANO); E.luz(alvo, CIANO, 1.*(1-.6*rp(f, 56, 75)), 420)
    E.treme = 2*k+14*(1-rp(f, 56, 66))*(f >= 56)
_fita_ = lambda P, w: (lambda d: (lambda n: np.concatenate([P+n*w[:, None]*.5, (P-n*w[:, None]*.5)[::-1]]))(np.stack([-d[:, 1], d[:, 0]], 1)/(np.linalg.norm(d, axis=1, keepdims=True)+1e-6)))(np.gradient(P, axis=0))
def velocidade(E):
    f = E.f; z = ZB*ESC; fora = W*.95
    def lugar(q): # (x, espelho, escala, altura) em cada passada
        if q < 20: return 0., 0, 1., 0.
        if q < 26: return fora*((q-20)/6)**1.5, 0, 1., 0.
        if q < 35: return -fora+2*fora*(q-26)/9, 0, .72, -62*z
        if q < 44: return fora-2*fora*(q-35)/9, 1, 1.35, 88*z
        if q < 53: return -fora+2*fora*(q-44)/9, 0, .55, -92*z
        return -fora*(1-sai(min(1, (q-53)/9))), 0, 1., 0.
    x, vi, s, dy = lugar(f); vel = 0 if f < 20 else abs(lugar(f+.5)[0]-lugar(f-.5)[0]) if lugar(f+.5)[2] == lugar(f-.5)[2] == s else 160*ESC; g0 = E.g
    for k in range(6, 0, -1): # rastro de imagens: a mesma corrida, atrasada, cada uma de uma cor
        q = f-k*.9
        if q < 20 or f > 66: continue
        X = lugar(q)
        if X[2] != s: continue
        j = move(gente(int(q)), X[0], dy, s, vira=bool(vi)); c = CIANO['meio']*(1-k/6)+MAGENTA['meio']*(k/6); L_ = np.clip(lum(j[..., :3])*2.6+.16, 0, 1.1)[..., None]*j[..., 3:]; o = .80*(1-k/7.5); E.b.tinta[..., :3] = E.b.tinta[..., :3]*(1-j[..., 3:]*o)+L_*c*o; E.b.tinta[..., 3:] = E.b.tinta[..., 3:]*(1-j[..., 3:]*o)+j[..., 3:]*o; E.b.soma(np.clip(j[..., 3]-blur(j[..., 3], 3), 0, 1), c, .8*o, True)
    j = move(g0, x, dy, s, vira=bool(vi))
    if vel > 20*ESC: n = int(min(61, vel*.35))|1; K = np.zeros((n, n), np.float32); K[n//2] = 1/n; b_ = cv2.filter2D(j, -1, K); j = j*.55+b_*.45
    E.g = j; pe = E.pe+(x, dy); di = -1 if vi else 1; pf = Papel()
    if 20 <= f < 62: # fita de luz no caminho e poeira
        q = np.linspace(0, 1, 40); L0 = 520*z
        for i, (h, c) in enumerate(((-60, CIANO), (-120, MAGENTA), (-185, CIANO))): P = np.stack([pe[0]-di*q*L0, pe[1]+h*z*s+np.sin(q*9-f*1.1+i*2)*13*z*q], 1); E.b.soma(E.b.mascara([_fita_(P, (1-q)*9*z*s)]), c['meio'], 1.1, True); E.b.soma(E.b.mascara([_fita_(P, (1-q)*26*z*s)]), c['fora'], .5)
        E.luz((np.clip(pe[0], 40, W-40), pe[1]-110*z*s), CIANO, .7, 330); raio(E.b, (pe[0]-di*420*z, pe[1]-150*z*s), (pe[0], pe[1]-150*z*s), f, 5, .8, 3, .10, CIANO)
        riscos(E.t, (W/2, H/2), f, 26, .5, hx('#e8fbff'))
    for i, (q0, xx0, dy0, s0) in enumerate(((20, 0, 0, 1), (28, -150, -62, .72), (31, 160, -62, .72), (37, 170, 88, 1.35), (40, -150, 88, 1.35), (46, -150, -92, .55), (49, 160, -92, .55), (57, -60, 0, 1.))): fumaca(E.b if s0 < 1.2 else E.t, E.pe+np.array([xx0*z, dy0*z-14*z]), f, q0, 60*z*s0, 20, ('#c89058', '#ffe6bc'), 8, i)
    if f < 20: k = rp(f, 4, 19); faiscas_eletricas(E.t, E.qua, 95*z, f, int(2+4*k), k, CIANO); aura(E.b, E.g[..., 3], f, .7*k, CIANO, E.pei); E.luz(E.pei, CIANO, .8*k, 380); suga(E.b, E.pei, 260*z, f, 2, 20, CIANO, k)
    onda(E.b, E.pe-(0, 90*z), f, 20, 480, 12, CIANO, 1., 36); onda(E.b, E.pe, f, 61, 330, 12, CIANO, .24); E.treme = 10*(1-rp(f, 20, 28))*(f >= 20)+5*(28 <= f < 54)+7*(1-rp(f, 60, 68))*(f >= 60)
def telecinese(E):
    f = E.f; z = ZB*ESC; pf, pt = Papel(), Papel(); k = sua(rp(f, 14, 38)); v = rp(f, 53, 66); mente = E.cab+(0, -10*z); LA = [(-215, -250, 40), (190, -300, 46), (-120, -400, 30), (118, -420, 26), (250, -130, 34), (-265, -90, 30), (-40, -470, 22), (290, -390, 20), (-300, -360, 18), (30, -545, 15)]
    for i, (dx, dy, r) in enumerate(LA):
        g = rg(i, 31); q = np.clip(k*1.45-i*.045, 0, 1); q = q*q*(3-2*q); bob = np.array([5*np.sin(f*.11+i*2), 9*np.sin(f*.14+i)])*z*q; c = E.pe+np.array([dx*.95, 34+g.uniform(-10, 30)])*z*(1-q)+np.array([dx, dy])*z*q+bob; R_ = r*z; an = i+f*.02*q
        if v > 0: at = np.clip(v*1.5-i*.05, 0, 1)**2; c = c+(np.array([W/2+(c[0]-W/2)*3.6, H/2+(c[1]-H*.52)*3.4])-c)*at; R_ *= 1+4.2*at; an += at*3
        if q > .02 and (v == 0 or at < .97): pedra(pf if i % 3 else pt, c, R_, an, hx('#c4743c'), i, MAGENTA['meio']*(.75+.25*np.sin(f*.4+i)))
        if q > .1 and v == 0: P = [_fita_(np.stack([c[0]+np.linspace(-1, 1, 8)*0+g.uniform(-R_, R_)*.6+0*np.arange(8), c[1]+R_+np.linspace(4, 46, 8)*z*(1.2-.5*np.sin(f*.3+i))], 1), np.linspace(3, .3, 8)*z) for _ in range(3)]; E.t.soma(E.t.mascara(P), MAGENTA['meio'], .8*q, True)
    pt.cola(E.b); pf.cola(E.t); m = pul(f, 10, 18, 52, 60); x, y = xx-mente[0], (yy-mente[1])
    for i in range(3): u = ((f*.045+i/3) % 1); d = np.hypot(x, y*1.6); E.b.soma(np.exp(-((d-(50+230*u)*z)/(4*z))**2)*(1-u), MAGENTA['meio'], .75*m, True)
    esfera_energia(E.t, E.mD, 15*z*m, f, MAGENTA, m) if m > .05 else None; d = np.hypot(xx-(E.cab[0]-0*z), yy-(E.cab[1]+8*z)); c_ = E.g[..., :3]; ol = blur(((c_.min(-1) > .42) & (d < 62*z)).astype(np.float32), 2)*m; E.t.soma(ol, MAGENTA['meio'], 1.6); E.luz(E.mD, MAGENTA, .8*m, 420); E.luz(mente, MAGENTA, .4*m, 260); brasas(E.b, E.pe, f, 14+(f-14)//10*10, 18, 1, 24, MAGENTA, 3., 1.2) if 14 <= f < 54 else None; onda(E.b, E.mD, f, 54, 520, 13, MAGENTA, 1., 34); estrela(E.t, E.mD, f, 54, 230, MAGENTA, 14, 6); riscos(E.t, (W/2, H/2), f, 40, .9*(1-rp(f, 62, 70)), MAGENTA['nucleo']) if f >= 54 else None; E.treme = 1.5*m+16*(1-rp(f, 54, 66))*(f >= 54)
def voz(E):
    f = E.f; z = ZB*ESC; bo = E.cab+(34*z, 30*z); k = pul(f, 25, 28, 58, 66); vira = 1; x, y = xx-bo[0], yy-bo[1]; d = np.hypot(x, y); an = np.arctan2(y, x); ab = np.clip((.62-np.abs(an))/.10, 0, 1)
    if f < 26: # puxa o ar
        P = []; q = rp(f, 3, 20)
        for i in range(24): g = rg(i, 41); u = ((f*.07+g.random()) % 1); a = g.uniform(-.6, .6); r1, r2 = (1-u)**1.5*330*z+16*z, (1-max(0, u-.16))**1.5*330*z+16*z; P.append([(bo[0]+np.cos(a)*r1, bo[1]+np.sin(a)*r1), (bo[0]+np.cos(a)*r2, bo[1]+np.sin(a)*r2), (bo[0]+np.cos(a+.012)*r2, bo[1]+np.sin(a+.012)*r2)])
        E.t.soma(E.t.mascara(P), hx('#d8f6ff'), .9*q, True)
    if k > 0:
        for i in range(9): # cristas de som que correm e entortam o mundo
            u = ((f-26)*.085+i/9) % 1
            if (f-26)*.085+i/9 < 1 and u > (f-26)*.12: continue
            r = (24+640*u)*z; tor = 1+.010*np.sin(an*13+f*.9+i); w = (7+20*u)*z*np.clip(1-(an/.62)**2, .05, 1); cr = np.exp(-((d*tor-r)/w)**2)*ab*(1-u)**.7; E.t.soma(np.clip(cr*2.2-.9, 0, 1), CIANO['nucleo'], .85*k, True); E.t.soma(cr, CIANO['meio'], .42*k); E.t.dx += x/np.maximum(d, 1)*cr*24*ESC*k; E.t.dy += y/np.maximum(d, 1)*cr*24*ESC*k
        E.t.torto = True; P = []
        for i in range(70): g = rg(i, 43); v = 11+g.random()*8; u = ((f+g.random()*v) % v)/v; a = g.uniform(-.56, .56); r = (30+760*u)*z; l = (24+80*u)*z; q = g.uniform(2.5, 7)*z*(1-u*.4); ca, sa = np.cos(a), np.sin(a); P.append([(bo[0]+ca*r, bo[1]+sa*r), (bo[0]+ca*(r+l)-sa*q, bo[1]+sa*(r+l)+ca*q), (bo[0]+ca*(r+l*1.12), bo[1]+sa*(r+l*1.12)), (bo[0]+ca*(r+l)+sa*q, bo[1]+sa*(r+l)-ca*q)])
        E.t.soma(E.t.mascara(P), hx('#f0fbff'), .85*k, True); E.luz(bo+(70*z, 0), CIANO, .9*k, 460)
        [fumaca(E.t if i % 2 else E.b, E.pe+np.array([90+i*62, 6+(i % 3)*16])*z, f, 28+i*3, (62+i*7)*z, 24, ('#8fb4e0', '#f4faff'), 9, i) for i in range(6)]
    onda(E.b, bo, f, 26, 560, 14, CIANO, 1., 44); estrela(E.t, bo, f, 26, 210, CIANO, 14, 5); E.treme = 14*k*(.6+.4*np.sin(f*2.1)); E.dx = -10*k
def tempo(E):
    f = E.f; z = ZB*ESC; c = E.pei+(0, -20*z); on = sua(rp(f, 18, 34)); off = sua(rp(f, 60, 70)); d = np.hypot(xx-c[0], yy-c[1]); R_ = 1500*ESC; m = np.clip((on*R_-d)/(60*ESC), 0, 1)*(1-np.clip((off*R_-d)/(60*ESC), 0, 1)); L = lum(E.im)[..., None]; E.im = E.im*(1-m[..., None])+(L*hx('#c4cfff')*1.25)*m[..., None]*.92+E.im*m[..., None]*.08; E.tp = f if f < 19 else 19+(f-19)*.03 if f < 60 else 20.2+(f-60)
    for q, i in ((on, 18), (off, 60)):
        if 0 < q < 1: bo = np.exp(-((d-q*R_)/(16*ESC))**2); E.t.soma(bo, LUZ['meio'], .9, True); E.t.soma(np.exp(-((d-q*R_)/(60*ESC))**2), LUZ['fora'], .4); E.t.entorta(c, q*R_, 60*ESC, 22*ESC)
    k = pul(f, 10, 20, 60, 72); r = 250*z*(.5+.5*sai(rp(f, 8, 20))); P = []; an = lambda a, q: (c[0]+np.cos(a)*q, c[1]+np.sin(a)*q)
    if k > 0: # relógio mágico
        q = np.linspace(0, 6.284, 120); gi = -.012*min(f, 19)-.0006*max(0, f-19)
        for rr, w in ((1., 5), (.93, 1.6), (.70, 2.4), (.34, 1.8)): P.append(('l', np.stack([c[0]+np.cos(q)*r*rr, c[1]+np.sin(q)*r*rr], 1), w))
        for i in range(60): a = i/60*6.283+gi; g_ = i % 5 == 0; P.append(('l', np.array([an(a, r*(.80 if g_ else .87)), an(a, r*.92)]), 5 if g_ else 1.6))
        for i in range(12): a = i/12*6.283-gi*2; P.append(('l', np.array([an(a, r*.70), an(a+.26, r*.60), an(a+.52, r*.70)]), 1.8))
        gir = f*.55 if f < 18 else 18*.55+(1-np.exp(-(f-18)*.35))*.9+(max(0, f-60)*.55); vibra = .02*np.sin(f*2.2)*(20 < f < 60); [P.append(('p', np.array([an(a+1.57, w), an(a, r*l), an(a-1.57, w), an(a+3.14, r*.10)]), 0)) for a, l, w in ((gir+vibra-1.57, .66, 7*z), (gir/12-.9, .44, 10*z))]
        M_ = np.zeros((H, W), np.uint8)
        for t_, p_, w in P: v_ = (p_*16).astype(np.int32); cv2.polylines(M_, [v_], False, 255, max(1, int(round(w*ESC))), cv2.LINE_AA, 4) if t_ == 'l' else cv2.fillPoly(M_, [v_], 255, cv2.LINE_AA, 4)
        M_ = M_.astype(np.float32)/255; E.b.soma(M_, LUZ['meio'], 1.05*k, True); E.b.soma(blur(M_, 5), LUZ['fora'], .8*k); E.luz(c, LUZ, .55*k, 420, PROF+1.8); E.luz(E.mD, LUZ, .75*pul(f, 12, 18, 24, 40), 300)
    [estrela(E.t, E.mD, f, i, 220, LUZ, 14, 7) for i in (18, 60)]; E.treme = 8*(1-rp(f, 18, 28))*(f >= 18)*(f < 40)+8*(1-rp(f, 60, 68))*(f >= 60)
_B = {}
def bicho(n):
    if n not in _B:
        i = le(os.path.join(os.environ.get('BESOURO', f'{GT}/besouro'), f'{n}.png')); a = i[..., 3] > .5; y, x = np.where(a); s = min(420*ZB*ESC/(y.max()-y.min()), .92*W/(x.max()-x.min())); M = np.array([[s, 0, W*.5-s*(x.min()+x.max())/2], [0, s, E.pe[1]+44*ESC-s*y.max()]], np.float32); _B[n] = cv2.warpAffine(i, M, (W, H), flags=cv2.INTER_AREA)
    j = _B[n].copy(); j[..., :3] *= np.array([2.3, 1.55, 1.25], np.float32); return np.minimum(j, np.concatenate([j[..., 3:]]*4, 2))
def transformacao(E):
    f = E.f; z = ZB*ESC; c = E.pei; q = sua(rp(f, 28, 43)); a = E.g[..., 3]; carga = rp(f, 6, 28)
    if f < 46:
        if q > 0: # a silhueta derrete de uma forma na outra
            b = bicho('parado0')[..., 3]; sd = lambda m: cv2.distanceTransform((m > .5).astype(np.uint8), 2, 5)-cv2.distanceTransform((m <= .5).astype(np.uint8), 2, 5); u = np.clip(q+.10*np.sin(f*1.9)*np.sin(np.pi*q), 0, 1); s_ = sd(a)*(1-u)+sd(b)*u+np.sin(np.arctan2(yy-c[1], xx-c[0])*9+f*.8)*9*z*np.sin(np.pi*q); bola = np.array([c[0]+(W*.5-c[0])*q, c[1]+70*z*q]); s_ = np.maximum(s_, 128*z*np.sin(np.pi*q)**.7+7*z*np.sin(np.arctan2(yy-bola[1], xx-bola[0])*7-f*1.1)-np.hypot(xx-bola[0], yy-bola[1])) if q < 1 else s_; m = np.clip(cv2.GaussianBlur(s_.astype(np.float32), (0, 0), 7*ESC*np.sin(np.pi*q)+.5)/1.5+.5, 0, 1); br = 1.
        else: m = a; br = carga**2
        bl = LAVA['nucleo']*1.05; cor_ = E.g[..., :3]*(1-br)+bl*(m*br)[..., None]; E.g = np.concatenate([cor_, m[..., None]], 2); aura(E.b, m, f, .5+.7*carga, LAVA, c); E.t.soma(blur(m, 14), LAVA['fora'], .55*br); E.liso = br > .5
    else:
        n = f'parado{(f//2) % 9}' if f < 50 or f > 68 else f'corre{f % 9}'; k = 1+.16*np.exp(-(f-46)/3.)*np.cos((f-46)*1.1); E.g = move(bicho(n), 0, 0, 2-k, k); E.t.soma(E.g[..., 3], LAVA['nucleo'], 1.2*(1-rp(f, 46, 51))); aura(E.b, E.g[..., 3], f, .85-.35*rp(f, 60, 75), LAVA, E.pei)
        if 52 <= f < 70: bo = E.pei+(40*z, -40*z); [E.t.entorta(bo, (30+((f*24+i*150) % 450))*z, 26*z, 15*ESC) for i in range(3)]
    c = c if f < 44 else np.array([W*.5, E.pe[1]-125*z])
    suga(E.b, c, 340*z, f, 4, 40, LAVA, carga) if f < 30 else None; brasas(E.t, E.pe-(0, 40*z), f, f//9*9, 26, 1, 26, LAVA, 3., 1.2); [onda(E.b, E.pe, f, i, r, 15, LAVA, .24) for i, r in ((12, 330), (22, 420), (46, 620))]; onda(E.t, c, f, 46, 620, 14, LAVA, 1., 44); estrela(E.b, c, f, 45, 460, LAVA, 20, 8); [raio(E.b, c, c+np.array([np.cos(w), np.sin(w)])*rg(int(w*9), f//2).uniform(170, 330)*z, f, 6, .9, 3, .12, LAVA, 2, int(w*9)) for w in np.linspace(0, 6, 5)] if 24 <= f < 48 else None
    E.luz(c, LAVA, .3+.9*pul(f, 8, 28, 48, 66), 560); E.treme = 7*carga*(f < 46)+20*(1-rp(f, 46, 58))*(f >= 46)+8*pul(f, 52, 54, 64, 70)
def armadura(E):
    f, a = E.f, E.g[..., 3]; z = ZB*ESC; V_, bo, so = presa(17, E.pei, 6); u = (E.pe[1]-yy)/max(1, E.pe[1]-E.cab[1]); pr = sua(rp(f, 24, 45))*1.35; d = np.hypot(xx-E.cab[0], (yy-E.cab[1]+4*z)); sem = np.clip((d-68*z)/(6*z), 0, 1); go = np.clip(cv2.dilate(a, np.ones((int(9*z)|1,)*2)), 0, 1); al = blur(go, 1.)*sem; k = np.clip((pr-u-V_*.30)/.06, 0, 1)*al; quente = np.clip(1-(pr-u-V_*.30)/.5, 0, 1)
    l = np.clip(.62-so*.9, .25, 1.15); pl = np.where(l > .80, 1.35, np.where(l > .52, .85, .45)); c = hx('#4a3a40')*pl[..., None]*1.15; tr = np.clip(1-(bo-.03)/.10, 0, 1); pulsa = .70+.30*np.sin(f*.35+u*7); c = c*(1-tr[..., None])+LAVA['fora']*(tr*pulsa*1.2)[..., None]; c = c+LAVA['meio']*(np.clip(1-bo/.05, 0, 1)*pulsa*.9)[..., None]+LAVA['fora']*quente[..., None]*.8; ex = np.clip(al-cv2.erode(al, np.ones((int(5*z)|1,)*2)), 0, 1); c = c*(1-ex[..., None])+TRA*ex[..., None]
    E.g = np.concatenate([E.g[..., :3]*(1-k[..., None])+c*k[..., None], np.maximum(a, k)[..., None]], 2); E.t.soma(k*np.clip(1-bo/.08, 0, 1)*pulsa, LAVA['fora'], .5); pf, pt = Papel(), Papel()
    for i in range(26): # pedras sobem do chão e grudam
        g = rg(i, 51); ini = 18+g.uniform(0, 6); q = rp(f, ini, ini+g.uniform(14, 22))
        if f < ini or q >= 1: continue
        o = E.pe+np.array([g.uniform(-260, 260), g.uniform(10, 60)])*z; fim = E.pe+(np.array([g.uniform(-34, 34)*z, 0]))+(E.cab-E.pe)*g.uniform(.05, .75); s = q*q; p_ = o*(1-s)+fim*s-np.array([0, 210*z*np.sin(np.pi*q)*g.uniform(.4, 1)]); pedra(pf if i % 2 else pt, p_, g.uniform(10, 21)*z*(1-.4*s), i+f*.2, hx('#6a5058'), i, LAVA['fora'])
    pt.cola(E.b); pf.cola(E.t); ch = E.pe+(0, 4*z)
    if f >= 18: # chão racha em lava
        g = rg(8, 8); P = []
        for i in range(11): w = i/11*6.283+g.uniform(-.2, .2); L = g.uniform(110, 250)*z*sai(rp(f, 18, 26)); q = np.linspace(0, 1, 9); j = np.cumsum(g.normal(0, 7, 9))*z*q; P.append(_fita_(np.stack([ch[0]+np.cos(w)*q*L-np.sin(w)*j, ch[1]+(np.sin(w)*q*L+np.cos(w)*j)*.26], 1), (1-q)*13*z))
        m = E.b.mascara(P); E.b.soma(m, LAVA['meio'], 1.1*(1-.5*rp(f, 50, 75)), True); E.b.soma(blur(m, 7), LAVA['fora'], .8)
    [onda(E.b, ch, f, i, r, 15, LAVA, .24) for i, r in ((18, 520), (54, 380))]; fumaca(E.b, ch+(-120*z, 0), f, 18, 84*z, 24, ('#3a2430', '#8a5a58'), 9, 1); fumaca(E.b, ch+(120*z, 0), f, 18, 84*z, 24, ('#3a2430', '#8a5a58'), 9, 2); m = (E.mE+E.mD)/2; estrela(E.t, m, f, 54, 210, LAVA, 16, 5); onda(E.t, m, f, 54, 440, 12, LAVA, 1., 30); brasas(E.t, m, f, 54, 50, 1, 22, LAVA, -.6, 1.4) if f >= 54 else None; brasas(E.b, ch, f, 18+(f-18)//9*9, 24, 1, 26, LAVA, 3.4, 1.3) if f >= 18 else None; E.luz(ch, LAVA, .85*pul(f, 18, 20, 60, 90), 420); E.luz(m, LAVA, 1.1*pul(f, 53, 54, 57, 70), 460); E.treme = 17*(1-rp(f, 18, 29))*(f >= 18)*(f < 40)+15*(1-rp(f, 54, 64))*(f >= 54)+2*(26 < f < 46)
def teleporte(E):
    f = E.f; z = ZB*ESC; J = [(-9, 19, 0, 0, 1., 0), (22, 33, -165, -70, .72, 0), (36, 47, 120, 170, 1.75, 1), (50, 99, 0, 0, 1., 0)]; tot = np.zeros((H, W, 4), np.float32); a0 = E.g
    for i, (ini, fim, dx, dy, s, vi) in enumerate(J):
        ent, sao = rp(f, ini, ini+3.5), rp(f, fim, fim+3.5); c = E.pe+np.array([dx, dy])*z; m = c+(0, -190*z*s)
        if ini-1 <= f < fim+4:
            k = (ent if i else 1.)*(1-sao); sx = max(.02, k**1.6); sy = 1+1.5*(1-k)**2; j = move(a0, dx*z, dy*z, s*sx, s*sy, vira=bool(vi)); w = 1-k; ab = int(16*w*ESC); tot = tot*(1-j[..., 3:])+j*(1 if k > .02 else 0)
            if w > .05: E.t.soma(j[..., 3], CIANO['nucleo'], .9*w); [E.b.soma(np.roll(j[..., 3], d_, 1), c_['meio'], .7*w, True) for d_, c_ in ((ab, CIANO), (-ab, MAGENTA))]
        for q0, dentro in ((fim, 1), (ini-1, 0)):
            w = f-q0
            if 0 <= w < 13 and q0 > 0: # fenda de luz, caquinhos e anel
                C_ = MAGENTA if dentro else CIANO; h = 270*z*s*(1-rp(w, 2, 9)); w < 6 and E.t.soma((1-w/6)*np.exp(-((xx-m[0])/(4*z*s*(1-w/14)))**2)*np.clip(1-np.abs(yy-m[1])/max(h, 1), 0, 1), C_['nucleo'], 1.3, True); g = rg(q0, 61); P = []
                for n_ in range(46): x0, y0 = g.uniform(-60, 60)*z*s, g.uniform(-190, 190)*z*s; q = 1+(w/5. if not dentro else w/7.); r = g.uniform(3, 9)*z*s*(1-w/13); X, Y = m[0]+x0*q*1.4, m[1]+y0-w*g.uniform(0, 7)*z; P.append([(X-r, Y-r), (X+r, Y-r), (X+r, Y+r), (X-r, Y+r)])
                E.t.soma(E.t.mascara(P[::2]), C_['meio'], 1., True); E.t.soma(E.t.mascara(P[1::2]), C_['fora'], 1.1, True); onda(E.b, m, f, q0, 250*s, 12, C_, 1., 26); onda(E.b, c, f, q0, 230*s, 12, C_, .24); E.luz(m, C_, 1.*(1-w/13), 400*min(1.2, s))
    E.g = tot; estrela(E.t, E.mD, f, 17, 130, MAGENTA, 12, 5); E.treme = max([8*(1-rp(f, q, q+7)) for q in (19, 33, 47) if f >= q] or [0])
def sombras(E):
    f, a = E.f, E.g[..., 3]; z = ZB*ESC; k = sua(rp(f, 16, 46)); pe = E.pe; po = sua(rp(f, 4, 26)); d = np.hypot((xx-pe[0])/(290*z*po+1), (yy-pe[1])/(66*z*po+1)); an = np.arctan2(yy-pe[1], xx-pe[0]); poca = np.clip((1+.10*np.sin(an*9+f*.2)+.06*np.sin(an*17-f*.3)-d)/.05, 0, 1); SO = hx('#0a0418'); E.b.pinta(poca, SO, .94); E.b.soma(np.clip(1-np.abs(1+.10*np.sin(an*9+f*.2)+.06*np.sin(an*17-f*.3)-d)/.035, 0, 1)*(po > .1), VIOLETA['meio'], .7, True)
    if k > 0: # a sombra gigante imita os gestos
        S_ = 1.60; sy = S_*k; dx = xx+np.sin(yy*.022/ESC+f*.22)*9*z+np.sin(yy*.06/ESC-f*.35)*4*z; g_ = gente(max(0, f-4)); j = move(g_, 0, 20*z, S_*(.75+.25*k), sy)[..., 3]; cb = pe+(E.cab-pe)*np.array([S_, sy])+(0, 20*z); H_ = []
        for s in (-1, 1): H_.append([(cb[0]+s*40*z, cb[1]-70*z*k), (cb[0]+s*128*z, cb[1]-222*z*k), (cb[0]+s*100*z, cb[1]-20*z*k)]); H_.append([(cb[0]+s*92*z, cb[1]-10*z), (cb[0]+s*190*z, cb[1]-70*z*k), (cb[0]+s*96*z, cb[1]+50*z*k)])
        j = np.maximum(j, E.b.mascara(H_)); j = cv2.remap(blur(j, 2.2), dx.astype(np.float32), yy, 1); fi = np.clip((j-.45)/.10, 0, 1); des = np.clip((yy-(pe[1]-20*z))/(40*z), 0, 1); fi = fi*(1-des); E.b.pinta(fi, SO*1.4, .93); ve = np.clip(np.sin(yy*.035/ESC+3*np.sin(xx*.02/ESC)+f*.3), 0, 1)**4; E.b.soma(fi*ve, VIOLETA['fora'], .10); bo = np.clip(1-np.abs(j-.45)/.22, 0, 1)*(1-des); E.b.soma(bo, VIOLETA['fora'], .9); E.b.soma(np.clip(bo*2-1.2, 0, 1), VIOLETA['meio'], .8, True); ab = sai(rp(f, 38, 44)); P = []
        for s in (-1, 1): e = cb+(s*46*z, 4*z); P.append([e+(-s*30*z, 10*z*ab), e+(s*32*z, -24*z*ab), e+(s*20*z, 14*z*ab), e+(-s*6*z, 20*z*ab)])
        E.b.soma(E.b.mascara(P), VIOLETA['nucleo'], 1.5*ab, True); E.b.soma(blur(E.b.mascara(P), 10), VIOLETA['fora'], 1.4*ab); ri = sai(rp(f, 54, 60)); n = 11; q = np.linspace(-1, 1, n*2+1); cima = [(cb[0]+x*70*z, cb[1]+(46+18*(1-x*x)+(9*ri if i % 2 else 0))*z) for i, x in enumerate(q)]; bai = [(cb[0]+x*70*z, cb[1]+(46+(18+34*ri)*(1-x*x)-(10*ri if i % 2 else 0)+3)*z) for i, x in enumerate(q)][::-1]; E.b.soma(E.b.mascara([cima+bai]), VIOLETA['meio'], 1.3*ab, True); E.luz(cb, VIOLETA, .55*k+.4*ri, 460, PROF+.8)
    if f >= 55: # lanças de sombra rasgam o chão
        P = []; L_ = []
        for i in range(12):
            g = rg(i, 73); lado = -1 if i % 2 else 1; w = f-55-g.uniform(0, 5); h = sai(np.clip(w/4, 0, 1))*(1-sua(rp(f, 69, 75)))
            if w <= 0: continue
            x = pe[0]+lado*(95+34*(i//2)+g.uniform(-10, 10))*z; y = pe[1]+g.uniform(-26, 46)*z; al = g.uniform(130, 300)*z*h; inc = lado*g.uniform(.10, .42)*al; b_ = g.uniform(15, 25)*z; P.append([(x-b_, y), (x+inc*.45-b_*.35, y-al*.55), (x+inc, y-al), (x+inc*.45+b_*.45, y-al*.5), (x+b_, y)]); L_.append(_fita_(np.array([(x+b_*.6, y), (x+inc*.45+b_*.40, y-al*.5), (x+inc, y-al)]), np.array([5., 3.5, .5])*z))
        if P: E.t.pinta(E.t.mascara(P), SO, .97); E.t.soma(E.t.mascara(L_), VIOLETA['meio'], 1.2, True)
    P = [] # fiapos que sobem da poça
    for i in range(22): g = rg(i, 71); v = 34; u = ((f+g.random()*v) % v)/v; x = pe[0]+g.uniform(-240, 240)*z*po; q = np.linspace(0, 1, 8); P.append(_fita_(np.stack([x+np.sin(q*5+f*.25+i)*9*z, pe[1]+g.uniform(-20, 40)*z-u*190*z-q*60*z*np.sin(np.pi*u)], 1), np.sin(np.pi*q)*11*z*np.sin(np.pi*u)*po))
    E.b.pinta(E.b.mascara(P[::2]), SO, .85); E.b.soma(E.b.mascara(P[1::2]), VIOLETA['fora'], .5); E.im = E.im*(1-.42*k); E.luz(pe, VIOLETA, .55*po, 380); onda(E.b, E.pei, f, 58, 620, 14, VIOLETA, 1., 40); E.treme = 3*pul(f, 18, 26, 44, 50)+16*(1-rp(f, 58, 69))*(f >= 58)
_P = {}
def portal(E):
    f = E.f; z = ZB*ESC; c = E.pe+np.array([168, -262])*z; R_ = 205*z; vo = rp(f, 9, 36); ab = sai(rp(f, 35, 45)); a0 = -1.9
    if not _P: j = cv2.imread(f'{CC}/{os.environ.get("OUTRO", "vulcao")}/fundo.png')[..., ::-1]; _P['v'] = cv2.resize((j/255.)**2.2, None, fx=.40*z, fy=.40*z, interpolation=cv2.INTER_AREA).astype(np.float32)
    x, y = xx-c[0], yy-c[1]; an = np.arctan2(y, x*1.28); d = np.hypot(x*1.28, y); tor = 1+.008*np.sin(an*7+f*.5); m = np.clip((R_*ab*tor-d)/(2.5*ESC), 0, 1)
    if ab > 0: v = _P['v']; h, w = v.shape[:2]; o = cv2.remap(v, (w*.45+x-(E.v.t[0])*150*z).astype(np.float32), (h*.36+y).astype(np.float32), 1, borderMode=cv2.BORDER_REFLECT)*1.25; bd = np.exp(-(np.maximum(R_*ab-d, 0)/(20*z)))*(d < R_*ab*1.1); o = o+bd[..., None]*LUZ['fora']*1.2; E.im = E.im*(1-m[..., None])+o*m[..., None]; [E.im.__setitem__(slice(None), E.im)]; brasas(E.b, c, f, f//10*10, 14, .9, 20, LAVA, 1.6, .55)
    q = np.linspace(0, 1, 160); ar = a0+q*6.4*vo; r = R_*(1+.006*np.sin(ar*9+f)); an2 = np.stack([c[0]+np.cos(ar)*r/1.28, c[1]+np.sin(ar)*r], 1)
    if f >= 9:
        for w, C_, i, n in ((26, LUZ['fora'], .6, False), (11, LUZ['meio'], .9, True), (4.5, LUZ['nucleo'], 1.2, True)): E.b.soma(E.b.mascara([_fita_(an2, np.full(160, w*z*(.75+.25*np.sin(f*1.7))))]), C_, i, n)
        P = [[], []]; tip = an2[-1]
        for i in range(120): # fagulhas que saem de lado, como esmeril
            g = rg(i, f//1, 81); t_ = 1. if (vo < 1 and i % 3) else g.random(); b = a0+t_*6.4*vo; o = np.array([c[0]+np.cos(b)*R_/1.28, c[1]+np.sin(b)*R_]); di = b+1.57+g.uniform(-.25, .75)-.55; l = g.uniform(14, 74)*z*(1.2 if t_ == 1 else .8); s_ = g.uniform(0, 34)*z; v = np.array([np.cos(di), np.sin(di)]); n_ = np.array([-v[1], v[0]])*1.7*z; p0 = o+v*s_; P[i % 2].append([p0-n_*.4, p0+v*l*.6+n_, p0+v*l+(0, l*.10), p0+v*l*.6-n_])
        E.t.soma(E.t.mascara(P[0]), LUZ['fora'], 1.3, True); E.t.soma(E.t.mascara(P[1]), LUZ['meio'], 1.1, True)
        if vo < 1: raio(E.t, E.mD, tip, f, 5, .7, 2, .06, LUZ); esfera_energia(E.t, tip, 9*z, f, LUZ, 1.); esfera_energia(E.t, E.mD, 7*z, f, LUZ, .8)
    E.luz(c, LUZ, .95*pul(f, 9, 20, 200, 201)*(1+.12*np.sin(f*1.7)), 400, PROF+.15); onda(E.b, c, f, 36, 420, 14, LUZ, 1., 34); estrela(E.b, c, f, 36, 260, LUZ, 16, 6); E.treme = 1.5*(9 <= f < 36)+11*(1-rp(f, 36, 46))*(f >= 36)
def voo(E):
    f = E.f; z = ZB*ESC; s = sai(rp(f, 19, 33)); boi = np.sin((f-30)*.16)*9*z*s; arr = rp(f, 62, 72)**2.4; up = -(205*s+1050*arr)*z+boi; E.g = move(E.g, 26*np.sin(max(0, f-24)*.07)*z*s, up, 1., 1+.25*arr, gira=5*np.sin(max(0, f-24)*.07)*s); c = E.pe+(0, up); pei = E.pei+(0, up)
    if f < 20: k = rp(f, 4, 19); P = []; [onda(E.b, E.pe, f, i, 260, 12, CIANO, .24) for i in (6, 12)]; brasas(E.b, E.pe, f, 4+(f-4)//8*8, 18, 1, 20, CIANO, 1.4, 1.2) if f >= 4 else None; E.luz(E.pe, CIANO, .5*k, 300)
    for i, dx in enumerate((-105, 0, 105)): fumaca(E.b, E.pe+(dx*z, 0), f, 20, 92*z, 26, ('#9ab86a', '#f4ffe0'), 9, i)
    onda(E.b, E.pe, f, 20, 560, 16, CIANO, .24); onda(E.b, E.pe-(0, 60*z), f, 20, 460, 13, CIANO, 1., 36); [onda(E.b, E.pei+(0, -205*z), f, i, 420, 13, CIANO, q, 40) for i, q in ((63, 1.), (66, .3))]
    if f >= 20: # espiral de vento e rastro
        q = np.linspace(0, 1, 60); k = pul(f, 20, 26, 90, 91)
        for i in range(4): a = q*8+f*.42+i*1.57; w = (34+80*q)*z; P = np.stack([c[0]+np.cos(a)*w, c[1]+(-40+q*min(240, -up/z+20))*z+np.sin(a)*w*.24], 1); fr = np.sin(a) > 0; larg = np.sin(np.pi*q)*7*z; [T_.soma(T_.mascara([_fita_(P, larg*M_)]), CIANO['meio'], .75*k, True) for T_, M_ in ((E.t, fr*1.), (E.b, 1.-fr))]
        if arr > 0: P = [_fita_(np.stack([np.full(12, c[0]+d_*z), np.linspace(c[1]-120*z, E.pe[1], 12)], 1), np.linspace(1, .1, 12)*w_*z) for d_, w_ in ((-26, 12), (0, 26), (26, 12))]; E.b.soma(E.b.mascara(P), CIANO['meio'], .9, True); E.b.soma(blur(E.b.mascara(P), 10), CIANO['fora'], .9)
        E.luz(np.array([c[0], max(20., c[1])]), CIANO, .55*k, 340)
    E.treme = 13*(1-rp(f, 20, 30))*(f >= 20)*(f < 45)+15*(1-rp(f, 63, 74))*(f >= 63); E.sobe = s
def _meio_termo(a, b, q, c, r, f): # forma de luz entre dois corpos
    sd = lambda m: cv2.distanceTransform((m > .5).astype(np.uint8), 2, 5)-cv2.distanceTransform((m <= .5).astype(np.uint8), 2, 5); s_ = np.maximum(sd(a)*(1-q)+sd(b)*q, r*np.sin(np.pi*q)**.8+5*ESC*np.sin(np.arctan2(yy-c[1], xx-c[0])*7-f*1.3)-np.hypot(xx-c[0], yy-c[1]) if 0 < q < 1 else -1e4); return np.clip(cv2.GaussianBlur(s_.astype(np.float32), (0, 0), 4*ESC)/1.5+.5, 0, 1)
def animais(E):
    """lobo, águia e leão em 3D (blender/cena_bichos.py): aqui entram a troca de forma, a poeira, a sombra, a relva na frente das patas e o rugido"""
    f = E.f; z = ZB*ESC; pe = E.pe; D = f'{GT}/{NP}/bichos'; T = [(20, 25, None, 'lobo'), (92, 97, 'lobo', 'aguia'), (154, 159, 'aguia', 'leao')]
    def info(n, q):
        j = json.load(open(f'{D}/{n}_{int(np.clip(q, *dict(lobo=(25, 97), aguia=(96, 157), leao=(157, 216))[n])):03d}.json')); j['esc'] = j.get('esc', 1.)/ESC   # pontos gravados na medida de 720 de largura
        for k in ('pe', 'centro', 'boca'):
            if k in j: j[k] = [v*ESC for v in j[k]]
        return j
    def pega(n, q, sombra=False):
        if n is None: return gente(q), E.pei, PROF, None
        j = info(n, q); a = f'{D}/{n}_{int(np.clip(q, *dict(lobo=(25, 97), aguia=(96, 157), leao=(157, 216))[n])):03d}'
        if j.get('fora') or not os.path.exists(a+'.png'): return np.zeros((H, W, 4), np.float32), np.array([-999., -999.]), PROF, j
        P_ = j['prof']; i = E.v.puxa(le(a+'.png'), np.full((H, W), P_, np.float32), j.get('esc', 1.)).clip(0, 1); y = E.v.ponto(j['pe'], P_)[1]; h = np.clip((P_-E.v.t[2]-E.zm-.16)/.10, 0, 1)*(yy > y-95*z*PROF/P_ if n != 'aguia' else 0.); i = i*(1-h[..., None]); return i, E.v.ponto(j['centro'], P_), P_, j
    quem = lambda q: None if q < 25 else 'lobo' if q < 97 else 'aguia' if q < 159 else 'leao'; n = quem(f); lz = 0.; i = None
    for a, b, de, pa in T:
        if a <= f < b: q = (f-a+.5)/(b-a); i1, c1, p1, _ = pega(de, a if de is None else f); i2, c2, p2, _ = pega(pa, max(b, f)); c = c1*(1-q)+c2*q; m = _meio_termo(i1[..., 3], i2[..., 3], q, c, 92*z, f); i = np.concatenate([m[..., None]*VERDE['nucleo'], m[..., None]], 2).astype(np.float32); lz = 1.; E.liso = True; aura(E.b, m, f, .9, VERDE, c); E.t.soma(blur(m, 12), VERDE['fora'], .6)
    if i is None:
        i, c, p_, j = pega(n, f)
        for a, b, *_ in T:
            if b <= f < b+6: E.t.soma(i[..., 3], VERDE['nucleo'], .9*(1-(f-b)/6)); lz = 1-(f-b)/6
        s_ = f'{D}/{n}_{f:03d}_s.png'
        if n and os.path.exists(s_): a_ = np.asarray(Image.open(s_).convert('RGBA'), np.float32)[..., 3]/255.; a_ = cv2.resize(cv2.GaussianBlur(a_, (0, 0), 1.3), (Wb, Hb)); a_ = E.v.puxa(a_, np.full((H, W), p_, np.float32)).clip(0, 1); E.im = E.im*(1-a_[..., None]*np.array([.66, .56, .40], np.float32))
        if n: # contorno fino e escuro, igual ao dos personagens
            al = i[..., 3]; g_ = 2.1*ESC*np.clip(PROF/p_, .5, 1.7); bo = np.clip(blur(al, g_/ESC)*2.2, 0, 1)*(1-al); bo = bo*np.clip(1-(n != 'aguia')*np.clip((p_-E.v.t[2]-E.zm-.16)/.10, 0, 1), 0, 1); i = np.concatenate([i[..., :3]+bo[..., None]*hx("#21121e")*.8, np.maximum(al, al+bo*.8)[..., None]], 2).clip(0, 1)
        elif f < 25: E.im = E.im*(1-(np.clip(1.4-np.hypot((xx-pe[0]+20*ESC)/(60*z), (yy-pe[1])/(10*z))*1.4, 0, 1)*.3)[..., None])
    E.g = i.astype(np.float32)
    for a, b, de, pa in T:
        if f < b-1 or f > b+26: continue
        j3 = info(pa, b); c3 = E.v.ponto(j3['centro'], j3['prof']); f < b+6 and estrela(E.b, c3, f, b-1, 300, VERDE, 7, 7); onda(E.b, c3, f, b-1, 420, 13, VERDE, 1., 30)
        if f < b+20: # folhas que saem da troca
            p = Papel()
            for k in range(26): g = rg(k, b, 91); w = f-b+1; a_ = g.uniform(0, 6.283); d = g.uniform(70, 230)*z*sai(w/16); o = c3+np.array([np.cos(a_), np.sin(a_)])*d+(0, w*w*.35*ESC); r_ = g.uniform(6, 13)*z*(1-w/21); an = w*.3*g.choice([-1, 1])+k; q = np.linspace(0, 6.283, 9)[:-1]; X, Y = np.cos(q)*r_, np.sin(q)*r_*.5*(1-.4*np.cos(q))*(.3+.7*abs(np.cos(w*.4+k))); p.poli(np.stack([o[0]+X*np.cos(an)-Y*np.sin(an), o[1]+X*np.sin(an)+Y*np.cos(an)], 1), hx(('#5fd04a', '#a8f06a', '#ffe27a')[k % 3]))
            p.cola(E.t)
    k = rp(f, 4, 18)*(f < 20); k > 0 and (aura(E.b, E.g[..., 3], f, .8*k, VERDE, E.pei), suga(E.b, E.pei, 280*z, f, 3, 26, VERDE, k)); E.luz(c, VERDE, max(.8*k, lz), 420); PO = ('#8ab060', '#f0ffd8')
    for q in range(44, 88, 4): # terra e capim que as patas arrancam
        if not q <= f < q+16: continue
        j3 = info('lobo', q)
        if j3.get('fora') or 'pe' not in j3: continue
        o = E.v.ponto(j3['pe'], j3['prof']); e = PROF/j3['prof']; fumaca(E.b, o-(0, 6*z), f, q, 62*z*e, 16, PO, 8, q); p = Papel(); w = f-q
        for k3 in range(9): g = rg(q, k3, 17); a_ = g.uniform(3.5, 5.9); d = g.uniform(5, 13)*w*z*e; u = o+(np.cos(a_)*d, np.sin(a_)*d+.55*w*w*ESC*e); r_ = g.uniform(5, 11)*z*e*(1-w/17); t_ = w*.5+k3; v_ = np.array([np.cos(t_), np.sin(t_)]); n_ = np.array([-v_[1], v_[0]]); p.poli([u-v_*r_, u+n_*r_*.28, u+v_*r_, u-n_*r_*.28], hx(('#4f9a34', '#86c848', '#6a4a30')[k3 % 3]))
        p.cola(E.t)
    if f >= 159: [fumaca(E.b, pe+(d*z, 6*z), f, 159, 95*z, 20, PO, 9, q) for q, d in ((1, -150), (2, 160))]
    ru = pul(f, 183, 188, 206, 212)
    if ru > 0: bo = E.v.ponto(info('leao', f)['boca'], info('leao', f)['prof']); [E.t.entorta(bo, (40+((f*26+q*170) % 510))*z, 28*z, 15*ESC*ru) for q in range(3)]; [onda(E.b, bo, f, q, 560, 14, LUZ, 1., 26) for q in (187, 194, 201)]
    E.treme = 7*k*.4+max([9*(1-rp(f, b-1, b+7))*(f >= b-1) for _, b, *_ in T])+9*ru+(5*max(0, 1-abs(f-61)/6))
FN = dict(agua=controle_agua); E = Quadro()
_g = rg(1, 2); RUI = sum(cv2.resize(_g.normal(0, 1, (H//e+2, W//e+2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)*p for e, p in ((90, .5), (36, .3), (14, .2)))
CX0 = CX
def quadro(f):
    global CX
    if NP == 'animais': CX = CX0+50*sua(rp(f, 40, 48))*(1-sua(rp(f, 54, 64)))-72*sua(rp(f, 62, 71))*(1-sua(rp(f, 78, 90)))+42*sua(rp(f, 97, 105))*(1-sua(rp(f, 112, 130)))+100*sua(rp(f, 170, 186))   # a câmera acompanha o bicho
    e = f/(Q-1); s = sua(rp(f, 20, 40)) if NP == 'voo' else 0.; v = Vista(A['LADO']*(e-.5)*.9, .02*np.sin(e*3)+.22*s, .25+.25*e, ZB*(1+.05*e+(.30*sua(rp(f, 170, 186)) if NP == 'animais' else 0))); E.f, E.v = f, v; zm = v.longe(); im = v.puxa(bg, zm).clip(0); im = A['tapa_buraco'](im, v.puxa(zp, zm) < zm*.86); zm = zm-v.t[2]; E.zm = zm; q = {k: v.ponto(p) for k, p in PT[str(min(f, NG))].items()}
    E.im, E.mE, E.mD, E.pei, E.cab, E.qua, E.pe = im, q['maoE'], q['maoD'], q['peito'], q['cabeca'], q['quadril'], q['pe']; E.rui = RUI; E.t, E.b = Tela(W, H), Tela(W, H); E.treme = 0.; E.dx = 0.; E.focos = []; E.tp = f; E.fim = None; E.liso = False; E.luz = lambda p, c, fo, r, y=None: fo > .02 and E.focos.append((tuple(float(t) for t in p), np.asarray(c['meio'] if isinstance(c, dict) else c, np.float32), float(fo), float(r*ESC), y or PROF-v.t[2]-.22)); g = gente(f); al = g[..., 3]; tp_ = np.clip((PROF-v.t[2]-zm-.12)/.10, 0, 1)*(NP not in ('voo', 'velocidade', 'transformacao', 'teleporte', 'animais')); g = g*(1-tp_[..., None]*(yy > q['quadril'][1])[..., None]); E.g = g
    FN.get(NP, globals().get(NP))(E); im, g = E.im.astype(np.float32), E.g.astype(np.float32); al = g[..., 3]; F_ = E.focos
    if F_: # luz do poder no cenário e no corpo, com sombra da mesma cor
        mu = Chao(v, zm, E.pe); h = cv2.resize(al, (W//2, H//2), interpolation=cv2.INTER_AREA); fy = {x[0]: x[4] for x in F_}; F4 = [x[:4] for x in F_]; im = mu.acende(im, F4, [(h, blur(h, 3.5), mu.xp, mu.prof)], lambda p: fy[p], dict(deserto=.10, reino=.10, abandonada=.26, neve=.34).get(CEN, .55)).astype(np.float32)
        if not E.liso: c = g[..., :3]/np.maximum(al, 1e-3)[..., None]; g = np.concatenate([corpo(c, al, F4, .7, 26., .34)*al[..., None], al[..., None]], 2).astype(np.float32)
    im = E.b.junta(im); A['F'] = F0*v.z; lu, tin = A['particulas'](E.tp, v.t, zm, al*0, 99.) if NP != 'agua' or f < 58 else (0*im, np.zeros((H, W, 4), np.float32)); fr = tin[..., 3:]; im = sobre(im, g); im = im*(1-fr)+tin[..., :3]*fr+lu+blur(lu, 8)*1.4; im = E.t.junta(im); im = E.fim(im) if E.fim else im
    br = np.clip(im-.66, 0, 2.5); im = im+(blur(br, 6.5)*.5+blur(br, 26)*.4)*A['BR']; im = im*A['canto']*np.array(A['GRADE'], np.float32); im = np.clip(im, 0, 4)**A['CON']; im = camera(im, f, E.treme*.8, 1.012); o = Image.fromarray(revela(im)); return A['placa'](o, f)
if __name__ == '__main__':
    os.makedirs(SAI, exist_ok=True)
    for f in range(*FX): quadro(f).save(f'{SAI}/{f:05d}.jpg', quality=95)
