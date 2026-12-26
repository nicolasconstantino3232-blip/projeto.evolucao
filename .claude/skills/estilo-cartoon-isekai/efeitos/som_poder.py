"""Som da luta de poderes, sintetizado e preso aos quadros. python som_poder.py <pontos.json> <saida.wav>"""
import numpy as np, sys, wave, json
D = json.load(open(sys.argv[1])); Q = D; Tq = [q['t'] for q in Q]; R = 44100; DUR = len(Q)/30; N = int(R*DUR); o = np.zeros((N, 2)); g = np.random.default_rng(1)
def filtra(x, a, b): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/R); return np.fft.irfft(X/(1+(a/np.maximum(f, 1))**4)/(1+(f/b)**4), len(x))
def poe(q, s, v=1., pan=0., bus=None): b = o if bus is None else bus; i = max(0, int(q/30*R)); s = s[:max(0, N-i)]; b[i:i+len(s), 0] += s*v*(1-pan)**.5; b[i:i+len(s), 1] += s*v*(1+pan)**.5
T = lambda d: np.arange(int(d*R))/R; ru = lambda d, a, b: (lambda x: x/np.abs(x).max())(filtra(g.normal(0, 1, int(d*R)), a, b)); som = lambda f: np.sin(2*np.pi*np.cumsum(f)/R); qd = lambda t: next(i for i, x in enumerate(Tq) if x >= t-.01)
def boom(d=1.4, f0=95, f1=30): t = T(d); return np.tanh(2.2*(som(f1+(f0-f1)*np.exp(-t*9))*np.exp(-t*3.6)+.55*ru(d, 40, 900)*np.exp(-t*6)))
def soco(f): # estalo de pele, corpo grave e pano
    t = T(.42); return np.tanh(1.8*(som(55+150*np.exp(-t*38))*np.exp(-t*(17-6*min(f, 1.4)))+.75*ru(.42, 700, 6500)*np.exp(-t*46)+.45*ru(.42, 180, 1100)*np.exp(-t*24)))
def vento(d=.26): t = T(d); u = t/d; x = ru(d, 500, 5200)*np.sin(np.pi*u**1.7)**2; return x
def folha(): d = .20; t = T(d); return ru(d, 1600, 9000)*np.exp(-t*20)*(.35+.65*(g.random(len(t)//260+1).repeat(260)[:len(t)] > .5))+.5*som(70+50*np.exp(-t*30))*np.exp(-t*32)
def sobe(d, a, b): t = T(d); u = t/d; return som(a*(b/a)**u)*u**2*.45+ru(d, 500, 6000)*u**3*.5
def zap(d=.55, f=1.): t = T(d); g_ = (g.random(len(t)//160+1).repeat(160)[:len(t)] > .45); return np.tanh(2.4*(ru(d, 900, 12000)*g_*np.exp(-t*7)+.6*np.sign(np.sin(2*np.pi*np.cumsum(95+60*g.random(len(t)//900+1).repeat(900)[:len(t)])/R))*np.exp(-t*9)*g_+som(50+220*np.exp(-t*40))*np.exp(-t*8)))*f
def fuu(d=.4): t = T(d); u = t/d; return ru(d, 120, 1900)*np.sin(np.pi*u**.6)**1.5+.3*ru(d, 1500, 6000)*np.sin(np.pi*u)**3
def estr(d, a=1500, b=11000): t = T(d); return ru(d, a, b)*(g.random(len(t)//420+1).repeat(420)[:len(t)] > .66)
def rampa_(d, a, b): t = T(d)/d; return a+(b-a)*t
amb = np.zeros((N, 2)); poe(0, ru(DUR, 250, 2400), .020, -.4, amb); poe(0, ru(DUR, 180, 1500), .024, .4, amb)
f = qd(17); d = f/30; poe(0, estr(d)*rampa_(d, .1, 1)**2, .30, -.3); poe(0, sobe(d, 120, 900), .28, -.2); poe(0, ru(d, 60, 800)*rampa_(d, .2, .7), .28, .4); poe(f, zap(.8), .85); poe(f, boom(1.3, 130, 34), .7); poe(f+2, ru(.7, 300, 3800)*np.exp(-T(.7)*9), .4, .2)
for a, b, p in ((30, 40, -.1), (37, 47, -.2), (44, 54, -.35)): i, j = qd(a), qd(b); poe(i-2, fuu(.45), .55, .4); poe(j, boom(1.5, 105, 28), .85, p); poe(j, ru(.9, 90, 2600)*np.exp(-T(.9)*5), .5, p); poe(j+2, estr(.8, 1800, 8000)*np.exp(-T(.8)*4), .16, p)
for i in range(qd(28), qd(58), 6): poe(i, ru(.18, 1600, 9000)*np.exp(-T(.18)*22), .20, -.1)
f = qd(72); poe(f-8, sobe(.27, 300, 1400), .3); poe(f, zap(.9), .85, .1); poe(f, boom(1.2, 140, 36), .6, .2); poe(qd(69), fuu(.6), .45, .3); poe(qd(82), boom(.4, 90, 42), .35, -.2)
f = qd(88); poe(f, boom(1.9, 85, 22), 1., .3); d = .9; poe(f, ru(d, 70, 2200)*np.sin(np.pi*T(d)/d)**.7, .65, 0); poe(f+3, estr(1., 900, 5000), .14)
f = qd(107); poe(qd(98), sobe((f-qd(98))/30, 90, 1300), .45); poe(f, boom(2.2, 150, 24), 1.); poe(f, zap(1.), .8, -.3); poe(f, ru(1.2, 80, 3000)*np.exp(-T(1.2)*4), .6, .3); poe(qd(121), boom(.5, 95, 42), .4); poe(qd(121), ru(.7, 900, 7000)*np.exp(-T(.7)*4), .16)
i, j = qd(126), qd(156); d = (j-i)/30; poe(i, sobe(d, 60, 720), .55); poe(i, estr(d)*rampa_(d, .1, 1), .28, -.4); poe(i, ru(d, 60, 1100)*rampa_(d, .1, 1), .40, .4); [poe(k, boom(.3, 75, 45), .15+.35*(k-i)/(j-i)) for k in range(i, j, 7)]
i, j = qd(156), qd(208); d = (j-i)/30; t = T(d); w = rampa_(d, .6, 1); poe(i, boom(1.6, 170, 30), 1.); poe(i, np.tanh(2.2*(ru(d, 60, 2800)+.8*som(62+9*np.sin(t*38)+18*t/d)))*w, .42); poe(i, estr(d, 1400, 12000)*w, .30, -.5); poe(i, som(420+900*(t/d)**2+40*np.sin(t*70))*w**3, .07); [poe(k, zap(.35), .28, -.3) for k in range(i+6, j, 11)]
f = j; poe(f+1, boom(3., 120, 18), 1.); poe(f+1, boom(2.4, 60, 20), .9); poe(f+1, ru(2.6, 50, 3500)*np.exp(-T(2.6)*1.7), .9); poe(f+3, estr(2.2, 1200, 7000)*np.exp(-T(2.2)*1.6), .22); poe(f+4, som(3100+0*T(2.))*np.exp(-T(2.)*2.2), .035)
for a in (221, 220.5): poe(qd(a), boom(.45, 95, 42), .4)
for a, p in ((229, -.2), (237, -.2), (244, .2), (251, .2)): d = .42; t = T(d); poe(qd(a), ru(d, 500, 2600)*np.sin(np.pi*t/d)**2, .07, p)
poe(qd(214), estr(max(.5, DUR-qd(214)/30), 1500, 6000), .05, .3)
o += amb; o[:] = o*.85; dk = np.ones(N); i0 = int(qd(208)/30*R); dk[max(0, i0-int(.10*R)):i0] = .12; o *= dk[:, None]   # meio respiro antes da explosão
e = np.zeros_like(o); [e.__setitem__(slice(d, None), e[d:]+o[:-d]*v) for d, v in ((2300, .14), (4900, .09), (8800, .06))]; o = np.tanh((o+e)*.95)*.9; o[-int(.3*R):] *= np.linspace(1, 0, int(.3*R))[:, None]
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); print('som', round(DUR, 2), 'pico', round(float(np.abs(o).max()), 2), 'media', round(float(np.sqrt((o**2).mean())), 3))
