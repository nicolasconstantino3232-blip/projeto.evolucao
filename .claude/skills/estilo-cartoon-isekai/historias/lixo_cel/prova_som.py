"""SOM da prova de movimento: python3 prova_som.py saida.wav folhas.npz passos.json. Cada som nasce do quadro em que a coisa acontece. Tudo sintetizado."""
import numpy as np, sys, json, wave; from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt
R = 48000; g = np.random.default_rng(12); P2 = 2*np.pi; N = int(8.5*R); E, V0, S_ = 170, 94, 70; F = lambda q: q/30; T = lambda d: np.arange(int(d*R))/R; lim = lambda x: np.clip(x, 0, 1); OUT = np.zeros((N, 2)); ECO = np.zeros((N, 2)); MU = np.zeros((N, 2))
def fil(x, a, b): return sosfilt(butter(2, [max(20, a), min(b, R*.47)], 'band', fs=R, output='sos'), x)
def ru(d, a, b): x = fil(g.normal(0, 1, int(d*R)+2000), a, b)[2000:]; return x/(np.sqrt((x**2).mean())*3.2+1e-9)
def curva(d, *p): return np.interp(T(d), [q[0] for q in p], [q[1] for q in p])
def som(f): return np.sin(P2*np.cumsum(f)/R)
def poe(b, t, s, v=1., pan=0., eco=.12):
    i = int(t*R); s = s[max(0, -i):]; i = max(0, i); s = s[:max(0, N-i)]; l, r = v*np.sqrt((1-pan)/2)*1.41, v*np.sqrt((1+pan)/2)*1.41; b[i:i+len(s), 0] += s*l; b[i:i+len(s), 1] += s*r; ECO[i:i+len(s), 0] += s*l*eco; ECO[i:i+len(s), 1] += s*r*eco
def formante(x, fs, q=9.): # boca: ressonâncias de garganta grande
    y = 0
    for f, a in fs: y = y+a*sosfilt(butter(1, [f*(1-1/q), f*(1+1/q)], 'band', fs=R, output='sos'), x)
    return y
def garganta(d, f0, asp=.35): # pulso grave rouco
    t = T(d); f = f0*(1+.025*np.sin(P2*5.5*t)+.03*np.interp(t, np.linspace(0, d, int(d*40)+2), g.normal(0, 1, int(d*40)+2))); ph = np.cumsum(f)/R % 1; x = np.where(ph < .4, np.sin(np.pi*ph/.4)**2, 0)-.16; return x+asp*g.normal(0, .35, len(t))*(.4+.6*(ph < .5))
def passo(v=1.): t = T(.20); return (ru(.20, 260, 2600)*np.exp(-t*60)*1.1+som(62+80*np.exp(-t*55))*np.exp(-t*32)*.9+np.roll(ru(.20, 1800, 6500)*np.exp(-t*90)*.35, int(.035*R)))*v
def cerda(d): # palha na pedra: muitos estalinhos que seguem a força do braço
    t = T(d); u = t/d; e = np.sin(np.pi*u**.75)**1.3; k = (g.random(int(d*R)//40+1) > .42).repeat(40)[:int(d*R)]; return (ru(d, 1500, 9500)*(.45+.55*k)+.5*ru(d, 500, 2200))*e
def pano(d=.22, a=300, b=2600): t = T(d); return ru(d, a, b)*np.sin(np.pi*t/d)**1.5
def folha(): t = T(.09); return ru(.09, 2200, 9000)*np.exp(-t*g.uniform(40, 80))
def pizz(m, d=.6): f = 440*2**((m-69)/12); t = T(d); return sum(np.sin(P2*f*k*t*(1+.0003*k*k))*np.exp(-t*(6+3.2*k))/k for k in range(1, 7))*.5*np.minimum(1, t*400)
def sopro_grave(m, d): f = 440*2**((m-69)/12); t = T(d); return sum(np.sin(P2*f*k*t+.4*np.sin(P2*5*t)*lim(t-.2))*a for k, a in ((1, .5), (2, 1.), (3, .7), (4, .45), (5, .25), (6, .12)))*.3*np.minimum(1, t*22)*np.minimum(1, (d-t)*9)
def main():
    D = np.load(sys.argv[2]); PS = json.load(open(sys.argv[3])); t = T(8.4)
    # mata: vento nas copas, grilo distante, pássaro
    poe(OUT, 0, ru(8.4, 180, 1100)*(.6+.4*np.sin(P2*.21*t+1)), .035); poe(OUT, 0, ru(8.4, 2500, 7000)*(.5+.5*np.sin(P2*.17*t)), .010, .3)
    for q, f, p in ((.55, 2700, -.7), (.78, 3100, -.7), (2.6, 2500, .6), (2.8, 2850, .6), (2.98, 2600, .6)): d = .11; poe(OUT, q, som(f*(1+.18*np.sin(np.pi*T(d)/d)))*np.sin(np.pi*T(d)/d), .022, p, .8)
    # dragão dormindo: puxa (assobio grave) e solta (ronco)
    for k in range(0, E-30, 46):
        a = F(k); d = .70; x = garganta(d, curva(d, (0, 46), (d, 60)), .7); poe(OUT, a+.02, formante(x, ((240, 1.), (620, .5), (1500, .25)))*np.sin(np.pi*T(d)/d)**1.2, .60, .25, .25); d = .72; poe(OUT, a+.76, ru(d, 150, 1300)*np.sin(np.pi*(T(d)/d)**.6)**1.4, .16, .25, .25)
    for q in PS['passos']: poe(OUT, F(q), passo(), .30, -.55+.004*q, .22)
    for a, b in zip(PS['passos'], PS['passos'][1:]): poe(OUT, F((a+b)/2), pano(.20), .035, -.4)
    poe(OUT, F(S_+3), pano(.30, 250, 2200), .10, -.2); poe(OUT, F(S_+10), pano(.24, 500, 3600), .16, -.1); k = T(.16); poe(OUT, F(S_+19), (som(210+90*np.exp(-k*60))*np.exp(-k*42)+.8*ru(.16, 900, 6000)*np.exp(-k*34)), .24, -.1, .25)   # vassoura encosta no chão
    for b in (V0, V0+28): poe(OUT, F(b+8.5), cerda(.44), .30, -.1, .2); poe(OUT, F(b+2), pano(.18), .04, -.3); poe(OUT, F(b+22), pano(.20), .05, .1); [poe(OUT, F(b+10)+g.uniform(0, .5), folha(), .05*g.uniform(.4, 1), g.uniform(-.3, .5)) for _ in range(16)]
    # folha no focinho, coceira, dois puxões, espirro
    poe(OUT, F(E-28), folha(), .10, .3)
    for i in (0, 4, 8): d = .13; x = garganta(d, curva(d, (0, 95+i*3), (d, 120+i*4)), .9); poe(OUT, F(E-24+i), formante(x, ((420, 1.), (1250, .7), (2300, .35)))*np.sin(np.pi*T(d)/d), .34+.02*i, .3, .2)
    for q, d, f0, f1, v in ((E-18, .22, 90, 150, .50), (E-13, .40, 95, 235, .85)): # "ah… AAAH"
        u = T(d)/d; poe(OUT, F(q), formante(garganta(d, curva(d, (0, f0), (d, f1)), .8), ((560, 1.), (980, .8), (2500, .3)))*np.sin(np.pi*u**1.6)**.7*(.4+.6*u), v, .3, .25); poe(OUT, F(q), ru(d, 700, 5200)*(u**1.6)*np.minimum(1, (1-u)*14), .22*v, .3, .2)
    a = F(E+1); d = .62; k = T(d); f = curva(d, (0, 250), (.05, 330), (.20, 170), (d, 74)); x = formante(garganta(d, f, .9), ((480, 1.), (900, .8), (1900, .5), (3200, .3))); poe(OUT, a, np.tanh(3.*x*np.minimum(1, k*160)*np.exp(-k*4.2)), .95, .25, .55)
    poe(OUT, a, ru(.10, 2500, 12000)*np.exp(-T(.10)*22), .55, .2, .4); d = 1.0; k = T(d); poe(OUT, a+.02, ru(d, 180, 5200)*np.minimum(1, k*70)*np.exp(-k*4.6), .62, .1, .4); d = 1.2; k = T(d); poe(OUT, a, np.tanh(2.*som(34+88*np.exp(-k*13))*np.exp(-k*4)), .62, .1, .25)
    d = 1.5; k = T(d); poe(OUT, a+.12, ru(d, 300, 2600)*np.sin(np.pi*(k/d)**.45)**2, .22, -.3, .3)   # vento passa por ela
    Pf = D['P']; pousa = [(f, i) for i in range(2, Pf.shape[1]) for f in range(E+22, 244) if Pf[f, i, 2] < .03 and Pf[f-1, i, 2] >= .03]; g.shuffle(pousa); [poe(OUT, F(f), folha(), .035*g.uniform(.4, 1.), float(np.clip(Pf[f, i, 0]/2, -.8, .8)), .1) for f, i in pousa[:70]]
    d = 1.3; k = T(d); poe(OUT, F(E+14), ru(d, 1800, 8000)*np.sin(np.pi*k/d)**1.5*(.5+.5*(g.random(int(d*R)//300+1).repeat(300)[:len(k)] > .4)), .10, 0, .2)   # farfalhar das folhas no ar
    poe(OUT, F(E+19), pano(.16, 200, 900), .12, .3); poe(OUT, F(E+34), folha(), .16, -.3, .1); tt = T(.09); poe(OUT, F(E+34), som(np.full(len(tt), 1500.))*np.exp(-tt*70), .05, -.3, .3)   # folha no coque
    d = .55; x = garganta(d, curva(d, (0, 210), (.12, 175), (d, 120)), .5); poe(OUT, F(E+46), formante(x, ((330, 1.), (850, .4), (2100, .2)))*np.sin(np.pi*(T(d)/d)**.6)**1.2, .30, .35, .25)   # gemidinho de vergonha
    d = .75; k = T(d); poe(OUT, F(E+57), ru(d, 500, 3400)*np.sin(np.pi*(k/d)**.7)**1.6, .13, -.4, .12)   # ela suspira pelo nariz
    # música: passo de fagote e corda beliscada, para no susto, volta com duas notas secas
    for j, (m, q) in enumerate(((45, 0), (52, 1), (48, 2), (52, 3), (43, 4), (50, 5), (47, 6), (50, 7), (45, 8), (52, 9), (48, 10), (52, 11))): b = .42; (.35+q*b < F(E-26)) and (poe(MU, .35+q*b, pizz(m, .7), .30, -.15, .25), q % 2 and poe(MU, .35+q*b, pizz(m+12, .4)+pizz(m+16 if j < 4 or j > 7 else m+15, .4), .10, .25, .25))
    for q, m in ((.77, 69), (1.19, 72), (1.61, 71), (2.03, 67), (2.45, 69), (3.71, 72), (4.13, 74), (4.34, 72)): poe(MU, q, pizz(m, .5), .13, .2, .35)
    d = 1.0; [poe(MU, F(E-19), sopro_grave(m, d-.42)*np.linspace(.2, 1, int((d-.42)*R)), .10, 0, .3) for m in (44, 50, 56)]
    [poe(MU, F(E+52)+q, sopro_grave(m, .22), .34, -.1, .3) for q, m in ((0, 45), (.34, 40))]; poe(MU, F(E+52)+.34, pizz(40, 1.0), .4, 0, .3)
    ta = T(1.4); ir = np.stack([fil(g.normal(0, 1, len(ta))*np.exp(-ta*4.4)*np.minimum(1, ta*120), 200, 5000) for _ in range(2)], 1); ir /= np.sqrt((ir**2).sum(0)); eco = np.stack([fftconvolve(ECO[:, k], ir[:, k])[:N] for k in range(2)], 1); o = OUT+MU*.75+eco*.55; n = int(F(245)*R); o = np.tanh(o[:n]*1.55)*.90; f = int(.10*R); o[-f:] *= np.linspace(1, 0, f)[:, None]
    w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close(); dB = lambda x: round(20*np.log10(np.sqrt((x**2).mean())+1e-9), 1); print('som', round(len(o)/R, 2), 'pico', round(float(np.abs(o).max()), 2)); print('nível a cada 1/4 s', [dB(o[i:i+R//4]) for i in range(0, len(o)-R//8, R//4)])
main()
