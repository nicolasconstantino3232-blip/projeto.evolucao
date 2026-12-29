"""MONTAGEM EM 2K de Lixo Lendário.   python3 monta.py <pasta dos .exr> <pasta de saída> <cena1,cena2> [quadros,soltos]   → saída/luz/NNNNN.png (quadro revelado, pequeno) e saída/fim/NNNNN.jpg (1440x2560 com placas e legenda)
Ordem: imagem firme → ar iluminado → efeitos com profundidade → desfoque de movimento → revelação → quadro do meio (rede) → 2K → impacto, placas, legenda."""
import sys, os, json, math; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQ, AQ+'/../../efeitos']; import numpy as np, cv2, quadro_cinema as qc, quadro_2k as q2, quadro_do_meio as qm, poderes as P, roteiro as RO; from PIL import Image, ImageDraw, ImageFont; from functools import lru_cache
W, H = 1440, 2560; NU = int(os.environ.get('NUCLEOS', 2)); lim, sua, sai = P.lim, P.sua, P.sai; hx3 = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5)); AMB, OURO, VERM, VERDE, AZUL, CREME, VIDRO = (255, 190, 60), (255, 214, 92), (255, 78, 62), (124, 236, 120), (112, 216, 255), (255, 246, 228), (24, 14, 34)
corhex = lambda r, g, b: '#%02x%02x%02x' % tuple(int(255*min(1, (v/max(r, g, b, 1e-4)))**(1/2.2)) for v in (r, g, b))
# ---------- A: luz ----------
def pt(c, p): (x,), (y,), (z,) = c.tela(p); return (float(x), float(y)), float(z)
def cola_fx(im, T, Z=None, z=None):
    """soma uma camada de efeito; z = distância dela: o que está na frente cobre"""
    if T.torto: im = cv2.remap(im.astype(np.float32), T.xx-T.dx, T.yy-T.dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    m = 1. if z is None else (np.clip((Z-z)/.25+.5, 0, 1))[..., None]; a = T.tinta[..., 3:]*m; T.junta(np.zeros_like(im)); return im*(1-a)+T.tinta[..., :3]*m+T.brilho*m*1.6
def luzes_ar(q): return [(x, y, z, corhex(r, g, b), min(f, 700.)/300) for x, y, z, r, g, b, f, n in q['luz'] if not n.startswith(('x_chave', 'x_frente', 'x_3', '3a', '3b', '3c', 'pratica', 'x_bafo', 'x_brasa'))]
def fx(im, Z, c, q, i):
    n, t, F = q['cena'], q['t'], q['fx']; f = i; p = c.p; s = c.W/360
    if n == 'cidade': # sol entre os prédios, poeira dourada, pétalas
        (x, y), z = pt(c, c.p+np.array((.02, 1., .135))*900); (xa, ya), za = pt(c, c.p+np.array((.02, -1., .135))*900); im = qc.raios(im, Z, (x, y), '#ffb060', .22, 160.) if z > 0 else im
        im = qc.particulas(im, Z, c, t, 'poeira', 260, ((p[0]-9, p[1]-24, max(0, p[2]-6)), (p[0]+9, p[1]+9, p[2]+7)), '#ffd8a0', .6, 4.)
        if t > 5.2: im = qc.particulas(im, Z, c, t, 'petala', 160, ((-6, p[1]-12, .1), (6, p[1]+14, 7)), '#ffc860', 1., 3., 4); im = qc.particulas(im, Z, c, t, 'petala', 110, ((-6, p[1]-12, .1), (6, p[1]+14, 7)), '#ff7a8a', 1., 3., 9)
        return im
    im = qc.particulas(im, Z, c, t, 'poeira', 280, ((-5, -4, 0), (5, 16, 6)), '#ffd8a0', .75, 3.) if n != 'porta' else qc.particulas(im, Z, c, t, 'poeira', 200, ((-7.5, 2, 0), (-1.5, 8, 3.2)), '#ffe0b0', .7, 2.)
    if q.get('modo') != 'sol' and n not in ('porta',): im = qc.particulas(im, Z, c, t, 'brasa', 80, ((-5, -2, 0), (5, 14, 6)), '#ff8a30', .9, 3., 4)
    if n == 'dragao':
        (bx, by), bz = pt(c, F['boca']); r_ = F['ruge']
        if r_ > .05: # rugido: o ar entorta em anéis e saem brasas da boca
            T = P.Tela(c.W, c.H); [T.entorta((bx, by), (20+((t*2.6+k/3) % 1)*260)*s, 9*s, 5*s*r_*(1-((t*2.6+k/3) % 1))) for k in range(3)]; T.soma(np.exp(-((T.xx-bx)**2+(T.yy-by)**2)/(5.5*s)**2).astype(np.float32), P.FOGO['meio'], .55*r_); [P.brasas(T, (bx, by), f, i_, 9, .55, 24) for i_ in range(q['i0']+6, q['i0']+38, 5) if i_ <= f < i_+24]; im = cola_fx(im, T, Z, bz-.4)
        if q.get('espada') and 1.95 < t < 2.75: # rastro da lâmina
            L = [e for e in q['espada'] if t-.20 <= e[0] <= t+1e-6]
            if len(L) > 1:
                T = P.Tela(c.W, c.H); A = [(pt(c, a)[0], pt(c, b)[0]) for _, a, b in L]
                for k in range(len(A)-1): u = (k+1)/len(A); T.soma(T.mascara([[A[k][0], A[k][1], A[k+1][1], A[k+1][0]]]), P.LUZ['meio'], .55*u*u)
                im = cola_fx(im, T, Z, pt(c, L[-1][1])[1]-.3)
    if F.get('hit') and n == 'dragao':
        (x, y), z = pt(c, F['hit']); ini = q['i0']+75; T = P.Tela(c.W, c.H); P.explosao(T, (x, y), f, ini, 62, 20); P.brasas(T, (x, y), f, ini, 46, 1.5); P.onda(T, (x, y), f, ini, 300, 12); im = cola_fx(im, T)
    if n == 'pose': # brilho de estrela na ponta da espada
        (x, y), z = pt(c, F['ponta']); T = P.Tela(c.W, c.H); u = max(math.exp(-((t-k)/.16)**2) for k in (.62, 2.0, 3.5)); r = 40*s*u
        if u > .05:
            for a in (0, np.pi/2): dx, dy = math.cos(a), math.sin(a); T.soma(T.mascara([[(x+dx*r*1.5, y+dy*r*1.5), (x-dy*r*.07, y+dx*r*.07), (x-dx*r*1.5, y-dy*r*1.5), (x+dy*r*.07, y-dx*r*.07)]]), P.LUZ['nucleo'], 1.4*u)
            im = cola_fx(im, T)
    return im
def dados_cena(D, n):
    L = RO.lista(n); J = {}; i0 = L[0][0]
    for i, t, faz, pl in L:
        if faz: a = f'{D}/{i:05d}.json'; J[i] = dict(json.load(open(a)), i0=i0) if os.path.exists(a) else None
    esp = [(q['t'], *q['fx']['espada']) for q in J.values() if q and q['fx'].get('espada')]; [q.update(espada=esp) for q in J.values() if q and esp]; return L, J
def luz(D, S, n, so=None):
    os.makedirs(S+'/luz', exist_ok=True); L, J = dados_cena(D, n); K = [(i, pl) for i, t, faz, pl in L if faz and J[i]]; ant = None; pa = None
    for k, (i, pl) in enumerate(K):
        o = f'{S}/luz/{i:05d}.png'
        if so and not any(0 <= x-i <= 8 for x in so) and i not in so: ant = None; continue
        if pl != pa: ant = None; pa = pl
        q = J[i]; im, Z = qc.le(f'{D}/{i:05d}.exr'); c = qc.Cam(q['M'], q['mm'], q['W'], q['H']); im = qc.firme(im, Z, c, ant); ant = (im, Z, c); im = qc.ar_iluminado(im, Z, c, luzes_ar(q), .0042); im = fx(im, Z, c, q, i)
        v = next((K[j][0] for j in (k+1, k-1) if 0 <= j < len(K) and K[j][1] == pl), None)
        if v: b = J[v]; ob = .5/abs(v-i); bo = q['fx'].get('corpo'); co = [(np.array(bo['p'])+(0, 0, z_), np.array(bo['p'])+(0, 0, z_)+np.array(bo['v'])/30*abs(v-i)*(1 if v > i else -1), .75) for z_ in (.35, 1.05)] if bo else (); im = qc.movimento(im, Z, c, qc.Cam(b['M'], b['mm'], b['W'], b['H']), co, ob, 9, 26.)
        cv2.imwrite(o, (qc.revela(im, grao=0, aberra=0)[..., ::-1]*65535+.5).astype(np.uint16))
# ---------- B: placas, legenda, impacto ----------
@lru_cache(None)
def fonte(t, g='Black'): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{g}.otf', int(t))
class Camada:
    def __init__(s): s.im = Image.new('RGBA', (W, H)); s.d = ImageDraw.Draw(s.im); s.nada = True
    def texto(s, x, y, tx, tam, cor=(255, 255, 255), a=1., anc='mm', g='Black', cont=0, cc=(22, 10, 26)):
        if a > .01: s.nada = False; s.d.text((x, y), tx, font=fonte(tam, g), fill=cor+(int(255*lim(a)),), anchor=anc, stroke_width=int(cont), stroke_fill=cc+(int(255*lim(a)),))
    def caixa(s, x0, y0, x1, y1, r=28, cor=VIDRO, a=.78, borda=None, l=5):
        if x1-x0 > 2 and y1-y0 > 2: s.nada = False; s.d.rounded_rectangle((x0, y0, x1, y1), min(r, (y1-y0)/2, (x1-x0)/2), fill=cor+(int(255*lim(a)),), outline=borda+(int(255*lim(a*1.2)),) if borda else None, width=l)
    def junta(s, im, sombra=.5):
        if s.nada: return im
        b = s.im.getbbox(); m = 60; x0, y0, x1, y1 = max(0, b[0]-m), max(0, b[1]-m), min(W, b[2]+m), min(H, b[3]+m); c = np.asarray(s.im.crop((x0, y0, x1, y1)), np.float32)/255; a = c[..., 3:]; k = im[y0:y1, x0:x1]; g = cv2.resize(cv2.GaussianBlur(cv2.resize(a[..., 0], None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 5), (x1-x0, y1-y0))[..., None]; k = k*(1-g*sombra); im[y0:y1, x0:x1] = k*(1-a)+c[..., :3]*a; return im
larg = lambda t, tam, g='Black': fonte(tam, g).getlength(t)
def cartoes():
    C = []
    for k, quem, ini in RO.FALAS:
        T = RO.TEMPOS[k]; pal = T['p']; j = 0; B = []
        for seg in RO.TX[k].split('|'): L = []; [L.append((w, ini+pal[j+m][1])) for m, w in enumerate(seg.split())]; j += len(seg.split()); B.append(L)
        assert j == len(pal), (k, j, len(pal))
        for m, L in enumerate(B): C.append((L[0][1]-.06, B[m+1][0][1]-.06 if m+1 < len(B) else ini+T['dur']+.35, L))
    return C
CART = cartoes()
def legenda(C, t, y=1990, tam=104):
    for a, b, L in CART:
        if not a <= t < b: continue
        dentro = False; E = []
        for w, s in L: am = '*' in w or dentro; E.append((w.replace('*', ''), s, am)); dentro = (not dentro) if w.count('*') == 1 else dentro
        tm = tam; esp = larg(' ', tm)
        while sum(larg(w, tm) for w, _, _ in E)+esp*(len(E)-1) > 1260: tm -= 4; esp = larg(' ', tm)
        x = W/2-(sum(larg(w, tm) for w, _, _ in E)+esp*(len(E)-1))/2; sa = lim((b-t)/.10)
        for w, s, am in E:
            u = lim((t-s+.06)/.11)
            if u > 0: q = 1+.16*math.sin(math.pi*u) if u < 1 else 1.; C.texto(x+larg(w, tm)/2, y+(1-u)**2*26, w, tm*q, AMB if am else (255, 255, 255), u*sa, 'mm', 'Black', 13)
            x += larg(w, tm)+esp
def quica(u): u = lim(u); return 1-math.exp(-5.5*u)*math.cos(8*u)*(1-u)
def aovivo(C, t, a, gente): # selo de transmissão
    C.caixa(70, 236, 70+236, 236+78, 20, (214, 34, 44), .96*a); C.d.ellipse((92, 261, 120, 289), fill=(255, 255, 255, int(255*a*(.55+.45*math.sin(t*6))))); C.texto(208, 276, 'AO VIVO', 40, a=a); C.caixa(322, 236, 322+larg(gente, 40, 'Bold')+48, 314, 20, (18, 10, 24), .62*a); C.texto(346, 276, gente, 40, a=a, anc='lm', g='Bold')
def chefe(C, u, nome, nv, vida, dano=0., some=0.): # barra do chefão
    a = 1-some; w = 1120*sua(u/.6); x0 = W/2-w/2; y = 420; C.texto(W/2, y-74, nome, 74, CREME, sua((u-.3)/.4)*a, 'mm', 'Black', 9); C.caixa(x0-8, y-16, x0+w+8, y+36, 26, (20, 8, 16), .86*a, (255, 226, 170), 5)
    if dano > vida: C.caixa(x0, y-8, x0+w*dano, y+28, 18, (255, 240, 200), a)
    if vida > .004: C.caixa(x0, y-8, x0+w*vida, y+28, 18, (226, 44, 44), a)
    C.caixa(W/2-92, y+50, W/2+92, y+108, 18, (255, 190, 60), .96*a*sua((u-.4)/.4)); C.texto(W/2, y+79, nv, 42, (52, 22, 8), a*sua((u-.4)/.4))
def nome(C, u, s, tx, sub, cor, x=92, y=1560): # quem é: nome, risco, título
    a = sua(u/.35)*(1-s); dx = -(1-sua(u/.4))*120; C.texto(x+dx, y, tx, 150, a=a, anc='lm', cont=13); C.caixa(x+dx, y+88, x+dx+max(8, larg(tx, 150)*sua((u-.15)/.5)), y+102, 7, cor, a); C.texto(x+dx, y+152, sub, 66, cor, a*sua((u-.3)/.3), 'lm', 'Black', 9)
def ganho(C, u, tx, x, y, cor, tam=92): # número que pula e sobe
    if 0 < u < 1: C.texto(x, y-150*sai(u), tx, tam*(.6+.4*quica(u*2.2)), cor, lim((1-u)/.3), 'mm', 'Black', 11)
def placas(im, n, t, tf):
    C = Camada()
    if n == 'cidade' and t > 5.2: aovivo(C, t, sua((t-5.2)/.2), '2,3 mi assistindo')
    if n == 'dragao':
        aovivo(C, t, 1., '2,3 mi assistindo'); d = lim((t-2.52)/.16); v = 1-sai(d) if t > 2.52 else 1.; chefe(C, lim((t-.15)/.8), 'DRAGÃO DE BRASA', 'NV 40', v, 1-sua((t-2.8)/.4), sua((t-3.3)/.25)); ganho(C, (t-2.56)/.85, '99.999', 860, 1010, (255, 236, 120), 170)
    if n == 'pose': aovivo(C, t, 1., '4,1 mi assistindo'); nome(C, (t-.45)/1., sua((t-3.2)/.25), 'VALENTE', 'HERÓI Nº 1  ·  NÍVEL 87', OURO); [ganho(C, (t-a)/1.1, tx, x, y, OURO, 88) for a, tx, x, y in ((.9, '+50.000', 1080, 900), (1.9, '+80.000', 1130, 1180), (2.9, '+120.000', 1060, 760))]
    if n == 'porta': nome(C, (t-2.1)/1., sua((t-4.35)/.25), 'NINA', 'FAXINEIRA  ·  NÍVEL 0', AZUL, y=1640)
    legenda(C, tf); return C.junta(im)
def impacto2k(im, x, y, passo, i): # o quadro de impacto: duas cores, raios saindo do golpe
    p = cv2.resize(im, (360, 640), interpolation=cv2.INTER_AREA); l = p.mean(-1); m = cv2.GaussianBlur((l < np.quantile(l, .42)).astype(np.float32), (0, 0), 1.); o = P.impacto((p**2.2).astype(np.float32), m, (x*360, y*640), passo); return np.clip(cv2.resize(o.astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC), 0, 1)**(1/2.2)
def fim(S, n, i, t, faz, viz, D):
    g = lambda j: cv2.imread(f'{S}/luz/{j:05d}.png', -1)[..., ::-1].astype(np.float32)/65535; im = g(i) if faz else qm.meio(g(viz[0]), g(viz[1]), (i-viz[0])/(viz[1]-viz[0]), NU); im = q2.em_2k(im, sem=i, nucleos=NU)
    if n == 'dragao' and 0 <= i-(RO.CENAS['dragao'][0]*30+75) < 3:
        q = json.load(open(f'{D}/{i:05d}.json')); c = qc.Cam(q['M'], q['mm'], q['W'], q['H']); (x, y), z = pt(c, q['fx']['hit']); im = impacto2k(im, x/c.W, y/c.H, int(i-(RO.CENAS['dragao'][0]*30+75)), i)
    im = placas(im, n, t, i/30); cv2.imwrite(f'{S}/fim/{i:05d}.jpg', (im[..., ::-1]*255+.5).astype(np.uint8), [1, 95])
if __name__ == '__main__':
    D, S = sys.argv[1:3]; SO = [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None; os.makedirs(S+'/fim', exist_ok=True)
    for n in sys.argv[3].split(','):
        luz(D, S, n, SO); L, J = dados_cena(D, n); R = [i for i, t, faz, pl in L if faz]
        for i, t, faz, pl in L:
            if (SO and i not in SO) or (not SO and os.path.exists(f'{S}/fim/{i:05d}.jpg')): continue
            fim(S, n, i, t, faz, None if faz else (max(r for r in R if r < i), min(r for r in R if r > i)), D)
        print('CENA', n, flush=True)
