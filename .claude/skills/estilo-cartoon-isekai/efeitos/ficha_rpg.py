"""FICHA DE MONSTRO DE RPG: acabamento de noite + placa de chefe (nome, nível, barra de vida, poder).
ficha(imagem PIL, 'Classe', vida=1., abre=1.) serve para imagem e para vídeo.  python ficha_rpg.py <pasta com Classe/00076.jpg> <saida> — folhas de 6"""
import sys, os, re, glob, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); D = {}
for a in ('terrores', 'classicos'):
    for m in re.finditer(r"class (\w+)\(Monstro\).*?nome, nivel, poder = '([^']+)', (\d+), '([^']+)'; cor_luz = '(#\w+)'", open(f'{AQ}/../blender/{a}.py').read(), re.S): D[m[1]] = (m[2], int(m[3]), m[4], m[5])
def fonte(t, g='Black'): return ImageFont.truetype(next(f for f in (f'/usr/share/fonts/opentype/inter/InterDisplay-{g}.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(f)), int(t))
def acaba(im, cor, f=0):
    """brilho em volta do que acende, contraste, canto escuro, vaga-lume da cor do bicho"""
    x = np.asarray(im.convert('RGB'), np.float32)/255; H, W = x.shape[:2]; c = np.array([int(cor[i:i+2], 16)/255 for i in (1, 3, 5)], np.float32); g = np.random.default_rng(3); p = np.zeros_like(x)
    for i in range(26): X = (g.random()+.02*np.sin(f*.05+i))*W; Y = ((g.random()-f*.0012*(1+g.random())) % 1)*H*.8+H*.1; r = g.uniform(1.2, 3.2)*W/720; cv2.circle(p, (int(X), int(Y)), max(1, int(r)), (c*(.5+.5*np.sin(f*.13+i*2))).tolist(), -1, cv2.LINE_AA)
    x = x+p+cv2.GaussianBlur(p, (0, 0), W/80)*3; b = np.clip(x-.60, 0, 1); x = x+cv2.GaussianBlur(b, (0, 0), W/70)*.8+cv2.GaussianBlur(b, (0, 0), W/18)*.55; yy, xx = np.mgrid[:H, :W]; v = 1-.62*np.clip(np.hypot((xx/W-.5)*1.25, (yy/H-.45)*1.1)-.28, 0, 1)*1.5; x = np.clip(x*v[..., None], 0, 4); x = np.where(x > .8, .8+.2*(1-np.exp(-(x-.8)/.2)), x)**1.02*1.12; return Image.fromarray((x.clip(0, 1)*255).astype('uint8'))
def ficha(im, q, vida=1., abre=1., f=0):
    nome, nv, poder, cor = D[q]; im = acaba(im, cor, f); W, H = im.size
    if abre <= .01: return im
    ca = Image.new('RGBA', (W*2, H*2)); d = ImageDraw.Draw(ca); u = W*2/720; c = tuple(int(cor[i:i+2], 16) for i in (1, 3, 5)); A = lambda v: int(255*v*abre); y0 = H*2-250*u+60*u*(1-abre); x0, x1 = 40*u, 680*u; P = [(x0+22*u, y0), (x1-22*u, y0), (x1, y0+22*u), (x1, y0+158*u), (x1-22*u, y0+180*u), (x0+22*u, y0+180*u), (x0, y0+158*u), (x0, y0+22*u)]
    d.polygon(P, fill=(10, 8, 16, A(.82))); d.line(P+P[:2], fill=c+(A(1),), width=int(3.5*u), joint='curve'); [d.polygon([(x, y0+90*u-26*u), (x+s*18*u, y0+90*u), (x, y0+90*u+26*u)], fill=c+(A(1),)) for x, s in ((x0, -1), (x1, 1))]
    t = 48*u; fo = fonte(t)
    while d.textlength(nome, font=fo) > 452*u: t -= u; fo = fonte(t)
    d.text((x0+30*u, y0+44*u), nome, font=fo, fill=(255, 255, 255, A(1)), anchor='lm'); d.text((x1-28*u, y0+44*u), f'NV {nv}', font=fonte(42*u), fill=((255, 84, 64) if nv > 30 else (255, 214, 90))+(A(1),), anchor='rm')
    bx0, bx1, by = x0+30*u, x1-28*u, y0+82*u; d.rounded_rectangle((bx0, by, bx1, by+24*u), 6*u, fill=(44, 10, 14, A(1)), outline=(0, 0, 0, A(1)), width=int(2*u)); l = bx0+(bx1-bx0)*vida
    if vida > .02: d.rounded_rectangle((bx0+3*u, by+3*u, l-3*u, by+21*u), 4*u, fill=(208, 36, 40, A(1))); d.rectangle((bx0+8*u, by+5*u, l-8*u, by+10*u), fill=(255, 120, 104, A(.85)))
    [d.line((bx0+(bx1-bx0)*k/10, by+2*u, bx0+(bx1-bx0)*k/10, by+22*u), fill=(20, 4, 8, A(.7)), width=int(2*u)) for k in range(1, 10)]
    d.text((bx0, y0+142*u), 'PODER', font=fonte(20*u), fill=c+(A(1),), anchor='lm'); d.text((bx0+88*u, y0+142*u), poder, font=fonte(29*u, 'Bold'), fill=(236, 230, 214, A(1)), anchor='lm'); return Image.alpha_composite(im.convert('RGBA'), ca.resize((W, H), Image.LANCZOS)).convert('RGB')
if __name__ == '__main__':
    P, S = sys.argv[1:3]; L = sorted((q for q in D if glob.glob(f'{P}/{q}/*.jpg')), key=lambda q: D[q][1]); I = [ficha(Image.open(sorted(glob.glob(f'{P}/{q}/*.jpg'))[-1]), q, f=20) for q in L]; os.makedirs(S, exist_ok=True)
    for q, i in zip(L, I): i.save(f'{S}/{D[q][1]:02d}-{q}.jpg', quality=93)
    for k in range(0, len(I), 6):
        B = I[k:k+6]; w, h = B[0].size; m = 14; F = Image.new('RGB', (w*3+m*4, (h+m)*((len(B)+2)//3)+m), (8, 8, 12)); [F.paste(b, (m+(j % 3)*(w+m), m+(j//3)*(h+m))) for j, b in enumerate(B)]; F.save(f'{S}/bestiario-{k//6+1}.jpg', quality=92)
    print(len(L), 'fichas')
