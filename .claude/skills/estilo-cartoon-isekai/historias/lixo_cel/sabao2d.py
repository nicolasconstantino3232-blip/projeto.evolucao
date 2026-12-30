"""POR DENTRO DA GOTA: as duas explicações do episódio, em desenho 2D com câmera própria. python3 sabao2d.py agua|sabao <pasta> f1,f2…
agua  = a água bate na gordura e volta (narrador: 'porque baba de dragão é pura gordura')
sabao = o sabão tem duas pontas: uma agarra a gordura, a outra agarra a água, e a sujeira vai embora junto"""
import sys, os, math, numpy as np, cv2
from tela import Tela, hx, W, H, lim, sua, mix
PI = math.pi; TI = '#2a1636'; X0, Y0 = W/2, H*.44
YY, XX = np.mgrid[0:H//4, 0:W//4].astype(np.float32)*4
def ease(t, a, b): return sua(lim((t-a)/(b-a)))
def mola(t, d=6., w=.9): return 0. if t <= 0 else 1-math.exp(-t/d)*math.cos(t*w)   # chega, passa um pouco e assenta
class Cam:
    def __init__(s, x, y, z=1., r=0.): s.x, s.y, s.z, s.c, s.s = x, y, z, math.cos(r), math.sin(r)
    def p(s, x, y, k=1.): dx, dy = (x-s.x*k)*s.z, (y-s.y*k)*s.z; return X0+dx*s.c-dy*s.s, Y0+dx*s.s+dy*s.c
    def P(s, L, k=1.): L = np.asarray(L, float); d = (L-np.array([s.x, s.y])*k)*s.z; return np.stack([X0+d[:, 0]*s.c-d[:, 1]*s.s, Y0+d[:, 0]*s.s+d[:, 1]*s.c], 1)
def circ(x, y, r, n=60, on=0., fa=0., k=3, ex=1., ey=1.): t = np.linspace(0, 2*PI, n, endpoint=False); q = r*(1+on*np.sin(k*t+fa)+on*.6*np.sin((k+2)*t-fa*1.3)); return np.stack([x+np.cos(t)*q*ex, y+np.sin(t)*q*ey], 1)
def forma(T, C, L, cor, sombra=None, esp=9, desl=(.0, .0), a=1.):
    """forma chapada com contorno; sombra = o mesmo contorno, com a cor clara deslocada para o lado da luz"""
    L = np.asarray(L, float); c = L.mean(0); d = L-c; n = d/np.maximum(np.hypot(*d.T)[:, None], 1e-3); T.poli(C.P(L+n*esp), TI, a); T.poli(C.P(L), sombra or cor, a)
    if sombra: r = np.hypot(*d.T).mean(); T.poli(C.P(c+d*.86+np.array([-r*.09, -r*.10])), cor, a)
def olhos(T, C, x, y, r, px=0., py=0., sono=.45, bravo=0., pisca=1., boca='traco', esc=1.):
    """rosto do elenco: olho meio fechado e boca reta"""
    for l in (-1, 1):
        ex, ey = x+l*r*.34, y-r*.06; q = r*.21; T.poli(C.P(circ(ex, ey, q+r*.035, 30)), TI); T.poli(C.P(circ(ex, ey, q, 30)), '#ffffff'); T.poli(C.P(circ(ex+px*q*.42, ey+py*q*.42, q*.52, 24)), TI)
        s = 1-(1-sono)*pisca; h = ey-q*1.15+2.3*q*s; t = l*bravo*q*.7; e_ = circ(ex, ey, q+r*.035, 40); lin_ = h-t*(e_[:, 0]-ex)/(q*1.25); e_[:, 1] = np.minimum(e_[:, 1], lin_); T.poli(C.P(e_), TI); e_ = circ(ex, ey, q*1.0, 40); e_[:, 1] = np.minimum(e_[:, 1], h-t*(e_[:, 0]-ex)/(q*1.25)); T.poli(C.P(e_), esc if isinstance(esc, str) else '#7fb6ee'); T.poli(C.P([(ex-q*1.25, h+t-r*.03), (ex+q*1.25, h-t-r*.03), (ex+q*1.25, h-t+r*.035), (ex-q*1.25, h+t+r*.035)]), TI)
    by = y+r*.36
    if boca == 'traco': T.poli(C.P([(x-r*.20, by-r*.03), (x+r*.20, by-r*.03), (x+r*.20, by+r*.03), (x-r*.20, by+r*.03)]), TI)
    elif boca == 'o': T.poli(C.P(circ(x, by, r*.12, 24)), TI)
    elif boca == 'aberta': T.poli(C.P(circ(x, by, r*.20, 30, ey=.85)), TI); T.poli(C.P(circ(x, by+r*.07, r*.12, 24, ey=.6)), '#e8606c')
    elif boca == 'riso': t = np.linspace(0, PI, 18); T.poli(C.P(np.stack([x+np.cos(t)*r*.26, by-r*.06+np.sin(t)*r*.18], 1)), TI)
    elif boca == 'triste': t = np.linspace(PI, 2*PI, 18); a_ = np.stack([x+np.cos(t)*r*.2, by+r*.10+np.sin(t)*r*.13], 1); b_ = np.stack([x+np.cos(t)*r*.15, by+r*.11+np.sin(t)*r*.07], 1); T.poli(C.P(np.concatenate([a_, b_[::-1]])), TI)
def agua(T, C, x, y, r, f, i=0, amassa=0., rumo=0., **k):
    """gota d'água: azul, com rosto. amassa = achatada pela batida, na direção rumo"""
    L = circ(0, 0, r, 50, .025, f*.25+i*2, 3); c, s = math.cos(rumo), math.sin(rumo); u = L@np.array([[c, -s], [s, c]]); u[:, 0] *= 1-.42*amassa; u[:, 1] *= 1+.34*amassa; L = u@np.array([[c, s], [-s, c]])+[x, y]
    forma(T, C, L, '#58b8f4', '#2f78cc', r*.085); T.poli(C.P(circ(x-r*.42, y-r*.50, r*.15, 20, ex=1.4)), '#e4f7ff'); olhos(T, C, x, y+r*.05, r, esc='#3f9ae4', **k)
def cauda(T, C, x, y, ang, comp, f, i=0, w=17., onda=1., alvo=None):
    """as duas pernas do sabão, amarelas, que gostam de gordura"""
    d = np.array([math.cos(ang), math.sin(ang)]); n = np.array([-d[1], d[0]])
    for l in (-1, 1):
        u = np.linspace(0, 1, 34); q = l*(14+16*np.sin(u*PI*.8))+onda*np.sin(u*9.5-f*.34+i+l*.5)*24*u**.7; p = np.array([x, y])+u[:, None]*comp*d+q[:, None]*n; t = np.gradient(p, axis=0); t /= np.hypot(*t.T)[:, None]; m = np.stack([-t[:, 1], t[:, 0]], 1); e = (w*(1-.45*u))[:, None]
        for ex, cor in ((8., TI), (0., '#e09a24'), (-5., '#ffd24a')): T.poli(C.P(np.concatenate([p+m*(e+ex), (p-m*(e+ex))[::-1]])), cor); T.poli(C.P(circ(*p[-1], max(2, w*.62+ex), 18)), cor)
def sabao(T, C, x, y, ang, f, i=0, r=74, comp=250, onda=1., rosto=True, **k):
    """uma peça de sabão: cabeça que gosta de água, cauda que gosta de gordura. ang = para onde a cauda aponta"""
    cauda(T, C, x, y, ang, comp, f, i, r*.23, onda); forma(T, C, circ(x, y, r, 50), '#ffc4dc', '#e07aac', r*.11); T.poli(C.P(circ(x-r*.40, y-r*.48, r*.15, 18, ex=1.4)), '#ffffff'); rosto and olhos(T, C, x, y+r*.05, r, esc='#f29cc4', **k)
def gordura(T, C, x, y, r, f, treme=0., solta=0., **k):
    """a baba: bolota verde-limão, pesada, com reflexo de óleo; solta 0 = escorrida na luva, 1 = bola"""
    t = np.linspace(0, 2*PI, 120, endpoint=False); q = r*(1+.035*np.sin(3*t+f*.13)+.028*np.sin(5*t-f*.17)+treme*.05*np.sin(9*t+f*1.6)); L = np.stack([x+np.cos(t)*q*mix(1.16, 1., solta), y+np.sin(t)*q*mix(.86, 1., solta)+(1-solta)*np.maximum(0, np.sin(t))**6*r*.22], 1)
    forma(T, C, L, '#b6d83c', '#6f9a26', 13)
    for a0, a1, k_, w, c in ((3.5, 4.35, .80, .10, '#f2ffc0'), (4.5, 4.75, .80, .09, '#f2ffc0'), (.35, 1.0, .82, .06, '#ff9ed0'), (.40, .95, .74, .045, '#8af0d8')): a = np.linspace(a0, a1, 20); e = np.stack([np.cos(a)*mix(1.12, 1., solta), np.sin(a)*mix(.84, 1., solta)], 1); T.poli(C.P(np.concatenate([e*r*k_, (e*r*(k_-w*np.sin(np.linspace(0, PI, 20)))[:, None])[::-1]])+[x, y]), c, .95)
    olhos(T, C, x, y-r*.02, r*.72, esc='#94bc30', **k)
def fundo(T, C, f, limpo=0.):
    """dentro da gota: água funda com raios de luz e bolhas longe, e a luva da Nina embaixo"""
    gx = (XX-X0)/C.z+C.x*.35; gy = (YY-Y0)/C.z+C.y*.35; v = np.clip((gy+1300)/2500, 0, 1)[..., None]; im = hx('#5fd0e6')*(1-v)+hx('#1c4a94')*v; im = im+(hx('#16265e')-im)*np.clip((v-.62)/.5, 0, 1)*.8
    for i, (a, w, k) in enumerate(((-.34, 150, .24), (-.20, 90, .17), (-.05, 210, .22), (.12, 80, .15), (.27, 160, .20))): c = a*2600+90*math.sin(f*.021+i*2)+(gy+1500)*(-.28); im = im+(hx('#e8fff2')-im)*(k*np.clip(1-np.abs(gx-c)/w, 0, 1)*np.clip(1-(gy+1200)/2300, 0, 1))[..., None]
    q = np.sin(gx*.011+np.sin(gy*.008+f*.05)*1.6+f*.03)*np.sin(gy*.013-f*.04+np.cos(gx*.007)*1.4); im = im+(hx('#bff4ff')-im)*(np.clip(q-.80, 0, .2)/.2*.22*(1-v[..., 0]))[..., None]; im = cv2.resize(im.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC); g = np.random.default_rng(3)
    for i in range(26): x, y, r = g.uniform(-1500, 1500), g.uniform(-1600, 1300), g.uniform(10, 46); y = (y-f*g.uniform(1.5, 4)+1700) % 3000-1700; px, py = C.p(x+18*math.sin(f*.06+i), y, .55); T.poli(circ(px, py, r*C.z*.8, 26), '#a8ecff', .20); T.poli(circ(px-r*.25, py-r*.28, r*.22*C.z, 12), '#ffffff', .45)
    s = lambda x: 640+34*np.sin(x*.0042+.6)+10*np.sin(x*.013)   # a borracha da luva
    x = np.linspace(-2200, 2200, 160); top = np.stack([x, s(x)], 1); L = np.concatenate([top, [(2200, 3200), (-2200, 3200)]]); T.poli(C.P(np.concatenate([top-[0, 14], [(2200, 3200), (-2200, 3200)]])), TI); T.poli(C.P(L), '#f6c22e'); T.poli(C.P(np.concatenate([top+[0, 90], [(2200, 3200), (-2200, 3200)]])), '#d8941f'); T.poli(C.P(np.concatenate([top+[0, 300], [(2200, 3200), (-2200, 3200)]])), '#a8641e')
    for a_, c_ in ((400, TI), (414, '#9a5c3c'), (560, '#7c4430')): T.poli(C.P(np.concatenate([top*[1, .6]+[0, 256+a_], [(2200, 3600), (-2200, 3600)]])), c_)   # a mão dela por dentro da luva
    for i in range(26): a = g.uniform(-1600, 1600); b = s(a)*.6+256+g.uniform(450, 1100); T.poli(C.P(circ(a, b, g.uniform(20, 70), 20, ey=.16)), '#6a3828', .5)
    for i in range(34): a = g.uniform(-1500, 1500); b = s(a)+g.uniform(36, 260); w = g.uniform(16, 50); T.poli(C.P(circ(a, b, w, 22, ey=.34)), '#c07a1c', .55)   # grão da borracha
    T.poli(C.P(np.concatenate([top+[0, 14], (top+[0, 34])[::-1]])), '#ffe58a')
    if limpo > 0: a = x[(x > -520*limpo) & (x < 520*limpo)]; len(a) > 3 and T.poli(C.P(np.concatenate([np.stack([a, s(a)+8], 1), np.stack([a, s(a)+66+18*np.sin(a*.02)], 1)[::-1]])), '#fff8cc', .95*min(1, limpo*2))
    return im
def rotulo(T, x, y, t, cor, k, tam=120, borda='#ffffff'):
    if k <= .02: return
    from tela import larg
    tm = tam*k; w = larg(t, tm)+tm*.8; T.caixa(x-w/2, y-tm*.70, x+w/2, y+tm*.70, 26, '#12142a', .92, cor, 6); T.texto(x, y-tm*.05, t, tm, cor, min(1, k*1.4), cont=3)
def impacto_(T, C, x, y, t, r=120, cor='#e4f7ff'):
    """batida na água: riscos curtos em leque e gotinhas"""
    if not 0 <= t < 9: return
    for i in range(9): a = PI+(.16+.68*i/8)*PI; e = t/9; p = lambda q: C.p(x+math.cos(a)*r*q, y+math.sin(a)*r*q); T.risco(p(.5+.9*e), p(.8+1.25*e**.7), 16*(1-e)*C.z, cor, 1-e*.6)
# ---------------------------------------------------------------- 1. a água não tira
def cena_agua(f, n=82):
    T = Tela(); z = mix(1.34, .98, ease(f, 0, 22))-.0009*f; C = Cam(mix(60, -10, ease(f, 0, 40))+1.0*f, mix(260, 110, ease(f, 0, 26)), z, mix(-.10, .035, ease(f, 0, 70))); im = fundo(T, C, f); gy = 392; bate = {0: 17, 1: 27, 2: 37, 3: 49}; L = [(-1050, -820, -285, 215, -1, 74), (1020, -900, 270, 208, 1, 82), (-420, -1500, -60, 128, -1, 70), (880, -1250, 190, 160, 1, 92)]; tr = sum(math.exp(-(f-b)/5) for b in bate.values() if f >= b)
    gordura(T, C, 0, gy, 330, f, tr, px=.55*math.sin(f*.12) if f < 50 else 0., sono=.52, bravo=.25, pisca=0. if f in (31, 32, 60, 61) else 1., boca='traco' if f < 54 else 'riso')
    for i, (x0, y0, x1, y1, l, r) in enumerate(L):
        b = bate[i]; t = f-b
        if t < 0: u = max(0, 1+t/17); u = u**1.35; x, y = mix(x0, x1, u), mix(y0, y1, u); am = 0.
        else: v = 1-math.exp(-t/9); x = x1+l*(560+60*i)*v; y = y1-520*math.sin(min(1, t/26)*PI*.62)*.62+4.2*max(0, t-14)**1.35; am = max(0, 1-t/5)
        t > -17 and agua(T, C, x, y, r, f, i, am, math.atan2(y1-gy, x1), px=-l*.5 if t < 0 else l*.7, py=.5 if t < 0 else -.2, sono=.30 if t < 0 else .16, boca='riso' if t < 0 else 'aberta' if t < 16 else 'triste'); impacto_(T, C, x1, y1+40, t)
    u = mola(f-3); im = T.junta(im); return im, lambda Q, a=1.: (rotulo(Q, 720, 330, 'BABA = GORDURA', '#d4f25a', min(1.15, mola(f-40))*a if f >= 40 else 0, 118), rotulo(Q, *_perto(C, -300, -330, 380), 'ÁGUA', '#8ad4ff', u*a if f < 36 else 0, 104))
def _perto(C, x, y, m=300): a, b = C.p(x, y); return min(W-m, max(m, a)), min(H*.62, max(300, b))
# ---------------------------------------------------------------- 2. as duas pontas do sabão
def cena_sabao(f, n=178, M=(27, 40, 52, 72, 92, 111, 124, 148)):
    """M = quadros da fala: 'gordura' começa a ser agarrada em M[1], 'a outra' em M[3], 'água' em M[4], 'a sujeira' em M[5], 'embora' em M[6]"""
    _, m1, m2, m3, m4, m5, m6, _ = M; T = Tela(); sobe = ease(f, m5+4, m5+52)
    C = Cam(mix(-120, 40, ease(f, 0, m2))+mix(0, -90, ease(f, m3, m4))+mix(0, 90, ease(f, m5, n)), mix(-330, 90, ease(f, m1-14, m2))+mix(0, -250, ease(f, m3-4, m4))+mix(0, 60, ease(f, m4+8, m5+10))-500*sobe, mix(1.42, 1.08, ease(f, m1-14, m2))+mix(0, .14, ease(f, m3, m4))-mix(0, .38, ease(f, m4+6, m5+16)), mix(.10, -.05, ease(f, 0, m2))+mix(0, .11, ease(f, m3, n)))
    im = fundo(T, C, f, ease(f, m5+8, m5+30)); gy = 392-190*ease(f, m4+2, m5-2)-710*sobe**1.15-1500*lim((f-m6-16)/(n-m6-16))**2.2; gx = 60*math.sin(sobe*2.4); R = 330-34*ease(f, m5-10, m5+6); aga = [math.exp(-(f-q)/5) if f >= q else 0 for q in (m1, m2)]; sol = ease(f, m5-12, m5+8)
    # o cardume que chega depois, cada um no seu lugar em volta da bolota
    N = 15; g = np.random.default_rng(4); K = []
    for i in range(N):
        a = -PI/2+(i+.5)*2*PI/N+.05; t0 = m4-2+abs(((i*7) % N)-N/2)*2.3; baixo = max(0., math.sin(a)); t0 += 5*baixo; u = mola(f-t0-9, 5., .7) if f > t0+9 else 0.; v = ease(f, t0-8, t0+10); a0 = a; lad = 1 if math.cos(a) >= 0 else -1; a = a+(0 if baixo == 0 else (((-.25 if lad > 0 else -PI+.25)-a+PI) % (2*PI)-PI)*(1-ease(f, t0+2, t0+17))); far = np.array([math.cos(a), math.sin(a)])*(1500+g.uniform(0, 400)); d = mix(1500, R+168-(10*u), v**.8); K.append((i, a, d, v, u, a0))
    atras = [k for k in K if math.sin(k[5]) > .35]; frente = [k for k in K if k not in atras]
    def um(k): i, a, d, v, u, t0 = k; v > 0 and sabao(T, C, gx+math.cos(a)*d, gy+math.sin(a)*d*mix(.94, 1, sol), a+PI, f, i, 62, 196, .55, sono=.38, px=-math.cos(a)*.6, py=-math.sin(a)*.6, pisca=0. if (f+i*13) % 71 < 2 else 1.)
    [um(k) for k in atras]
    gordura(T, C, gx, gy, R, f, sum(aga)+.35*sol*(1-sobe), max(sol, .0), sono=.52 if f < m1 else .12, px=.0 if f < 20 else -.2, py=-.75 if f < m5 else -.2, boca='traco' if f < m1 else 'aberta' if f < m2+8 else 'o' if f < m5 else 'triste', bravo=.0)
    [um(k) for k in frente]
    # o herói da explicação: entra girando, crava a cauda na gordura, puxa a água com a cabeça
    en = ease(f, 0, 20); ve = lim((f-(m1-7))/7)**2; hx_, hy = mix(-900, -120, en), mix(-900, -400, en)+26*math.sin(f*.12)*(1-ve); cx = gx-70; cy = gy-R-150*(1-.18*math.exp(-(f-m1)/6) if f >= m1 else 1); hx_, hy = mix(hx_, cx, ve), mix(hy, cy+18, ve); an = mix(PI/2+2*PI*(1-en)*.9, PI/2-.06, en)+(.10*math.sin(f*.13) if f < m1-7 else 0)
    some = f > m4+26   # entra para a roda dos outros
    puxa = mola(f-m4, 7., .8) if f >= m4 else 0
    sabao(T, C, hx_, hy, an, f, 0, 118, 330, .9 if f < m1 else .35, sono=.40, px=.1, py=.5 if f < m2 else -.5 if f < m4+10 else .1, pisca=0. if f in (14, 15, 64, 65, 100, 101) else 1., boca='traco' if f < m1 else 'riso' if f < m1+14 else 'traco' if f < m4 else 'riso' if f < m4+16 else 'traco')
    impacto_(T, C, cx, gy-R+10, f-m1, 190, '#f2ffc0')
    for i in range(6): # a água gruda na cabeça
        a = -PI+(.10+.80*i/5)*PI; t0 = m4-9+i*1.6; v = lim((f-t0)/8)**1.4; r = 62; far = 1500; d = mix(far, 118+r*.92+(16*math.exp(-(f-t0-8)/4)*math.cos((f-t0-8)*1.1) if v >= 1 else 0), v); v > 0 and agua(T, C, hx_+math.cos(a)*d, hy+math.sin(a)*d, r, f, i, .5*math.exp(-(f-t0-8)/3) if v >= 1 else 0, a, sono=.34, px=-math.cos(a)*.6, py=-math.sin(a)*.6, boca='riso' if v >= 1 else 'traco')
    if f > m5+6: # a correnteza leva tudo; a luva brilha
        for i in range(26): q = np.random.default_rng(90+i); x = q.uniform(-1000, 1000); y = 700-((f-m5)*q.uniform(26, 50)+q.uniform(0, 1500)) % 2200; l = q.uniform(90, 260); T.risco(C.p(x, y+l), C.p(x, y), q.uniform(7, 14), '#e4f7ff', .55*ease(f, m5+6, m5+20))
        for i, (x, y) in enumerate(((-260, 690), (40, 665), (300, 700))): t = f-(m6+4+5*i); 0 <= t < 14 and _brilho(T, C, x, y, 150*math.sin(PI*(t+1)/15))
    im = T.junta(im); la = C.p(hx_, hy); lb = C.p(hx_+math.cos(an)*330, hy+math.sin(an)*330)
    def tx(Q, a=1.): rotulo(Q, min(W-330, max(330, lb[0]+360)), min(1500, lb[1]-20), 'GORDURA', '#ffd24a', min(1.15, mola(f-20))*a if 20 <= f < m3-6 else 0, 104); rotulo(Q, 720, 330, 'ÁGUA', '#8ad4ff', min(1.15, mola(f-m3-6))*a if m3+6 <= f < m5-6 else 0, 112); rotulo(Q, 720, 330, 'TCHAU, BABA', '#d4f25a', min(1.15, mola(f-m6))*a*(1-ease(f, m6+24, m6+30)) if f >= m6 else 0, 118)
    return im, tx
def _brilho(T, C, x, y, r):
    x, y = C.p(x, y)
    for a, k in ((0, 1.), (PI/2, 1.35)): c, s = math.cos(a), math.sin(a); T.poli([(x+c*r*k, y+s*r*k), (x-s*r*.10, y+c*r*.10), (x-c*r*k, y-s*r*k), (x+s*r*.10, y-c*r*.10)], '#fffdf0')
    T.claro(x, y, r*1.3, '#fff2c0', .35)
CENAS = dict(agua=cena_agua, sabao=cena_sabao)
if __name__ == '__main__':
    n, pa, L = sys.argv[1:4]; L = [int(x) for x in L.split(',')]; O = []
    for f in L: im, tx = CENAS[n](f); Q = Tela(); tx(Q); im = Q.texto_por_cima(im); O.append(cv2.resize((im.clip(0, 1)[..., ::-1]*255).astype('uint8'), (360, 640), interpolation=cv2.INTER_AREA)); cv2.putText(O[-1], str(f), (6, 22), 0, .7, (0, 255, 255), 2)
    k = 6; O += [O[0]*0]*(-len(O) % k); cv2.imwrite(pa, np.vstack([np.hstack(O[i:i+k]) for i in range(0, len(O), k)]))
