"""Efeitos por cima da volta da câmera. python orbita_monta.py sim <pasta>  |  python orbita_monta.py <pasta> <saída> <ini> <fim> [passo]
pasta: fundo/, lia/ (com pontos_*.json) e frente/ feitos por blender/cena_orbita.py"""
import sys, os, json, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from poderes import *; from fluido import Fluido, pinta_fogo; from PIL import Image
W, H = 720, 1280; AURA = LUZ|dict(fim=hx('#d2660a')); N = 150; pasta = sys.argv[2] if sys.argv[1] == 'sim' else sys.argv[1]; PT = {}
for p in glob.glob(f'{pasta}/lia/pontos_*.json'): PT.update(json.load(open(p)))
alfa = lambda f: np.asarray(Image.open(f'{pasta}/lia/{f:05d}.png'), np.float32)[..., 3]/255
if sys.argv[1] == 'sim':
    os.makedirs(f'{pasta}/sim', exist_ok=True); s = Fluido(360, 640, .958, .085, .36, .9, sem=21); ant = None
    for f in range(N):
        a = cv2.resize(alfa(f), (360, 640), interpolation=cv2.INTER_AREA); e = np.clip(cv2.dilate(a, np.ones((5, 5))), 0, 1); F = PT[str(f)]['poder']; alt = max(.35, (PT[str(f)]['pe'][1]-PT[str(f)]['cabeca'][1])/620); c = PT[str(f)]['peito']; d = (0, 0) if ant is None else ((c[0]-ant[0])/2, (c[1]-ant[1])/2); ant = c
        for k in range(3): n = np.clip(.42+s.ruido(max(4, int(9*alt)), .45), 0, 1); s.fonte(e*n, .95*F, 0, (d[0]*.3, (-2.2-3.2*F)*alt), .34); s.u += e*s.ruido(10, .7*alt); s.passo()
        np.savez_compressed(f'{pasta}/sim/{f:05d}.npz', T=(s.T*150).clip(0, 255).astype('uint8'))
    sys.exit()
S = sys.argv[2]; A, B = int(sys.argv[3]), int(sys.argv[4]); PS = int(sys.argv[5]) if len(sys.argv) > 5 else 1; os.makedirs(S, exist_ok=True); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
CF = [hx(c) for c in ('#c9772e', '#e0a13c', '#a8452a', '#8fae3a', '#f0c860')]
def folhas(t, P, f, frente, zc):
    for i, (x, y, z) in enumerate(P):
        if (z < zc) != frente or not (-40 < x < W+40): continue
        g = rg(i, 77); e = 46/max(z, .6)*g.uniform(.7, 1.3); a = g.uniform(0, 6.28)+f*g.uniform(.15, .45); ab = .25+.75*abs(np.sin(f*g.uniform(.2, .5)+i)); u, v = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)])*ab; c = np.array([x, y]); F = [c+u*e*q+v*e*w for q, w in ((-1, 0), (-.45, .36), (.15, .40), (1, 0), (.15, -.40), (-.45, -.36))]; borra = cv2.GaussianBlur(t.mascara([F]), (0, 0), 6) if z < 1.6 else t.mascara([F]); t.pinta(borra, CF[i % 5]*(1.0 if frente else 1.5), .95)
def quadro(f):
    q = {k: (np.array(v) if isinstance(v, list) and k not in ('folhas',) else v) for k, v in PT[str(f)].items()}; k = q['poder']; im = np.asarray(Image.open(f'{pasta}/fundo/{f:05d}.jpg').convert('RGB').resize((W, H), Image.LANCZOS), np.float32)/255; im = im**2.2; al = alfa(f); fr = cv2.resize(np.asarray(Image.open(f'{pasta}/frente/{f:05d}.png'), np.float32)[..., 3]/255, (W, H)); pe, pei, cab = q['pe'][:2], q['peito'][:2], q['cabeca'][:2]; al = al*(1-fr); alt = (pe[1]-cab[1])/620; zc = q['peito'][2]; cam = q['cam']; ach = float(np.clip((cam[2]+.4)/np.hypot(cam[0], cam[1]), .10, .5))
    tr, t = Tela(W, H), Tela(W, H); T = np.load(f'{pasta}/sim/{f:05d}.npz')['T']/150.; pinta_fogo(tr, T, T*0, AURA, .95*rampa(f, 2, 20)); folhas(tr, q['folhas'], f, False, zc)
    for i in range(10, N, 11): onda(tr, pe, f, i, 430*alt, 13, LUZ, ach)
    suga(t, pei, 330*alt, f, 12, 40, LUZ, k); brasas(t, pe, f, f//10*10, 26, 1, 26, LUZ, 3.2*alt, 1.1*alt); folhas(t, q['folhas'], f, True, zc)
    if f > 45: faiscas_eletricas(t, pei, 150*alt, f, 5, k, LUZ, 7)
    if f > 60: [faiscas_eletricas(t, q[m][:2], 34*alt, f, 3, k, RAIO, 9) or esfera_energia(t, q[m][:2], 15*alt*k, f, LUZ, k) for m in ('maoE', 'maoD')]
    a = tr.junta(im); m = ((1-fr)*(1-al*.97))[..., None]; im2 = im*(1-m)+a*m; bo = np.clip(cv2.dilate(al, np.ones((3, 3)))-cv2.erode(al, np.ones((3, 3))), 0, 1)*al; im2 = im2+cv2.GaussianBlur(bo, (0, 0), 1.5)[..., None]*LUZ['meio']*.9*k; b = t.junta(im2); m = (1-fr*.96)[..., None]; im = im2*(1-m)+b*m
    # fachos: a luz dela escorre pelos vãos quando um tronco passa na frente
    l = np.exp(-(((xx-pei[0])/(230*alt))**2+((yy-pei[1]-40*alt)/(330*alt))**2))*(1-fr)*k; l = cv2.resize(l, (180, 320)); R = l.copy()
    for z in range(1, 15): e = 1+z*.075; M = np.float32([[e, 0, pei[0]/4*(1-e)], [0, e, pei[1]/4*(1-e)]]); R += cv2.warpAffine(l, M, (180, 320))*(1-z/15)
    R = cv2.resize(R/8, (W, H)); im = 1-(1-np.clip(im, 0, 1))*np.exp(-(R*(1-.78*cv2.GaussianBlur(al, (0, 0), 3)))[..., None]*np.array(LUZ['fora'], np.float32)*.30)
    est = rampa(f, 141, 149); im = 1-(1-im)*np.exp(-np.exp(-np.hypot(xx-pei[0], yy-pei[1])/(120+520*est))[..., None]*LUZ['nucleo']*2.6*est**2)
    vi = 1-.42*np.clip(np.hypot((xx-W/2)/W, (yy-H/2)/H*.95)*1.5-.35, 0, 1); im = im*vi[..., None]; im = camera(im, f, .6+4.5*k*k, 1.015, (.5, .5)); Image.fromarray(revela(im)).save(f'{S}/{f:05d}.jpg', quality=95)
for f in range(A, B, PS): quadro(f)
