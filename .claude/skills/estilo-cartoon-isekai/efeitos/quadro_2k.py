"""SAÍDA EM 2K (1440x2560) SEM SERRILHADO. O quadro sai do 3D menor, a rede redesenha o traço em 4x, a redução para 2K alisa toda borda, e só então entram a pintura, a franja da lente e o grão, já no tamanho final (pintar pequeno e ampliar depois é o que cria degrau).
im2k = em_2k(revela(quadro, grao=0, aberra=0))   ·   precisa: pip install --no-deps openvino"""
import os, numpy as np, cv2
from quadro_pintado import pinta
AQ = os.path.dirname(os.path.abspath(__file__)); _R = {}
def _rede(nome, h, w, nucleos):
    k = (nome, h, w)
    if k not in _R: import openvino as ov; c = ov.Core(); m = c.read_model(f'{AQ}/modelos/{nome}.onnx'); m.reshape([1, 3, h, w]); amx = 'BF16' in c.get_property('CPU', 'OPTIMIZATION_CAPABILITIES'); _R[k] = c.compile_model(m, 'CPU', {'INFERENCE_PRECISION_HINT': 'bf16' if amx else 'f32', 'INFERENCE_NUM_THREADS': nucleos})
    return _R[k]
def amplia(im, W=1440, H=2560, geral=.55, nucleos=4):
    """im = RGB 0..1; mistura das duas redes, reduzida por área até W x H"""
    x = im.clip(0, 1).astype(np.float32).transpose(2, 0, 1)[None]; o = 0
    for nome, p in (('traco_geral', geral), ('traco_anime', 1-geral)):
        if p > 0: y = _rede(nome, *im.shape[:2], nucleos)(x)[0][0].transpose(1, 2, 0); o = o+p*cv2.resize(y, (W, H), interpolation=cv2.INTER_AREA if y.shape[1] >= W else cv2.INTER_CUBIC)
    return o.clip(0, 1).astype(np.float32)
def em_2k(im, W=1440, H=2560, raio=5, forca=.62, aberra=.0007, grao=.007, sem=0, nucleos=4):
    o = pinta(amplia(im, W, H, nucleos=nucleos), raio, forca)
    y = o@np.array((.3, .59, .11), np.float32); b = np.clip(np.hypot(cv2.Sobel(y, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(y, cv2.CV_32F, 0, 1, ksize=3))*3.2-.10, 0, 1)[..., None]; o = o*(1-b)+cv2.GaussianBlur(o, (0, 0), .85)*b   # amacia 1 pixel só onde há borda dura
    if aberra: M = lambda k: np.float32([[k, 0, W/2*(1-k)], [0, k, H/2*(1-k)]]); o[..., 0], o[..., 2] = cv2.warpAffine(o[..., 0], M(1+aberra), (W, H), borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(o[..., 2], M(1-aberra), (W, H), borderMode=cv2.BORDER_REPLICATE)
    g = np.random.default_rng(sem).normal(0, 1, (H//2+1, W//2+1)).astype(np.float32); return np.clip(o+cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]*grao, 0, 1)
def dureza(im):
    """mede serrilhado: nas bordas fortes, que parte da mudança acontece de um pixel para o outro (perto de 1 = degrau seco, 0,5 ou menos = borda lisa)"""
    y = (im@np.array((.3, .59, .11), np.float32)).astype(np.float32); p = np.maximum(np.abs(np.diff(y, axis=1, append=y[:, -1:])), np.abs(np.diff(y, axis=0, append=y[-1:]))); k = np.ones((5, 5), np.uint8); f = cv2.dilate(y, k)-cv2.erode(y, k); m = f > .22; j = cv2.dilate(p, np.ones((3, 3), np.uint8)); return float((j[m]/f[m]).mean())
