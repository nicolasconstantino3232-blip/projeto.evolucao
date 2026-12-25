"""Simula os fluidos da luta e guarda por quadro. python simula.py <camadas> <fogo|aura|final|gelo|raio>"""
import sys, os, json, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from fluido import *; from poderes import sua, rampa
D, Q = sys.argv[1:3]; O = f'{D}/sim'; os.makedirs(O, exist_ok=True); TW = 360; W, H = 576, 640   # o mundo da simulação passa da tela à direita, para nada bater na borda
PT = {}
for p in glob.glob(f'{D}/lia/pontos_*.json'): PT.update(json.load(open(p)))
pb = json.load(open(f'{D}/bes/pontos.json')); CO, CH = np.array(pb['corpo'])/2, np.array(pb['chao'])/2; P = lambda f, k: np.array(PT[str(int(min(389, f)))][k])/2; mm = lambda f: (P(f, 'maoE')+P(f, 'maoD'))/2
grava = lambda f, s: np.savez_compressed(f'{O}/{Q}{f:05d}.npz', T=(s.T[:, :TW]*150).clip(0, 255).astype('uint8'), D=(s.D[:, :TW]*150).clip(0, 255).astype('uint8'))
def estouro(s, c, w, r, f=1., cone=None):
    """bola quente que se expande: divergência + jatos irregulares"""
    if w >= 6: return
    g = 1-w/6; d = np.hypot(s.xx-c[0], s.yy-c[1]); a = np.arctan2(s.yy-c[1], s.xx-c[0]); jato = .5+.5*np.sin(a*5+1.3)*np.sin(a*3-.7)+.35*np.sin(a*11+2); R = r*(.42+.10*w)*(.62+.62*jato); m = np.clip((1-d/R)/.5+.3, 0, 1)
    s.fonte(m*np.clip(.62+.30*(1-d/R)+s.ruido(9, .34), .12, 1.05), 1.0*f, .5); s.sopro(m*np.clip(.6+s.ruido(12, .7), 0, 2), .80*g*f); dr = m*g*3.4*jato*f; s.u += dr*np.cos(a)+m*s.ruido(12, 3.4*g)+(cone[0]*m*g if cone is not None else 0); s.v += dr*np.sin(a)+m*s.ruido(12, 3.4*g)+(cone[1]*m*g if cone is not None else 0)
N = 3
if Q == 'fogo':
    s = Fluido(W, H, .974, .055, .36, .992, sem=4)
    for f in range(96, 186):
        for k in range(N):
            x = f+k/N
            if x < 131: u = rampa(x, 98, 126); r = 4+12*sua(u); c = mm(f)+(2, -2); m = s.disco(c, r); s.fonte(m*np.clip(.9+s.ruido(7, .22), .3, 1.2), 1.0*rampa(x, 95, 99), 0, (s.g.normal(0, .5), -1.0-1.1*u), .5); s.u += m*s.ruido(8, .5)
            elif x < 137: u = (x-130)/7; a, b = mm(131)+(6, 0), CO+(4, -8); c = a+(b-a)*u; m = s.disco(c, 21); d = (b-a)/7/N; s.fonte(m*np.clip(1-.35*np.hypot(s.xx-c[0]-4, s.yy-c[1])/21+s.ruido(7, .15), .2, 1.1), 1.05, .1, d*.35, .7); s.u += m*s.ruido(7, 1.); s.v += m*s.ruido(7, 1.)
            else: estouro(s, CO+(6, -10), x-137, 66)
            if x > 130.9: s.T *= np.where(s.xx < mm(131)[0]+8, .80, 1); s.D *= np.where(s.xx < mm(131)[0]+8, .80, 1)   # o resto não passa no rosto
            if x > 142: s.esfria = .972; s.sobe = .05
            s.D = np.maximum(s.D, np.clip(s.T-.20, 0, .35)*2.1) if x > 137 else s.D*.9; s.passo()
        grava(f, s)
elif Q == 'aura':
    s = Fluido(W, H, .955, .085, .36, .9, sem=6)
    for f in range(250, 330):
        F = (.35+.65*rampa(f, 254, 284))*(1-rampa(f, 316, 328)); a = cv2.imread(f'{D}/lia/{f:05d}.png', -1)[..., 3].astype(np.float32)/255; a = np.pad(cv2.resize(a, (TW, H), interpolation=cv2.INTER_AREA), ((0, 0), (0, W-TW))); e = np.clip(cv2.dilate(a, np.ones((5, 5)))-.0, 0, 1)
        for k in range(N): n = np.clip(.42+s.ruido(9, .45), 0, 1.); s.fonte(e*n, .95*F, 0, (0, -2.2-3.2*F), .34); s.u += e*s.ruido(10, .7); s.passo()
        grava(f, s)
elif Q == 'final':
    s = Fluido(W, H, .974, .034, .36, .992, sem=9)
    for f in range(299, 372):
        for k in range(N):
            x = f+k/N; d = CO-mm(300); d = d/np.linalg.norm(d); estouro(s, CO+(10, -10), x-300, 88, 1.05, d*2.4)
            if 304 < x < 318: m = s.disco(CO+(14, -4), 24); s.fonte(m*np.clip(.8+s.ruido(8, .4), 0, 1.3), 1.0, .3, d*2.2, .4); s.sopro(m, .10)
            if x > 318: s.esfria = .966
            s.D = np.maximum(s.D, np.clip(s.T-.20, 0, .35)*2.0); s.passo()
        grava(f, s)
elif Q == 'gelo':
    s = Fluido(W, H, .9, 0, .22, .984, .97, sem=12); a, z = np.array([P(172, 'maoD')[0]+17, P(172, 'pe')[1]-2]), CH+(35, 7)
    for f in range(171, 262):
        for k in range(N):
            x = f+k/N; u = rampa(x, 171, 183); c = a+(z-a)*u
            if x < 186: m = s.disco(c, 15+8*u); s.fonte(m*np.clip(.7+s.ruido(8, .4), 0, 1), 0, .9, (3.*(1-u), -1.7), .5); s.u += m*s.ruido(9, 1.2)
            elif x < 203: m = np.exp(-((s.yy-CH[1]-5)/7)**2)*(s.xx > a[0]-8)*np.clip(s.ruido(14, .5), 0, 1); s.fonte(m, 0, .42, (s.g.normal(0, .6), -.35), .2)
            elif x < 206: m = s.disco(CO+(-20, 14), 46)*np.clip(.3+s.ruido(9, .7), 0, 1.2); s.fonte(m, 0, .7); s.sopro(m, .5); s.u += m*s.ruido(10, 3.); s.v += m*s.ruido(10, 3.)
            s.passo()
        grava(f, s)
else:
    s = Fluido(W, H, .90, .05, .32, .972, sem=15)
    for f in range(64, 112):
        for k in range(N):
            x = f+k/N; c = CO+(0, -5)
            if x < 68: m = s.disco(c, 24)*np.clip(.8+s.ruido(9, .4), 0, 1.3); s.fonte(m, .9, .55); s.sopro(m, .45*(1-(x-64)/4)); s.u += m*s.ruido(10, 2.); s.v += m*s.ruido(10, 2.)
            elif x < 88: m = s.disco(c+(s.g.normal(0, 18), 4), 7); s.fonte(m, .25, .5, (0, -1.2), .4)
            s.passo()
        grava(f, s)
