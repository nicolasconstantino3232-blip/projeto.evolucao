"""acabamento de cinema de uma pose: python3 acaba_prova.py pasta nome [bruto=0] [t] → pasta/nome.jpg"""
import sys, os, json, glob; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ+'/../../efeitos'); import numpy as np, cv2, quadro_cinema as qc
D, N = sys.argv[1], sys.argv[2]; t = float(sys.argv[3]) if len(sys.argv) > 3 else 2.; J = {}; [J.update(json.load(open(f))) for f in glob.glob(D+'/pontos_*.json')]; q = J[N]; im, Z = qc.le(f'{D}/{N}.exr'); c = qc.Cam(q['M'], q['mm'], q['W'], q['H']); hx = lambda r, g, b: '#%02x%02x%02x' % tuple(int(255*min(1, (v/max(r, g, b, 1e-4)))**(1/2.2)) for v in (r, g, b))
L = [(x, y, z, hx(r, g, b), min(f, 700.)/300) for x, y, z, r, g, b, f, n in q['luz'] if not n.startswith(('x_chave', 'x_frente', 'x_3', '3a', '3b', '3c', 'pratica'))]
im = qc.ar_iluminado(im, Z, c, L, .0042); p = c.p
if q.get('sol'): # rua: raios do sol, poeira dourada e confete
    P = c.p+np.array((.02, 1., .135))*900; (x,), (y,), (z,) = c.tela(P); im = qc.raios(im, Z, (x, y), '#ffb060', .30, 160.) if z > 0 else im; im = qc.particulas(im, Z, c, t, 'poeira', 420, ((p[0]-9, p[1]-9, max(0, p[2]-4)), (p[0]+9, p[1]+22, p[2]+7)), '#ffd8a0', .7, 4.); im = qc.particulas(im, Z, c, t, 'petala', 70, ((-7, 28, .1), (7, 66, 7)), '#ffb8c0', 1., 4., 4)
else: im = qc.particulas(im, Z, c, t, 'poeira', 300, ((-5, -4, 0), (5, 16, 6)), '#ffd8a0', .8, 3.); im = qc.particulas(im, Z, c, t, 'brasa', 90, ((-5, -2, 0), (5, 14, 6)), '#ff8a30', 1., 3., 4)
import quadro_2k as q2; o = q2.em_2k(qc.revela(im, grao=0, aberra=0), nucleos=2); cv2.imwrite(f'{D}/{N}.jpg', (o[..., ::-1]*255).astype('uint8'), [1, 93])
