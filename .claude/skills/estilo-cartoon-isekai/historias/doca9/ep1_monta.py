"""Título, legendas e saída em vídeo. python ep1_monta.py <pasta dos jpg do acaba.py> <som.wav> <saida.mp4> [quadros,de,teste → grava jpg em vez de vídeo]"""
import sys, os, subprocess, numpy as np, cv2; from PIL import Image, ImageDraw, ImageFont
JP, SOM, SAI = sys.argv[1:4]; SO = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None; W, H, N = 720, 1280, 606
def fonte(t, g='Black'): return ImageFont.truetype(next(f for f in (f'/usr/share/fonts/opentype/inter/InterDisplay-{g}.otf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') if os.path.exists(f)), int(t))
lim = lambda x: float(np.clip(x, 0, 1)); suave = lambda x: lim(x)**2*(3-2*lim(x)); hx = lambda c: np.array([int(c[i:i+2], 16)/255 for i in (1, 3, 5)], np.float32)
# ---------- título soldado: o traço das letras é aberto pela faísca da esquerda para a direita, esfria e vira chapa ----------
TI, TF = 22, 112; TX, TY = W//2, 236
def molde(txt, t, y, tr=0, g='Black', pes=0):
    im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); fo = fonte(t, g); larg = sum(d.textlength(c, fo) for c in txt)+tr*(len(txt)-1); x = TX-larg/2
    for c in txt: d.text((x, y), c, 255, fo, anchor='lm', stroke_width=pes, stroke_fill=255); x += d.textlength(c, fo)+tr
    return np.asarray(im, np.float32)/255
xs = None; M = molde('DOCA 9', 148, TY, 2); GORDO = cv2.dilate(M, np.ones((9, 9))); CONT = np.clip(cv2.dilate(M, cv2.getStructuringElement(2, (7, 7)))-cv2.erode(M, cv2.getStructuringElement(2, (3, 3))), 0, 1)
SUB = molde('EPISÓDIO 1  ·  NÃO FECHA', 27, TY+98, 3.2, 'Bold'); xs = np.where(M.max(0) > .5)[0]; X0, X1 = xs[0]-6, xs[-1]+6; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); g = np.random.default_rng(3)
TX_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../texturas/pbr/')
def chapa(n, tinta, k):
    c = cv2.imread(TX_+n+'_cor.jpg')[..., ::-1].astype(np.float32)/255; c = cv2.resize(c, (300, 300), interpolation=cv2.INTER_AREA); c = np.roll(c, (k*37, k*61), (0, 1)); l = c.mean(2, keepdims=True); c = c/max(.05, float(l.mean()))*.42; return np.clip(c*(1-.55)+(l/float(l.mean()))*hx(tinta)*.62*.55*1.7, 0, 1.2)
def letras():
    """cada letra é um retalho de chapa diferente: textura de verdade, quina que pega luz de cima, rebites e um remendo em diagonal"""
    n_, lab = cv2.connectedComponents((M > .5).astype(np.uint8)); C = sorted(range(1, n_), key=lambda i: np.where(lab == i)[1].min()); im = np.zeros((H, W, 3), np.float32)
    for k, (i, (tx, co)) in enumerate(zip(C, (('container_side', '#d8432c'), ('paintedmetal009', '#e8b23a'), ('rusted_shutter', '#2fa39a'), ('metal_plate_02', '#efe6cf'), ('container_side', '#f07a24')))):
        ys, xs_ = np.where(cv2.dilate((lab == i).astype(np.uint8), np.ones((5, 5))) > 0); y0, x0 = ys.min(), xs_.min(); T_ = chapa(tx, co, k); R_ = chapa('rust007', '#a8522a', k+3); ob = (((xx-x0)*.8+(yy-y0)) > 118+14*k % 23).astype(np.float32)*(k % 2 == 0)
        c = T_[(yy.astype(int)-y0) % 300, (xx.astype(int)-x0) % 300]; q = R_[(yy.astype(int)-y0) % 300, (xx.astype(int)-x0) % 300]; so = cv2.GaussianBlur(ob, (0, 0), 1)[..., None]; c = c*(1-so)+q*1.25*so; bo_ = np.abs(cv2.Sobel(cv2.GaussianBlur(ob, (0, 0), 1.2), cv2.CV_32F, 1, 1))[..., None]; c = c*(1-np.clip(bo_*3, 0, .8)); im[ys, xs_] = c[ys, xs_]
    D = cv2.distanceTransform((M > .5).astype(np.uint8), cv2.DIST_L2, 5); al = cv2.GaussianBlur(np.minimum(D, 7), (0, 0), 1.1); gx, gy = cv2.Sobel(al, cv2.CV_32F, 1, 0)/8, cv2.Sobel(al, cv2.CV_32F, 0, 1)/8; luz = np.clip(gy*.95+gx*.45, -1, 1); im = (im*.82+im.mean(2, keepdims=True)*.18)*(.98-.28*(yy-TY)/60)[..., None]*(1+luz*.75)[..., None]+np.clip(luz-.45, 0, 1)[..., None]*.55
    P_ = []; can = np.argwhere((D > 9.5) & (D < 12.5)); can = can[np.random.default_rng(5).permutation(len(can))]
    for y, x in can:
        if all((y-a_)**2+(x-b_)**2 > 40**2 for a_, b_ in P_): P_.append((y, x))
    for y, x in P_: d = np.hypot(xx-x, yy-y); im = im*(1-.55*np.exp(-(np.hypot(xx-x-1.2, yy-y-1.8)/4.6)**4))[..., None]; e_ = np.clip(3.9-d, 0, 1)[..., None]; im = im*(1-e_)+e_*np.clip(.62+.13*(y-yy)+.07*(x-xx), .16, 1.1)[..., None]*np.array((.95, .90, .84), np.float32)
    return np.clip(im, 0, 1.15)
ACO = letras()
TOPO = [np.where(M[:, x] > .5)[0] for x in range(W)]; FA = [(g.uniform(TI, TI+34), g.uniform(-3.4, 2.2), g.uniform(-6.5, .5), g.uniform(8, 20), g.uniform(1.2, 2.8)) for _ in range(300)]
def titulo(im, f):
    if not TI <= f < TF: return im
    u = suave((f-TI)/34); px = X0+(X1-X0)*u; ab = 1/(1+np.exp((xx-px)/2.5)); some = 1-suave((f-TF+14)/14); q = np.clip((f-TI-34*np.clip((xx-X0)/(X1-X0), 0, 1))/26, 0, 1)   # q: quanto cada coluna já esfriou
    esc = cv2.GaussianBlur(GORDO, (0, 0), 16)*.62+cv2.GaussianBlur(GORDO, (0, 0), 5)*.35; im = im*(1-np.clip(esc*ab, 0, .85)*some)[..., None]
    a = (M*ab*np.clip(q*3, 0, 1)*some)[..., None]; im = im*(1-a)+ACO*a; bo = (np.clip(cv2.dilate(M, cv2.getStructuringElement(2, (7, 7)))-M, 0, 1)*ab*some)[..., None]; im = im*(1-bo*.92)
    ql = (CONT*ab*(1-q)**1.4*some)[..., None]; cor = hx('#ff6a1c')*(q[..., None])+hx('#ffd98a')*(1-q[..., None]); L = ql*cor*1.6; L = L+cv2.GaussianBlur(L, (0, 0), 7)*1.1+cv2.GaussianBlur(L, (0, 0), 26)*.9
    if u < 1: c = int(np.clip(px, 0, W-1)); t_ = TOPO[c]; y = float(t_[int(len(t_)*(.5+.45*np.sin(f*2.4)))]) if len(t_) else TY+40*np.sin(f*2.4); d = np.hypot(xx-px, yy-y); L = L+(np.exp(-(d/5)**2)*2.2)[..., None]+(np.exp(-(d/42)**2)*.55)[..., None]*hx('#ffb860')
    F = np.zeros((H, W, 3), np.float32)
    for t0, vx, vy, vi, e in FA:
        i = f-t0
        if 0 <= i < vi: s = lambda i: (X0+(X1-X0)*suave((t0-TI)/34)+vx*i, TY+30*np.sin(t0*2.4)+vy*i+.34*i*i); a_, b_ = s(max(0, i-1.1)), s(i); cv2.line(F, (int(a_[0]*8), int(a_[1]*8)), (int(b_[0]*8), int(b_[1]*8)), tuple(float(v) for v in (hx('#ffe9b0')*(1-i/vi)+hx('#ff6a1c')*(i/vi))*1.5), max(1, int(e)), cv2.LINE_AA, 3)
    L = L+(F+cv2.GaussianBlur(F, (0, 0), 6)*.8)*some; s_ = (SUB*suave((f-TI-34)/12)*some)[..., None]; im = im*(1-np.clip(cv2.GaussianBlur(cv2.dilate(s_[..., 0], np.ones((9, 9))), (0, 0), 9)[..., None]*.95, 0, .85)); im = im*(1-s_)+hx('#ffe2b4')*s_
    return 1-(1-np.clip(im, 0, 1))*np.exp(-L)
# ---------- legendas: palavra a palavra, a palavra forte em âmbar ----------
LEG = [(150, 196, 'Todo dia, a cidade|*enferruja*.'), (204, 250, 'E todo dia,|eu *remendo*.'), (288, 326, '…tem alguém|aí *dentro*?'), (330, 382, 'Regra número um|de *Doca 9*:'), (386, 416, 'apareceu um buraco,|você *FECHA*.'), (579, 604, '…a *sirene*?')]
def legenda(im, f):
    for a, b, tx in LEG:
        if not a <= f < b: continue
        P = [(p, li) for li, l_ in enumerate(tx.split('|')) for p in l_.split()]; T_ = 46; fo = fonte(T_); cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cam); nl = tx.count('|')+1; esp = d.textlength(' ', fo)
        for li in range(nl):
            L = [p for p, l_ in P if l_ == li]; larg = sum(d.textlength(p.replace('*', ''), fo) for p in L)+esp*(len(L)-1); x = W/2-larg/2
            for p in L:
                k = [q for q, _ in P].index(p) if [q for q, _ in P].count(p) == 1 else 0; ap = lim((f-a-k*3)/3.); lp = p.replace('*', ''); w = d.textlength(lp, fo)
                if ap > 0: y = 1010+li*58+(1-ap)**2*16; c = (255, 190, 60) if '*' in p or any(z.startswith('*') and p.endswith('*:') for z in L) else (255, 255, 255); al = int(255*ap*lim((b-f)/4)); d.text((x, y), lp, c+(al,), fo, anchor='lm', stroke_width=6, stroke_fill=(18, 10, 16, al))
                x += w+esp
        c = np.asarray(cam, np.float32)/255; al = c[..., 3:]; so = cv2.GaussianBlur(al, (0, 0), 9)[..., None]*.55; im = im*(1-so); im = im*(1-al)+c[..., :3]*al
    return im
def um(f):
    im = cv2.imread(f'{JP}/{f:03d}.jpg')[..., ::-1].astype(np.float32)/255; im = legenda(titulo(im, f), f)
    if f < 8: im = im*suave((f+1)/8)
    if f > 600: im = im*(1-suave((f-600)/6))
    return (np.clip(im, 0, 1)*255+.5).astype(np.uint8)
if __name__ == '__main__':
    if SO: [cv2.imwrite(f'{SAI}_{f:03d}.jpg', um(f)[..., ::-1], [1, 92]) for f in SO]; sys.exit()
    from multiprocessing import Pool; cv2.setNumThreads(1)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', SOM, '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '224k', '-movflags', '+faststart', '-shortest', SAI], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get('NUCLEOS', 4))) as P_: [p.stdin.write(x.tobytes()) for x in P_.imap(um, range(N), 4)]
    p.stdin.close(); p.wait(); print('vídeo', SAI, os.path.getsize(SAI)//1024, 'KB')
