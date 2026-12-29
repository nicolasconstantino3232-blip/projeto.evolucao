"""Empacota texturas fotografadas (CC0: Poly Haven e ambientCG) para blender/materia.py: <nome>_c.jpg = cor com média conhecida, <nome>_r.png = relevo (normal x, normal y, rugosidade, altura).
python -I empacota.py <pasta com os arquivos baixados> <pasta de saída>. Baixar de https://dl.polyhaven.org/file/ph-assets/Textures/jpg/2k/<id>/<id>_{diff,nor_gl,rough,disp}_2k.jpg e https://ambientcg.com/get?file=<Id>_1K-JPG.zip"""
import sys, cv2, numpy as np, json, os, zipfile, glob
E, S = sys.argv[1:3]; M = {}
def poe(nome, cor, nor, rug, alt, T=1024):
    r = lambda i: None if i is None else cv2.resize(i, (T, T), interpolation=cv2.INTER_AREA); cor, nor, rug, alt = map(r, (cor, nor, rug, alt)); g = lambda i: i if i.ndim == 2 else i[..., 1]
    if alt is None: alt = cv2.cvtColor(cor, cv2.COLOR_BGR2GRAY)
    a = g(alt).astype(np.float32); a = (a-np.percentile(a, .5))/max(1, np.percentile(a, 99.5)-np.percentile(a, .5)); cv2.imwrite(f'{S}/{nome}_r.png', np.dstack([g(rug), nor[..., 1], nor[..., 2], (a.clip(0, 1)*255).astype(np.uint8)]))   # BGRA = rugosidade, ny, nx, altura
    cv2.imwrite(f'{S}/{nome}_c.jpg', cor, [1, 90]); l = (cor[..., ::-1].astype(np.float32)/255)**2.2; M[nome] = dict(cor=[round(float(v), 4) for v in l.mean((0, 1))], rug=round(float(g(rug).mean()/255), 3)); print(nome, M[nome])
for a, b in dict(rocha='rock_face_03', musgo='mossy_rock', brim='denim_fabric_04', couro='fabric_leather_02', ferrugem='rusty_metal_04', tabua='dark_wooden_planks', malha='cotton_jersey').items():
    f = lambda k: cv2.imread(f'{E}/{b}_{k}.jpg'); poe(a, f('diff'), f('nor_gl'), f('rough'), f('disp'))
for a, b in dict(metal='Metal048A', escovado='Metal032', granulado='Leather026', borracha='Rubber004', trama='Fabric030').items():
    z = zipfile.ZipFile(f'{E}/{b}.zip'); f = lambda k: next((cv2.imdecode(np.frombuffer(z.read(n), np.uint8), 1) for n in z.namelist() if n.endswith(k+'.jpg')), None); poe(a, f('_Color'), f('_NormalGL'), f('_Roughness'), f('_Displacement'))
json.dump(M, open(f'{S}/media.json', 'w'), indent=0)
