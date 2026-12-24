#!/usr/bin/env python3
"""Efeitos sonoros sintetizados (sem amostras de terceiros) para a cena de exemplo.
uso: python3 som.py saida.wav   Os tempos abaixo seguem a linha do tempo de cena.js (30 fps)."""
import numpy as np, sys, wave
SR, N = 48000, 390; R = np.random.default_rng(7); M = np.zeros((int(N/30*SR)+SR, 2))
T = lambda d: np.arange(int(d*SR))/SR
def filtro(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(F/(1+(f/hi)**4)*((f/lo)**4/(1+(f/lo)**4) if lo else 1), len(x))
ruido = lambda d, lo, hi: (lambda y: y/np.abs(y).max())(filtro(R.standard_normal(int(d*SR)), lo, hi))
def por(q, x, v, pan=0): i = int(q/30*SR); x = x[:len(M)-i]; M[i:i+len(x), 0] += x*v*(1-max(0, pan)); M[i:i+len(x), 1] += x*v*(1+min(0, pan))
def pancada(d, f0, f1, k): t = T(d); return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*18))/SR)*np.exp(-t*k)
def sopro(d, lo, hi, pico=.5): t = np.linspace(0, 1, int(d*SR)); return ruido(d, lo, hi)*np.where(t < pico, (t/pico)**2, ((1-t)/(1-pico))**1.5)
sino = lambda f, d: np.sin(2*np.pi*f*T(d))*np.exp(-T(d)*6)*np.minimum(1, T(d)*400)
# ambiente: vento, grilo e fogo crescente
v = ruido(14, 60, 500); por(0, v*(.7+.3*np.sin(T(14)*1.1)), .05)
for q in range(0, N, 26):
    if not 100 < q < 300: t = T(.28); por(q+9*R.random(), np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*34*t) > 0)*np.sin(np.pi*t/.28), .008, R.random()*1.6-.8)
f = filtro(R.standard_normal(int(9.3*SR)), 90, 900); f /= np.abs(f).max(); por(0, f*np.interp(T(9.3)*30, [10, 80, 101, 102, 190, 193, 254, 279], [0, .5, .9, .4, 1, .4, 1.1, 0]), .13)
for i in range(150): q = 30+230*R.random(); por(q, ruido(.02, 1500, 9000)*np.exp(-T(.02)*200), .10*R.random(), R.random()*1.4-.7)
# cada fala mexe a boca: murmúrio curto no lugar da narração
# (troque por narração de verdade; ver capítulo 8)
for q in [*range(8, 28, 4), *range(34, 50, 4)]: por(q, sino(260+60*R.random(), .09)+.4*sino(520, .09), .05)
por(80, sino(330, .5), .06); por(84, sopro(.25, 300, 3000), .22); por(91, pancada(.4, 300, 90, 9), .35); por(91, sino(880, .3), .06)
for i, q in enumerate(range(102, 192, 5)): por(q, pancada(.12, 170, 70, 30)+.35*ruido(.12, 700, 5000)*np.exp(-T(.12)*35), .28, .15*(-1)**i)
for i in range(20): q = 104+i*4.5; g = .08+.2*i/20; por(q, pancada(.16, 90, 45, 20), g, .3); por(q+1.4, pancada(.14, 80, 42, 22), g*.8, .3)
for q in (116, 142, 168): por(q, sopro(.4, 300, 2600), .15, .7 if q % 4 else -.7)
for q in range(124, 129): por(q, sino(1200+90*(q-124), .05), .05)
for i in range(13): q = 194+60*(i/13)**.9; por(q, pancada(.18, 95, 42, 18), .08+.32*i/13, -.8+.8*i/13)
por(208, sino(660, .25), .05); por(232, sopro(.9, 80, 900, .92), .32); por(236, sopro(.35, 400, 4000, .3), .28)
# impacto: vácuo curto, soco grave, estalo de madeira, cauda
i = int(250/30*SR); j = int(254/30*SR); M[i:j] *= np.linspace(1, .12, j-i)[:, None]
por(254, pancada(1.2, 160, 38, 4), 1.0); por(254, ruido(.5, 80, 5000)*np.exp(-T(.5)*11), .75); por(255, ruido(.12, 900, 4500)*np.exp(-T(.12)*40), .5); por(258, ruido(1.4, 40, 300)*np.exp(-T(1.4)*3), .35)
for q in (260, 263, 267, 274): por(q, ruido(.06, 800, 3500)*np.exp(-T(.06)*70), .18, R.random()-.5)
por(270, pancada(.5, 110, 45, 9), .5); por(258, sopro(3, 1500, 7000, .2), .05); por(276, sopro(1.3, 2500, 9000, .1), .10)
for a, q in enumerate((281, 284, 287, 290)): por(q, sino([523, 659, 784, 1047][a], .5), .08)
for q in (300, 314, 330, 345): por(q, sino(1500+60*(q % 5), .16)*np.sin(2*np.pi*9*T(.16)), .025)
por(334, sino(392, .4), .06); por(372, sino(1175, .5), .06); por(376, pancada(.15, 500, 260, 25), .10)
x = M[:int(N/30*SR)]; x = np.tanh(x*1.5); x *= .84/np.abs(x).max(); n = SR//4; x[-n:] *= np.linspace(1, 0, n)[:, None]
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
