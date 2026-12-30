"""MESA DE SOM das partes 2, 3 e 4: exec(som_parte.abre('parte2', segundos)) traz os instrumentos da abertura, a dublagem da parte e fecha(saida), que mixa e mede a folga da voz."""
import os; AQ_ = os.path.dirname(os.path.abspath(__file__))
def abre(mod, dur):
    s = open(os.path.join(AQ_, 'abre_som.py')).read(); s = s[s.index('import sys'):s.index('def main():')]
    for a, b in (('AQ = os.path.dirname(os.path.abspath(__file__))', f'AQ = {AQ_!r}'), ("'N = int(27.9*R)'", f"'N = int({dur}*R)'"), ('from abre_monta import INI, TOTAL, AV, VOZES', f'from {mod} import INI, TOTAL, VOZES, FALA, FIM_')): assert s.count(a) == 1, a; s = s.replace(a, b)
    return s+FECHA
FECHA = r'''
def agua_som(d, forca=1.): k = T(d); return (ru(d, 350, 6500)*(.7+.3*np.interp(k, np.linspace(0, d, int(d*24)+2), g.uniform(-1, 1, int(d*24)+2)))+.5*ru(d, 1500, 9000))*np.minimum(1, k*14)*np.minimum(1, (d-k)*5)*forca
def gota_som(f=900): d = .09; k = T(d); return som(f*(1+1.1*(k/d)**2))*np.exp(-k*34)*.8
def melado(d=.35, f=240): k = T(d); return fil(ru(d, 120, 2400)*(.4+.6*(np.sin(P2*curva(d, (0, 26), (d, 9))*k) > .1)), 150, 1800)*np.sin(np.pi*k/d)**.6*1.5+som(curva(d, (0, f), (d, f*.55)))*np.sin(np.pi*k/d)**2*.25
def ploc(f=420): d = .14; k = T(d); return som(f*(1+1.6*(k/d)**1.5))*np.exp(-k*22)+.4*ru(d, 700, 4000)*np.exp(-k*70)
def elo(): return metal(g.uniform(2300, 4200), .22, 16)
def ferro_cai(v=1.): s = lambda x: np.pad(x, (0, max(0, int(1.6*R)-len(x))))[:int(1.6*R)]; return (s(metal(620, 1.6, 3.2))*1.5+s(metal(1130, 1.2, 5))+s(baque(1., 40, 1.0))*1.1+ru(1.6, 400, 7000)*np.exp(-T(1.6)*13)*.7)*v
def mata_som(d): t = T(d); poe(OUT, 0, ru(d, 180, 1100)*(.6+.4*np.sin(P2*.21*t+1)), .030); poe(OUT, 0, ru(d, 2500, 7000)*(.5+.5*np.sin(P2*.17*t)), .008, .3)
def tiques(ini, zero, v=.24): q = zero; [poe(OUT, zero-i, tique(1. if i % 2 else .84), v, 0, .5) for i in range(1, 20) if zero-i >= ini]
def fecha(saida, fim=.12):
    ta = T(1.4); ir = np.stack([fil(g.normal(0, 1, len(ta))*np.exp(-ta*4.4)*np.minimum(1, ta*120), 200, 5000) for _ in range(2)], 1); ir /= np.sqrt((ir**2).sum(0)); eco = np.stack([fftconvolve(ECO[:, k], ir[:, k])[:N] for k in range(2)], 1); e = sosfiltfilt(butter(2, 7, 'low', fs=R, output='sos'), np.abs(VOZ)); du = 1-.80*np.clip(e/.060, 0, 1); du = np.minimum(du, np.roll(du, -int(.06*R)))[:, None]
    o = (OUT*.80+eco*.45)*du+MU*.72*du+VOZ[:, None]; n = int(TOTAL/30*R); o = np.tanh(o[:n]*.95)*.86; f = int(fim*R); o[-f:] *= np.linspace(1, 0, f)[:, None]; w = wave.open(saida, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close()
    fx = ((OUT*.80+eco*.45+MU*.72)*du)[:n]; fb = np.sqrt((np.stack([fil(fx[:, q], 300, 5000) for q in (0, 1)], 1)**2).mean(1)); vb = fil(VOZ[:n], 300, 5000); dB = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); print('som', round(len(o)/R, 2), 'pico', round(float(np.abs(o).max()), 2)); [print(' '.join(x[0] for x in p).ljust(36), 'folga na faixa da fala', round(dB(vb[int(p[0][1]*R):int((p[-1][1]+.3)*R)])-dB(fb[int(p[0][1]*R):int((p[-1][1]+.3)*R)]), 1)) for p in FALA]
'''
