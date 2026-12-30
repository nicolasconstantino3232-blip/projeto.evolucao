"""SOM DA ABERTURA: python3 abre_som.py saida.wav. Narração + efeitos + música, cada som no quadro do corte em que a coisa acontece. Efeitos e música sintetizados."""
import sys, os, subprocess, importlib.util as iu, numpy as np, wave
sys.argv = [sys.argv[0], *sys.argv[1:]]; AQ = os.path.dirname(os.path.abspath(__file__)); _f = open(os.path.join(AQ, 'prova_som.py')).read(); _f = _f[:_f.rindex('main()')].replace('N = int(8.5*R)', 'N = int(27.9*R)'); exec(compile(_f, 'prova_som', 'exec'))   # reaproveita os instrumentos da prova
from abre_monta import INI, TOTAL, AV, VOZES
A = lambda c, f: (INI[c]+f)/30   # quadro do corte → segundo do filme
VOZ = np.zeros(N)
def voz():
    """cada gravação no mesmo volume; depois cada frase vai para o segundo do golpe que ela narra"""
    G_ = {}
    for n in dict.fromkeys(v[0] for v in VOZES): x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(AQ, 'voz', 'fonte', n+'.mp3'), '-ac', '1', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float); x = sosfilt(butter(2, 75, 'high', fs=R, output='sos'), x); x = x+.22*fil(x, 2600, 7000); r = np.sqrt((x[np.abs(x) > .02]**2).mean()); G_[n] = np.tanh(x/r*.24*1.5)/1.5*1.35
    for n, a, b, d in VOZES: x = G_[n][int(a*R):int(b*R)].copy(); u_ = sosfiltfilt(butter(2, 18, 'low', fs=R, output='sos'), np.abs(x)); fal = u_ > .18*np.percentile(u_, 95); x = np.tanh(x*(.215/np.sqrt((x[fal]**2).mean()))**.9*1.15)/1.15; e = int(.012*R); x[:e] *= np.linspace(0, 1, e); x[-e:] *= np.linspace(1, 0, e); p = int((a+d)*R); x = x[:max(0, N-p)]; VOZ[p:p+len(x)] += x; n.startswith('nar') or poe(OUT, p/R, x, .10 if n == 'valente' else .05, 0, 2.2 if a+d > 3.1 else 0)   # personagem soa dentro da mata, com eco; o narrador soa colado no ouvido
    return   # (antes: um narrador só) frase baixa sobe, frase gritada desce: a voz fica no mesmo degrau do começo ao fim
    P_ = [(max(0, p[0][1]-.04), p[-1][1]+.40) for p in FALA]; ga = [(.21/np.sqrt((VOZ[int(a*R):int(b*R)]**2).mean()+1e-9))**.85 for a, b in P_]; ga = [min(4.6, q) for q in ga]; q = np.interp(np.arange(N)/R, [x for (a, b) in P_ for x in (a, b-.12)], [v for v in ga for _ in (0, 1)]); VOZ[:] = np.tanh(VOZ*q*1.15)/1.15
def baque(v=1., f0=46, d=.9): k = T(d); return np.tanh(2.2*(som(f0+110*np.exp(-k*20))*np.exp(-k*5.2)+.5*ru(d, 60, 420)*np.exp(-k*9)))*v
def madeira(f=720): k = T(.13); return (som(f*(1+.25*np.exp(-k*180)))*np.exp(-k*52)+.45*som(f*2.42*np.ones(len(k)))*np.exp(-k*80)+.35*ru(.13, 1500, 7000)*np.exp(-k*130))
def metal(f=2100, d=.8, q=7.): k = T(d); return sum(np.sin(P2*f*m*k+m)*np.exp(-k*q*(1+.4*i))/(1+i*.7) for i, m in enumerate((1, 1.51, 2.27, 2.94, 3.83)))*.35*np.minimum(1, k*900)
def moeda(): k = T(.32); f = g.uniform(3100, 4700); return (np.sin(P2*f*k)+.7*np.sin(P2*f*1.483*k)+.4*np.sin(P2*f*2.71*k))*np.exp(-k*g.uniform(13, 22))*.3
def espada(d=.26): k = T(d); u = k/d; x = ru(d, 700, 7500); return x*np.sin(np.pi*u**1.5)**2.2+.25*som(700+2600*u)*np.sin(np.pi*u**1.5)**3
def flash(): k = T(.45); return .6*ru(.45, 2500, 11000)*np.exp(-k*60)+np.sin(P2*(7800+1400*k)*k)*np.exp(-k*7)*.05
def rugido(d, f0=(120, 175, 150, 70), forca=1.):
    k = T(d); f = np.interp(k/d, (0, .15, .6, 1), f0); x = formante(garganta(d, f, 1.0), ((380, 1.), (760, .9), (1500, .55), (2900, .25)))+.6*formante(garganta(d, f*.503, .6), ((190, 1.), (420, .7))); return np.tanh(3.4*x*np.minimum(1, k*26)*np.minimum(1, (d-k)*3.2))*forca
def bolha_(): d = .07; k = T(d); f = g.uniform(500, 1100); return som(f*(1+1.3*k/d))*np.sin(np.pi*k/d)*.5
def tique(alto=1.): k = T(.05); return (som(np.full(len(k), 2300.*alto))*np.exp(-k*130)+.5*ru(.05, 3000, 9000)*np.exp(-k*200))
def bip(f=880, d=.16): k = T(d); return np.sign(np.sin(P2*f*k))*np.exp(-k*9)*.22*np.minimum(1, (d-k)*60)
def tambor(v=1.): k = T(.7); return (np.tanh(2.*som(58+70*np.exp(-k*26))*np.exp(-k*6.5))+.25*ru(.7, 200, 1800)*np.exp(-k*28))*v
def metais(ms, d): return sum(sopro_grave(m, d) for m in ms)
def main():
    voz(); t = T(27.8); fora = np.interp(t, (0, 3.05, 3.15, 27.8), (0, 0, 1, 1))
    poe(OUT, 0, ru(27.8, 180, 1100)*(.6+.4*np.sin(P2*.21*t+1))*fora, .030); poe(OUT, 0, ru(27.8, 2500, 7000)*(.5+.5*np.sin(P2*.17*t))*fora, .008, .3)
    # 1. dentro da boca: caverna molhada, escova, bolhas, toc toc
    d = 3.1; k = T(d); poe(OUT, 0, ru(d, 60, 340)*(.5+.5*np.sin(P2*.35*k))*np.minimum(1, (d-k)*20), .12, 0, .5); f0 = 0
    for a, b in ((6, 8), (6, 7), (5, 7)): [(poe(OUT, A('boca', q), cerda(n/30+.03), .30, .15, .5)) for q, n in ((f0, a), (f0+a, b))]; f0 += a+b
    for i in range(6): poe(OUT, A('boca', f0+3*i), cerda(.12), .26, .15, .5)
    for i in range(16): poe(OUT, g.uniform(.1, 2.6), bolha_(), .05, g.uniform(-.6, .6), .6)
    for q in (74, 79): poe(OUT, A('boca', q), madeira(640 if q == 74 else 690), .55, .1, .7)
    for q in (60, 66): poe(OUT, A('boca', q), metal(3300, .5, 9), .07, .2, .6)
    poe(OUT, A('boca', 70), ru(.5, 90, 500)*np.sin(np.pi*T(.5)/.5)**2, .05, 0, .4)
    # 2. a câmera puxa para trás, a escova bate no focinho
    poe(OUT, A('morto', 0), espada(.75)*.6, .16, -.2, .2)
    for q, v in ((36, 1.), (45, .75)): poe(OUT, A('morto', q), madeira(300), .42*v, .1, .3); poe(OUT, A('morto', q), baque(1., 60, .5), .34*v, .1, .3); poe(OUT, A('morto', q), pano(.18, 200, 1200), .12*v)
    poe(OUT, A('morto', 14), bip(520, .10), .20, .3); d = 1.1; k = T(d); poe(OUT, A('morto', 4), (np.sin(P2*175*k+3*np.sin(P2*6*k))*.5+.5*ru(d, 200, 900))*(.5+.5*np.sin(P2*3.1*k))*np.sin(np.pi*k/d), .028, .5)   # moscas
    # 3. o olho: silêncio, pálpebra, tique do relógio
    for i, q in enumerate((2, 12, 22, 34, 44)): poe(OUT, A('olho', q), tique(1. if i % 2 else .82), .16, 0, .5)
    d = .9; k = T(d); poe(OUT, A('olho', 14), formante(garganta(d, curva(d, (0, 44), (d, 38)), .8), ((180, 1.), (420, .5)))*np.sin(np.pi*k/d)**1.4, .55, 0, .5); poe(OUT, A('olho', 14), ru(.16, 400, 2200)*np.sin(np.pi*T(.16)/.16)**2, .10, 0, .3); poe(OUT, A('olho', 34), baque(1., 40, .7), .42, 0, .5)
    # 4. o golpe
    for q in range(0, 26, 6): poe(OUT, A('corre', q), passo(), .42, -.2, .2); poe(OUT, A('corre', q+3), pano(.16), .06)
    poe(OUT, A('corre', 11), rugido(.62, (95, 140, 165, 150)), .42, .3, .4); poe(OUT, A('salto', 0), pano(.5, 150, 1400), .16, -.4, .2); poe(OUT, A('salto', 11), espada(.26), .42, 0, .3)
    def golpe(c, v=1., q=18): poe(OUT, A(c, q), baque(1., 44, 1.0), .85*v, 0, .5); poe(OUT, A(c, q), metal(1700, .9, 6), .22*v, .1, .5); poe(OUT, A(c, q), ru(.22, 900, 9000)*np.exp(-T(.22)*20), .42*v, 0, .4)
    # 4b. a luta, num plano só: cada som no quadro da pancada
    L = lambda f: A('luta', f); sopro = lambda d, a, b, p=1.: ru(d, a, b)*np.sin(np.pi*(T(d)/d)**p)**2; raspa = lambda d: ru(d, 1500, 8000)*np.exp(-T(d)*7/d)*(.6+.4*np.sign(np.sin(P2*31*T(d)))); tosse = lambda: rugido(.20, (120, 95, 70, 52))
    for q in (0, 5, 9, 88, 91): poe(OUT, L(q), passo(), .40, -.1, .2)
    poe(OUT, L(1), rugido(.42, (110, 150, 170, 140)), .30, .2, .4); poe(OUT, L(11), sopro(.26, 200, 1800), .30, .2); poe(OUT, L(18), madeira(230), .75, .1, .3); poe(OUT, L(18), baque(1., 52, .7), .60, .1, .4); poe(OUT, L(18), ru(.35, 500, 6000)*np.exp(-T(.35)*11), .30, .1, .3); poe(OUT, L(13), pano(.4, 150, 1500), .22, -.4)
    [poe(OUT, L(19)+g.uniform(.05, .5), tique(g.uniform(.25, .6)), .07, g.uniform(-.6, .4), .2) for _ in range(9)]; poe(OUT, L(24), passo(1.4), .50, -.5, .2); poe(OUT, L(24), raspa(.30), .16, -.5)
    poe(OUT, L(30), rugido(.50, (70, 90, 105, 120)), .26, .4, .3); poe(OUT, L(41), sopro(.30, 120, 1300, 1.6), .60, .2); golpe('luta', .95, 48); poe(OUT, L(48), metal(2650, 1.1, 5), .20, -.1, .5); poe(OUT, L(52), espada(.30), .22, .3); poe(OUT, L(61), passo(1.5), .55, .5, .2); poe(OUT, L(61), baque(1., 70, .4), .34, .5); poe(OUT, L(62), raspa(.42), .24, .5); poe(OUT, L(62), metal(3300, .5, 6), .09, .5, .3); poe(OUT, L(76), metal(980, .45, 8), .20, .5, .3)
    poe(OUT, L(83), rugido(.62, (100, 150, 170, 120)), .34, -.3, .4); poe(OUT, L(84), sopro(.66, 100, 1500, 1.4), .62, 0); poe(OUT, L(91), pano(.45, 150, 1500), .24); poe(OUT, L(96), espada(.24), .14); poe(OUT, L(103), passo(1.5), .52, -.3, .2); poe(OUT, L(103), raspa(.28), .15, -.3)
    d = .60; k = T(d); u = k/d; poe(OUT, L(109), ru(d, 350, 4200)*u**2*np.minimum(1, (1-u)*14), .42, -.1, .3); poe(OUT, L(109), som(50+70*u**2)*u**1.5*np.minimum(1, (1-u)*14), .40)
    d = 1.60; k = T(d); env = np.minimum(1, k*16)*np.minimum(1, (d-k)*4.5); poe(OUT, L(127), np.tanh(2.2*ru(d, 60, 900))*env*(.75+.25*np.interp(k, np.linspace(0, d, 40), g.uniform(-1, 1, 40))), .50, 0, .3); poe(OUT, L(127), ru(d, 900, 5200)*env, .17, 0, .2); poe(OUT, L(127), rugido(1.45, (120, 150, 140, 105)), .26, -.2, .3); poe(OUT, L(128), metal(1500, .6, 9), .10, .2); poe(OUT, L(127), baque(1., 40, .9), .55, 0, .4)
    [poe(OUT, L(128)+g.uniform(0, 1.4), tique(g.uniform(.3, 1.)), .06, g.uniform(-.7, .7), .2) for _ in range(34)]; poe(OUT, L(168), sopro(.7, 1500, 8000, .4), .12, 0, .4); poe(OUT, L(175), tosse(), .42, -.2, .3); poe(OUT, L(182), tosse(), .30, -.2, .3)
    poe(OUT, L(179), passo(1.2), .40, .2); poe(OUT, L(183), espada(.24), .42, 0, .3); golpe('luta', .85, 188); poe(OUT, L(189), rugido(.48, (230, 190, 130, 75)), .42, -.2, .5); poe(OUT, L(193), pano(.40, 150, 1500), .22, -.2); poe(OUT, L(204), passo(1.6), .55, -.4, .2); poe(OUT, L(204), raspa(.28), .16, -.4)
    poe(OUT, L(216), metal(2300, .35, 9), .07, -.3, .3); poe(OUT, L(221), rugido(.78, (130, 205, 175, 120)), .62, .2, .4); poe(OUT, L(221), baque(1., 40, .9), .34, 0, .4); poe(OUT, L(232), passo(1.6), .50, -.3, .2); poe(OUT, L(232), pano(.5, 150, 1400), .24, -.3)
    golpe('salto'); poe(OUT, A('salto', 19), rugido(.5, (190, 150, 110, 60)), .35, .3, .5); poe(OUT, A('cai', 4), passo(1.4), .55, -.3, .3); poe(OUT, A('cai', 11), baque(1., 34, 1.5), .72, .2, .6); d = 1.2; k = T(d); poe(OUT, A('cai', 11), ru(d, 200, 3200)*np.exp(-k*4.4), .34, .2, .4); [poe(OUT, A('cai', 14)+i*.07, bip((523, 659, 784, 1047)[i], .14), .30, 0, .3) for i in range(4)]
    # 5. prêmio: saco, moedas, povo, microfones, flashes
    poe(OUT, A('premio', 10), pano(.16, 150, 1600), .30, .1); poe(OUT, A('premio', 10), baque(1., 80, .3), .30, .1)
    for i in range(34): poe(OUT, A('premio', g.uniform(2, 44)), moeda(), .10*g.uniform(.3, 1.), g.uniform(-.8, .8), .3)
    poe(OUT, A('premio', 11), metal(2600, .7, 6), .14, .2, .4); d = 2.1; k = T(d); pv = ru(d, 350, 2600)*(.6+.4*np.interp(k, np.linspace(0, d, 34), g.uniform(0, 1, 34)))*np.sin(np.pi*(k/d)**.8)**.7; poe(OUT, A('premio', 0), pv, .10, 0, .3)
    for q in (34, 37, 41): poe(OUT, A('premio', q), pano(.10, 300, 2600), .16, g.uniform(-.6, .6))
    for q in (37, 42, 45, 51, 55, 60): poe(OUT, A('premio', q), flash(), .24, g.uniform(-.7, .7), .3)
    # 6. a volta: brasas correm, corpo se refaz, ruge
    d = .95; k = T(d); u = k/d; poe(OUT, A('volta', 0), ru(d, 250, 5000)*u**2.2*np.minimum(1, (1-u)*18), .44, 0, .4); poe(OUT, A('volta', 0), som(45+60*u**2)*u**1.4*np.minimum(1, (1-u)*18), .50, 0, .3)
    for i in range(40): poe(OUT, A('volta', 24*g.uniform(.05, 1)**.6), tique(g.uniform(.4, 1.2)), .05, g.uniform(-.8, .8), .4)
    for i in range(3): poe(OUT, A('volta', i*7), bip(740, .13), .28, 0, .2)
    poe(OUT, A('volta', 27), baque(1., 38, 1.1), .42, 0, .4); poe(OUT, A('volta', 27), rugido(.90, (130, 205, 170, 92))*np.interp(T(.90), (0, .08, .5, .66, .9), (.8, .38, .38, 1., 1.)), .80, .05, .4); poe(OUT, A('volta', 27), ru(.75, 120, 2400)*np.exp(-T(.75)*3), .20, 0, .4)
    # 7. todo dia: a mesma pancada três vezes
    for c, v in (('dia1', .85), ('dia2', .72), ('dia3', .62)): poe(OUT, A(c, 10), espada(.26), .30*v); golpe(c, .8*v); poe(OUT, A(c, 1), tique(.7), .30, 0, .3); poe(OUT, A(c, 1), pano(.12, 300, 3000), .10)
    d = .68; k = T(d); poe(OUT, A('dia2', 1), ru(d, 1200, 9000)*np.minimum(1, k*30)*np.minimum(1, (d-k)*30), .11); d = .70; k = T(d); poe(OUT, A('dia3', 1), ru(d, 250, 1500)*np.sin(np.pi*k/d), .15); poe(OUT, A('dia3', 12), flash(), .22, -.3)
    # 8. alguém tem que limpar: palha, bota, olho
    for b in (-4, 23): poe(OUT, A('limpa', max(0, b+8.5)), cerda(.44), .26, -.2, .2); [poe(OUT, A('limpa', max(0, b+10))+g.uniform(0, .45), moeda(), .05*g.uniform(.4, 1), g.uniform(-.4, .5), .2) for _ in range(6)]
    for i in range(8): poe(OUT, A('limpa', 22+12*i), passo(1.1), .34*min(1, .5+.14*i if i < 4 else 1.3-.12*i), .8-.24*i, .2); poe(OUT, A('limpa', 24+12*i), pano(.10, 120, 700), .10, .8-.24*i)
    poe(OUT, A('limpa', 88), formante(garganta(1.1, curva(1.1, (0, 40), (1.1, 48)), .7), ((170, 1.), (400, .5)))*np.sin(np.pi*T(1.1)/1.1)**1.2, .75, .3, .5); poe(OUT, A('limpa', 89), ru(.14, 400, 2200)*np.sin(np.pi*T(.14)/.14)**2, .12, .3, .3)
    for i in range(3): q = 17.44+AV+i; q < 19.2+AV and poe(OUT, q, tique(1.), .24, 0, .4)
    # música: corda beliscada e fagote; cresce no golpe, fanfarra no prêmio, tambor na volta, some no final
    B = .345; base = ((45, 52, 48, 52), (43, 50, 47, 50))
    for j in range(8): q = .10+j*B; poe(MU, q, pizz(base[(j//4) % 2][j % 4], .7), .26, -.15, .25); j % 2 and poe(MU, q, pizz(base[(j//4) % 2][j % 4]+16, .4)+pizz(base[(j//4) % 2][j % 4]+19, .4), .08, .25, .25)
    poe(MU, 3.12, metais((33, 45), .5), .34, 0, .4); poe(MU, 4.32, metais((40, 52), .30), .26, 0, .4); d = 1.6; [poe(MU, A('olho', 2), sopro_grave(m, d)*np.sin(np.pi*T(d)/d), .07, 0, .5) for m in (57, 58, 63)]
    for j in range(8): q = 6.92+j*.172; poe(MU, q, tambor(.55+.05*j), .40, 0, .2); poe(MU, q, pizz((45, 45, 48, 45, 50, 48, 52, 53)[j], .4), .30)
    # a luta: bordão que corre, tambor nas pancadas, metais segurando a nota no fogo
    pas = 8/46
    for j in range(46): q = A('luta', 0)+j*pas; f_ = j*pas*30; ca = 124 < f_ < 172; poe(MU, q, pizz((45, 45, 57, 45, 48, 45, 56, 45, 45, 45, 57, 45, 50, 48, 47, 44)[j % 16]-(2 if 92 < f_ < 172 else 0), .4), .26 if not ca else .14); j % 4 in (0, 3) and poe(MU, q, tambor(.62 if j % 4 == 0 else .42), .34, 0, .2); j % 4 == 2 and poe(MU, q, ru(.08, 2500, 9000)*np.exp(-T(.08)*45), .10)
    for f_, m_, dd, v in ((18, (45, 52, 57), .16, .15), (48, (44, 51, 56, 60), .55, .20), (103, (47, 54, 59), .16, .13), (127, (41, 48, 53, 56), 1.4, .13), (188, (45, 57, 61, 64), .45, .19), (221, (40, 46, 52), .85, .17)): poe(MU, A('luta', f_), metais(m_, dd), v, 0, .4)
    for j in range(6): poe(MU, A('luta', 222)+j*.095, tambor(.35+.09*j), .32, 0, .2)
    poe(MU, 16.37, metais((45, 57, 60, 64), .6), .20, 0, .4)
    for q, m, dd in ((17.30, (60, 64, 67), .16), (17.48, (60, 64, 67), .16), (17.66, (65, 69, 72), .42), (18.20, (64, 67, 72), .16), (18.38, (65, 69, 74), .16), (18.56, (67, 72, 76), .62)): poe(MU, q, metais(m, dd), .15, 0, .4)
    for j in range(5): poe(MU, 17.3+j*.43, tambor(.6), .26, 0, .2); j < 4 and poe(MU, 17.515+j*.43, ru(.07, 3000, 9000)*np.exp(-T(.07)*50), .10)
    for j in range(5): poe(MU, 19.4+j*.17, tambor(.4+.10*j), .34, 0, .3)
    poe(MU, 20.3, metais((33, 39, 45), .75), .17, 0, .5)
    for c, m in (('dia1', 45), ('dia2', 44), ('dia3', 43)): poe(MU, A(c, 1), pizz(m, .5), .34); poe(MU, A(c, 11), pizz(m+3, .4), .24); poe(MU, A(c, 18), metais((m, m+12, m+15), .14), .17, 0, .3)
    for j in range(6): q = 23.52+j*.40; poe(MU, q, pizz((45, 52, 48, 52, 43, 50)[j], .7), .22, -.15, .25)
    poe(MU, 26.05, pizz(41, 1.2), .36, 0, .5); poe(MU, 26.05, metais((41, 47), .9), .12, 0, .6)
    ta = T(1.4); ir = np.stack([fil(g.normal(0, 1, len(ta))*np.exp(-ta*4.4)*np.minimum(1, ta*120), 200, 5000) for _ in range(2)], 1); ir /= np.sqrt((ir**2).sum(0)); eco = np.stack([fftconvolve(ECO[:, k], ir[:, k])[:N] for k in range(2)], 1)
    e = sosfiltfilt(butter(2, 7, 'low', fs=R, output='sos'), np.abs(VOZ)); du = 1-.82*np.clip(e/.060, 0, 1); du = np.minimum(du, np.roll(du, -int(.06*R))); du = (du*np.interp(np.arange(N)/R, (9.46, 9.58, 10.62, 10.80, 12.02, 12.14, 13.30, 13.50), (1, .62, .62, 1, 1, .56, .56, 1)))[:, None]   # tudo abaixa quando o narrador fala
    o = (OUT*.80+eco*.45)*du+MU*.72*du+VOZ[:, None]*1.0; n = int(TOTAL/30*R); o = np.tanh(o[:n]*.95)*.86; f = int(.25*R); o[-f:] *= np.linspace(1, 0, f)[:, None]
    w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close(); fx = ((OUT*.80+eco*.45+MU*.72)*du)[:n]; fu = np.sqrt((fx**2).mean(1)); fb = np.sqrt((np.stack([fil(fx[:, q], 300, 5000) for q in (0, 1)], 1)**2).mean(1)); vb = fil(VOZ[:n], 300, 5000); print('som', round(len(o)/R, 2), 'pico', round(float(np.abs(o).max()), 2))
    dB = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9)
    from abre_monta import FALA, FIM_
    for p, b in zip(FALA, FIM_): a_, b_ = int(p[0][1]*R), int((p[-1][1]+.35)*R); print(' '.join(x[0] for x in p).ljust(28), 'voz', round(dB(VOZ[a_:b_]), 1), 'fundo', round(dB(fu[a_:b_]), 1), 'folga', round(dB(VOZ[a_:b_])-dB(fu[a_:b_]), 1), 'folga na faixa da fala', round(dB(vb[a_:b_])-dB(fb[a_:b_]), 1))
main()
