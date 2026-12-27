"""Som dos 20 s de abertura do episódio 1, todo sintetizado e preso aos quadros (30 por segundo). python ep1_som.py <saida.wav>
Pista da história: o chiado que sai do buraco é uma voz abafada em três sílabas, "não fe-cha", a mesma que volta limpa no fim do episódio."""
import numpy as np, sys, wave
R = 44100; DUR = 606/30; N = int(R*DUR); o = np.zeros((N, 2)); mus = np.zeros((N, 2)); amb = np.zeros((N, 2)); g = np.random.default_rng(9)
def filtra(x, a, b): X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/R); return np.fft.irfft(X/(1+(a/np.maximum(f, 1))**4)/(1+(f/b)**4), len(x))
def poe(q, s, v=1., pan=0., bus=None): b = o if bus is None else bus; i = max(0, int(q/30*R)); s = s[:max(0, N-i)]; b[i:i+len(s), 0] += s*v*(1-pan)**.5; b[i:i+len(s), 1] += s*v*(1+pan)**.5
T = lambda d: np.arange(int(d*R))/R; ru = lambda d, a, b: (lambda x: x/np.abs(x).max())(filtra(g.normal(0, 1, int(d*R)), a, b)); som = lambda f: np.sin(2*np.pi*np.cumsum(f)/R)
def env(d, P): return np.interp(T(d), [p[0] for p in P], [p[1] for p in P])
def boom(d=1.4, f0=95, f1=30): t = T(d); return np.tanh(2.2*(som(f1+(f0-f1)*np.exp(-t*9))*np.exp(-t*3.6)+.55*ru(d, 40, 900)*np.exp(-t*6)))
def metal(d=.9, f=310, k=6.): t = T(d); return sum(a*np.sin(2*np.pi*f*m*t+i)*np.exp(-t*k*(1+.35*i)) for i, (m, a) in enumerate(((1, 1), (1.52, .8), (2.31, .7), (2.94, .5), (4.17, .4), (5.43, .3))))/3+.5*ru(d, 1500, 9000)*np.exp(-t*50)
def sopro(d, a, b, p=.7): return ru(d, a, b)*np.sin(np.pi*np.clip(T(d)/d, 0, 1))**p
def estr(d, a=1500, b=11000, c=.66): t = T(d); return ru(d, a, b)*(g.random(len(t)//420+1).repeat(420)[:len(t)] > c)
def zap(d=.55): t = T(d); g_ = (g.random(len(t)//160+1).repeat(160)[:len(t)] > .45); return np.tanh(2.4*(ru(d, 900, 12000)*g_*np.exp(-t*7)+.6*np.sign(np.sin(2*np.pi*np.cumsum(95+60*g.random(len(t)//900+1).repeat(900)[:len(t)])/R))*np.exp(-t*9)*g_+som(50+220*np.exp(-t*40))*np.exp(-t*8)))
def passo(f=140): t = T(.16); return (som(60+f*np.exp(-t*50))*np.exp(-t*26)+.5*ru(.16, 900, 6000)*np.exp(-t*60))
def fala(silabas, d, base=210):
    """voz sem palavra clara: pulso de garganta passado em três ressonâncias que mudam por sílaba"""
    s = np.zeros(int(d*R))
    for t0, dur, (f1, f2, f3), mel in silabas:
        n = int(dur*R); t = np.arange(n)/R; f0 = base*mel*(1+.03*np.sin(t*34))*(1.08-.16*t/dur); fase = np.cumsum(f0)/R % 1; x = (1-2*fase)*.7+.12*g.normal(0, 1, n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1/R)
        H = sum(a/(1+((f-c)/w)**2) for c, w, a in ((f1, 90, 1.), (f2, 120, .7), (f3, 190, .35))); y = np.fft.irfft(X*H, n)*np.minimum(1, np.minimum(t*22, (dur-t)*12)); i = int(t0*R); s[i:i+n] += (y/np.abs(y).max())[:len(s)-i]
    return s
# ---------- ambiente: vento lá em cima, cidade embaixo ----------
poe(0, ru(DUR, 180, 1300)*env(DUR, [(0, 1), (2.6, .8), (4.5, .35), (8.4, .22), (13.6, .2), (14.2, .8), (16.4, .7), (17.4, .1), (DUR, .1)]), .26, -.4, amb); poe(0, ru(DUR, 400, 3800)*env(DUR, [(0, .5), (2.4, .7), (4.2, .2), (13.7, .1), (14.3, .7), (16.6, .5), (17.3, .05), (DUR, .05)]), .16, .5, amb)
poe(0, ru(DUR, 45, 260)*env(DUR, [(0, .15), (3, .6), (5, 1), (8.4, .55), (13.6, .6), (15, .9), (DUR, .9)]), .30, 0, amb)
gente = lambda d, k: filtra(ru(d, 260, 1500)*(.45+.55*np.abs(np.interp(np.arange(int(d*R)), np.linspace(0, d*R, int(d*7)), k.random(int(d*7))))), 220, 2200)
[poe(0, gente(DUR, np.random.default_rng(i))*env(DUR, [(0, 0), (3, .10), (5, .35), (8.4, .10), (14, .2), (16.6, .5), (17.3, 1), (19.2, 1), (19.6, .25), (DUR, .2)]), .24, p, amb) for i, p in ((1, -.7), (2, .7), (3, .1))]
for q, f, p in ((66, 520, -.6), (92, 410, .5), (118, 640, .7), (131, 380, -.4), (150, 560, .2), (176, 450, -.7), (205, 610, .6), (432, 500, .7), (455, 420, -.6), (530, 690, .7), (548, 640, .75)): poe(q, metal(.8, f, 7), .055, p, amb)   # marteladas ao longe
t = T(3.2); poe(38, (np.sin(2*np.pi*87*t)+.6*np.sin(2*np.pi*131*t)+.3*np.sign(np.sin(2*np.pi*87*t)))*np.sin(np.pi*t/3.2)**.6*.5, .17, .3, amb)   # buzina de navio
# ---------- música: cresce com a cidade, some para a solda, corre com o mergulho ----------
def nota(f, d, at=.5, co=900): t = T(d); return filtra(sum(((np.cumsum(np.full(len(t), f*(1+k*.0035)))/R) % 1)*2-1 for k in (-1, 0, 1.3))/3, 30, co)*np.minimum(1, t/at)*np.minimum(1, (d-t)/min(1., d*.4))
for q, d, L in ((0, 4.6, (73.4, 110, 146.8)), (128, 4.4, (58.3, 116.5, 174.6, 233.1)), (252, 3.4, (73.4, 110)), (345, 2.6, (65.4, 98, 130.8))): [poe(q, nota(f, d, 1.3 if q == 0 else .6, 700 if q >= 252 else 1300), (.15 if q < 200 else .07), (-.5, .5, -.2, .3)[i], mus) for i, f in enumerate(L)]
for q in (0, 60, 120, 180): poe(q, boom(2., 70, 28), .30+.10*q/60, 0, mus)
poe(6, sopro(4.2, 60, 700, 1.4), .32, 0, mus)
BPM = 7.5   # colcheias a cada 7,5 quadros no mergulho
for i in range(12): q = 422+i*BPM; poe(q, boom(.5, 120, 44), (.42 if i % 4 == 0 else .20), 0, mus); poe(q+BPM/2, ru(.09, 3500, 12000)*np.exp(-T(.09)*45), .09, .4 if i % 2 else -.4, mus); i % 2 == 0 and poe(q, metal(.35, 880, 16), .06, .5, mus)
for q, L in ((420, (73.4, 146.8, 220)), (450, (87.3, 174.6, 261.6)), (480, (98, 196, 293.7)), (501, (110, 220, 329.6))): [poe(q, nota(f, 1.15, .05, 2200), .10, (-.4, .4, 0)[i], mus) for i, f in enumerate(L)]
for q, f in ((516, 293.7), (524, 349.2), (531, 440), (539, 392), (546, 349.2), (554, 440), (561, 523.3), (568, 440)): t = T(.5); poe(q, (som(f+0*t)+.4*som(2*f+0*t)+.2*som(3.01*f+0*t))*np.exp(-t*7), .055, .35, mus)   # caixinha de música do mercado
# ---------- cena 1: drone ----------
poe(0, sopro(1.6, 120, 1600), .34, -.3); poe(66, sopro(1.3, 120, 2200), .55, .2)   # nuvem · passa rente à borda do teto
poe(150, sopro(1.5, 70, 900), .55, .3); t = T(1.4); poe(152, (.5*som(196+6*np.sin(t*40))+.5*som(98+0*t))*np.sin(np.pi*t/1.4)*.5, .16, .3); [poe(158+i*7, metal(.4, 240+30*i, 14), .08, .4-.25*i) for i in range(4)]   # o bonde atravessa
d = 3.; poe(196, estr(d, 1800, 11000)*env(d, [(0, .05), (1.9, .55), (3., 1)]), .22, -.2); poe(196, ru(d, 80, 420)*env(d, [(0, 0), (2, .5), (3, .8)]), .16)
# ---------- cena 2: solda, chiado, dá de ombros, chapa ----------
d = 1.2; poe(252, estr(d, 1600, 12000, .5)*env(d, [(0, 1), (.85, .9), (1.1, .1), (1.2, 0)]), .34, -.25); poe(252, ru(d, 90, 700)*env(d, [(0, .8), (.95, .8), (1.2, 0)]), .26, -.1); poe(286, sopro(.35, 200, 2400), .16)
SIL = [(.05, .30, (420, 1250, 2500), 1.), (.40, .24, (480, 1900, 2600), 1.18), (.68, .40, (760, 1250, 2550), .92)]
for q, v, p in ((290, .5, -.5), (324, .32, -.5)): d = 1.2; s = fala(SIL, d); s = filtra(s, 300, 1500)*(.55+.45*(ru(d, 6, 26) > -.1))+.35*ru(d, 1800, 7000)*env(d, [(0, .3), (.4, 1), (1.2, .2)]); poe(q, s, v*.30, p); poe(q+4, s, v*.10, .5)
t = T(5.); poe(252, (som(523+3*np.sin(t*5))+.6*som(784+4*np.sin(t*4)))*env(5., [(0, .4), (1.2, 1), (3., .8), (4.35, .5), (4.44, 0), (5, 0)]), .020, -.6)   # o azul canta baixinho e cala quando fecha
poe(300, passo(60), .18, .4); t = T(.22); [poe(q, np.sign(som(330+120*np.sin(t*30)))*np.exp(-t*16)*.6+metal(.22, 900, 30), .07, .5) for q in (318, 323)]   # o cachorro
poe(329, sopro(.3, 300, 2600), .15); [poe(q, passo(), .22) for q in (339, 344, 366, 371, 377)]; poe(348, metal(.7, 260, 8), .28, .4); poe(352, sopro(.7, 150, 1800), .20, .2); poe(376, sopro(.32, 150, 2600), .40)
poe(386, boom(1.6, 120, 34), .95, -.2); poe(386, metal(1.6, 172, 3.4), .85, -.25); poe(386.5, metal(1.2, 415, 6), .40, .2); [poe(391+i*3, metal(.35, 700+90*i, 18), .06, .4) for i in range(4)]
d = .75; poe(391, estr(d, 1800, 12000, .5)*env(d, [(0, .4), (.3, 1), (.75, 0)]), .34, -.2); poe(391, sopro(d, 90, 900), .36, -.2)
# ---------- cena 3: mergulho ----------
poe(409, metal(.35, 980, 14), .30); [poe(q, passo(180), .34) for q in (410, 414)]; [poe(q, np.sign(som(300+140*np.sin(T(.16)*30)))*np.exp(-T(.16)*18)*.5, .10, -.5) for q in (420, 425, 431)]
poe(418, sopro(.9, 100, 1500), .60); d = 2.05; t = T(d); zi = (.5+.5*np.sign(np.sin(2*np.pi*np.cumsum(60+70*t/d)/R)))*ru(d, 1400, 7000); poe(419, zi*env(d, [(0, .2), (.5, .8), (1.85, 1), (2.05, 0)]), .22, .1); poe(419, som(310+240*t/d+8*np.sin(t*60))*env(d, [(0, .1), (1.9, .6), (2.05, 0)]), .06, .1); poe(420, estr(d, 2400, 12000)*env(d, [(0, .3), (2, 1)]), .10, .2)
for q, p in ((436, .7), (447, -.7), (459, .6), (468, -.6)): poe(q-4, sopro(.36, 130, 1500), .42, p)   # torre passando rente
poe(481, boom(.8, 130, 46), .65); poe(481, metal(.9, 190, 7), .55); [poe(q, passo(200), .50, .1) for q in (484.5, 488, 491.5)]; [poe(q, metal(.3, 230, 16), .22, -.1) for q in (484.5, 488, 491.5)]; poe(494, metal(.6, 210, 9), .30); poe(496, sopro(.6, 120, 2000), .55)
[poe(499+i*2, ru(.12, 500, 5000)*np.exp(-T(.12)*26), .30, -.4+.2*i) for i in range(5)]   # bandeirinhas
d = .55; t = T(d); poe(496, zi[-len(t):]*env(d, [(0, .4), (.5, 1), (.55, 0)]), .20)
# ---------- cena 4: mercado ----------
poe(516, sopro(.35, 150, 2200), .40); poe(525, boom(1., 140, 44), .85); poe(525, metal(1.1, 150, 5), .70); poe(526, ru(.4, 1500, 9000)*np.exp(-T(.4)*10), .22, .3); t = T(.6); poe(527, som(240+90*np.sin(t*24)*np.exp(-t*5))*np.exp(-t*6), .08)   # o teto afunda e a mola range
poe(536, sopro(.24, 300, 3000), .22); d = .8; poe(542, ru(d, 350, 5000)*np.exp(-T(d)*8)*(.5+.5*(g.random(len(T(d))//500+1).repeat(500)[:len(T(d))] > .3)), .60); poe(542, boom(.4, 190, 70), .40); [poe(549+i*3.4, som(900+500*i-300*T(.08)/.08)*np.exp(-T(.08)*40), .07, .5-.3*i) for i in range(4)]
poe(550, estr(.35, 2500, 12000), .16, .4); poe(557, zap(.9), .75, .35); poe(557, boom(1., 150, 40), .5, .3); t = T(.75); poe(560, np.tanh(3*som(56+44*np.minimum(1, t*2.4)))*env(.75, [(0, 0), (.3, .7), (.6, .7), (.75, .0)]), .16, .5)   # a máquina pega
[poe(552+i*8, metal(.5, 330+60*i, 10), .07, .1) for i in range(3)]   # sucata da Magna girando
d = (606-577)/30; t = T(d); s = np.tanh(2.6*(som(330+260*np.minimum(1, t/.55)**.7)+.55*som(165+130*np.minimum(1, t/.55)**.7)))*np.minimum(1, t*7); s = filtra(s, 180, 3200); poe(577, s, .34, -.1); [poe(577+a, s, v, p) for a, v, p in ((5, .13, .8), (10, .09, -.8))]; poe(577, boom(1.2, 90, 26), .9); poe(590, boom(.9, 75, 25), .8); poe(603, boom(.5, 75, 25), .5)
[poe(587.5+q_, metal(.7, f_, 7), v_, p_) for q_, f_, v_, p_ in ((0, 280, .26, -.15), (1.6, 410, .20, .1), (2.6, 345, .15, .0), (4.4, 520, .10, .2))]   # Magna solta as chapas
du = np.ones(N); [du.__setitem__(slice(int(a/30*R), int(b/30*R)), np.minimum(du[int(a/30*R):int(b/30*R)], v)) for a, b, v in ((288, 322, .45), (386, 398, .5), (577, 606, .35))]; du = filtra(np.r_[np.ones(R)*du[0], du, np.ones(R)*du[-1]], 0, 5)[R:R+N]
o = o+(amb+mus)*du[:, None]; e = np.zeros_like(o); [e.__setitem__(slice(d_, None), e[d_:]+o[:-d_]*v) for d_, v in ((2300, .11), (4900, .08), (9400, .06), (15800, .035))]; o = np.tanh((o+e)*1.15)*.74
o[:int(.12*R)] *= np.linspace(0, 1, int(.12*R))[:, None]; o[-int(.10*R):] *= np.linspace(1, 0, int(.10*R))[:, None]
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); print('som', DUR, 'pico', round(float(np.abs(o).max()), 2), 'rms por segundo', [round(float(np.sqrt((o[i*R:(i+1)*R]**2).mean())), 3) for i in range(20)])
