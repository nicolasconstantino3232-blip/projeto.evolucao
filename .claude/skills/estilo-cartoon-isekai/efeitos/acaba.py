"""ACABAMENTO DOS CENÁRIOS. python acaba.py <pasta das camadas> <nome> <saída> [ini fim passo]
Câmera anda de verdade: cada ponto se desloca conforme a distância. Partículas têm lugar no espaço e somem atrás das coisas."""
import sys, os, json, cv2, numpy as np; from PIL import Image, ImageDraw, ImageFont
P, N, S = sys.argv[1:4]; D = f'{P}/{N}'; I = json.load(open(f'{D}/info.json')); W, H = I['larg'], I['larg']*16//9; F = I['foco']*H; Q = I['quadros']; os.makedirs(S, exist_ok=True)
hx = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (1, 3, 5)], np.float32)**2.2
# nome na placa, cor, partículas (tipo, quantas), câmera (lado, avanço), cor geral, contraste, brilho
EST = {'pantano': ('PÂNTANO DOS SUSSURROS', '#d8f07a', (('vaga', 60),), (.28, .5), (1.0, 1.03, .94), 1.05, .55), 'cidade': ('CIDADE NEON', '#ff6ad0', (('chuva', 420),), (-.26, .5), (1.03, .98, 1.06), 1.08, .85), 'abandonada': ('CIDADE ESQUECIDA', '#ffe08a', (('polen', 90), ('folha', 14)), (.24, .7), (1.04, 1.0, .93), 1.06, .55), 'deserto': ('DESERTO DOS OSSOS', '#ffc46a', (('areia', 120),), (-.34, .4), (1.03, .99, .94), 1.06, .32),
 'neve': ('VALE DA AURORA', '#8ff0ff', (('neve', 300),), (.28, .5), (.96, 1.0, 1.06), 1.05, .55), 'vulcao': ('GARGANTA DE FOGO', '#ff9a3c', (('brasa', 150),), (-.22, .5), (1.06, .97, .92), 1.06, .80), 'gruta': ('GRUTA DOS CRISTAIS', '#b8a0ff', (('mote', 120),), (.24, .5), (1.0, .99, 1.06), 1.06, .75), 'reino': ('REINO DAS NUVENS', '#ffd0e0', (('petala', 46),), (-.26, .6), (1.02, 1.0, .97), 1.05, .34)}
NOME, CORN, PART, (LADO, AV), GRADE, CON, BR = EST[N]
bg = cv2.imread(f'{D}/fundo.png')[..., ::-1].astype(np.float32)/255; Hb, Wb = bg.shape[:2]; bg = bg**2.2; z = np.load(f'{D}/dist.npy'); z = cv2.resize(np.where(z < .3, 60, z), (Wb, Hb), interpolation=cv2.INTER_NEAREST); z = np.clip(z, 1., 60); zp = cv2.erode(z, np.ones((5, 5))); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); U, VV = xx-W/2, yy-H/2
g = np.random.default_rng(5); n = sum(q for _, q in PART); R = g.random((n, 8)); tipo = sum(([t]*q for t, q in PART), [])
def cam(f): t = f/(Q-1); e = t*t*(3-2*t)*.6+t*.4; return LADO*(e-.5)*1.1, .03*np.sin(e*3), .30+AV*e
ub, vb = np.meshgrid(np.arange(Wb)-Wb/2, np.arange(Hb)-Hb/2); ordem = np.argsort(-zp.ravel()); ub, vb, zo = (t.ravel()[ordem].astype(np.float32) for t in (ub, vb, zp))
def distancia(c):
    """quem está perto cobre quem está longe; o buraco que abre atrás recebe a distância do fundo"""
    tx, ty, tz = c; d = zo-tz; x = np.round(F*(ub*zo/F-tx)/d+W/2).astype(int); y = np.round(F*(vb*zo/F+ty)/d+H/2).astype(int); r = np.zeros(H*W, np.float32); X = np.zeros(H*W, np.float32)
    ok = (x >= 0) & (x < W-1) & (y >= 0) & (y < H-1) & (d > .3); k = y[ok]*W+x[ok]; q = np.repeat(zo[ok], 4); r[np.stack([k, k+1, k+W, k+W+1], 1).ravel()] = q; r = r.reshape(H, W)
    for _ in range(40):
        b = r == 0
        if not b.any(): break
        r = np.where(b, cv2.dilate(r, np.ones((5, 5))), r)
    return cv2.medianBlur(r, 3)
def anda(img, c, q): tx, ty, tz = (float(t) for t in c); return cv2.remap(img, (U*(1-tz/q)+F*tx/q+Wb/2).astype(np.float32), (VV*(1-tz/q)-F*ty/q+Hb/2).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def tapa_buraco(im, b):
    """onde o fundo nunca foi visto, puxa a cor dos vizinhos de trás"""
    v = 1-cv2.dilate(b.astype(np.float32), np.ones((3, 3))); r = im; p = v
    for s_ in (3, 8, 20): w = cv2.GaussianBlur(v, (0, 0), s_); c = cv2.GaussianBlur(im*v[..., None], (0, 0), s_)/np.maximum(w, 1e-3)[..., None]; k = np.clip(w*12, 0, 1)*(1-p); r = np.where(p[..., None] > 0, r, 0) if s_ == 3 else r; r = r+c*k[..., None]; p = p+k
    return r
def treme(im, f, a, y0=0.): # ar quente
    k = a*np.clip((yy/H-y0)/.1, 0, 1)*np.clip((.80-yy/H)/.2, 0, 1); return cv2.remap(im.astype(np.float32), (xx+k*np.sin(yy*.055-f*.42)+k*.6*np.sin(yy*.13+f*.31)).astype(np.float32), (yy+k*.5*np.sin(xx*.05+f*.25)).astype(np.float32), 1, borderMode=cv2.BORDER_REPLICATE)
def particulas(f, c, zm, al, zg):
    luz = np.zeros((H, W, 3), np.float32); tin = np.zeros((H, W, 4), np.float32); fr = lambda x: x-np.floor(x)
    def tela(x, h, d): d = d-c[2]; return W/2+F*(x-c[0])/d, H*.5-F*(h-1.1-c[1])/d, d
    def ve(px, py, d): i, j = int(py), int(px); return 0 <= i < H and 0 <= j < W and d > .5 and d < zm[i, j] and not (al[i, j] > .4 and d > zg)
    for k, tp in enumerate(tipo):
        a, b, e, s, q, w, m, o = R[k]; d = 1.6+13*a**1.5; L = d*.42
        if tp == 'chuva':
            v = .42+.12*s; h = 6.*fr(b-f*v/6)-.6; x = (e-.5)*2*L; p, y, dd = tela(x, h, d); p2, y2, _ = tela(x+.012, h+.34, d)
            if ve(p, y, dd): cv2.line(luz, (int(p*8), int(y*8)), (int(p2*8), int(y2*8)), tuple(float(t) for t in hx('#bcc4ff')*(.05+.42/dd)), 1 if dd > 3 else 2, cv2.LINE_AA, 3)
            if k % 4 == 0: # respingo no asfalto
                t = fr(f/9+b); x, d2 = (o-.5)*3.2, 2.8+5*q; p, y, dd = tela(x, .01, d2); r = F*.10*t/dd
                if ve(p, y, dd-.1): cv2.ellipse(luz, (int(p), int(y)), (int(r)+1, int(r*.28)+1), 0, 0, 360, tuple(float(z_) for z_ in hx('#d8d0ff')*.45*(1-t)), 1, cv2.LINE_AA)
        elif tp == 'neve':
            h = 5.*fr(b-f*(.012+.012*s)/1.)-.5; x = L*2*(fr(e+f*.0012)-.5)+.12*np.sin(f*.05+o*6); p, y, dd = tela(x, h, d)
            if ve(p, y, dd): r = F*(.008+.012*q)/dd; cv2.circle(tin, (int(p*8), int(y*8)), int(r*8)+4, (.86, .94, 1., .85 if dd > 2.2 else .45), -1, cv2.LINE_AA, 3)
        elif tp in ('vaga', 'mote', 'polen', 'brasa'):
            sobe = {'vaga': .0, 'mote': .004, 'polen': .003, 'brasa': .034+.03*s}[tp]; h = (4.2*fr(b+f*sobe/4.2) if sobe else 2.6*b)+.10*np.sin(f*.06+o*6); x = L*2*(e-.5)+(.16 if tp != 'brasa' else .10)*np.sin(f*.045*(1+q)+m*6); p, y, dd = tela(x, h, d); pis = {'vaga': np.clip(np.sin(f*.11+o*6.28)*1.6, 0, 1), 'mote': .5+.5*np.sin(f*.2+o*6), 'polen': .6, 'brasa': .7+.3*np.sin(f*.9+o*9)}[tp]
            if ve(p, y, dd) and pis > .03: cr = {'vaga': '#e4ff70', 'mote': ('#7ae8ff', '#d49aff', '#ffa8dc')[k % 3], 'polen': '#fff0c0', 'brasa': ('#ff8a24', '#ffc850')[k % 2]}[tp]; r = F*{'vaga': .016, 'mote': .011, 'polen': .007, 'brasa': .011}[tp]*(.5+q)/max(dd, 2.6); cc = hx(cr)*pis; cv2.circle(luz, (int(p*8), int(y*8)), int(r*8)+4, tuple(float(t) for t in cc*(3.2 if tp != 'polen' else .8)), -1, cv2.LINE_AA, 3)
        elif tp == 'areia':
            x = L*2*(fr(e+f*(.010+.010*s))-.5); h = .02+.55*b*b; p, y, dd = tela(x, h, d)
            if ve(p, y, dd): cv2.line(tin, (int(p), int(y)), (int(p-F*.10/dd), int(y+1)), (*(float(t) for t in hx('#ffe0a8')), .30), 1, cv2.LINE_AA)
        else: # folha e pétala: giram enquanto caem
            h = 4.5*fr(b-f*(.0026+.002*s))-.3; x = L*2*(fr(e+f*.0022)-.5)+.25*np.sin(f*.05+o*6); p, y, dd = tela(x, h, d)
            if ve(p, y, dd): r = F*(.030 if tp == 'folha' else .024)*(.6+.6*q)/dd; an = f*(.06+.08*w)+m*6; ab = .25+.75*abs(np.sin(f*.09*(1+w)+o*6)); u = np.linspace(0, 6.283, 13)[:-1]; X, Y = np.cos(u)*r, np.sin(u)*r*.5*ab*(1-.35*np.cos(u)); cr = ('#d9822c', '#c8a43c', '#8a9a3c')[k % 3] if tp == 'folha' else ('#ff9cc0', '#ffc8dc', '#ffe8f0')[k % 3]; cv2.fillPoly(tin, [np.stack([(p+X*np.cos(an)-Y*np.sin(an))*8, (y+X*np.sin(an)+Y*np.cos(an))*8], 1).astype(np.int32)], (*(float(t) for t in hx(cr)*(1.1-.4*ab)), 1.), cv2.LINE_AA, 3)
    return luz, tin
def fonte(t): return ImageFont.truetype(next(f for f in ('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf', '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(f)), t)
ROTULO = 'ÁREA DESCOBERTA'
def placa(im, f):
    """placa de jogo: abre do centro, fica, fecha"""
    ab = np.clip((f-8)/9, 0, 1)*np.clip((Q-8-f)/8, 0, 1); ab = 1-(1-ab)**3
    if ab <= .01: return im
    t = int(W*.072); fo = fonte(t); d0 = ImageDraw.Draw(im)
    while d0.textlength(NOME, font=fo) > W*.80: t -= 1; fo = fonte(t)
    lg = d0.textlength(NOME, font=fo)+W*.10; h = int(W*.165); cy = int(H*.135); ca = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ca); l = lg/2*ab; c = tuple(int(CORN[i:i+2], 16) for i in (1, 3, 5)); q = h*.22
    d.polygon([(W/2-l, cy-h/2+q), (W/2-l+q, cy-h/2), (W/2+l-q, cy-h/2), (W/2+l, cy-h/2+q), (W/2+l, cy+h/2-q), (W/2+l-q, cy+h/2), (W/2-l+q, cy+h/2), (W/2-l, cy+h/2-q)], fill=(16, 12, 30, 205), outline=c+(255,), width=max(2, W//240)); [d.polygon([(W/2+s*l, cy-q), (W/2+s*(l+q*.8), cy), (W/2+s*l, cy+q)], fill=c+(255,)) for s in (-1, 1)]
    if ab > .93: k = int(255*(ab-.93)/.07); d.text((W/2, cy-h*.24), ROTULO, font=fonte(int(W*.032)), fill=c+(k,), anchor='mm'); d.text((W/2, cy+h*.13), NOME, font=fo, fill=(255, 255, 255, k), anchor='mm', stroke_width=2, stroke_fill=(16, 12, 30, k))
    return Image.alpha_composite(im.convert('RGBA'), ca).convert('RGB')
canto = 1-.42*np.clip(np.hypot(U/W*1.15, VV/H*1.05)-.34, 0, 1)[..., None]*1.5
for f in range(*(int(x) for x in (sys.argv[4:7] or (0, Q)))):
    c = cam(f); zm = distancia(c); im = tapa_buraco(anda(bg, c, zm).clip(0), anda(zp, c, zm) < zm*.86); zm = zm-c[2]; h = cv2.imread(f'{D}/g{f:03d}.png', -1).astype(np.float32)/255; al = h[..., 3:]; pr = np.concatenate([h[..., 2::-1]**2.2*al, al], 2); pr = anda(pr, c, np.full((H, W), I['prof'], np.float32)).clip(0, 1); al = pr[..., 3]; zg = I['prof']-c[2]
    if N == 'vulcao': qt = np.clip((im[..., 0]-im[..., 2]*3-.35)*2, 0, 1)[..., None]; im = im*(1+qt*(.16*np.sin(f*.16+yy[..., None]*.02)+.08*np.sin(f*.37+xx[..., None]*.03))); im = treme(im, f, W/720*1.6, .30)
    if N == 'deserto': im = treme(im, f, W/720*1.3, .34)
    if N == 'cidade': k = 1-.30*((f*7919 % 97) < 9); q = np.clip(np.hypot(xx/W-.06, (yy/H-.33)*1.2)/.16, 0, 1)[..., None]; im = im*(q+(1-q)*k)
    tapa = np.clip((zg-zm-.12)/.10, 0, 1); al = al*(1-tapa); im = im*(1-al[..., None])+pr[..., :3]*(1-tapa[..., None]); luz, tin = particulas(f, c, zm, al, zg); a = tin[..., 3:]; im = im*(1-a)+tin[..., :3]*a; im = im+luz+cv2.GaussianBlur(luz, (0, 0), W/90)*1.6
    br = np.clip(im-.62, 0, 2.5); im = im+(cv2.GaussianBlur(br, (0, 0), W/110)*.6+cv2.GaussianBlur(br, (0, 0), W/28)*.5)*BR; im = im*canto*np.array(GRADE, np.float32); im = np.clip(im, 0, 4)**CON*1.03; im = np.where(im > .72, .72+.28*(1-np.exp(-(im-.72)/.28)), im); o = Image.fromarray((im.clip(0, 1)**(1/2.2)*255).astype('uint8')); placa(o, f).save(f'{S}/{f:05d}.jpg', quality=95)
