"""junta o rascunho: python3 junta_sp.py <pasta pv> <som.wav> <saida.mp4> → pátio + gente, sombra lilás, legenda com palavra âmbar, som"""
import sys, os, glob, subprocess, numpy as np, cv2; from PIL import Image, ImageDraw, ImageFont; import falas_sp as FL, dublagem as DB
_d = os.path.dirname(os.path.abspath(__file__)); pv, wav, sai = sys.argv[1:4]; W, H = 1080, 1920; _, FALA, FIM = DB.monta(FL.FALAS); AMB = '#ffc23a'
fo = next(f for f in glob.glob(_d+'/../../assets/fontes/*')+glob.glob('/usr/share/fonts/truetype/*/*Bold*.ttf') if f.lower().endswith(('.ttf', '.otf'))); F_ = lambda t: ImageFont.truetype(os.environ.get('FONTE', fo), t); hx = lambda c: tuple(int(c[i:i+2], 16) for i in (1, 3, 5)); _C = {}
def legenda(i):
    if i in _C: return _C[i]
    P = FALA[i]; im = Image.new('RGBA', (W, 220)); d = ImageDraw.Draw(im); f, g = F_(74), F_(92); L = [(w, g if c == 1 else f, (AMB if c == 1 else '#ffffff' if c == 0 else c)) for w, _, c in P]; sp = 22; tot = sum(d.textlength(w, font=q) for w, q, _ in L)+sp*(len(L)-1); k = min(1, 980/tot); L = [(w, F_(int(q.size*k)), c) for w, q, c in L]; tot = sum(d.textlength(w, font=q) for w, q, _ in L)+sp*(len(L)-1); x = (W-tot)/2
    for w, q, c in L: d.text((x, 140), w, font=q, fill=hx(c), stroke_width=9, stroke_fill=(30, 18, 34), anchor='ls'); x += d.textlength(w, font=q)+sp
    _C[i] = np.array(im).astype(np.float32); return _C[i]
def quadro(c, f, n):
    a = cv2.imread(f'{pv}/{c}/f{f:04d}.jpg').astype(np.float32); g = cv2.imread(f'{pv}/{c}/g{f:04d}.png', -1).astype(np.float32); al = g[..., 3]/255; pr = g[..., :3].max(-1) < 3; s = cv2.GaussianBlur(np.where(pr, al, 0), (0, 0), 1.1); al = np.where(pr, 0, al)[..., None]
    a *= 1-s[..., None]*np.array([.34, .50, .50], np.float32); im = cv2.resize(g[..., :3]*al+a*(1-al), (W, H), interpolation=cv2.INTER_CUBIC); im += (im-cv2.GaussianBlur(im, (0, 0), 1.6))*.5; t = n/30; i = next((i for i, p in enumerate(FALA) if p[0][1]-.05 <= t < FIM[i]), None)
    if i is not None: l = legenda(i); y = 1400; q = l[..., 3:]/255; im[y:y+220] = im[y:y+220]*(1-q)+l[..., 2::-1]*q
    im = im.clip(0, 255).astype('uint8'); cv2.putText(im, 'RASCUNHO', (36, 70), cv2.FONT_HERSHEY_DUPLEX, 1.3, (255, 255, 255), 2, cv2.LINE_AA); return im
if __name__ == '__main__':
    so = os.environ.get('CORTES'); p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', sai], stdin=subprocess.PIPE)
    for c, n in FL.CORTES:
        for f in range(n): p.stdin.write(quadro(c, f, FL.INI[c]+f).tobytes())
    p.stdin.close(); p.wait(); print('VIDEO', sai, FL.TOTAL/30)
