"""Complemento CC0 do ambientCG: python baixar_ambientcg.py <pasta> [quantas por grupo=6]"""
import re, sys, os, json, csv, io, zipfile, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
D = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 6
GRUPOS = {'metal_chapa': 'MetalPlates', 'predio_fachada': 'Facade', 'folhas_soltas': 'LeafSet', 'grama': 'Grass', 'telhado': 'RoofingTiles', 'casca': 'Bark', 'metal_pintado': 'PaintedMetal', 'grade_metal': 'MetalWalkway', 'couro': 'Leather', 'pneu_borracha': 'Rubber', 'marmore': 'Marble', 'gelo': 'Ice', 'lava': 'Lava', 'papelao': 'Cardboard', 'marca_estrada': 'RoadLines', 'cerca': 'Fence', 'porta': 'Door', 'teto_cartela': 'Tiles', 'terra': 'Ground', 'rocha': 'Rock', 'madeira_piso': 'WoodFloor', 'neve': 'Snow', 'asfalto': 'Asphalt', 'calcada': 'PavingStones'}
NOMES = {'Color': 'cor', 'NormalGL': 'normal', 'Roughness': 'rugosidade', 'Displacement': 'altura', 'Opacity': 'recorte', 'Metalness': 'metal', 'Emission': 'brilho'}
def pega(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'baixador-texturas/1.0'}), timeout=90).read()
def baixa(x):
    g, i = x; p = f'{D}/{g}/{i}'
    try: z = zipfile.ZipFile(io.BytesIO(pega(f'https://ambientcg.com/get?file={i}_1K-JPG.zip')))
    except Exception as e: return f'falhou {i}: {e}'
    os.makedirs(p, exist_ok=True)
    for n in z.namelist():
        k = os.path.splitext(n)[0].split('_')[-1]
        if k in NOMES: open(f'{p}/{NOMES[k]}{os.path.splitext(n)[1].lower()}', 'wb').write(z.read(n))
    return [g, i, i, 'ambientCG', 'CC0', f'https://ambientcg.com/a/{i}']
L = []
for g, q in GRUPOS.items():
    A = json.loads(pega('https://ambientcg.com/api/v2/full_json?sort=popular&limit=60&q='+urllib.parse.quote(re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', q))))['foundAssets']; L += [(g, a['assetId']) for a in [a for a in A if a['assetId'].rstrip('0123456789ABCDEF').startswith(q) or a['assetId'].startswith(q)][:N]]
with ThreadPoolExecutor(6) as ex: R = list(ex.map(baixa, L))
B = [r for r in R if isinstance(r, list)]; [print(r) for r in R if isinstance(r, str)]; os.makedirs(D, exist_ok=True); csv.writer(open(f'{D}/creditos.csv', 'w', newline='')).writerows([['grupo', 'id', 'nome', 'autor', 'licenca', 'pagina']]+B)
from PIL import Image
for g in GRUPOS:
    F = [f'{D}/{r[0]}/{r[1]}/cor.jpg' for r in B if r[0] == g and os.path.exists(f'{D}/{r[0]}/{r[1]}/cor.jpg')]
    if F: S = Image.new('RGB', (256*len(F), 256)); [S.paste(Image.open(f).convert('RGB').resize((256, 256)), (256*k, 0)) for k, f in enumerate(F)]; S.save(f'{D}/{g}/folha.jpg')
    print(g, len(F))
