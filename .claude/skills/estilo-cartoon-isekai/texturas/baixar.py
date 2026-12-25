"""Baixa texturas CC0 (uso livre, inclusive comercial) do Poly Haven, separadas por uso.
python baixar.py <pasta> [quantas por grupo=8] [resolução=1k]
Gera <pasta>/<grupo>/<nome>/{cor,normal,rugosidade,altura}.jpg, creditos.csv e folha.jpg por grupo."""
import sys, os, json, csv, urllib.request
from concurrent.futures import ThreadPoolExecutor
D = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 8; RES = sys.argv[3] if len(sys.argv) > 3 else '1k'
GRUPOS = { # grupo: palavras procuradas em nome, categoria e etiqueta
 'mato_grama': ['grass', 'moss', 'leaves', 'undergrowth'], 'chao_floresta': ['forest', 'soil', 'mud', 'dirt'], 'casca_arvore': ['bark'], 'pedra_rocha': ['rock', 'cliff', 'boulder'], 'areia_neve': ['sand', 'snow'],
 'casa_tijolo': ['brick'], 'casa_parede': ['plaster', 'stucco', 'wallpaper'], 'casa_telhado': ['roof', 'shingle'], 'casa_piso': ['floor', 'tiles', 'parquet'], 'madeira': ['planks', 'wood'], 'pedra_castelo': ['cobblestone', 'castle', 'medieval', 'stone wall'],
 'carro_metal': ['metal', 'rust', 'painted metal', 'corrugated'], 'carro_borracha_couro': ['rubber', 'leather'], 'rua': ['asphalt', 'road', 'concrete', 'pavement'], 'tecido': ['fabric', 'cloth', 'denim', 'carpet']}
MAPAS = {'Diffuse': 'cor', 'nor_gl': 'normal', 'Rough': 'rugosidade', 'Displacement': 'altura'}
def pega(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'baixador-texturas/1.0'}), timeout=60).read()
def baixa(x):
    g, i, a = x; p = f'{D}/{g}/{i}'; os.makedirs(p, exist_ok=True); fs = json.loads(pega(f'https://api.polyhaven.com/files/{i}'))
    for m, n in MAPAS.items():
        try: u = fs[m][RES]['jpg']['url']
        except KeyError: continue
        if not os.path.exists(f'{p}/{n}.jpg'): open(f'{p}/{n}.jpg', 'wb').write(pega(u))
    return [g, i, a['name'], ' + '.join(a.get('authors', {})), 'CC0', f'https://polyhaven.com/a/{i}']
if __name__ == '__main__':
    A = json.loads(pega('https://api.polyhaven.com/assets?t=textures')); usado = set(); L = []
    for g, P in GRUPOS.items():
        def nota(i): a = A[i]; nome = (i+' '+a['name']).lower().replace('_', ' '); et = ' '.join(a.get('categories', [])+a.get('tags', [])).lower(); return sum(3*(p in nome)+(p in et) for p in P)
        C = sorted((i for i in A if i not in usado and nota(i) >= 1), key=lambda i: (-nota(i), -A[i].get('download_count', 0)))[:N]; usado |= set(C); L += [(g, i, A[i]) for i in C]
    with ThreadPoolExecutor(6) as ex: R = list(ex.map(baixa, L))
    csv.writer(open(f'{D}/creditos.csv', 'w', newline='')).writerows([['grupo', 'id', 'nome', 'autor', 'licenca', 'pagina']]+R)
    from PIL import Image
    for g in GRUPOS:
        F = [f'{D}/{r[0]}/{r[1]}/cor.jpg' for r in R if r[0] == g and os.path.exists(f'{D}/{r[0]}/{r[1]}/cor.jpg')]; S = Image.new('RGB', (256*max(1, len(F)), 256)); [S.paste(Image.open(f).convert('RGB').resize((256, 256)), (256*k, 0)) for k, f in enumerate(F)]; S.save(f'{D}/{g}/folha.jpg')
    print(len(R), 'texturas')
