"""CENÁRIO EM 2K SEM REDESENHAR TUDO: poucos quadros-chave do cenário (cor, luz do sol separada e distância) e, para cada quadro do filme, a câmera anda DENTRO deles com paralaxe de verdade.
Sombra de quem se mexe: passe pequeno que diz quanto do sol cada ponto ainda recebe; a cor final tira só a luz do sol, então sombra em cima de sombra não escurece duas vezes."""
import os, numpy as np, cv2, OpenEXR
def le(aq):
    """camadas do EXR do Blender → dict com cor, sol (o que o sol pôs), z"""
    n = {}
    with OpenEXR.File(aq) as f:
        q = f.parts[0].channels
        if 'sol' in q: return dict(cor=q['cor'].pixels.astype(np.float32), sol=q['sol'].pixels.astype(np.float32), z=q['Z'].pixels.astype(np.float32))   # já compactado
        for p in f.parts:
            for k, v in p.channels.items(): x = v.pixels; n[k] = (x if x.ndim == 3 else x[..., None]).astype(np.float32)
    def rgb(q):
        L = [k for k in n if q in k]; m = next((k for k in L if n[k].shape[-1] >= 3), None); return n[m][..., :3] if m else np.concatenate([n[next(k for k in L if k.endswith('.'+c))] for c in 'RGB'], -1)
    z = next(v for k, v in n.items() if 'Depth' in k or k.endswith('.Z') or k == 'Z')[..., 0]; cor = rgb('Combined'); return dict(cor=cor, sol=np.minimum(rgb('Diffuse Direct') if any('Diffuse Direct' in k for k in n) else rgb('DiffDir'), 50)*rgb('Diffuse Color' if any('Diffuse Color' in k for k in n) else 'DiffCol'), z=np.minimum(z, 400.))
def compacta(aq):
    """troca o EXR do Blender (21 MB) por um só com o que a montagem usa, em meia precisão. devolve o tamanho novo; não mexe no que já foi compactado"""
    with OpenEXR.File(aq) as f:
        if 'sol' in f.parts[0].channels: return 0
    k = le(aq); t = aq+'.tmp'; h = lambda x: np.ascontiguousarray(x.astype(np.float16)); OpenEXR.File({'compression': OpenEXR.DWAB_COMPRESSION, 'type': OpenEXR.scanlineimage}, {'cor': h(k['cor']), 'sol': h(k['sol']), 'Z': h(k['z'])}).write(t); os.replace(t, aq); return os.path.getsize(aq)
class Camera:
    """mesma conta da câmera do Blender: M = matriz 4x4 no mundo, lente em mm, altura do sensor 24"""
    def __init__(s, M, lente, W, H): s.M = np.array(M, np.float64); s.f = lente/24*H; s.W, s.H = W, H
def leva(chave, C0, C1, voltas=5):
    """traz a imagem-chave (câmera C0) para a câmera C1. para cada ponto do quadro novo, procura de onde ele veio, corrigindo pela distância achada. devolve imagem, sol, peso (0 onde a chave não via aquilo)"""
    H, W = C1.H, C1.W; X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); T = np.linalg.inv(C1.M)@C0.M; R, t = T[:3, :3].astype(np.float32), T[:3, 3].astype(np.float32); t_ = t; z = chave['z']; ox, oy = (C0.W-1)/2, (C0.H-1)/2; px, py = (W-1)/2, (H-1)/2
    # caminho direto: ponto (x, y, z) da chave → ponto do quadro novo
    x0, y0 = np.meshgrid(np.arange(C0.W, dtype=np.float32), np.arange(C0.H, dtype=np.float32)); P = np.stack([(x0-ox)/C0.f*z, -(y0-oy)/C0.f*z, -z], -1); Q = P@R.T+t; zi = np.maximum(-Q[..., 2], 1e-3); u = Q[..., 0]/zi*C1.f+px; v = -Q[..., 1]/zi*C1.f+py; du, dv = u-(x0*(C1.f/C0.f)+px-ox*(C1.f/C0.f)), v-(y0*(C1.f/C0.f)+py-oy*(C1.f/C0.f)); k = C0.f/C1.f; bx, by = (X-px)*k+ox, (Y-py)*k+oy; sx, sy = bx.copy(), by.copy()
    for _ in range(voltas): a = cv2.remap(du, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); b = cv2.remap(dv, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); sx, sy = bx-a*k, by-b*k
    a = cv2.remap(du, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); b = cv2.remap(dv, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); e = np.hypot(sx-(bx-a*k), sy-(by-b*k)); zn = cv2.remap(zi.astype(np.float32), sx, sy, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
    ruim = e > 1.5; lin = np.where(ruim.mean(1) > .01)[0]
    if len(lin): # chão colado na lente: o passo simples não chega lá. passo com inclinação (linha primeiro, depois coluna), só nas linhas que precisam
        l0, l1 = lin[0], lin[-1]+1; gx = np.clip(np.gradient(du, axis=1), -.8, 12); gy = np.clip(np.gradient(dv, axis=0), -.8, 12); q = lambda im, x, y: cv2.remap(im, x, y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); BX, BY = bx[l0:l1], by[l0:l1]; nx, ny = np.clip(BX, 0, C0.W-1).copy(), np.clip(BY, 0, C0.H-1).copy()
        for _ in range(14): ny = np.clip(ny-(ny-BY+k*q(dv, nx, ny))/(1+k*q(gy, nx, ny)), -4, C0.H+3).astype(np.float32); nx = np.clip(nx-(nx-BX+k*q(du, nx, ny))/(1+k*q(gx, nx, ny)), -4, C0.W+3).astype(np.float32)
        en = np.hypot(nx-(BX-q(du, nx, ny)*k), ny-(BY-q(dv, nx, ny)*k)); t = en < e[l0:l1]; sx[l0:l1] = np.where(t, nx, sx[l0:l1]); sy[l0:l1] = np.where(t, ny, sy[l0:l1]); e[l0:l1] = np.where(t, en, e[l0:l1]); zn[l0:l1] = q(zi.astype(np.float32), sx[l0:l1], sy[l0:l1])
    # coisa fina na frente de coisa longe (barra do portão, galho): tenta também a distância mais perto e a mais longe da vizinhança e fica com a que fecha a conta
    n_ = int(min(41, 2*np.percentile(np.abs(np.hypot(du, dv)-np.median(np.hypot(du, dv))), 98)+5)) | 1; ker = np.ones((n_, n_), np.uint8); zr = cv2.remap(zi.astype(np.float32), np.clip(bx, 0, C0.W-1), np.clip(by, 0, C0.H-1), cv2.INTER_NEAREST); Ri = R.T; bom = e < .7
    for zc in (cv2.erode(zr, ker), cv2.dilate(zr, ker)):
        for _ in range(2):
            A = np.stack([(X-px)/C1.f*zc-t_[0], -(Y-py)/C1.f*zc-t_[1], -zc-t_[2]], -1)@R; w0 = np.maximum(-A[..., 2], 1e-3); cx, cy = (A[..., 0]/w0*C0.f+ox).astype(np.float32), (-A[..., 1]/w0*C0.f+oy).astype(np.float32); zc = cv2.remap(zi.astype(np.float32), cx, cy, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
        ec = np.hypot(cx-(bx-k*cv2.remap(du, cx, cy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)), cy-(by-k*cv2.remap(dv, cx, cy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE))); ok = ec < .7; tr = (ok & (~bom | (zc < zn*.98))) | (~ok & ~bom & (ec < e)); sx, sy, zn, e = np.where(tr, cx, sx), np.where(tr, cy, sy), np.where(tr, zc, zn), np.where(tr, ec, e); bom = e < .7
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
_L = {}
def le_guarda(aq, max_=6):
    """le() com memória curta: quadros seguidos usam os mesmos vizinhos"""
    if aq not in _L:
        while len(_L) >= max_: _L.pop(next(iter(_L)))
        k = le(aq); k['sol'] = np.maximum(k['cor']-k['sol'], 0); _L[aq] = k   # aqui 'sol' já é a imagem SEM o sol
    return _L[aq]
def junta_vizinhos(d, f, C, viz=(-2, -1, 1, 2)):   # sem vizinho colado, usa os desenhados mais perto (até 8 quadros)
    """cenário do quadro f com o grão tirado pelos vizinhos: cada um vem para a câmera de f pela distância de cada ponto, é preso à faixa de cor que o quadro f mostra ali (galho que não casa não deixa fantasma) e entra na média. Sem isto a pincelada ferve.
    d = pasta com f0000.exr; C(i) = câmera do quadro i"""
    k0 = le_guarda(f'{d}/f{f:04d}.exr'); C0 = C(f); A = np.concatenate([k0['cor'], k0['sol']], -1).astype(np.float32); ker = np.ones((3, 3), np.uint8); lo, hi = [np.dstack([fn(A[..., i], ker) for i in range(6)]) for fn in (cv2.erode, cv2.dilate)]; S, P = A.copy(), np.ones(A.shape[:2], np.float32)
    if not any(os.path.exists(f'{d}/f{f+v:04d}.exr') for v in (-1, 1)): tem = lambda r: [v for v in r if os.path.exists(f'{d}/f{f+v:04d}.exr')][:1]; viz = tem(range(-2, -9, -1))+tem(range(2, 9))
    for v in viz:
        aq = f'{d}/f{f+v:04d}.exr'
        if not os.path.exists(aq): continue
        a, b, p, z = leva(le_guarda(aq), C(f+v), C0); r = z/np.maximum(k0['z'], 1e-3); w = p*((r > .95) & (r < 1.05)); S += np.clip(np.concatenate([a, b], -1), lo, hi)*w[..., None]; P += w
    S /= P[..., None]; return dict(cor=S[..., :3], sem=S[..., 3:], z=k0['z'], peso=P)
def meio(d, f, C, i=None, j=None):
    """quadro do cenário que não foi desenhado: os dois vizinhos (f-1 e f+1) andam até a câmera de f pela distância de cada ponto. onde só um viu, vale ele; onde os dois discordam na cor (chama, folha solta), fica o anterior inteiro, sem fantasma. A câmera de f vem de pontos.json"""
    i, j = f-1 if i is None else i, f+1 if j is None else j; u = (f-i)/(j-i); ka, kb = le_guarda(f'{d}/f{i:04d}.exr'), le_guarda(f'{d}/f{j:04d}.exr'); a, sa, pa, za = leva(ka, C(i), C(f)); b, sb, pb, zb = leva(kb, C(j), C(f)); r = za/np.maximum(zb, 1e-3); wa, wb = (pa+1e-4)*2*(1-u)*np.where(r > 1.05, .02, 1.), (pb+1e-4)*2*u*np.where(r < 1/1.05, .02, 1.)
    bl = lambda x: cv2.GaussianBlur(x.astype(np.float32), (0, 0), 1.6); e = np.abs(bl(a)-bl(b)).max(-1)/(bl(a).max(-1)+bl(b).max(-1)+.02); wb = wb*np.where((e > .22) & (pa > .5), .02, 1.); w = cv2.GaussianBlur((wa/(wa+wb)).astype(np.float32), (0, 0), .8)[..., None]
    return dict(cor=np.maximum(a*w+b*(1-w), 0), sem=np.maximum(sa*w+sb*(1-w), 0), z=np.where(w[..., 0] > .5, za, zb), peso=pa+pb)
