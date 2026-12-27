"""PRANCHA DO FIGURINO. python prancha_figurino.py <pasta com <funcao>.jpg de teste_ficha (vistas BD)> <prefixo do Conferente (cf_)> <saida.jpg>"""
import sys, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
D, CF, SA = sys.argv[1:4]; F = lambda t, k='Black': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{k}.otf', t); W, H = 2400, 2060; im = Image.new('RGB', (W, H), '#17131d'); d = ImageDraw.Draw(im); FU = np.array([143, 167, 160.])
def recorta(i): # tira o fundo liso da ficha, só o que toca a beira da imagem
    a = np.asarray(i.convert('RGB'), float); m = (np.abs(a-FU).max(-1) < 22).astype('uint8')*255; q = Image.fromarray(m).copy(); w, h = q.size
    for p in ((0, 0), (w-1, 0), (0, h-1), (w-1, h-1), (w//2, 0), (w//2, h-1)):
        if q.getpixel(p) == 255: ImageDraw.floodfill(q, p, 128)
    fu = np.asarray(Image.fromarray(((np.abs(a-FU).max(-1) < 9)*255).astype('uint8')).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(7))) > 0; al = Image.fromarray((((np.asarray(q) != 128) & ~fu)*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.7)); r = i.convert('RGBA'); r.putalpha(al); return r.crop(al.getbbox())
def poe(i, cx, pe, alt, esc=None):
    k = alt/i.height if not esc else esc; j = i.resize((int(i.width*k), int(i.height*k)), Image.LANCZOS); s = Image.new('RGBA', im.size); ImageDraw.Draw(s).ellipse((cx-j.width*.42, pe-16, cx+j.width*.42, pe+18), fill=(0, 0, 0, 150)); im.paste(Image.new('RGB', im.size, '#08060b'), (0, 0), s.filter(ImageFilter.GaussianBlur(9)).getchannel('A')); im.paste(j, (int(cx-j.width/2), int(pe-j.height)), j)
def vista(n, v): i = Image.open(f'{D}/{n}.jpg'); return recorta(i.crop((480*v, 0, 480*v+480, 1000)))
d.text((90, 62), 'DOCA 9', font=F(108), fill='#f3ead8'); d.text((560, 112), 'Figurino: cada roupa é feita do que a cidade tem', font=F(46, 'Medium'), fill='#ffab4a')
def bloco(x, y, w, h, nome, papel, itens, cor):
    d.rounded_rectangle((x, y, x+w, y+h), 26, fill=cor); d.text((x+36, y+h-150), nome, font=F(50), fill='#f3ead8'); d.text((x+36+d.textlength(nome, font=F(50))+18, y+h-136), papel, font=F(32, 'Medium'), fill='#ffab4a')
    for i, t in enumerate(itens): d.text((x+36, y+h-86+i*36), t, font=F(27, 'Medium'), fill='#cfc6d4')
A = ((90, 'teo_doca', 'Téo', 'remendador', ['Couro de solda e ombreira de pneu', 'O cachecol vermelho continua'], '#3a2a2a'), (662, 'lia_doca', 'Lia', 'guindasteira', ['Arnês, fone e bateria nas costas', 'O raio sai pelas bobinas de cobre'], '#1f3638'), (1234, 'magna_doca', 'Magna', 'chefe das docas', ['Rodas nos ombros e casaco de lona', 'Corrente e fivela de ímã'], '#2e2742'))
for x, n, no, pa, it, c in A: bloco(x, 240, 548, 920, no, pa, it, c); poe(vista(n, 0), x+165, 980, 690); poe(vista(n, 1), x+400, 980, 690)
bloco(1806, 240, 504, 920, 'Conferente', 'fiscal', ['Lona de carga, lacres e etiquetas', 'Cantos de contêiner nos ombros'], '#2a2833'); C = [recorta(Image.open(CF+'%d.png' % i)) for i in (0, 2)]; poe(C[0], 1806+252, 980, 700)
for i, (n, no, pa, it) in enumerate((('morador0', 'Estivador', '', ['Capacete com farol e colete']), ('morador1', 'Catadora', '', ['Chapéu de antena e poncho de lona']), ('morador2', 'Soldadora', '', ['Máscara de solda e avental']), ('morador3', 'Feirante', '', ['Lenço, avental e bolsa de couro']))): x = 90+i*563; bloco(x, 1200, 531, 790, no, pa, it, '#262b2c'); poe(vista(n, 0), x+160, 1814, 580); poe(vista(n, 1), x+385, 1814, 580)
im.save(SA, quality=93)
