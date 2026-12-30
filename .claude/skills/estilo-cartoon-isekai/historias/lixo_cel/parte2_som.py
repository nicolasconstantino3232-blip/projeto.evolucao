"""SOM DA PARTE 2: python3 parte2_som.py saida.wav. Cada som no quadro em que a coisa acontece."""
import som_parte; exec(som_parte.abre('parte2', 26.4))
from parte2 import M_SABAO
def main():
    voz(); mata_som(26.2); pas = lambda c, L, v=.34, p=0: [poe(OUT, A(c, q), passo(), v, p, .2) for q in L]
    # 1. a baba: incha, estica, cai na luva; o balde vira; a água corre e não leva nada
    poe(OUT, A('baba', 2), melado(.75, 150), .30, .2, .3); poe(OUT, A('baba', 24), melado(.42, 330), .30, .2, .3); poe(OUT, A('baba', 37), ploc(300), .55, 0, .3); poe(OUT, A('baba', 37), melado(.30, 180), .50, 0, .2); poe(OUT, A('baba', 37), baque(1., 80, .3), .28)
    poe(OUT, A('baba', 50), metal(760, .4, 9), .10, .2, .3); poe(OUT, A('baba', 52), pano(.3), .12); poe(OUT, A('baba', 69), agua_som(.75), .40, 0, .3); [poe(OUT, A('baba', q), gota_som(g.uniform(600, 1700)), .10, g.uniform(-.5, .5), .4) for q in g.uniform(80, 98, 12)]; poe(OUT, A('baba', 90), metal(700, .5, 7), .09, .3, .4)
    # 2. por dentro da gota: a água escorrega
    d = 82/30; k = T(d); poe(OUT, A('agua', 0), ru(d, 70, 420)*(.6+.4*np.sin(P2*.8*k))*np.minimum(1, (d-k)*8)*np.minimum(1, k*8), .13, 0, .5); [poe(OUT, A('agua', q), ploc(f), .22, p, .4) for q, f, p in ((10, 700, -.4), (22, 820, .4), (34, 620, -.2), (46, 900, .3))]; poe(OUT, A('agua', 4), espada(.3)*.5, .16)
    # 3. eca: o fio estica e arrebenta; o sabonete brilha
    poe(OUT, A('eca', 1), melado(.55, 210), .28, 0, .2); poe(OUT, A('eca', 19), ploc(520), .44, .1, .2); poe(OUT, A('eca', 28), pano(.22), .16, .2); [poe(OUT, A('eca', 42)+i*.05, bip((1319, 1568, 2093)[i], .22)*.8, .16, .1, .6) for i in range(3)]
    # 4. o sabonete: chega girando, morde, a água agarra, tudo sobe
    m = M_SABAO; C = lambda q: A('sabao', q); d = 190/30; k = T(d); poe(OUT, C(0), ru(d, 70, 420)*(.6+.4*np.sin(P2*.8*k))*np.minimum(1, (d-k)*8)*np.minimum(1, k*8), .12, 0, .5); poe(OUT, C(0), pano(.7, 200, 1500), .24, -.4, .3); poe(OUT, C(m[1]), ploc(360), .60, 0, .3); poe(OUT, C(m[1]), baque(1., 70, .4), .40); [poe(OUT, C(m[4]-1+i*1.6), gota_som(700+90*i), .22, -.5+.2*i, .4) for i in range(6)]
    [poe(OUT, C(m[4]-2+float(i)), ploc(float(g.uniform(380, 640))), .15, float(g.uniform(-.7, .7)), .3) for i in np.linspace(8, 30, 12)]; poe(OUT, C(m[5]+4), agua_som(1.7), .30, 0, .3); [poe(OUT, C(m[5]+8+4*i), bolha_(), .10, g.uniform(-.6, .6), .6) for i in range(9)]; [poe(OUT, C(m[6]+4)+i*.06, bip((784, 988, 1175, 1568)[i], .2), .20, 0, .5) for i in range(4)]
    # 5. o portão: esfrega, corrente, ferro no chão
    [poe(OUT, A('tranca', i*13+q), cerda(.18)*.7, .17*(1-.10*i), 0, .2) for i in range(6) for q in (0, 6.5)]; [poe(OUT, A('tranca', q)+g.uniform(0, .05), elo(), .12, .5, .4) for q in (56, 60, 66, 71)]; [poe(OUT, A('tranca', 80+i*.5), elo(), .20, .4, .4) for i in range(15)]; d = .30; poe(OUT, A('tranca', 79), ru(d, 200, 2200)*(T(d)/d)**1.5, .30, .1, .3); poe(OUT, A('tranca', 88), ferro_cai(), .50, 0, .7); [poe(OUT, A('tranca', 88)+t, metal(640, .5, 8), v, 0, .5) for t, v in ((.13, .18), (.24, .10))]; pas('tranca', (108, 114, 119), .30)
    # 6. ninguém: ela pula, abana; ele vira e sai
    pas('ninguem', (47, 65), .50, .3); [poe(OUT, A('ninguem', q), pano(.16, 400, 3200), .10, .3) for q in range(2, 74, 9)]; [poe(OUT, A('ninguem', q), pano(.2), .16, .3) for q in (34, 52)]; pas('ninguem', (97, 106), .36, -.5); poe(OUT, A('ninguem', 92), metal(1500, .3, 14), .10, .1, .4); poe(OUT, A('ninguem', 94), metal(1400, .3, 14), .10, .1, .4)
    # 7. zero: tudo cala, um sino, a brasa pega, o bicho sobe respirando
    Z = lambda q: A('zero', q); tiques(A('tranca', 100), Z(14)); poe(OUT, Z(14), metal(147, 2.6, 1.6), .26, 0, .8); poe(OUT, Z(14), baque(1., 34, 1.3), .46, 0, .5); poe(OUT, Z(21), ru(.35, 300, 5200)*np.sin(np.pi*T(.35)/.35)**2, .24, 0, .4); d = 2.9; k = T(d); poe(OUT, Z(20), ru(d, 300, 2600)*np.minimum(1, k*1.2)*np.minimum(1, (d-k)*8)*(.7+.3*np.sin(P2*1.3*k)), .10, 0, .4); [poe(OUT, Z(20)+g.uniform(0, 2.7), tique(g.uniform(.35, 1.1)), .06, g.uniform(-.8, .8), .4) for _ in range(40)]
    d = 1.15; poe(OUT, Z(28), formante(garganta(d, curva(d, (0, 40), (d, 62)), .8), ((170, 1.), (400, .5)))*np.sin(np.pi*T(d)/d)**1.2, .85, 0, .5); poe(OUT, Z(57), ru(.5, 200, 3200)*np.sin(np.pi*(T(.5)/.5)**.5)**1.6, .34, 0, .4); poe(OUT, Z(92), rugido(.52, (60, 90, 120, 140))*T(.52)/.52, .50, .2, .4); poe(OUT, Z(76), pano(.2), .10, .2)
    # música: fagote maroto, explicação saltitante, silêncio na corrente, corda esticada no zero
    B = .345; b_ = (45, 52, 48, 52, 43, 50, 47, 50)
    for j in range(23): q = .05+j*B; poe(MU, q, pizz(b_[j % 8], .7), .24, -.15, .25); j % 2 and poe(MU, q, pizz(b_[j % 8]+16, .4)+pizz(b_[j % 8]+19, .4), .08, .25, .25)
    for j in range(17): q = A('sabao', 0)+j*B; poe(MU, q, pizz((48, 55, 52, 55, 50, 57, 53, 57)[j % 8], .6), .24, -.15, .25); poe(MU, q+B/2, pizz((64, 67, 72, 67, 65, 69, 74, 69)[j % 8], .35), .11, .25, .3)
    poe(MU, C(m[6]), metais((60, 64, 67, 72), .5), .16, 0, .5)
    for j in range(8): poe(MU, A('tranca', 2)+j*B, pizz((45, 52, 48, 52, 43, 50, 44, 51)[j], .7), .22, -.15, .25)
    poe(MU, A('tranca', 88), metais((33, 39, 45), .8), .24, 0, .6); [poe(MU, A('tranca', 102)+j*.5, pizz((40, 41, 40, 39, 40, 41, 40, 39, 38)[j], .5), .24, 0, .4) for j in range(9)]
    d = 2.9; k = T(d); [poe(MU, Z(20), sum(np.sin(P2*440*2**((n_-69)/12)*h*k+.6*np.sin(P2*6*k))/h for h in (1, 2, 3, 4))*.25*(k/d)**1.4*np.minimum(1, (d-k)*20), .16, p, .4) for n_, p in ((57, -.4), (58, .4), (64, 0))]; poe(MU, Z(20), som(np.full(int(d*R), 41.))*(k/d), .30)
    fecha(sys.argv[1])
main()
