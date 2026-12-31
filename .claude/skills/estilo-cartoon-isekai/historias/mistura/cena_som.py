"""SOM DA CENA DO REFEITÓRIO: python3 cena_som.py saida.wav. Vozes e quatro efeitos gravados (som/*.mp3, ElevenLabs) + passos, cadeira, copo e música sintetizados, cada um no quadro em que a coisa acontece."""
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d, os.path.join(_d, '..', 'lixo_cel')]
import falas as FL, dublagem as DB, types; m = types.ModuleType('mist'); m.INI, m.TOTAL = FL.INI, FL.TOTAL; m.VOZES, m.FALA, m.FIM_ = DB.monta(FL.FALAS); sys.modules['mist'] = m
import som_parte; exec(som_parte.abre('mist', FL.TOTAL/30+1.2)); AQ = _d   # as vozes desta série ficam na pasta dela
def grav(n, a=0., b=None, alvo=.16):
    """trecho de um som gravado, no volume pedido"""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{_d}/som/{n}.mp3', '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)[int(a*R):None if b is None else int(b*R)].copy()
    w = int(.05*R); e = np.sqrt((x[:len(x)//w*w].reshape(-1, w)**2).mean(1)); x *= alvo/np.percentile(e, 90); x = np.tanh(x*1.2)/1.2; k = int(.015*R); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); return x
def passo(v=1.): return (baque(1., 78, .22)[:int(.2*R)]*.8+ru(.2, 900, 5000)*np.exp(-T(.2)*55)*.5)*v
def vidro(f=2650): return metal(f, .55, 9)
def vento(d, v=.05): k = T(d); return ru(d, 140, 1400)*(.6+.4*np.sin(P2*.23*k+1))*np.minimum(1, k*4)*np.minimum(1, (d-k)*4)*v*10
def estalido(v=1.): return (madeira(2100)*.6+np.pad(metal(3300, .1, 40), (0, max(0, len(madeira(2100))-int(.1*R))))[:len(madeira(2100))]*.4)*v
def acende(nota=72): d = .5; return np.pad(bip(440*2**((nota-69)/12), .3), (0, int(.5*R)-int(.3*R)))[:int(.5*R)]*.8+som(curva(d, (0, 300), (d, 1400)))*np.exp(-T(d)*9)*.35
def coro(ms, d, v=1.): k = T(d); return sum(np.sin(P2*440*2**((m-69)/12)*(1+.003*np.sin(P2*5*k+m))*k)+.4*np.sin(P2*880*2**((m-69)/12)*k+m) for m in ms)/len(ms)*np.minimum(1, k*2.2)*np.minimum(1, (d-k)*1.6)*v
def episodio():
    S = lambda c: (lambda q: A(c, q)); fim = lambda c: A(c, dict(FL.CORTES)[c]); P_ = lambda c, q, x, v=.3, p=0., e=.3: poe(OUT, A(c, q), x, v, p, e)
    # 1. gancho: vidro estalando, vento, mistério leve
    poe(OUT, 0, vento(fim('gancho')), .10, 0, .3); poe(OUT, 0, grav('vidro', 0, 1.2, .18), .8, 0, .5); [P_('gancho', q, vidro(2300+q*4), .11, (-.5, .5)[i % 2], .8) for i, q in enumerate((6, 40, 74, 118, 160, 200))]
    [poe(MU, t, pizz(m, .7), .20, -.15, .5) for t, m in zip(np.arange(.05, 6.2, .32), (52, 59, 64, 67, 64, 59, 52, 59, 65, 68, 65, 59, 52, 59, 64, 71, 67, 64, 59, 52))]; poe(MU, .05, metais((40, 47), 1.2), .14, 0, .6); P_('gancho', 104, pano(.16, 300, 3000), .16); P_('gancho', 188, pizz(76, .4), .22, 0, .5)
    # 2. o teste
    P_('parede', 0, coro((52, 59, 64), 4.4), .10, 0, .7); [P_('parede', q, passo(.8), .16, .1, .6) for q in (10, 30, 52)]; [poe(MU, t, pizz(m, .6), .20, .1, .5) for t, m in zip(np.arange(A('parede', 2), A('cola', 60), .30), (60, 64, 67, 72, 71, 67, 64, 62)*5)]; [poe(MU, t, tambor(.6), .16, 0, .3) for t in np.arange(A('parede', 2), A('cola', 60), .60)]
    for c, q, m, x, p in (('toque', 3, 72, grav('fogo', 0, .7, .22), -.3), ('toque', 22, 76, som(curva(.6, (0, 520), (.6, 180)))*np.exp(-T(.6)*4)*.5, 0), ('toque', 37, 79, som(curva(.9, (0, 60), (.9, 190)))*np.sin(np.pi*T(.9)/.9)*.7, .3), ('cola', 6, 81, ploc(300), 0)): P_(c, q, baque(1., 80, .2), .26, p, .4); P_(c, q, acende(m), .26, p, .6); P_(c, q, x, .55, p, .4)
    [P_('cola', q, melado(.35, 300+q*3), .34, 0, .3) for q in (34, 44, 55)]; [P_('cola', q, pano(.14, 300, 2600), .22) for q in (34, 44, 55)]
    for q in (13, 41): P_('tenta', q, baque(1., 95, .18), .26, 0, .6)
    P_('tenta', 76, baque(1., 70, .3), .36, 0, .6); P_('tenta', 78, madeira(300), .20, 0, .6); [P_('tenta', q, pizz(m, .5), .16, 0, .6) for q, m in ((18, 60), (28, 59), (46, 57), (56, 55), (88, 48))]
    P_('sentenca', 0, coro((45, 52, 57), 3.8), .11, 0, .7); P_('sentenca', 47, madeira(520), .18, .2, .4); P_('sentenca', 106, metais((38, 45), .8), .13, 0, .7)
    # 3. o ataque
    a = S('fera'); [poe(OUT, a(q), baque(.8+.02*q, 44, .7), .26+.012*q, 0, .5) for q in (3, 8, 13)]; poe(OUT, a(18), ferro_cai(.8), .16, 0, .5); poe(OUT, a(19), baque(1.2, 34, 1.5), .62, 0, .5); poe(OUT, a(19), ru(1.6, 120, 3800)*np.exp(-T(1.6)*2.6), .32, 0, .4); poe(OUT, a(50), grav('fera', 0, 3.0, .30), 1.0, 0, .5)
    B = .25; tp = np.arange(A('fera', 40), A('nada', 0)-.1, B); [poe(MU, t, tambor(1.), (.40, .16, .24, .16)[i % 4], (-.2, .2)[i % 2], .3) for i, t in enumerate(tp)]; [poe(MU, t, metais((ms, ms+7), .46), .19, 0, .5) for t, ms in zip(np.arange(A('luta', 0), A('nada', 0)-.4, .5), (38, 38, 41, 38, 43, 41, 38, 36)*3)]; [poe(MU, t, pizz((62, 65, 69, 65, 63, 67, 70, 67)[i % 8], .3), .13, .3, .3) for i, t in enumerate(np.arange(A('luta', 0), A('nada', 0)-.2, .125))]
    a = S('luta'); poe(OUT, a(22), ru(.5, 200, 3000)*np.exp(-T(.5)*5), .40, -.3, .3); poe(OUT, a(24), grav('fogo', 0, 1.8, .26), 1.0, -.2, .3); poe(OUT, a(70), vento(.9, .09), .30, 0, .3); poe(OUT, a(76), madeira(180), .30, 0, .4); poe(OUT, a(84), espada(.35), .22, -.3, .3); poe(OUT, a(92), baque(1.3, 34, 1.3), .72, -.3, .5); poe(OUT, a(92), ru(1.1, 200, 5000)*np.exp(-T(1.1)*4), .34, -.3, .4); poe(OUT, a(97), passo(1.2), .36, -.4, .3); poe(OUT, a(99), grav('areia', 0, 1.8, .26), 1.0, .3, .3); poe(OUT, a(154), espada(.4), .30, .3, .3); poe(OUT, a(162), baque(1.1, 60, .5), .50, .4, .4); poe(OUT, a(176), passo(1.4), .42, .5, .3); poe(OUT, a(177), pano(.3, 200, 2600), .26, .5, .3); poe(OUT, a(192), grav('fera', .2, 1.2, .20), .8, 0, .5)
    # 4. nada: a música some, só o coração
    a = S('nada'); poe(OUT, a(0), vento(2.4), .09, 0, .4); [poe(OUT, a(q), baque(.9, 50, .3), v, 0, .3) for q, v in ((4, .34), (10, .22), (30, .34), (36, .22), (56, .38), (62, .26))]; poe(MU, a(2), coro((52, 55, 59), 2.0), .10, 0, .8)
    a = S('corre'); [poe(OUT, a(q), passo(1.1), .30, (-.1, .1)[i % 2], .3) for i, q in enumerate(range(1, 58, 5))]; [poe(MU, a(q), tambor(1.), .20+.004*q, 0, .3) for q in np.arange(0, 58, 7.5)]; poe(OUT, a(0), som(curva(1.9, (0, 160), (1.9, 640)))*(T(1.9)/1.9)**2, .10, 0, .5); poe(MU, a(0), coro((57, 62, 64, 69), 1.95), .10, 0, .5)
    # 5. a mistura
    a = S('maos'); poe(OUT, a(2), baque(1., 80, .25), .34, 0, .3); poe(OUT, a(4), pano(.2, 300, 3000), .24, 0, .3); poe(OUT, a(10), grav('fogo', .3, 1.9, .10), 1.0, -.6, .3); poe(OUT, a(10), grav('areia', .3, 1.9, .10), 1.0, .6, .3); d = 1.6; poe(OUT, a(10), som(curva(d, (0, 180), (d, 1400)))*(T(d)/d)**2, .13, 0, .6); poe(OUT, a(58), baque(1.2, 40, 1.2), .50, 0, .6); poe(OUT, a(58), vidro(2640), .34, 0, .9); poe(MU, a(58), coro((57, 64, 69, 73, 76), 1.4), .22, 0, .8); [poe(OUT, a(60+i*3), vidro(1900+260*i), .10, (-.5, .5)[i % 2], .8) for i in range(10)]
    a = S('onda'); poe(OUT, a(1), grav('vidro', 0, 3., .32), 1.0, 0, .5); poe(OUT, a(2), agua_som(1.1), .22, 0, .4); poe(OUT, a(2), baque(1.2, 36, 1.2), .42, 0, .5); poe(OUT, a(31), baque(1.3, 32, 1.6), .66, 0, .7); poe(OUT, a(31), vidro(1480), .40, 0, .9); poe(MU, a(0), metais((45, 52, 57, 61), 1.0), .24, 0, .6); poe(MU, a(31), coro((57, 61, 64, 69, 76), 1.9), .24, 0, .8); poe(MU, a(31), metais((45, 57, 61), 1.5), .24, 0, .7); [poe(OUT, a(q), vidro(2400+q*9), .13, 0, .9) for q in (36, 44, 53, 63, 74)]
    # 6. o preço
    a = S('troca'); [poe(MU, a(q), pizz(m, .5), .18, 0, .4) for q, m in ((2, 60), (10, 64), (28, 58), (37, 57), (46, 56), (108, 60), (116, 58), (124, 55))]; poe(OUT, a(20), estalido(), .44, -.3, .3); poe(OUT, a(21), grav('areia', 0, 1.5, .15), 1.0, -.3, .3); poe(OUT, a(41), sopro(.32, 700, 4200) if 'sopro' in globals() else ru(.32, 700, 4200)*np.sin(np.pi*T(.32)/.32), .26, .3, .2); poe(OUT, a(51), ru(.5, 200, 5000)*np.exp(-T(.5)*8), .60, .3, .3); poe(OUT, a(51), grav('fogo', 0, .8, .26), 1.0, .3, .3); poe(OUT, a(51), baque(1., 70, .4), .40, .3, .3)
    a = S('placa'); poe(OUT, a(0), coro((45, 51), 3.6), .10, 0, .8); poe(OUT, a(10), acende(77), .28, 0, .8); poe(OUT, a(15), acende(71), .20, 0, .8); poe(OUT, a(40), pano(.4, 200, 3200), .40, 0, .4); [poe(OUT, a(40+i*1.5), elo(), .10, .3, .4) for i in range(6)]; poe(OUT, a(49), baque(1., 70, .3), .30, 0, .6)
    # 7. a noite
    a = S('escolha'); poe(OUT, a(0), grav('sirene', 0, 4., .11), 1.0, 0, .5); poe(OUT, a(110), grav('sirene', 0, 3.6, .045), 1.0, 0, .5); [(poe(OUT, a(q), baque(1.2, 36, 1.2), .50, p, .5), poe(OUT, a(q), ru(1.2, 120, 3400)*np.exp(-T(1.2)*3), .24, p, .4)) for q, p in ((8, -.5), (20, .5))]; poe(OUT, a(26), grav('fera', .3, 1.1, .16), .9, -.4, .5)
    [poe(OUT, a(q), x, v, p, .5) for q, x, v, p in ((38, som(curva(.5, (0, 420), (.5, 640)))*np.exp(-T(.5)*5)*.5, .30, -.5), (44, vidro(3100), .22, -.4), (41, som(curva(.7, (0, 70), (.7, 160)))*np.sin(np.pi*T(.7)/.7), .28, .5), (47, melado(.3, 420), .26, .4))]; tp = np.arange(a(0), fim('escolha')-.6, .30); [poe(MU, t, tambor(.8), (.26, .10)[i % 2], 0, .3) for i, t in enumerate(tp)]; [poe(MU, t, pizz((57, 60, 64, 60, 56, 59, 64, 59)[i % 8], .4), .15, (-.2, .2)[i % 2], .4) for i, t in enumerate(tp)]; [(poe(OUT, a(q), acende(m), .22, p, .5)) for q, m, p in ((112, 72, -.2), (126, 76, .2), (168, 79, 0))]; poe(MU, fim('escolha')-.75, metais((45, 52, 57, 64), .72), .26, 0, .6)
def main():
    voz(); VOZ[:] *= 1.4; D_ = FL.TOTAL/30; S = lambda c: (lambda q: A(c, q))
    # o salão: burburinho que cala quando a briga acende
    a0, a1 = A('cadeira', 0), A('fera', 0); amb = grav('refeitorio', 2, 2+a1-a0, .085); k = np.arange(len(amb))/R+a0; amb *= np.interp(k, (a0, a0+.25, A('briga', 60), A('briga', 74), A('regra', 30), a1), (.4, 1, 1, .22, .22, .5)); poe(OUT, a0, amb, 1.0, 0, .15); episodio()
    a = S('cadeira'); [poe(OUT, a(q), passo(.9), .30+.06*i, (-.1, .1)[i % 2], .3) for i, q in enumerate((3, 17, 31, 45, 59))]
    [poe(OUT, a(q), pano(.12, 900, 5000), .10, .2, .1) for q in range(76, 94, 4)]; poe(OUT, a(103), madeira(330), .34, 0, .3)
    [(poe(OUT, a(q), pano(.16, 300, 3200), .28, p, .2), poe(OUT, a(q), espada(.22), .10, p, .3)) for q, p in ((103, -.6), (106, .6))]; poe(OUT, a(110), pizz(84, .5), .14, -.4, .5); poe(OUT, a(114), pizz(79, .5), .14, .4, .5)
    a = S('suco'); poe(OUT, a(3), melado(.42, 520), .30, 0, .2); [poe(OUT, a(q), ploc(380), .18, 0, .2) for q in (4, 9)]; poe(OUT, a(15), vidro(), .10, .1, .3); poe(OUT, a(24), grav('areia', 0, 2.2, .20), 1.0, .1, .2); poe(OUT, a(50), vidro(2100), .16, .2, .3)
    a = S('pao'); poe(OUT, a(4), pano(.16, 300, 3000), .24, -.2, .2); poe(OUT, a(31), grav('pao', .55, 2.4, .24), 1.0, -.2, .2)
    a = S('briga'); [(poe(OUT, a(q), pano(.16, 300, 3400), .34, p, .2), poe(OUT, a(q), espada(.2), .13, p, .2)) for q, p in ((6, -.5), (36, .5))]; poe(OUT, a(8), baque(1., 70, .35), .26, -.4, .3); poe(OUT, a(38), baque(1., 70, .35), .22, .4, .3)
    poe(OUT, a(63), grav('fogo', 0, 1.9, .20), 1.0, -.4, .3); poe(OUT, a(63), ru(.5, 200, 2600)*np.exp(-T(.5)*6), .34, -.4, .3); poe(OUT, a(64), grav('areia', .2, 1.9, .13), 1.0, .5, .3)
    a = S('regra'); d = 2.1; k = T(d); poe(OUT, a(44), ru(d, 400, 5200)*(k/d)**2, .10, 0, .5); poe(OUT, a(44), som(curva(d, (0, 330), (d, 990)))*(k/d)**2.2, .07, 0, .6)
    poe(OUT, a(108), vidro(1980), .42, 0, .8); [poe(OUT, a(108)+i*.06, bip(1319*2**(q/12), .3)*.7, .14, g.uniform(-.5, .5), .7) for i, q in enumerate((0, 4, 7, 12, 16))]; poe(OUT, a(108), baque(1., 52, .8), .34, 0, .5)
    # música: pizzicato maroto, para no olhar, volta na troca de farpas, cresce na briga, corda no ar no fim
    B = .30; L = lambda c, q0, q1, N_, v=.20: [(poe(MU, t, pizz(N_[j % len(N_)], .5), v, -.15, .3), j % 2 or poe(MU, t, pizz(N_[j % len(N_)]-12, .5), v*.8, .15, .3)) for j, t in enumerate(np.arange(A(c, q0), A(c, q1), B))]
    L('cadeira', 0, 98, (60, 67, 64, 67, 57, 64, 60, 64, 62, 69, 65, 69, 55, 62, 59, 62)); poe(MU, A('cadeira', 107), metais((41, 47), .7), .13, 0, .6)
    L('suco', 0, 22, (57, 64, 60, 64)); L('suco', 40, 78, (57, 64, 60, 64)); L('pao', 0, 28, (55, 62, 59, 62)); L('pao', 46, 62, (55, 62, 59, 62)); L('briga', 0, 60, (57, 58, 60, 61, 63, 64, 66, 67), .24); [poe(MU, t, tambor(.7), .20, 0, .3) for t in np.arange(A('briga', 0), A('briga', 60), B)]
    poe(MU, A('briga', 63), metais((40, 46, 52), .8), .20, 0, .6); L('regra', 6, 100, (52, 59, 64, 59), .15); poe(MU, A('regra', 108), metais((52, 59, 64, 71), .85), .20, 0, .8)
    fecha(sys.argv[1], .5)
main()
