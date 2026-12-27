"""Som da apresentação: narração por cima de música e efeitos sintetizados, tudo preso ao relógio de roteiro_apresenta.py. python apresenta_som.py <saida.wav>
Um tema só atravessa o filme: caixinha de música no porto, nota sozinha no deserto, orquestra grande no voo. A cena do Téo não tem fala: toc… toc-toc é o ritmo dele, a parede devolve o mesmo ritmo, e na tela preta ele volta."""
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
# ---------- 1. o porto (0 a 9,4): mar, gaivota, apito do navio que chega, caixinha de música ----------
d = 9.9; P(0, ru(d, 120, 1500)*(.55+.45*np.sin(2*np.pi*T(d)/3.1-1))*env(d, [(0, 0), (.8, 1), (9.2, .9), (9.9, 0)]), .22, -.2, amb); P(0, ru(d, 1200, 6000)*(.35+.65*np.clip(np.sin(2*np.pi*T(d)/3.1-1.6), 0, 1)**2)*env(d, [(0, 0), (.8, 1), (9.2, .9), (9.9, 0)]), .09, .3, amb); P(0, gente(d, np.random.default_rng(1))*env(d, [(0, 0), (1, .5), (9., .8), (9.9, 0)]), .10, -.5, amb)
def gaivota(p=1.): t = T(.42); return som(p*(1250+520*np.sin(np.pi*np.clip(t/.42, 0, 1))**.6-900*np.clip(t-.24, 0, 1)))*np.sin(np.pi*t/.42)**.5*(1+.4*np.sin(2*np.pi*38*t))
for s, p, v, k in ((.4, -.6, .9, 1.), (.78, -.5, .8, .97), (1.12, -.4, .7, .94), (2.3, .6, .6, 1.08), (6.6, .65, .55, 1.04), (6.95, -.2, .55, .92), (8.1, .7, .45, 1.1)): P(s, gaivota(k), .055*v, p, amb)
def risada(v, p, s0): # riso de criança: "ah" curtinho que cai de tom
    for i in range(5): t = T(.13); f = 430-26*i+30*np.sin(np.pi*t/.13); P(s0+i*.165, filtra(np.tanh(2*som(f+0*t))*.6+.3*ru(.13, 900, 3000), 380, 2900)*np.sin(np.pi*np.clip(t/.13, 0, 1))**.7, v*(1-.12*i), p)
risada(.10, 0., .75)
t = T(3.6); P(2.85, (som(98+0*t)+.7*som(147.2+0*t)+.35*np.sign(som(98.3+0*t)))*np.minimum(1, t/.25)*np.minimum(1, (3.6-t)/.9)*.5, .34, .35, amb); [P(s, metal(.8, f, 7), .05, p, amb) for s, f, p in ((4.2, 520, -.6), (6.2, 410, -.4), (7.9, 640, .5))]; P(3.4, ru(6., 200, 2600)*(.6+.4*np.sin(2*np.pi*T(6.)/.9))*env(6., [(0, 0), (1.5, .6), (5.5, 1), (6, 0)]), .10, .4, amb)   # água na proa
[P(.35+k*(8.6/7.4), sino(f, 1.8, 2.8), .16, -.15+.05*i, mus) for i, (k, f) in enumerate(MAIOR)]; acorde(0., 4.8, (D3, FS3, A3), .085, 1.4, 900); acorde(4.5, 5.0, (G3/2, D3, B3), .085, 1., 900)
# ---------- 2. a noite (9,4 a 17,9): silêncio, luz sem som, nove clarões, o estrondo que chega atrasado ----------
Z = 9.4; BT = (10.75, 11.55, 12.25, 12.75, 13.30, 13.75, 14.10, 14.40, 14.65); d = 6.4; P(Z, ru(d, 120, 900)*(.55+.45*np.sin(2*np.pi*T(d)/3.6))*env(d, [(0, 0), (.4, 1), (1.2, 1), (1.5, .12), (5.8, .2), (6.4, 0)]), .16, 0, amb); [P(Z+.1+i*.42, np.sin(2*np.pi*4300*T(.12))*np.sign(np.sin(2*np.pi*30*T(.12)))*np.exp(-T(.12)*16), .02, .6, amb) for i in range(3)]
P(Z, nota(D3/2, 8.2, 2., 260), .16, 0, mus); P(BT[0], nota(D3/2*1.059, 6.4, 2.4, 420), .10, -.4, mus)
for i, t0 in enumerate(BT): P(t0, sopro(.5, 60, 420, .5), .30 if i == 0 else .20, (-.3, .4, .0)[i % 3]); P(t0, sino((D5, A4, F4, D5, A4, F4, D4, F4, A3)[i]*.5, 2.2, 1.6), .13 if i == 0 else .11, (-.4, .4, 0)[i % 3], mus)
for i, t0 in enumerate((13.05, 13.85, 14.55, 15.05, 15.45, 15.8, 16.1, 16.35, 16.6)): P(t0, boom(2.4, 58, 22), .24+.06*i, (-.4, .4)[i % 2])   # o som corre atrás da luz
for s, v in ((13.2, .5), (13.95, .6), (14.5, .7), (14.95, .8)): P(s, ru(.34, 500, 2600)*np.sin(np.pi*T(.34)/.34)**1.5, .05*v)   # a criança prende o ar
P(15.15, passo(60), .22, -.2); P(15.4, sopro(.4, 200, 1600), .18); P(15.7, passo(), .2, .3)
d = 2.; P(15.95, ru(d, 30, 380)*env(d, [(0, 0), (1.0, .6), (1.45, 1), (1.7, .9), (2, 0)]), .85); P(16.2, ru(1.7, 400, 6000)*env(1.7, [(0, 0), (.9, .5), (1.2, 1), (1.7, 0)]), .42); P(17.22, boom(2.6, 88, 20), 1.); P(17.22, ru(1.4, 60, 2200)*np.exp(-T(1.4)*3.), .8)
t = T(2.6); P(17.75, np.sin(2*np.pi*3100*t)*np.exp(-t*1.5)*np.minimum(1, t*4), .030)   # zumbido no ouvido
# ---------- 3a. o mar ferve (17,9 a 21,6): borbulha, chia, o casco geme e deita no fundo ----------
Z = 17.9; rg_ = np.random.default_rng(5); d = 3.9; P(Z, ru(d, 50, 420)*(.6+.4*(ru(d, 5, 14)))*env(d, [(0, 0), (.5, 1), (2.2, .9), (3.1, .25), (3.9, .1)]), .42, .2, amb); P(Z, ru(d, 2200, 9000)*env(d, [(0, 0), (.6, .8), (2.0, 1), (3.0, .25), (3.9, 0)]), .13, .3, amb)
for _ in range(80): s = rg_.uniform(.1, 2.7); f0 = rg_.uniform(120, 420); du = rg_.uniform(.05, .13); t = T(du); P(Z+s, som(f0*(1+3.5*t/du*.4))*np.sin(np.pi*t/du), .055*(1 if s < 2 else .5), rg_.uniform(-.2, .8), amb)
P(Z+1.7, metal(2.2, 61, 1.9), .20, .2); P(Z+2.4, metal(1.8, 83, 2.2), .16, .3); t = T(1.5); P(Z+1.6, filtra(np.tanh(3*som(72+26*np.sin(np.pi*t/1.5)+5*np.sin(2*np.pi*6*t))), 60, 900)*np.sin(np.pi*t/1.5), .13, .25); P(Z+3.05, boom(1.6, 70, 24), .80, .2); P(Z+3.05, metal(1.5, 54, 2.8), .26, .2); acorde(Z+.2, 4.2, (D3/2, D3*1.059, A3/2), .085, 1., 700)
# ---------- 3b. o mar seco (21,6 a 26,4): vento, passos, tosse atrás do pano, a melodia sozinha ----------
Z = 21.6; d = 5.4; P(Z-.3, ru(d, 160, 1100)*(.6+.4*np.sin(2*np.pi*T(d)/3.7))*env(d, [(0, 0), (.6, 1), (4.6, 1), (5.4, 0)]), .30, -.3, amb); P(Z, ru(d, 900, 4200)*(.4+.6*np.sin(2*np.pi*T(d)/2.7)**2)*env(d, [(0, 0), (.6, .8), (4.6, .8), (5.4, 0)]), .07, .4, amb)
def tosse(s, v, p, f=1.): t = T(.22); P(s, filtra(ru(.22, 260*f, 1700*f)*np.exp(-t*15)*np.minimum(1, t*220)+.55*np.tanh(2.5*som(185*f-160*t))*np.exp(-t*20), 150, 1500*f), v, p)
[P(Z+.1+i*.59, ru(.13, 500, 5200)*np.exp(-T(.13)*30)+.5*passo(60)[:len(T(.13))], .15, -.2+.1*(i % 2)) for i in range(8)]; [P(Z+.2+i*.42, ru(.10, 700, 6000)*np.exp(-T(.10)*36), .10, .1) for i in range(11)]
[tosse(Z+q, .30, .05, 1.35) for q in (1.22, 1.52, 1.90, 3.75, 4.02)]; tosse(Z+2.45, .16, .5, .85); tosse(Z+2.75, .14, .5, .85); P(Z+1.80, passo(70), .34, .5); P(Z+1.84, ru(.4, 200, 1800)*np.exp(-T(.4)*9), .22, .5)
for s in (.6, 2.5, 4.3): t = T(.5); P(Z+s, som(820+90*np.sin(np.pi*t/.5))*np.sin(np.pi*t/.5)*(.6+.4*np.sign(som(27+0*t))), .022, -.4)
P(Z+3.2, metal(1.8, 74, 2.6), .045, -.5, amb); [P(Z+.3+k*.98, sino(f*.5, 2.4, 1.9), .12, 0, mus) for k, f in MENOR[:5]]; P(Z, nota(D3/2, 5.2, 1.6, 300), .10, 0, mus)
# ---------- 4. a cidade sobe (26,4 a 38): corda, roldana, martelo; ônibus; varal; o teto fecha; silêncio e uma respiração ----------
Z = 26.4; P(Z-.1, ru(8.6, 160, 900)*env(8.6, [(0, 0), (.5, .8), (6.6, .7), (8.4, .1), (8.6, 0)]), .16, -.3, amb); P(Z, gente(8.8, np.random.default_rng(4))*env(8.8, [(0, 0), (.6, .4), (4, .7), (7.6, .9), (8.8, .3)]), .15, .2, amb)
def corda_(s, v, p): t = T(.55); P(s, filtra(np.tanh(4*som(150+60*np.sin(np.pi*t/.55)))*(.4+.6*(ru(.55, 18, 60) > 0)), 200, 1900)*np.sin(np.pi*t/.55), v, p)
for i in range(3): s = Z-.10+i*1.2+.05; s > Z-.05 and corda_(s, .055, -.2); P(max(Z, s)+.1, ru(.32, 260, 1300)*np.sin(np.pi*T(.32)/.32), .07, -.2)
for i in range(3): s = Z+3.-.25+i*1.35+.1; corda_(s, .05, -.2); P(s+.1, ru(.34, 220, 1100)*np.sin(np.pi*T(.34)/.34), .06, -.2)
[P(Z+.0+math_*.748, metal(.5, 390, 10), .15, .3) for math_ in range(1, 4)]
for i in range(14): P(Z+.25+i*.45, boom(.45, 105, 44), (.34 if i % 4 == 0 else .15)*(.6+.4*i/14), 0, mus); P(Z+.475+i*.45, tique(), .05, .4 if i % 2 else -.4, mus)
acorde(Z+.1, 3.4, (D3/2, D3, F3), .10, .8); acorde(Z+3.0, 3.9, (A3/2, C4/2, F3, A3), .11, .7, 1300); acorde(Z+6.6, 3.2, (D3/2, A3/2, D3, F3, A3), .11, .8, 1000)
P(29.40-.5, sopro(1., 80, 1500), .42, -.3); P(29.40-.1, metal(.9, 150, 6), .16); P(32.92-.45, sopro(.9, 120, 1300), .30, .3); [P(32.4+i*.27, passo(65), .20, .4-.25*i) for i in range(5)]
d = 2.55; P(Z+3., ru(d, 60, 300)*(.6+.4*np.sin(2*np.pi*9*T(d))), .20, .3); P(31.95, boom(1.6, 84, 26), .75, .25); P(31.95, metal(1.6, 122, 3.), .40, .25); P(Z+3., estr(1.35, 1800, 11000, .7), .10, .15); P(Z+4.75, estr(1.75, 1800, 11000, .7), .10, .15)
for q0, n in ((29.4+.55, 13), (29.4+1.60, 9)): [P(q0+i*.145, sino(1174.7*(1+.06*i), .5, 9), .035, -.6+.09*i) for i in range(n)]
for i, s in enumerate((34.05, 34.45, 34.95, 35.90)): P(s, boom(1.8, 84, 25), (.38, .44, .50, 1.)[i]); P(s, metal(1.8, 118-9*i, 2.8), (.28, .32, .36, .66)[i], (-.3, .3)[i % 2]); P(s+.06, metal(1.8, 121-9*i, 2.8), .24, (.4, -.4)[i % 2])
P(33.0, ru(2.9, 90, 900)*(.6+.4*(ru(2.9, 8, 26)))*env(2.9, [(0, .2), (2.6, 1), (2.9, 0)]), .20)   # chapa arrastando
P(35.95, ru(1.0, 40, 300)*np.exp(-T(1.)*3), .4); t = T(.55); P(36.62, ru(.5, 500, 2600)*np.sin(np.pi*T(.5)/.5), .05); P(37.02, ru(.62, 700, 3400)*np.sin(np.pi*T(.62)/.62)**1.3, .075); P(37.62, ru(.5, 300, 1700)*np.exp(-T(.5)*5)*np.minimum(1, T(.5)*20), .085)   # tira o pano, puxa o ar, solta
P(36.9, sino(D4, 1.6, 2.4), .07, 0, mus); P(36.3, gente(1.9, np.random.default_rng(9))*env(1.9, [(0, 0), (1, .35), (1.9, .3)]), .07, 0, amb)
# ---------- 5. quem tem poder (38 a 47,5) ----------
Z = 38.0; d = 9.9; [P(Z, gente(d, np.random.default_rng(i))*env(d, [(0, 0), (.4, 1), (9.2, 1), (9.9, 0)]), .17, p, amb) for i, p in ((2, -.7), (3, .7))]; P(Z, ru(d, 45, 260)*env(d, [(0, 0), (.4, 1), (9.4, 1), (9.9, 0)]), .16, 0, amb)
for s, F in ((0., (D3/2, D3, A3)), (3.15, (F3/2, C4/2, F3, C4)), (6.3, (G3/2, D3, G3, 233.1))): acorde(Z+s, 3.5, F, .085, .5, 1200); P(Z+s, boom(1.4, 88, 34), .42, 0, mus)
# Téo: tremem de frio, a chama nasce, voa e o latão pega
for i in range(3): P(Z+.05+i*.30, ru(.22, 700, 3600)*np.sin(np.pi*T(.22)/.22)*(.5+.5*np.sign(np.sin(2*np.pi*17*T(.22)))), .045, .2-.2*i)
P(Z+.24, sopro(.30, 200, 2400), .22, -.2); P(Z+.66, sopro(.36, 160, 2600), .42, -.1); P(Z+.92, sopro(.75, 70, 1500, .3), .75, 0); P(Z+.92, boom(1.3, 96, 34), .55); P(Z+.95, ru(2.2, 70, 620)*(.7+.3*(ru(2.2, 6, 22)))*env(2.2, [(0, 0), (.12, 1), (1.9, .8), (2.2, 0)]), .34); P(Z+1.0, estr(2.1, 900, 7000, .9), .11, .1); P(Z+1.05, gente(1.3, np.random.default_rng(12))*env(1.3, [(0, 0), (.2, 1), (1.3, 0)]), .20, .2)
# Lia: a rua no escuro, a palma na caixa, e as luzes acendem uma a uma
Q = Z+3.15; P(Q+.45, sopro(.32, 200, 2400), .16); P(Q+.80, passo(80), .45, .3); P(Q+.80, metal(.9, 210, 7), .30, .3); P(Q+.78, zap(1.0), .62, .2); P(Q+.80, boom(1.4, 90, 30), .55)
for i, a in enumerate((.94, 1.10, 1.24, 1.44, 1.66, 1.92, 2.24)): P(Q+a, metal(.28, 640-40*i, 24), .10, (.5, -.3, .2, -.5, .4, -.6, 0)[i]); P(Q+a, tique(.05, 3000, 11000), .16, (.5, -.3, .2, -.5, .4, -.6, 0)[i]); P(Q+a, sino((D4, F4, G4, A4, C4*2, D5, F4*2)[i], 1.5, 3.2), .07, (.5, -.3, .2, -.5, .4, -.6, 0)[i], mus)
t = T(2.3); P(Q+.85, np.tanh(3*som(58+0*t)+som(116+0*t))*env(2.3, [(0, 0), (.3, 1), (1.9, .8), (2.3, 0)]), .055); P(Q+1.3, gente(1.85, np.random.default_rng(14))*env(1.85, [(0, 0), (.4, 1), (1.4, .9), (1.85, 0)]), .30, -.2)
# Magna: o cabo estoura, o carro despenca e para no ar
Q = Z+6.30; P(Q-.05, metal(.5, 780, 12), .40, .2); P(Q, sopro(.42, 90, 2600, .85), .60); P(Q+.10, ru(.25, 500, 2800)*np.sin(np.pi*T(.25)/.25), .09, .2); P(Q+.36, boom(2., 96, 24), 1.05); P(Q+.36, metal(2.0, 92, 2.6), .50, -.1); P(Q+.38, metal(1.5, 133, 3.6), .30, .3); P(Q+.95, metal(1.4, 71, 3.), .20, -.2)
t = T(2.75); P(Q+.36, (som(46+16*np.minimum(1, t/2))+.5*som(92.6+32*np.minimum(1, t/2)))*(.6+.4*np.sin(2*np.pi*7*t))*env(2.75, [(0, .6), (.1, 1), (2.4, .85), (2.75, 0)]), .36); [P(Q+.42+i*.13, metal(.35, 520+70*i, 18), .07, -.6+.15*i) for i in range(8)]; P(Q+2.35, gente(.8, np.random.default_rng(16))*env(.8, [(0, 0), (.2, 1), (.8, .3)]), .20, .2)
# ---------- 6. o preço (47,5 a 54,4): a pele estala, o fogo ilumina a parede de gente ----------
Z = 47.5; d = 7.1; P(Z, ru(d, 60, 420)*env(d, [(0, 0), (.5, .7), (6.4, .8), (7.1, 0)]), .09, 0, amb); P(Z, nota(D3/2, 7., 1.2, 360), .085, 0, mus); P(Z+4.2, coro(D3, 2.8, .9), .20, -.3, mus); P(Z+4.2, coro(F3, 2.8, .9), .16, .3, mus); P(Z+4.5, coro(A3*1.005, 2.5, .9), .12, 0, mus)
for i in range(26): P(Z+1.9+2.3*(i/26)**.8, ru(.05, 1800, 9000)*np.exp(-T(.05)*90)+.4*metal(.05, 900+60*i, 60), .10+.05*rg_.random(), rg_.uniform(-.3, .5))
for s in (.3, .62, 1.5, 1.82, 2.7, 3.02, 3.9, 4.22): P(Z+s, boom(.35, 72, 38), .20, 0)   # coração, por baixo da voz
P(Z+4.4, sopro(.7, 90, 1700, .5), .5, -.1); P(Z+4.6, ru(2.3, 70, 620)*env(2.3, [(0, 0), (.3, 1), (2., .8), (2.3, 0)]), .24, -.1); P(Z+5.1, boom(2., 66, 24), .7); [P(Z+5.15+i*.33, metal(1.5, 96+17*i, 3.4), .15, (-.5, .5, -.2, .3)[i]) for i in range(4)]
# ---------- 7. o voo (54,4 a 70,9): o tema inteiro, grande ----------
Z = 54.4; d = 16.8; P(Z, ru(d, 180, 1300)*env(d, [(0, 0), (.4, 1), (4, .8), (8, .35), (13, .2), (16.8, .1)]), .26, -.4, amb); P(Z, ru(d, 45, 260)*env(d, [(0, .2), (5, .7), (9, 1), (14, .7), (16.8, .5)]), .22, 0, amb); [P(Z, gente(d, np.random.default_rng(6+i))*env(d, [(0, 0), (6, .10), (10, .45), (14, .2), (16.8, .1)]), .22, p, amb) for i, p in enumerate((-.7, .7))]
P(Z-.05, sopro(1.6, 60, 900, .6), .5); P(Z+.05, boom(2.6, 74, 24), .85, 0, mus)
for i, (k, f) in enumerate(MENOR): s = Z+.7+k*1.02; [P(s, nota(f*m, 1.5 if i < 7 else 2.6, .08, 1900), v, p, mus) for m, v, p in ((.5, .13, -.3), (1., .07, .3), (.25, .11, 0))]; P(s, sino(f, 2., 2.4), .06, .2, mus)
for s, F in ((0., (D3/2, D3, A3)), (2.4, (233.1/2, F3, D4)), (4.6, (F3/2, C4, F3)), (6.6, (D3/2, D3, F3, A3)), (9.6, (G3/2, D3, 233.1)), (12.4, (D3/2, A3))): acorde(Z+s, 3.2 if s < 9 else 4.2, F, .10 if s < 9 else .088, .5, 1500 if s < 9 else 900)
for i in range(10): P(Z+.7+i*.82, boom(1., 92, 34), (.52 if i % 2 == 0 else .28), 0, mus)
P(Z+.75, estr(1.5, 1800, 12000, .6)*env(1.5, [(0, .3), (.3, 1), (1.2, .9), (1.5, 0)]), .22, -.1); P(Z+1.9, metal(1.6, 180, 3), .20)   # o título é soldado
P(Z+7.6, sopro(1.7, 120, 2000), .42, .2); [P(Z+s, metal(.8, f, 7), .05, p, amb) for s, f, p in ((7.9, 520, -.6), (8.8, 410, .5), (9.9, 640, .7), (10.7, 380, -.4), (12., 560, .2), (13.1, 450, -.7), (14., 610, .6))]
t = T(3.2); P(Z+5.4, (np.sin(2*np.pi*87*t)+.6*np.sin(2*np.pi*131*t)+.3*np.sign(np.sin(2*np.pi*87*t)))*np.sin(np.pi*t/3.2)**.6*.5, .10, .3, amb); d = 6.4; P(Z+10.4, estr(d, 1800, 11000)*env(d, [(0, .02), (4., .4), (6.4, .8)]), .20, -.2); P(Z+10.4, ru(d, 80, 420)*env(d, [(0, 0), (4, .4), (6.4, .7)]), .14)
# ---------- 8. o parafuso que volta (70,9 a 89,3): ninguém fala, e o silêncio faz o susto ----------
Z = TEO; d = T_ESCAPA+.15; P(Z, estr(d, 1600, 12000, .5)*env(d, [(0, 1), (d-.3, .8), (d-.1, .1), (d, 0)]), .20, -.25); P(Z, ru(d, 90, 700)*env(d, [(0, .8), (d-.3, .8), (d, 0)]), .19, -.1); P(Z, ru(18.4, 60, 300)*env(18.4, [(0, .5), (T_ESCAPA, .5), (T_ESCAPA+.5, .28), (T_PAREDE-1., .25), (T_PAREDE-.3, .06), (18.4, .10)]), .13, 0, amb)
def parafuso(s, v=1., p=-.2, f=1250): P(s, metal(.32, f, 20), .34*v, p); P(s, ru(.05, 900, 6000)*np.exp(-T(.05)*70), .22*v, p)
def parede(s, v=1., p=-.1): P(s, metal(.9, 148, 6), .62*v, p); P(s, boom(.7, 132, 46), .75*v, p); P(s, metal(.6, 233, 9), .24*v, p)
for b in T_BATUCA[:2]: [(parafuso(Z+b+x, (1., .85, 1.)[k]), P(Z+b+x+.02, sopro(.16, 180, 1500), .16, -.3)) for k, x in enumerate(RITMO)]
parafuso(Z+T_BATUCA[2]); P(Z+T_BATUCA[2]+.02, sopro(.16, 180, 1500), .16, -.3)
P(Z+T_ESCAPA, metal(.5, 1680, 13), .34, -.3); P(Z+T_ESCAPA+.13, metal(.4, 1420, 15), .22, -.35); P(Z+T_ESCAPA+.08, sopro(.3, 300, 2600), .16, -.1); t = T(.9); P(Z+T_ESCAPA+.30, som(900-620*(t/.9)**.7)*np.exp(-t*3.2)*np.minimum(1, t*30), .035, -.4)   # cai, e a queda some sem chegar em nada
[P(Z+q, passo(), .16, .1) for q in (6.05, 7.72)]; P(Z+6.55, ru(.7, 500, 2400)*np.sin(np.pi*T(.7)/.7)**1.5, .035); t = T(.34); P(Z+7.45, np.sign(som(520+190*np.sin(np.pi*t/.34)))*np.sin(np.pi*t/.34)*.5, .035, .5)   # ele prende o ar; o cachorro estranha
P(Z+T_VOLTA-.10, sopro(.42, 260, 3200, .7), .42, -.4); [(P(Z+T_VOLTA+a, metal(.7*v+.2, f, 9), .52*v, p), P(Z+T_VOLTA+a, passo(110), .35*v, p)) for a, v, f, p in ((.44, 1., 940, -.1), (.74, .55, 1060, 0), (.92, .3, 1180, .05), (1.02, .18, 1240, .05))]; P(Z+T_VOLTA+.12, passo(), .22, .2); P(Z+T_VOLTA+.30, passo(), .22, .3); P(Z+T_VOLTA+.32, ru(.30, 500, 3000)*np.sin(np.pi*T(.30)/.30)**1.4, .10, .1)
t = T(.16); [P(Z+T_VOLTA+q, np.tanh(3*som(300-500*t)+ru(.16, 300, 2400))*np.exp(-t*18)*np.minimum(1, t*200), .16, .5) for q in (.62, .86)]   # o cachorro late duas vezes
P(Z+10.30, ru(.5, 900, 6000)*np.sin(np.pi*T(.5)/.5), .045); P(Z+10.92, ru(.4, 900, 6000)*np.sin(np.pi*T(.4)/.4), .05); P(Z+11.35, boom(1.8, 66, 26), .42, 0, mus); P(Z+10.2, nota(D3/2, 3.3, .9, 280), .10, 0, mus); P(Z+11.35, coro(A3, 2.1, .5), .10, -.3, mus); P(Z+11.35, coro(A3*1.059, 2.1, .7), .08, .3, mus); [P(Z+10.45+k*.62, sino(f, 1.8, 2.6), .07, .1, mus) for k, f in enumerate((D5, A4, 466.2))]   # três notas do tema, a última torta
P(Z+12.72, ru(.36, 500, 2600)*np.sin(np.pi*T(.36)/.36)**1.3, .07); P(Z+13.36, metal(.7, 260, 8), .16, .2); P(Z+13.40, sopro(.26, 150, 2400), .30)
P(Z+T_CHAPA, boom(1.2, 118, 38), .72, -.2); P(Z+T_CHAPA, metal(1.0, 172, 5.5), .55, -.25); P(Z+T_CHAPA+.04, metal(.7, 415, 9), .22, .2)
for k, x in enumerate(RITMO): parede(Z+T_PAREDE+x, (1., .9, 1.05)[k], -.25); P(Z+T_PAREDE+x+.03, ru(.4, 1500, 8000)*np.exp(-T(.4)*9), .05, -.2)
P(Z+T_PAREDE+.28, ru(.30, 600, 3200)*np.sin(np.pi*T(.30)/.30)**1.3, .09, .1); t = T(2.2); P(Z+T_PAREDE+.7, np.sin(2*np.pi*2790*t)*np.minimum(1, t*2)*np.exp(-t*.8), .012); [P(Z+T_PAREDE+q, boom(.35, 72, 38), v) for q, v in ((1.0, .26), (1.24, .18), (1.62, .28), (1.84, .20), (2.16, .30), (2.36, .22))]   # coração
P(Z+T_SELA-.40, sopro(.40, 150, 2600), .42); P(Z+T_SELA, boom(1.8, 118, 32), 1.05); P(Z+T_SELA, metal(1.6, 160, 3.6), .85); P(Z+T_SELA+.02, metal(1.1, 397, 6), .36, .2); d = .95; P(Z+T_SELA+.05, estr(d, 1800, 12000, .5)*env(d, [(0, .4), (.1, 1), (.75, .8), (.95, 0)]), .28); P(Z+T_SELA+.05, sopro(d, 90, 900), .22)
t = T(17.); P(Z, (som(523+3*np.sin(t*5))+.6*som(784+4*np.sin(t*4)))*env(17., [(0, .3), (2.4, .8), (T_ESCAPA, .9), (T_CHAPA-.05, .8), (T_CHAPA+.05, .22), (T_SELA-.1, .2), (T_SELA, 0)]), .015, -.6); P(Z+.1, nota(D3/2, 5.6, 1.2, 300), .07, 0, mus); [P(Z+.95+k*.69, sino(f*.5, 1.6, 3.), .06, .15, mus) for k, f in enumerate((D5, A4, B4, FS4, G4, D4))]   # a caixinha do porto, assobiada pela solda
# ---------- 9. tela preta: silêncio, e o ritmo dele vem do outro lado ----------
for k, s in enumerate(TOC): parede(s, (1.1, 1., 1.2)[k], 0.)
P(FECHO[0], nota(D3/2, 2.1, .5, 500), .16, 0, mus); P(FECHO[0], sino(D4, 1.9, 2.2), .10, 0, mus); P(FECHO[0], boom(1.6, 60, 24), .4)
# ---------- narração e mistura ----------
voz = np.zeros(NA)
for k, s, _ in FALAS:
    w = wave.open(os.path.join(AQ, 'voz', k+'.wav')); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)/32768; r_ = w.getframerate(); co, ex_ = PAUSA.get(k, (0, 0)); x = np.concatenate([x[:int(co*r_)], np.zeros(int(ex_*r_)), x[int(co*r_):]]) if ex_ else x; n = int(len(x)/r_*R); x = np.interp(np.arange(n)/R, np.arange(len(x))/r_, x); x = filtra(x, 75, 14000); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1/R); x = np.fft.irfft(X*(1+.45*np.exp(-((f-150)/90)**2)+.35*np.exp(-((f-3400)/1500)**2)), n)
    e_ = np.sqrt(np.maximum(filtra(x*x, 0, 9), 1e-7)); x = x/np.percentile(e_, 92)*.16; x = np.tanh(x*(np.maximum(e_/np.percentile(e_, 92), .12)**-.28)*1.15); i = int(s*R); voz[i:i+n] += x[:max(0, NA-i)]
e_ = np.clip(np.sqrt(np.maximum(filtra(voz*voz, 0, 3), 0))/.10, 0, 1); cama = (amb+mus)*(1-.62*e_)[:, None]+o*(1-.56*e_)[:, None]; nc = np.sqrt(np.maximum(filtra((cama.mean(1))**2, 0, 3), 1e-9)); cama = cama*(1-e_*(1-np.minimum(1, .060/np.maximum(nc, 1e-5))))[:, None]; ec = np.zeros_like(cama); [ec.__setitem__(slice(d_, None), ec[d_:]+cama[:-d_]*v) for d_, v in ((2300, .11), (4900, .08), (9400, .06), (15800, .035))]
sala = np.zeros(NA); [sala.__setitem__(slice(d_, None), sala[d_:]+voz[:-d_]*v) for d_, v in ((1300, .07), (2900, .05), (5200, .035), (8800, .02))]; cama = np.tanh((cama+ec)*1.1)*.72; db = lambda x: round(20*np.log10(max(1e-6, float(np.sqrt((x**2).mean())))), 1)
J_ = __import__('json').load(open(os.path.join(AQ, 'voz', 'tempos.json'))); FR = [(s+a+(PAUSA[k][1] if k in PAUSA and a > PAUSA[k][0] else 0), s+b+(PAUSA[k][1] if k in PAUSA and a > PAUSA[k][0] else 0), fr) for k, s, _ in FALAS for a, b, fr, *_r in J_[k]]
ga = np.ones(NA)   # frase que perde para o fundo (batida do teto, estrondo) ganha um respiro só dela: o fundo desce até a voz ficar 9 dB acima, no máximo 9 dB
for a, b, _ in FR: i0, i1 = int((a-.06)*R), int((b+.05)*R); falta = 9.5-(db(voz[i0:i1]*1.55)-db(cama[i0:i1].mean(1))); ga[i0:i1] = np.minimum(ga[i0:i1], 10**(-min(9, max(0, falta))/20))
kn = np.hanning(int(.16*R)); ga = np.convolve(np.pad(ga, len(kn)//2, mode='edge'), kn/kn.sum(), 'same')[len(kn)//2:][:NA]; cama = cama*ga[:, None]
o = np.tanh((cama+(voz*1.55+sala)[:, None])*1.05)*.92
o[-int(.25*R):] *= np.linspace(1, 0, int(.25*R))[:, None]; w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes())
db = lambda x: round(20*np.log10(max(1e-6, float(np.sqrt((x**2).mean())))), 1); print('som', round(DUR, 1), 'pico', round(float(np.abs(o).max()), 2)); print('voz acima da cama, frase por frase (dB; abaixo de 8 atrapalha):', [(fr[:22], round(a, 1), round(float(db(voz[int(a*R):int(b*R)]*1.55)-db(cama[int(a*R):int(b*R)].mean(1))), 1)) for a, b, fr in FR]); print('cama por segundo', [db(cama[i*R:(i+1)*R]) for i in range(int(DUR))])
