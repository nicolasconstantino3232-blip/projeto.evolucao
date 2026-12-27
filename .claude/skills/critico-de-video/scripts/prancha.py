"""Prancha da crítica: cada erro grave com o quadro, o círculo em cima e o conserto. python prancha.py <video> <erros.json> <saida sem extensão> [título]
erros.json = {"veredito": "REPROVADO", "nota": 4, "erros": [{"n": 1, "tempo": "17 a 23 s", "titulo": "...", "erro": "...", "refazer": "...",
  "quadros": [{"q": 537, "caixa": [x, y, w, h], "circulos": [[cx, cy, rx, ry]]}]}]}   coordenadas em fração da tela (0 a 1); 4 erros por prancha"""
import cv2, sys, json, glob; from PIL import Image, ImageDraw, ImageFont
v, ej, sai = sys.argv[1:4]; J = json.load(open(ej)); TI = sys.argv[4] if len(sys.argv) > 4 else 'CRÍTICA'; AC = [p for k in ('Inter-ExtraBold.otf', 'Inter-Bold.ttf', 'DejaVuSans-Bold.ttf', 'LiberationSans-Bold.ttf', 'Arial Bold.ttf') for p in glob.glob('/usr/share/fonts/**/'+k, recursive=True)+glob.glob('/Library/Fonts/'+k)]; ME = [p for k in ('Inter-Medium.otf', 'Inter-Regular.ttf', 'DejaVuSans.ttf', 'LiberationSans-Regular.ttf', 'Arial.ttf') for p in glob.glob('/usr/share/fonts/**/'+k, recursive=True)+glob.glob('/Library/Fonts/'+k)]
fo = lambda t, b=True: ImageFont.truetype((AC if b else ME or AC)[0], t); W, CO, GX, PH = 1080, 516, 16, 430; VM, AM, FU, BR, CZ = (255, 64, 52), (255, 190, 60), (20, 20, 24), (240, 238, 232), (178, 176, 170); E = J['erros']; Q = {q['q'] for e in E for q in e['quadros']}; c = cv2.VideoCapture(v); I = {}; k = 0
while Q and k <= max(Q) and c.grab():
    if k in Q: I[k] = c.retrieve()[1]
    k += 1
def quebra(d, tx, f, larg):
    L, l = [], ''
    for p in tx.split(): (L.append(l), l := p) if d.textlength((l+' '+p).strip(), font=f) > larg else (l := (l+' '+p).strip())
    return L+[l]
for pg in range(0, len(E), 4):
    G = E[pg:pg+4]; d0 = ImageDraw.Draw(Image.new('RGB', (8, 8))); alt = [44+len(quebra(d0, f"{e['n']}. {e['titulo']}", fo(29), CO-6))*36+len(quebra(d0, e['erro'], fo(24, 0), CO-6))*30+len(quebra(d0, e['refazer'], fo(24, 0), CO-6))*30+34 for e in G]; TH = [max(alt[i:i+2]) for i in range(0, len(G), 2)]; H = 150+sum(PH+t+16 for t in TH)+10; T = Image.new('RGB', (W, H), FU); d = ImageDraw.Draw(T); d.text((24, 26), TI if pg == 0 else TI+' (continuação)', font=fo(38), fill=BR); d.text((24, 84), 'Vermelho: o erro.  Amarelo: como tem que ser.', font=fo(26, 0), fill=CZ)
    s = J.get('veredito', 'REPROVADO'); w_ = d.textlength(s, font=fo(32)); cv_ = VM if 'REPROV' in s.upper() else (90, 210, 120); d.rounded_rectangle((W-w_-64, 78, W-24, 136), 10, outline=cv_, width=5); d.text((W-w_-44, 87), s, font=fo(32), fill=cv_)
    for i, e in enumerate(G):
        X = GX+(i % 2)*(CO+GX); Y = 150+sum(PH+t+16 for t in TH[:i//2]); P = e['quadros'][:4]; cw = (CO-6*(len(P)-1))//max(1, len(P))
        for j, q in enumerate(P):
            im = I.get(q['q']); 
            if im is None: continue
            hh, ww = im.shape[:2]; x, y, w, h = q.get('caixa', [0, 0, 1, 1]); r = cw/PH; pw, ph = w*ww, h*hh; cx, cy = (x+w/2)*ww, (y+h/2)*hh; pw, ph = (ph*r, ph) if pw/ph < r else (pw, pw/r); esc = min(1, ww/pw, hh/ph); pw, ph = pw*esc, ph*esc; x0 = min(max(0, cx-pw/2), ww-pw); y0 = min(max(0, cy-ph/2), hh-ph); z = cw/pw; rc = cv2.resize(im[int(y0):int(y0+ph), int(x0):int(x0+pw)], (cw, PH), interpolation=cv2.INTER_CUBIC); ox = X+j*(cw+6); T.paste(Image.fromarray(rc[..., ::-1]), (ox, Y))
            for a, b, rx, ry in q.get('circulos', []): B = [ox+(a*ww-rx*ww-x0)*z, Y+(b*hh-ry*hh-y0)*z, ox+(a*ww+rx*ww-x0)*z, Y+(b*hh+ry*hh-y0)*z]; B = [max(ox+4, B[0]), max(Y+4, B[1]), min(ox+cw-4, B[2]), min(Y+PH-4, B[3])]; (B[2] > B[0]+8 and B[3] > B[1]+8) and [d.ellipse([B[0]-o, B[1]-o, B[2]+o, B[3]+o], outline=cr, width=g) for o, cr, g in ((2, (0, 0, 0), 9), (0, VM, 5))]
        y = Y+PH+12
        for tx, f, cr, sa in ((f"{e['n']}. {e['titulo']}", fo(29), BR, 36), (e['tempo'], fo(22, 0), CZ, 32), (e['erro'], fo(24, 0), (255, 120, 108), 30), (e['refazer'], fo(24, 0), AM, 30)):
            for l in quebra(d, tx, f, CO-6): d.text((X, y), l, font=f, fill=cr); y += sa
            y += 4
    n = f'{sai}-{pg//4+1}.jpg'; T.save(n, quality=93); print(n, T.size)
