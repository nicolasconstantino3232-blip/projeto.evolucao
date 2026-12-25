"""Som da luta, sintetizado (nada baixado). python som_luta.py saida.wav"""
import numpy as np, sys, wave
R = 44100; N = int(R*13); o = np.zeros((N, 2)); g = np.random.default_rng(1)
def filtra(x, a, b): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/R); return np.fft.irfft(X/(1+(a/np.maximum(f, 1))**4)/(1+(f/b)**4), len(x))
def poe(q, s, v=1., pan=0.): i = int(q/30*R); s = s[:max(0, N-i)]; o[i:i+len(s), 0] += s*v*(1-pan)**.5; o[i:i+len(s), 1] += s*v*(1+pan)**.5
T = lambda d: np.arange(int(d*R))/R; ru = lambda d, a, b: (lambda x: x/np.abs(x).max())(filtra(g.normal(0, 1, int(d*R)), a, b)); som = lambda f: np.sin(2*np.pi*np.cumsum(f)/R)
def boom(d=1.4, f0=95, f1=30): t = T(d); return np.tanh(2.2*(som(f1+(f0-f1)*np.exp(-t*9))*np.exp(-t*3.6)+.55*ru(d, 40, 900)*np.exp(-t*6)))
def estalo(d=.5): t = T(d); return ru(d, 900, 12000)*np.exp(-t*13)*(.4+.6*(g.random(len(t)//400+1).repeat(400)[:len(t)] > .45))
def sobe(d, f0, f1): t = T(d); u = t/d; return som(f0*(f1/f0)**u)*u**2*.5+ru(d, 500, 6000)*u**3*.5
def cristal(n, d=.5):
    x = np.zeros(int((d+.6)*R))
    for _ in range(n): t = T(.45); i = int(g.uniform(0, d)*R); f = g.uniform(1800, 6500); x[i:i+len(t)] += np.sin(2*np.pi*f*t)*np.exp(-t*g.uniform(12, 30))*g.uniform(.2, 1)
    return x/np.abs(x).max()
def sopro(d, a, b): t = T(d); return ru(d, a, b)*np.sin(np.pi*np.clip(t/d, 0, 1))**.7
poe(0, ru(13, 200, 1400), .022); poe(26, sobe(1.25, 120, 900), .30, -.3)
for q in range(30, 64, 5): poe(q, estalo(.18), .16, -.3)
poe(46, estalo(.5), .45, -.3); poe(64, estalo(.8), .8, .1); poe(65, boom(1.1, 130, 38), .75, .3); [poe(q, estalo(.2), .18, .4) for q in (76, 84, 90)]
poe(97, sopro(1.2, 150, 1600), .30, -.3); poe(129, sopro(.45, 200, 3000), .6); poe(137, boom(1.8, 100, 26), 1., .3); poe(138, sopro(1.5, 60, 900), .4, .3)
poe(152, sobe(.6, 500, 1800), .16); poe(171, boom(.5, 150, 50), .6, -.1); poe(171, cristal(46, .5), .42, .2); poe(173, ru(.5, 1500, 7000)*np.exp(-T(.5)*5), .25, .2); poe(204, cristal(70, .25), .55, .3); poe(204, ru(.4, 2000, 11000)*np.exp(-T(.4)*12), .45, .3)
t = T(1.5); poe(208, (som(220+t*0)+som(331+t*0))*.5*np.minimum(t*8, 1)*np.exp(-t*1.2), .16, -.3); [poe(q, boom(.25, 80, 45), .32, .4) for q in (216, 219, 222, 225)]; poe(227, boom(1.2, 160, 40), .95); poe(227, cristal(20, .1), .35); t = T(1.2); poe(227, som(440*np.exp(-t*.5))*np.exp(-t*4), .3)
poe(254, sobe(1.38, 60, 520), .55); poe(254, sopro(1.5, 50, 500), .4)
t = T(1.15); poe(296, np.tanh(3*(som(72+6*np.sin(t*50))+.6*ru(1.15, 100, 3500)))*np.minimum(1, (1.15-t)*4)*np.minimum(1, t*60), .55); poe(296, boom(1.2, 180, 40), .8); poe(300, boom(2.4, 90, 22), 1., .3); poe(304, sopro(2.2, 40, 700), .45, .3)
poe(372, cristal(5, .06), .28, -.2)
e = np.zeros_like(o); [e.__setitem__(slice(d, None), e[d:]+o[:-d]*v) for d, v in ((2600, .16), (5100, .10), (9100, .06))]; o = np.tanh((o+e)*.9)*.86
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes())
