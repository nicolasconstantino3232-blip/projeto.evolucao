"""Fogo genérico em fluido, para colar em qualquer ponto do mundo. python luta_poder_sim.py <pasta> <estouro|tocha|cometa|labareda>
Cada um é um filme quadrado (T = calor, D = fumaça) que o acabamento escala pela distância."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from fluido import *
D, Q = sys.argv[1:3]; os.makedirs(D, exist_ok=True); Z = 320; N = 3; TT, DD = [], []
def grava(s): TT.append((s.T*150).clip(0, 255).astype('uint8')); DD.append((s.D*150).clip(0, 255).astype('uint8'))
if Q == 'estouro': # 40 quadros; chão em y = 250
    s = Fluido(Z, Z, .976, .050, .38, .990, sem=5); c = (160, 214)
    for f in range(40):
        for k in range(N):
            w = f+k/N
            if w < 6:
                g = 1-w/6; d = np.hypot(s.xx-c[0], s.yy-c[1]); a = np.arctan2(s.yy-c[1], s.xx-c[0]); jato = .5+.5*np.sin(a*5+1.3)*np.sin(a*3-.7)+.35*np.sin(a*11+2); R = 56*(.42+.10*w)*(.62+.62*jato); m = np.clip((1-d/R)/.5+.3, 0, 1)
                s.fonte(m*np.clip(.62+.30*(1-d/R)+s.ruido(9, .34), .12, 1.05), 1., .5); s.sopro(m*np.clip(.6+s.ruido(12, .7), 0, 2), .72*g); dr = m*g*3.1*jato; s.u += dr*np.cos(a)+m*s.ruido(12, 3.2*g); s.v += dr*np.sin(a)-m*1.3*g+m*s.ruido(12, 3.2*g)
            if w > 9: s.esfria = .966
            s.D = np.maximum(s.D, np.clip(s.T-.20, 0, .35)*2.); s.passo()
        grava(s)
elif Q == 'tocha': # 60 quadros em laço: fogo preso num ponto (mão), sobe
    s = Fluido(Z, Z, .952, .085, .40, .9, sem=8); c = (160, 230)
    for f in range(100):
        for k in range(N): m = s.disco(c, 30); s.fonte(m*np.clip(.85+s.ruido(8, .30), .2, 1.2), 1., 0, (s.g.normal(0, .6), -2.4), .45); s.u += m*s.ruido(9, .9); s.passo()
        if f >= 40: grava(s)
elif Q == 'cometa': # bola que voa para a DIREITA: o ar passa por ela, a cauda sobra atrás
    s = Fluido(Z, Z, .955, .012, .42, .93, sem=11); c = (236, 160)
    for f in range(74):
        for k in range(N): m = s.disco(c, 34); s.fonte(m*np.clip(1.02-.30*np.hypot(s.xx-c[0]-6, s.yy-c[1])/34+s.ruido(7, .16), .2, 1.15), 1.05, .1, (-3.4, 0), .5); s.u += m*s.ruido(8, 1.5); s.v += m*s.ruido(8, 1.5); s.passo()
        if f >= 34: grava(s)
else: # labareda que nasce do chão e some: 14 quadros
    s = Fluido(Z, Z, .955, .095, .40, .95, sem=14)
    for f in range(16):
        for k in range(N): g = max(0, 1-f/9); m = np.clip(1-np.abs(s.xx-160)/46, 0, 1)*np.clip(1-np.abs(s.yy-268)/20, 0, 1); s.fonte(np.clip(m*1.6, 0, 1)*np.clip(.9+s.ruido(8, .4), 0, 1.25)*(g > 0), 1.1*g**.4, .15, (s.g.normal(0, .5), -6.5*g), .6); s.u += m*s.ruido(9, 1.6); s.passo()
        grava(s)
np.savez_compressed(f'{D}/{Q}.npz', T=np.array(TT), D=np.array(DD)); print(Q, len(TT))
