"""Som da luta corpo a corpo, sintetizado e preso aos quadros. python som_corpo.py <pontos.json> <saida.wav>"""
import numpy as np, sys, wave, json
D = json.load(open(sys.argv[1])); Q, C = D['quadros'], D['contatos']; Tq = [q['t'] for q in Q]; R = 44100; DUR = len(Q)/30; N = int(R*DUR); o = np.zeros((N, 2)); g = np.random.default_rng(1)
def filtra(x, a, b): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/R); return np.fft.irfft(X/(1+(a/np.maximum(f, 1))**4)/(1+(f/b)**4), len(x))
def poe(q, s, v=1., pan=0., bus=None): b = o if bus is None else bus; i = max(0, int(q/30*R)); s = s[:max(0, N-i)]; b[i:i+len(s), 0] += s*v*(1-pan)**.5; b[i:i+len(s), 1] += s*v*(1+pan)**.5
T = lambda d: np.arange(int(d*R))/R; ru = lambda d, a, b: (lambda x: x/np.abs(x).max())(filtra(g.normal(0, 1, int(d*R)), a, b)); som = lambda f: np.sin(2*np.pi*np.cumsum(f)/R); qd = lambda t: next(i for i, x in enumerate(Tq) if x >= t-.01)
def boom(d=1.4, f0=95, f1=30): t = T(d); return np.tanh(2.2*(som(f1+(f0-f1)*np.exp(-t*9))*np.exp(-t*3.6)+.55*ru(d, 40, 900)*np.exp(-t*6)))
def soco(f): # estalo de pele, corpo grave e pano
    t = T(.42); return np.tanh(1.8*(som(55+150*np.exp(-t*38))*np.exp(-t*(17-6*min(f, 1.4)))+.75*ru(.42, 700, 6500)*np.exp(-t*46)+.45*ru(.42, 180, 1100)*np.exp(-t*24)))
def vento(d=.26): t = T(d); u = t/d; x = ru(d, 500, 5200)*np.sin(np.pi*u**1.7)**2; return x
def folha(): d = .20; t = T(d); return ru(d, 1600, 9000)*np.exp(-t*20)*(.35+.65*(g.random(len(t)//260+1).repeat(260)[:len(t)] > .5))+.5*som(70+50*np.exp(-t*30))*np.exp(-t*32)
def sobe(d, a, b): t = T(d); u = t/d; return som(a*(b/a)**u)*u**2*.45+ru(d, 500, 6000)*u**3*.5
P = {q: l for q, l in zip(('lia', 'teo'), (-.35, .35))}
amb = np.zeros((N, 2)); poe(0, ru(DUR, 250, 2400), .020, -.4, amb); poe(0, ru(DUR, 180, 1500), .024, .4, amb)
for q, pan in P.items(): # passos: quando o pé que descia encosta
    for m in ('peE', 'peD'):
        y = np.array([k[f'{q}_{m}'][0][1] for k in Q]); dv = np.diff(y, prepend=y[0]); [poe(i, folha(), .22 if Tq[i] < 24 else .13, pan) for i in range(2, len(Q)-1) if dv[i] > .006 and dv[i+1] < .002 and Tq[i] < 215]
for i in range(0, qd(20), 5): poe(i, boom(.22, 90, 50), .20)
for k, c in enumerate(C):
    f, F = c['f'], c['forca']; pan = (c['p'][0][0]/.5625-.5)*.7
    if c['m'] != 'costas': poe(f-6, vento(.24), .22+.18*F, pan)
    poe(f, soco(F), .50+.42*F, pan)
    if F >= 1: poe(f, boom(1.5, 120, 28), .75, pan); poe(f+1, vento(.5), .3, -pan)
f = qd(70); poe(f-5, vento(.3), .4); f = qd(112); poe(f-14, sobe(.45, 700, 180), .22); poe(f-3, vento(.7), .45); f = qd(159); poe(f-26, sobe(.86, 120, 760), .40); poe(f-9, vento(.32), .5)
f = qd(172); t = T(.7); poe(f, ru(.7, 300, 3800)*np.exp(-t*11)*(.3+.7*(g.random(len(t)//700+1).repeat(700)[:len(t)] > .45)), .8, -.2); poe(f+3, ru(2.4, 1400, 8000)*np.exp(-T(2.4)*1.5), .13, .2); poe(qd(183), boom(.6, 90, 40), .5)
f = qd(227); d = DUR-f/30; t = T(d); z = np.minimum(1, t*2.2); poe(f, ru(d, 1500, 11000)*(g.random(len(t)//520+1).repeat(520)[:len(t)] > .62)*z, .30, -.4); poe(f, som(120+30*np.sign(np.sin(t*2*np.pi*60)))*z*.5, .16, -.4); poe(f+3, ru(d, 60, 900)*z, .38, .4); poe(f, sobe(d, 60, 300), .30)
# tambor: corre com a luta, cala na câmera lenta e depois do voo
mus = np.zeros((N, 2)); q = 0.; k = 0
while q < qd(150):
    t = Tq[int(q)]; calmo = 106 < t < 119; forte = k % 8 in (0, 3, 6)
    if not calmo: poe(q, boom(.5 if forte else .2, 105 if forte else 160, 42 if forte else 80), .34 if forte else .13, .12*(-1)**k, mus)
    q += 3.75; k += 1
for a, b in ((27, 105), (120, 150)): i, j = qd(a), qd(b); d = (j-i)/30; t = T(d); poe(i, np.tanh(2.*(som(55+0*t)+.6*som(82.4+0*t)))*(.55+.45*np.sin(2*np.pi*t*4)**2)*np.minimum(1, (d-t)*6)*np.minimum(1, t*6), .10, 0, mus)
env = np.ones(N)
for c in C: i = int(c['f']/30*R); n = int(.22*R); env[i:i+n] = np.minimum(env[i:i+n], (.35+.65*np.linspace(0, 1, n))[:max(0, N-i)])
o += mus*env[:, None]+amb; e = np.zeros_like(o); [e.__setitem__(slice(d, None), e[d:]+o[:-d]*v) for d, v in ((2300, .13), (4900, .08), (8800, .05))]; o = np.tanh((o+e)*.95)*.9; o[-int(.12*R):] *= np.linspace(1, 0, int(.12*R))[:, None]
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); print('som', round(DUR, 2), 'pico', round(float(np.abs(o).max()), 2), 'media', round(float(np.sqrt((o**2).mean())), 3))
