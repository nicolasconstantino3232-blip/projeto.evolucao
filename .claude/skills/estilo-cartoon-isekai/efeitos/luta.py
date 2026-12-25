"""Monta a luta com poderes. python luta.py <camadas de cena_poderes.py> <saída> <ini> <fim> [passo]"""
import sys, os, json, glob; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from poderes import *; from fluido import pinta_fogo, pinta_nevoa; from luz import Mundo, corpo; from PIL import Image
D, S = sys.argv[1:3]; A, B = int(sys.argv[3]), int(sys.argv[4]); PS = int(sys.argv[5]) if len(sys.argv) > 5 else 1; os.makedirs(S, exist_ok=True); W, H = 720, 1280
le = lambda p: (lambda i: np.concatenate([(i[..., :3]/255.)**2.2, i[..., 3:]/255.], 2).astype(np.float32))(np.asarray(Image.open(p).convert('RGBA'), np.float32))
FU = le(f'{D}/fundo.png')[..., :3]; BE = {os.path.basename(p)[:-4]: le(p) for p in glob.glob(f'{D}/bes2/*.png')}; pb = json.load(open(f'{D}/bes/pontos.json')); PT = {}
for p in glob.glob(f'{D}/lia/pontos_*.json'): PT.update(json.load(open(p)))
CO, CA, CH = map(np.array, (pb['corpo'], pb['cabeca'], pb['chao'])); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
OURO = LUZ|dict(fim=hx('#b8500c')); AURA = LUZ|dict(fim=hx('#d2660a')); FAGULHA = RAIO|dict(fim=hx('#1c3aa8'))
def sim(q, f): p = f'{D}/sim/{q}{f:05d}.npz'; z = np.load(p) if os.path.exists(p) else None; return (z['T']/150., z['D']/150.) if z else None
MU = Mundo(f'{D}/forma.npz', (.15, -5.9, 1.12), 34.); LUA = hx('#7fa4ff'); LP = np.array([17., 34., 46.])
fundo_y = lambda p: float(np.interp(p[0], [190, 330, 560], [.75, .95, 2.7]))   # profundidade de cada foco, da mão dela até o besouro
def meio(a, ax, ay): b = cv2.resize(a.astype(np.float32), (W//2, H//2), interpolation=cv2.INTER_AREA); return b, cv2.GaussianBlur(b, (0, 0), 3.5), ax, ay
_r = FU[..., 2]-FU[..., 0]*1.25; POCA = cv2.GaussianBlur(np.clip(_r*22, 0, 1)*np.clip((yy-960)/40, 0, 1), (0, 0), 1.6)   # onde há água no chão
def poe(b, im, dx=0., dy=0., gi=0., z=1., c=(W/2, H/2)):
    m = (im.shape[1]-W)//2   # camada mais larga que a tela, centrada
    if m or dx or dy or gi or z != 1: M = cv2.getRotationMatrix2D((float(c[0])+m, float(c[1])), gi, z); M[0, 2] -= m; M[0, 2] += dx; M[1, 2] += dy; im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR)
    return im
def sobre(b, im): a = im[..., 3:]; return b*(1-a)+im[..., :3]*a
def besouro(f):
    """(nome, dx, dy, giro, escala) do bicho em cada momento"""
    p = f'parado{(f//2) % 9}'; c = f'corre{f % 9}'; dor = lambda q: f'dor{((f-q)//2) % 3}'
    if 66 <= f < 84: k = f-66; return dor(66), 34*sai(k/5)-34*sua((k-9)/9)+np.sin(f*2.6)*5*(1-k/18), 0, 0, 1
    if 137 <= f < 158: k = f-137; return dor(137), 62*sai(k/7)-62*sua((k-12)/9), -46*np.sin(np.pi*rampa(k, 0, 9)), -9*np.sin(np.pi*rampa(k, 0, 12)), 1
    if 176 <= f < 206: return 'dor1', np.sin(f*2.9)*(1.2 if f < 196 else 4), 0, 0, 1   # preso no gelo
    if 206 <= f < 216: return p, 0, 0, 0, 1
    if 216 <= f < 227: u = rampa(f, 216, 227)**1.7; return c, -168*u, 88*u, 0, 1+.24*u
    if 227 <= f < 250: k = f-227; u = 1-sai(k/12); return dor(227), -168*u, 88*u-70*np.sin(np.pi*rampa(k, 0, 12)), 14*np.sin(np.pi*rampa(k, 0, 14)), 1+.24*u
    if 300 <= f < 330: k = f-300; return f'voa{min(5, k//5)}', 7*k+.18*k*k, -13*k+.17*k*k, -11*k, max(.05, 1-.030*k)
    if f >= 330: return None
    return p, 0, 0, 0, 1
def quadro(f):
    q = {k: np.array(v) for k, v in PT[str(f)].items()}; t = Tela(W, H); tras = Tela(W, H); mE, mD, pe, pei = q['maoE'], q['maoD'], q['pe'], q['peito']; mm = (mE+mD)/2; b = besouro(f); alvo = CO+(0, -10); treme, zoom, zc, riscar, agarrar = 0., 1.02, (.5, .55), 0., 0.; z_ = sim('raio', f)
    if z_: pinta_fogo(t, *z_, FAGULHA, .75, ('#1b1f3a', '#39406a', '#7f8cc0'))
    if b: alvo = alvo+(b[1], b[2])
    li = le(f'{D}/lia/{f:05d}.png'); sombra = lambda p, r, a: np.exp(-(((xx-p[0])/r)**2+((yy-p[1])/(r*.20))**2)**1.5)*a
    # ---- raio
    if 24 <= f < 64:
        k = rampa(f, 28, 60); faiscas_eletricas(t, mD, 26+50*k, f, int(2+6*k), .5+.5*k); suga(t, mD, 190, f, 26, 30, RAIO, k); esfera_energia(t, mD, 5+20*k, f, RAIO, k); t.ilumina(mD, RAIO['meio'], .85*k*(.8+.3*(f//2 % 2)), 330)
        if f in (46, 47, 48): raio(tras, (mD[0]+150, -20), mD, f, 9, 1.1, 6)
        treme = 2.2*k; zoom = 1.02+.07*sua(k); zc = (mD[0]/W, mD[1]/H+.10)
    if 64 <= f < 80:
        k = f-64; F = 1-rampa(k, 8, 16)
        if k < 13: raio(t, mD, alvo, f, 17, F, 8, .085); raio(t, mD, alvo+(12, -34), f, 8, F, 4, .15, RAIO, 2, 5)
        faiscas_eletricas(t, alvo, 120, f, 9, F, RAIO, 3); estrela(t, alvo, f, 65, 260, RAIO, 18, 7); onda(tras, alvo, f, 66, 420, 13, RAIO); brasas(t, alvo, f, 65, 26, 1, 20, RAIO, 0., 1.3); t.ilumina(alvo, RAIO['meio'], 1.0*F, 420); t.ilumina(mD, RAIO['meio'], .7*F, 260); treme = 15*F; agarrar = F; zoom = 1.08-.05*rampa(k, 0, 9); riscar = F
    if 80 <= f < 96: agarrar = .8*(1-rampa(f, 82, 96)) if f//3 % 2 else .25
    # ---- fogo
    if 96 <= f < 131:
        k = rampa(f, 98, 126); c = mm+(4, -4); r = 9+30*sua(k); brasas(t, c, f, 100+(f-100)//9*9, 12, 1, 22, FOGO, 1.6, .5); t.ilumina(c, FOGO['meio'], .85*k*(.92+.10*np.sin(f*1.9)), 370); treme = 1.8*k; zoom = 1.02+.07*sua(k); zc = (c[0]/W, c[1]/H-.04)
    if 131 <= f < 137: k = rampa(f, 130, 137); c = mm+(alvo-mm)*k; t.ilumina(c, FOGO['meio'], 1.0, 430); brasas(t, c, f, f-2, 14, 1, 10); treme = 5; zoom = 1.07; riscar = .7
    if 137 <= f < 170: k = f-137; F = 1-rampa(k, 0, 22); estrela(t, CO+(10, -20), f, 137, 330, FOGO, 18, 6); brasas(t, CO, f, 137, 70, 1, 32); onda(tras, CH, f, 138, 560, 15, FOGO, .26); onda(tras, CO, f, 138, 480, 13, FOGO, 1., 30); t.ilumina(CO, FOGO['meio'], 1.15*F, 560); treme = 20*max(0, 1-k/15); zoom = 1.09-.07*rampa(k, 0, 12)
    z_ = sim('fogo', f)
    if z_ and f < 137: c = q['cabeca']; h = 1-np.clip(1.5-np.hypot((xx-c[0]-6)/92, (yy-c[1])/100)*1.25, 0, 1)*.97; h = cv2.resize(h, (W//2, H//2)); z_ = (z_[0]*h, z_[1]*h)   # a chama nunca tapa o rosto
    if z_: pinta_fogo(t, *z_, FOGO, 1-rampa(f, 172, 185))
    # ---- gelo
    if 152 <= f < 172: k = rampa(f, 152, 166); esfera_energia(t, mD, 15*k, f, GELO, k); suga(t, mD, 150, f, 150, 18, GELO, k); t.ilumina(mD, GELO['meio'], .5*k, 260)
    if 171 <= f < 212:
        a, z = np.array([mD[0]+34, pe[1]-4]), np.array([CH[0]+70, CH[1]+14]); geada(tras, a, z, f, 171, 210); gelo(t, a, z, f, 171, 13, 250, 204); neve(t, (a+z)/2+(0, -60), f, 176); onda(tras, mD, f, 171, 330, 11, GELO, .25); F = min(1, rampa(f, 171, 176))*(1-rampa(f, 203, 210)); t.ilumina((a+z)/2+(60, -40), GELO['meio'], .55*F, 390); treme = 9*(1-rampa(f, 171, 186))+(4*rampa(f, 192, 203) if f < 204 else 0); zoom = 1.04
    if 204 <= f < 234: cacos(t, CO+(0, 20), f, 204, 46, 1, GELO, 95); cacos(t, CO+(-150, 50), f, 205, 24, 1, GELO, 70); treme = max(treme, 9*(1-rampa(f, 204, 212)))
    z_ = sim('gelo', f)
    if z_: pinta_nevoa(t, z_[1], forca=.55*(1-rampa(f, 208, 236)))
    # ---- escudo
    if 208 <= f < 254:
        c = pei+(22, 30); p = np.array([c[0]+205, c[1]+30]); escudo(t, c, 262, f, 208, 253, 227, p); t.ilumina(c, RAIO['meio'], .32*rampa(f, 208, 214)*(1-rampa(f, 244, 253)), 330)
        if f >= 227: estrela(t, p, f, 227, 250, RAIO, 16, 7); onda(t, p, f, 228, 520, 14, RAIO, 1., 30); brasas(t, p, f, 227, 36, 1, 22, RAIO, 0., 1.2); t.ilumina(p, RAIO['meio'], .9*(1-rampa(f, 227, 238)), 400); treme = 17*(1-rampa(f, 227, 241)); zoom = 1.06-.04*rampa(f, 227, 240)
    fio = 0.; z_ = sim('aura', f)
    if z_ and f >= 252: pinta_fogo(tras, *z_, AURA, .95*rampa(f, 252, 258))
    z_ = sim('final', f)
    if z_: pinta_fogo(t, *z_, OURO, 1-rampa(f, 352, 371), ('#2a1a22', '#54404a', '#94808a'))
    # ---- poder máximo
    if 252 <= f < 296:
        k = rampa(f, 254, 284); fio = k; chao = np.array([pe[0], pe[1]]); suga(t, pei, 330, f, 254, 44, LUZ, k); t.ilumina(pei, LUZ['meio'], .75*k, 460); treme = 1+6*k; zoom = 1.02+.12*sua(k); zc = (pei[0]/W, pei[1]/H); escurece = .45*k
        for z in (258, 268, 278): onda(tras, chao, f, z, 380, 12, LUZ, .24)
        brasas(t, chao, f, 256+(f-256)//10*10, 26, 1, 26, LUZ, 3.2, 1.1)
        if f > 268: faiscas_eletricas(t, pei, 135, f, 4, k, LUZ, 7)
        if f >= 286: esfera_energia(t, mm, 34*rampa(f, 284, 294), f, LUZ, 1.); t.ilumina(mm, LUZ['meio'], .5, 260)
    else: escurece = 0.
    if 296 <= f < 328:
        k = f-296; F = 1-rampa(k, 22, 32); longe = CO+(CO-mm)*2.6; b_ = mm+(longe-mm)*sai(k/4); feixe(t, mm+(6, 0), b_, f, 62*rampa(k, -1, 2)*F**.7, F); fio = F; onda(tras, mm, f, 296, 520, 14, LUZ, 1., 34); onda(tras, pe, f, 296, 520, 14, LUZ, .24); t.ilumina((mm+CO)/2, LUZ['meio'], 1.1*F, 720); brasas(t, CO, f, 299, 70, 1, 28, LUZ, .6, 1.5); treme = 19*F; zoom = 1.13-.10*sua(k/14); riscar = F; escurece = .45*F
        if k >= 4: estrela(t, CO+(20, -14), f, 300, 420, OURO, 22, 7)
    if f >= 328: brasas(t, (430, 760), f, 322, 46, 1, 60, LUZ, .8, 2.2); brasas(t, (300, 900), f, 340, 26, 1, 46, FOGO, 1.2, 1.6); zoom = 1.03+.10*sua(rampa(f, 340, 372)); zc = (q['cabeca'][0]/W, q['cabeca'][1]/H+.06); g_ = 1-rampa(f, 328, 350); t.ilumina((430, 780), LUZ['meio'], .35*g_, 420)
    if 366 <= f: estrela(t, mD+(0, -34), f, 372, 60, LUZ, 8, 6)
    luzes = t; luzes.focos += tras.focos; chao = CH[1]+30
    bi = poe(None, BE[b[0]], b[1], b[2], b[3], b[4], CO) if b else None; vul = [meio(li[..., 3], MU.mundo(pe, 0.)[0], 0.)]
    if b: vul.append(meio(bi[..., 3], MU.mundo(CO+(b[1], 0), 1.9)[0], 1.9))
    base = FU*(1-escurece); so = sombra(pe, 75, .5)
    if b and not b[0].startswith('voa'): so = np.maximum(so, sombra(CH+(b[1], 6), 170, .5))
    fp = max([z[2] for z in luzes.focos], default=0.); base = MU.lua(base, LP, vul, LUA, .80*(1-.75*min(1, fp)))
    base = base*(1-so[..., None]); antes = base; base = MU.acende(base, luzes.focos, vul, fundo_y); os.environ.get('VER') and Image.fromarray(np.hstack([revela(antes), revela(base), revela(np.repeat(cv2.resize(max((MU.sombra(MU.mundo(z[0], fundo_y(z[0]))*(1, 1, 0)+(0, 0, 3.4 if fundo_y(z[0]) > 1.8 else 2.7), vul) for z in luzes.focos), key=lambda q: q.sum()), (W, H))[..., None], 3, 2))])).save(f'{S}/ver{f}.jpg'); fig = np.zeros((H, W), np.float32)
    if b: frio = .62*rampa(f, 174, 180) if 174 <= f < 206 else 0; cb = corpo(bi[..., :3]*(1-escurece*.7), bi[..., 3], luzes.focos, .8, 40., .7); cb = cb*(1-frio)+(cb.mean(-1, keepdims=True)*GELO['meio']*2.2+GELO['fora']*.10)*frio; base = base*(1-bi[..., 3:])+cb*bi[..., 3:]; fig = np.maximum(fig, bi[..., 3])
    agarrar and b and agarra(tras, bi[..., 3], f, agarrar, 9); base = tras.junta(base)
    # Lia: recebe a cor do poder e um fio de luz na borda virada para o foco
    al = li[..., 3]; cl = corpo(li[..., :3], al, luzes.focos, .6, 14.)
    if luzes.focos: (x, y), co, fo, r = max(luzes.focos, key=lambda z: z[2]); v = np.array([x, y])-pei; v = v/(np.linalg.norm(v)+1e-3)*5; bo = np.clip(al-cv2.warpAffine(al, np.float32([[1, 0, -v[0]], [0, 1, -v[1]]]), (W, H)), 0, 1); cl = cl+bo[..., None]*co*min(1.2, fo)*.75
    if fio: bo = np.clip(al-cv2.erode(al, np.ones((3, 3))), 0, 1); cl = cl+cv2.GaussianBlur(bo, (0, 0), 1.6)[..., None]*LUZ['meio']*1.1*fio
    base = base*(1-al[..., None])+cl*al[..., None]; fig = np.maximum(fig, al); im = t.junta(base)
    G = np.maximum(t.brilho, tras.brilho); so_ = int(CH[1])+22; esp = cv2.remap(G.astype(np.float32), xx+2.5*np.sin(yy*.55+f*.35), 2*so_-yy+(yy-so_)*0, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); im = im+cv2.GaussianBlur(esp, (0, 0), 2.2)*(POCA*.42)[..., None]   # a água devolve o poder de cabeça para baixo
    if riscar: r_ = Tela(W, H); riscos(r_, alvo if f < 296 else (430, 640), f, 26, riscar*.55); im = im+r_.nitido
    for z, p in ((65, alvo), (227, None), (300, CO)): # golpe forte: 3 quadros de impacto
        if z <= f < z+3 and z != 65: im = impacto(im, fig, p if p is not None else (pei[0]+225, pei[1]+60), f-z)
    vi = 1-.34*np.clip(np.hypot((xx-W/2)/W, (yy-H/2)/H*.95)*1.5-.35, 0, 1); im = im*vi[..., None]; im = camera(im, f, treme, zoom, zc); Image.fromarray(revela(im)).save(f'{S}/{f:05d}.jpg', quality=94)
for f in ([int(x) for x in os.environ['QUADROS'].split(',')] if os.environ.get('QUADROS') else range(A, B, PS)): quadro(f)
