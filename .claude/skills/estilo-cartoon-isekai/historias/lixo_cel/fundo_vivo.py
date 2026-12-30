"""CENÁRIO EM 2K SEM REDESENHAR TUDO: poucos quadros-chave do cenário (cor, luz do sol separada e distância) e, para cada quadro do filme, a câmera anda DENTRO deles com paralaxe de verdade.
Sombra de quem se mexe: passe pequeno que diz quanto do sol cada ponto ainda recebe; a cor final tira só a luz do sol, então sombra em cima de sombra não escurece duas vezes."""
import numpy as np, cv2, OpenEXR
def le(aq):
    """camadas do EXR do Blender → dict com cor, sol (o que o sol pôs), z"""
    n = {}
    with OpenEXR.File(aq) as f:
        for p in f.parts:
            for k, v in p.channels.items(): x = v.pixels; n[k] = (x if x.ndim == 3 else x[..., None]).astype(np.float32)
    def rgb(q):
        L = [k for k in n if q in k]; m = next((k for k in L if n[k].shape[-1] >= 3), None); return n[m][..., :3] if m else np.concatenate([n[next(k for k in L if k.endswith('.'+c))] for c in 'RGB'], -1)
    z = next(v for k, v in n.items() if 'Depth' in k or k.endswith('.Z') or k == 'Z')[..., 0]; cor = rgb('Combined'); return dict(cor=cor, sol=np.minimum(rgb('Diffuse Direct') if any('Diffuse Direct' in k for k in n) else rgb('DiffDir'), 50)*rgb('Diffuse Color' if any('Diffuse Color' in k for k in n) else 'DiffCol'), z=np.minimum(z, 400.))
class Camera:
    """mesma conta da câmera do Blender: M = matriz 4x4 no mundo, lente em mm, altura do sensor 24"""
    def __init__(s, M, lente, W, H): s.M = np.array(M, np.float64); s.f = lente/24*H; s.W, s.H = W, H
def leva(chave, C0, C1, voltas=5):
    """traz a imagem-chave (câmera C0) para a câmera C1. para cada ponto do quadro novo, procura de onde ele veio, corrigindo pela distância achada. devolve imagem, sol, peso (0 onde a chave não via aquilo)"""
    H, W = C1.H, C1.W; X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); T = np.linalg.inv(C1.M)@C0.M; R, t = T[:3, :3].astype(np.float32), T[:3, 3].astype(np.float32); z = chave['z']; ox, oy = (C0.W-1)/2, (C0.H-1)/2; px, py = (W-1)/2, (H-1)/2
    # caminho direto: ponto (x, y, z) da chave → ponto do quadro novo
    x0, y0 = np.meshgrid(np.arange(C0.W, dtype=np.float32), np.arange(C0.H, dtype=np.float32)); P = np.stack([(x0-ox)/C0.f*z, -(y0-oy)/C0.f*z, -z], -1); Q = P@R.T+t; zi = np.maximum(-Q[..., 2], 1e-3); u = Q[..., 0]/zi*C1.f+px; v = -Q[..., 1]/zi*C1.f+py; du, dv = u-(x0*(C1.f/C0.f)+px-ox*(C1.f/C0.f)), v-(y0*(C1.f/C0.f)+py-oy*(C1.f/C0.f)); k = C0.f/C1.f; bx, by = (X-px)*k+ox, (Y-py)*k+oy; sx, sy = bx.copy(), by.copy()
    for _ in range(voltas): a = cv2.remap(du, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); b = cv2.remap(dv, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); sx, sy = bx-a*k, by-b*k
    a = cv2.remap(du, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); b = cv2.remap(dv, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); e = np.hypot(sx-(bx-a*k), sy-(by-b*k)); zn = cv2.remap(zi.astype(np.float32), sx, sy, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    ruim = e > 1.5; lin = np.where(ruim.mean(1) > .01)[0]
    if len(lin): # chão colado na lente: o passo simples não chega lá. passo com inclinação (linha primeiro, depois coluna), só nas linhas que precisam
        l0, l1 = lin[0], lin[-1]+1; gx = np.clip(np.gradient(du, axis=1), -.8, 12); gy = np.clip(np.gradient(dv, axis=0), -.8, 12); q = lambda im, x, y: cv2.remap(im, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); BX, BY = bx[l0:l1], by[l0:l1]; nx, ny = np.clip(BX, 0, C0.W-1).copy(), np.clip(BY, 0, C0.H-1).copy()
        for _ in range(14): ny = np.clip(ny-(ny-BY+k*q(dv, nx, ny))/(1+k*q(gy, nx, ny)), -4, C0.H+3).astype(np.float32); nx = np.clip(nx-(nx-BX+k*q(du, nx, ny))/(1+k*q(gx, nx, ny)), -4, C0.W+3).astype(np.float32)
        en = np.hypot(nx-(BX-q(du, nx, ny)*k), ny-(BY-q(dv, nx, ny)*k)); t = en < e[l0:l1]; sx[l0:l1] = np.where(t, nx, sx[l0:l1]); sy[l0:l1] = np.where(t, ny, sy[l0:l1]); e[l0:l1] = np.where(t, en, e[l0:l1]); zn[l0:l1] = q(zi.astype(np.float32), sx[l0:l1], sy[l0:l1])
    p = np.exp(-(e/1.5)**2)*((sx > -1) & (sy > -1) & (sx < C0.W) & (sy < C0.H)); m = lambda im: cv2.remap(im, sx, sy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return m(chave['cor']), m(chave['sol']), p.astype(np.float32), zn
def entre(ka, Ca, kb, Cb, C, u):
    """mistura as duas chaves vizinhas: vale mais a mais perto no tempo; onde uma não via o ponto, só a outra; onde discordam na distância, fica a que está na frente"""
    ia, sa, pa, za = leva(ka, Ca, C)
    if kb is None: return ia, sa
    ib, sb, pb, zb = leva(kb, Cb, C); wa, wb = (1-u)*pa+1e-4, u*pb+1e-4; r = za/np.maximum(zb, 1e-3); wa, wb = wa*np.where(r > 1.06, .03, 1.), wb*np.where(r < 1/1.06, .03, 1.); w = cv2.GaussianBlur(wa/(wa+wb), (0, 0), .8)[..., None]; return ia*w+ib*(1-w), sa*w+sb*(1-w)
def sombra(cor, sol, V, tinta=(.96, .98, 1.10)):
    """V (h, w) 0..1 = quanto do sol chega depois das pessoas"""
    V = cv2.resize(V.astype(np.float32), (cor.shape[1], cor.shape[0]), interpolation=cv2.INTER_CUBIC).clip(0, 1)[..., None]; s = cor-sol*(1-V); return np.maximum(s, 0)*(1+(np.array(tinta, np.float32)-1)*(1-V))
