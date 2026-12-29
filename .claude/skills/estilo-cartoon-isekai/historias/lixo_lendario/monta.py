"""MONTAGEM EM 2K de Lixo Lendário.   python3 monta.py <pasta dos .exr> <pasta de saída> <cena1,cena2> [quadros,soltos]   → saída/luz/NNNNN.png (quadro revelado, pequeno) e saída/fim/NNNNN.jpg (1440x2560 com placas e legenda)
Ordem: imagem firme → ar iluminado → efeitos com profundidade → desfoque de movimento → revelação → quadro do meio (rede) → 2K → impacto, placas, legenda."""
import sys, os, json, math; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, AQ+'/../../efeitos']; import numpy as np, cv2, quadro_cinema as qc, quadro_2k as q2, quadro_do_meio as qm, poderes as P, roteiro as RO; from PIL import Image, ImageDraw, ImageFont; from functools import lru_cache
W, H = 1440, 2560; NU = int(os.environ.get('NUCLEOS', 2)); lim, sua, sai = P.lim, P.sua, P.sai; hx3 = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5)); AMB, OURO, VERM, VERDE, AZUL, CREME, VIDRO = (255, 190, 60), (255, 214, 92), (255, 78, 62), (124, 236, 120), (112, 216, 255), (255, 246, 228), (24, 14, 34)
corhex = lambda r, g, b: '#%02x%02x%02x' % tuple(int(255*min(1, (v/max(r, g, b, 1e-4)))**(1/2.2)) for v in (r, g, b))
# ---------- A: luz ----------
def bolhas(im, Z, c, P3, R3, C3, F3, mole=.35):
    """fogo, fumaça e poeira feitos de bolhas no espaço: P3 (n,3), raio em metros, cor linear e força de cada uma. Some atrás do que está na frente"""
    x, y, z = c.tela(P3); o = np.zeros_like(im)
    for i in np.argsort(-z):
        if z[i] < .25: continue
        r = R3[i]*c.f/z[i]
        if r < .5 or r > 260: continue
        m = int(r*1.5+2); xi, yi = int(x[i]), int(y[i]); x0, x1, y0, y1 = max(0, xi-m), min(c.W, xi+m+1), max(0, yi-m), min(c.H, yi+m+1)
        if x1 <= x0 or y1 <= y0: continue
        Y, X = np.ogrid[y0:y1, x0:x1]; d = np.sqrt((X-x[i])**2+(Y-y[i])**2)/r; e = np.clip((1-d)/mole, 0, 1); e = e*e*(3-2*e)*np.clip((Z[y0:y1, x0:x1]-z[i])/max(.05, R3[i]*.7)+.6, 0, 1); o[y0:y1, x0:x1] += (e*F3[i]).astype(np.float32)[..., None]*C3[i]
    return im+o
def cor_fogo(u): # 0 = miolo quente, 1 = ponta escura
    K = [P.FOGO['nucleo']*1.5, P.FOGO['meio']*1.15, P.FOGO['fora'], P.FOGO['fim']*.6]; q = lim(u)*3; k = min(2, int(q)); return K[k]*(1-(q-k))+K[k+1]*(q-k)
def jato(im, Z, c, b, al, forca, t): # o fogo sai da boca, bate no chão e se espalha
    b, al = np.array(b, float), np.array(al, float); g = np.random.default_rng(3); n = 230; ph = (g.random(n)+t*1.55*(.8+.4*g.random(n))) % 1; an, r_ = g.uniform(0, 6.28, n), g.random(n)**.6; q = np.minimum(1, ph/.62); s = np.maximum(0, (ph-.62)/.38); Pp = b+(al-b)*q[:, None]; Pp[:, 2] += .35*np.sin(np.pi*q); ab = .06+.62*q**1.3; Pp[:, 0] += np.cos(an)*r_*(ab+1.9*s); Pp[:, 1] += np.sin(an)*r_*(ab*.7+1.5*s); Pp[:, 2] = np.maximum(.08, Pp[:, 2]+np.sin(an*2)*r_*ab*.6*(1-s)+1.2*s*s*g.random(n)); R_ = (.12+.36*q+.30*s)*g.uniform(.6, 1.25, n); u = lim_(.10+.42*q+.55*s+g.normal(0, .10, n)); return bolhas(im, Z, c, Pp, R_, [cor_fogo(x) for x in u], forca*(.62-.42*s)*(1-.25*q))
def fogueira(im, Z, c, p, forca, t, sem=0): # chama lambendo o chão dos lados
    g = np.random.default_rng(sem); n = 90; ph = (g.random(n)+t*1.3*(.7+.6*g.random(n))) % 1; Pp = np.array(p)+np.stack([g.normal(0, .42, n)+.12*np.sin(t*7+ph*9), g.normal(0, .5, n), -1.0+ph*2.3], 1); return bolhas(im, Z, c, Pp, (.34*(1-ph*.75))*g.uniform(.6, 1.2, n), [cor_fogo(x) for x in lim_(ph*.95)], forca*.55*(1-ph)**.6)
lim_ = lambda x: np.clip(x, 0, 1)
def pt(c, p): (x,), (y,), (z,) = c.tela(p); return (float(x), float(y)), float(z)
def cola_fx(im, T, Z=None, z=None):
    """soma uma camada de efeito; z = distância dela: o que está na frente cobre"""
    if T.torto: im = cv2.remap(im.astype(np.float32), T.xx-T.dx, T.yy-T.dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    m = 1. if z is None else (np.clip((Z-z)/.25+.5, 0, 1))[..., None]; a = T.tinta[..., 3:]*m; T.junta(np.zeros_like(im)); return im*(1-a)+T.tinta[..., :3]*m+T.brilho*m*1.6
def luzes_ar(q): return [(x, y, z, corhex(r, g, b), min(f, 700.)/300) for x, y, z, r, g, b, f, n in q['luz'] if not n.startswith(('x_chave', 'x_frente', 'x_3', '3a', '3b', '3c', 'pratica', 'x_bafo', 'x_brasa'))]
def ceu_limpo(im, Z, c, t):
    """rua: troca o fundo da foto (tem prédio e árvore borrados) por céu pintado de fim de tarde com nuvem, segura o reflexo do sol nas janelas e acende a boca do portão"""
    m = im.max(-1, keepdims=True); teto = np.where(Z > 60, 3.2, 14.)[..., None]; im = im*np.minimum(1, teto/np.maximum(m, 1e-4)); d, _ = c.raio(1); d = d/np.linalg.norm(d, axis=-1, keepdims=True); el = np.arcsin(np.clip(d[..., 2], -1, 1)); az = np.arctan2(d[..., 0], d[..., 1]*np.sign(c.raio(1)[0][..., 1].mean()))
    P_ = [(-.30, '#e89a86'), (.02, '#ffb48c'), (.16, '#f59aa0'), (.36, '#b884c4'), (.70, '#6a64b8'), (1.4, '#3c4490')]; C_ = np.array([P.hx(h) for _, h in P_]); ceu = np.stack([np.interp(el, [e for e, _ in P_], C_[:, k]) for k in range(3)], -1)*1.05
    nu = sum(np.sin(az*a_*3+el*b_*9+f_+1.7*np.sin(az*a_*1.3+f_*2+el*5))*g_ for a_, b_, f_, g_ in ((3., 5., .3+t*.01, .5), (7., 9., 1.9, .3), (13., 17., 4.1, .2))); nu = np.clip((nu-.10)/.45, 0, 1)*np.clip((el-.03)/.12, 0, 1); ceu = ceu*(1-.42*nu[..., None])+np.array(P.hx('#ffd0a8'))*1.25*.42*nu[..., None]
    k = np.clip((Z-900)/100, 0, 1)[..., None]; k = cv2.GaussianBlur(k.astype(np.float32), (0, 0), .6)[..., None]; im = im*(1-k)+ceu.astype(np.float32)*k
    if t < 5.2: # o castelo estoura na luz de fim de tarde: baixa a exposição dele e devolve o contraste da pedra
        cas = np.clip((Z-(c.p[1]-50))/14, 0, 1)*(1-np.clip((Z-(c.p[1]+60))/80, 0, 1)); lu = im.mean(-1); g_ = cv2.GaussianBlur(lu, (0, 0), 7); cl = np.clip(lu/np.maximum(g_, 1e-3), .35, 2.4)**.75; ex = 1/(1+.75*np.maximum(g_-.35, 0)); im = im*(1+cas*(cl*ex-1))[..., None]
    q_ = [pt(c, (x, 23.5, z)) for x in (-3., 3.) for z in (.1, 5.6)]
    if t < 5.2 and min(z for _, z in q_) > 1: # o interior está longe demais para as luzes: brasa pulsando no fundo
        x0, x1 = min(p[0] for p, _ in q_), max(p[0] for p, _ in q_); y0, y1 = min(p[1] for p, _ in q_), max(p[1] for p, _ in q_); Y, X = np.mgrid[0:c.H, 0:c.W]; dentro = (X > x0) & (X < x1) & (Y > y0) & (Y < y1) & (im[..., 2] > im[..., 0]*1.02) & (Z > q_[0][1]-3); dentro = cv2.GaussianBlur(dentro.astype(np.float32), (0, 0), .5)[..., None]; v = np.clip((y1-Y)/(y1-y0), 0, 1)[..., None]; fo = np.array(P.hx('#ff8a2c'))*(1.7*(1-v)**1.4+.25)+np.array(P.hx('#7a1420'))*.6*v; im = im*(1-dentro)+(fo*(.85+.15*math.sin(t*9)+.08*math.sin(t*23))).astype(np.float32)*dentro
    return im
@lru_cache(None)
def placa_rua():
    f = AQ+'/arte/rua'
    if not os.path.exists(f+'.exr'): return None
    q = json.load(open(f+'.json')); im, Z = qc.le(f+'.exr'); c = qc.Cam(q['M'], q['mm'], q['W'], q['H']); return ceu_limpo(im, Z, c, 6.), c
def rua_fora(im, Z, c, t, y=60., perto=9.):
    """salão sem a cidade carregada: onde o portão mostra céu, projeta a avenida fotografada da soleira (placa_rua.py) num plano distante, com calor tremendo de leve"""
    k = (Z > 900); PL = placa_rua()
    if PL is None or k.mean() < .0005: return im
    f, b = PL; d, n = c.raio(1); an = (y-c.p[1])/np.where(np.abs(d[..., 1]) < 1e-4, 1e-4, d[..., 1]); P_ = c.p+d*an[..., None]; v = np.concatenate([P_, np.ones_like(P_[..., :1])], -1)@np.linalg.inv(b.M).T; s_ = b.f/np.maximum(-v[..., 2], 1e-3); X = b.W/2+v[..., 0]*s_+.35*np.sin(P_[..., 2]*3+t*7); Y = b.H/2-v[..., 1]*s_; o = cv2.remap(f.astype(np.float32), X.astype(np.float32), Y.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); ok = k & (an > 0) & (d[..., 1] > 0)
    ok = cv2.GaussianBlur(cv2.dilate(ok.astype(np.float32), np.ones((2, 2), np.uint8)), (0, 0), .5)[..., None]; s_ = np.clip(3.2*c.f/c.H/perto-.35, 0, 6); o = cv2.GaussianBlur(o, (0, 0), s_) if s_ > .25 else o; return im*(1-ok)+(o*1.45+np.array((.12, .055, .02), np.float32))*ok   # de dentro do salão escuro, a rua parece mais clara; foco cai quando a câmera está em alguém de perto
TOCHAS_ = [(x*.79, y-.85, 3.35) for y in (1.5, 7.5, 13.5, 19.5) for x in (-4.1, 4.1)]   # as mesmas de masmorra.py
def cabelo_firme(im, Z, c, cab):
    """passando debaixo da lâmpada, o cabelo vermelho vira branco: segura só a luz da cabeça, sem perder a cor"""
    d, n = c.raio(1); P_ = c.p+d*(np.minimum(Z, 60)*n)[..., None]; k = np.clip((.62-np.linalg.norm((P_-np.array(cab)-(0, 0, .12))*(1, 1, .8), axis=-1))/.12, 0, 1); k = cv2.GaussianBlur(k.astype(np.float32), (0, 0), 1.)[..., None]; m = im.max(-1, keepdims=True); alvo = np.where(m > .62, .62+.34*(1-np.exp(-(m-.62)/.9)), m); o = im*alvo/np.maximum(m, 1e-4); return im*(1-k)+o*k
def salao_aceso(im, Z, c, t):
    """da rua, o salão aparece sem as tochas (só penumbra roxa) e vira 'céu'. Reacende pela posição real de cada pixel: poça de luz de cada tocha, clarão de brasa no fundo, arcos e colunas da frente recortados contra ele e a rosácea apagada"""
    d, n = c.raio(1); P_ = c.p+d*(np.minimum(Z, 400)*n)[..., None]; X, Y, z = P_[..., 0], P_[..., 1], P_[..., 2]; m = ((Y < 21.8) & (Y > -10) & (np.abs(X) < 5.5) & (z < 11)).astype(np.float32)
    if m.sum() < 40: return im
    m = cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)), (0, 0), .75)[..., None]; lu = im.mean(-1); vit = np.clip((2.35-np.hypot(X, z-6.2))/.25, 0, 1)*(Y < -7.6); base = float(np.median(lu[(m[..., 0] > .5) & (z > 2)])) if ((m[..., 0] > .5) & (z > 2)).any() else .1; lu = lu*(1-vit)+base*vit
    fino = cv2.GaussianBlur(lu, (0, 0), 6.); al = np.clip(lu/np.maximum(fino, 1e-3), .55, 1.7)**1.25; E_ = np.zeros(im.shape, np.float32)
    for k, (tx, ty, tz) in enumerate(TOCHAS_): f_ = .86+.10*math.sin(t*11+k*2.1)+.06*math.sin(t*23+k*4.7); d2 = (X-tx)**2+(Y-ty)**2+(z-tz)**2; E_ += (3.4*f_/(1.1+d2*.50))[..., None]*np.array((1., .50, .17), np.float32)
    fundo = np.clip((9.-Y)/17, 0, 1)**1.3; br = np.exp(-np.abs(X/3.7)**2.6-np.abs((z-1.4)/3.6)**2.2)*fundo*1.4*(.92+.08*math.sin(t*7)); pe = np.array((.42, .33, .28), np.float32)*al[..., None]; roxo = np.array((.055, .032, .085), np.float32)
    o = pe*(E_+roxo*2.2)+br[..., None]*np.array((1.55, .52, .10), np.float32)*.95*(.75+.25*al[..., None]); o = o+(fundo*.16)[..., None]*np.array((.9, .34, .16), np.float32)*np.exp(-np.maximum(z-1, 0)/4.5)[..., None]
    cham = np.clip((lu-.42)/.2, 0, 1)*(z > 2.4)*(1-vit); o = o*(1-cham[..., None])+im*1.6*cham[..., None]; return im*(1-m)+o.astype(np.float32)*m
def moeda_ouro(im, Z, c, cab, t=9., ponta=None):
    """moeda estoura na luz e vira bola branca. Moeda = coisa pequena solta no ar, mais perto que o fundo em volta e fora do corpo do herói; volta a ser ouro sem perder a luz e a sombra dela"""
    _, zh = pt(c, cab); d, n = c.raio(1); P_ = c.p+d*(np.minimum(Z, 60)*n)[..., None]; z8 = (np.clip(Z/14, 0, 1)*255).astype(np.uint8); solta = z8.astype(int) < cv2.medianBlur(z8, 41).astype(int)-3
    perto = Z < zh-.42; no_ar = P_[..., 2] > (1.95 if t < .5 else .10); longe = np.hypot(P_[..., 0]-cab[0], P_[..., 1]-cab[1]) > .44; claro = im[..., 1] > .42*im[..., 0]
    m = (no_ar & longe & claro & (perto | solta) & ((Z < 4.6) | (P_[..., 2] > 2.6))).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    if ponta: # a espada não é moeda: a faixa da lâmina e da guarda fica prateada, menos onde uma moeda passa na frente dela
        T_ = np.array(ponta); B_ = T_-np.array((.10, -.12, 1.))/1.012*1.22; (x1, y1), z1 = pt(c, T_); (x0, y0), z0 = pt(c, B_); Y, X = np.mgrid[0:c.H, 0:c.W]; u = np.clip(((X-x0)*(x1-x0)+(Y-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2), -.02, 1.3); dl = np.hypot(X-x0-u*(x1-x0), Y-y0-u*(y1-y0)); m[(dl < np.where(u < .42, 30, 12)) & (Z > min(z0, z1)-.22)] = 0
    m = cv2.GaussianBlur(cv2.dilate(m, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.)[..., None]
    lu = im.max(-1, keepdims=True); lu = lu/(1+.38*lu); return im*(1-m)+m*(lu*np.array((1.30, .43, .035), np.float32)+np.maximum(lu-.66, 0)*np.array((.6, .62, .30), np.float32))
def capa_limpa(im, c, cab):
    """armadura que fura a capa nas costas por poucos quadros: só na janela do meio das costas, o que não é vermelho volta a ser capa"""
    (x, y), z = pt(c, cab); k = c.f/z; x0, x1, y0, y1 = int(x-.22*k), int(x+.16*k), int(y+.34*k), int(y+.76*k); w = im[y0:y1, x0:x1]; g8 = (np.clip(im/3., 0, 1)**(1/2.2)*255).astype(np.uint8); md = ((cv2.medianBlur(g8, 31).astype(np.float32)/255)**2.2*3.)[y0:y1, x0:x1]
    m = ((w[..., 1] > .09*w[..., 0]) & (w[..., 0] > .12)).astype(np.uint8); m = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), .8)[..., None]; o = im.copy(); o[y0:y1, x0:x1] = w*(1-m)+md*m; return o
def asa_limpa(im, Z, c, cx=0.):
    """luz de tocha que passa pelas dobras da asa vira recorte com cara de dedo: troca só esses pedaços finos pela cor da asa em volta"""
    d, n = c.raio(1); Pm = c.p+d*(np.minimum(Z, 50)*n)[..., None]; asa = (np.abs(Pm[..., 0]-cx) > 1.05) & (Pm[..., 2] > 1.1) & (Z > 4.5) & (Z < 14) & (im[..., 0] > 2.0*im[..., 1])
    g8 = (np.clip(im/3., 0, 1)**(1/2.2)*255).astype(np.uint8); md = cv2.medianBlur(g8, 27); lu, lm = g8.astype(np.float32).max(-1), md.astype(np.float32).max(-1); vm = md.astype(np.float32); m = asa & (lu > lm*1.22+4) & (vm[..., 0] > vm[..., 1]*1.35)
    m = cv2.dilate(cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)), np.ones((3, 3), np.uint8)).astype(np.float32)*(im[..., 0] > 1.5*im[..., 1]); m = cv2.GaussianBlur(m, (0, 0), .8)[..., None]; return im*(1-m)+((vm/255)**2.2*3.)*m
RUA = ('cidade', 'portao', 'apagada', 'terno')
def fx(im, Z, c, q, i):
    n, t, F = q['cena'], q['t'], q['fx']; f = i; p = c.p; s = c.W/360
    if n == 'cidade': # sol entre os prédios, poeira dourada, pétalas
        (x, y), z = pt(c, c.p+np.array((.02, 1., .135))*900); (xa, ya), za = pt(c, c.p+np.array((.02, -1., .135))*900); im = qc.raios(im, Z, (x, y), '#ffb060', .22, 160.) if z > 0 else im
        im = qc.particulas(im, Z, c, t, 'poeira', 260, ((p[0]-9, p[1]-24, max(0, p[2]-6)), (p[0]+9, p[1]+9, p[2]+7)), '#ffd8a0', .6, 4.)
        if t > 5.2: im = qc.particulas(im, Z, c, t, 'petala', 160, ((-6, p[1]-12, .1), (6, p[1]+14, 7)), '#ffc860', 1., 3., 4); im = qc.particulas(im, Z, c, t, 'petala', 110, ((-6, p[1]-12, .1), (6, p[1]+14, 7)), '#ff7a8a', 1., 3., 9)
        return im
    im = qc.particulas(im, Z, c, t, 'poeira', 280, ((-5, -4, 0), (5, 16, 6)), '#ffd8a0', .75, 3.) if n != 'porta' else qc.particulas(im, Z, c, t, 'poeira', 200, ((-7.5, 2, 0), (-1.5, 8, 3.2)), '#ffe0b0', .7, 2.)
    if q.get('modo') != 'sol' and n not in ('porta',): im = qc.particulas(im, Z, c, t, 'brasa', 80, ((-5, -2, 0), (5, 14, 6)), '#ff8a30', .9, 3., 4)
    if n == 'dragao':
        (bx, by), bz = pt(c, F['boca']); r_ = F['ruge']
        if r_ > .05: # rugido: o ar entorta em anéis e saem brasas da boca
            T = P.Tela(c.W, c.H); [T.entorta((bx, by), (20+((t*2.6+k/3) % 1)*260)*s, 9*s, 5*s*r_*(1-((t*2.6+k/3) % 1))) for k in range(3)]; T.soma(np.exp(-((T.xx-bx)**2+(T.yy-by)**2)/(5.5*s)**2).astype(np.float32), P.FOGO['meio'], .55*r_); [P.brasas(T, (bx, by), f, i_, 9, .55, 24) for i_ in range(q['i0']+6, q['i0']+38, 5) if i_ <= f < i_+24]; im = cola_fx(im, T, Z, bz-.4)
        if t > BAQUE-.05: # poeira do baque: sai rente ao chão, em volta do corpo
            g = np.random.default_rng(12); k = 150; u = lim((t-BAQUE+.05)/.75); an = g.uniform(0, 6.28, k); r_ = (.7+2.3*u**.45*g.uniform(.5, 1.1, k)); Pp = np.stack([CORPO_X+np.cos(an)*r_*1.25, CORPO_Y+np.sin(an)*r_*.85-.3, .10+u**.6*g.uniform(.05, 1.0, k)], 1); im = bolhas(im, Z, c, Pp, (.20+.42*u)*g.uniform(.6, 1.2, k), [P.hx('#d8a088')]*k, .11*(1-u)**.8*np.ones(k), .95); T = P.Tela(c.W, c.H); (x, y), z = pt(c, (CORPO_X, CORPO_Y-1.2, .1)); P.brasas(T, (x, y), f, q['i0']+95, 26, 1.0, 26); im = cola_fx(im, T, Z, z-1.5)
        if q.get('espada') and 1.95 < t < 2.75: # rastro da lâmina
            L = [e for e in q['espada'] if t-.20 <= e[0] <= t+1e-6]
            if len(L) > 1:
                T = P.Tela(c.W, c.H); A = [(pt(c, a)[0], pt(c, b)[0]) for _, a, b in L]
                for k in range(len(A)-1): u = (k+1)/len(A); T.soma(T.mascara([[A[k][0], A[k][1], A[k+1][1], A[k+1][0]]]), P.LUZ['meio'], .55*u*u)
                im = cola_fx(im, T, Z, pt(c, L[-1][1])[1]-.3)
    if F.get('hit') and n == 'dragao':
        (x, y), z = pt(c, F['hit']); ini = q['i0']+75; T = P.Tela(c.W, c.H); P.explosao(T, (x, y), f, ini, 62, 20); P.brasas(T, (x, y), f, ini, 46, 1.5); P.onda(T, (x, y), f, ini, 300, 12); im = cola_fx(im, T)
    T = lambda: P.Tela(c.W, c.H); q0 = lambda seg: q['i0']+round(seg*30)
    if F.get('raio') and n in ('saco', 'encaixe'): # os dois cacos se puxam
        a, b, k = F['raio']; (pa, za), (pb, zb) = pt(c, a), pt(c, b); X = T(); [P.raio(X, pa, pb, f, 5., .8*k, 2, .22, sem=j) for j in range(2)]; P.faiscas_eletricas(X, pa, 16*s, f, 3, .5*k); P.faiscas_eletricas(X, pb, 16*s, f, 3, .5*k, sem=5); im = cola_fx(im, X, Z, min(za, zb)-.15)
    if F.get('estalo') or F.get('encaixa'):
        (x, y), z = pt(c, F.get('estalo') or F['encaixa']); ini = q0(3.32 if n == 'saco' else 2.92); X = T(); P.estrela(X, (x, y), f, ini, 150 if n == 'saco' else 260, P.RAIO, 14, 8); P.onda(X, (x, y), f, ini, 200 if n == 'saco' else 420, 14, P.RAIO); P.brasas(X, (x, y), f, ini, 30 if n == 'saco' else 60, 1.1, 34, P.RAIO); im = cola_fx(im, X)
    if n == 'encaixe': im = fogueira(im, Z, c, F['esq'], .9*F['chama_lados'], t, 1) if F['chama_lados'] > .03 else im; im = fogueira(im, Z, c, F['dir'], .9*F['chama_lados'], t, 2) if F['chama_lados'] > .03 else im
    if n == 'encaixe' and F.get('brilho'): im = qc.particulas(im, Z, c, t, 'brasa', 60, ((3.0, -.5, .1), (4.4, .7, 2.0)), '#7ad8ff', 1.2, 1.8, 6)
    if n == 'fogo':
        if F.get('jato'): im = jato(im, Z, c, *F['jato'], t)
        if F.get('carga'): (x, y), z = pt(c, F['carga'][0]); X = T(); P.suga(X, (x, y), 70*s, f, q0(0), 26, P.FOGO, .8); im = cola_fx(im, X, Z, z-.4)
        im = qc.particulas(im, Z, c, t, 'brasa', 220, ((-3, 0, 0), (5, 9, 4)), '#ff9a40', 1.3, 3., 12)
    if n == 'portao' and F.get('trinco'): g = np.random.default_rng(5); u = (t-3.2)/.4; k = 60; an = g.uniform(0, 6.28, k); d = u**.5*g.uniform(.3, 1.5, k); im = bolhas(im, Z, c, np.array(F['trinco'])+np.stack([np.cos(an)*d*1.2, -abs(np.sin(an))*d*.9-.15, -1.25+np.abs(np.sin(an*3))*d*.8], 1), .10+.25*u*np.ones(k), [P.hx('#c8a488')]*k, .10*(1-u)*np.ones(k), .9)
    if n == 'zero':
        for p_ in F.get('tochas') or []: g = np.random.default_rng(8); k = 14; ph = (g.random(k)+t*.9) % 1; im = bolhas(im, Z, c, np.array(p_)+np.stack([g.normal(0, .06, k), g.normal(0, .06, k), ph*1.3], 1), .08+.20*ph, [P.hx('#8a88b0')]*k, .16*(1-ph), .9)
        if F.get('forma') is not None: # cinza e brasa se juntam no corpo
            g = np.random.default_rng(4); k = 260; f_ = F['forma']; an = g.uniform(0, 6.28, k); al = g.uniform(.1, 4.2, k); r_ = g.uniform(.4, 2.2, k)*(.35+2.2*f_); an = an+t*2.2; im = bolhas(im, Z, c, np.stack([.15+np.cos(an)*r_, 8.4+np.sin(an)*r_*.8, al], 1), .035+.03*g.random(k), [P.FOGO['meio'] if j % 3 else P.FOGO['fora'] for j in range(k)], (.7+.6*np.sin(t*20+an))*(.35+.65*(1-f_)), .7)
    if n == 'varrida':
        L = q.get('rastros') or []; L = [e for e in L if t-.17 <= e[0] <= t+1e-6]
        if len(L) > 1:
            X = T(); A = [[pt(c, np.array(b)+(np.array(b)-np.array(a))*.28)[0], pt(c, np.array(b)*.62+np.array(a)*.38)[0]] for _, b, a in L]
            for k in range(len(A)-1): u = (k+1)/len(A); X.soma(X.mascara([[A[k][0], A[k][1], A[k+1][1], A[k+1][0]]]), P.RAIO['meio'], .9*u*u); X.soma(X.mascara([[A[k][0], tuple(np.array(A[k][0])*.86+np.array(A[k][1])*.14), tuple(np.array(A[k+1][0])*.86+np.array(A[k+1][1])*.14), A[k+1][0]]]), P.RAIO['nucleo'], 1.2*u)
            im = cola_fx(im, X)
        if F.get('golpe'): (x, y), z = pt(c, F['golpe']); X = T(); ini = q0(1.72); P.onda(X, (x, y), f, ini, 620, 18, P.RAIO); P.estrela(X, (x, y), f, ini, 420, P.RAIO, 18, 7); P.brasas(X, (x, y), f, ini, 70, 1.6, 34, P.RAIO); im = cola_fx(im, X, Z, z-2.5)
        if F.get('poeira'): # o dragão vira poeira de luz
            g = np.random.default_rng(9); k = 520; so = F['poeira']; a0 = g.random(k)*.75; u = lim_((so*1.25-a0)/.5); x = g.normal(-.55, 1.0, k); y = g.normal(8.0, 1.1, k); z_ = np.abs(g.normal(1.7, 1.0, k)); w = g.uniform(0, 6.28, k); Pp = np.stack([x+np.sin(w+t*1.6)*.5*u-1.2*u*u, y-1.4*u, z_+2.6*u*g.uniform(.4, 1.2, k)], 1); im = bolhas(im, Z, c, Pp, .030+.035*g.random(k), [(P.LUZ['meio'] if j % 3 else P.RAIO['meio']) for j in range(k)], np.where(u > 0, np.sin(np.pi*lim_(u*.96+.04))**.6, 0)*(1.0+.5*np.sin(t*17+w)), .7)
    if n in ('apagada', 'terno') and F.get('raios'): # o sol entra pelo portão
        (x, y), z = pt(c, (0, 90, 12)); im = qc.raios(im, Z, (x, y), '#ffc070', .30*F['raios'], 45.) if z > 0 else im
    if F.get('bate'): pass
    if n == 'pose': # brilho de estrela na ponta da espada
        (x, y), z = pt(c, F['ponta']); T = P.Tela(c.W, c.H); u = max(math.exp(-((t-k)/.16)**2) for k in (.62, 2.0, 3.5)); r = 40*s*u
        if u > .05:
            for a in (0, np.pi/2): dx, dy = math.cos(a), math.sin(a); T.soma(T.mascara([[(x+dx*r*1.5, y+dy*r*1.5), (x-dy*r*.07, y+dx*r*.07), (x-dx*r*1.5, y-dy*r*1.5), (x+dy*r*.07, y-dx*r*.07)]]), P.LUZ['nucleo'], 1.4*u)
            im = cola_fx(im, T)
    return im
def dados_cena(D, n):
    L = RO.lista(n); J = {}; i0 = L[0][0]
    for i, t, faz, pl in L:
        if faz: a = f'{D}/{i:05d}.json'; J[i] = dict(json.load(open(a)), i0=i0) if os.path.exists(a) else None
    esp = [(q['t'], *q['fx']['espada']) for q in J.values() if q and q['fx'].get('espada')]; [q.update(espada=esp) for q in J.values() if q and esp]; ra = [(q['t'], *q['fx']['rastro']) for q in J.values() if q and q['fx'].get('rastro')]; [q.update(rastros=ra) for q in J.values() if q and ra]; return L, J
def luz(D, S, n, so=None):
    os.makedirs(S+'/luz', exist_ok=True); L, J = dados_cena(D, n); K = [(i, pl) for i, t, faz, pl in L if faz and J[i]]; ant = None; pa = None
    for k, (i, pl) in enumerate(K):
        o = f'{S}/luz/{i:05d}.png'
        if so and not any(0 <= x-i <= 8 for x in so) and i not in so: ant = None; continue
        if pl != pa: ant = None; pa = pl
        q = J[i]; im, Z = qc.le(f'{D}/{i:05d}.exr'); c = qc.Cam(q['M'], q['mm'], q['W'], q['H']); rua = n in RUA and not (n == 'apagada' or (n == 'portao' and q['t'] >= 2.6)); im = salao_aceso(ceu_limpo(im, Z, c, q['t']), Z, c, q['t']) if n == 'cidade' and q['t'] >= 6.7 else ceu_limpo(im, Z, c, q['t']+(0 if n == 'cidade' else 80)) if rua else asa_limpa(im, Z, c, -.5 if n == 'varrida' else 0.) if n in ('dragao', 'zero', 'fogo', 'varrida') else im; im = im if rua else rua_fora(im, Z, c, q['t'], perto=min([np.linalg.norm(np.array(v)-c.p) for v in q['rostos'].values()] or [9.])); im = capa_limpa(im, c, q['rostos']['VL']) if n == 'dragao' and i in (338, 339) else moeda_ouro(im, Z, c, q['rostos']['VL'], q['t'], q['fx'].get('ponta')) if n == 'pose' else cabelo_firme(im, Z, c, q['rostos']['NI']) if n == 'porta' and q['t'] < 1.7 else capa_limpa(im, c, q['rostos']['VL']) if n == 'cidade' and q['t'] >= 6.7 else im; im = qc.firme(im, Z, c, ant, vivos=[v[:2] for v in q['rostos'].values()]); ant = (im, Z, c); im = qc.ar_iluminado(im, Z, c, luzes_ar(q), .0042); im = fx(im, Z, c, q, i)
        v = next((K[j][0] for j in (k+1, k-1) if 0 <= j < len(K) and K[j][1] == pl), None)
        if v: b = J[v]; ob = .5/abs(v-i); bo = q['fx'].get('corpo'); co = [(np.array(bo['p'])+(0, 0, z_), np.array(bo['p'])+(0, 0, z_)+np.array(bo['v'])/30*abs(v-i)*(1 if v > i else -1), .75) for z_ in (.35, 1.05)] if bo else (); im = qc.movimento(im, Z, c, qc.Cam(b['M'], b['mm'], b['W'], b['H']), co, ob, 9, 26.)
        cv2.imwrite(o, (qc.revela(im, grao=0, aberra=0, **({} if rua else dict(bloom=.12, expo=.84)))[..., ::-1]*65535+.5).astype(np.uint16))   # na masmorra o brilho contido deixa pele, tecido e traço aparecerem
# ---------- B: placas, legenda, impacto ----------
@lru_cache(None)
def fonte(t, g='Black'): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{g}.otf', int(t))
class Camada:
    def __init__(s): s.im = Image.new('RGBA', (W, H)); s.d = ImageDraw.Draw(s.im); s.nada = True
    def cola(s, x0, y0, m, cor, a): # tinta com máscara lisa, somada por cima do que já existe (nunca fura a placa de baixo)
        t = Image.new('RGBA', m.size, cor+(0,)); t.putalpha(m.point(lambda v: int(v*lim(a)+.5))); s.poe(t, x0, y0)
    def poe(s, t, x0, y0):
        if x0 >= W or y0 >= H or x0+t.width <= 0 or y0+t.height <= 0: return   # inteiro fora da tela
        s.nada = False; cx, cy = max(0, -x0), max(0, -y0); t = t.crop((cx, cy, min(t.width, W-x0), min(t.height, H-y0)))
        if t.width > 0 and t.height > 0: s.im.alpha_composite(t, (x0+cx, y0+cy))
    def forma(s, x0, y0, x1, y1, r, cor, a, dentro=0): # canto redondo desenhado 4 vezes maior e reduzido: borda sem degrau. dentro > 0: só o aro dessa grossura
        X, Y = int(math.floor(x0))-1, int(math.floor(y0))-1; w, h = int(math.ceil(x1))+1-X, int(math.ceil(y1))+1-Y; k = 4; g = Image.new('L', (w*k, h*k)); d = ImageDraw.Draw(g); q = lambda e: ((x0+e-X)*k, (y0+e-Y)*k, (x1-e-X)*k-1, (y1-e-Y)*k-1)
        d.rounded_rectangle(q(0), min(r, (y1-y0)/2, (x1-x0)/2)*k, fill=255)
        if dentro and min(x1-x0, y1-y0) > 2*dentro+1: d.rounded_rectangle(q(dentro), max(0, min(r, (y1-y0)/2, (x1-x0)/2)-dentro)*k, fill=0)
        s.cola(X, Y, g.resize((w, h), Image.BOX), cor, a)
    def texto(s, x, y, tx, tam, cor=(255, 255, 255), a=1., anc='mm', g='Black', cont=0, cc=(22, 10, 26)):
        if a <= .01 or not tx.strip(): return
        f = fonte(tam, g); b = s.d.textbbox((x, y), tx, font=f, anchor=anc, stroke_width=int(cont)); X, Y = int(math.floor(b[0]))-3, int(math.floor(b[1]))-3; t = Image.new('RGBA', (int(math.ceil(b[2]))+3-X, int(math.ceil(b[3]))+3-Y), (cc if cont else cor)+(0,)); ImageDraw.Draw(t).text((x-X, y-Y), tx, font=f, fill=cor+(255,), anchor=anc, stroke_width=int(cont), stroke_fill=cc+(255,))
        if a < 1: t.putalpha(t.getchannel('A').point(lambda v: int(v*lim(a)+.5)))
        s.poe(t, X, Y)
    def caixa(s, x0, y0, x1, y1, r=28, cor=VIDRO, a=.78, borda=None, l=5):
        if x1-x0 > 2 and y1-y0 > 2: s.forma(x0, y0, x1, y1, r, cor, a); borda and s.forma(x0, y0, x1, y1, r, borda, a*1.2, l)
    def junta(s, im, sombra=.5):
        if s.nada: return im
        b = s.im.getbbox(); m = 60
        if not b: return im   # nada escrito neste quadro
        x0, y0, x1, y1 = max(0, b[0]-m), max(0, b[1]-m), min(W, b[2]+m), min(H, b[3]+m); c = np.asarray(s.im.crop((x0, y0, x1, y1)), np.float32)/255; a = c[..., 3:]; k = im[y0:y1, x0:x1]; g = cv2.resize(cv2.GaussianBlur(cv2.resize(a[..., 0], None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 5), (x1-x0, y1-y0))[..., None]; k = k*(1-g*sombra); im[y0:y1, x0:x1] = k*(1-a)+c[..., :3]*a; return im
larg = lambda t, tam, g='Black': fonte(tam, g).getlength(t)
def cartoes():
    C = []
    for k, quem, ini in RO.FALAS:
        T = RO.TEMPOS[k]; pal = T['p']; j = 0; B = []
        for seg in RO.TX[k].split('|'): L = []; [L.append((w, ini+pal[j+m][1])) for m, w in enumerate(seg.split())]; j += len(seg.split()); B.append(L)
        assert j == len(pal), (k, j, len(pal))
        for m, L in enumerate(B): C.append((L[0][1]-.06, B[m+1][0][1]-.06 if m+1 < len(B) else ini+T['dur']+.35, L))
    return C
CART = [(a, min(b, next(x+d for x, d, *_ in RO.CENAS.values() if x <= a+.05 < x+d)), L) for a, b, L in cartoes()]   # legenda nunca passa do corte
def legenda(C, t, y=1990, tam=104):
    for a, b, L in CART:
        if not a <= t < b: continue
        dentro = False; E = []
        for w, s in L: am = '*' in w or dentro; E.append((w.replace('*', ''), s, am)); dentro = (not dentro) if w.count('*') == 1 else dentro
        tm = tam; esp = larg(' ', tm)
        while sum(larg(w, tm) for w, _, _ in E)+esp*(len(E)-1) > 1260: tm -= 4; esp = larg(' ', tm)
        x = W/2-(sum(larg(w, tm) for w, _, _ in E)+esp*(len(E)-1))/2; sa = lim((b-t)/.10)
        for w, s, am in E:
            u = lim((t-s+.06)/.11)
            if u > 0: q = 1+.05*math.sin(math.pi*u) if u < 1 else 1.; C.texto(x+larg(w, tm)/2, y+(1-u)**2*26, w, tm*q, AMB if am else (255, 255, 255), u*sa, 'mm', 'Black', 13)
            x += larg(w, tm)+esp
def quica(u): u = lim(u); return 1-math.exp(-5.5*u)*math.cos(8*u)*(1-u)
def aovivo(C, t, a, gente): # selo de transmissão, em tamanho que se lê no celular
    l1 = 118+larg('AO VIVO', 60); C.caixa(70, 226, 70+l1, 334, 26, (214, 34, 44), .96*a); C.forma(98, 261, 136, 299, 99, (255, 255, 255), a*(.55+.45*math.sin(t*6))); C.texto(156, 281, 'AO VIVO', 60, a=a, anc='lm', cont=0)
    x = 70+l1+18; C.caixa(x, 226, x+64+larg(gente, 60, 'Bold'), 334, 26, (18, 10, 24), .62*a); C.texto(x+32, 281, gente, 60, a=a, anc='lm', g='Bold', cont=0)
def chefe(C, u, nome, nv, vida, dano=0., some=0.): # barra do chefão
    a = 1-some; w = 1120*sua(u/.6); x0 = W/2-w/2; y = 500; C.texto(W/2, y-74, nome, 74, CREME, sua((u-.3)/.4)*a, 'mm', 'Black', 9); C.caixa(x0-8, y-16, x0+w+8, y+36, 26, (20, 8, 16), .86*a, (255, 226, 170), 5)
    if dano > vida: C.caixa(x0, y-8, x0+w*dano, y+28, 18, (255, 240, 200), a)
    if vida > .004: C.caixa(x0, y-8, x0+w*vida, y+28, 18, (226, 44, 44), a)
    C.caixa(W/2-92, y+50, W/2+92, y+108, 18, (255, 190, 60), .96*a*sua((u-.4)/.4)); C.texto(W/2, y+79, nv, 42, (52, 22, 8), a*sua((u-.4)/.4))
def nome(C, u, s, tx, sub, cor, x=92, y=1560): # quem é: nome, risco, título
    a = sua(u/.35)*(1-s); dx = -(1-sua(u/.4))*120; C.texto(x+dx, y, tx, 150, a=a, anc='lm', cont=13); C.caixa(x+dx, y+88, x+dx+max(8, larg(tx, 150)*sua((u-.15)/.5)), y+102, 7, cor, a); C.texto(x+dx, y+152, sub, 66, CREME if cor is VERM else cor, a*sua((u-.3)/.3), 'lm', 'Black', 9)
def ganho(C, u, tx, x, y, cor, tam=92): # número que pula e sobe
    if 0 < u < 1: C.texto(x, y-150*sai(u), tx, tam*(.6+.4*quica(u*2.2)), cor, lim((1-u)/.3), 'mm', 'Black', 11)
def relogio(C, seg, a=1., cx=W/2, y=330, tam=190, alerta=False, rotulo='O DRAGÃO RENASCE EM'):
    s_ = max(0, math.ceil(seg-1e-6)); tx = f'{s_//60:02d}:{s_%60:02d}'; w = larg('00:00', tam)+110; cor = VERM if alerta else CREME; C.caixa(cx-w/2, y-tam*.62, cx+w/2, y+tam*.62, 40, (20, 8, 24), .80*a, VERM if alerta else (255, 206, 120), 7); x = cx-larg('00:00', tam)/2
    for ch, m in zip(tx, '00:00'): lw = larg(m, tam); C.texto(x+lw/2, y, ch, tam, cor, a); x += lw   # algarismo de largura fixa: o relógio não dança
    rotulo and C.texto(cx, y-tam*.62-46, rotulo, 50, AMB, a, 'mm', 'Bold', 8)
def cartao(C, u, s, linhas, x, y, w, borda, a=.84): # painel que abre: [(texto, tamanho, cor)]
    sai_ = 1-lim(s/.45); q = sua(u/.28)*(1-lim((s-.40)/.60)); h = sum(l[1]*1.28 for l in linhas)+64;   # na saída o texto some primeiro e só depois a caixa encolhe
    C.caixa(x-w/2*q, y, x+w/2*q, y+h*(.2+.8*sua((u-.12)/.25)), 34, VIDRO, a*q, borda, 6); yy = y+32
    for k, (tx, tm, cor) in enumerate(linhas): C.texto(x, yy+tm*.62, tx, tm, cor, sua((u-.25-k*.10)/.18)*sai_); yy += tm*1.28
def carta(C, im, x, y, w, h, letra, nome_, sub, cor, u): # opção A ou B
    if u <= 0: return
    q = quica(u); gi = max(.04, abs(math.cos((1-sua(u/.6))*math.pi*1.5))); cy = y+h/2+260*(1-sua(u/.5)); x0, x1 = x-w/2*gi, x+w/2*gi; C.caixa(x0, cy-h/2, x1, cy+h/2, 54, (26, 14, 38), .93, cor, 12); v = sua((u-.55)/.3)
    if v > 0: C.forma(x-104, cy-h/2+54, x+104, cy-h/2+262, 104, cor, v); C.texto(x, cy-h/2+156, letra, 170, (28, 12, 30), v); C.texto(x, cy+66, nome_, 104, a=v); [C.texto(x, cy+168+k*62, l, 52, (226, 218, 240), v, 'mm', 'Bold') for k, l in enumerate(sub)]
RELOGIO = dict(relogio=lambda t: 600-t*3.2, espada=lambda t: 418-t*9, celular=lambda t: 305-t*14, saco=lambda t: 123-t*3.0, portao=lambda t: 44-t*5.6, zero=lambda t: 3-t*1.82)
def placas(im, n, t, tf):
    C = Camada()
    if n == 'cidade' and t > 5.2: aovivo(C, t, sua((t-5.2)/.2), '2,3 mi assistindo')
    if n == 'dragao':
        aovivo(C, t, 1., '2,3 mi assistindo'); d = lim((t-2.52)/.16); v = 1-sai(d) if t > 2.52 else 1.; chefe(C, lim((t-.15)/.8), 'DRAGÃO DE BRASA', 'NV 40', v, 1-sua((t-2.8)/.4), sua((t-3.3)/.25)); ganho(C, (t-2.56)/.85, '99.999', 860, 1010, (255, 236, 120), 170)
    if n == 'pose': aovivo(C, t, 1., '4,1 mi assistindo'); nome(C, (t-.45)/1., sua((t-3.2)/.25), 'VALENTE', 'HERÓI Nº 1  ·  NÍVEL 87', OURO); [ganho(C, (t-a)/1.1, tx, x, y, OURO, 88) for a, tx, x, y in ((.9, '+50.000', 1120, 1210), (1.9, '+80.000', 1130, 1190), (2.9, '+120.000', 1110, 1210))]
    if n == 'porta': nome(C, (t-2.1)/1., sua((t-4.35)/.25), 'NINA', 'FAXINEIRA  ·  NÍVEL 0', AZUL, y=1640)
    if n in RELOGIO: v = RELOGIO[n](t); fim_ = n == 'zero'; relogio(C, v, sua(t/.25) if n == 'relogio' else 1.-(sua((t-3.4)/.3) if fim_ else 0), y=360, tam=(190 if n not in ('portao', 'zero') else 215)*(1+(.10*math.exp(-((v*-1) % 1)*7) if v < 11 else 0)), alerta=v < 60)
    if n == 'espada': u = t-.75; s_ = sua((t-3.0)/.2); u > 0 and cartao(C, u, s_, [('ESPADA QUEBRADA', 62, CREME), ('LIXO  ·  R$ 0,50', 82, AMB)], 560, 1560, 740, (196, 186, 214))
    if n == 'celular' and t > 5.35: cartao(C, t-5.35, sua((t-7.75)/.2), [('R$ 20.000  ÷  R$ 0,50', 62, CREME), ('= 40.000 ESPADAS', 92, AMB)], W/2, 1600, 1010, AMB)
    if n == 'saco' and t > 3.30: u = lim((t-3.30)/.2); C.texto(W/2, 640, 'LIXO + LIXO = ?', 130*(.7+.3*quica(u)), AZUL, u, 'mm', 'Black', 14)
    if n == 'portao' and 3.2 < t < 4.1: u = lim((t-3.2)/.12); C.texto(W/2, 700, 'TRANCADO', 210*(1.5-.5*u), VERM, u*(1-sua((t-3.95)/.15)), 'mm', 'Black', 18)
    if n == 'zero' and t > 3.9: chefe(C, lim((t-3.9)/.8), 'DRAGÃO DE BRASA', 'NV 40', sua((t-4.3)/.8))
    if n == 'fogo': chefe(C, 1., 'DRAGÃO DE BRASA', 'NV 40', 1.)
    if n == 'encaixe' and t > 3.25: u = t-3.25; cartao(C, u, sua((t-4.85)/.15), [('ITEM LENDÁRIO', 66, OURO), ('VASSOURA DO FIM', 118, (255, 255, 255)), ('lixo + lixo', 58, AZUL)], W/2, 1880, 1210, OURO, .88)
    if n == 'varrida': v = 1-sai((t-1.84)/.2) if t > 1.84 else 1.; chefe(C, 1., 'DRAGÃO DE BRASA', 'NV 40', v, 1-sua((t-2.3)/.4), sua((t-3.4)/.3)); ganho(C, (t-1.90)/1.1, 'APAGADO', 700, 1010, AZUL, 190)
    if n == 'apagada' and 1.9 < t < 3.9: cartao(C, t-1.9, sua((t-3.7)/.2), [('MASMORRA APAGADA', 100, OURO), ('PRIMEIRA VEZ NA HISTÓRIA', 70, CREME)], W/2, 420, 1290, OURO)
    if n == 'terno' and 2.6 < t < 6.2: nome(C, (t-2.7)/1., sua((t-5.9)/.25), 'COLOSSO S.A.', 'DONA DAS MASMORRAS', VERM, y=1590)
    if n == 'terno' and 7.0 < t < 9.35: u = lim((t-7.0)/.25); C.texto(W/2, 318, 'R$ 20.000', 210*(.7+.3*quica(u)), VERDE, u, 'mm', 'Black', 18)
    if n == 'escolha' and t > PARA: # congelou: cor vai embora, o público decide
        v = t-PARA; f = sua(v/.25); lu = im.mean(-1, keepdims=True); im = im*(1-.62*f)+lu*np.array((.78, .72, 1.15), np.float32)*.62*f; yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]; im = im*(1-f*(.10+.55*np.clip((yy-.49)/.12, 0, 1)))*(1-.88*f*np.clip((yy-.885)/.055, 0, 1)); C.texto(W/2, 1345, 'O QUE A NINA FAZ?', 112, a=sua((v-.15)/.25), cont=13); pu = math.sin((v-1.75)*4.2)*sua((v-1.6)/.3); pa, pb = max(0, pu), max(0, -pu); [C.forma(x_-305-18*p_, 1440-18*p_, x_+305+18*p_, 2060+18*p_, 66, c_, .75*p_) for x_, p_, c_ in ((382, pa, AMB), (1058, pb, AZUL)) if p_ > .02]; carta(C, im, 382, 1440-9*pa, 610+18*pa, 620+18*pa, 'A', 'VENDER', ('paga a dívida', 'e salva a oficina'), AMB, (v-.35)/.6); carta(C, im, 1058, 1440-9*pb, 610+18*pb, 620+18*pb, 'B', 'GUARDAR', ('fica forte', 'e perde a oficina'), AZUL, (v-.62)/.6); a = sua((v-1.3)/.3); C.texto(W/2, 2150, 'COMENTE  A  OU  B', 104*(1+.02*math.sin(v*7)), AMB, a, 'mm', 'Black', 13); C.texto(W/2, 2244, 'a mais votada vira o próximo episódio', 60, CREME, a, 'mm', 'Bold', 9)
    legenda(C, tf, y=2212 if n == 'celular' and t < 2.6 else 1990); return C.junta(im)
PARA = 2.4
def degrau(x, a, b): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def impacto2k(D, i, hit, passo): # quadro de impacto desenhado já em 2K: silhueta do herói e do bicho pela profundidade, duas cores, raios saindo do golpe, nenhuma borda em degrau
    q = json.load(open(f'{D}/{i:05d}.json')); im, Z = qc.le(f'{D}/{i:05d}.exr'); c = qc.Cam(q['M'], q['mm'], q['W'], q['H']); (x, y), _ = pt(c, hit); x, y = x/c.W*W, y/c.H*H; d, n = c.raio(1); P_ = c.p+d*(np.minimum(Z, 60)*n)[..., None]
    fig = ((P_[..., 2] > .10) & (P_[..., 2] < 6.7) & (np.abs(P_[..., 0]) < 3.3) & (P_[..., 1] > 1.) & (P_[..., 1] < 10.2)).astype(np.uint8); k, L_, E, _ = cv2.connectedComponentsWithStats(fig); fig = np.isin(L_, [j for j in range(1, k) if E[j][4] > 260]).astype(np.float32)
    grande = lambda a, r: cv2.GaussianBlur(cv2.resize(cv2.GaussianBlur(a.astype(np.float32), (0, 0), r), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 3.2)
    f = grande(fig, .9); lm = np.clip(im.mean(-1), 0, 1.5)**.45; la_ = grande(lm, 1.9)-grande(lm, 15.); la_ = cv2.GaussianBlur(cv2.medianBlur((degrau(la_, -.02, .02)*255).astype(np.uint8), 61).astype(np.float32)/255, (0, 0), 7.)-.5; F = degrau(f, .47, .53); luz_ = degrau(la_, -.10, .10); borda = degrau(f, .24, .30)*(1-degrau(f, .66, .72)); dentro = degrau(-np.abs(la_), -.17, -.09)*F
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); an, ds = np.arctan2(yy-y, xx-x), np.hypot(xx-x, yy-y); g = np.random.default_rng(31+passo); ra = np.zeros((H, W), np.float32)
    for _ in range(34): z, lg, de = g.uniform(-math.pi, math.pi), g.uniform(.010, .045), H*g.uniform(.09, .24); q_ = np.abs((an-z+math.pi) % (2*math.pi)-math.pi)*ds; ra = np.maximum(ra, degrau(lg*np.maximum(ds-de, 0)*.9-q_, -1.5, 1.5)*(ds > de))
    v, cr, am, lar = [np.array(P.hx(h), np.float32)**(1/2.2) for h in ('#3a0d22', '#fff0cf', '#ffe9a8', '#e8641c')]; fd, fg, so = (v, cr, lar) if passo == 0 else (am, lar, v) if passo == 1 else (cr, v, lar); m = lambda A, B, u: A+(B-A)*u[..., None]
    o = m(np.broadcast_to(fd, (H, W, 3)), lar if passo != 2 else am, ra*.9); o = m(o, m(np.broadcast_to(so, (H, W, 3)), fg, luz_), F); o = m(o, np.array((.09, .02, .06), np.float32), np.clip(np.maximum(borda, dentro*.8), 0, 1)); fl = degrau(-(ds-H*(.030+.012*passo)*(1+.35*np.sin(an*9+passo)**8)), -2., 2.); return np.clip(m(o, np.array((1., .985, .93), np.float32), fl), 0, 1).astype(np.float32)
def fim(S, n, i, t, faz, viz, D):
    g = lambda j: cv2.imread(f'{S}/luz/{j:05d}.png', -1)[..., ::-1].astype(np.float32)/65535; im = g(i) if faz else qm.meio(g(viz[0]), g(viz[1]), (i-viz[0])/(viz[1]-viz[0]), NU); im = q2.em_2k(im, sem=i, nucleos=NU)
    if n == 'dragao' and 0 <= i-(RO.CENAS['dragao'][0]*30+75) < 3:
        im = impacto2k(D, i, json.load(open(f'{D}/{i:05d}.json'))['fx']['hit'], int(i-(RO.CENAS['dragao'][0]*30+75)))
    im = tremor(im, n, t); im = placas(im, n, t, i/30); cv2.imwrite(f'{S}/fim/{i:05d}.jpg', (im[..., ::-1]*255+.5).astype(np.uint8), [1, 95])
BAQUE, CORPO_X, CORPO_Y = 3.17, .55, 7.35   # quando e onde o corpo do dragão bate no chão
def tremor(im, n, t):
    if n != 'dragao' or t < BAQUE-.01: return im
    a = 34*math.exp(-(t-BAQUE)*8); return cv2.warpAffine(im, np.float32([[1, 0, a*.5*math.sin(t*71)], [0, 1, a*math.cos((t-BAQUE)*88)]]), (W, H), borderMode=cv2.BORDER_REFLECT)
def lentos(S, n, i, t): # câmera lenta: desenhos novos entre i e i+1
    for k, f in enumerate(RO.extras(i)):
        o = f'{S}/fim/{i:05d}_{k+1}.jpg'
        if os.path.exists(o): continue
        g = lambda j: cv2.imread(f'{S}/luz/{j:05d}.png', -1)[..., ::-1].astype(np.float32)/65535; im = q2.em_2k(qm.meio(g(i), g(i+1), f, NU), sem=i*7+k, nucleos=NU); im = placas(im, n, t+f/30, (i+f)/30); cv2.imwrite(o, (im[..., ::-1]*255+.5).astype(np.uint8), [1, 95])
def congela(S, so=None): # fim do episódio: a imagem para no último quadro da cena e o público escolhe; o quadro só respira (avanço de 3%)
    i0, a = max(i for i, *_ in RO.lista('escolha')), RO.CENAS['escolha'][0]; b = cv2.imread(f'{S}/luz/{i0:05d}.png', -1)[..., ::-1].astype(np.float32)/65535; b = q2.em_2k(b, sem=i0, nucleos=NU)
    for i in range(i0+1, round(RO.FIM*30)):
        o = f'{S}/fim/{i:05d}.jpg'
        if (so and i not in so) or (not so and os.path.exists(o)): continue
        z = 1+.03*(1-math.exp(-(i-i0)/38)); im = cv2.warpAffine(b, np.float32([[z, 0, W/2*(1-z)], [0, z, H*.42*(1-z)-140*(1-math.exp(-(i-i0)/5.))]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).clip(0, 1); im = placas(im, 'escolha', i/30-a, i/30); cv2.imwrite(o, (im[..., ::-1]*255+.5).astype(np.uint8), [1, 95])
if __name__ == '__main__':
    D, S = sys.argv[1:3]; SO = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None; os.makedirs(S+'/fim', exist_ok=True)
    for n in sys.argv[3].split(','):
        if n == 'congela': congela(S, SO); print('CENA', n, flush=True); continue
        os.environ.get('SO_FIM') or luz(D, S, n, SO); L, J = dados_cena(D, n); R = [i for i, t, faz, pl in L if faz]
        for i, t, faz, pl in L:
            (not SO or i in SO) and lentos(S, n, i, t)
            if (SO and i not in SO) or (not SO and os.path.exists(f'{S}/fim/{i:05d}.jpg')): continue
            fim(S, n, i, t, faz, None if faz else (max(r for r in R if r < i), min(r for r in R if r > i)), D)
        print('CENA', n, flush=True)
