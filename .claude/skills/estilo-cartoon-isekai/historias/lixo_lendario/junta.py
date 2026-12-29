"""JUNTA o vídeo: python3 junta.py <pasta fim> <som.wav> <saida.mp4> <de> <até> [título em segundos] [duração do título]    (quadros NNNNN.jpg em 1440x2560; o cartão de título entra depois do quadro pedido)
python3 junta.py titulo <fundo.jpg> <saida.jpg> <segundo>  → só um quadro do título"""
import sys, os, math, subprocess, numpy as np, cv2, roteiro as RO; from PIL import Image, ImageDraw, ImageFont; from functools import lru_cache
W, H = 1440, 2560; F = lambda t, g='Black': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{g}.otf', int(t)); lim = lambda x: min(1., max(0., x)); G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def massa(tx, tam, vassoura=None): # máscara das letras; a letra pedida vira vassoura
    f = F(tam); L = Image.new('L', (W, int(tam*1.5)), 0); d = ImageDraw.Draw(L); esp = tam*.015; w = [f.getlength(c) if i != vassoura else tam*.42 for i, c in enumerate(tx)]; x = W/2-(sum(w)+esp*(len(tx)-1))/2; y = tam*.75; vs = None
    for i, c in enumerate(tx):
        if i == vassoura: vs = (x+w[i]/2, y-tam*.52, y+tam*.42)
        else: d.text((x, y), c, font=f, fill=255, anchor='lm')
        x += w[i]+esp
    return np.asarray(L, np.float32)/255, vs
def faixa(m, cores, y0, y1): y = np.clip((np.arange(m.shape[0])-y0)/(y1-y0), 0, 1); P = np.linspace(0, 1, len(cores)); c = np.array([[int(h[k:k+2], 16)/255 for k in (1, 3, 5)] for h in cores]); return np.stack([np.interp(y, P, c[:, k]) for k in range(3)], -1)[:, None].astype(np.float32)
def letreiro(tx, tam, cores, fundo_, vassoura=None):
    """letras com volume: lateral escura, contorno, degradê, brilho em cima"""
    m, vs = massa(tx, tam, vassoura); h = m.shape[0]; e = int(tam*.075); Z = np.zeros((h+e*2, W, 4), np.float32); M = np.zeros((h+e*2, W), np.float32); M[:h] = m
    if vs: # cabo e palha no lugar da letra
        x, a, b = vs; im = Image.new('L', (W, h+e*2), 0); d = ImageDraw.Draw(im); q = tam*.045; d.rounded_rectangle((x-q, a-tam*.10, x+q, b-tam*.36), q, fill=255); d.polygon([(x-tam*.09, b-tam*.38), (x+tam*.09, b-tam*.38), (x+tam*.20, b-tam*.02), (x-tam*.20, b-tam*.02)], fill=255); V_ = np.asarray(im, np.float32)/255; M = np.maximum(M, V_)
    cont = lambda a, r: cv2.dilate(a, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*r+1, 2*r+1))); cor = lambda c: np.array([int(c[k:k+2], 16)/255 for k in (1, 3, 5)], np.float32); r = int(tam*.045); base = cont(M, r); lado = base.copy()
    for k in range(1, e+1): lado = np.maximum(lado, np.roll(base, k, 0))
    o = np.zeros((*M.shape, 3), np.float32)+cor('#1c0a1e'); o = o*(1-base[..., None])+cor(fundo_)*base[..., None]; g = faixa(M, cores, tam*.36, tam*1.12); al = M*.0
    face = g*np.ones((1, W, 1), np.float32); br = np.clip(M-np.roll(M, int(tam*.018), 0), 0, 1)[..., None]; so = np.clip(M-np.roll(M, -int(tam*.022), 0), 0, 1)[..., None]; face = np.clip(face+br*.55, 0, 1)*(1-so*.45)
    if vs: pal = np.zeros_like(M); yy = np.arange(M.shape[0]); pal[(yy > vs[2]-tam*.38)] = 1; k = (V_*pal)[..., None]; fio = (.82+.18*np.sin(np.arange(W)*.42))[None, :, None]; face = face*(1-V_[..., None])+V_[..., None]*cor('#b87a3c'); face = face*(1-k)+k*cor('#ffd65a')*fio; f_ = ((yy > vs[2]-tam*.36) & (yy < vs[2]-tam*.30))[:, None, None]*V_[..., None]; face = face*(1-f_)+f_*cor('#e2483a')
    o = o*(1-M[..., None])+face*M[..., None]; return o, lado
@lru_cache(None)
def pecas(): return letreiro('LIXO', 490, ('#f4f8ff', '#b8c4d8', '#7c8aa8', '#c8d4e8'), '#3a3458', 1), letreiro('LENDÁRIO', 246, ('#fff6c0', '#ffd24a', '#f09a1c', '#ffe08a'), '#7a2c12')
def poe(im, p, cy, s, a, gira=0.):
    o, m = p; h = m.shape[0]; M = cv2.getRotationMatrix2D((W/2, h/2), gira, s); M[1, 2] += cy-h/2; k = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR)*a; c = cv2.warpAffine(o, M, (W, H), flags=cv2.INTER_LINEAR); so = np.roll(G(cv2.resize(k, None, fx=.25, fy=.25), 9), 5, 0); so = cv2.resize(so, (W, H))[..., None]; im = im*(1-so*.65); return im*(1-k[..., None])+c*k[..., None]
def titulo(fundo, t, dur):
    """t segundos dentro do cartão: LIXO cai e bate, LENDÁRIO acende"""
    u = lim(t/.12); z = 1.06+.03*t; x = cv2.warpAffine(fundo, cv2.getRotationMatrix2D((W/2, H*.42), 0, z), (W, H), borderMode=cv2.BORDER_REFLECT); b = cv2.resize(G(cv2.resize(x, (W//4, H//4), interpolation=cv2.INTER_AREA), 1+7*u), (W, H)); lu = b.mean(-1, keepdims=True); b = (b*.45+lu*np.array((.75, .60, 1.05), np.float32)*.55)*(1-.55*u); Y, X = np.ogrid[0:H, 0:W]; an = np.arctan2(Y-1130, X-W/2); ra = (.5+.5*np.sin(an*16+t*.9))**3*np.exp(-np.hypot(X-W/2, Y-1130)/900)*lim((t-.30)/.2); im = b+ra[..., None]*np.array((1., .62, .20), np.float32)*.34
    q = lim(t/.13); s1 = 1+(1-q)**2*1.6-.05*math.sin(math.pi*lim((t-.13)/.16)); im = poe(im, pecas()[0], 980, s1, lim(t/.06), -3); v = lim((t-.28)/.13); s2 = 1+(1-v)**2*1.2-.04*math.sin(math.pi*lim((t-.41)/.16)); im = poe(im, pecas()[1], 1366, s2, lim((t-.28)/.06), -3) if t > .28 else im
    if t > .55: # o brilho atravessa o dourado
        o, m = pecas()[1]; p = (t-.55)/.55*(W+900)-450; f = np.exp(-((X+(Y-1366)*.5-p)/70.)**2); M = cv2.getRotationMatrix2D((W/2, m.shape[0]/2), -3, 1); M[1, 2] += 1366-m.shape[0]/2; im = im+(f*cv2.warpAffine(m, M, (W, H)))[..., None]*np.array((1., .95, .75), np.float32)*.55
    if t > .62: a = lim((t-.62)/.2); L = Image.new('RGBA', (W, H)); ImageDraw.Draw(L).text((W/2, 1600), 'EPISÓDIO 1', font=F(84, 'Bold'), fill=(255, 240, 214, int(255*a)), anchor='mm', stroke_width=8, stroke_fill=(28, 10, 30, int(255*a))); c = np.asarray(L, np.float32)/255; im = im*(1-c[..., 3:])+c[..., :3]*c[..., 3:]
    fl = max(0, 1-abs(t-.13)/.05)*.35+max(0, 1-abs(t-.41)/.05)*.30; tr = 14*math.exp(-abs(t-.13)*12)*(t > .13)+10*math.exp(-abs(t-.41)*12)*(t > .41); im = np.roll(im, int(tr*math.sin(t*90)), 0); return np.clip(im+fl, 0, 1)
le_ = lambda f: cv2.imread(f)[..., ::-1].astype(np.float32)/255
if __name__ == '__main__':
    if sys.argv[1] == 'titulo': cv2.imwrite(sys.argv[3], (titulo(le_(sys.argv[2]), float(sys.argv[4]), 1.8)[..., ::-1]*255+.5).astype(np.uint8), [1, 93]); sys.exit()
    P, SOM, SAI, a, b = sys.argv[1:6]; a, b = round(float(a)*30), round(float(b)*30); ti = round(float(sys.argv[6])*30) if len(sys.argv) > 6 else None; du = float(sys.argv[7]) if len(sys.argv) > 7 else 1.8
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', SOM, '-c:v', 'libx264', '-crf', os.environ.get('CRF', '19'), '-preset', 'fast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '224k', '-movflags', '+faststart', '-shortest', SAI], stdin=subprocess.PIPE); n = 0
    for i in range(a, b+(ti == b)):
        if i == ti: f = le_(f'{P}/{i-1:05d}.jpg'); [p.stdin.write((titulo(f, k/30, du)*255+.5).astype(np.uint8).tobytes()) for k in range(round(du*30))]; n += round(du*30)
        if i < b: im = cv2.imread(f'{P}/{i:05d}.jpg'); assert im is not None, i; p.stdin.write(im[..., ::-1].tobytes()); n += 1; X = [f'{P}/{i:05d}_{k+1}.jpg' for k in range(len(RO.extras(i)))]; [p.stdin.write(cv2.imread(x)[..., ::-1].tobytes()) for x in X]; n += len(X)
    p.stdin.close(); p.wait(); print('vídeo', SAI, n, 'quadros', os.path.getsize(SAI)//1024, 'KB')
