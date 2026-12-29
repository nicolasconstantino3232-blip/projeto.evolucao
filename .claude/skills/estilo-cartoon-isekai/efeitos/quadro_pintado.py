"""ACABAMENTO DE PINTURA no quadro inteiro (Kuwahara de 8 setores): junta os pixels em pinceladas que respeitam as bordas, então luz realista vira guache e o grão do render some. Só imagem, sem Blender.
pinta(img float 0..1 BGR ou RGB, raio=3, forca=.8, protege=mascara opcional 0..1 onde o desenho fica intacto: olho, boca, letra)"""
import cv2, numpy as np
_K = {}
def _setores(r):
    if r not in _K:
        y, x = np.mgrid[-r:r+1, -r:r+1].astype(np.float32); g = np.exp(-(x*x+y*y)/(2*(r*.55)**2)); a = np.arctan2(y, x); L = []
        for i in range(8): d = (a-i*np.pi/4+np.pi) % (2*np.pi)-np.pi; w = g*np.clip(1.15-np.abs(d)/(np.pi/4), 0, 1); w[r, r] = g[r, r]; L.append((w/w.sum()).astype(np.float32))
        _K[r] = L
    return _K[r]
def pinta(im, raio=3, forca=.8, protege=None, q=7.):
    im = im.astype(np.float32); g = im@np.array((.2, .6, .2), np.float32); so = np.zeros_like(im); sw = np.zeros(g.shape, np.float32); I2 = g*g
    for k in _setores(raio):
        m = cv2.filter2D(im, -1, k, borderType=cv2.BORDER_REFLECT); v = cv2.filter2D(I2, -1, k, borderType=cv2.BORDER_REFLECT)-cv2.filter2D(g, -1, k, borderType=cv2.BORDER_REFLECT)**2; w = 1/(1e-3+np.sqrt(np.maximum(v, 0))/(g+.08))**q; w /= 1e12; so += m*w[..., None]; sw += w
    o = so/np.maximum(sw, 1e-30)[..., None]; f = forca if protege is None else forca*(1-protege)[..., None]; return im*(1-f)+o*f
if __name__ == '__main__':
    import sys, time; a = cv2.imread(sys.argv[1]).astype(np.float32)/255; t = time.time(); o = pinta(a, int(sys.argv[3]) if len(sys.argv) > 3 else 3, .85); print('s', round(time.time()-t, 2)); cv2.imwrite(sys.argv[2], (np.hstack([a, o])*255).clip(0, 255).astype('uint8'))
