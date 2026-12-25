"""ANIMAIS ARTICULADOS no traço do estilo: cada parte tem cor lisa, sombra desenhada, luz na borda e contorno escuro.
lobo(W, H, chao, esc, f, ...), aguia(...), leao(...) devolvem imagem com transparência (luz linear, cor já multiplicada)."""
import numpy as np, cv2
hx = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (1, 3, 5)], np.float32)**2.2; TRACO = hx('#120c16')
def suave(P, n=8, fecha=True):
    """curva que passa por todos os pontos"""
    P = np.asarray(P, float); m = len(P); L = []
    for i in range(m if fecha else m-1):
        a, b, c, d = [P[(i+k) % m] if fecha else P[int(np.clip(i+k, 0, m-1))] for k in (-1, 0, 1, 2)]
        for t in np.linspace(0, 1, n, endpoint=False): L.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(L if fecha else L+[P[-1]])
def membro(P, w):
    """perna, rabo ou pescoço: um traço grosso que dobra nas juntas sem quebrar"""
    Q = suave(P, 7, False); u = np.linspace(0, len(P)-1, len(Q)); g = np.interp(u, range(len(P)), w)[:, None]*.5; d = np.gradient(Q, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1)/(np.linalg.norm(d, axis=1, keepdims=True)+1e-6); a = np.arctan2(d[-1, 1], d[-1, 0]); t = np.linspace(np.pi/2, -np.pi/2, 7)[1:-1]; pon = Q[-1]+np.stack([np.cos(a+t), np.sin(a+t)], 1)*g[-1]; a = np.arctan2(-d[0, 1], -d[0, 0]); t = np.linspace(np.pi/2, -np.pi/2, 9)[1:-1]; ini = Q[0]+np.stack([np.cos(a+t)*.8, np.sin(a+t)*.8], 1)*g[0]; return np.concatenate([Q+n*g, pon, (Q-n*g)[::-1], ini])
def dobra(a, b, l1, l2, lado):
    """onde fica o joelho"""
    a, b = np.asarray(a, float), np.asarray(b, float); d = b-a; L = np.clip(np.hypot(*d), 1, (l1+l2)*.999); u = d/np.hypot(*d); x = (l1*l1-l2*l2+L*L)/(2*L); h = np.sqrt(max(0, l1*l1-x*x)); return a+u*x+np.array([-u[1], u[0]])*h*lado, a+u*L
class Tinta:
    def __init__(s, W, H, T, esc): s.W, s.H = W, H; s.c = np.zeros((H, W, 3), np.float32); s.a = np.zeros((H, W), np.float32); s.T = T; s.e = esc
    def parte(s, P, cor, som=.55, luz=1.22, desl=(-5, -9), traco=4.5, fio=True):
        """P no sistema do bicho; a sombra é a própria forma deslocada, com borda dura"""
        P = s.T(np.asarray(P, float)); g = max(1, int(round(traco*.60*s.e))); m = g+int(12*s.e)+3; x0, y0 = np.floor(P.min(0)).astype(int)-m; x1, y1 = np.ceil(P.max(0)).astype(int)+m; x0, y0, x1, y1 = max(0, x0), max(0, y0), min(s.W, x1), min(s.H, y1)
        if x1-x0 < 3 or y1-y0 < 3: return
        q = lambda D=(0, 0): (lambda M: (cv2.fillPoly(M, [((P-(x0, y0)+D)*16).round().astype(np.int32)], 255, cv2.LINE_AA, 4), M.astype(np.float32)/255)[1])(np.zeros((y1-y0, x1-x0), np.uint8)); f = q(); d = np.array(desl)*s.e; cor = np.asarray(cor, np.float32); c = np.broadcast_to(cor, (*f.shape, 3)).copy()
        if som < 1: k = (1-q(d))[..., None]; c = c*(1-k)+cor*np.array([som*.94, som*.92, som*1.06], np.float32)*k
        if luz > 1: k = (1-q(-d*.55))[..., None]; c = c*(1-k)+np.minimum(cor*luz+.02, 1)*k
        o = f
        if fio: M = np.zeros(f.shape, np.uint8); cv2.polylines(M, [((P-(x0, y0))*16).round().astype(np.int32)], True, 255, g, cv2.LINE_AA, 4); l = M.astype(np.float32)/255; c = c*(1-l[..., None])+TRACO*l[..., None]; o = np.maximum(f, l)
        A = s.a[y0:y1, x0:x1]; C = s.c[y0:y1, x0:x1]; C[...] = C*(1-o[..., None])+c*o[..., None]; A[...] = A*(1-o)+o
    def risco(s, P, g=3., cor=TRACO):
        P = s.T(np.asarray(P, float)); M = np.zeros((s.H, s.W), np.uint8); cv2.polylines(M, [(P*16).round().astype(np.int32)], False, 255, max(1, int(round(g*s.e))), cv2.LINE_AA, 4); m = M.astype(np.float32)/255*(s.a > .3); s.c = s.c*(1-m[..., None])+np.asarray(cor)*m[..., None]
    def pronto(s): return np.concatenate([s.c, s.a[..., None]], 2)
def _T(c, esc, vira=False, gira=0.): k = -1. if vira else 1.; cg, sg = np.cos(gira), np.sin(gira); return lambda P: np.stack([c[0]+k*esc*(P[:, 0]*cg-P[:, 1]*sg), c[1]+esc*(P[:, 0]*sg+P[:, 1]*cg)], 1)
el = lambda x, y, a, b, n=22, g=0.: (lambda t: np.stack([x+np.cos(t)*a*np.cos(g)-np.sin(t)*b*np.sin(g), y+np.cos(t)*a*np.sin(g)+np.sin(t)*b*np.cos(g)], 1))(np.linspace(0, 6.283, n, endpoint=False))
def tufos(P, amp, passo=2):
    """borda de pelo: pontas viradas para trás"""
    P = np.asarray(P, float); c = P.mean(0); L = []
    for i in range(len(P)):
        a, b = P[i], P[(i+1) % len(P)]; m = a*.35+b*.65; v = m-c; v /= np.hypot(*v)+1e-6; L += [a, m+v*amp*(1. if i % passo == 0 else .6)]
    return np.array(L)
def lobo(W, H, c, esc, f, vira=False, gira=0., salto=0., uivo=0.):
    """galope de 10 quadros: estica no ar, recolhe embaixo, a coluna dobra junto. c = ponto no chão embaixo do peito"""
    t = Tinta(W, H, _T(c, esc, vira, gira), esc); w = f*2*np.pi/10; PELO, CLARO, ESC_ = hx('#7c8aa6'), hx('#dfe6f0'), hx('#46506c'); s_ = 1-salto; dob = np.sin(w)*s_; alt = -138+9*np.sin(w+.6)*s_; qd, pt = np.array([-92+10*dob, alt+3-9*dob]), np.array([70-8*dob, alt+2+7*dob])
    def perna(raiz, fase, tras, longe):
        a = w+fase; x = np.cos(a)*74*s_+(-62 if tras else 78)*salto; y = -max(0, np.sin(a))*50*s_-44*salto; pe = np.array([raiz[0]+x+(4 if tras else 6), y]); l1, l2 = 60, 62; r = raiz+(0, 12); j, p = dobra(r, pe, l1, l2, (1 if tras else -1)); cor = PELO*(.52 if longe else 1.); q = np.array([p[0]-7*(1 if tras else -.3), p[1]-20]); t.parte(membro([r, j, q, p], [50 if tras else 40, 29, 17, 16]), cor); t.parte(suave([p+(-9, -7), p+(6, -11), p+(21, -3), p+(20, 4), p+(-8, 4)], 5), (CLARO if not longe else CLARO*.5), traco=4)
    perna(qd, 2.3+.55, True, True); perna(pt, .35, False, True)
    ra = np.sin(w-1.)*16*s_; t.parte(suave([qd+(4, -20), qd+(-44, -34-ra*.4), qd+(-96, -30-ra), qd+(-142, -4-ra*1.3), qd+(-112, 14-ra), qd+(-66, 12-ra*.5), qd+(0, 8)], 7), PELO); t.parte(suave([qd+(-104, -14-ra), qd+(-142, -4-ra*1.3), qd+(-112, 13-ra), qd+(-98, 4-ra)], 6), CLARO, traco=3)
    B = suave([qd+(-34, -8), qd+(-14, -36), (qd+pt)/2+(-6, -36+8*dob), pt+(0, -42), pt+(38, -22), pt+(36, 18), pt+(6, 38), (qd+pt)/2+(0, 16+7*dob), qd+(4, 24), qd+(-28, 20)], 7); t.parte(B, PELO); t.parte(suave([pt+(34, 6), pt+(24, 28), pt+(4, 35), (qd+pt)/2+(4, 14+7*dob), (qd+pt)/2+(10, 4+7*dob), pt+(8, 14)], 6), CLARO, traco=0, fio=False)
    perna(qd, 2.3, True, False); perna(pt, 0., False, False)
    cab = pt+np.array([78-26*uivo, -52-5*np.sin(w+1)*s_-34*uivo]); g = -.05+.10*dob-.95*uivo; R_ = np.array([[np.cos(g), -np.sin(g)], [np.sin(g), np.cos(g)]]); K = lambda P: np.asarray(P, float)@R_.T+cab
    t.parte(tufos(suave([pt+(-30, -34), pt+(2, -58), cab+(-24, -28), cab+(2, 6), cab+(-8, 34), pt+(44, 14), pt+(26, 36), pt+(-8, 10)], 3), 9), PELO*.92); t.parte(suave([cab+(-12, 26), cab+(-2, 34), pt+(46, 14), pt+(34, 30), pt+(16, 12)], 5), CLARO, traco=0, fio=False)
    t.parte(suave(K([(-22, -20), (-30, -62), (-4, -34)]), 5), PELO*.6)
    boca = 10+20*uivo+4*np.sin(w); t.parte(suave(K([(4, 12), (34, 14+boca*.5), (58, 10+boca), (54, 18+boca), (20, 27+boca*.4), (-6, 24)]), 6), CLARO*.86); t.parte(suave(K([(10, 10), (40, 8), (54, 9+boca*.6), (30, 14+boca*.4)]), 6), hx('#8a1c34'), 1, 1, traco=2)
    t.parte(suave(K([(-34, -4), (-22, -28), (4, -34), (26, -20), (62, -10), (72, 0), (64, 11), (30, 14), (2, 20), (-24, 20)]), 7), PELO); t.parte(suave(K([(8, 6), (32, -4), (62, -2), (64, 10), (30, 13), (0, 18), (-14, 12)]), 6), CLARO, .8, 1, traco=0, fio=False); [t.parte(K([(x, 10), (x+4, 20), (x+8, 10)]), hx('#ffffff'), 1, 1, traco=2) for x in (36, 50)]
    t.parte(suave(K([(-26, -20), (-20, -66), (4, -28)]), 5), PELO); t.parte(suave(K([(-18, -26), (-17, -52), (-4, -30)]), 5), hx('#c88a94'), 1, 1, traco=2); t.parte(el(*K([(68, -5)])[0], 9, 7), hx('#1a1420'), 1, 3); t.parte(suave(K([(8, -13), (18, -17), (26, -11), (16, -7)]), 5), hx('#ffd84a'), 1, 1, traco=3); t.parte(el(*K([(18, -12)])[0], 3, 4), TRACO, 1, 1, traco=1); t.risco(K([(2, -21), (16, -21), (30, -14)]), 5); return t.pronto()
def aguia(W, H, c, esc, f, vira=False, gira=0., mergulho=0.):
    """bate asa em 14 quadros: desce rápido, sobe dobrada; as penas da ponta chegam atrasadas. c = peito"""
    t = Tinta(W, H, _T(c, esc, vira, gira), esc); w = f*2*np.pi/14; MA, BR, OU = hx('#6e4428'), hx('#f6f1e6'), hx('#ffb52a')
    def asa(o, longe):
        k = .55 if longe else 1.; a = -.25+.95*np.sin(w); b = a+.62*np.sin(w-.9)-.10; a, b = a*(1-mergulho)+.5*mergulho, b*(1-mergulho)+1.15*mergulho; fre = -1.35 if not longe else -1.75; pr = lambda an, L, ab: np.array([-ab*L*.55, -np.sin(-an+.0)*L*-1.]) ; co = o+np.array([-18 if not longe else 6, 0])+np.array([np.cos(a)*-26, np.sin(a)*92-8]); mao = co+np.array([-30, np.sin(b)*96-4]); N = 9
        for i in range(N): u = i/(N-1); q = b*(1-u)+a*u; base = mao*(1-u)+(o+(-24, 4))*u; L = 118-46*u; an = q*.92*(1-u*.55); d = np.array([-.52-.42*u, np.sin(an)*(1-.45*u)+.10]); d /= np.hypot(*d); n = np.array([-d[1], d[0]]); W_ = 15+4*u; t.parte(suave([base-n*W_*.6, base+d*L*.55-n*W_, base+d*L, base+d*L*.6+n*W_, base+n*W_*.6], 5), MA*(.62+.10*(i % 2))*k, traco=3.4)
        t.parte(suave([o+(16, -10), o*.4+co*.6+(12, -14*np.sign(-a+.01)), co+(8, -4), mao+(4, 0), mao+(-24, 6), co+(-34, 10), o+(-44, 16)], 7), MA*1.25*k)
        for u in (.25, .5, .75): p = o*(1-u)+mao*u; t.risco([p+(4, 2), p+(-10, 9), p+(-24, 6)], 2.6)
    asa(np.array([14., -16.]), True); [t.parte(suave([(-62, -4), (-128, y-9), (-136, y), (-126, y+9), (-60, 8)], 5), BR*(.80+.08*(i % 2)), traco=3.4) for i, y in enumerate((-14, 18, 2))]
    t.parte(suave([(-74, 2), (-38, -24), (14, -30), (54, -26), (62, 0), (38, 24), (-8, 27), (-50, 16)], 8), MA); [t.risco([(x, y), (x-6, y+8), (x-14, y+7)], 2.4) for x, y in ((24, 6), (6, 12), (-14, 8), (10, -4), (-32, 6))]
    for x in (-12, 6): t.parte(membro([(x, 20), (x-14, 34), (x-26, 36)], [15, 9, 7]), OU, traco=3.4); [t.parte(suave([(x-24, 33), (x-38, 32+d), (x-44, 38+d), (x-26, 40)], 4), OU, traco=3) for d in (-4, 5)]
    t.parte(tufos(suave([(38, -30), (64, -46), (92, -42), (100, -24), (88, -8), (62, 4), (44, 2)], 3), 5), BR); t.parte(suave([(94, -36), (114, -36), (128, -24), (126, -10), (118, -18), (96, -18)], 7), OU); t.risco([(98, -23), (112, -24), (120, -20)], 2.6); t.parte(el(84, -31, 6, 6), hx('#ffd84a'), 1, 1, traco=2.6); t.parte(el(86, -31, 3, 3), TRACO, 1, 1, traco=1); t.risco([(70, -42), (84, -40), (96, -34)], 5.5); asa(np.array([8., -8.]), False); return t.pronto()
def leao(W, H, c, esc, f, vira=False, ruge=0.):
    """corpo de lado, cabeça para a câmera; a juba atrasa e treme no rugido. c = chão embaixo do peito"""
    t = Tinta(W, H, _T(c, esc, vira), esc); r = np.sin(f*.12); OC, CL, JU = hx('#e0a048'), hx('#f8dca4'), hx('#8c4420')
    ab = 12*ruge; q, p = np.array([-128., -118+r]), np.array([10., -134-1.5*r-5*ruge]); ra = np.sin(f*.17)
    t.parte(membro([q+(-26, -14), q+(-74, -4+8*ra), q+(-96, -46+14*ra), q+(-70+8*ra, -92+6*ra)], [17, 13, 11, 9]), OC); t.parte(suave([(q+(-70+8*ra, -92+6*ra))+np.array(v) for v in ((-14, 4), (-16, -20), (4, -38), (18, -16), (12, 6))], 6), JU)
    def pata(x, y0, tras, longe): k = .56 if longe else 1.; r0 = np.array([x, y0]); t.parte(membro([r0, r0+((-16, 52) if tras else (4, 54)), (x+(-10 if tras else 2), -26), (x+(-2 if tras else 4), -8)], [62 if tras else 48, 38, 28, 28]), OC*k); t.parte(suave([(x-16, -12), (x+4, -20), (x+28, -12), (x+30, 3), (x-14, 3)], 6), CL*k); [t.risco([(x+z, -5), (x+z+1, 2)], 2.6) for z in (10, 19)]
    pata(-96, -92, True, True); pata(46, -92, False, True); t.parte(suave([q+(-36, 0), q+(-22, -36), (-60, -156+r), p+(-14, -44), p+(46, -30), p+(44, 30), p+(0, 46), (-60, -84+r), q+(-10, 34), q+(-36, 24)], 8), OC); t.parte(suave([p+(38, 26), p+(0, 45), (-60, -85+r), (-54, -97+r), p+(0, 24)], 6), CL, .9, 1, traco=0, fio=False); pata(-134, -92, True, False); pata(10, -96, False, False)
    h = p+np.array([44+4*ruge, -58-ab]); tr = lambda i: np.sin(f*(2.4 if ruge > .2 else .15)+i*1.7)*(1.5+5*ruge)
    def juba(R1, R2, n, cor, fase, dy): z = np.linspace(0, 6.283, n, endpoint=False)+fase; P = []; [P.extend([h+(np.cos(a-.14)*R1, np.sin(a-.14)*R1*1.05+dy), h+(np.cos(a+.05)*(R2+tr(i)+10*ruge), np.sin(a+.05)*(R2+tr(i)+10*ruge)*1.08+dy)]) for i, a in enumerate(z)]; t.parte(P, cor)
    juba(80, 112, 15, JU*.72, .0, 12); juba(66, 94, 14, JU, .2, 8); juba(54, 74, 13, hx('#b8602a'), .1, 4); [t.parte(el(*(h+(s*44, -42)), 17, 17), OC, traco=4) or t.parte(el(*(h+(s*44, -41)), 9, 9), hx('#c07a5c'), 1, 1, traco=0, fio=False) for s in (-1, 1)]
    bo = 44*ruge; t.parte(suave([h+v for v in np.array([(-30, 26), (30, 26), (26, 48+bo), (0, 58+bo), (-26, 48+bo)], float)], 7), CL*.9)
    if ruge > .08: t.parte(suave([h+v for v in np.array([(-24, 28), (24, 28), (20, 40+bo*.9), (0, 48+bo*.9), (-20, 40+bo*.9)], float)], 7), hx('#5c0f22'), 1, 1, traco=3); t.parte(suave([h+v for v in np.array([(-13, 38+bo*.55), (0, 32+bo*.5), (13, 38+bo*.55), (10, 45+bo*.82), (-10, 45+bo*.82)], float)], 6), hx('#e06a78'), .8, 1, traco=2)
    t.parte(suave([h+v for v in np.array([(-46, -18), (-30, -48), (0, -54), (30, -48), (46, -18), (44, 10), (24, 30), (0, 34), (-24, 30), (-44, 10)], float)], 8), OC); t.parte(suave([h+v for v in np.array([(-14, -20), (0, -26), (14, -20), (30, 14), (22, 34), (0, 30), (-22, 34), (-30, 14)], float)], 7), CL, .85, 1, traco=0, fio=False)
    if ruge > .08: [t.parte([h+(s*18-5, 28), h+(s*18+5, 28), h+(s*17, 47)], hx('#ffffff'), 1, 1, traco=2.4) or t.parte([h+(s*14-4, 40+bo*.9), h+(s*14+4, 40+bo*.9), h+(s*13, 28+bo*.9)], hx('#ffffff'), 1, 1, traco=2.4) for s in (-1, 1)]
    t.parte(suave([h+v for v in np.array([(-12, 4), (0, 0), (12, 4), (6, 14), (0, 18), (-6, 14)], float)], 6), hx('#3a1a20'), 1, 2.5); t.risco([h+(0, 17), h+(0, 25), h+(-14, 31)], 3); t.risco([h+(0, 25), h+(14, 31)], 3)
    for s in (-1, 1): o = h+(s*21, -14); t.parte(suave([o+(-s*10, 3), o+(0, -8+3*ruge), o+(s*12, -5), o+(s*6, 5)], 5), hx('#ffe27a'), 1, 1, traco=3); t.parte(el(*(o+(0, -1)), 4, 5), TRACO, 1, 1, traco=1); t.risco([o+(-s*14, -4+4*ruge), o+(0, -14+4*ruge), o+(s*16, -13)], 6); [t.risco([h+(s*20, 20+4*k), h+(s*(50+3*k), 14+10*k)], 1.8, hx('#fff4dc')) for k in range(2)]
    return t.pronto()
if __name__ == '__main__':
    from PIL import Image; import sys; W, H = 560, 420; L = [lobo(W, H, (270, 370), 1.25, 0), lobo(W, H, (270, 370), 1.25, 3), lobo(W, H, (270, 370), 1.25, 6), lobo(W, H, (270, 380), 1.2, 0, salto=1.), aguia(W, H, (290, 210), 1.45, 3.5), aguia(W, H, (290, 210), 1.45, 7), aguia(W, H, (290, 210), 1.45, 10.5), aguia(W, H, (290, 200), 1.45, 0, mergulho=1., gira=.5), leao(W, H, (300, 400), 1.35, 0), leao(W, H, (300, 400), 1.35, 9, ruge=.5), leao(W, H, (300, 400), 1.35, 20, ruge=1.), leao(W, H, (260, 400), 1.35, 20, vira=True, ruge=0.)]; b = hx('#a8c890'); I = [i[..., :3]+b*(1-i[..., 3:]) for i in L]; Image.fromarray((np.vstack([np.hstack(I[k:k+4]) for k in (0, 4, 8)]).clip(0, 1)**(1/2.2)*255).astype('uint8')).save(sys.argv[1])
