"""Transforma textura de foto em textura PINTADA do nosso estilo, sem perder a emenda.
python pintar.py <pasta com texturas> <saída> [tamanho=512]
Passos: tira o grão, junta cores em manchas, sobe a cor, traço escuro nas frestas (pela altura) e filete claro na quina."""
import sys, os, glob, cv2, numpy as np
from concurrent.futures import ProcessPoolExecutor
E, S = sys.argv[1], sys.argv[2]; T = int(sys.argv[3]) if len(sys.argv) > 3 else 512; cv2.setNumThreads(1)
LEVE = ('madeira', 'rua', 'asfalto', 'mato', 'grama', 'chao', 'terra', 'neve', 'areia', 'casa_parede', 'tecido', 'couro', 'borracha', 'papelao', 'marmore', 'marca', 'cerca')   # superfície quase plana: relevo discreto
def pinta(f):
    p = os.path.dirname(f); g, n = p.split('/')[-2:]
    if glob.glob(f'{S}/{g}/{n}.*'): return   # já feita
    m = 48; i = cv2.resize(cv2.imread(f), (T, T), interpolation=cv2.INTER_AREA); w = lambda a: cv2.copyMakeBorder(a, m, m, m, m, cv2.BORDER_WRAP); c = w(i)
    c = cv2.pyrMeanShiftFiltering(cv2.medianBlur(c, 5), 9, 20); c = cv2.medianBlur(c, 5)
    h = [x for x in glob.glob(p+'/altura.*')]; a = cv2.resize(cv2.imread(h[0], 0), (T, T), interpolation=cv2.INTER_AREA) if h else cv2.cvtColor(i, cv2.COLOR_BGR2GRAY); a = cv2.bilateralFilter(w(a), 7, 28, 5).astype(np.float32); lo, hi = np.percentile(a, (2, 98)); a = (a-lo)/max(hi-lo, 12)
    d = cv2.GaussianBlur(a, (0, 0), 9)-cv2.GaussianBlur(a, (0, 0), 1.3); fresta = np.clip((d-.10)/.10, 0, 1)[..., None]; dx = cv2.GaussianBlur(a, (0, 0), 1.6); luz = np.clip((dx-np.roll(dx, (3, 3), (0, 1)))*3.2, -.22, .22)[..., None]
    x = c.astype(np.float32); med = x.mean((0, 1)); x = med+(x-med)*1.06; z = cv2.cvtColor(np.clip(x, 0, 255).astype('uint8'), cv2.COLOR_BGR2HSV).astype(np.float32); z[..., 1] = np.clip(z[..., 1]*1.22+4*(z[..., 1] > 12), 0, 255); x = cv2.cvtColor(z.astype('uint8'), cv2.COLOR_HSV2BGR).astype(np.float32)
    leve = any(k in g for k in LEVE); luz = luz*(.28 if leve else 1); fresta = fresta*(.45 if leve else 1); x = x*(1+luz); x = x*(1-fresta*.62)+np.array([46, 26, 34.])*fresta*.55; x = np.clip(x, 0, 255).astype('uint8')[m:-m, m:-m]; os.makedirs(f'{S}/{g}', exist_ok=True); r = glob.glob(p+'/recorte.*')
    if r and g != 'metal_pintado': cv2.imwrite(f'{S}/{g}/{n}.png', np.dstack([x, cv2.resize(cv2.imread(r[0], 0), (T, T))]))
    else: cv2.imwrite(f'{S}/{g}/{n}.jpg', x, [1, 86])
if __name__ == '__main__':
    F = sorted(glob.glob(E+'/**/cor.*', recursive=True))
    with ProcessPoolExecutor(3) as ex: list(ex.map(pinta, F))
    print(len(F), 'pintadas')
