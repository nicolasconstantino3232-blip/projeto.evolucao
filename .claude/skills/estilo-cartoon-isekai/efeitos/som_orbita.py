"""Som da volta da câmera (5 s): poder crescendo, vento circular, passagens de tronco, estalos. python som_orbita.py saida.wav"""
import os, sys; src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'som_luta.py')).read(); exec(src[:src.index('poe(0, ru(13')])
D = 5.; t = T(D); u = t/D; N = int(R*D); o = np.zeros((N, 2))
g1 = np.tanh(2*(som(48+70*u**2)+.5*som(96+142*u**2)))*(.05+.95*u**1.6); v = ru(D, 120, 1500)*(.25+.75*u); p = np.sin(2*np.pi*u*1.0-1.2)
o[:, 0] = .30*g1+.34*v*(1-p)**.5; o[:, 1] = .30*g1+.34*v*(1+p)**.5; ag = som(300*(5.5**u))*u**3*.10; o += ag[:, None]
for q, pan in ((3, .6), (10, -.5), (34, .5)): poe(q, sopro(.35, 150, 900), .55, pan)   # tronco passando rente
for q in range(48, 148, 7): poe(q, estalo(.2), .10+.16*q/150, .7*np.sin(q))
for q in range(10, 150, 11): poe(q, boom(.6, 70, 38), .18+.34*q/150)
poe(141, sobe(.3, 400, 2600), .5); e = np.zeros_like(o); [e.__setitem__(slice(d, None), e[d:]+o[:-d]*v_) for d, v_ in ((2600, .16), (5100, .10))]; o = np.tanh((o+e)*.95)*.86
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes())
