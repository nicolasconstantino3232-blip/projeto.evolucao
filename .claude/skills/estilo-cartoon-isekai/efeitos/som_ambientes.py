"""Som sintetizado de cada cenário + aviso de "área descoberta". python som_ambientes.py saida.wav nome1 nome2 ... (3 s cada)"""
import os, sys; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'som_luta.py')).read(); exec(src[:src.index('poe(0, ru(13')])
L = sys.argv[2:]; B = 90; N = int(R*3*len(L)); o = np.zeros((N, 2)); sn = lambda f, d, k: np.sin(2*np.pi*f*T(d))*np.exp(-T(d)*k)
def cama(q, x, v, d=3.25): t = T(d); e = np.minimum(1, t/.2)*np.minimum(1, (d-t)/.25); poe(q, x[:len(e)]*e, v)
def grilo(f): t = T(.22); return np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*34*t) > 0)*np.sin(np.pi*t/.22)
def passaro(f): t = T(.16); return som(f+900*np.sin(2*np.pi*9*t))*np.sin(np.pi*t/.16)
def sapo(): t = T(.28); return np.tanh(3*som(150+0*t)*(.5+.5*np.sin(2*np.pi*38*t)))*np.sin(np.pi*t/.28)
for i, n in enumerate(L):
    q = i*B; D = 3.25; t = T(D); r = lambda a, b: q+g.uniform(a, b)
    if n == 'pantano': cama(q, ru(D, 150, 900), .10); [poe(r(0, 85), grilo(g.uniform(3600, 4600)), .07, g.uniform(-.8, .8)) for _ in range(22)]; [poe(q+k, sapo(), .16, p) for k, p in ((22, -.6), (31, -.6), (58, .5), (66, .5))]; [poe(r(5, 80), sn(g.uniform(500, 900), .3, 22), .14, .3) for _ in range(5)]
    elif n == 'cidade': cama(q, ru(D, 1200, 9000), .16); cama(q, ru(D, 40, 220), .30); cama(q, som(100+0*t)*.5+som(200+0*t)*.3, .030); [poe(r(0, 88), sn(g.uniform(1500, 4200), .08, 70), .10, g.uniform(-.9, .9)) for _ in range(60)]; x = T(1.6); poe(q+34, ru(1.6, 80, 900)*np.exp(-((x-.8)/.35)**2), .40, .5)
    elif n == 'abandonada': cama(q, ru(D, 120, 700)*(.6+.4*np.sin(t*1.8)), .24); [poe(q+k+j*4, passaro(f), .09, p) for k, f, p in ((12, 2600, -.5), (44, 3100, .6), (70, 2400, -.3)) for j in range(3)]; x = T(1.); poe(q+50, som(210+40*np.sin(x*5))*np.sin(np.pi*x)*(.6+.4*np.sin(x*170)), .05, -.6)
    elif n == 'deserto': cama(q, ru(D, 250, 1500)*(.55+.45*np.sin(t*2.2+1)), .30); cama(q, ru(D, 3000, 9000)*(.5+.5*np.sin(t*2.2+1)), .06)
    elif n == 'neve': cama(q, ru(D, 300, 1100)*(.6+.4*np.sin(t*1.5)), .20); [poe(r(4, 80), sn(g.choice([1568, 1976, 2349, 2637, 3136]), 1.2, 4), .05, g.uniform(-.7, .7)) for _ in range(9)]
    elif n == 'vulcao': cama(q, np.tanh(2*ru(D, 25, 130)), .55); [poe(r(0, 86), estalo(.25), .16, g.uniform(-.7, .7)) for _ in range(12)]; [poe(r(0, 80), sn(g.uniform(70, 130), .35, 12), .35, .4) for _ in range(8)]; poe(q+40, boom(1.6, 70, 25), .55)
    elif n == 'gruta': cama(q, som(110+0*t)*.5+som(165+0*t)*.3+som(220.7+0*t)*.3, .07); [poe(r(2, 80), sn(g.choice([1046, 1318, 1568, 2093, 2637]), 1.4, 3.2), .07, g.uniform(-.8, .8)) for _ in range(10)]; [poe(q+k+j*7, sn(1250, .3, 26), .20/(1+j*1.3), .5*(-1)**j) for k in (14, 52, 71) for j in range(4)]
    elif n == 'reino': cama(q, ru(D, 400, 5000), .12); [poe(q+k+j*4, passaro(f), .08, p) for k, f, p in ((8, 2900, .5), (36, 3300, -.6), (62, 2700, .3)) for j in range(4)]
    [poe(q+8+j*3, sn(f, .9, 5)+.4*sn(2*f, .9, 8), .15) for j, f in enumerate((659, 988, 1319))]; i and poe(q-7, sopro(.5, 300, 3500), .30)
for d, v in ((3300, .16), (6200, .09)): e = np.zeros_like(o); e[d:] = o[:-d]; o = o+e*v
o = np.tanh(o*1.25)*.88; o[-int(.4*R):] *= np.linspace(1, 0, int(.4*R))[:, None]
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes())
