"""BASE DA ANIMAÇÃO CONTÍNUA de Lixo Lendário (só matemática; testar: python3 anima.py). Toda cena é uma função do tempo t em segundos.
seq(t, (0, pose0), (1.2, pose1, 'sai'), ...) mistura poses canal a canal, com atraso natural: quadril puxa, tronco segue, braço e mão chegam depois, dedos por último.
boca(chave, t) = desenho da boca tirado do volume da voz gravada (voz/bocas.json, 30 por segundo)."""
import math, json, os
AQ = os.path.dirname(os.path.abspath(__file__))
lim = lambda x: max(0., min(1., x)); mix = lambda a, b, u: a+(b-a)*u
def e(t, a, b): u = lim((t-a)/max(b-a, 1e-6)); return u*u*u*(u*(u*6-15)+10)                 # acelera e freia
def sai(t, a, b): u = lim((t-a)/max(b-a, 1e-6)); return 1-(1-u)**3                           # chega freando
def bate(t, a, b): u = lim((t-a)/max(b-a, 1e-6)); return u**3                                # acelera até a pancada
def mola(t, a, b, q=.16, n=1.5): u = lim((t-a)/max(b-a, 1e-6)); return e(t, a, a+(b-a)*.55)+q*math.sin(max(0, u-.45)/.55*n*2*math.pi)*(1-u)**1.5*(u > .45)   # passa do ponto e assenta
CURVA = dict(e=e, sai=sai, bate=bate, mola=mola)
ATRASO = dict(quadril=0., pos=0., giro=.0, torce=.03, inclina=.03, tomba=.03, queixo=.06, cabeca=.06, olhar=-.05, maoE=.06, maoD=.06, cotE=.05, cotD=.05, palmaE=.09, palmaD=.09, punhoE=.10, punhoD=.10, dedosE=.12, dedosD=.12, pano=.16)
def mx(a, b, u):
    if isinstance(a, dict) or isinstance(b, dict): a, b = a or {}, b or {}; return {k: mx(a.get(k, b.get(k)), b.get(k, a.get(k)), u) for k in {**a, **b}}
    if isinstance(a, (str, bool, type(None))) or isinstance(b, (str, bool, type(None))): return a if u < .5 else b
    if hasattr(a, '__len__') and hasattr(b, '__len__'): return tuple(mx(x, y, u) for x, y in zip(a, b))
    if hasattr(a, '__len__'): return tuple(mx(x, b, u) for x in a)
    if hasattr(b, '__len__'): return tuple(mx(a, y, u) for y in b)
    return a+(b-a)*u
def seq(t, *ks, atraso=1.):
    """ks = (tempo de chegada, pose, [curva], [duração]); sem duração, a pose viaja desde a chave anterior"""
    ks = [(k[0], k[1], k[2] if len(k) > 2 else 'e', k[3] if len(k) > 3 else None) for k in ks]; nomes = {c for k in ks for c in k[1]}; r = {}
    for c in nomes:
        v, ta = None, None; at = ATRASO.get(c, 0.)*atraso
        for tk, p, cu, du in ks:
            if c not in p: continue
            if v is None: v, ta = p[c], tk; continue
            a = max(ta, tk-du) if du else ta; u = CURVA[cu](t, a+at, tk+at) if at >= 0 else CURVA[cu](t, a, tk+at); v = mx(v, p[c], u) if c != 'rosto' else mx(v, p[c], u); ta = tk
        r[c] = v
    return r
def vivo(p, t, forca=1., fase=0.):
    """respiração, troca de peso e tremor miúdo: ninguém congela"""
    s = math.sin((t+fase)*3.6)*forca; w = math.sin((t+fase)*1.94+1.)*forca; z = math.sin((t+fase)*5.3)*forca; q = dict(p); h = q.get('quadril', (0, 0, .88)); q['quadril'] = (h[0]+.010*w, h[1], h[2]+.004*s-.004); q['tomba'] = q.get('tomba', 0)-.014*w; q['cabeca'] = q.get('cabeca', 0)+.020*w; q['inclina'] = q.get('inclina', 0)+.008*s; q['queixo'] = q.get('queixo', 0)+.010*z
    for c in 'ED':
        d = q.get('dedos'+c, .3); f = lambda x, i: lim(x+.05*math.sin((t+fase)*2.3+i*.8)*forca*(1-abs(2*lim(x)-1)*.6)); q['dedos'+c] = tuple(f(x, i) for i, x in enumerate(d if hasattr(d, '__len__') else (d,)*5))
    return q
def pisca(ro, t, em, dur=.15):
    ro = dict(ro)
    for a in em:
        u = (t-a)/dur
        if 0 <= u < 1: ro['olho'] = .1
    return ro
_B = json.load(open(AQ+'/voz/bocas.json')) if os.path.exists(AQ+'/voz/bocas.json') else {}
def boca(k, t, calado='traco'):
    """t = segundos desde o começo da fala"""
    L = _B.get(k, ''); i = int(t*30); return dict(_='', f='fala', o='o', e='riso', d='dentes', g='grito')[L[i]] or calado if 0 <= i < len(L) else calado
def fala(k): return len(_B.get(k, ''))/30
def gera_bocas():
    """voz/*.wav → uma letra por quadro: _ calado, f a o boca aberta, e sorriso aberto, d dentes, g grito. Troca no mínimo a cada 2 quadros, no volume da sílaba e no brilho do som (agudo = dentes)"""
    import numpy as np, wave, glob; r = {}
    for f in sorted(glob.glob(AQ+'/voz/*.wav')):
        w = wave.open(f); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float).reshape(-1, w.getnchannels()).mean(1)/32768; sr = w.getframerate(); n = int(len(x)/sr*30)+1; v, b = [], []
        for i in range(n): a = x[int(i*sr/30):int((i+1.3)*sr/30)]; a = a if len(a) > 9 else np.zeros(64); F = np.abs(np.fft.rfft(a*np.hanning(len(a)))); fr = np.fft.rfftfreq(len(a), 1/sr); v.append(np.sqrt((a**2).mean())); b.append((F*fr).sum()/(F.sum()+1e-9))
        v, b = np.array(v), np.array(b); pk = np.percentile(v, 95)+1e-9; u = v/pk; s = ''; ult, quando = '_', -9
        for i in range(n):
            c = '_' if u[i] < .13 else 'd' if b[i] > 3300 and u[i] < .6 else 'g' if u[i] > 1.02 and pk > .16 else 'f' if u[i] > .60 else 'e' if b[i] > 1750 else 'o'
            if c != ult and (i-quando >= 2 or c == '_'): ult, quando = c, i
            s += ult
        r[os.path.basename(f)[:-4]] = s
    json.dump(r, open(AQ+'/voz/bocas.json', 'w')); return r
if __name__ == '__main__':
    for k, s in gera_bocas().items(): print(k, len(s), {c: s.count(c) for c in '_fedog'}, 'trocas/s', round(sum(a != b for a, b in zip(s, s[1:]))/len(s)*30, 1), s[:60])
    a, b = dict(maoE=(0, 0, 1), dedosE=.2, rosto=dict(boca='o', olho=1.)), dict(maoE=(1, 0, 1), dedosE=(1, 1, 1, 1, 1), rosto=dict(boca='riso', olho=.5)); print([round(seq(t/10, (0, a), (1, b, 'mola'))['maoE'][0], 2) for t in range(12)], seq(2, (0, a), (1, b)))
