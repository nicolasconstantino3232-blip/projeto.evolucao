"""SOM da cena de prova, preso aos mesmos tempos de prova.py. python3 prova_som.py saida.wav
Cada barulho nasce de uma coisa que se vê: tocha, garra, pedra, joelho no sabão, vassoura. Voz na frente, música abaixa para ela."""
import sys; SAI = sys.argv[1]; sys.argv = sys.argv[:1]; from som import *; import wave as wv
from scipy.signal import sosfiltfilt; from scipy.ndimage import maximum_filter1d
Q = dict(zero=114, patada=72, sabao=76, saida=70); Z0 = 0.; PT = 114/30; SB = 186/30; SD = 262/30; FIM = 332/30; N = int((FIM+2.2)*R); EF, MU, VO, ECO = (np.zeros((N, 2)) for _ in range(4)); g = np.random.default_rng(11)
def poe(b, t, s, v=1., pan=0., eco=0.):
    i = int(t*R); s = s[max(0, -i):]; i = max(0, i); s = s[:max(0, N-i)]; l, r = v*np.sqrt((1-pan)/2)*1.41, v*np.sqrt((1+pan)/2)*1.41; b[i:i+len(s), 0] += s*l; b[i:i+len(s), 1] += s*r
    if eco: ECO[i:i+len(s), 0] += s*l*eco; ECO[i:i+len(s), 1] += s*r*eco
def rampa(d, *p): t = T(d); return np.interp(t, [a for a, _ in p], [b for _, b in p])
def varre(d, f0, f1, larg=1.2, n=40): # ruído cujo tom caminha de f0 a f1
    x = np.zeros(int(d*R)); w = g.normal(0, 1, len(x)); m = len(x)//n+1
    for k in range(n+1): f = f0*(f1/f0)**(k/n); i = k*m; j0, j1 = max(0, i-m), min(len(x), i+m); y = fil(w[j0:j1], f/larg, f*larg) if j1-j0 > 60 else None; y is not None and x.__setitem__(slice(j0, j1), x[j0:j1]+y*np.interp(np.arange(j0, j1), (i-m, i, i+m), (0, 1, 0)))
    return x/(np.abs(x).max()+1e-9)
def crepita(d, dens=30, a=1800, b=9000): # estalo de brasa
    x = np.zeros(int(d*R)); [x.__setitem__(slice(i, i+240), x[i:i+240]+ru(.005, a, b)[:240][:len(x)-i]*np.exp(-np.arange(min(240, len(x)-i))/46)*g.uniform(.2, 1)) for i in g.integers(0, max(1, len(x)-240), int(dens*d))]; return x
def pedra(tam=1.): t = T(.20); f = g.uniform(260, 620)/tam; return (np.sin(PI2*f*t)*np.exp(-t*60)+.6*np.sin(PI2*f*2.31*t)*np.exp(-t*85)+ru(.20, 700, 5200)*np.exp(-t*95)*.7)
def grave(d, f=41.): t = T(d); return (np.sin(PI2*f*t)+.55*np.sin(PI2*f*1.055*t)+.35*np.sin(PI2*f*2.01*t+1))*np.minimum(1, t*2)*np.minimum(1, (d-t)*3).clip(0, 1)
def fogareu(d, cor=1.): t = T(d); return (ru(d, 50, 520*cor)*.9+ru(d, 400, 2600*cor)*.55*(.75+.25*np.sin(PI2*13*t+np.sin(PI2*2.3*t)*3))+.35*crepita(d, 90))
def bufo(d=.7): t = T(d); return ru(d, 90, 620)*np.sin(np.pi*(t/d)**.6)**1.3+.4*np.sin(PI2*np.cumsum(62+18*np.sin(np.pi*t/d))/R)*np.sin(np.pi*t/d)
def zero():
    for y, t, p in ((19.5, .28, 0), (13.5, .36, .2), (7.5, .86, -.35), (1.5, 1.34, .3)): # cada fileira de tochas: sopro, puf e o resto de brasa; mais alto quanto mais perto
        k = 1-(y-1.5)/18*.62; [(poe(EF, t-.05, varre(.42, 1900, 160)*np.exp(-T(.42)*4.5), .42*k, p+s, .6), poe(EF, t, boom(.45, 95, 48, .7), .34*k, p+s, .5), poe(EF, t+.05, crepita(.7, 40)*np.exp(-T(.7)*4), .20*k, p+s, .3)) for s in (-.35, .35)]
    poe(EF, 0, fogareu(1.42)*rampa(1.42, (0, 1), (.28, .9), (.40, .62), (.86, .55), (.95, .30), (1.33, .28), (1.40, 0)), .085, 0, .3)
    [poe(EF, t, tique(f), v, 0, .5) for t, f, v in ((.0, 1500, .20), (.30, 1500, .22))]; poe(EF, 1.30, ferro(2.0, (196, 233, 392, 466, 587), 1.9), .30, 0, .9); poe(EF, 1.30, boom(1.6, 72, 30, .4), .55, 0, .6)
    d = 1.12; poe(EF, 1.32, varre(d, 240, 3400, 1.5)*rampa(d, (0, .15), (.8, 1), (d-.04, .8), (d, 0)), .34, .25, .5); poe(EF, 1.32, crepita(1.5, 210, 1400, 8000)*rampa(1.5, (0, .2), (1.0, 1), (1.5, .1)), .30, .2, .4); poe(EF, 1.35, grave(1.10, 46)*rampa(1.10, (0, .1), (1.05, 1), (1.10, 0)), .30)
    poe(EF, 2.44, boom(1.2, 88, 34, .6), .60, .2, .6); poe(EF, 2.44, ferro(1.3, (311, 622, 932, 1244, 1866), 3.2), .10, .2, .9); poe(EF, 2.40, grave(1.45, 38), .16, .15); poe(EF, 2.62, bufo(.62), .34, .3, .5); poe(EF, 3.42, bufo(.38), .20, .3, .5); poe(EF, 2.5, crepita(1.3, 26), .16, .3, .4)
    [poe(EF, t, coracao(), .34) for t in (2.52, 3.40)]
def patada():
    a = PT; poe(EF, a-.04, rugido(1.05)*rampa(1.05, (0, .5), (.25, 1), (.75, .9), (1.05, 0)), .52, .25, .6); poe(EF, a+.12, varre(.55, 130, 620, 1.7)*np.sin(np.pi*T(.55)/.55), .62, -.1, .4); poe(EF, a+.44, varre(.34, 480, 150, 1.6)*np.sin(np.pi*T(.34)/.34), .42, .2, .3)
    poe(EF, a+.70, varre(.29, 380, 3000, 1.6)*rampa(.29, (0, .1), (.22, 1), (.29, 0)), .60, .1, .3); poe(EF, a+.62, varre(.40, 900, 2600, 1.8)*np.sin(np.pi*T(.40)/.40), .16, -.4)
    h = a+HIT; poe(EF, h, boom(1.9, 135, 27, .9), 1.05, .05, .5); poe(EF, h, ru(.5, 200, 5200)*np.exp(-T(.5)*13), .62, .05, .5); poe(EF, h+.004, ferro(.5, (540, 810, 1330, 2110, 3170), 14.), .22, .1, .5); poe(EF, h+.05, ru(1.3, 220, 2600)*np.exp(-T(1.3)*2.6), .17, 0, .3)
    [poe(EF, h+.10+float(x), pedra(float(s)), float(.30*np.exp(-x*1.7)*s**.6), float(p), .4) for x, s, p in zip(g.uniform(.0, 1.25, 34)**1.15, g.uniform(.5, 1.8, 34), g.uniform(-.8, .8, 34))]
    [poe(EF, a+t, boom(.20, f, 60, .9), v, -.35, .3) for t, f, v in ((1.10, 150, .36), (1.30, 170, .28), (1.54, 140, .34))]; poe(EF, a+1.58, varre(.30, 1500, 520, 1.5)*np.exp(-T(.30)*6), .22, -.35, .3); poe(EF, a+1.12, ru(.42, 700, 4200)*np.sin(np.pi*T(.42)/.42), .06, -.35)
    d = .86; t = T(d); poe(EF, a+2.4-d+.02, (np.sin(PI2*np.cumsum(70+150*(t/d)**2)/R)*.6+varre(d, 260, 1900, 1.4)*.8)*(t/d)**1.6, .34, .3, .4)
def lento_t(q, a=.86, b=1.26, k=.42): # tempo da ação → tempo do filme (inverso de prova.lento)
    e = lambda x, u, v: (lambda w: w*w*(3-2*w))(np.clip((x-u)/(v-u), 0, 1)); x = np.arange(0, 4, .004); return float(np.interp(q, x, np.concatenate([[0], np.cumsum(1/(1-(1-k)*e(x, a-.10, a+.02)*(1-e(x, b-.02, b+.12))))[:-1]*.004])))
def sabao():
    a = SB; d = SD-SB; L0, L1 = lento_t(.82), lento_t(1.32); poe(EF, a+.06, varre(.30, 300, 1500, 1.8)*np.linspace(.2, 1, int(.30*R)), .40, .4, .3)
    x = fogareu(d+.10, 1.5); y = fil(x, 30, 420)*1.9; m = rampa(d+.10, (0, 0), (L0, 0), (L0+.12, 1), (L1, 1), (L1+.12, 0)); poe(EF, a+.02, (x*(1-m)+y*m)*rampa(d+.10, (0, 0), (.70, 0), (.84, 1), (d-.25, 1), (d+.10, 0)), .46, .1, .3); poe(EF, a+.70, boom(.7, 100, 40, .8), .60, .3, .4); poe(EF, a+.10, varre(.58, 1500, 260, 1.6)*np.linspace(.1, 1, int(.58*R))**1.5, .26, .4, .4)   # na câmera lenta o fogo vira só o grave
    [poe(EF, a+t, passo(), .44, p, .3) for t, p in ((.05, -.2), (.217, .1), (.383, -.1), (.55, .2))]; k = lento_t(.74); poe(EF, a+k, boom(.22, 190, 80, .8), .42, 0, .3)
    dd = d-k; c = varre(dd, 2600, 900, 1.5); poe(EF, a+k, c*rampa(dd, (0, 1), (L0-k+.05, .5), (L1-k, .5), (dd, .55)), .20, 0, .2); [poe(EF, a+k+float(u), np.sin(PI2*np.cumsum(rampa(.05, (0, f), (.05, f*1.7)))/R)*np.hanning(int(.05*R)), .05, float(p)) for u, f, p in zip(g.uniform(0, dd-.06, 40), g.uniform(900, 2300, 40), g.uniform(-.6, .6, 40))]   # espuma: chiado e bolhas
    poe(EF, a+L0-.05, boom(1.1, 64, 28, .1), .60, 0, .4); [poe(EF, a+L0+.18+j*.52, coracao(), .55) for j in range(2)]; poe(EF, a+L1-.10, varre(.50, 260, 2400, 1.7)*rampa(.50, (0, 0), (.30, 1), (.50, 0)), .50, -.1, .3)
def saida():
    a = SD; c = varre(.64, 1300, 600, 1.5); poe(EF, a, c*rampa(.64, (0, .9), (.64, 0)), .24, 0, .3); [poe(EF, a+t, passo(), v, p, .4) for t, v, p in ((.84, .46, -.2), (1.02, .40, .2))]
    [poe(EF, a+t, varre(.22, 500, 1900, 1.5)*np.sin(np.pi*T(.22)/.22), v, p, .2) for t, v, p in ((.88, .20, -.4), (1.07, .27, .4), (1.25, .27, -.3))]; poe(EF, a+1.44, boom(.13, 260, 150, .4)+ferro(.13, (820, 1240, 1980, 2600, 3300), 40)*.2, .26, .1, .3)
    poe(EF, a, fogareu(.5)*rampa(.5, (0, .7), (.5, 0)), .20, .2, .4); t = T(.62); u = t/.62; f = 88+46*u**2; x = np.tanh(1.3*sum(np.sin(PI2*np.cumsum(f*k)/R)*b for k, b in ((1, 1.), (2, .8), (3, .5), (4, .3))))*np.sin(np.pi*u**.8); poe(EF, a+1.12, x*.7+.3*bufo(.62), .30, -.35, .6); poe(EF, a+.3, crepita(2.2, 22), .12, -.3, .4)   # o dragão pergunta "hã?"
    [poe(EF, a+float(t), np.sin(PI2*np.cumsum(rampa(.06, (0, f), (.06, f*1.8)))/R)*np.hanning(int(.06*R)), .045, float(p)) for t, f, p in zip(g.uniform(.1, 2.1, 18), g.uniform(900, 2000, 18), g.uniform(-.6, .6, 18))]
def musica():
    ac = lambda t, d, n, v=.12, a=.02, br=8: [poe(MU, t, corda(NOTA(m), d, 1., a, br), v, (-.4, .4, -.15, .2, 0)[j % 5], .25) for j, m in enumerate(n)]
    ac(0, 1.35, (38, 45, 53), .10, .25); ac(1.30, 1.12, (37, 44, 49, 56), .16, .7); [poe(MU, 1.32+j*.0933, corda(NOTA(49+j), .11, 1, .006, 6), .05+.010*j, .3) for j in range(12)]   # sobe em semitom até o dragão existir; aí cala, para o "Oi" cair no silêncio
    [poe(MU, t, pizz(NOTA(m)), .20, p, .4) for t, m, p in ((3.52, 58, -.2), (3.64, 54, .2))]
    b = 60/150; bai = (38, 38, 50, 38, 41, 38, 49, 38); t0 = PT-.02
    for j in range(int((SB+.75-t0)/(b/2))): t = t0+j*b/2; h = abs(t-(PT+HIT)) < .20; h or poe(MU, t, corda(NOTA(bai[j % 8]), b*.48, 1, .006, 10), .22, .15*(-1)**j); h or (j % 2 == 0 and poe(MU, t, boom(.45, 125, 46, .6), .50)); h or (j % 2 and poe(MU, t, ru(.10, 2500, 9000)*np.exp(-T(.10)*46), .16, .3)); h or (j % 4 == 2 and poe(MU, t, ru(.22, 500, 4200)*np.exp(-T(.22)*24), .30, 0, .3))
    ac(PT, .92, (50, 57, 62, 65), .13); ac(PT+HIT+.22, 1.2, (46, 58, 62, 65), .13); ac(SB, .82, (43, 55, 58, 62, 67), .13); L0, L1 = SB+lento_t(.82), SB+lento_t(1.32); ac(L0, L1-L0+.1, (38, 50, 57, 64), .11, .35, 5); poe(MU, L1-.42, varre(.50, 300, 5200, 1.6)*np.linspace(0, 1, int(.50*R))**2, .30)
    t0 = L1+.06
    for j in range(int((SD+1.12-t0)/(b/2))): t = t0+j*b/2; poe(MU, t, corda(NOTA(bai[j % 8]+3), b*.48, 1, .006, 10), .22, .15*(-1)**j); j % 2 == 0 and poe(MU, t, boom(.45, 125, 46, .6), .50); j % 2 and poe(MU, t, ru(.10, 2500, 9000)*np.exp(-T(.10)*46), .16, .3)
    ac(SD-.02, .60, (46, 58, 62, 65), .13); ac(SD+.58, .60, (48, 60, 64, 67), .14); ac(SD+1.18, 1.3, (50, 57, 62, 66, 69, 74), .16, .015, 10); poe(MU, SD+1.18, boom(1.3, 110, 34, .5), .55, 0, .4); [poe(MU, SD+t, pizz(NOTA(m)), .20, p, .4) for t, m, p in ((2.06, 62, -.2), (2.18, 57, .2))]
HIT = .98
def voz():
    for k, t, v in (('p_susto', 2.65, .55), ('p_oi', 3.02, 1.05), ('p_ha', SD+1.13, .85), ('p_sabao', SD+1.49, 1.)): w = wv.open(f'{AQ}/voz/{k}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)/32768; x = x/np.sqrt((x[np.abs(x) > .02]**2).mean())*.13*v; poe(VO, t, x, 1.); poe(ECO, t, x, .16)
if __name__ == '__main__':
    zero(); patada(); sabao(); saida(); musica(); voz(); ta = T(1.7); ir = np.stack([fil(g.normal(0, 1, len(ta))*np.exp(-ta*3.9)*np.minimum(1, ta*90), 160, 5200) for _ in range(2)], 1); ir /= np.sqrt((ir**2).sum(0)); eco = np.stack([fftconvolve(ECO[:, k], ir[:, k])[:N] for k in range(2)], 1)
    e, m, v = EF+eco*.50, MU*.62, VO; q = np.sqrt(np.convolve((v**2).max(1), np.ones(2400)/2400, 'same')); ab = sosfiltfilt(butter(1, 9, fs=R, output='sos'), maximum_filter1d(lim(q/.030), int(.16*R))).clip(0, 1)[:, None]   # abre espaço um pouco antes da fala, senão grito curto fica enterrado
    o = v*1.9+e*(1-.62*ab)+m*(1-.75*ab); o = np.tanh(o*1.05)*.93; o = o[:int(FIM*R)]; n = int(.10*R); o[-n:] *= np.linspace(1, 0, n)[:, None]
    w = wv.open(SAI, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close(); dB = lambda x: round(20*np.log10(np.sqrt((x**2).mean())+1e-9), 1); print('som', round(len(o)/R, 2), 's pico', round(float(np.abs(o).max()), 2)); r_ = (e*(1-.62*ab)+m*(1-.75*ab))
    for k, a, b in (('susto', 2.65, 2.9), ('oi', 3.04, 3.42), ('ha', SD+1.27, SD+1.45), ('sabao', SD+1.53, SD+2.1)): i, j = int(a*R), int(b*R); print(k, 'voz', dB(v[i:j]*1.9), 'fundo', dB(r_[i:j]))
    print('nível por meio segundo', [dB(o[i:i+R//2]) for i in range(0, len(o)-R//4, R//2)])
