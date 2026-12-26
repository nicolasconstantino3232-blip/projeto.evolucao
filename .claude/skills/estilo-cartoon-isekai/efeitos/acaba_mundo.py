"""ACABAMENTO DO FILME 'dentro do mundo'. python acaba_mundo.py <pasta dos quadros crus> <saída> lugar1 lugar2 ...
Brilho em volta das luzes, cor de cada lugar, cantos escuros e placa de jogo. O corte entre lugares é seco, no meio do passo."""
import sys, os, cv2, glob, numpy as np; from multiprocessing import Pool; from PIL import Image, ImageDraw, ImageFont
P, S = sys.argv[1:3]; L = sys.argv[3:]; os.makedirs(S, exist_ok=True); src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'acaba.py')).read()
hx = lambda h: np.array([int(h[i:i+2], 16)/255 for i in (1, 3, 5)], np.float32)**2.2
exec(src[src.index("EST = {"):src.index("NOME, CORN, PART")]); pl = src[src.index("def fonte(t)"):src.index("canto = 1-")]
for a, b in (('W*.072', 'W*.054'), ('W*.10;', 'W*.08;'), ('W*.165', 'W*.122'), ('H*.135', 'H*.062'), ('W*.032', 'W*.024')): assert a in pl; pl = pl.replace(a, b)   # placa menor e no alto: não tampa a cabeça
exec(pl); Q = 60; W, H = 720, 1280
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); canto = 1-.36*np.clip(np.hypot((xx/W-.5)*1.15, (yy/H-.5)*1.05)-.36, 0, 1)[..., None]*1.5
def um(a):
    global NOME, CORN; n, f, k, arq = a; NOME, CORN, _, _, GR, CON, BR = EST[n]; im = cv2.imread(arq)[..., ::-1]; im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4) if im.shape[1] != W else im; im = (im.astype(np.float32)/255)**2.2
    br = np.clip(im-.62, 0, 2.5); im = im+(cv2.GaussianBlur(br, (0, 0), W/110)*.6+cv2.GaussianBlur(br, (0, 0), W/28)*.5)*BR; im = im*canto*np.array(GR, np.float32); im = np.clip(im, 0, 4)**CON*1.03; im = np.where(im > .72, .72+.28*(1-np.exp(-(im-.72)/.28)), im)
    placa(Image.fromarray((im.clip(0, 1)**(1/2.2)*255).astype('uint8')), f).save(f'{S}/{k:05d}.jpg', quality=95)
if __name__ == '__main__':
    T = [(n, int(os.path.basename(a)[:5]), a) for n in L for a in sorted(glob.glob(f'{P}/{n}/*.jpg'))]; T = [(n, f, k, a) for k, (n, f, a) in enumerate(T)]
    with Pool(4) as p: p.map(um, T, 8)
    print('quadros', len(T))
