"""SOM DA PARTE 3: python3 parte3_som.py saida.wav. Cada som no quadro em que a coisa acontece."""
import som_parte; exec(som_parte.abre('parte3', 35.8))
def fogareu(d, forca=1.): k = T(d); return (ru(d, 60, 900)*(.7+.3*np.interp(k, np.linspace(0, d, int(d*14)+2), g.uniform(-1, 1, int(d*14)+2)))*1.3+ru(d, 900, 5000)*.35)*forca
def estalo(): return tique(g.uniform(.3, 1.2))
def crepita(a, b, v=.08, dens=9): n = int((b-a)*dens); [poe(OUT, t, estalo(), v*g.uniform(.4, 1.3), g.uniform(-.7, .7), .3) for t in g.uniform(a, b, n)]; d = b-a; k = T(d); poe(OUT, a, fogareu(d)*np.minimum(1, k*8)*np.minimum(1, (d-k)*8), v*.8, 0, .2)
def main():
    voz(); mata_som(35.4); S = lambda c: (lambda q: A(c, q)); pas = lambda c, L, v=.34, p=0: [poe(OUT, A(c, q), passo(), v, p, .2) for q in L]
    # 1. o sopro: puxa o ar, solta, a gordura pinga e continua queimando
    a = S('sopro'); poe(OUT, a(4), ru(1.05, 200, 3400)*(T(1.05)/1.05)**1.6, .34, .1, .4); poe(OUT, a(38), baque(1., 42, 1.0), .75, 0, .5); d = 3.35; k = T(d); poe(OUT, a(38), fogareu(d)*np.minimum(1, k*20)*np.minimum(1, (d-k)*3.5), .52, 0, .4); poe(OUT, a(38), rugido(1.1, (70, 110, 95, 60)), .38, .1, .4)
    [poe(OUT, a(48+i*7.5+20), ploc(300+40*(i % 4)), .22, g.uniform(-.6, .6), .3) for i in range(11)]; poe(OUT, a(92), ploc(240), .40, .2, .3); crepita(a(70), a(153), .10); poe(OUT, a(30), pano(.2), .22)
    # 2. o guarda: sobe batendo a escada, acena, abaixa, volta com o balde, joga
    a = S('guarda'); crepita(a(0), a(157), .09); [poe(OUT, a(q), madeira(f), v, -.35, .3) for q, f, v in ((3, 620, .30), (7, 700, .34), (11, 640, .38), (15, 560, .46))]; [poe(OUT, a(q), pano(.17, 400, 3000), .13, -.3) for q in (56, 62, 68, 74, 80)]; poe(OUT, a(108), metal(520, .4, 8), .20, -.3, .3); poe(OUT, a(119), metal(610, .5, 7), .24, -.3, .3); poe(OUT, a(118), agua_som(.5), .15, -.3); poe(OUT, a(134), pano(.3), .24, -.2); poe(OUT, a(141), agua_som(.8), .42, -.1, .4)
    # 3. câmera lenta: tudo grave e arrastado, uma batida no X
    a = S('aguanao'); d = 2.65; k = T(d); poe(OUT, a(0), fil(agua_som(d), 60, 900)*np.minimum(1, k*6), .55, 0, .5); poe(OUT, a(0), som(curva(d, (0, 96), (d, 40)))*np.minimum(1, (d-k)*8), .24, 0, .4); poe(OUT, a(41), baque(1., 60, .5), .55, 0, .4); poe(OUT, a(41), np.sign(som(np.full(int(.34*R), 116.)))*np.exp(-T(.34)*5), .15, 0, .3); [poe(OUT, a(q), baque(1., 50, .3), .24, 0, .3) for q in (8, 26, 60, 72)]
    # 4. a gota no óleo: mergulha, chia, vira vapor, explode
    a = S('oleo'); poe(OUT, a(0), som(curva(.3, (0, 1500), (.3, 500)))*np.exp(-T(.3)*2), .10, 0, .3); poe(OUT, a(9), ploc(260), .55, 0, .4); poe(OUT, a(9), agua_som(.3), .20); d = 5.0; k = T(d); poe(OUT, a(0), fogareu(d)*np.minimum(1, k*8)*np.minimum(1, (d-k)*20), .11, 0, .3); [poe(OUT, a(q), bolha_(), .16, g.uniform(-.5, .5), .4) for q in range(12, 32, 2)]; poe(OUT, a(31), ru(.5, 2500, 10000)*(T(.5)/.5)**.6, .24, 0, .3)
    poe(OUT, a(39), baque(1., 60, .6), .60, 0, .5); d = 1.4; poe(OUT, a(39), ru(d, 1200, 9000)*np.exp(-T(d)*1.6), .26, 0, .5); poe(OUT, a(40), som(curva(1.3, (0, 110), (1.3, 330)))*np.minimum(1, T(1.3)*6), .12, 0, .3); poe(OUT, a(79), baque(1., 38, 1.1), .80, 0, .6); [poe(OUT, a(82+i*3.4), espada(.24)*.6, .20, g.uniform(-.8, .8), .3) for i in range(16)]; d = 1.6; poe(OUT, a(103), fogareu(d)*(T(d)/d)**1.5, .60, 0, .5)
    # 5. a bola de fogo passa, fica o silêncio, um 'puf'
    a = S('bola'); poe(OUT, a(0), baque(1., 34, 1.5), 1.0, 0, .8); poe(OUT, a(0), fogareu(1.5)*np.exp(-T(1.5)*2.4), .75, 0, .7); d = 1.5; poe(OUT, a(6), np.sin(P2*3900*T(d))*np.exp(-T(d)*2.2)*np.minimum(1, T(d)*10), .035, 0, .3); crepita(a(20), a(89), .05, 6); poe(OUT, a(40), pano(.4, 300, 1500), .10, -.2); poe(OUT, a(57), pano(.22, 250, 2200), .24, -.2, .2); [poe(OUT, a(q), madeira(f), .22, -.35, .3) for q, f in ((70, 520), (77, 480), (84, 440))]
    # 6. a tampa: o fogo engole o ar, TUM, abafa e morre
    a = S('tampa'); d = 53/30; k = T(d); poe(OUT, a(0), fogareu(d)*np.minimum(1, k*8), .15, 0, .3); [poe(OUT, a(q), ploc(520-60*i), .30, 0, .3) for i, q in enumerate((16, 30, 52))]; poe(OUT, a(44), espada(.3)*.6, .20, .1); poe(OUT, a(54), metal(330, 1.3, 4), .42, 0, .6); poe(OUT, a(54), baque(1., 70, .5), .60, 0, .4); d = 66/30; k = T(d); poe(OUT, a(55), fil(fogareu(d), 60, 500)*(1-k/d)**.8, .22, 0, .1); [poe(OUT, a(q), ploc(460-40*i), .22, 0, .1) for i, q in enumerate((70, 79, 87, 95))]
    [poe(OUT, a(q), tique(.5), .14, g.choice((-.6, .6)), .3) for q in range(62, 112, 10)]; poe(OUT, a(120), ru(.5, 1500, 7000)*np.exp(-T(.5)*7), .20, 0, .5); [poe(OUT, a(123)+i*.06, bip((784, 1047, 1319)[i], .2), .18, 0, .5) for i in range(3)]
    # 7. a ideia: quase silêncio, bolhas, um brilho
    a = S('ideia'); [poe(OUT, a(q), bolha_(), .14, g.uniform(-.4, .4), .5) for q in range(4, 110, 9)]; [poe(OUT, a(36)+i*.27, bip((1319, 1568, 2093)[i], .25)*.7, .13, .1, .6) for i in range(3)]; d = 1.2; poe(OUT, a(28), formante(garganta(d, curva(d, (0, 52), (d, 60)), .7), ((170, 1.), (400, .5)))*np.sin(np.pi*T(d)/d), .30, .3, .5); poe(OUT, a(72), metal(2600, .7, 7), .09, 0, .6)
    # 8. arranca e enfia
    a = S('arranca'); pas('arranca', (2, 12, 22, 32), .60); [poe(OUT, a(q), metal(700, .25, 14), .08, .2, .2) for q in (7, 17, 27, 37)]; poe(OUT, a(14), rugido(.9, (80, 130, 120, 80)), .30, 0, .5)
    a = S('enfia'); d = .85; poe(OUT, a(0), ru(d, 300, 4200)*(1-T(d)/d)**.6, .30, 0, .3); poe(OUT, a(9), espada(.42), .55, .1, .4); poe(OUT, a(29), pano(.22), .20); pas('enfia', (31, 33), .45); poe(OUT, a(39), pano(.2), .30); poe(OUT, a(45), metal(470, 1.1, 4.5), .55, 0, .6); poe(OUT, a(45), baque(1., 50, .9), .95, 0, .5); poe(OUT, a(46), melado(.5, 180), .50, 0, .3); poe(OUT, a(48), ru(1.2, 900, 7000)*np.exp(-T(1.2)*3), .20, 0, .3); [poe(OUT, a(q), bolha_(), .18, g.uniform(-.7, .7), .5) for q in g.uniform(48, 110, 24)]; d = 1.2; poe(OUT, a(58), fil(rugido(d, (90, 140, 130, 90)), 80, 600), .42, .1, .3); [poe(OUT, a(q), metal(470, .2, 20), .14, .1, .3) for q in (67, 76, 84)]
    # música: tensão no sopro, marcha do guarda, silêncio, explicação saltitante, suspense, corrida
    B = .345
    for j in range(15): poe(MU, .1+j*B, tambor(.7 if j % 4 else 1.), .20, 0, .3); poe(MU, .1+j*B, pizz((33, 33, 36, 33, 38, 33, 36, 32)[j % 8], .5), .24, -.1, .3)
    for j in range(15): q = A('guarda', 14)+j*B; poe(MU, q, pizz((48, 43)[j % 2], .5), .24, -.15, .25); j < 12 and poe(MU, q+B/2, pizz((60, 64, 67, 64, 62, 65)[j % 6], .35), .13, .25, .3)
    for j in range(13): q = A('oleo', 0)+j*B; poe(MU, q, pizz((45, 48, 44, 47, 43, 46, 42, 45)[j % 8]+(j > 6), .5), .22, -.15, .25)
    for j in range(14): q = A('tampa', 0)+j*B; poe(MU, q, pizz((48, 55, 52, 55, 50, 57, 53, 57)[j % 8], .6), .24, -.15, .25); j < 12 and poe(MU, q+B/2, pizz((64, 67, 72, 67, 65, 69, 74, 69)[j % 8], .35), .11, .25, .3)
    poe(MU, A('tampa', 123), metais((60, 64, 67), .5), .16, 0, .5); [poe(MU, A('ideia', 2)+j*.5, pizz((40, 43, 45, 46)[j % 4], .5), .22, 0, .4) for j in range(5)]; poe(MU, A('ideia', 72), metais((52, 59, 64, 68), .7), .18, 0, .6)
    for j in range(8): poe(MU, A('arranca', 0)+j*B/2, tambor(1.), .30, 0, .3); poe(MU, A('arranca', 0)+j*B/2, pizz((45, 45, 48, 45, 50, 45, 51, 52)[j], .3), .26, 0, .3)
    poe(MU, A('enfia', 45), metais((45, 52, 57, 61, 64), 1.2), .30, 0, .6)
    fecha(sys.argv[1])
main()
