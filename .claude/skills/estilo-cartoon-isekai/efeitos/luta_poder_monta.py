"""ACABAMENTO DA LUTA DE PODERES. python luta_poder_monta.py <quadros .exr> <pontos.json> <fogo> <saída>
Cada poder é desenhado no lugar dele no mundo e RECORTADO pela profundidade do render: passa atrás de tronco, folha e gente."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from poderes import *; from fluido import pinta_fogo; import OpenEXR; from multiprocessing import Pool
P, J, FG, S = sys.argv[1:5]; Q = json.load(open(J)); W, H = 720, 1280; os.makedirs(S, exist_ok=True); FI = {k: (lambda z: (z['T'], z['D']))(np.load(f'{FG}/{k}.npz')) for k in ('estouro', 'tocha', 'cometa', 'labareda')}
COR = dict(raio=RAIO, fogo=FOGO); FRIO = dict(nucleo=hx('#ffffff'), meio=hx('#8fe0ff'), fora=hx('#2a78ff'), fim=hx('#14308a')); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); canto = 1-.40*np.clip(np.hypot((xx/W-.5)*1.15, (yy/H-.5)*1.05)-.36, 0, 1)[..., None]*1.5
IMPACTO = {107: 0, 208: 0}
def filme(t, nome, q, c, px, ang=0., alt=1., esp=False, cor=FOGO, forca=1., brilho=1., anc=None):
    """cola um quadro do fluido: px = quantos pixels da tela valem 1 pixel da simulação"""
    T, D = FI[nome]; n = len(T); q = float(q); i = int(q) % n if nome in ('tocha', 'cometa') else min(n-1, int(q))
    if q < 0 or (nome not in ('tocha', 'cometa') and q >= n): return
    ax, ay = anc or dict(estouro=(160, 214), tocha=(160, 230), cometa=(236, 160), labareda=(160, 280))[nome]; ca, sa = np.cos(ang), np.sin(ang); e = -1 if esp else 1; k = .5; A = np.array([[ca*e*px, -sa*px*alt], [sa*e*px, ca*px*alt]])*k; M = np.hstack([A, (np.array(c)*k-A@np.array([ax, ay]))[:, None]]); z = lambda x: cv2.warpAffine(x.astype(np.float32)/150., M, (W//2, H//2), flags=cv2.INTER_LINEAR); pinta_fogo(t, z(T[i]), z(D[i]), cor, forca, brilho=brilho)
def um(f):
    p = f'{P}/{f:05d}.exr'
    if not os.path.exists(p): return f
    ch = {k: v for z in OpenEXR.File(p, separate_channels=True).parts for k, v in z.channels.items()}; pega = lambda s: [v.pixels for k, v in ch.items() if k.endswith(s)][0]; im = np.stack([pega('Combined.'+c) for c in 'RGB'], -1).astype(np.float32); Z = pega('.Z').astype(np.float32)
    im = np.clip(cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4), 0, 4); Z = cv2.resize(np.minimum(Z, 200), (W, H), interpolation=cv2.INTER_LINEAR); q = Q[f]; t = q['t']; ln = q['lente']; am = rampa(t, 2, 24)**.7; im = im*(1-am*(1-np.array((.50, .47, .62), np.float32))); G = Tela(W, H); xy = lambda p: np.array((p[0]*H, p[1]*H)); tam = lambda r, d: r*H*ln/max(d, .25); flash = 0.; g = rg(f, 77)
    def cola(k, d, folga=.12, mole=.10):
        """soma a camada k respeitando quem está na frente"""
        o = np.clip((Z-d+folga)/mole+.5, 0, 1)[..., None]; a = k.tinta[..., 3:]*o; G.tinta[..., :3] = G.tinta[..., :3]*(1-a)+k.tinta[..., :3]*o; G.tinta[..., 3:] = 1-(1-G.tinta[..., 3:])*(1-a); G.luz += k.luz*o; G.nitido += k.nitido*o; G.halo += k.halo*(.10+.90*o); G.dx += k.dx; G.dy += k.dy; G.torto |= k.torto
    E = sorted(q['e'], key=lambda e: -next((x[2] for x in e if isinstance(x, list)), 99))
    for e in E:
        k = e[0]; L = [x for x in e if isinstance(x, list)]; t_ = Tela(W, H); s_ = int(t) % 997
        if L and L[0][2] < .3: continue
        if k == 'carga':
            c = xy(L[0]); d = L[0][2]; r = tam(e[3], d); F = e[4]
            if e[1] == 'fogo' and 124 < t < 156: r *= .42+.58*rampa(t, 146, 154) # a chama cresce quando a mão já saiu da frente do rosto
            if e[1] == 'raio':
                esfera_energia(t_, c, r*.42, f, RAIO, .8*F); faiscas_eletricas(t_, c, r*1.5, f, 7, .9*F, RAIO, 3); suga(t_, c, r*3.6, f, 0, 30, RAIO, F)
                for i in range(3): a = g.uniform(0, 6.28); raio(t_, c, c+np.array((np.cos(a), np.sin(a)))*r*g.uniform(1.6, 3.1), f, 5.*r/70+2, .8*F, 2, .2, RAIO, 2, i+5)
            else: filme(t_, 'tocha', f*1.2, c+(0, r*.35), r/30*1.05, 0, 1.25, cor=FOGO, forca=min(1, F*1.2)); brasas(t_, c, f, f-(f % 14)-14, 22, F, 30, FOGO, 2.2, r/70, 1); brasas(t_, c, f, f-(f % 14), 22, F, 30, FOGO, 2.2, r/70, 2); suga(t_, c, r*3.2, f, 0, 18, FOGO, .8*F)
            cola(t_, d, .07, .08)
        elif k == 'raio':
            a, b = xy(L[0]), xy(L[1]); F = e[4]
            if F < .03: continue
            d = b-a; u = np.clip(((xx-a[0])*d[0]+(yy-a[1])*d[1])/(d@d+1), 0, 1); dp = 1/((1-u)/L[0][2]+u/L[1][2]); lg = lambda x: tam(.055, x)
            raio(t_, a, b, f, min(26, (lg(L[0][2])+lg(L[1][2]))*.5), F, 9, .13, RAIO, 1, 1); raio(t_, a, b, f, 7, F*.8, 5, .20, RAIO, 1, 2); estrela(t_, b, f, f-int(3*(1-F)), tam(.75, L[1][2])/H*1280, RAIO); esfera_energia(t_, a, lg(L[0][2])*1.1, f, RAIO, F); faiscas_eletricas(t_, b, tam(.5, L[1][2]), f, 8, F, RAIO, 9); cola(t_, dp, .25); flash = max(flash, .12*F)
        elif k == 'bola':
            c, a = xy(L[0]), xy(L[1]); d = L[0][2]; r = tam(e[4], d); v = c-a; filme(t_, 'cometa', f*1.3, c, r/34*1.1, np.arctan2(v[1], v[0]), 1.); brasas(t_, c, f, f-(f % 8)-8, 26, 1., 22, FOGO, .6, r/60, 1); brasas(t_, c, f, f-(f % 8), 26, 1., 22, FOGO, .6, r/60, 2); cola(t_, d, .2)
        elif k == 'estouro':
            c = xy(L[0]); d = L[0][2]; w = e[3]; R = tam(e[4], d); co = FOGO if e[1] == 'fogo' else FRIO
            perto = rampa(d, e[4]*.9, e[4]*1.9)   # a lente não entra na fumaça
            if e[1] == 'fogo': filme(t_, 'estouro', w*1.05, c+(-R*.30, 0), R/92*.92, -.5, 1., True, co); filme(t_, 'estouro', w*1.05, c+(R*.32, 0), R/92*.86, .55, 1., False, co); filme(t_, 'estouro', w, c, R/92*1.12, 0, 1., False, co)
            else: filme(t_, 'estouro', w*1.5+1, c, R/92*.8, 1.2, 1., False, co, .9, 1.4)
            w < 7 and estrela(t_, c, int(w), 0, 230*min(1.6, R/130), COR[e[1]]); onda(t_, c, int(w), 0, R/H*1280*2.0, 13, COR[e[1]], .30 if e[1] == 'fogo' else 1., 14); brasas(t_, c, int(w), 0, 90, 1.2, 34, COR[e[1]], 1.3, R/110, 3); w > 7 and [setattr(t_, z, getattr(t_, z)*perto*(1-rampa(w, 15, 27))) for z in ('tinta', 'luz', 'nitido', 'halo')]; cacos(t_, c, int(w), 0, 26, R/170, dict(COR[e[1]], fim=hx('#3a2418')), 40); cola(t_, d, .55, .3); flash = max(flash, .22*np.exp(-w/1.6)*min(1, R/400))
        elif k == 'escudo':
            c, p_ = xy(L[0]), xy(L[1]); d = L[0][2]; escudo(t_, c, tam(e[3], d)/H*1280, 100, 80, 140, 100-int(max(0, e[5])) if e[5] >= 0 else None, p_, FOGO); t_.luz *= e[4]*1.5; t_.nitido *= e[4]
            for i in range(9): a = i/9*6.283+f*.10; R = tam(e[3], d); filme(t_, 'tocha', f*1.2+i*7, c+np.array((np.cos(a), np.sin(a)*1.1))*R*.94, R/300*e[4], a+1.57, 1.3, i % 2 == 0)
            cola(t_, d, .3)
        elif k == 'labareda': c = xy(L[0]); d = L[0][2]; R = tam(.62*e[4], d); filme(t_, 'labareda', e[3]*.95, c+(0, R*.1), R/62, .06*np.sin(e[1]*3), 2.1, e[1] % 2 == 0, FOGO, (1-rampa(e[3], 8, 11.5))*rampa(d, 1.2, 2.2)); brasas(t_, c, int(e[3]), 0, 16, 1., 24, FOGO, 2.6, R/120, e[1]); cola(t_, d, .3, .2)
        elif k == 'onda': c = xy(L[0]); R = tam(e[4], L[0][2]); onda(t_, c, int(e[3]), 0, R/H*1280, 13, FOGO, .22, 10, 20.); e[3] < 6 and estrela(t_, c, int(e[3]), 0, 260, FOGO); cola(t_, L[0][2], .6, .4)
        elif k == 'choque':
            c = xy(L[0]); d = L[0][2]; w = e[3]; R = tam(1.05, d); F = np.exp(-w/7); lado = xy(q['corpo']['lia'][1])[0] < xy(q['corpo']['teo'][1])[0]; e_ = -1 if lado else 1
            filme(t_, 'estouro', w*1.25, c+(-e_*R*.12, 0), R/92*1.0, -e_*1.2, 1., False, FOGO); filme(t_, 'estouro', w*1.25, c+(e_*R*.12, 0), R/92*1.0, e_*1.2, 1., True, FRIO, 1., 1.3)
            for i in range(9): a = g.uniform(0, 6.283); F > .12 and raio(t_, c, c+np.array((np.cos(a), np.sin(a)))*R*g.uniform(.8, 1.7), f, 11*F+2, F, 3, .16, RAIO, 1, i)
            onda(t_, c, int(w), 0, R/H*1280*1.7, 8, LUZ, 1., 34); w > 2 and onda(t_, c, int(w)-2, 0, R/H*1280*1.3, 14, RAIO, .35, 10); w < 7 and estrela(t_, c, int(w), 0, 460, LUZ, 20); brasas(t_, c, int(w), 0, 120, 1.2, 34, FOGO, .6, R/150, 5); brasas(t_, c, int(w), 0, 90, 1.2, 30, RAIO, .3, R/150, 6); cola(t_, d, .7, .3); flash = max(flash, .5*np.exp(-w/1.2))
        elif k == 'aura':
            b = q['corpo'][e[2]]; c = xy(b[1]); d = b[1][2]; h = np.linalg.norm(xy(b[0])-(xy(b[3])+xy(b[4]))/2); F = e[3]; pe = (xy(b[3])+xy(b[4]))/2
            if d < .6: continue
            if e[1] == 'fogo': [filme(t_, 'tocha', f*1.1+i*17, (pe[0]*(1-u)+xy(b[0])[0]*u+dx*h, pe[1]*(1-u)+xy(b[0])[1]*u+.06*h), h/330*s*F, 0, 1.7, i % 2 == 1, FOGO, .92, .55) for i, (u, dx, s) in enumerate(((.05, -.10, .8), (.05, .13, .8), (.35, -.10, 1.15), (.38, .10, 1.1), (.72, 0, 1.2)))]; cola(t_, d+.32, 0., .08); t_ = Tela(W, H); [brasas(t_, c, f, f-(f % 12)-12*j, 26, F, 34, FOGO, 3., h/420, j) for j in (0, 1)]; cola(t_, d, .4)
            else:
                esfera_energia(t_, c, h*.30*F, f, dict(RAIO, nucleo=RAIO['fora'], meio=RAIO['fora']), .5*F); [raio(t_, pe+(g.uniform(-.24, .24)*h, 0), xy(b[0])+(g.uniform(-.3, .3)*h, g.uniform(-.35, .05)*h), f, 7*F, F, 4, .18, RAIO, 2, i+20) for i in range(4)]; cola(t_, d+.3, 0., .08); t_ = Tela(W, H); [faiscas_eletricas(t_, xy(b[i]), h*.24, f, 4, F, RAIO, i+30) for i in (0, 1, 2)]; [brasas(t_, c, f, f-(f % 12)-12*j, 20, F, 30, RAIO, 3., h/420, j) for j in (0, 1)]; cola(t_, d, .4)
        elif k == 'feixe':
            if min(L[0][2], L[1][2]) < .4: continue
            a, b = xy(L[0]), xy(L[1]); d = b-a; n_ = d@d
            if n_ < 400: continue
            u = np.clip(((xx-a[0])*d[0]+(yy-a[1])*d[1])/n_, 0, 1); ia, ib = 1/L[0][2], 1/L[1][2]; dp = 1/((1-u)*ia+u*ib); la, lb = tam(e[4]*.62, L[0][2]), tam(e[4]*.62, L[1][2]); m_ = (la+lb)/2; n1 = np.array((-d[1], d[0]))/np.sqrt(n_); s1 = (xx-a[0])*n1[0]+(yy-a[1])*n1[1]; co = COR[e[1]]
            feixe(t_, a, b, f, m_/G.esc, 1., dict(co, fora=co['fora']*(.8 if e[1] == 'raio' else 1.)))
            # perspectiva: engrossa perto, afina longe
            lr = (la*(1-u)+lb*u)/m_; ds = s1/lr-s1; mx, my = (xx+ds*n1[0]).astype(np.float32), (yy+ds*n1[1]).astype(np.float32)
            for nm in ('tinta', 'luz', 'nitido', 'halo'): setattr(t_, nm, cv2.remap(getattr(t_, nm), mx, my, cv2.INTER_LINEAR))
            if e[1] == 'raio': [raio(t_, a, b, f, min(13, m_*.16), .9, 6, .06+.03*i, RAIO, 1, i+40) for i in range(2)]
            else: [filme(t_, 'cometa', f*1.4+i*11, a+d*u_, (la*(1-u_)+lb*u_)/34*.95, np.arctan2(d[1], d[0]), 1.15, i % 2 == 0, FOGO, .9) for i in range(4) for u_ in (((f*.07+i/4) % 1),)]
            cola(t_, dp, .22)
        elif k == 'nucleo':
            c = xy(L[0]); d = L[0][2]; R = tam(e[3], d)*(.50+.50*rampa(t, 192, 205)); pu = 1+.10*np.sin(f*1.9) # contido até o fim do duelo, para não tapar quem está atrás; w = e[4]
            filme(t_, 'tocha', f*1.3, c, R/30*.9, 1.4, 1.5, False, FOGO); filme(t_, 'tocha', f*1.3+20, c, R/30*.9, -1.4, 1.5, True, FRIO, 1., 1.2); filme(t_, 'tocha', f*1.1+9, c, R/30*.8, 0, 1.6, False, FOGO, .9); filme(t_, 'tocha', f*1.1+33, c+(-R*.5, 0), R/30*.8, -.5, 1.4, True, FRIO, .9)
            esfera_energia(t_, c, R*.62*pu, f, LUZ, 1.15); [raio(t_, c, c+np.array((np.cos(a), np.sin(a)))*R*g.uniform(1.8, 3.6), f, max(4, R*.05), .9, 3, .16, RAIO, 1, i+60) for i in range(6) for a in (g.uniform(0, 6.283),)]; [brasas(t_, c, f, f-(f % 9)-9*j, 60, 1.2, 26, (FOGO, RAIO)[j % 2], .4, R/60, j) for j in (0, 1, 2)]; estrela(t_, c, f % 3, 0, 170+R*.75, LUZ, 14); cola(t_, d, .5, .2); flash = max(flash, .10+.25*rampa(t, 200, 208))
        elif k == 'final':
            c = xy(L[0]); d = L[0][2]; w = e[3]; R = tam(e[4]*.62, d); [filme(t_, 'estouro', w*.86-o*.8, c+(x*R, y*R), R/92*z, a, 1., i % 2 == 1, co) for i, (x, y, z, a, o, co) in enumerate(((-.55, .15, .9, -.7, 1, FRIO), (.55, .15, .9, .7, 1, FOGO), (-.28, .25, 1.05, -.3, .5, FOGO), (.30, .25, 1., .3, .5, FOGO), (0, .2, 1.35, 0, 0, FOGO)))]
            w < 8 and estrela(t_, c, int(w*.8), 0, 900, LUZ, 26); [onda(t_, c, int(w-o), 0, R/H*1280*z, 16, LUZ, ac, fo) for o, z, ac, fo in ((0, 3.4, 1., 60), (3, 3., .25, 20))]; brasas(t_, c, int(w), 0, 220, 1.3, 52, FOGO, .9, R/170, 7); brasas(t_, c, int(w), 0, 120, 1.3, 40, RAIO, .4, R/170, 8)
            [raio(t_, c, c+np.array((np.cos(a), np.sin(a)))*R*g.uniform(.8, 1.7), f, 12*np.exp(-w/8), np.exp(-w/9), 3, .15, RAIO, 1, i+80) for i in range(8) for a in (g.uniform(0, 6.283),) if w < 16]; cola(t_, d, 1.2, .8); flash = max(flash, 1.*np.exp(-max(0, w-2)/3.2))
    lz = np.zeros_like(im) # a cor do poder bate em quem está perto dele de verdade (tela e profundidade)
    for e in E:
        L = [x for x in e if isinstance(x, list)]; k = e[0]; F = dict(carga=.9, raio=1.3, bola=1., estouro=1.5, escudo=.8, choque=2.2, feixe=1.2, nucleo=1.8, final=3.).get(k, 0)
        if not L or not F: continue
        w = e[3] if k in ('estouro', 'choque', 'final') else 0; w = w if not isinstance(w, list) else 0; F *= np.exp(-w/7)*(e[4] if k in ('carga', 'raio') else 1); cs = (LUZ if k == 'final' else RAIO, FOGO) if k in ('choque', 'nucleo', 'final') else (COR[e[1]] if e[1] in COR else RAIO,)
        for i, co in enumerate(cs):
            for p_ in (L if k == 'raio' else L[:1]):
                if p_[2] < .3: continue
                c = xy(p_)+(((i-.5)*2*-tam(.5, p_[2]), 0) if len(cs) > 1 else (0, 0)); R = tam(1.5, p_[2]); lz += (np.exp(-((xx-c[0])**2+(yy-c[1])**2)/R**2)*np.exp(-((Z-p_[2])/1.3)**2)*F)[..., None]*(np.asarray(co['fora'])*.6+np.asarray(co['meio'])*.4).astype(np.float32)
    im = im*(1+lz*2.2)+lz*.035
    if t > 211: t_ = Tela(W, H); [brasas(t_, (W*u, H*(.98-.1*(j % 2))), int((t-208)*1.1), j*7+1, 34, .9, 62, FOGO, 3.4, 2.2, 90+j) for j, u in enumerate((.2, .7, .4, .9, .55, .1))]; cola(t_, 1.7, .2, .3)
    im = G.junta(im)
    if flash > .01: # o clarão nasce no poder e cai com a distância; branco parelho na tela vira véu cinza no chão
        ce = [xy(x) for n in ('final', 'choque', 'nucleo', 'raio', 'estouro', 'escudo') for e in E if e[0] == n for x in [[y for y in e if isinstance(y, list)][-1 if n == 'raio' else 0]]]; ce = ce[0] if ce else np.array((W/2, H*.4))
        fl = min(1, flash); v = np.exp(-((xx-ce[0])**2+(yy-ce[1])**2)/(H*(.26+.75*fl**2))**2)[..., None].astype(np.float32); im = im*(1+.55*fl*v); im = im+(1-np.clip(im, 0, 1))*np.array((1., .93, .80), np.float32)*fl**1.3*v
    im = np.clip(im, 0, 1)**(1/2.2); br = np.clip(im-.84, 0, 1); im = im+cv2.GaussianBlur(br, (0, 0), 10)*.22; im = im*canto; l = im.mean(2, keepdims=True); im = np.clip(l+(im-l)*1.12, 0, 1); im = im+(im*im*(3-2*im)-im)*.36
    for ti in IMPACTO: # quadro de impacto
        w = f-next(i for i, x in enumerate(Q) if x['t'] >= ti-.01)
        if 0 <= w < 3:
            c = xy(next(x for e in q['e'] if e[0] in ('choque', 'final', 'nucleo') for x in e if isinstance(x, list))); g_ = cv2.GaussianBlur((im**.8).mean(2), (0, 0), 1.4); lm = cv2.GaussianBlur(g_, (0, 0), 60)*.55+.5*g_.mean(); fg = np.clip((g_-lm)*14+.5, 0, 1); A, B = (np.array((.29, .05, .11)), np.array((1., .94, .80))) if w < 2 else (np.array((1., .90, .66)), np.array((.85, .33, .16))); r_ = rg(f, 5); Pz = [[(c[0]+np.cos(a)*r0, c[1]+np.sin(a)*r0), (c[0]+np.cos(a-b)*1700, c[1]+np.sin(a-b)*1700), (c[0]+np.cos(a+b)*1700, c[1]+np.sin(a+b)*1700)] for _ in range(48) for a, r0, b in ((r_.uniform(0, 6.283), r_.uniform(170, 480), r_.uniform(.006, .03)),)]; m = np.maximum(fg, G.mascara(Pz))[..., None]; k = A*(1-m)+B*m; Tq = Tela(W, H); estrela(Tq, c, 1, 0, 520, LUZ, 18); s = np.clip(Tq.nitido.mean(2)*3, 0, 1)[..., None]; k = k*(1-s)+(1. if w < 2 else np.array((.29, .05, .11)))*s; im = k if w < 2 else k*.88+im*.12
    cv2.imwrite(f'{S}/{f:05d}.jpg', (np.clip(im, 0, 1)*255).astype('uint8')[..., ::-1], [1, 95]); return f
if __name__ == '__main__':
    so = [int(x) for x in os.environ['SO'].split(',')] if 'SO' in os.environ else range(len(Q)); F = [f for f in so if os.path.exists(f'{P}/{f:05d}.exr') and not os.path.exists(f'{S}/{f:05d}.jpg')]
    with Pool(int(os.environ.get('NUCLEOS', 3))) as p: list(p.imap_unordered(um, F, 2))
    print('prontos', sum(os.path.exists(f'{S}/{f:05d}.jpg') for f in F), 'de', len(F))
