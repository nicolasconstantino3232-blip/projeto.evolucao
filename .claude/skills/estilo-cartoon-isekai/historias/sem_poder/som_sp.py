"""SOM DA LUTA DE SEM PODER (rascunho): python3 som_sp.py saida.wav. Vozes e quatro efeitos gravados (som/*.mp3, ElevenLabs) + passos, cadeira, copo e música sintetizados, cada um no quadro em que a coisa acontece."""
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d, os.path.join(_d, '..', 'lixo_cel')]
import falas_sp as FL, dublagem as DB, types; m = types.ModuleType('mist'); m.INI, m.TOTAL = FL.INI, FL.TOTAL; DB.AQ = _d; m.VOZES, m.FALA, m.FIM_ = DB.monta(FL.FALAS); sys.modules['mist'] = m
import som_parte; exec(som_parte.abre('mist', FL.TOTAL/30+1.2)); AQ = _d   # as vozes desta série ficam na pasta dela
def grav(n, a=0., b=None, alvo=.16):
    """trecho de um som gravado, no volume pedido"""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{_d}/../mistura/som/{n}.mp3', '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float)[int(a*R):None if b is None else int(b*R)].copy()
    w = int(.05*R); e = np.sqrt((x[:len(x)//w*w].reshape(-1, w)**2).mean(1)); x *= alvo/np.percentile(e, 90); x = np.tanh(x*1.2)/1.2; k = int(.015*R); x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k); return x
def passo(v=1.): return (baque(1., 78, .22)[:int(.2*R)]*.8+ru(.2, 900, 5000)*np.exp(-T(.2)*55)*.5)*v
def vidro(f=2650): return metal(f, .55, 9)
def vento(d, v=.05): k = T(d); return ru(d, 140, 1400)*(.6+.4*np.sin(P2*.23*k+1))*np.minimum(1, k*4)*np.minimum(1, (d-k)*4)*v*10
def estalido(v=1.): return (madeira(2100)*.6+np.pad(metal(3300, .1, 40), (0, max(0, len(madeira(2100))-int(.1*R))))[:len(madeira(2100))]*.4)*v
def acende(nota=72): d = .5; return np.pad(bip(440*2**((nota-69)/12), .3), (0, int(.5*R)-int(.3*R)))[:int(.5*R)]*.8+som(curva(d, (0, 300), (d, 1400)))*np.exp(-T(d)*9)*.35
def coro(ms, d, v=1.): k = T(d); return sum(np.sin(P2*440*2**((m-69)/12)*(1+.003*np.sin(P2*5*k+m))*k)+.4*np.sin(P2*880*2**((m-69)/12)*k+m) for m in ms)/len(ms)*np.minimum(1, k*2.2)*np.minimum(1, (d-k)*1.6)*v
def main():
    voz(); VOZ[:] *= 1.5; S = lambda c: (lambda q: A(c, q)); d = FL.TOTAL/30; fi = lambda c: A(c, dict(FL.CORTES)[c])
    amb = np.tile(grav('refeitorio', 2, 9, .05), 8)[:int(d*R)]; k = np.arange(len(amb))/R; amb *= np.interp(k, (0, A('cai', 60), A('cai', 66), A('gigante', 60), A('desmonta', 90), A('fama', 0), d), (1, 1, .25, .8, .3, 1.8, 1.8)); poe(OUT, 0, amb, 1.0, 0, .3)
    a = S('desafio'); poe(OUT, a(66), grav('areia', 0, 2.2, .13), 1.0, -.2, .3); poe(OUT, a(72), pano(.2, 300, 3000), .24, -.2, .2)
    a = S('fuga'); [(poe(OUT, a(q), espada(.28), .30, p, .3), poe(OUT, a(q), grav('areia', 0, 1.1, .24), 1.0, p, .3)) for q, p in ((53, -.4), (86, -.2))]; poe(OUT, a(55), pano(.18, 300, 2600), .30, .4, .2); poe(OUT, a(90), espada(.3), .20, .3, .3); poe(OUT, a(107), passo(1.2), .34, .3, .3); poe(OUT, a(117), ru(.4, 200, 3000)*np.exp(-T(.4)*5), .30, 0, .3); poe(OUT, a(126), baque(1.3, 34, 1.3), .72, .2, .5); poe(OUT, a(126), grav('areia', 0, 1.8, .26), 1.0, .2, .4); poe(OUT, a(134), passo(1.2), .34, .3, .3); [poe(OUT, a(q), passo(.9), .30, (-.3, .3)[i % 2], .3) for i, q in enumerate(np.arange(148, 202, 4.63))]; [(poe(OUT, a(q), espada(.2), .18, 0, .3), poe(OUT, a(q+4), baque(1., 60, .4), .34, 0, .4)) for q in (163, 174, 182, 190)]; poe(OUT, a(204), grav('areia', 0, 1.6, .28), 1.0, -.3, .3); poe(OUT, a(210), baque(1., 50, .6), .45, -.3, .4)
    a = S('tres'); poe(OUT, a(78), pizz(76, .5), .22, 0, .5); poe(OUT, a(78), pizz(83, .5), .18, 0, .5)
    a = S('cola'); poe(OUT, a(24), espada(.24), .22, 0, .3); poe(OUT, a(30), baque(1., 80, .3), .40, 0, .3); poe(OUT, a(31), melado(.85, 300), .46, 0, .2); poe(OUT, a(56), ploc(260), .55, 0, .3); poe(OUT, a(57), melado(.4, 200), .50, 0, .3)
    a = S('dora'); [poe(OUT, a(q), som(curva(.4, (0, 700), (.4, 380)))*np.exp(-T(.4)*7), .10, 0, .8) for q in (25, 29.5, 34)]
    a = S('cai'); poe(OUT, a(38), melado(.6, 180), .55, 0, .2); poe(OUT, a(44), som(curva(.5, (0, 900), (.5, 240)))*np.exp(-T(.5)*1.5), .13, 0, .4); poe(OUT, a(60), baque(1.3, 40, 1.), .80, 0, .4); poe(OUT, a(60), grav('areia', 0, .9, .18), 1.0, 0, .3)
    a = S('gigante'); poe(OUT, a(24), grav('areia', 0, 2.2, .16), 1.0, 0, .4); poe(OUT, a(60), ru(2.2, 60, 900)*np.sin(np.pi*T(2.2)/2.2)**.7, .45, 0, .4); poe(OUT, a(76), baque(1.3, 32, 1.6), .75, 0, .5); poe(OUT, a(78), grav('areia', 0, 2.2, .30), 1.0, 0, .4); poe(OUT, a(96), grav('fera', 0, 1.6, .26), 1.0, 0, .5)
    a = S('otto'); [poe(OUT, a(q), bolha_(), .30, 0, .3) for q in range(60, 90, 4)]; poe(OUT, a(92), som(curva(.7, (0, 180), (.2, 130), (.7, 90)))*(np.sign(np.sin(P2*34*T(.7)))*.5+.5)*np.exp(-T(.7)*3), .55, 0, .2); poe(OUT, a(93), vento(1.3, .09), .40, 0, .4)
    a = S('desmonta'); poe(OUT, a(6), espada(.4), .34, 0, .4); poe(OUT, a(14), baque(1.2, 34, 1.), .60, 0, .5); [poe(OUT, a(q), som(curva(.22, (0, 130), (.22, 70)))*np.exp(-T(.22)*8)+.6*ru(.22, 200, 1600)*np.exp(-T(.22)*12), .50, 0, .5) for q in (44, 51, 58, 66)]; poe(OUT, a(74), grav('areia', 0, 2.2, .34), 1.0, 0, .4); poe(OUT, a(82), baque(1.3, 34, 1.4), .75, 0, .5); poe(OUT, a(110), pizz(88, .5), .16, .2, .6)
    B = .25; L = lambda c, q0, q1, N, v=.18: [(poe(MU, t, pizz(N[j % len(N)], .4), v, -.15, .3), poe(MU, t, tambor(.8), (.24, .10)[j % 2], 0, .3)) for j, t in enumerate(np.arange(A(c, q0), A(c, q1), B))]
    L('desafio', 40, 134, (57, 60, 64, 60, 58, 61, 65, 61)); L('fuga', 0, 48, (57, 57, 64, 57), .14); L('fuga', 52, 246, (57, 64, 69, 64, 60, 67, 72, 67, 58, 65, 70, 65, 62, 68, 74, 68), .22); [poe(MU, t, metais((q, q+7), .45), .17, 0, .5) for t, q in zip(np.arange(A('fuga', 52), A('fuga', 240), .5), (45, 45, 48, 46)*4)]
    L('tres', 0, 88, (60, 67, 64, 67), .16); L('cola', 0, 54, (60, 67, 64, 67), .18); [poe(MU, t, metais((q, q+7, q+12), .55), .20, 0, .5) for t, q in zip(np.arange(A('gigante', 76), A('gigante', 122), .5), (38, 39, 41))]; L('otto', 30, 88, (60, 66, 63, 66), .16); L('fama', 0, 76, (60, 64, 67, 72, 71, 67, 64, 67), .22); [poe(MU, t, metais((q, q+4, q+7), .5), .16, 0, .5) for t, q in zip(np.arange(A('fama', 0), A('fama', 70), .5), (48, 53, 55, 48, 53))]
    fecha(sys.argv[1], .3)
main()
