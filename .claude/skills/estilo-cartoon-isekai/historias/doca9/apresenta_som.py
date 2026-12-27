"""Som da apresentação: narração por cima de música e efeitos sintetizados, tudo preso ao relógio de roteiro_apresenta.py. python apresenta_som.py <saida.wav>
Um tema só atravessa o filme: caixinha de música no porto, nota sozinha no deserto, orquestra grande no voo. O chiado do buraco é a voz abafada de "não fecha"; na tela preta ela volta."""
import numpy as np, sys, os, wave
AQ = os.path.dirname(os.path.abspath(__file__)); from roteiro_apresenta import *
t_ = open(os.path.join(AQ, 'ep1_som.py')).read(); exec(t_[t_.index('import numpy'):t_.index('# ---------- ambiente')].replace('DUR = 606/30', 'DUR = N/30').replace('N = int(R*DUR)', 'NA = int(R*DUR)').replace('(N, 2)', '(NA, 2)').replace('max(0, N-i)', 'max(0, NA-i)'), globals())
P = lambda s, x, v=1., pan=0., bus=None: poe(s*30, x, v, pan, bus)
def nota(f, d, at=.5, co=900): t = T(d); return filtra(sum(((np.cumsum(np.full(len(t), f*(1+k*.0035)))/R+.37*k) % 1)*2-1 for k in (-1, 0, 1.3))/3, 30, co)*np.minimum(1, t/at)*np.minimum(1, (d-t)/min(1.4, d*.4))
def sino(f, d=1.6, k=3.2): t = T(d); return (np.sin(2*np.pi*f*t)+.42*np.sin(2*np.pi*2*f*t)*np.exp(-t*2)+.22*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*5))*np.exp(-t*k)*np.minimum(1, t*300)
def coro(f, d, at=1.2): t = T(d); return filtra(sum(np.sin(2*np.pi*np.cumsum(f*j*(1+.004*np.sin(2*np.pi*(4.6+.3*j)*t+j)))/R)*a for j, a in enumerate((1, .5, .32, .16), 1)), 60, 2600)*np.minimum(1, t/at)*np.minimum(1, (d-t)/min(1.6, d*.4))*.5
def tique(d=.08, a=2500, b=9000): return ru(d, a, b)*np.exp(-T(d)*50)
def gente(d, k): return filtra(ru(d, 260, 1500)*(.45+.55*np.abs(np.interp(np.arange(int(d*R)), np.linspace(0, d*R, int(d*7)), k.random(int(d*7))))), 220, 2200)
def acorde(s, d, F, v, at=1., co=1100): [P(s, nota(f, d, at, co), v, (-.5, .5, -.2, .3, 0)[i % 5], mus) for i, f in enumerate(F)]
D3, F3, FS3, G3, A3, B3, C4, D4, E4, F4, FS4, G4, A4, B4, D5 = 146.8, 174.6, 185., 196., 220., 246.9, 261.6, 293.7, 329.6, 349.2, 370., 392., 440., 493.9, 587.3
MAIOR = [(0, D5), (.9, A4), (1.5, B4), (2.4, FS4), (3.0, G4), (3.9, D4), (4.5, E4), (5.4, FS4)]; MENOR = [(0, D5), (.9, A4), (1.5, 466.2), (2.4, F4), (3.0, G4), (3.9, D4), (4.5, E4), (5.4, D4)]
# ---------- 1. o porto (0 a 8,6): mar, gaivota, buzina, caixinha de música ----------
d = 9.; P(0, ru(d, 120, 1500)*(.55+.45*np.sin(2*np.pi*T(d)/3.1-1))*env(d, [(0, 0), (.8, 1), (8.4, .9), (9, 0)]), .22, -.2, amb); P(0, ru(d, 1200, 6000)*(.35+.65*np.clip(np.sin(2*np.pi*T(d)/3.1-1.6), 0, 1)**2)*env(d, [(0, 0), (.8, 1), (8.4, .9), (9, 0)]), .09, .3, amb); P(0, gente(d, np.random.default_rng(1))*env(d, [(0, 0), (1, .5), (8.2, .8), (9, 0)]), .10, -.5, amb)
def gaivota(p=1.): t = T(.42); return som(p*(1250+520*np.sin(np.pi*np.clip(t/.42, 0, 1))**.6-900*np.clip(t-.24, 0, 1)))*np.sin(np.pi*t/.42)**.5*(1+.4*np.sin(2*np.pi*38*t))
for s, p, v, k in ((.4, -.6, .9, 1.), (.78, -.5, .8, .97), (1.12, -.4, .7, .94), (3.1, .6, .6, 1.08), (3.42, .65, .55, 1.04), (5.9, -.2, .55, .92), (6.3, -.1, .5, .9), (7.5, .7, .45, 1.1)): P(s, gaivota(k), .055*v, p, amb)
t = T(3.4); P(1.2, (som(98+0*t)+.7*som(147.2+0*t)+.35*np.sign(som(98.3+0*t)))*np.sin(np.pi*t/3.4)**.4*.5, .20, .3, amb); [P(s, metal(.8, f, 7), .05, p, amb) for s, f, p in ((2.2, 520, -.6), (4.6, 410, -.4), (6.6, 640, .5))]
[P(.35+k*(8./7.4), sino(f, 1.8, 2.8), .16, -.15+.05*i, mus) for i, (k, f) in enumerate(MAIOR)]; acorde(0., 4.4, (D3, FS3, A3), .085, 1.4, 900); acorde(4.1, 4.7, (G3/2, D3, B3), .085, 1., 900)
# ---------- 2. a noite (8,6 a 16): silêncio, luz sem som, nove clarões, o estrondo que chega atrasado ----------
Z = 8.6; d = 6.; P(Z, ru(d, 120, 900)*(.55+.45*np.sin(2*np.pi*T(d)/3.6))*env(d, [(0, 0), (.4, 1), (1.4, 1), (1.7, .12), (5.4, .2), (6, 0)]), .16, 0, amb); [P(Z+.1+i*.42, np.sin(2*np.pi*4300*T(.12))*np.sign(np.sin(2*np.pi*30*T(.12)))*np.exp(-T(.12)*16), .02, .6, amb) for i in range(4)]
P(Z, nota(D3/2, 7.2, 2., 260), .16, 0, mus); P(Z+1.55, nota(D3/2*1.059, 5.4, 2.4, 420), .10, -.4, mus)
for i, t0 in enumerate((1.55, 2.45, 2.75, 3.25, 3.42, 3.62, 3.78, 3.90, 4.02)): P(Z+t0, sopro(.5, 60, 420, .5), .30 if i == 0 else .16, (-.3, .4, .0)[i % 3]); P(Z+t0, sino((A4, D5, F4)[i % 3]*.5, 2.2, 1.6), .10 if i == 0 else .06, (-.4, .4, 0)[i % 3], mus)
for i, t0 in enumerate((3.5, 4.35, 4.75, 5.1, 5.3, 5.5)): P(Z+t0, boom(2.4, 58, 22), .26+.09*i, (-.4, .4)[i % 2])   # o som corre atrás da luz
d = 2.; P(Z+5.2, ru(d, 30, 380)*env(d, [(0, 0), (1.2, 1), (1.7, .9), (2, 0)]), .85); P(Z+5.4, ru(1.7, 400, 6000)*env(1.7, [(0, 0), (1., .5), (1.35, 1), (1.7, 0)]), .42); P(Z+6.36, boom(2.6, 88, 20), 1.); P(Z+6.36, ru(1.6, 60, 2200)*np.exp(-T(1.6)*2.6), .8)
t = T(3.4); P(Z+7.25, np.sin(2*np.pi*3100*t)*np.exp(-t*1.1)*np.minimum(1, t*4), .035)   # zumbido no ouvido
# ---------- 3. o mar seco (16 a 23): vento, passos, lanterna que range, a melodia sozinha ----------
Z = 16.; d = 8.; P(Z, ru(d, 160, 1100)*(.6+.4*np.sin(2*np.pi*T(d)/4.3))*env(d, [(0, 0), (1.6, 1), (7, 1), (8, 0)]), .28, -.3, amb); P(Z, ru(d, 900, 4200)*(.4+.6*np.sin(2*np.pi*T(d)/2.7)**2)*env(d, [(0, 0), (2, .8), (7, .8), (8, 0)]), .07, .4, amb)
pas = .24*3.1416/(1.5708*.52)*1.0; [P(Z+.7+i*.462, ru(.13, 500, 5200)*np.exp(-T(.13)*30)+.5*passo(60)[:len(T(.13))], .15, .1+.15*(i % 2)) for i in range(14)]; [P(Z+.95+i*.33, ru(.10, 700, 6000)*np.exp(-T(.10)*36), .07, .45) for i in range(18)]
for s in (1.1, 3.0, 4.9, 6.2): t = T(.5); P(Z+s, som(820+90*np.sin(np.pi*t/.5))*np.sin(np.pi*t/.5)*(.6+.4*np.sign(som(27+0*t))), .022, -.1)
[P(Z+s, metal(1.8, f, 2.6), .045, p, amb) for s, f, p in ((2.4, 74, -.5), (5.4, 88, -.4))]   # o casco do navio geme
[P(Z+1.0+k*.98, sino(f*.5, 2.4, 1.9), .12, 0, mus) for k, f in MENOR[:6]]; P(Z+.6, nota(D3/2, 7., 2.2, 300), .10, 0, mus)
# ---------- 4. a obra (23 a 33,5): martelo vira ritmo, a cidade cresce, o teto fecha ----------
Z = 23.; rg_ = np.random.default_rng(5); s = .45
while s < 6.6: k = s/6.6; P(Z+s, metal(.7, rg_.uniform(170, 560), 9), .10+.10*k, rg_.uniform(-.7, .7)); rg_.random() < .6 and P(Z+s+.02, boom(.6, 120, 46), .16+.16*k, rg_.uniform(-.4, .4)); s += .46-.26*k
for i in range(17): P(Z+.6+i*.40, boom(.45, 105, 44), (.34 if i % 4 == 0 else .15)*(.6+.4*i/16), 0, mus); P(Z+.8+i*.40, tique(), .05, .4 if i % 2 else -.4, mus)
acorde(Z+.2, 3.6, (D3/2, D3, F3), .10, .8); acorde(Z+3.5, 3.4, (A3/2, C4/2, F3, A3), .11, .7, 1300); acorde(Z+6.6, 4.1, (D3/2, A3/2, D3, F3, A3), .11, .8, 1000)
for s in (3.25, 6.55): P(Z+s-.5, sopro(1., 80, 1500), .42, -.3); P(Z+s-.1, metal(.9, 150, 6), .16)   # o contêiner passa rente
for i, s in enumerate((6.55, 7.35, 8.15, 8.95)): P(Z+s, boom(1.8, 84, 25), .55+.10*i); P(Z+s, metal(1.8, 118-9*i, 2.8), .44+.06*i, (-.3, .3)[i % 2]); P(Z+s+.06, metal(1.8, 121-9*i, 2.8), .30, (.4, -.4)[i % 2])
P(Z+9.6, ru(1.2, 40, 300)*np.exp(-T(1.2)*3), .4); P(Z+7.4, gente(3.4, np.random.default_rng(4))*env(3.4, [(0, 0), (1.6, .8), (3, .7), (3.4, 0)]), .14, 0, amb)
# ---------- 5. quem tem poder (33,5 a 43) ----------
Z = 33.5; d = 9.9; [P(Z, gente(d, np.random.default_rng(i))*env(d, [(0, 0), (.4, 1), (9.2, 1), (9.9, 0)]), .17, p, amb) for i, p in ((2, -.7), (3, .7))]; P(Z, ru(d, 45, 260)*env(d, [(0, 0), (.4, 1), (9.4, 1), (9.9, 0)]), .16, 0, amb)
for s, F in ((0., (D3/2, D3, A3)), (3.15, (F3/2, C4/2, F3, C4)), (6.3, (G3/2, D3, G3, 233.1))): acorde(Z+s, 3.5, F, .085, .5, 1200); P(Z+s, boom(1.4, 88, 34), .42, 0, mus)
P(Z+.35, sopro(.55, 90, 1500, .5), .55, .2); P(Z+.55, ru(2.6, 70, 620)*(.7+.3*(ru(2.6, 6, 22)))*env(2.6, [(0, 0), (.3, 1), (2.3, .9), (2.6, 0)]), .30, .2); P(Z+.7, estr(2.3, 900, 7000, .9), .10, .2)
P(Z+3.15+.28, zap(.9), .55, 0); [P(Z+3.15+s, zap(.5), .26, p) for s, p in ((.95, -.3), (1.45, .3), (1.95, -.1), (2.5, .3))]; t = T(2.8); P(Z+3.4, np.tanh(3*som(58+0*t)+som(116+0*t))*(.5+.5*(rg_.random(len(t)//900+1).repeat(900)[:len(t)]))*env(2.8, [(0, 0), (.3, 1), (2.5, .9), (2.8, 0)]), .07)
t = T(3.1); P(Z+6.45, (som(46+22*np.minimum(1, t/2))+.5*som(92.6+44*np.minimum(1, t/2)))*(.6+.4*np.sin(2*np.pi*7*t))*env(3.1, [(0, 0), (.6, 1), (2.8, .9), (3.1, 0)]), .34); [P(Z+6.3+s, metal(1.4, f, 4), v, p) for s, f, v, p in ((.35, 92, .34, -.1), (.8, 128, .22, .3), (1.3, 105, .24, -.3), (1.9, 84, .30, 0))]; [P(Z+6.6+i*.22, metal(.35, 520+70*i, 18), .06, -.6+.15*i) for i in range(8)]
# ---------- 6. o preço (43 a 49,9): a pele estala, o fogo ilumina a parede de gente ----------
Z = 43.; d = 7.1; P(Z, ru(d, 60, 420)*env(d, [(0, 0), (.5, .7), (6.4, .8), (7.1, 0)]), .16, 0, amb); P(Z, nota(D3/2, 7., 1.2, 360), .16, 0, mus); P(Z+4.2, coro(D3, 2.8, .9), .20, -.3, mus); P(Z+4.2, coro(F3, 2.8, .9), .16, .3, mus); P(Z+4.5, coro(A3*1.005, 2.5, .9), .12, 0, mus)
for i in range(26): P(Z+1.9+2.3*(i/26)**.8, ru(.05, 1800, 9000)*np.exp(-T(.05)*90)+.4*metal(.05, 900+60*i, 60), .10+.05*rg_.random(), rg_.uniform(-.3, .5))
for s in (.3, .62, 1.5, 1.82, 2.7, 3.02, 3.9, 4.22): P(Z+s, boom(.35, 72, 38), .34, 0)   # coração
P(Z+4.4, sopro(.7, 90, 1700, .5), .5, -.1); P(Z+4.6, ru(2.3, 70, 620)*env(2.3, [(0, 0), (.3, 1), (2., .8), (2.3, 0)]), .24, -.1); P(Z+5.1, boom(2., 66, 24), .7); [P(Z+5.15+i*.33, metal(1.5, 96+17*i, 3.4), .15, (-.5, .5, -.2, .3)[i]) for i in range(4)]
# ---------- 7. o voo (49,9 a 66,4): o tema inteiro, grande ----------
Z = 49.9; d = 16.8; P(Z, ru(d, 180, 1300)*env(d, [(0, 0), (.4, 1), (4, .8), (8, .35), (13, .2), (16.8, .1)]), .26, -.4, amb); P(Z, ru(d, 45, 260)*env(d, [(0, .2), (5, .7), (9, 1), (14, .7), (16.8, .5)]), .22, 0, amb); [P(Z, gente(d, np.random.default_rng(6+i))*env(d, [(0, 0), (6, .10), (10, .45), (14, .2), (16.8, .1)]), .22, p, amb) for i, p in enumerate((-.7, .7))]
P(Z-.05, sopro(1.6, 60, 900, .6), .5); P(Z+.05, boom(2.6, 74, 24), .85, 0, mus)
for i, (k, f) in enumerate(MENOR): s = Z+.7+k*1.02; [P(s, nota(f*m, 1.5 if i < 7 else 2.6, .08, 1900), v, p, mus) for m, v, p in ((.5, .13, -.3), (1., .07, .3), (.25, .11, 0))]; P(s, sino(f, 2., 2.4), .06, .2, mus)
for s, F in ((0., (D3/2, D3, A3)), (2.4, (233.1/2, F3, D4)), (4.6, (F3/2, C4, F3)), (6.6, (D3/2, D3, F3, A3)), (9.6, (G3/2, D3, 233.1)), (12.4, (D3/2, A3))): acorde(Z+s, 3.2 if s < 9 else 4.2, F, .10 if s < 9 else .088, .5, 1500 if s < 9 else 900)
for i in range(10): P(Z+.7+i*.82, boom(1., 92, 34), (.52 if i % 2 == 0 else .28), 0, mus)
P(Z+.75, estr(1.5, 1800, 12000, .6)*env(1.5, [(0, .3), (.3, 1), (1.2, .9), (1.5, 0)]), .22, -.1); P(Z+1.9, metal(1.6, 180, 3), .20)   # o título é soldado
P(Z+7.6, sopro(1.7, 120, 2000), .42, .2); [P(Z+s, metal(.8, f, 7), .05, p, amb) for s, f, p in ((7.9, 520, -.6), (8.8, 410, .5), (9.9, 640, .7), (10.7, 380, -.4), (12., 560, .2), (13.1, 450, -.7), (14., 610, .6))]
t = T(3.2); P(Z+5.4, (np.sin(2*np.pi*87*t)+.6*np.sin(2*np.pi*131*t)+.3*np.sign(np.sin(2*np.pi*87*t)))*np.sin(np.pi*t/3.2)**.6*.5, .10, .3, amb); d = 6.4; P(Z+10.4, estr(d, 1800, 11000)*env(d, [(0, .02), (4., .4), (6.4, .8)]), .20, -.2); P(Z+10.4, ru(d, 80, 420)*env(d, [(0, 0), (4, .4), (6.4, .7)]), .14)
# ---------- 8. a solda (66,4 a 76,4) ----------
Z = 66.4; d = 2.5; P(Z, estr(d, 1600, 12000, .5)*env(d, [(0, 1), (2.15, .9), (2.35, .1), (2.5, 0)]), .26, -.25); P(Z, ru(d, 90, 700)*env(d, [(0, .8), (2.2, .8), (2.5, 0)]), .22, -.1); P(Z+2.42, sopro(.35, 200, 2400), .16); P(Z, ru(10., 60, 300)*env(10., [(0, .5), (9.4, .5), (10, 0)]), .13, 0, amb)
SIL = [(.05, .30, (420, 1250, 2500), 1.), (.40, .24, (480, 1900, 2600), 1.18), (.68, .40, (760, 1250, 2550), .92)]
def chiado(v, p, s0, claro=0.): d = 1.2; s = fala(SIL, d); s = filtra(s, 300, 1500+900*claro)*(.55+.45*(ru(d, 6, 26) > -.1))+(.35-.2*claro)*ru(d, 1800, 7000)*env(d, [(0, .3), (.4, 1), (1.2, .2)]); P(s0, s, v*.30, p); P(s0+.13, s, v*.10, -p)
chiado(.55, -.5, Z+3.32); chiado(.40, -.5, Z+4.45); chiado(.25, -.5, Z+6.3)
t = T(9.); P(Z, (som(523+3*np.sin(t*5))+.6*som(784+4*np.sin(t*4)))*env(9., [(0, .3), (2.4, 1), (5.5, .8), (7.75, .5), (7.82, 0), (9, 0)]), .018, -.6)
P(Z+2.9, passo(60), .16, .4); t = T(.22); [P(Z+q, np.sign(som(330+120*np.sin(t*30)))*np.exp(-t*16)*.6+metal(.22, 900, 30), .06, .5) for q in (4.5, 4.68)]
P(Z+5.12, sopro(.3, 300, 2600), .15); [P(Z+q, passo(), .20) for q in (5.6, 5.95, 6.35, 7.15, 7.4)]; P(Z+6.3, metal(.7, 260, 8), .26, .4); P(Z+6.45, sopro(.9, 150, 1800), .20, .2); P(Z+7.5, sopro(.32, 150, 2600), .40)
P(Z+7.8, boom(1.6, 120, 34), .95, -.2); P(Z+7.8, metal(1.8, 172, 3.2), .85, -.25); P(Z+7.82, metal(1.2, 415, 6), .40, .2); d = 1.7; P(Z+8.05, estr(d, 1800, 12000, .5)*env(d, [(0, .4), (.3, 1), (1.7, .2)]), .30, -.2); P(Z+8.05, sopro(d, 90, 900), .30, -.2)
P(Z+.2, nota(D3/2, 7.4, 1.6, 300), .08, 0, mus); P(Z+2.6, coro(A3*.5, 4.6, 1.6), .07, .2, mus)
# ---------- 9. tela preta: a voz do outro lado da chapa ----------
Z = 76.4; P(Z+.05, boom(2., 60, 22), .5); [(P(s, metal(.7, 150, 7), .50, p), P(s, boom(.5, 130, 50), .55, p)) for s, p in zip(TOC, (-.15, .1, 0))]; chiado(1.1, 0., 77.72, .6); P(FECHO[0], nota(D3/2, 1.7, .5, 500), .16, 0, mus); P(FECHO[0], sino(D4, 1.8, 2.2), .10, 0, mus)
# ---------- narração e mistura ----------
voz = np.zeros(NA)
for k, s, _ in FALAS:
    w = wave.open(os.path.join(AQ, 'voz', k+'.wav')); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)/32768; r_ = w.getframerate(); n = int(len(x)/r_*R); x = np.interp(np.arange(n)/R, np.arange(len(x))/r_, x); x = filtra(x, 75, 14000); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1/R); x = np.fft.irfft(X*(1+.45*np.exp(-((f-150)/90)**2)+.35*np.exp(-((f-3400)/1500)**2)), n)
    e_ = np.sqrt(np.maximum(filtra(x*x, 0, 9), 1e-7)); x = x/np.percentile(e_, 92)*.16; x = np.tanh(x*(np.maximum(e_/np.percentile(e_, 92), .12)**-.28)*1.15); i = int(s*R); voz[i:i+n] += x[:max(0, NA-i)]
e_ = np.clip(np.sqrt(np.maximum(filtra(voz*voz, 0, 3), 0))/.10, 0, 1); cama = (amb+mus)*(1-.62*e_)[:, None]+o*(1-.56*e_)[:, None]; nc = np.sqrt(np.maximum(filtra((cama.mean(1))**2, 0, 3), 1e-9)); cama = cama*(1-e_*(1-np.minimum(1, .060/np.maximum(nc, 1e-5))))[:, None]; ec = np.zeros_like(cama); [ec.__setitem__(slice(d_, None), ec[d_:]+cama[:-d_]*v) for d_, v in ((2300, .11), (4900, .08), (9400, .06), (15800, .035))]
sala = np.zeros(NA); [sala.__setitem__(slice(d_, None), sala[d_:]+voz[:-d_]*v) for d_, v in ((1300, .07), (2900, .05), (5200, .035), (8800, .02))]; cama = np.tanh((cama+ec)*1.1)*.72; o = np.tanh((cama+(voz*1.55+sala)[:, None])*1.05)*.92
o[-int(.25*R):] *= np.linspace(1, 0, int(.25*R))[:, None]; w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes())
db = lambda x: round(20*np.log10(max(1e-6, float(np.sqrt((x**2).mean())))), 1); print('som', round(DUR, 1), 'pico', round(float(np.abs(o).max()), 2)); print('voz acima da cama (dB):', {k: round(db(voz[int(s*R):int((s+2)*R)]*1.55)-db(cama[int(s*R):int((s+2)*R)].mean(1)), 1) for k, s, _ in FALAS}); print('cama por segundo', [db(cama[i*R:(i+1)*R]) for i in range(int(DUR))])
