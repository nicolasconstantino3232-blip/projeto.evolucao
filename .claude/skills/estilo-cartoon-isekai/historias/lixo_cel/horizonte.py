"""ONDE HÁ CHÃO NO QUADRO, pela câmera de verdade: vale para qualquer inclinação, altura ou giro. Sombra e luz de efeito só existem onde o raio do ponto encontra o chão."""
import numpy as np
def chao_visto(M, lente, w, h, longe=(17., 26.)):
    """0..1 por ponto: 1 no chão perto, some entre longe[0] e longe[1] metros, 0 no céu. M = câmera no mundo; lente em mm, sensor de 24 mm de altura"""
    M = np.array(M, np.float64); f = lente/24*h; x, y = np.meshgrid(np.arange(w)+.5-w/2, h/2-np.arange(h)-.5); z = M[2, 0]*x/f+M[2, 1]*y/f-M[2, 2]; ok = z < -1e-4; t = np.where(ok, -M[2, 3]/np.where(ok, z, -1.), 1e9)
    d = [M[i, 0]*x/f+M[i, 1]*y/f-M[i, 2] for i in (0, 1)]; r = np.hypot(d[0], d[1])*t; k = np.clip((longe[1]-r)/(longe[1]-longe[0]), 0, 1); return (k*k*(3-2*k)*ok).astype(np.float32)
def borda(M, lente, w=90, h=160, folga=.03):
    """fração de baixo do quadro que precisa ser desenhada para cobrir todo o chão"""
    l = np.where(chao_visto(M, lente, w, h).max(1) > 0)[0]; return float(min(1., max(.02, 1-l[0]/h+folga))) if len(l) else .02
