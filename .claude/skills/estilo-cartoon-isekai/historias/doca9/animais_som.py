"""Som dos bichos na cidade verde: cada casco que bate na água é ouvido no quadro em que bate (mesma conta de manada.py), cada passo do cervo no capim também. python animais_som.py <saida.wav>
Quadro 0 do som = quadro 240 de cidade_verde.py (cena 'longe')."""
import numpy as np, sys, os, wave
AQ = os.path.dirname(os.path.abspath(__file__)); NQ = 588; t_ = open(os.path.join(AQ, 'ep1_som.py')).read(); exec(t_[t_.index('import numpy'):t_.index('# ---------- ambiente')].replace('DUR = 606/30', 'DUR = NQ/30'), globals()); NA = N
a_ = open(os.path.join(AQ, 'apresenta_som.py')).read(); exec(a_[a_.index('P = lambda s, x'):a_.index('# ---------- 1. o porto')], globals()); exec(a_[a_.index('def gaivota('):a_.index('for s, p, v, k in ((.4')], globals())
C = dict(longe=0., manada=3.2, galope=7.4, cervos=12.4, capivaras=16.6, fim=19.6); k_ = np.random.default_rng(11)
import re; cv_ = open(os.path.join(AQ, 'cidade_verde.py')).read(); LL = {n: eval(re.search(r'\n'+n+r' = (\(\(.*?\)\))\n', cv_).group(1)) for n in ('LONGE_', 'MAN_', 'GAL_')}; ESC = [1.03, 1., 1.02, .98, 1.04, .99, .97, .70]; Z_ = np.load(os.path.join(AQ, '..', '..', 'assets', 'bichos', 'cavalo.npz')); PAS = float(Z_['PASSO']); BATE = tuple(float(x[0]) for x in Z_['pes']); FRACA = (BATE[1], BATE[3])   # passada e batida de cada casco medidas no modelo de artista
def casco(f=1.): # baque surdo do casco no fundo raso
    t = T(.20); return som((52+120*np.exp(-t*60))*f)*np.exp(-t*24)+.35*ru(.20, 200, 1400)*np.exp(-t*45)
def agua(d=.42, a=700, b=7500): t = T(d); return ru(d, a, b)*np.minimum(1, t*160)*np.exp(-t*9.)*(1+.5*ru(d, 12, 50))
def gotas(d=.6): x = np.zeros(int(d*R)); [(lambda i, s: x.__setitem__(slice(i, i+len(s)), x[i:i+len(s)]+s[:len(x)-i]))(int(k_.uniform(0, d-.06)*R), som(k_.uniform(900, 2600)*(1+6*T(.05)))*np.exp(-T(.05)*70)*k_.uniform(.2, 1)) for _ in range(9)]; return x
CASCO = [casco(k_.uniform(.85, 1.2)) for _ in range(12)]; AGUA = [agua(k_.uniform(.3, .5), k_.uniform(450, 900), k_.uniform(5000, 9000)) for _ in range(12)]; GOTA = [gotas() for _ in range(8)]
def tropel(nome, s0, d, passa, vol, pan, k=1., recuo=0.):
    """uma batida por casco: vol(t, i) e pan(t, i) dizem de onde ela vem"""
    for i, la, at, fa in LL[nome]:
        A = PAS*ESC[i]
        for b in BATE:
            f0 = (-at)/A+fa+recuo*8.3/A
            for n in range(int(np.floor(f0-b))-1, int(np.floor(f0-b+8.3*k*d/A))+2):
                t = (n+b-f0)*A/(8.3*k)
                if not 0 <= t < d: continue
                v = vol(t, i)*k_.uniform(.75, 1.15)*(.7 if b in FRACA else 1.); p = float(np.clip(pan(t, i), -.85, .85)); P(s0+t, CASCO[k_.integers(12)], .34*v, p); P(s0+t, AGUA[k_.integers(12)], .20*v, p); v > .25 and P(s0+t+.12, GOTA[k_.integers(8)], .05*v, p)
def bufo(f=1.): t = T(.42); return ru(.42, 260*f, 2100*f)*np.sin(np.pi*np.clip(t/.42, 0, 1))**.6*(1+.7*np.sign(np.sin(2*np.pi*27*t))*np.exp(-t*3))
def pio(f=3200, n=3, passo_=.11, sobe=500): # passarinho
    x = np.zeros(int((n*passo_+.1)*R))
    for i in range(n): t = T(.075); s = som(f+sobe*np.sin(np.pi*t/.075)+60*i)*np.sin(np.pi*t/.075)**.8; j = int(i*passo_*R); x[j:j+len(s)] += s
    return x
def capim(d=.22): t = T(d); return ru(d, 1200, 7500)*np.sin(np.pi*np.clip(t/d, 0, 1))**1.5*(.5+.5*np.abs(ru(d, 20, 90)))
# ---------- ar da cidade verde ----------
d = NQ/30; P(0, ru(d, 160, 1100)*(.6+.4*np.sin(2*np.pi*T(d)/5.3))*env(d, [(0, .9), (3.1, .8), (3.4, .4), (12., .35), (12.6, .7), (d-.5, .7), (d, 0)]), .13, -.2, amb); P(0, ru(d, 2200, 8000)*(.35+.65*np.clip(np.sin(2*np.pi*T(d)/4.1+1), 0, 1))*env(d, [(0, .3), (12.3, .3), (12.7, 1), (d-.4, .8), (d, 0)]), .035, .3, amb); P(0, ru(d, 300, 3500)*env(d, [(0, .4), (3.2, .5), (12.3, .5), (12.8, .15), (16.5, .2), (17., .55), (d, 0)]), .05, .5, amb)
for s, p, v, k in ((.3, -.6, .8, 1.), (.7, -.5, .7, .96), (1.9, .6, .6, 1.07), (2.4, .4, .5, .93)): P(s, gaivota(k), .05*v, p, amb)
for s, p, f, n, v in ((12.7, -.6, 3300, 4, 1.), (13.5, .5, 4100, 2, .8), (14.3, -.3, 2700, 3, .9), (15.1, .7, 3600, 5, .7), (15.9, -.7, 3200, 3, .8), (16.9, .4, 3900, 3, .7), (17.8, -.5, 2900, 4, .8), (18.8, .2, 3500, 2, .6)): P(s, pio(f, n), .035*v, p, amb)
# ---------- a manada ----------
tropel('LONGE_', C['longe'], 3.2, 0, lambda t, i: .10+.12*t/3.2, lambda t, i: .15, recuo=.6)
def perto(t, i): la, at = next((x[1], x[2]) for x in LL['MAN_'] if x[0] == i); y = 121.5-8.3*t+at-(97.5-3.4*t); return 1/(1+(max(0., np.hypot(la, y)-1.)/6.)**1.5)
tropel('MAN_', C['manada'], 4.2, 0, lambda t, i: .12+1.05*perto(t, i), lambda t, i: next(x[1] for x in LL['MAN_'] if x[0] == i)/5.)
tropel('GAL_', C['galope'], 5.0, 0, lambda t, i: .85 if i == 5 else .42, lambda t, i: (-next(x[2] for x in LL['GAL_'] if x[0] == i))/9.+.1, .78)
for s, v, p, f in ((5.1, .10, -.5, 1.), (6.1, .15, .5, .9), (6.75, .13, -.4, 1.1), (8.1, .13, .1, 1.), (8.75, .11, -.3, .9), (9.4, .14, .1, 1.05), (10.6, .12, .3, .95), (11.4, .13, .1, 1.)): P(s, bufo(f), v, p)
d = 9.2; P(C['manada'], ru(d, 35, 160)*(.7+.3*np.sin(2*np.pi*T(d)*6.6))*env(d, [(0, .1), (3.4, 1), (4.2, .8), (8.7, .6), (9.2, 0)]), .22, 0, amb)
# ---------- os cervos e as capivaras: cada pata no instante em que pousa ----------
Zc = np.load(os.path.join(AQ, '..', '..', 'assets', 'bichos', 'cervo.npz'))
for v, esc, fa, vo, p in ((.74, 1.06, 0., 1., -.2), (.70, .94, .4, .5, .3), (.73, .60, .2, .4, .4), (.71, .94, .7, .4, -.4)):
    A = float(Zc['PASSO'])*esc
    for b in [float(x[0]) for x in Zc['pes']]:
        for n in range(-1, 12):
            t = (n+b-fa)*A/v-1.
            if 0 <= t < 4.2: P(C['cervos']+t, capim(k_.uniform(.16, .28)), .085*vo, p); P(C['cervos']+t, casco(1.3)[:int(.1*R)], .05*vo, p)
P(C['cervos']+2.7, bufo(1.3)[:int(.3*R)], .07, -.2)
for v, esc, fa, vo, p in ((.40, 1., 0., 1., 0.), (.40, .5, .3, .4, -.2), (.40, .46, .8, .4, -.1), (.40, .94, .4, .6, -.3)):
    A = .42*esc
    for b in (0., .25, .5, .75):
        for n in range(-1, 16):
            t = (n+b-fa)*A/v-1.
            if 0 <= t < 3.: P(C['capivaras']+t, ru(.12, 300, 2400)*np.exp(-T(.12)*34), .05*vo, p)
for s, f, p in ((17.1, 1500, -.2), (17.32, 1700, -.1), (18.3, 1600, .1), (18.5, 1850, 0.)): t = T(.11); P(s, som(f+700*np.sin(np.pi*t/.11))*np.sin(np.pi*t/.11), .035, p)   # assobio curto de filhote
tropel('LONGE_', C['capivaras'], 3., 0, lambda t, i: .10, lambda t, i: .6)
# ---------- música: o tema da caixinha, agora aberto e quente ----------
G2 = G3/2; A2 = A3/2; D2 = D3/2
acorde(0., 3.6, (D3, FS3, A3), .10, 1.2, 900); acorde(3.0, 2.6, (B3/2, D3, FS3, B3), .12, .8, 1300); acorde(5.2, 2.6, (G2, D3, G3, B3), .14, .7, 1600); acorde(7.4, 2.9, (D2, A2, D3, FS3, A3, D4), .16, .35, 2200); acorde(10.0, 2.7, (G2, D3, G3, B3, D4), .15, .5, 2000); acorde(12.3, 4.6, (A2, D3, FS3, A3), .10, 1., 1000); acorde(16.4, 3.2, (D2, A2, D3, FS3), .10, .8, 900)
[P(3.3+i*.40, boom(.5, 95, 40), .10+.022*i, 0, mus) for i in range(10)]; P(7.38, boom(2.2, 80, 28), .60, 0, mus); P(6.6, ru(.8, 1500, 9000)*(T(.8)/.8)**2, .10, 0, mus); P(7.4, ru(1.6, 3000, 12000)*np.exp(-T(1.6)*2.6), .09, 0, mus)
[P(7.4+k*(5.0/7.4), coro(f, 1.5, .10), .15, .1, mus) for k, f in MAIOR]; [P(12.6+k*.56, sino(f, 2., 2.4), .10, -.1, mus) for k, f in MAIOR[:6]]; [P(16.8+k*.62, sino(f, 1.8, 2.6), .09, .1, mus) for k, f in MAIOR[:4]]
# ---------- mistura ----------
x = amb+mus*1.05+o; ec = np.zeros_like(x); [ec.__setitem__(slice(d_, None), ec[d_:]+x[:-d_]*v) for d_, v in ((2300, .09), (4900, .07), (9400, .05), (15800, .03))]; x = np.tanh((x+ec)*1.25)*.90
x[-int(.5*R):] *= np.linspace(1, 0, int(.5*R))[:, None]; w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
db = lambda y: round(20*np.log10(max(1e-6, float(np.sqrt((y**2).mean())))), 1); print('som', len(x)/R, 'pico', round(float(np.abs(x).max()), 2), 'por segundo', [db(x[i*R:(i+1)*R]) for i in range(int(len(x)/R))])
