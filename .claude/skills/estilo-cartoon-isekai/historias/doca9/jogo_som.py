"""Som do trecho em que a série vira jogo (jogo_hud.py): cara 0 s, espia 3, longe 8, manada 11.2, galope 15.4, cervos 20.4, capivaras 24.6, escolha 27.6, congela 31.2, fim 39. python jogo_som.py <saida.wav>
Tudo preso ao relógio do HUD: cada painel que abre tem o seu bipe, cada casco o seu instante, e o coração é o que se ouve enquanto o Téo prende o fôlego."""
import numpy as np, sys, os, wave, json
AQ = os.path.dirname(os.path.abspath(__file__)); TOT = 39.; a0 = open(os.path.join(AQ, 'animais_som.py')).read(); a0 = a0.replace("'DUR = NQ/30'", f"'DUR = {TOT}'"); i_ = a0.index('# ---------- ar da cidade verde'); exec(a0[:i_], globals()); P0 = P; P = lambda s, x, v=1., pan=0., bus=None: P0(s+8., x, v, pan, bus); exec(a0[i_:a0.index('# ---------- mistura')], globals()); P = P0
quad = lambda f, d, k=7., b=.5: (lambda t: filtra(np.tanh(6*np.sin(2*np.pi*np.cumsum(np.broadcast_to(f, t.shape))/R)), 60, 5200)*np.exp(-t*k)*np.minimum(1, t*400))(T(d))   # voz de videogame, já sem a aspereza
def bipe(s, n, v=.10, p=0., d=.11, dur=.22, bus=None): [P(s+i*d, quad(f, dur), v, p, bus) for i, f in enumerate(n)]
def abre(s, v=1., p=0.): P(s, ru(.22, 1800, 9000)*(T(.22)/.22)**2, .06*v, p); bipe(s+.16, (880, 1318), .055*v, p, .06, .14)
# ---------- 1. fôlego preso, luz, o jogo liga ----------
for s in (.10, .38, .80, 1.06): P(s, boom(.34, 74, 38), .42, 0)
P(0, ru(1.35, 90, 420)*env(1.35, [(0, .6), (1.1, .9), (1.3, .2), (1.35, 0)]), .10, 0, amb); P(.14, ru(.5, 700, 3800)*np.sin(np.pi*T(.5)/.5), .07, -.3); P(.55, passo(110), .20, .3)
P(1.24, ru(.55, 500, 4200)*np.sin(np.pi*np.clip(T(.55)/.55, 0, 1))**.7, .16, 0)   # solta o ar e puxa o de fora
P(1.30, ru(6.9, 200, 1600)*env(6.9, [(0, 0), (.25, 1), (6.2, .8), (6.9, 0)]), .10, -.2, amb); P(1.30, ru(6.9, 300, 3500)*env(6.9, [(0, 0), (.4, .6), (3.4, .9), (6.9, .5)]), .05, .4, amb); [P(s, gaivota(k), .05, p, amb) for s, k, p in ((2.5, 1., -.5), (4.3, .95, .6), (5.4, 1.08, -.2))]; [P(s, pio(f, n), .032, p, amb) for s, f, n, p in ((1.6, 3500, 4, .5), (2.7, 4100, 2, -.6), (3.9, 3100, 5, .3), (6.6, 3700, 3, -.4))]
for s in (1.46, 1.80): P(s, zap(.18), .16, 0); P(s, estr(.16, 900, 9000), .10, .2)
bipe(1.92, (523, 659, 784, 1047), .085, 0, .075, .25); P(2.22, sino(2093, 1.2, 3.5), .05, .2, mus)
# ---------- 2. área descoberta, o ar, a missão ----------
acorde(3.2, 3.6, (D3, A3, D4, FS3*2), .15, .5, 2000); acorde(5.6, 3.0, (G2, D3, G3, B3), .12, .9, 1500); P(3.2, boom(2., 70, 28), .45, 0, mus); P(3.2, ru(1.5, 3500, 12000)*np.exp(-T(1.5)*3), .07, 0, mus); [P(3.42+i*.13, sino(f, 1.9, 2.4), .11, (-.3, 0, .3, 0)[i], mus) for i, f in enumerate((587, 740, 880, 1175))]
abre(5.80); [P(6.15+i*.20, quad(196, .12, 9), .045, 0) for i in range(3)]; P(6.92, ru(.16, 1200, 9000)*np.exp(-T(.16)*18), .16, 0); bipe(7.10, (784, 988, 1568), .085, 0, .07, .32); P(7.24, sino(1568, 1.3, 3), .06, 0, mus)
P(8.62, ru(.30, 700, 6000)*np.sin(np.pi*T(.30)/.30), .08, -.6); bipe(8.86, (659, 988), .07, -.4, .09)
# ---------- 3. fichas dos bichos ----------
for s, p in ((12.67, .4), (16.53, .3), (22.33, .4), (25.07, .3)): abre(s, 1.05, p)
bipe(25.62, (1047, 1319, 1568, 2093), .05, .3, .06, .25)   # nível 99
# ---------- 4. a batida, o jogador 2, o rosto ----------
E0 = 27.6; P(E0, ru(3.7, 200, 1500)*env(3.7, [(0, .9), (1., .8), (1.1, .25), (3.7, .15)]), .10, -.2, amb); [P(E0+s, pio(f, n), .03, p, amb) for s, f, n, p in ((.15, 3400, 3, -.5), (.6, 3900, 2, .4))]; acorde(E0, 1.3, (D3, FS3, A3), .09, .3, 1200)
# capivaras: patinhas na areia (a mãe mais grave, os filhotes miúdos), assobio curto dos filhotes e um ronronado dela
for i in range(11): P(24.66+i*.265+.02*(i % 3), ru(.12, 160, 1500)*np.exp(-T(.12)*30), .20, -.25); P(24.66+i*.265, boom(.16, 95, 60), .10, -.25)
for i in range(19): P(24.62+i*.155+.03*(i % 2), ru(.06, 700, 4200)*np.exp(-T(.06)*60), .075, .45)
def assobio(s, f, v, p): t = T(.13); P(s, np.sin(2*np.pi*np.cumsum(f*(1+.35*(t/.13)))/R)*np.sin(np.pi*t/.13)**1.2, v, p)
[assobio(s, f, v, p) for s, f, v, p in ((24.95, 2050, .10, .5), (25.12, 2250, .08, .5), (26.32, 1900, .10, .4), (26.47, 2150, .09, .4), (26.62, 2350, .08, .55), (27.2, 2050, .07, .5))]
t = T(.8); P(26.75, filtra(np.tanh(3*np.sin(2*np.pi*88*t))*(.5+.5*np.sign(np.sin(2*np.pi*23*t))), 70, 700)*np.sin(np.pi*t/.8)**1.2, .10, -.2)
def toc(s, v=1.): P(s, metal(.55, 172, 9), .50*v, .25); P(s, boom(.45, 150, 62), .62*v, .2); P(s, ru(.04, 700, 5000)*np.exp(-T(.04)*90), .22*v, .25)
for s in (1.0, 1.333, 1.467): toc(E0+s)
P(E0+1.06, ru(.28, 500, 3600)*np.sin(np.pi*T(.28)/.28), .11, 0); [P(E0+s, zap(.16), .12, 0) for s in (1.12, 1.38)]
bipe(E0+1.70, (330, 311), .11, 0, .16, .34); P(E0+1.72, nota(73.4, 2.0, .15, 420), .20, 0, mus); P(E0+1.72, nota(103.8, 2.0, .5, 500), .09, .2, mus); [P(E0+1.9+i*.62, boom(.3, 70, 40), .26, 0) for i in range(3)]
# ---------- 5. congela e o público escolhe ----------
G = 31.2; P(G-.45, ru(.45, 600, 9000)*(T(.45)/.45)**3, .22, 0); P(G, boom(2.4, 100, 26), .80, 0); P(G, zap(.22), .14, 0); P(G, metal(1.6, 98, 3), .14, 0)
d = TOT-G-.4; P(G+.3, nota(D3/2, d, .6, 420), .13, 0, mus); P(G+.3, nota(A2, d, 1.4, 520), .07, -.3, mus); [P(G+.55+i*.5, filtra(quad((146.8, 174.6, 146.8, 220.)[i % 4], .30, 9), 60, 900), .10, (-.3, .3)[i % 2], mus) for i in range(14)]
for s, f, p in ((.60, 784, -.5), (.93, 622, .5)): P(G+s, ru(.30, 900, 9000)*np.sin(np.pi*T(.30)/.30), .10, p); P(G+s+.26, boom(.35, 120, 50), .34, p); bipe(G+s+.44, (f, f*1.5), .06, p, .07)
[P(G+1.867+i*1., quad(1047 if i < 4 else 1568, .10 if i < 4 else .5, 12 if i < 4 else 5), .05+.012*i, 0) for i in range(5)]; [P(G+1.867+i*1., boom(.32, 66, 38), .16+.03*i, 0) for i in range(5)]
bipe(G+6.95, (523, 784, 1047, 1568), .07, 0, .06, .5); P(G+7.05, boom(1.2, 90, 30), .5, 0, mus)
# ---------- narração e mistura ----------
FALAS_J = json.load(open(os.path.join(AQ, 'voz', 'falas_jogo.json'))); voz = np.zeros(NA)
for k, s in FALAS_J.items():
    w = wave.open(os.path.join(AQ, 'voz', k+'.wav')); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)/32768; r_ = w.getframerate(); n = int(len(x)/r_*R); x = np.interp(np.arange(n)/R, np.arange(len(x))/r_, x); x = filtra(x, 75, 14000); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1/R); x = np.fft.irfft(X*(1+.45*np.exp(-((f-150)/90)**2)+.35*np.exp(-((f-3400)/1500)**2)), n); e_ = np.sqrt(np.maximum(filtra(x*x, 0, 9), 1e-7)); x = x/np.percentile(e_, 92)*.16; x = np.tanh(x*(np.maximum(e_/np.percentile(e_, 92), .12)**-.28)*1.15); i = int(s*R); voz[i:i+n] += x[:max(0, NA-i)]
db = lambda x: round(20*np.log10(max(1e-6, float(np.sqrt((x**2).mean())))), 1); e_ = np.clip(np.sqrt(np.maximum(filtra(voz*voz, 0, 3), 0))/.10, 0, 1); cama = (amb+mus*1.05)*(1-.60*e_)[:, None]+o*(1-.50*e_)[:, None]; ec = np.zeros_like(cama); [ec.__setitem__(slice(d_, None), ec[d_:]+cama[:-d_]*v) for d_, v in ((2300, .09), (4900, .07), (9400, .05), (15800, .03))]; cama = np.tanh((cama+ec)*1.2)*.80; sala = np.zeros(NA); [sala.__setitem__(slice(d_, None), sala[d_:]+voz[:-d_]*v) for d_, v in ((1300, .07), (2900, .05), (5200, .035), (8800, .02))]
ga = np.ones(NA); FR = [(s+json.load(open(os.path.join(AQ, 'voz', 'tempos_jogo.json')))[k][0][1], s+json.load(open(os.path.join(AQ, 'voz', 'tempos_jogo.json')))[k][-1][1]-.15, k) for k, s in FALAS_J.items()]
for a, b, _ in FR: i0, i1 = int((a-.06)*R), int((b+.05)*R); falta = 9.5-(db(voz[i0:i1]*1.55)-db(cama[i0:i1].mean(1))); ga[i0:i1] = np.minimum(ga[i0:i1], 10**(-min(11, max(0, falta))/20))
kn = np.hanning(int(.16*R)); ga = np.convolve(np.pad(ga, len(kn)//2, mode='edge'), kn/kn.sum(), 'same')[len(kn)//2:][:NA]; cama = cama*ga[:, None]; x = np.tanh((cama+(voz*1.55+sala)[:, None])*1.05)*.92; x[-int(.30*R):] *= np.linspace(1, 0, int(.30*R))[:, None]
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype('<i2').tobytes()); w.close(); print('som', round(len(x)/R, 2), 'pico', round(float(np.abs(x).max()), 2)); print('voz acima do fundo (dB, abaixo de 8 atrapalha):', [(k, round(a, 1), round(db(voz[int(a*R):int(b*R)]*1.55)-db(cama[int(a*R):int(b*R)].mean(1)), 1)) for a, b, k in FR]); print('por segundo', [db(x[i*R:(i+1)*R]) for i in range(int(len(x)/R))])
