"""SOM do episódio 1, "Sessenta segundos". python3 ep_som.py saida.wav [cena inicial] [cena final]
Mesmos tempos de roteiro2.py e das cenas. A luta do zero até o sabão vem de prova_som.py; o resto nasce aqui. Tudo sintetizado, menos as vozes."""
import sys; SAI = sys.argv[1]; RECORTE = sys.argv[2:4]; import roteiro2 as R2; INI, FALAS = R2.INI, R2.FALAS
from scipy.signal import sosfiltfilt; from scipy.ndimage import maximum_filter1d
AQ_ = __import__('os').path.dirname(__import__('os').path.abspath(__file__)); sys.argv = ['prova_som.py', SAI]; _s = open(AQ_+'/prova_som.py').read().split("if __name__ == '__main__':")[0]; exec(_s)
N = int((R2.FIM+2.2)*R); EF, MU, VO, ECO, SECO = (np.zeros((N, 2)) for _ in range(5)); OFF = 0.
def poe(b, t, s, v=1., pan=0., eco=0.):
    i = int((t+OFF)*R); s = s[max(0, -i):]; i = max(0, i); s = s[:max(0, N-i)]; l, r = v*np.sqrt((1-pan)/2)*1.41, v*np.sqrt((1+pan)/2)*1.41; b[i:i+len(s), 0] += s*l; b[i:i+len(s), 1] += s*r
    if eco: ECO[i:i+len(s), 0] += s*l*eco; ECO[i:i+len(s), 1] += s*r*eco
def cena(n):
    global OFF; OFF = INI[n]
def gota(f=1400): return np.sin(PI2*np.cumsum(rampa(.07, (0, f), (.07, f*1.9)))/R)*np.hanning(int(.07*R))
def corta(d, *p): return rampa(d, *p)
def tictac(a, b, v=.10, f=1500): [poe(EF, t, tique(f if j % 2 else f*.84), v, 0, .35) for j, t in enumerate(np.arange(a, b, 1.))]
def fita_(d=.34): x = ru(d, 1500, 9000)*(g.random(int(d*R)//90+1) > .35).repeat(90)[:int(d*R)]; return x*np.linspace(.4, 1, len(x))
def pano(d=.25, a=500, b=3800): t = T(d); return ru(d, a, b)*np.sin(np.pi*t/d)**1.4
def cano(f=430, q=9.): return ferro(.5, (f, f*2.76, f*5.4, f*8.9, f*13.3), q)
def asa_(d=.34): return varre(d, 90, 420, 1.8)*np.sin(np.pi*T(d)/d)
def boca():
    cena('boca'); d = 6.2; poe(EF, 0, grave(d+.4, 36), .10); poe(EF, 0, ru(d, 60, 260)*(.7+.3*np.sin(PI2*.31*T(d))), .05, 0, .3)
    for k in range(int(6.1*26/np.pi)): # escova: um risco para cada meia volta da mão
        t = k*np.pi/26; w = 1. if t < .42 or (2.1 < t < 3.2) or 5.3 < t < 5.9 else .45; poe(EF, t, varre(.105, 1500 if k % 2 else 1150, 3600 if k % 2 else 2600, 1.5)*np.hanning(int(.105*R)), .15*w, .1*(-1)**k, .35)
    [poe(EF, float(t), gota(float(f)), .10, float(p), .7) for t, f, p in zip(np.sort(g.uniform(.3, 6., 9)), g.uniform(700, 1500, 9), g.uniform(-.7, .7, 9))]; tictac(0, 6.2, .12)
    [poe(MU, .5*j, pizz(NOTA(m)), .16, p, .4) for j, m, p in ((0, 50, -.2), (1.5, 53, .2), (2, 57, -.1), (4, 50, .2), (5.5, 53, -.2), (6, 58, .1), (8, 50, -.2), (9.5, 53, .2), (10, 57, 0), (11.5, 61, .3))]
def bicho():
    cena('bicho'); poe(EF, -.10, vento(1.5, 200, 2600, 1.1), .30, 0, .3); poe(EF, .1, grave(3., 34), .12); [poe(EF, t, gota(900), .06, .4, .8) for t in (.8, 2.4)]; tictac(-.2+1, 3.2, .10); ac(0, 1.6, (38, 50, 57, 62), .10, .4); ac(1.6, 1.7, (36, 48, 55, 60), .10, .3)
    poe(MU, 2.95, varre(.42, 300, 4200, 1.6)*np.linspace(0, 1, int(.42*R))**2, .26); poe(MU, 3.35, boom(1.5, 120, 34, .8), .75, 0, .4); ac(3.35, 1.25, (38, 50, 57, 62, 66), .18, .01, 10); poe(EF, 3.35, ferro(1.6, (392, 784, 1176, 1568, 2352), 3.), .16, 0, .7)
def ac(t, d, n, v=.12, a=.02, br=8): [poe(MU, t, corda(NOTA(m), d, 1., a, br), v, (-.4, .4, -.15, .2, 0)[j % 5], .25) for j, m in enumerate(n)]
def baixo(t0, t1, notas, b, v=.18): # andamento de colcheia: baixo, bumbo leve e chocalho
    for j in range(int((t1-t0)/(b/2)+.01)): t = t0+j*b/2; m = notas[j % len(notas)]; m and poe(MU, t, corda(NOTA(m), b*.46, 1, .006, 8), v, .12*(-1)**j); j % 4 == 0 and poe(MU, t, boom(.35, 115, 48, .4), v*1.9); j % 2 and poe(MU, t, ru(.06, 4000, 12000)*np.exp(-T(.06)*70), v*.6, .3)
def balde():
    cena('balde'); poe(EF, .30, cano(520, 14), .10, -.2, .3); poe(EF, .60, pano(.30), .20, 0, .2); x = ru(1.2, 300, 7000)*np.minimum(1, T(1.2)*30)*np.exp(-T(1.2)*3.4); poe(EF, .98, x, .46, 0, .4); poe(EF, .98, boom(.4, 150, 60, 1.), .34, 0, .3); [poe(EF, 1.05+float(t), gota(float(f)), .09, float(p), .3) for t, f, p in zip(g.exponential(.35, 26), g.uniform(700, 2300, 26), g.uniform(-.7, .7, 26))]; poe(EF, 1.25, varre(1., 5200, 2600, 1.6)*np.exp(-T(1.)*2.2), .07, 0, .2); tictac(.2, 2.4, .08); baixo(0, 2.4, (38, None, 45, None, 41, None, 45, 44), .5, .13)
def espada():
    cena('espada'); poe(EF, .30, range_(.60, 60, 150), .22, .1, .4); poe(EF, .60, pano(.30, 200, 1600), .14); poe(EF, .92, boom(.18, 420, 160, .3), .36, 0, .4); poe(EF, .93, ferro(1.6, (740, 1480, 2230, 3170, 4400), 3.4), .30, .15, .7); poe(EF, 3.74, vento(.36, 500, 3000, 1.2), .22, .2); poe(EF, 4.08, ferro(.7, (560, 910, 1480, 2210, 3300), 11), .26, .3, .4); poe(EF, 4.08, pano(.3, 300, 2600), .22, .3); tictac(.8, 4.1, .08); baixo(0, 4.1, (38, None, 45, None, 41, None, 45, 44, 36, None, 43, None, 40, None, 43, 42), .5, .11)
def cel():
    cena('cel'); d = .44; poe(EF, 0, np.sign(np.sin(PI2*165*T(d)))*(np.sin(PI2*24*T(d)) > -.3)*.5*np.minimum(1, (d-T(d))*20), .10, .1); poe(EF, .02, np.sin(PI2*1318*T(.5))*np.exp(-T(.5)*7)*.5+np.sin(PI2*1760*T(.5))*np.exp(-T(.5)*9)*.4, .14, .1, .3); ac(0, 3.2, (38, 53, 57), .06, .5); tictac(-.3+1, 3.3, .10); poe(MU, 2.9, pizz(NOTA(50)), .16, 0, .4)
def rua(t0, d, v, sem, f=(300, 3000)): x = torcida(d, sem); poe(SECO, t0, fil(x, *f)*np.minimum(1, T(d)*12)*np.minimum(1, (d-T(d))*10).clip(0, 1), v)
def portao():
    cena('portao'); rua(0, 3.1, .20, 3); [poe(SECO, float(t), palma(), .10, float(p)) for t, p in zip(g.uniform(0, 3., 46), g.uniform(-.8, .8, 46))]; ac(0, 1.4, (50, 57, 62, 66), .11, .01, 10); ac(1.4, 1.7, (48, 55, 60, 64), .07, .2); [poe(EF, t, tique(3200), .05, p) for t, p in ((.35, -.5), (.9, .5), (2.7, .3))]; poe(EF, 2.5, range_(.5, 40, 90), .10, .4, .3)
def olha():
    cena('olha'); rua(0, 1.5, .035, 4, (200, 900)); poe(MU, 0, corda(NOTA(74), 1.6, 1, .5, 3), .10); poe(MU, 0, corda(NOTA(75), 1.6, 1, .5, 3), .05); [poe(EF, t, varre(.12, 1300, 2600, 1.5)*np.hanning(int(.12*R)), .05, .1, .9) for t in (.2, .5, .8, 1.1)]; poe(EF, .55, coracao(), .40)
def ninguem():
    cena('ninguem'); rua(0, 4.1, .11, 5); poe(MU, 0, corda(NOTA(74), 2.3, 1, .3, 3), .08); poe(MU, 0, corda(NOTA(50), 2.3, 1, .3, 6), .09); poe(EF, 1.62, tique(1500), .10); poe(EF, 2.05, pano(.16, 900, 5000), .06); poe(MU, 2.98, boom(1.2, 70, 34, .1), .55); ac(3.0, 1.1, (37, 49, 55), .11, .02)
def clang():
    cena('clang'); rua(0, .64, .10, 6); poe(EF, .05, range_(.58, 50, 210), .30, 0, .5); poe(EF, .15, vento(.48, 120, 900, 1.8), .30); poe(EF, .62, boom(2.0, 150, 28, 1.), 1.05, 0, .6); poe(EF, .62, ferro(2.2, (118, 196, 331, 487, 742), 2.2), .90, 0, .9); poe(EF, .625, ferro(.7, (880, 1370, 2210, 3300, 4700), 9), .34, 0, .8); [poe(EF, .62+t, ferro(.4, (210, 360, 610, 980, 1500), 9), v, p, .6) for t, v, p in ((.13, .30, .3), (.24, .16, -.3))]
    poe(EF, 1.02, ferro(.35, (640, 1010, 1700, 2600, 3900), 22), .32, .1, .8); poe(EF, 1.10, boom(.18, 220, 110, .5), .34, .1, .6); rua(.70, 1.5, .030, 6, (120, 520)); poe(EF, .8, ru(1.3, 120, 700)*np.exp(-T(1.3)*2.4), .10, 0, .4)
def viu():
    cena('viu'); rua(0, 2.5, .022, 7, (120, 420)); poe(EF, 0, ru(2.5, 60, 300), .03, 0, .3); [poe(EF, t, coracao(), .32) for t in (.10, 1.10, 2.02)]; tictac(.5, 2.5, .10); poe(MU, 1.7, corda(NOTA(38), .9, 1, .3, 5), .10)
def grade():
    cena('grade'); [(poe(EF, t, ferro(.8, (196, 327, 520, 790, 1210), 6), v, 0, .7), poe(EF, t, boom(.25, 150, 70, .8), v*.8, 0, .4), poe(EF, t+.05, range_(.14, 160, 260), v*.4, 0, .4)) for t, v in ((.25, .42), (.55, .46), (.85, .34))]; rua(0, 4.5, .018, 8, (120, 420)); tictac(.0, 4.5, .13)
    [poe(MU, t, corda(NOTA(m), .9, 1, .02, 7), .13, p, .3) for t, m, p in ((1.15, 38, 0), (2.0, 37, -.2), (2.88, 36, .2))]; [poe(MU, t, boom(.5, 95, 42, .3), .34) for t in (1.15, 2.0, 2.88)]; poe(EF, 4.0, ru(.42, 300, 2400)*np.sin(np.pi*T(.42)/.42)**1.3, .10)
def saco():
    cena('saco'); [(poe(EF, t-.02, pano(.20, 900, 7000), v, .2, .2), poe(EF, t, cano(610+80*j, 16), v*.5, .2, .3), poe(EF, t, zap(.16), v*.34, .2, .3)) for j, (t, v) in enumerate(((.30, .22), (.52, .26), (.98, .20), (1.12, .24), (1.26, .28)))]; poe(EF, .25, np.sin(PI2*np.cumsum(rampa(3., (0, 210), (3., 330)))/R)*.5*(1+.4*np.sin(PI2*7*T(3.)))*np.minimum(1, T(3.)*2), .035, .1, .5); tictac(.5, 3.3, .12)
    [poe(MU, t, pizz(NOTA(m)), .17, p, .4) for t, m, p in ((.32, 62, .2), (1.0, 65, -.2), (2.1, 69, .1), (2.4, 74, .2))]; ac(2.45, .9, (43, 55, 58, 62), .09, .2)
def conserto():
    cena('conserto'); b = 60/150; t0 = .02
    baixo(t0, 2.40, (43, 43, 50, 43, 46, 43, 53, 50), b, .22); [(poe(MU, t, boom(.5, 125, 44, .8), .50), poe(MU, t, ru(.16, 600, 5000)*np.exp(-T(.16)*28), .24)) for t in (.02, .62, 1.22, 1.82)]
    poe(EF, .05, fita_(.42), .30, .1, .1); poe(EF, .48, boom(.10, 500, 240, .8), .30); poe(EF, .66, pano(.22, 300, 2200), .20); poe(EF, .80, cano(390, 12), .30, -.1, .3); poe(EF, 1.0, fita_(.18), .22); poe(EF, 1.26, ferro(.8, (930, 1860, 2790, 4100, 5600), 6), .22, .1, .5); poe(EF, 1.50, zap(.30), .26, .1, .3); poe(EF, 1.52, brilho(.8), .5, 0, .4); poe(EF, 1.86, fita_(.30), .28); poe(EF, 2.20, palma(), .30)
    poe(EF, 2.42, vento(.45, 300, 3600, 1.4), .36, 0, .3); ac(2.52, .96, (43, 55, 59, 62, 67, 71), .17, .012, 11); poe(MU, 2.52, boom(1., 110, 38, .5), .60, 0, .3); poe(EF, 2.62, brilho(.8, 2200, 6400), .45, 0, .5); tictac(2.6, 3.4, .12)
    f = 3.46; [poe(EF, f+t, s, v, p, .4) for t, s, v, p in ((-.05, boom(.10, 700, 380, .3), .26, 0), (.0, cano(300, 5), .30, .1), (.16, ferro(.7, (610, 980, 1540, 2300, 3500), 8), .34, .3), (.24, cano(240, 10), .32, -.2), (.33, ferro(.4, (1210, 1900, 2800, 4100, 5200), 14), .20, .4), (.40, cano(330, 14), .20, -.1), (.55, ferro(.3, (1500, 2400, 3500, 4700, 6100), 20), .12, .3), (.62, cano(280, 18), .10, 0))]; poe(EF, 3.5, crepita(2., 60)*np.linspace(.1, 1, 2*R), .16, -.3, .4); poe(EF, 3.6, grave(1.9, 40)*np.linspace(0, 1, int(1.9*R)), .20)
def fim_da_luta():
    b = 60/150; cena('patina'); P, TB = .92, 1.40
    baixo(.03, P-.05, (41, 41, 53, 41, 44), b, .20); [poe(EF, t, boom(.5, 105, 38, .9), .60, .1, .4) for t in (.08, .36, .64, .88)]; poe(EF, .05, rugido(.95), .40, .1, .6)
    poe(EF, P, varre(.46, 700, 2600, 1.25)*rampa(.46, (0, .2), (.1, 1), (.46, .6)), .30, .1, .4); poe(EF, P, np.sin(PI2*np.cumsum(rampa(.44, (0, 480), (.44, 1500)))/R)*np.sin(np.pi*T(.44)/.44)*(1+.5*np.sin(PI2*38*T(.44))), .13, .1, .4); poe(EF, P+.05, bufo(.42), .30, .1, .5)
    poe(EF, TB, boom(2.3, 140, 24, 1.), 1.15, 0, .6); poe(EF, TB, ru(.7, 120, 3800)*np.exp(-T(.7)*8), .60, 0, .5); poe(EF, TB+.04, varre(.9, 2600, 700, 1.5)*np.exp(-T(.9)*3), .20, 0, .3); [poe(EF, TB+.08+float(x), pedra(float(s)), float(.24*np.exp(-x*1.6)), float(p), .4) for x, s, p in zip(g.uniform(0, 1.1, 26), g.uniform(.5, 1.6, 26), g.uniform(-.8, .8, 26))]; poe(EF, TB+.45, bufo(.8), .30, .1, .5); [poe(EF, 1.3+float(t), gota(float(f)), .05, float(p)) for t, f, p in zip(g.uniform(0, 1.6, 24), g.uniform(800, 2200, 24), g.uniform(-.7, .7, 24))]; [poe(MU, t, pizz(NOTA(m)), .20, p, .4) for t, m, p in ((2.42, 62, -.2), (2.56, 57, .2), (2.70, 50, 0))]
    cena('junta'); J = 1.62; [(poe(EF, float(t), cano(float(f), 18), float(.05+.16*t/J), float(p), .3)) for t, f, p in zip(np.sort(1.55*g.random(26)**.55), g.uniform(500, 1500, 26), g.uniform(-.4, .4, 26))]; [poe(EF, t, zap(.22), v, p, .4) for t, v, p in ((.18, .10, .2), (.42, .12, -.2), (.74, .16, .2), (1.0, .20, -.1), (1.22, .24, .2), (1.40, .28, 0))]; d = J-.05; poe(EF, .05, np.sin(PI2*np.cumsum(rampa(d, (0, 90), (d, 760)))/R)*np.linspace(0, 1, int(d*R))**2, .22, 0, .4); poe(EF, .30, varre(1.30, 200, 4200, 1.6)*np.linspace(0, 1, int(1.30*R))**2, .40, 0, .3); poe(EF, .82, passo(), .4, 0, .3); poe(EF, .92, boom(.2, 200, 90, .8), .30, 0, .3)
    [poe(MU, .05+j*.196, corda(NOTA(43+j), .19, 1, .008, 7), .07+.014*j, .2*(-1)**j) for j in range(8)]; poe(EF, J, boom(2.2, 160, 28, 1.), 1.05, 0, .6); poe(EF, J, zap(.8), .46, 0, .5); poe(EF, J, ferro(2.4, (523, 784, 1046, 1568, 2093), 2.0), .34, 0, .9); poe(EF, J+.05, brilho(1.5, 1800, 6400, 50), .55, 0, .5); ac(J, 1.62, (38, 50, 57, 62, 66, 69, 74), .19, .01, 12); [poe(MU, J+t, boom(.6, 120, 42, .6), .55) for t in (.0, .8, 1.2)]; poe(EF, J+.4, np.sin(PI2*110*T(1.2))*(.6+.4*np.sin(PI2*50*T(1.2)))*np.minimum(1, (1.2-T(1.2))*4), .05, .2)
    cena('bote'); poe(EF, .04, rugido(1.02)*rampa(1.02, (0, .3), (.4, 1), (1.02, 1)), .62, 0, .6); [poe(EF, t, boom(.5, 100, 36, .9), .55, 0, .4) for t in (.40, .80)]; [poe(MU, t, boom(.45, 130, 46, .7), .50) for t in (.0, .4, .8)]; ac(.0, 1.0, (41, 53, 56, 60), .15); poe(EF, .55, asa_(.4), .5, .2, .3); poe(EF, 1.02, fogareu(1.05)*rampa(1.05, (0, .3), (1.05, 1)), .26, 0, .3); poe(EF, 1.02, grave(1.0, 44), .30); poe(EF, 1.02, varre(1., 200, 1300, 1.6)*np.linspace(.2, 1, R), .34, 0, .3)
    poe(EF, 1.34, ferro(1.5, (2093, 3136, 4186, 6272, 8372), 4.2), .40, .1, .8); poe(EF, 1.34, np.sin(PI2*2637*T(.9))*np.exp(-T(.9)*6), .16, .1, .7)   # tlim: o dente escovado
    cena('varrida'); H = .74; poe(EF, .12, varre(.62, 160, 2600, 1.5)*rampa(.62, (0, .1), (.56, 1), (.62, .7)), .66, -.1, .3); poe(EF, .30, np.sin(PI2*np.cumsum(rampa(.44, (0, 130), (.44, 520)))/R)*np.linspace(0, 1, int(.44*R)), .16); [poe(MU, .04+j*.10, boom(.18, 150, 70, .7), .16+.06*j) for j in range(7)]
    poe(EF, H, boom(2.4, 170, 22, 1.), 1.25, 0, .7); poe(EF, H, ru(.5, 150, 8000)*np.exp(-T(.5)*12), .70, 0, .6); poe(EF, H, ferro(2.2, (440, 660, 990, 1485, 2230), 2.6), .40, 0, .9); poe(EF, H+.02, zap(.7), .40, 0, .5); poe(EF, H+.12, crepita(1.5, 240)*np.exp(-T(1.5)*2.2), .30, .2, .4); poe(EF, H+.25, bufo(1.1)*np.linspace(1, .2, int(1.1*R)), .34, .3, .6); poe(EF, .9, np.sin(PI2*2900*T(1.5))*np.exp(-T(1.5)*1.8), .035)
def luz():
    cena('luz'); d = 2.2; poe(EF, .05, ru(d, 2500, 11000)*np.sin(np.pi*T(d)/d)**1.2, .10, .1, .5); poe(EF, .05, brilho(2.6, 1500, 6200, 90), .60, 0, .7); poe(EF, .2, vento(2.4, 120, 900, .8), .26, 0, .3); poe(EF, 1.9, vento(1.7, 100, 500, 1.), .10); ac(.9, 2.6, (50, 57, 62, 64), .055, .9, 5); poe(EF, 2.40, pano(.18, 300, 1800), .08)
def poder():
    cena('poder'); NA = 1.78; poe(EF, 0, brilho(1.6, 1800, 5200, 34), .40, 0, .7); poe(EF, .70, varre(1.08, 180, 3400, 1.5)*np.linspace(0, 1, int(1.08*R))**1.8*(1+.35*np.sin(PI2*np.cumsum(rampa(1.08, (0, 3), (1.08, 11)))/R)), .42, 0, .4); [poe(MU, .10+j*.21, corda(NOTA(m), .5, 1, .01, 5), .07+.008*j, .3*(-1)**j, .4) for j, m in enumerate((62, 66, 69, 74, 66, 69, 74, 78))]
    poe(EF, NA, boom(1.3, 120, 36, .6), .60, 0, .5); poe(EF, NA, ferro(2.2, (587, 880, 1174, 1760, 2349), 2.2), .30, 0, .9); poe(EF, NA, fogareu(.8)*np.exp(-T(.8)*4), .34, -.5, .3); poe(EF, NA+.08, asa_(.36), .40, .5, .3); ac(NA, 1.9, (38, 50, 57, 62, 66), .10, .02, 8); ac(NA+1.9, 1.9, (43, 55, 59, 62, 69), .09, .3, 7)
    poe(EF, NA+.3, fogareu(3.3)*.5, .050, -.6, .2); poe(EF, 2.70, fogareu(.52)*rampa(.52, (0, 0), (.10, 1), (.30, .9), (.52, 0)), .42, -.4, .3); poe(EF, 2.72, bufo(.30), .16, -.4, .3); [poe(EF, t, asa_(.30), v, .45, .3) for t, v in ((3.14, .30), (3.42, .34), (3.70, .28), (4.0, .20), (4.5, .12), (5.0, .12))]; [poe(MU, 4.5+j*.18, pizz(NOTA(m)), .14, .2, .4) for j, m in enumerate((74, 78, 81))]
def credito():
    cena('credito'); poe(EF, -.02, boom(1.2, 130, 40, .8), .50, 0, .3); poe(EF, 0, varre(.5, 4200, 500, 1.6)*np.exp(-T(.5)*6), .34); rua(0, .36, .10, 9); poe(EF, .28, tique(1200), .05, .4); poe(EF, .52, cano(900, 26), .06, -.3); poe(EF, .78, pano(.25, 200, 2400), .24); poe(MU, .90, boom(.9, 120, 44, .6), .50); ac(.90, .95, (50, 57, 62, 66), .13, .01, 11); ac(1.85, .55, (52, 59, 64, 67), .12, .01, 11); ac(2.42, 1.5, (50, 57, 62, 66, 74), .15, .01, 12); poe(EF, 2.62, cano(700, 20), .14)
    x = torcida(2.0, 10); poe(SECO, 2.95, x*np.minimum(1, T(2.)*3)*np.minimum(1, (2.-T(2.))*1.4).clip(0, 1), .30); [poe(SECO, float(t), palma(), .12, float(p)) for t, p in zip(g.uniform(3.0, 4.2, 40), g.uniform(-.8, .8, 40))]; [poe(EF, float(t), tique(3400), .05, float(p)) for t, p in zip(g.uniform(.95, 3.8, 9), g.uniform(-.7, .7, 9))]
def escolha():
    cena('escolha'); rua(0, 7.6, .034, 11, (140, 620)); poe(EF, 0, fogareu(7.6)*.5, .040, -.6, .2); [poe(EF, float(t), asa_(.30), .10, .45, .2) for t in np.arange(.2, 5.6, .62)]; poe(EF, .30, pano(.2, 400, 2600), .10)
    b = .5; [poe(MU, 1.30+j*b, pizz(NOTA(m)), .16, .2*(-1)**j, .4) for j, m in enumerate((50, 57, 62, 57, 53, 57, 65))]; baixo(4.62, 7.35, (38, 38, 50, 38, 41, 38, 49, 45), .46, .20); ac(4.62, .9, (50, 57, 62, 65), .11, .01, 9)
    poe(EF, 5.0, fogareu(.8)*rampa(.8, (0, 0), (.12, 1), (.5, .7), (.8, 0)), .40, -.5, .3); poe(EF, 5.0, tique(1500), .14, -.4, .3); [poe(EF, t, asa_(.32), .42, .5, .3) for t in (5.82, 6.06, 6.30)]; poe(EF, 5.8, tique(2000), .14, .4, .3); ac(5.0, .75, (46, 58, 62, 65), .11, .01, 9); ac(5.8, .75, (48, 60, 64, 67), .11, .01, 9); [poe(EF, t, tique(1800), .16, 0, .3) for t in (6.55, 6.80, 7.05)]; poe(MU, 7.30, boom(1.2, 130, 34, .7), .80, 0, .4); ac(7.30, 1.1, (50, 57, 62, 65, 69), .17, .01, 11)
def antiga(): # do relógio zerado até o "Sabão."
    global OFF; OFF = INI['zero']; zero(); patada(); sabao(); saida(); musica()
def vozes():
    global OFF; OFF = 0.
    for k, n, t, v in FALAS: w = wv.open(f'{AQ}/voz/{k}.wav'); r = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)/32768; x = x if r == R else np.interp(np.arange(int(len(x)*R/r))*r/R, np.arange(len(x)), x); x = x/np.sqrt((x[np.abs(x) > .02]**2).mean())*.13*v; poe(VO, INI[n]+t, x, 1.); poe(ECO, INI[n]+t, x, .03 if n in ('portao', 'ninguem', 'credito') else .15); FAL.append((k, INI[n]+t, INI[n]+t+len(x)/R))
if __name__ == '__main__':
    FAL = []; [f() for f in (boca, bicho, balde, espada, cel, portao, olha, ninguem, clang, viu, grade, saco, conserto, antiga, fim_da_luta, luz, poder, credito, escolha, vozes)]
    ta = T(1.7); ir = np.stack([fil(g.normal(0, 1, len(ta))*np.exp(-ta*3.9)*np.minimum(1, ta*90), 160, 5200) for _ in range(2)], 1); ir /= np.sqrt((ir**2).sum(0)); eco = np.stack([fftconvolve(ECO[:, k], ir[:, k])[:N] for k in range(2)], 1)
    e, m, v = EF+eco*.50+SECO, MU*.62, VO; q = np.sqrt(np.convolve((v**2).max(1), np.ones(2400)/2400, 'same')); ab = sosfiltfilt(butter(1, 9, fs=R, output='sos'), maximum_filter1d(lim(q/.030), int(.16*R))).clip(0, 1)[:, None]   # abre espaço um pouco antes da fala, senão grito curto fica enterrado
    fundo = e*(1-.64*ab)+m*(1-.75*ab); o = np.tanh((v*1.9+fundo)*1.05)*.93
    a, b = (INI[RECORTE[0]], INI[RECORTE[1]]+dict(R2.ORDEM)[RECORTE[1]]/30) if len(RECORTE) == 2 else (0., R2.FIM); o = o[int(a*R):int(b*R)]; n = int((.10 if len(RECORTE) == 2 else .60)*R); o[-n:] *= np.linspace(1, 0, n)[:, None]; w = wv.open(SAI, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
    dB = lambda x: round(20*np.log10(np.sqrt((x**2).mean())+1e-9), 1); print('som', round(len(o)/R, 2), 's pico', round(float(np.abs(o).max()), 2))
    for k, i, j in FAL: x = v[int(i*R):int(j*R)]*1.9; f = np.abs(x).max(1) > .03; y = fundo[int(i*R):int(j*R)]; print(k, round(i, 2), round(j, 2), 'voz', dB(x[f]), 'fundo', dB(y[f]), '' if dB(x[f])-dB(y[f]) >= 9 else '  <<< perto demais')
    print('nível por meio segundo', [dB(o[i:i+R//2]) for i in range(0, len(o)-R//4, R//2)])
