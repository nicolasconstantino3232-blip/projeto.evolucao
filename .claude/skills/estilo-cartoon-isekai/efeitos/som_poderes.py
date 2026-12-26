"""Som sintetizado dos 16 poderes. python som_poderes.py saida.wav poder1 poder2 ... (2,5 s cada, na ordem do vídeo)"""
import os, sys; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'som_luta.py')).read(); exec(src[:src.index('poe(0, ru(13')])
L = sys.argv[2:]; B = 75; DUR = lambda n: 217 if n == 'animais' else 75; N = int(R/30*sum(map(DUR, L))); o = np.zeros((N, 2)); sn = lambda f, d, k: np.sin(2*np.pi*f*T(d))*np.exp(-T(d)*k)
def cai(d, f0, f1): t = T(d); u = t/d; return som(f0*(f1/f0)**u)*(1-u)**1.5
def treme_(d, f, v, p): t = T(d); return som(f+p*np.sin(2*np.pi*v*t))*np.sin(np.pi*np.clip(t/d, 0, 1))**.6
def sino(f, d=1.4): return sn(f, d, 3.5)+.5*sn(f*2.01, d, 5)+.25*sn(f*3.02, d, 8)
def grito(d): t = T(d); f = 330*(1+.04*np.sin(2*np.pi*6*t))*(1.25-.25*np.minimum(1, t*8)); x = sum(som(f*k)*a for k, a in ((1, .6), (2, 1.), (3, .8), (4, .35), (5, .25), (7, .15))); return np.tanh(1.6*x)*np.minimum(1, t*30)*np.minimum(1, (d-t)*7)
def estala(): return ru(.05, 1500, 7000)*np.exp(-T(.05)*90)+sn(1900, .05, 90)*.6
for i, n in enumerate(L):
    q = sum(map(DUR, L[:i])); P = lambda f, s, v=1., p=0.: poe(q+f, s, v, p)
    if i: P(-3, sopro(.35, 300, 4000), .28)
    P(8, sn(784, .5, 9)+.5*sn(1175, .5, 9), .10)
    if n == 'invisibilidade': P(18, estala(), .8); P(18, cai(.8, 2600, 300)*.5+ru(.8, 3000, 9000)*np.exp(-T(.8)*4)*.4, .35); P(50, sobe(.45, 300, 2400), .30); P(62, sino(1568, .8), .14); [P(k, sn(g.uniform(2500, 5000), .05, 80), .10, g.uniform(-.5, .5)) for k in range(28, 50, 2)]
    elif n == 'clones': P(6, sobe(.6, 200, 900), .28); P(24, boom(.7, 170, 60), .75); [P(27+k*2, boom(.3, 260-30*k, 110), .35, (-.6, .6, -.8, .8)[k]) or P(27+k*2, ru(.3, 600, 5000)*np.exp(-T(.3)*14), .35, (-.6, .6, -.8, .8)[k]) for k in range(4)]; P(42, sino(1319, .8), .12)
    elif n == 'camuflagem': [P(16+k, sn(500+k*28, .06, 60), .12, g.uniform(-.4, .4)) for k in range(0, 28, 1)]; t = T(.85); P(43, np.tanh(3*som(210+25*np.sin(2*np.pi*3*t)))*np.sin(np.pi*t/.85), .06, .4); P(66, sobe(.25, 400, 1500), .2)
    elif n == 'agua': P(6, ru(1.5, 250, 1600)*np.sin(np.pi*T(1.5)/1.5), .35); [P(k, som(g.uniform(400, 700)*(1+1.2*T(.09)/.09))*np.exp(-T(.09)*22), .16, g.uniform(-.6, .6)) for k in range(12, 50, 3)]; P(52, sopro(.4, 200, 3000), .5); P(58, ru(.9, 300, 7000)*np.exp(-T(.9)*5), .8); P(58, boom(.8, 110, 45), .6)
    elif n == 'regeneracao': [P(20+k*4, sino(f, 1.2), .13, (-1)**k*.3) for k, f in enumerate((523, 659, 784, 1047, 1319, 1568, 2093))]; P(18, treme_(1.3, 440, 6, 8), .07); P(56, sino(2093), .15); P(0, sn(65, .15, 20), .4); P(9, sn(62, .15, 20), .35)
    elif n == 'magnetismo': t = T(1.4); P(12, np.tanh(2*som(62+10*t*t))*np.minimum(1, t*4)*(.6+.4*np.sin(2*np.pi*11*t)), .26); [P(k, sn(g.uniform(900, 2800), .3, 18)+.5*sn(g.uniform(3000, 5200), .3, 22), .11, g.uniform(-.7, .7)) for k in range(16, 50, 3)]; P(48, sobe(.27, 100, 900), .4); P(56, boom(.9, 140, 40), .8); [P(56+k*.6, sn(f, .9, 7), .24) for k, f in enumerate((410, 733, 1287, 2110))]
    elif n == 'velocidade': P(3, sobe(.57, 90, 700), .4); P(20, boom(1., 180, 40), .9); [P(k, sopro(.32, 500, 6000), .7, p) for k, p in ((20, .7), (28, 0), (37, 0), (46, 0), (54, -.4))]; [P(20+k*2.5, sn(90, .07, 40), .4) for k in range(17)]; P(61, ru(.35, 900, 6000)*np.exp(-T(.35)*9), .4)
    elif n == 'telecinese': P(8, treme_(1.5, 220, 5, 14)+.5*treme_(1.5, 331, 5, 18), .13); P(14, ru(1.3, 30, 200)*np.sin(np.pi*T(1.3)/1.3), .5); P(54, boom(.9, 150, 40), .8); P(54, sopro(.5, 200, 3000), .7)
    elif n == 'voz': P(3, ru(.72, 900, 5000)*(T(.72)/.72)**2, .38); P(26, grito(1.2), .30); P(26, boom(1.3, 120, 40), .8); P(26, ru(1.25, 80, 2500)*np.minimum(1, (1.25-T(1.25))*4), .5, .4)
    elif n == 'tempo': [P(k, sn(1800 if k % 8 else 1300, .05, 70), .45) for k in (2, 6, 10, 14)]; P(18, boom(1.6, 80, 24), .8); P(18, cai(1., 700, 60), .35); [P(k, sn(1250, .06, 60), .14) for k in (30, 44)]; P(57, sobe(.12, 100, 900), .4); P(60, estala(), .6); P(60, sino(1047), .22); [P(k, sn(1800, .05, 70), .35) for k in (64, 68, 72)]
    elif n == 'transformacao': P(4, sobe(1.38, 55, 420), .5); P(24, estalo(.7), .5); P(46, boom(1., 160, 32), 1.); t = T(.75); P(52, np.tanh(4*(som(66+9*np.sin(t*70))+.8*ru(.75, 90, 1500)))*np.minimum(1, t*20)*np.minimum(1, (.75-t)*5), .5)
    elif n == 'armadura': P(18, boom(1.1, 120, 28), 1.); P(19, ru(.6, 200, 2500)*np.exp(-T(.6)*6), .5); [P(k, boom(.16, g.uniform(180, 300), 90)+.5*ru(.16, 400, 3000)*np.exp(-T(.16)*30), .32, g.uniform(-.5, .5)) for k in range(30, 48, 2)]; P(54, boom(.8, 200, 50), .9); P(54, sn(620, .6, 9)+ru(.6, 1500, 8000)*np.exp(-T(.6)*12), .4)
    elif n == 'teleporte': P(17, estala(), .7); [P(k, cai(.22, 2800, 200), .35, p) or P(k, boom(.3, 200, 60), .4, p) for k, p in ((19, 0), (33, -.6), (47, .6))]; [P(k-2, sobe(.14, 300, 3000), .35, p) for k, p in ((22, -.6), (36, .6), (50, 0))]
    elif n == 'sombras': t = T(2.3); P(3, np.tanh(2*(som(49+0*t)+som(51.5+0*t)*.7))*np.minimum(1, t*1.2)*np.minimum(1, (2.3-t)*4), .28); P(14, ru(1.4, 400, 2500)*np.sin(np.pi*T(1.4)/1.4)*(.6+.4*np.sin(T(1.4)*40)), .16); P(58, np.tanh(3*(som(58-20*T(.6))+ru(.6, 60, 900)))*np.exp(-T(.6)*3), .55); P(58, boom(.7, 90, 28), .6)
    elif n == 'portal': P(9, ru(1.1, 1800, 9000)*(.6+.4*g.random(int(1.1*R)//300+1).repeat(300)[:int(1.1*R)]), .20); P(9, treme_(1.1, 180, 9, 20), .12); P(36, boom(1., 130, 40), .7); P(36, sino(784)+sino(1175), .12); P(40, ru(1.15, 40, 300), .3)
    elif n == 'animais':
        P(3, sobe(.6, 160, 900), .32); [P(k, sino(f_, .9), .16) or P(k, boom(.6, 180, 60), .6) or P(k, sopro(.3, 400, 4000), .4) for k, f_ in ((23, 784), (95, 988), (157, 1175))]
        t = T(.5); P(29, np.tanh(3*(som(92+10*np.sin(t*70))+.8*ru(.5, 150, 1500)))*np.sin(np.pi*t/.5), .28, .1); [P(k, sn(95, .09, 34)+ru(.09, 200, 1500)*np.exp(-T(.09)*40)*.5, .25+.35*np.exp(-((k-62)/9)**2), .7-1.5*np.clip((k-46)/26, 0, 1)+1.2*np.clip((k-74)/12, 0, 1)) for j in range(4) for k in (44+11*j, 45.3+11*j, 48.6+11*j, 50+11*j)]; P(57, sopro(.45, 250, 3000), .5); P(88, sopro(.4, 300, 3000), .4)
        [P(k, sopro(.26, 150, 1400), .22+.25*(k > 140)) for k in (99, 113, 127, 148)]; t = T(.55); [P(k, som(2600+500*np.sin(t*9)-900*t)*np.sin(np.pi*t/.55)**.5, v, p_) for k, v, p_ in ((106, .10, .3), (140, .13, -.2))]; P(150, sopro(.35, 200, 3000), .5)
        t = T(1.05); [P(k, sn(70, .14, 22), .45) for k in (171, 174, 178, 181)]; P(184, np.tanh(5*(som(84+14*np.sin(t*58)-20*t)+.9*ru(1.05, 80, 1300)))*np.minimum(1, t*14)*np.minimum(1, (1.05-t)*3.2), .55); P(186, boom(.9, 80, 30), .5)
    elif n == 'voo': P(8, sobe(.4, 120, 500), .3); P(20, boom(1., 140, 36), .9); P(20, sopro(1.4, 200, 2600), .55); P(62, sobe(.15, 200, 1200), .3); P(63, boom(.55, 200, 45), .9); P(63, sopro(.45, 500, 7000), .7)
for d, v in ((2900, .15), (5600, .08)): e = np.zeros_like(o); e[d:] = o[:-d]; o = o+e*v
o = np.tanh(o*1.15)*.90; o[-int(.25*R):] *= np.linspace(1, 0, int(.25*R))[:, None]
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes())
