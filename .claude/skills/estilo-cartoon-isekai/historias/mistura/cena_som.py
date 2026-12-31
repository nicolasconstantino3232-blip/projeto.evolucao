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
def main():
    voz(); VOZ[:] *= 1.4; D_ = FL.TOTAL/30; S = lambda c: (lambda q: A(c, q))
    # o salão: burburinho que cala quando a briga acende
    amb = grav('refeitorio', 2, 2+D_, .085); k = np.arange(len(amb))/R; amb *= np.interp(k, (0, .25, A('briga', 60), A('briga', 74), A('regra', 30), D_), (.4, 1, 1, .22, .22, .5)); poe(OUT, 0, amb, 1.0, 0, .15)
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
