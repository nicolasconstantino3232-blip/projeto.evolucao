"""Monta a apresentação: junta prólogo e presente, solda o título, põe nomes, legenda presa à voz e o fecho na tela preta.
python apresenta_monta.py <jpg do prólogo> <jpg do presente> <som.wav> <saida.mp4> [quadros,de,teste → jpg]"""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); JA, JC, SOM, SAI = sys.argv[1:5]; SO = [int(x) for x in sys.argv[5].split(',')] if len(sys.argv) > 5 else None
from roteiro_apresenta import *; import subprocess, numpy as np, cv2; from PIL import Image, ImageDraw, ImageFont
W, H = 720, 1280; t_ = open(os.path.join(AQ, 'ep1_monta.py')).read(); t_ = t_[t_.index('def fonte'):t_.index('# ---------- legendas')].replace('TI, TF = 22, 112', 'TI, TF = int(TITULO[0]*30), int(TITULO[1]*30)').replace('EPISÓDIO 1  ·  NÃO FECHA', 'A CIDADE QUE FECHOU O CÉU').replace("NÃO FECHA', 27, TY+98", "NÃO FECHA', 34, TY+102").replace('A CIDADE QUE FECHOU O CÉU\', 27, TY+98', 'A CIDADE QUE FECHOU O CÉU\', 34, TY+102').replace('__file__', "os.path.join(AQ, 'x')"); exec(compile(t_, 'titulo', 'exec'), globals())
def escreve(d, x, y, p, fo, c, al, st=6, anc='lm'): d.text((x, y), p, c+(al,), fo, anchor=anc, stroke_width=st, stroke_fill=(18, 10, 16, al))
def cola(im, cam, so=.55, s=9): c = np.asarray(cam, np.float32)/255; al = c[..., 3:]; im = im*(1-cv2.GaussianBlur(al, (0, 0), s)[..., None]*so); return im*(1-al)+c[..., :3]*al
CART = []   # (início, fim, [(palavra, quadro, linha)])
for k, s, tx in FALAS:
    L, fim = palavras(k, tx, os.path.join(AQ, 'voz')); nc = max(c for *_, c in L)+1; C = [[(p, s+o_, li) for p, o_, li, c in L if c == j] for j in range(nc)]
    for j, c in enumerate(C): CART.append((c[0][1]-.05, min(C[j+1][0][1]-.05 if j+1 < nc else s+fim+.30, 1e9), c))
for a, b, tx in CITA: P_ = [(p, li) for li, l_ in enumerate(tx.split('|')) for p in l_.split()]; CART.append((a, b, [(p, a+i*.13, li) for i, (p, li) in enumerate(P_)]))
CART.sort(key=lambda c: c[0]); CART = [(a, min(b, CART[k+1][0]) if k+1 < len(CART) else b, C) for k, (a, b, C) in enumerate(CART)]   # a legenda antiga acaba antes de a nova entrar
def legenda(im, t):
    for a, b, C in CART:
        if not a <= t < b: continue
        fo = fonte(47); cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cam); esp = d.textlength(' ', fo)
        for li in range(max(c[2] for c in C)+1):
            L = [c for c in C if c[2] == li]; larg = sum(d.textlength(c[0].replace('*', ''), fo) for c in L)+esp*(len(L)-1); x = W/2-larg/2
            for p, o_, _ in L:
                ap = lim((t-o_+.05)/.12); lp = p.replace('*', ''); w = d.textlength(lp, fo)
                if ap > 0: escreve(d, x, 1012+li*60+(1-ap)**2*14, lp, fo, (255, 190, 60) if '*' in p else (255, 255, 255), int(255*ap*lim((b-t)/.12)))
                x += w+esp
        im = cola(im, cam)
    return im
def nomes(im, t):
    for a, b, no, po, co in NOMES:
        if not a <= t < b: continue
        u = suave((t-a)/.35); s_ = lim((b-t)/.25); cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cam); c = tuple(int(co[i:i+2], 16) for i in (1, 3, 5)); al = int(255*u*s_); x = 54-(1-u)*60; f1, f2 = fonte(74), fonte(46, 'Bold'); escreve(d, x, 838, no, f1, (255, 255, 255), al, 7); w = d.textlength(no, f1); d.rounded_rectangle((x-2, 884, x-2+max(4, w*suave((t-a-.12)/.45)), 893), 4, c+(al,)); escreve(d, x, 926, po, f2, c, int(al*suave((t-a-.25)/.3)), 5); im = cola(im, cam, .5, 12)
    return im
def batidas(im, t):
    """toc… toc-toc escrito na tela: entra grande, assenta, sobe um pouco e some"""
    v = [b for b in BATIDAS if 0 <= t-b[0] < .95]
    if not v: return im
    cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cam)
    for a, tx, x, y, ta, co in v: u = lim((t-a)/.12); escreve(d, x, y-26*(t-a), tx, fonte(int(ta*(1.22-.22*suave(u)))), tuple(int(co[i:i+2], 16) for i in (1, 3, 5)), int(255*lim((.95-(t-a))/.30)), 6, 'mm')
    return cola(im, cam, .5, 10)
def fecho(t):
    im = np.zeros((H, W, 3), np.float32); cam = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(cam); fo = fonte(92); s_ = lim((FECHO[0]-.12-t)/.2)
    for i, a in enumerate(TOC): # cada batida entra grande e assenta
        if t >= a: u = lim((t-a)/.12); escreve(d, W/2+(i-1)*214, 640+(-26, 14, -8)[i], 'TOC', fonte(88*(1.14-.14*suave(u))), ((255, 255, 255), (255, 255, 255), (255, 190, 60))[i], int(255*s_), 0, 'mm')
    im = cola(im, cam, 0)
    if t >= FECHO[0]:
        u = suave((t-FECHO[0])/.4)*lim((FECHO[1]-t)/.2); g_ = cv2.GaussianBlur(M, (0, 0), 14)*.5; dy = 640-TY; m = np.roll(M, dy, 0)[..., None]; im = im+np.roll(ACO, dy, 0)*m*u+np.roll(g_, dy, 0)[..., None]*hx('#ff7a2a')*.35*u*(1-m); sb = np.roll(SUB2, dy, 0)[..., None]*u; im = im*(1-sb)+hx('#ffe2b4')*sb
    return im
SUB2 = molde('EPISÓDIO 1  ·  NÃO FECHA', 36, TY+104, 3.2, 'Bold'); PRETO = {0: (14, 0), PRO: (5, 5), PRO+285: (4, 4), PRO+492: (7, 4)}   # quadros de entrada e saída do escuro em cada emenda
def um(f):
    t = f/30
    if f >= PRO+CID: im = fecho(t)
    else:
        im = cv2.imread(f'{JA}/{f:03d}.jpg' if f < PRO else f'{JC}/{f-PRO:03d}.jpg'); assert im is not None, f; im = im[..., ::-1].astype(np.float32)/255
        for q, (en, sa) in PRETO.items():
            if en and q <= f < q+en: im = im*suave((f-q+1)/en)
            if sa and q-sa <= f < q: im = im*suave((q-f)/(sa+1))
        im = legenda(batidas(nomes(titulo(im, f), t), t), t)
    return (np.clip(im, 0, 1)*255+.5).astype(np.uint8)
if __name__ == '__main__':
    if SO: [cv2.imwrite(f'{SAI}_{f:04d}.jpg', um(f)[..., ::-1], [1, 92]) for f in SO]; sys.exit()
    from multiprocessing import Pool; cv2.setNumThreads(1); N = int(os.environ.get('ATE', N)); lo = ['-t', str(N/30), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11'+(f',afade=t=out:st={N/30-1.2}:d=1.2' if 'ATE' in os.environ else '')]   # ATE=1140 monta só o prólogo
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', SOM, '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', *lo, '-ar', '48000', '-c:a', 'aac', '-b:a', '224k', '-movflags', '+faststart', '-shortest', SAI], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get('NUCLEOS', 4))) as P_: [p.stdin.write(x.tobytes()) for x in P_.imap(um, range(N), 4)]
    p.stdin.close(); p.wait(); print('vídeo', SAI, N, 'quadros', os.path.getsize(SAI)//1024, 'KB')
