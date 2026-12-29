"""QUADRO DO MEIO: cria o desenho que falta entre dois quadros prontos (rede RIFE 4.25 lite, licença MIT, ver modelos/LEIA-ME.md). Serve para cena calma renderizada de 2 em 2: o vídeo continua com 30 desenhos diferentes por segundo.
Não usar em golpe, corrida ou corte: perna cruzando na frente da outra borra. m = meio(a, b, t=.5), RGB 0..1 float32"""
import os, numpy as np; AQ = os.path.dirname(os.path.abspath(__file__)); _R = {}
def meio(a, b, t=.5, nucleos=2):
    h, w = a.shape[:2]; H, W = -(-h//64)*64, -(-w//64)*64
    if (H, W) not in _R: import openvino as ov; c = ov.Core(); m = c.read_model(AQ+'/modelos/quadro_do_meio.onnx'); m.reshape({'img0': [1, 3, H, W], 'img1': [1, 3, H, W], 'timestep': [1, 1, 1, 1]}); _R[H, W] = c.compile_model(m, 'CPU', {'INFERENCE_PRECISION_HINT': 'f32', 'INFERENCE_NUM_THREADS': nucleos})
    q = lambda i: np.pad(i, ((0, H-h), (0, W-w), (0, 0)), mode='edge').transpose(2, 0, 1)[None].astype(np.float32); return _R[H, W]({'img0': q(a), 'img1': q(b), 'timestep': np.float32([[[[t]]]])})[0][0].transpose(1, 2, 0)[:h, :w].clip(0, 1)
