"""SOM DA PARTE 4: python3 parte4_som.py saida.wav. Cada som no quadro em que a coisa acontece."""
import som_parte; exec(som_parte.abre('parte4', 38.2))
def fogareu(d, forca=1.): k = T(d); return (ru(d, 60, 900)*(.7+.3*np.interp(k, np.linspace(0, d, int(d*14)+2), g.uniform(-1, 1, int(d*14)+2)))*1.3+ru(d, 900, 5000)*.35)*forca
def brilho_(t, v=.12, n=5, base=1319): [poe(OUT, t+i*.055, bip(base*2**(q/12), .3)*.7, v, g.uniform(-.5, .5), .6) for i, q in enumerate((0, 4, 7, 12, 16)[:n])]
def passaro(t, v=.05): [poe(OUT, t+i*.13, som(curva(.10, (0, 2600+300*i), (.05, 3700), (.10, 2900)))*np.sin(np.pi*T(.10)/.10), v, g.uniform(-.8, .8), .6) for i in range(int(g.integers(2, 5)))]
def ronco(d=1.1): k = T(d); return fil(ru(d, 60, 500)*(.6+.4*np.sin(P2*26*k)), 60, 420)*np.sin(np.pi*k/d)**.7
def main():
    voz(); mata_som(37.8); S = lambda c: (lambda q: A(c, q))
    # 1. enche o peito, a garganta ronca subindo… e sai bolha
    a = S('bolha'); d = 2.75; k = T(d); poe(OUT, a(4), ru(d, 200, 3400)*(k/d)**1.8, .30, .1, .4); poe(OUT, a(10), fil(fogareu(d), 60, 1400)*(k/d)**1.4, .30, .1, .3); poe(OUT, a(20), rugido(1.9, (60, 78, 100, 128)), .26, .1, .3)
    poe(OUT, a(88), melado(.7, 150), .60, 0, .4); poe(OUT, a(88), metal(470, .9, 5), .30, -.3, .5); [poe(OUT, a(88)+q, bolha_(), g.uniform(.16, .32), g.uniform(-.7, .7), .5) for q in np.sort(g.uniform(0, 1.35, 30))]; [poe(OUT, a(q), ploc(f), .30, p, .4) for q, f, p in ((90, 220, 0), (96, 300, .4), (103, 260, -.4), (112, 340, .2))]; poe(OUT, a(118), metal(420, .5, 9), .22, -.6, .5)
    # 2. uma pata, a outra, a barriga, o queixo
    a = S('escorrega'); [(poe(OUT, a(q), som(curva(.42, (0, 420), (.18, 1500), (.42, 700)))*np.sin(np.pi*T(.42)/.42), .16, p, .3), poe(OUT, a(q), melado(.4, 200), .45, p, .3)) for q, p in ((16, -.4), (27, .4))]; poe(OUT, a(24), rugido(.7, (150, 210, 170, 110)), .30, .1, .4)
    poe(OUT, a(42), baque(1., 34, 1.4), 1.0, 0, .7); poe(OUT, a(42), ru(1.2, 100, 2200)*np.exp(-T(1.2)*3.2), .34, 0, .5); poe(OUT, a(51), baque(1., 52, .6), .55, 0, .4); poe(OUT, a(53), madeira(240), .30, .1, .3); [poe(OUT, a(q), bolha_(), .14, g.uniform(-.7, .7), .5) for q in g.uniform(44, 110, 14)]; d = 1.3; poe(OUT, a(66), fil(rugido(d, (100, 84, 66, 48)), 60, 500)*(1-T(d)/d)**.5, .32, .1, .4); poe(OUT, a(88), som(curva(.8, (0, 520), (.8, 90)))*np.exp(-T(.8)*2), .10, 0, .5)
    # 3. o relógio: três bipes, zero… silêncio. depois a mata acorda
    a = S('naovoltou'); [poe(OUT, a(q), bip(880, .14), .24, 0, .3) for q in (14, 44)]; poe(OUT, a(74), bip(880, .55), .30, 0, .4); [poe(OUT, a(q), baque(1., 48, .22), .26, 0, .2) for q in (2, 9, 24, 31, 46, 53, 66, 72)]; poe(OUT, a(86), ronco(1.1), .20, .3, .3); poe(OUT, a(108), madeira(180), .20, 0, .4); poe(OUT, a(124), metal(560, .4, 9), .20, 0, .3); brilho_(a(108), .11)
    # 4. bate as luvas
    a = S('limpei'); [(poe(OUT, a(q), pano(.10, 500, 5000), .42, 0, .2), poe(OUT, a(q), tique(.6), .22, 0, .2)) for q in (10, 18, 26)]; poe(OUT, a(20), ronco(1.2), .15, .4, .3); poe(OUT, a(82), ronco(1.), .13, .4, .3); [poe(OUT, a(q), bip(f, .3)*.6, .08, .4, .7) for q, f in ((44, 2093), (56, 2637), (84, 2349))]; poe(OUT, a(72), ploc(520), .24, 0, .3)
    # 5. as duas luzes
    a = S('poderes'); d = 2.1; k = T(d); poe(OUT, a(20), (som(curva(d, (0, 262), (d, 523)))+som(curva(d, (0, 330), (d, 659)))*.7)*np.sin(np.pi*k/d)**.8, .10, -.4, .7); poe(OUT, a(20), ru(d, 900, 7000)*np.sin(np.pi*k/d), .09, .4, .6); poe(OUT, a(22), baque(1., 60, .6), .34, 0, .5); poe(OUT, a(84), fogareu(.9)*np.exp(-T(.9)*2.5), .34, .4, .4); poe(OUT, a(84), pano(.4, 300, 3500), .28, -.4, .4); brilho_(a(85), .13); poe(OUT, a(96), ploc(560), .22, 0, .3)
    poe(OUT, a(126), fogareu(.6)*np.exp(-T(.6)*3), .30, .4, .3); [poe(OUT, a(q), pano(.18, 300, 3000), .26, -.4, .3) for q in (155, 162, 169)]
    # 6. o portão derrete, o saco pega fogo
    a = S('ladoa'); d = 3.95; k = T(d); poe(OUT, a(0), fogareu(d)*np.minimum(1, k*6)*np.minimum(1, (d-k)*8), .24, 0, .3); poe(OUT, a(10), ru(1.6, 3000, 10000)*np.exp(-T(1.6)*1.5), .13, -.4, .3); poe(OUT, a(26), metal(140, 1.8, 2.2), .22, -.3, .5); [poe(OUT, a(q), melado(.28, 160), .18, -.4, .3) for q in range(24, 64, 7)]; poe(OUT, a(64), fogareu(1.2)*np.exp(-T(1.2)*1.6), .34, .4, .4); poe(OUT, a(70), pano(.25), .22); [poe(OUT, t, estalo(), .12, .4, .3) for t in np.linspace(a(64), a(116), 16)]
    # 7. voa; a torcida vira e fotografa
    a = S('ladob'); [poe(OUT, a(q), pano(.34, 90, 1100), .46, 0, .4) for q in range(4, 118, 16)]; poe(OUT, a(0), ru(3.6, 200, 1800)*np.minimum(1, T(3.6)*2), .06, 0, .4); multidao = lambda d: sum(formante(garganta(d, curva(d, (0, f), (d*.4, f*1.25), (d, f*1.05)), .3), ((620, 1.), (1100, .6)))*np.sin(np.pi*T(d)/d)**.6 for f in (140, 176, 208, 236, 262)); poe(OUT, a(70), multidao(1.5), .16, 0, .7); [poe(OUT, a(82+d_*3+26*j), tique(1.4), .26, p, .2) for d_, p in ((0, -.8), (7, -.4), (3, 0), (9, .4), (5, .8)) for j in range(2) if 82+d_*3+26*j < 118]
    # 8. a escolha
    a = S('escolha'); poe(OUT, a(27), fogareu(.7)*np.exp(-T(.7)*3), .32, .4, .3); poe(OUT, a(27), ploc(420), .24, .3, .3); poe(OUT, a(49), pano(.3, 300, 3200), .32, -.4, .3); poe(OUT, a(49), ploc(560), .24, -.3, .3); poe(OUT, a(81), ploc(660), .26, 0, .3); [poe(OUT, a(q), bip(f, .10)*.7, .13, p, .3) for q, f, p in ((106, 659, .4), (130, 784, -.4), (154, 659, .4), (178, 784, -.4))]
    [passaro(t) for t in (A('naovoltou', 112), A('naovoltou', 140), A('limpei', 38), A('poderes', 6), A('poderes', 112), A('escolha', 86), A('escolha', 164))]
    # música: tensão, silêncio no zero, alívio, encanto, dois temas (fogo grave, asas agudo) e a pergunta no ar
    B = .345
    for j in range(8): poe(MU, .1+j*B, tambor(.8), .22, 0, .3); poe(MU, .1+j*B, pizz((40, 41, 43, 44, 46, 47, 49, 50)[j], .4), .24, 0, .3)
    poe(MU, A('escorrega', 42), metais((36, 43, 48), .9), .24, 0, .6); [poe(MU, A('naovoltou', q), tambor(.6), .16, 0, .4) for q in (14, 44)]
    for j, q in enumerate((60, 64, 67, 72)): poe(MU, A('naovoltou', 106)+j*.17, pizz(q, .9), .20, g.uniform(-.3, .3), .6)
    poe(MU, A('naovoltou', 122), metais((60, 64, 67, 72), 1.0), .17, 0, .7)
    for j in range(10): q = A('limpei', 0)+j*B; poe(MU, q, pizz((48, 55, 52, 55)[j % 4], .5), .20, -.15, .3)
    for j in range(17): q = A('poderes', 0)+j*B; poe(MU, q, pizz((45, 52, 57, 60, 41, 48, 53, 57)[j % 8], .7), .20, -.15, .5); poe(MU, q+B/2, pizz((69, 72, 76, 72, 65, 69, 72, 69)[j % 8], .5), .10, .25, .6)
    for j in range(11): q = A('ladoa', 0)+j*B; poe(MU, q, tambor(.8), .20, 0, .3); poe(MU, q, pizz((38, 38, 41, 38, 44, 38, 41, 37)[j % 8], .5), .24, 0, .3)
    for j in range(11): q = A('ladob', 0)+j*B; poe(MU, q, pizz((48, 55, 60, 64, 50, 57, 62, 65)[j % 8], .7), .20, -.1, .5); poe(MU, q+B/2, pizz((76, 79, 84, 79, 77, 81, 86, 81)[j % 8], .4), .10, .3, .6)
    for j in range(16): poe(MU, A('escolha', 4)+j*B, pizz((45, 52, 57, 52, 43, 50, 55, 50)[j % 8], .6), .20, -.1, .4)
    poe(MU, A('escolha', 178), metais((57, 64, 69, 71), .9), .20, 0, .7)
    fecha(sys.argv[1])
def estalo(): return tique(g.uniform(.3, 1.2))
main()
