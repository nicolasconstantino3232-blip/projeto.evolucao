"""AS DUAS EXPLICAÇÕES DO FOGO, em desenho 2D: python3 oleo2d.py oleo|tampa <saida.jpg> f1,f2…
oleo  = a água afunda no óleo quente, vira vapor (1.700 vezes maior) e joga o óleo em chamas para todo lado
tampa = a tampa fecha a panela, o ar não entra, a chama come o que sobrou e morre"""
import sys, math, numpy as np, cv2
from sabao2d import *; from sabao2d import _brilho
FG = ('#c8321a', '#ff6a1c', '#ffa62a', '#ffe27a', '#fff8d8')
def parede_fogo(T, f, u, claro=1.):
    """fogo desenhado que sobe de baixo e cobre a tela: u 0 = nada, 1 = tudo. tela cheia de línguas em cinco cores"""
    if u <= .01: return
    x = np.linspace(-90, W+90, 420); g = np.random.default_rng(31)
    for i, c in enumerate(FG):
        a = u*(1.46-.25*i)-.04*i; h = H*a
        if a <= 0: continue
        t = np.zeros_like(x)
        for j in range(9): px = (j+.5)/9*(W+300)-150+g.uniform(-70, 70)+46*math.sin(f*.17+j*2.1+i); w = g.uniform(70, 150); al = g.uniform(170, 430)*(1+.28*math.sin(f*(.31+.05*(j % 4))+j*1.7+i*.8)); d = x-px-26*math.sin(f*.24+j); t = np.maximum(t, al*np.maximum(0, 1-np.abs(d)/(w*1.5))**1.7)
        y = H-h-t*min(1, u*1.8)*(1-.12*i)-22*np.sin(x*.006+f*.12+i); T.poli(np.concatenate([np.stack([x, y], 1), [(W+90, H+400), (-90, H+400)]]), c)
    u > .6 and T.claro(W/2, H*.55, H*.55, '#fff2c0', .5*claro*(u-.6)/.4)
def lingua(x, y, r, f, i=0, alto=1., n=90, sopro=0., fundo_=.34):
    """contorno de uma chama viva com quatro pontas que dançam; y = a base"""
    u = np.linspace(-1, 1, n); s = .10*np.sin(f*.21+i); d = [np.exp(-((u-p-s*(1+.5*j))/w)**2)*(h+.16*math.sin(f*(.33+.06*j)+j*2+i)) for j, (p, w, h) in enumerate(((-.62, .17, .62), (-.18, .19, 1.10), (.26, .18, .80), (.66, .16, .50)))]; t = np.maximum(0, 1-u*u)**.55*(.62+sum(d))*alto; w = r*(1+.10*np.sin(t*5-f*.4)); top = np.stack([x+u*w+sopro*t*r*.5, y-t*r*1.25], 1); a = np.linspace(0, PI, 40); return np.concatenate([top, np.stack([x+np.cos(a)*r, y+np.sin(a)*r*fundo_], 1)])
def chama_viva(T, C, x, y, r, f, alto=1., frio=0., rosto=True, i=0, fundo_=.34, **k):
    """a personagem fogo; frio 0..1 = perdendo a cor"""
    m = lambda c: '#'+''.join('%02x' % int(max(0, min(255, v*255))) for v in hx(c)*(1-frio*.75)+hx('#8f7fb0')*frio*.75); L = lingua(x, y, r, f, i, alto, fundo_=fundo_); c = np.array([x, y]); n = L-c-[0, -r*.4]; T.poli(C.P(L+n/np.hypot(*n.T)[:, None]*13), TI); T.poli(C.P(L), m('#e8431c'))
    for j, (q, cor) in enumerate(((.84, '#ff7a1c'), (.66, '#ffae2e'), (.46, '#ffe07a'))): T.poli(C.P(lingua(x, y+r*fundo_*.18*(j+1), r*q, f+j*3, i+j*.4, alto*.98, fundo_=fundo_)), m(cor))
    rosto and olhos(T, C, x, y-r*.36*alto-r*.02, r*.74, esc=m('#ff9a2c'), **k)
def oxigenio(T, C, x, y, r, f, i=0, a=1., **k): forma(T, C, circ(x, y, r, 40, .02, f*.2+i, 3), '#dff4ff', '#96c8ee', r*.10); T.poli(C.P(circ(x-r*.42, y-r*.48, r*.15, 16, ex=1.4)), '#ffffff'); olhos(T, C, x, y+r*.02, r, esc='#b4dcf6', **k)
def nuvem_(T, C, x, y, r, f, bolas=11, cor='#ffffff', sombra='#b9c8ee', semente=0):
    g = np.random.default_rng(semente); B = [(math.cos(a)*r*.62*q, math.sin(a)*r*.52*q, r*g.uniform(.34, .50)*(1+.05*math.sin(f*.25+j*1.7))) for j, (a, q) in enumerate([(j*2*PI/bolas+g.uniform(-.1, .1), g.uniform(.9, 1.1)) for j in range(bolas)])]+[(0, 0, r*.72)]
    for dx, dy, q in B: T.poli(C.P(circ(x+dx, y+dy, q+r*.035+5, 40)), TI)
    for dx, dy, q in B: T.poli(C.P(circ(x+dx, y+dy, q, 40)), sombra)
    for dx, dy, q in B: T.poli(C.P(circ(x+dx-q*.10, y+dy-q*.13, q*.88, 40)), cor)
def gota_acesa(T, C, x, y, r, vx, vy, f, i=0):
    """pingo de óleo com cauda de fogo para trás do movimento"""
    a = math.atan2(vy, vx); c, s = math.cos(a), math.sin(a)
    for k, cor, comp in ((1.75, TI, 4.9), (1.6, FG[0], 4.7), (1.32, FG[1], 3.9), (1.0, FG[2], 2.9)):
        u = np.linspace(0, 1, 22); w = r*k*(1-u)**.75*(1+.16*np.sin(u*11-f*.8+i)*np.minimum(1, u*4)); p = np.stack([-u*comp*r, w], 1); q = np.stack([-u*comp*r, -w], 1); h = np.linspace(-PI/2, PI/2, 14); L = np.concatenate([p[::-1], np.stack([np.cos(h[::-1])*r*k, np.sin(h[::-1])*r*k], 1), q]); T.poli(C.P(L@np.array([[c, s], [-s, c]])+[x, y]), cor)
    T.poli(C.P(circ(x, y, r*.80, 26)), '#ffd45a'); T.poli(C.P(circ(x-r*.25, y-r*.28, r*.26, 14)), '#fffbe0')
# ---------------------------------------------------------------- 1. a água no óleo quente
FUNDO = 760
def cena_oleo(f, n=151, M=(13, 32, 39, 79, 89, 109, 127)):
    """M: afunda, vira, VAPOR, 'e joga', óleo, FOGO, 'todo lado'"""
    m1, m2, m3, m4, m5, m6, m7 = M; T = Tela(); inc = ease(f, m3, m3+16); tr = 9*math.exp(-max(0, f-m3)/5)*(f >= m3)+12*math.exp(-max(0, f-m4)/7)*(f >= m4)
    cy = mix(mix(-430, 40, ease(f, 0, m1+3)), 470, ease(f, m1+2, m2))-600*ease(f, m3+2, m4+4); C = Cam(mix(-60, 30, ease(f, 0, m4))+tr*math.sin(f*2.3), cy+tr*math.cos(f*2.7), mix(mix(1.0, 1.22, ease(f, m1, m2+4)), .66, ease(f, m3, m4+6))+.0007*f, mix(-.07, .05, ease(f, 0, m4)))
    gx = (XX-X0)/C.z+C.x; gy = (YY-Y0)/C.z+C.y; v = np.clip((gy+1700)/1700, 0, 1)[..., None]; im = hx('#2a1550')*(1-v)+hx('#a8381e')*v; q = np.sin(gx*.004+f*.05+np.sin(gy*.004-f*.09)*1.5)*np.sin(gy*.005+f*.12); im = im+(hx('#ff7a2a')-im)*(np.clip(q, 0, 1)*.28*v[..., 0])[..., None]
    A = 640*ease(f, m3, m4)*(1-.0*f); lar = 420+320*ease(f, m3, m4); sup = lambda x: 18*np.sin(x*.008+f*.16)+9*np.sin(x*.019-f*.23)-A*np.exp(-(x/lar)**2)*(1+.03*math.sin(f*1.7))+(70*np.exp(-((x)/95)**2)*math.exp(-(f-9)/7)*math.cos((f-9)*.6) if f >= 9 else 0)
    s = sup(gx); d = gy-s; p = np.clip(d/900, 0, 1)[..., None]; ol = hx('#f7b42a')*(1-p)+hx('#a84a12')*p; lz = np.sin(gx*.010+np.sin(gy*.006+f*.06)*1.7)*np.sin(gy*.011-f*.05); ol = ol+(hx('#ffe08a')-ol)*(np.clip(lz-.72, 0, .28)/.28*.35*(1-p[..., 0]))[..., None]; k = np.clip(d*C.z/4+.5, 0, 1)[..., None]; im = im*(1-k)+ol*k; im = cv2.resize(im.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); im = np.array(im)
    x = np.linspace(-1900, 1900, 220); g = np.random.default_rng(5)
    for i in range(17): xx = -1700+i*212+g.uniform(-50, 50); yy = float(sup(np.array(xx)))+10; rr, al = g.uniform(150, 215), g.uniform(1.0, 1.7)*(1+.5*inc); C.p(xx, yy)[1] < H+300 and chama_viva(T, C, xx, yy, rr, f, al, 0., False, i*2.3, .06)
    top = np.stack([x, sup(x)], 1); T.poli(C.P(np.concatenate([top-[0, 10], (top+[0, 6])[::-1]])), TI); T.poli(C.P(np.concatenate([top+[0, 6], (top+[0, 26])[::-1]])), '#fff0a8'); T.poli(C.P(np.concatenate([top+[0, 40], (top+[0, 52])[::-1]])), '#ffd870', .7)
    b = lambda x: FUNDO+12*np.sin(x*.006); chao = np.stack([x, b(x)], 1); T.poli(C.P(np.concatenate([chao-[0, 12], [(2000, 3200), (-2000, 3200)]])), TI); T.poli(C.P(np.concatenate([chao, [(2000, 3200), (-2000, 3200)]])), '#6a4a86'); T.poli(C.P(np.concatenate([chao+[0, 70], [(2000, 3200), (-2000, 3200)]])), '#4c3268'); T.poli(C.P(np.concatenate([chao, (chao+[0, 18])[::-1]])), '#ff8a3a')
    for i in range(9): xx = -1500+i*350; T.poli(C.P([(xx, FUNDO+20), (xx+16, FUNDO+20), (xx+40, FUNDO+800), (xx+18, FUNDO+800)]), '#2f1c4a')
    for i in range(30): # bolhas pequenas do óleo que ferve
        xx, r = g.uniform(-1300, 1300), g.uniform(8, 26); fase = (g.uniform(0, 1)+f*g.uniform(.008, .018)) % 1; yy = mix(FUNDO-10, float(sup(np.array(xx)))+30, fase); P = C.P(circ(xx+14*math.sin(f*.1+i), yy, r, 20)); T.poli(P, '#ffe9a0', .55); T.poli(C.P(circ(xx-r*.25+14*math.sin(f*.1+i), yy-r*.3, r*.28, 10)), '#ffffff', .8)
    # a gota: cai convencida, fura a superfície, afunda e encosta no fundo quente
    r = 150; fall = lim(f/9); y = mix(-1000, 40, fall**1.6) if f < 9 else mix(40, FUNDO-r*.86, ease(f, 8, m2-2)**.85); xg = 26*math.sin(f*.17)*(f < m2)
    if f < m3:
        qu = ease(f, m2-3, m3); am = .55*math.exp(-abs(f-10)/3)+.45*ease(f, m2-3, m2+1)-.75*ease(f, m2+2, m3)
        for i in range(12): t = f-10-i*1.6; t > 0 and f < m3 and T.poli(C.P(circ(xg+(-1)**i*(30+7*i), mix(40, FUNDO-r*.8, ease(f-2-i*1.4, 8, m2-2))-r-5*t, 9+(i*7) % 16, 18)), '#d8f0ff', .85)
        agua(T, C, xg+qu*7*math.sin(f*3.1), y, r*(1+.10*qu*abs(math.sin(f*1.6))), f, 0, am, PI/2, sono=.42 if f < 9 else .12, px=0, py=-.1 if f < 9 else .6 if f < m2-3 else 0, boca='riso' if f < 9 else 'o' if f < m2-2 else 'aberta', pisca=0. if f in (4, 5) else 1.)
        if f > m2-3: # encostou: risquinhos de chiado
            for i in range(8): a = PI*(1.08+.84*i/7); w = 1+.25*math.sin(f*2+i); T.risco(C.p(xg+math.cos(a)*r*1.25, y+math.sin(a)*r*1.1), C.p(xg+math.cos(a)*r*(1.45+.2*w), y+math.sin(a)*r*(1.3+.2*w)), 14, '#ffffff', qu)
        if 9 <= f < 20: impacto_(T, C, 0, 30, f-9, 230, '#ffe9a0')
    else:
        t = f-m3; R = mix(150, 560, 1-math.exp(-t/9))*(1+.10*math.exp(-t/4)*math.cos(t*1.2))+2.0*t; yv = FUNDO-R*.62-330*ease(f, m3+6, m4+8)
        if f < m4+10: a = ease(f, m4-2, m4+10); nuvem_(T, C, 0, yv, R*(1+.5*a), f, 13, semente=2); olhos(T, C, 0, yv+R*.02, R*.50, esc='#dfe6fa', sono=.1 if f < m3+12 else -.02, py=0 if f < m3+14 else -.6, boca='o' if f < m3+10 else 'aberta')
        for i in range(9): # a nuvem se parte em pedaços que voam
            q = f-m4-9; a = -PI/2+(i-4)*.42; 0 <= q < 26 and nuvem_(T, C, math.cos(a)*(R*.5+30*q), yv+math.sin(a)*(R*.5+26*q)+.5*q*q, 190*(1-q/26)**.7, f, 7, semente=20+i)
        for i in range(14): # cacos da explosão: riscos em leque
            a = 2*PI*i/14+.1; e = t/12; 0 <= e < 1 and T.risco(C.p(math.cos(a)*(R+60+260*e), yv+math.sin(a)*(R+60+260*e)), C.p(math.cos(a)*(R+130+430*e), yv+math.sin(a)*(R+130+430*e)), 26*(1-e), '#ffffff', 1-e*.5)
    if f >= m4: # o óleo voa em chamas, alguns pingos vêm na direção da lente
        h = np.random.default_rng(8)
        for i in range(58):
            t = f-m4-h.uniform(0, 26)*(1+.9*(i > 30)); a = -PI/2+h.uniform(-1.25, 1.25); vv = h.uniform(26, 58); r0 = h.uniform(26, 62); ox = h.uniform(-300, 300)
            if t <= 0: continue
            vx, vy = math.cos(a)*vv, math.sin(a)*vv; X_, Y_ = ox+vx*t, -560+vy*t+.62*t*t; gota_acesa(T, C, X_, Y_, r0*(1+t*(.035 if i % 4 else .11)), vx, vy+1.24*t, f, i)
    u = lim((f-n+22)/20); parede_fogo(T, f, u**1.3*1.25)
    im = T.junta(im)
    def tx(Q, a=1.): rotulo(Q, 720, 330, 'ÁGUA', '#8ad4ff', min(1.15, mola(f-5))*a if 5 <= f < m2 else 0, 112); rotulo(Q, 720, 330, 'VAPOR', '#ffffff', min(1.15, mola(f-m3))*a if m3 <= f < m4+14 else 0, 130); rotulo(Q, 720, 520, '1.700 VEZES MAIOR', '#ffd24a', min(1.12, mola(f-m3-14))*a if m3+14 <= f < m4+14 else 0, 84)
    return im, tx
# ---------------------------------------------------------------- 2. a tampa
def cena_tampa(f, n=159, M=(9, 21, 43, 54, 90, 99, 120)):
    """M: fogo, gordura, apaga, TAMPANDO, sem, AR, chama"""
    _, _, m3, m4, m5, m6, m7 = M; T = Tela(); bat = 13*math.exp(-max(0, f-m4)/5)*(f >= m4); C = Cam(mix(-120, 60, ease(f, 0, n))+bat*math.sin(f*2.1), mix(-210, -80, ease(f, m3, m4+6))-60*ease(f, m5, n)+bat*math.cos(f*2.6), mix(1.02, 1.10, ease(f, 0, m3))+.20*ease(f, m5-8, m7), mix(-.06, .06, ease(f, 0, n)))
    vida = 1-.86*ease(f, m5-6, m7-2); gx = (XX-X0)/C.z+C.x*.5; gy = (YY-Y0)/C.z+C.y*.5; v = np.clip((gy+1200)/2200, 0, 1)[..., None]; im = hx('#3a2a78')*(1-v)+hx('#1c1440')*v; lz = np.clip(1-np.hypot(gx, gy+200)/1150, 0, 1)[..., None]**1.5; im = im+(hx('#ff7a34')-im)*lz*.62*vida
    fi = np.floor((gy+3000)/230); jy = ((gy+3000) % 230); jx = ((gx+3000+(fi % 2)*210) % 420); m_ = ((jy < 9) | (jx < 9))[..., None]*.42; im = im+(hx('#140c30')-im)*m_; t_ = (np.sin(fi*7.1+np.floor((gx+3000+(fi % 2)*210)/420)*3.7)*.05)[..., None]; im = cv2.resize(np.clip(im+t_*(1-m_), 0, 1).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    # mesa de pedra
    x = np.linspace(-2000, 2000, 40); T.poli(C.P([(-2000, 640), (2000, 640), (2000, 3200), (-2000, 3200)]), TI); T.poli(C.P([(-2000, 654), (2000, 654), (2000, 3200), (-2000, 3200)]), '#6f5a9a'); T.poli(C.P([(-2000, 740), (2000, 740), (2000, 3200), (-2000, 3200)]), '#4a3a74'); [T.poli(C.P(circ(-1300+i*330, 900+(i*137) % 420, 60, 20, ey=.18)), '#3c2e62') for i in range(9)]
    # panela em corte: parede de trás, óleo, chama, frente
    Lp = 520; cabo = [(Lp+20, 330), (Lp+640, 268), (Lp+660, 330), (Lp+640, 384), (Lp+20, 400)]; T.poli(C.P(np.array(cabo)+np.array([(0, -14), (10, -14), (16, 0), (10, 14), (0, 14)])), TI); T.poli(C.P(cabo), '#5d6488'); T.poli(C.P([(Lp+30, 340), (Lp+620, 284), (Lp+620, 312), (Lp+30, 366)]), '#8f98c4')
    T.poli(C.P(circ(0, 250, Lp+14, 70, ey=.20)), TI); T.poli(C.P(circ(0, 250, Lp, 70, ey=.20)), '#2e3258'); T.poli(C.P(circ(0, 300, Lp-26, 70, ey=.17)), '#f7b42a'); T.poli(C.P(circ(-60, 290, Lp-150, 50, ey=.10)), '#ffe08a')
    aber = ease(f, m3-16, m4)**2.2; ty = mix(-1700, 236, aber)-26*math.exp(-max(0, f-m4)/4)*abs(math.sin((f-m4)*.8))*(f >= m4); fech = f >= m4
    esm = .30*math.exp(-max(0, f-m4)/6)*fech; som = ease(f, m7-4, m7+3); al = mix(1.0, .60, ease(f, m4-3, m4+3))*mix(1, .42, ease(f, m5-4, m7-3))*(1-esm); r = mix(330, 170, ease(f, m5-4, m7-3))*(1+esm*.4)*(1-som); com = [16, 30, 52] # quadros em que ela engole ar
    comeu = sum(math.exp(-(f-q)/5) for q in com if f >= q)
    if r > 12:
        T.claro(*C.p(0, 60), 820*C.z*vida, '#ff8a34', .55*vida); lado = mix(.7*math.sin(f*.09), 0, ease(f, m3-14, m3)); chama_viva(T, C, 0, 300, r*(1+.10*comeu), f, al*(1+.10*comeu), ease(f, m5, m7), i=1, px=lado, py=-.8*ease(f, m3-12, m3)*(f < m4+4), sono=.44 if f < m3-10 else .08 if f < m4+16 else .16, bravo=-.3 if f > m4+10 else .15, boca='riso' if f < m3-10 and comeu < .35 else 'aberta' if f < m3-10 else 'o' if f < m4+12 else 'aberta' if (f//5) % 2 else 'o')
    # ar: bolinhas que entram e viram comida
    g = np.random.default_rng(12)
    for i in range(16):
        lad = -1 if i % 2 else 1; x0, y0 = lad*g.uniform(700, 1250), g.uniform(-900, 100); q = g.uniform(46, 70)
        if i < 3: # as que são comidas antes da tampa
            t0 = com[i]; u = lim((f-(t0-22))/22)**1.5; 0 <= u < 1 and f < t0 and oxigenio(T, C, mix(x0, 0, u), mix(y0, 70, u), q*(1-.55*u**4), f, i, sono=.1, boca='o', px=-lad*.5); continue
        if i < 7: # presas lá dentro: a chama come uma por uma
            t0 = m4+(16, 25, 33, 41)[i-3]; hx__, hy_ = (-330, 300, -250, 330)[i-3], (-10, -60, -190, 60)[i-3]; ch = ease(f, 2+i*4, m3-4); u = lim((f-t0+9)/9)**1.6; xx, yy = mix(mix(x0, hx__, ch), 0, u), mix(mix(y0, hy_+16*math.sin(f*.13+i), ch), 150, u); f < t0 and oxigenio(T, C, xx, yy, q*(1-.6*u**3), f, i, sono=.12, boca='o' if f > m4 else 'traco', px=.4 if xx < 0 else -.4); continue
        ch = ease(f, 6+i*3, 40+i*3); al_ = lad*(400+(i*53) % 170); xx = mix(x0, al_, ch)+18*math.sin(f*.11+i); yy = mix(y0, -470+((i*97) % 300), ch)+14*math.cos(f*.13+i)
        if f >= m4: b = abs(math.sin((f-m4)*.16+i*1.1)); xx -= lad*46*b # quem quer entrar bate no vidro
        oxigenio(T, C, xx, yy, q, f, i, sono=.40 if f < m4 else .2, px=-lad*.5, boca='traco' if f < m4+10 else 'triste')
    if som > 0: # último fio de fumaça
        t = f-m7; [T.poli(C.P(circ(30*math.sin(t*.12+j*.9)*(1+j*.25), 250-j*34-t*2.2*(1 if j else .6), max(4, (20+j*5)*min(1, max(0, t-j*1.2)/6)), 24)), ('#b8a8dc', '#9a8ac4')[j % 2], .85) for j in range(9) if t > j*1.2]
    # frente da panela
    a = np.linspace(0, PI, 50); bo = np.stack([np.cos(a)*Lp, 250+np.sin(a)*Lp*.20], 1); fr = np.concatenate([bo, [(-Lp, 420), (-Lp+70, 640), (Lp-70, 640), (Lp, 420)]]); c = fr.mean(0); T.poli(C.P(np.concatenate([bo+[0, -10], [(-Lp-14, 420), (-Lp+60, 654), (Lp-60, 654), (Lp+14, 420)]])), TI); T.poli(C.P(fr), '#5d6488'); T.poli(C.P(np.concatenate([bo+[0, 22], [(-Lp+10, 420), (-Lp+76, 590), (Lp-180, 590), (Lp-120, 420)]])), '#7e88b6'); T.poli(C.P(np.concatenate([bo, (bo+[0, 20])[::-1]])), '#b8c2ea')
    if f > m3-18: # tampa de vidro, segurada pela luva
        a = np.linspace(PI, 2*PI, 60); do = np.stack([np.cos(a)*(Lp+10), ty+np.sin(a)*470], 1); di = np.stack([np.cos(a)*(Lp-22), ty+np.sin(a)*440], 1); T.poli(C.P(np.concatenate([do*[1.02, 1]+[0, -10], (di+[0, 0])[::-1]])), TI, .95); T.poli(C.P(np.concatenate([do, di[::-1]])), '#bfe6ff', .95); T.poli(C.P(di), '#bfe6ff', .16)
        e = np.linspace(3.6, 4.35, 20); T.poli(C.P(np.concatenate([np.stack([np.cos(e)*(Lp-80), ty+np.sin(e)*385], 1), np.stack([np.cos(e)*(Lp-150), ty+np.sin(e)*335], 1)[::-1]])), '#ffffff', .62)
        ba = np.linspace(0, PI, 40); fa_ = np.stack([np.cos(ba)*(Lp+24), ty+np.sin(ba)*Lp*.20], 1); T.poli(C.P(np.concatenate([fa_+[0, -8], (fa_+[0, 40])[::-1]])), TI); T.poli(C.P(np.concatenate([fa_+[0, 4], (fa_+[0, 28])[::-1]])), '#8a94c4')
        ky = ty-470; T.poli(C.P(circ(0, ky-26, 74, 30, ey=.72)), TI); T.poli(C.P(circ(0, ky-26, 62, 30, ey=.70)), '#8a94c4'); sai = ease(f, m4+10, m4+26); lx, ly = 40+900*sai, ky-60-700*sai # luva amarela
        if sai < 1: T.poli(C.P([(lx-90, ly-60), (lx+120, ly-70), (lx+640, ly-1200), (lx+330, ly-1260)]), TI); T.poli(C.P([(lx-76, ly-66), (lx+106, ly-76), (lx+620, ly-1200), (lx+346, ly-1250)]), '#f6c22e'); T.poli(C.P([(lx+50, ly-70), (lx+106, ly-76), (lx+620, ly-1200), (lx+540, ly-1220)]), '#d8941f'); T.poli(C.P(circ(lx+10, ly-60, 132, 40, ey=.80)), TI); T.poli(C.P(circ(lx+10, ly-60, 118, 40, ey=.79)), '#f6c22e'); [(T.poli(C.P(circ(lx-78+52*j, ly+18, 40, 26, ey=1.45)), TI), T.poli(C.P(circ(lx-78+52*j, ly+18, 28, 26, ey=1.55)), '#f6c22e' if j < 3 else '#d8941f')) for j in range(4)]
    if 0 <= f-m4 < 10: t = f-m4; [T.risco(C.p(s*(Lp+60+26*t), 236-j*40+6*t), C.p(s*(Lp+190+40*t), 236-j*72+8*t), 26*(1-t/10), '#ffffff', 1-t/12) for s in (-1, 1) for j in range(3)]
    im = T.junta(im)
    def tx(Q, a=1.): t = f-m4; 0 <= t < 20 and _pum(Q, t); rotulo(Q, 720, 330, 'FOGO COME AR', '#ffb04a', min(1.15, mola(f-12))*a if 12 <= f < m3-6 else 0, 104); rotulo(Q, 720, 330, 'SEM AR…', '#dff4ff', min(1.15, mola(f-m6))*a if m6 <= f < m7+2 else 0, 120); rotulo(Q, 720, 330, 'SEM FOGO', '#d4f25a', min(1.15, mola(f-m7-2))*a if f >= m7+2 else 0, 124)
    return im, tx
def _pum(Q, t): k = 1-math.exp(-(t+1)/2.); Q.texto(720, 430, 'TUM!', 270*k*(1+.2*math.exp(-t/3)), '#ffffff', min(1, (20-t)/6), cont=9)
CENAS.update(oleo=cena_oleo, tampa=cena_tampa)
if __name__ == '__main__':
    from multiprocessing import Pool
    n, pa, L = sys.argv[1:4]; L = [int(x) for x in L.split(',')]
    def um(f): im, tx = CENAS[n](f); Q = Tela(); tx(Q); im = Q.texto_por_cima(im); o = cv2.resize((im.clip(0, 1)[..., ::-1]*255).astype('uint8'), (360, 640), interpolation=cv2.INTER_AREA); cv2.putText(o, str(f), (6, 22), 0, .7, (0, 255, 255), 2); return o
    with Pool(3) as p: O = p.map(um, L)
    k = 5; O += [O[0]*0]*(-len(O) % k); cv2.imwrite(pa, np.vstack([np.hstack(O[i:i+k]) for i in range(0, len(O), k)]))
