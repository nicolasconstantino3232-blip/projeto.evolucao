"""SOM de Lixo Lendário, preso ao relógio do filme (roteiro.py). python3 som.py saida.wav [de] [até] [cartão de título em: segundo,duração]
Tudo sintetizado, menos as vozes (voz/*.wav). Três ônibus: vozes, efeitos (com eco do salão ou da rua) e música que abaixa quando alguém fala."""
import numpy as np, sys, os, wave, json; import roteiro as RO; from scipy.signal import fftconvolve, butter, sosfilt
AQ = os.path.dirname(os.path.abspath(__file__)); R = 48000; g = np.random.default_rng(7); PI2 = 2*np.pi; DE, ATE = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (0., RO.FIM); TIT = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None; N = int((RO.FIM+3)*R)
T = lambda d: np.arange(int(d*R))/R; som = lambda f: np.sin(PI2*np.cumsum(np.broadcast_to(f, np.shape(f)))/R); lim = lambda x: np.clip(x, 0, 1)
def fil(x, a, b): return sosfilt(butter(2, [max(20, a), min(b, R*.47)], 'band', fs=R, output='sos'), x)
def ru(d, a, b): x = fil(g.normal(0, 1, int(d*R)+2000), a, b)[2000:]; return x/(np.abs(x).max()+1e-9)
def env(d, at, qu): t = T(d); return np.minimum(1, t/max(at, 1e-4))*np.exp(-np.maximum(0, t-at)*qu)
EF, MU, VO = (np.zeros((N, 2)) for _ in range(3)); ECO = np.zeros((N, 2)); C = {k: v[0] for k, v in RO.CENAS.items()}
def poe(b, t, s, v=1., pan=0., eco=0.):
    i = int(t*R); s = s[max(0, -i):]; i = max(0, i); s = s[:max(0, N-i)]; l, r = v*np.sqrt((1-pan)/2)*1.41, v*np.sqrt((1+pan)/2)*1.41; b[i:i+len(s), 0] += s*l; b[i:i+len(s), 1] += s*r
    if eco: ECO[i:i+len(s), 0] += s*l*eco; ECO[i:i+len(s), 1] += s*r*eco
def boom(d=1.5, f0=110, f1=32, su=.5): t = T(d); return np.tanh(2.*(som(f1+(f0-f1)*np.exp(-t*10))*np.exp(-t*3.4)+su*ru(d, 40, 700)*np.exp(-t*7)))
def vento(d, a=400, b=5000, p=1.7): u = T(d)/d; return ru(d, a, b)*np.sin(np.pi*u**p)**2
def ferro(d=1.2, f=(1180, 1730, 2540, 3380, 4710), q=5.): t = T(d); return sum(np.sin(PI2*k*t*(1+.0006*i))*np.exp(-t*(q+i*1.6))/(1+i*.4) for i, k in enumerate(f))*.35+ru(d, 2500, 14000)*np.exp(-t*50)*.6
def moeda(): f = g.choice([2350, 2640, 2960, 3520])*g.uniform(.98, 1.02); t = T(.35); return (np.sin(PI2*f*t)+.6*np.sin(PI2*f*1.51*t)*np.exp(-t*12))*np.exp(-t*16)*.4
def passo(p='pedra'): t = T(.16); return {'pedra': ru(.16, 300, 3200)*np.exp(-t*55)+.8*som(60+90*np.exp(-t*50))*np.exp(-t*34), 'tapete': ru(.16, 120, 1100)*np.exp(-t*40)+.7*som(55+60*np.exp(-t*45))*np.exp(-t*28)}[p]
def range_(d, f0, f1): t = T(d); u = t/d; f = f0+(f1-f0)*u+12*np.sin(PI2*3.1*t); k = (np.sin(PI2*np.cumsum(f*.5)/R) > .82).astype(float); return fil(k+.3*g.normal(0, 1, len(t))*k, 380, 3600)*np.sin(np.pi*lim(u))**.5
def rugido(d=1.5): t = T(d); u = t/d; f = 74*(1+.5*np.sin(np.pi*lim(u*1.1)))*(1+.03*np.sin(PI2*23*t)); x = sum(np.sin(PI2*np.cumsum(f*k)/R+.4*k)*a for k, a in ((1, 1.), (1.5, .7), (2, .8), (3, .6), (4.02, .5), (5.5, .35), (7, .25))); x = np.tanh(x*1.4)+.75*ru(d, 200, 3800)*(.6+.4*np.sin(PI2*31*t)); return np.tanh(x)*np.minimum(1, t*9)*np.minimum(1, (d-t)*3.2)
def torcida(d, sem=0): # muita gente gritando ao mesmo tempo
    x = np.zeros(int(d*R)); q = np.random.default_rng(sem)
    for _ in range(int(26*d)): dd = q.uniform(.5, 1.3); t = T(dd); f = q.uniform(170, 480)*(1+.10*np.sin(np.pi*t/dd)); s = sum(np.sin(PI2*np.cumsum(f*k)/R+q.uniform(0, 6))*a for k, a in ((1, .5), (2, 1), (3, .8), (4, .5), (5, .3)))*np.sin(np.pi*t/dd)**.8*q.uniform(.4, 1); i = q.integers(0, max(1, len(x)-len(s))); s = s[:len(x)-i]; x[i:i+len(s)] += s
    return fil(x, 300, 3000)/16+.28*ru(d, 500, 4200)
def corda(f, d, v=1., a=.03, br=6): t = T(d); s = sum(np.sin(PI2*f*k*t*(1+de)+k)/k**1.15 for k in range(1, br+1) for de in (-.0018, .0021)); return s*np.minimum(1, t/a)*np.minimum(1, (d-t)/min(.18, d*.4)).clip(0, 1)*v*.22
def pizz(f, d=.5): t = T(d); return sum(np.sin(PI2*f*k*t)*np.exp(-t*(7+3*k))/k for k in range(1, 6))*.5
NOTA = lambda n: 440*2**((n-69)/12)
def bloco_cidade():
    a = C['cidade']; d = 8.3; t = T(d); poe(EF, a, ru(d, 90, 900)*np.minimum(1, t*1.2)*.5, .10); poe(EF, a, vento(2.6, 200, 1600, .8), .20, -.3); poe(EF, a, som(np.full(int(5.4*R), 92.))*0+ru(5.4, 110, 420)*(.6+.4*np.sin(PI2*27*T(5.4)))*np.interp(T(5.4), (0, .4, 4.8, 5.4), (0, 1, .8, 0)), .07)
    [poe(EF, a+x, (lambda q: (np.sign(np.sin(PI2*f*q))*.5+np.sin(PI2*f*1.26*q))*np.minimum(1, q*40)*np.minimum(1, (.22-q)*30).clip(0, 1))(T(.22)), .022, p) for x, f, p in ((.7, 392, -.6), (1.0, 392, -.6), (2.6, 330, .5))]
    x = torcida(d, 3); poe(EF, a, x*np.interp(t, (0, 2, 4.8, 5.3, 6.9, 7.5, d), (.04, .10, .30, .8, .9, .5, 0)), .17)
    [poe(EF, a+5.2+k*.30, passo('tapete'), .34, .12*(-1)**k) for k in range(9)]; poe(EF, a+5.05, vento(.4), .30, .3); poe(EF, a+6.55, vento(.35), .28, -.3); poe(EF, a+6.9, rugido(1.3), .16, .1, .5)
def bloco_dragao():
    a = C['dragao']; poe(EF, a+.05, rugido(1.55), .62, .12, .5); [poe(EF, a+x, boom(.5, 80, 40, .3), .30, .1, .3) for x in (1.55, 1.85, 2.15)]; [poe(EF, a+1.32+k*.15, passo(), .40, -.2, .3) for k in range(4)]; [poe(EF, a+x, vento(.42, 120, 1500), .34, .2) for x in (.2, .95, 1.55, 2.1)]
    poe(EF, a+1.80, vento(.6, 300, 4200), .30, -.2); poe(EF, a+2.30, vento(.24, 900, 9000, 2.4), .62); poe(EF, a+2.5, ferro(1.4), .55, 0, .5); poe(EF, a+2.5, boom(1.9, 150, 28), 1.0, 0, .4); poe(EF, a+2.95, boom(1.2, 80, 26, .9), .62, .2, .5); poe(EF, a+2.98, ru(.9, 200, 2600)*np.exp(-T(.9)*4.5), .30, .2, .4); poe(EF, a+2.75, passo(), .5, -.2, .3)
    [poe(EF, a+3.0+g.random()*.6, moeda(), .16, g.uniform(-.7, .7), .4) for _ in range(9)]
def bloco_pose():
    a = C['pose']; [poe(EF, a+g.random()*3.9, moeda(), g.uniform(.07, .16), g.uniform(-.8, .8), .4) for _ in range(46)]; [poe(EF, a+x, ferro(1.6, (2093, 2637, 3136, 4186, 5274), 2.4), .20, .25, .6) for x in (.60, 1.98, 3.48)]; [poe(EF, a+x, vento(.26), .22, p) for x, p in ((.35, .3), (1.7, -.3), (3.3, 0))]; poe(EF, a, torcida(4.4, 9)*np.interp(T(4.4), (0, .5, 3.6, 4.4), (0, .55, .55, 0)), .11, 0, .3)
def bloco_porta():
    a = C['porta']; [poe(EF, a+x, (lambda q: np.sin(PI2*(900+700*np.exp(-q*40))*q)*np.exp(-q*30))(T(.2)), .05, p, 1.2) for x, p in ((.35, .6), (3.4, -.5))]; poe(EF, a+.10, ru(.1, 200, 2400)*np.exp(-T(.1)*50), .30, -.2, .4); poe(EF, a+.18, range_(1.0, 210, 330), .20, -.2, .4); poe(EF, a+1.12, boom(.35, 120, 60, .8), .22, -.2, .4)
    [poe(EF, a+x, passo(), .24, -.1, .3) for x in (.55, .92, 1.32, 1.78)]; poe(EF, a+.5, ru(1.6, 260, 1700)*(.5+.5*np.sin(PI2*2.6*T(1.6)))*np.interp(T(1.6), (0, .2, 1.3, 1.6), (0, 1, .8, 0)), .11, -.2, .2); poe(EF, a+1.95, boom(.3, 90, 50, .8), .26, -.2, .3); poe(EF, a+3.95, boom(.16, 260, 170, .9), .34, 0, .4)
def fogo(a, b, v=.05): d = b-a; k = (g.random(int(d*R)//700+1) > .82).repeat(700)[:int(d*R)]; poe(EF, a, ru(d, 90, 700)*.6+ru(d, 1500, 8000)*k*.5, v, 0, .3)
def tambor(a, b, bpm, pad, v=.5): # percussão épica
    dt = 30/bpm; k = 0
    while a+k*dt < b: x = pad[k % len(pad)]; x == 'X' and poe(MU, a+k*dt, boom(.7, 120, 45, .5), v); x == 'x' and poe(MU, a+k*dt, boom(.28, 190, 90, .8), v*.42, .2*(-1)**k); k += 1
def musica():
    a, d, p, n = C['cidade'], C['dragao'], C['pose'], C['porta']
    for q, (t0, dur, ac) in enumerate(((a, 2.05, (45, 57, 60, 64)), (a+2., 2.05, (41, 53, 57, 60)), (a+4., 1.55, (48, 55, 60, 64)), (a+5.5, 1.3, (43, 55, 59, 62)), (a+6.75, 1.35, (45, 57, 61, 64, 69)))): [poe(MU, t0, corda(NOTA(m), dur, 1., .10 if q else .5, 7), .105, (-.4, .4, -.15, .15, 0)[j]) for j, m in enumerate(ac)]
    [poe(MU, a+4.+k*.1875, corda(NOTA(m), .17, 1, .008, 5), .085, .3) for k, m in enumerate([69, 64, 69, 72, 69, 72, 76, 72, 71, 67, 71, 74, 71, 74, 79, 74, 73, 76, 81, 76, 73])]; tambor(a+4., d, 160, 'XxxxX.xxXxxxX.Xx', .26)
    [poe(MU, d+x, corda(NOTA(m), 1.35, 1, .02, 9), .20, pn) for x, ms in ((0, (38, 50, 53)), (1.3, (37, 49, 52, 56))) for m, pn in zip(ms, (-.3, .3, 0, .2))]; tambor(d+1.3, d+2.45, 180, 'XxXx', .5)
    for x, dur, ac in ((0., .32, (60, 64, 67)), (.34, .16, (60, 64, 67)), (.52, .9, (65, 69, 72)), (1.45, .45, (67, 71, 74)), (1.95, 2.2, (72, 76, 79, 84))): [poe(MU, p+x, corda(NOTA(m), dur, 1.2, .015, 10), .15, (-.3, .3, 0, .1)[j]) for j, m in enumerate(ac)]
    tambor(p, p+3.7, 120, 'X..xX.xx', .34)
    [poe(MU, n+1.95+x, pizz(NOTA(m)), .15, .2*(-1)**k, .3) for k, (x, m) in enumerate(((0., 55), (.5, 58), (1., 62), (1.5, 58), (2.0, 61), (2.05, 49)))]
def vozes():
    for k, quem, t in RO.FALAS:
        w = wave.open(f'{AQ}/voz/{k}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)/32768; x = x.reshape(-1, w.getnchannels()).mean(1); r_ = w.getframerate(); x = np.interp(np.arange(int(len(x)*R/r_))*r_/R, np.arange(len(x)), x) if r_ != R else x; x = x/np.sqrt((x[np.abs(x) > .02]**2).mean())*.13; poe(VO, t, x, 1.); C['dragao'] < t and not (k in ('h2',)) and poe(ECO, t, x, .10)
def monta():
    bloco_cidade(); bloco_dragao(); bloco_pose(); bloco_porta(); fogo(C['dragao'], C['zero'], .035); musica(); vozes(); ta = T(1.6); ir = np.stack([g.normal(0, 1, len(ta))*np.exp(-ta*4.2)*np.minimum(1, ta*90) for _ in range(2)], 1); ir = np.stack([fil(ir[:, k], 160, 5200) for k in range(2)], 1); ir /= np.sqrt((ir**2).sum(0)); i0, i1 = int(DE*R), int(ATE*R); eco = np.stack([fftconvolve(ECO[i0:i1, k], ir[:, k])[:i1-i0] for k in range(2)], 1)
    e, m, v = EF[i0:i1]+eco*.55, MU[i0:i1], VO[i0:i1]; q = np.abs(v).max(1); n = int(.02*R); cs = np.cumsum(np.concatenate([[0.], q*q])); m_ = n*3; ix = np.arange(len(q)); q = np.sqrt((cs[np.minimum(ix+m_, len(q))]-cs[np.maximum(ix-m_, 0)])/(2*m_)); aberto = lim(q/.05); aberto = sosfilt(butter(1, 5, fs=R, output='sos'), aberto).clip(0, 1)[:, None]; o = v*1.5+e*(1-.70*aberto)+m*(1-.80*aberto)*1.05
    if TIT: # cartão de título: pancada, metal e o acorde da série
        z = np.zeros((int(TIT[1]*R), 2)); k = int((TIT[0]-DE)*R); o = np.concatenate([o[:k], z, o[k:]]); x = lambda t, s, vv: o.__setitem__((slice(k+int(t*R), k+int(t*R)+len(s[:len(o)-k-int(t*R)])),), o[k+int(t*R):k+int(t*R)+len(s[:len(o)-k-int(t*R)])]+s[:len(o)-k-int(t*R)][:, None]*vv); x(0., boom(1.6, 140, 30), .75); x(.0, ferro(1.6, (740, 1110, 1660, 2490, 3320), 3.), .28); [x(.02, corda(NOTA(mm), TIT[1]-.05, 1, .02, 9), .13) for mm in (45, 57, 64, 69, 73)]; [x(.30+j*.09, moeda(), .16) for j in range(5)]
    o = np.tanh(o*1.02)*.93; n = int(.06*R); o[-n:] *= np.linspace(1, 0, n)[:, None]; return o, v
if __name__ == '__main__': o, v = monta(); w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); print('som', round(len(o)/R, 2), 's pico', round(float(np.abs(o).max()), 2))
