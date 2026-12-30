"""O QUE É DESENHADO POR CIMA: legenda com palavra dourada, barra de vida, relógio, placa do bicho, chama em línguas, faísca, estrela, poeira, bolha e espuma.
Tudo em 1440x2560. T = Tela(); T.legenda(...); im = T.junta(im). Cores em sRGB 0..1; luz (soma) e tinta (cobre) ficam separadas."""
import os, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1440, 2560; AQ = os.path.dirname(os.path.abspath(__file__)); FT = os.path.join(AQ, '..', '..', 'assets', 'fontes'); _F = {}
hx = lambda c: np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], np.float32)/255; lim = lambda x, a=0., b=1.: max(a, min(b, x)); sua = lambda t: (lambda t: t*t*(3-2*t))(lim(t)); mix = lambda a, b, t: a+(b-a)*t
def fonte(t, g='800ExtraBold'):
    k = (int(t), g)
    if k not in _F: _F[k] = ImageFont.truetype(f'{FT}/RobotoCondensed_{g}.ttf' if g[0].isdigit() else f'/usr/share/fonts/opentype/inter/InterDisplay-{g}.otf', int(t))
    return _F[k]
def larg(t, tam, g='800ExtraBold'): return fonte(tam, g).getlength(t)
def _ruido(n, s, semente):
    g = np.random.default_rng(semente).standard_normal((n, n)); fx = np.fft.fftfreq(n); r = np.fft.ifft2(np.fft.fft2(g)*np.exp(-2*np.pi**2*s*s*(fx[None]**2+fx[:, None]**2))).real; return (r/r.std()).astype(np.float32)
RU = {}
def ru(s): # textura de ruído que emenda nas bordas
    if s not in RU: RU[s] = _ruido(512, s, int(s*10))
    return RU[s]
def le(tex, u, v): return cv2.remap(tex, (u % 1*512).astype(np.float32), (v % 1*512).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
YY, XX = np.mgrid[0:H//2, 0:W//2].astype(np.float32)*2+1
FOGO = ('#a3221a', '#e2501a', '#ff9420', '#ffd04a', '#fff4cc')
class Tela:
    def __init__(s): s.t = np.zeros((H, W, 4), np.float32); s.luz = np.zeros((H//2, W//2, 3), np.float32); s.topo = Image.new('RGBA', (W, H), (0, 0, 0, 0)); s.usa = s.usal = s.usat = False
    # ---------- formas ----------
    def cobre(s, m, cor, a=1.):
        """m = máscara 0..1 (H, W); pinta por cima"""
        m = (m*a)[..., None]; s.t[..., :3] = s.t[..., :3]*(1-m)+np.asarray(cor, np.float32)*m; s.t[..., 3:] = s.t[..., 3:]*(1-m)+m; s.usa = True
    def poli(s, P, cor, a=1., borra=0.):
        """polígono de borda lisa; só mexe na região dele"""
        P = np.asarray(P, np.float32); m0 = np.floor(P.min(0)-6-borra*3).astype(int); m1 = np.ceil(P.max(0)+6+borra*3).astype(int); x0, y0 = max(0, m0[0]), max(0, m0[1]); x1, y1 = min(W, m1[0]), min(H, m1[1])
        if x1-x0 < 2 or y1-y0 < 2: return
        m = np.zeros((y1-y0, x1-x0), np.uint8); cv2.fillPoly(m, [np.round((P-[x0, y0])*16).astype(np.int32)], 255, cv2.LINE_AA, 4); m = m.astype(np.float32)/255; m = cv2.GaussianBlur(m, (0, 0), borra) if borra else m; m = (m*a)[..., None]; R = s.t[y0:y1, x0:x1]; R[..., :3] = R[..., :3]*(1-m)+hx(cor)*m if isinstance(cor, str) else R[..., :3]*(1-m)+np.asarray(cor, np.float32)*m; R[..., 3:] = R[..., 3:]*(1-m)+m; s.usa = True
    def bola(s, x, y, r, cor, a=1., rx=None, ang=0., borra=0.): t = np.linspace(0, 2*np.pi, max(12, int(r*.8)+8))[:-1]; c, d = math.cos(ang), math.sin(ang); px, py = np.cos(t)*(rx or r), np.sin(t)*r; s.poli(np.stack([x+px*c-py*d, y+px*d+py*c], 1), cor, a, borra)
    def risco(s, a, b, w, cor, al=1.): # losango comprido: ponta fina, meio grosso
        a, b = np.array(a, float), np.array(b, float); d = b-a; L = max(1e-3, np.hypot(*d)); n = np.array([-d[1], d[0]])/L*w/2; s.poli([a, a+d*.62+n, b, a+d*.62-n], cor, al)
    def claro(s, x, y, r, cor, f=1.):
        """clarão em volta de quem brilha"""
        d2 = ((XX-x)**2+(YY-y)**2)/(r*r); s.luz += np.exp(-d2*2.2)[..., None]*hx(cor)*f; s.usal = True
    # ---------- fogo ----------
    def _camadas(s, F, cores=FOGO, cortes=(.0, .22, .44, .66, .86), a=1.):
        F = cv2.resize(np.clip(F, -.35, 1.4), (W, H), interpolation=cv2.INTER_CUBIC)
        for c, k in zip(cores, cortes): s.cobre(np.clip((F-k)/.045, 0, 1), hx(c), a)
    def chama(s, x, y, alt, w, f, semente=0, incl=0., forca=1., cores=FOGO):
        """fogueira ou tocha: línguas que sobem, se soltam e somem. (x, y) = pé da chama"""
        t = f/30; u = (y-YY)/alt; c = x+incl*alt*np.clip(u, 0, 2)**1.5; v = (XX-c)/w; R = ru(14); n = le(R, v*.16+semente*.37, -u*.42+t*1.05+semente*.11)+.55*le(ru(7), v*.24+semente*.7, -u*.62+t*1.75); lar = np.clip(1-np.maximum(u, 0)*.80, .05, 1)*np.clip((u+.16)/.20, 0, 1)
        F = (1-np.abs(v+.20*n*np.clip(u, 0, 1))/np.maximum(lar, .05))*.95-.10+.30*n*np.clip(u+.25, 0, 1)-.62*np.clip(u-.45, 0, 2)-1.2*np.clip(np.abs(v)-1.1, 0, 5); F = np.where((u < -.18) | (u > 1.7), -1, F); s._camadas((F*forca).astype(np.float32), cores); s.claro(x, y-alt*.4, alt*1.5, '#ff8a2c', .30*forca)
    def jato(s, a, b, w0, w1, f, avanca=1., fim=1., forca=1., cores=FOGO, semente=0):
        """sopro de fogo de a até b (pixels). avanca 0..1 = até onde a frente chegou; fim < 1 = a cauda já saiu da boca"""
        a, b = np.array(a, float), np.array(b, float); d = b-a; L = np.hypot(*d); d /= L; X, Y = XX-a[0], YY-a[1]; u = (X*d[0]+Y*d[1])/L; v = -X*d[1]+Y*d[0]; t = f/30; lw = np.maximum(w0+(w1-w0)*np.clip(u, 0, 1.4)**.80, 4); vv = v/lw
        n = le(ru(14), u*L/1500-t*1.7+semente, vv*.13+.3)+.6*le(ru(7), u*L/1100-t*2.6, vv*.22+semente*.4); F = 1.02-np.abs(vv+.10*n)*1.05+.27*n; F -= 2.4*np.clip((u-avanca+.10+.07*n)/.16, 0, 3); F -= 3.*np.clip((1-fim-u+.05*n)/.12, 0, 3); F = np.where(u < -.02, -1, F)-np.clip(-u, 0, 1)*20; s._camadas((F*forca).astype(np.float32), cores, (.0, .20, .40, .60, .80))
        for k in (.25, .6, .95):
            if 1-fim < k < avanca+.1: p = a+d*L*k; s.claro(*p, 380+w1*k, '#ff7a20', .16*forca)
    # ---------- pancada, faísca, poeira ----------
    def estrela(s, x, y, r, f, n=9, cor='#fffbe6', fora='#ffc23c'):
        g = np.random.default_rng(int(x+y)); a0 = g.uniform(0, 6.28)
        for c, k in ((fora, 1.), (cor, .66)):
            P = []
            for i in range(n*2): a = a0+i*math.pi/n; q = r*k*(g.uniform(.75, 1.25) if i % 2 == 0 else .20); P.append((x+math.cos(a)*q, y+math.sin(a)*q))
            s.poli(P, c); g = np.random.default_rng(int(x+y)); g.uniform(0, 6.28)
        s.claro(x, y, r*1.6, '#ffe6a0', .5)
    def faiscas(s, x, y, idade, n=16, forca=1., semente=0, cor=('#fffbe0', '#ffd257', '#ff8a2a'), queda=1., abre=6.283, rumo=0.):
        """riscos que saem do contato, freiam e caem; idade em segundos"""
        g = np.random.default_rng(semente+7)
        for i in range(n):
            a = rumo+g.uniform(-.5, .5)*abre; v = g.uniform(500, 1500)*forca; vida = g.uniform(.22, .55)
            if idade > vida: g.uniform(size=2); continue
            q = lambda t: np.array([x+math.cos(a)*v*(1-math.exp(-4*t))/4, y+math.sin(a)*v*(1-math.exp(-4*t))/4+queda*900*t*t]); e = idade/vida; w = g.uniform(7, 15)*(1-e); s.risco(q(max(0, idade-.055)), q(idade+.01), w, cor[int(g.integers(len(cor)))])
    def brasas(s, f, n=26, semente=0, cor=('#ffd257', '#ff8a2a', '#ff5a1c'), area=(0, 0, W, H), a=1.):
        g = np.random.default_rng(semente)
        for i in range(n):
            v = g.uniform(130, 330); x0, y0, x1, y1 = area; q = g.uniform(0, 1); y = y1-((f/30*v+q*(y1-y0)) % (y1-y0)); x = x0+g.uniform(0, 1)*(x1-x0)+46*math.sin(f/30*g.uniform(1.4, 3)+i); r = g.uniform(4, 11); an = f*.2+i; c = cor[i % len(cor)]; P = [(x+math.cos(an+k*1.571)*r*(1 if k % 2 else .55), y+math.sin(an+k*1.571)*r*(1 if k % 2 else .55)) for k in range(4)]; s.poli(P, c, a*(.6+.4*math.sin(f*.5+i)))
    def poeira(s, x, y, idade, n=9, r=70., semente=0, cor=('#8a6a5a', '#b39078', '#d9bb98'), dur=.8, abre=1.):
        """nuvem de pé batendo: bolotas em três tons que incham, sobem e se desfazem em buracos"""
        g = np.random.default_rng(semente+3); e = idade/dur
        if not 0 <= e < 1: return
        B = [(x+(g.uniform(-1, 1))*r*2.2*abre*(1-math.exp(-3*e))*1.4, y-g.uniform(.1, 1)*r*(.5+1.5*e), r*g.uniform(.45, 1.)*(.45+.9*(1-math.exp(-5*e)))*(1-sua((e-.45)/.55)*g.uniform(.6, 1.))) for _ in range(n)]
        for c, dx, dy, k in ((cor[0], 0, 0, 1.), (cor[1], -.10, -.13, .82), (cor[2], -.20, -.28, .50)): [s.bola(a+dx*q, b+dy*q, max(1, q*k), c, .94*(1-sua((e-.7)/.3))) for a, b, q in B if q > 2]
    def espuma(s, x, y, r, semente=0, n=14, a=1.):
        """monte de espuma: bolotas brancas com sombra lilás embaixo e brilho em cima"""
        g = np.random.default_rng(semente+11); B = sorted([(x+g.normal(0, .55)*r, y+g.normal(0, .34)*r, r*g.uniform(.26, .52)) for _ in range(n)], key=lambda b: b[1])
        for bx, by, q in B: s.bola(bx, by, q+4, '#6a68a8', a)
        for bx, by, q in B: s.bola(bx, by, q, '#c9cdf0', a); s.bola(bx-q*.10, by-q*.14, q*.82, '#f6f7ff', a)
        for bx, by, q in B[::2]: s.bola(bx-q*.34, by-q*.42, q*.16, '#ffffff', a)
    def bolha(s, x, y, r, f=0, a=1., vento=0.):
        """bolha de sabão: miolo quase vazio, aro de arco-íris fino, janela de luz em cima e embaixo"""
        ax = 1+.05*math.sin(f*.33+x); t = np.linspace(0, 2*np.pi, 90); m = np.stack([np.cos(t)*r*ax, np.sin(t)*r/ax], 1); s.poli(m+[x, y], '#cfe6ff', .16*a)
        for i, c in enumerate(('#ffffff', '#ff9ed0', '#ffe28a', '#8af0d8', '#9ac0ff')):
            k = 1-.022*i; k2 = k-.030-.018*math.sin(i*1.7+f*.05); s.poli(np.concatenate([m*k, (m*k2)[::-1]])+[x, y], c, (.95, .55, .50, .50, .50)[i]*a)
        for a0, a1, k, w in ((3.5, 4.5, .80, .10), (.5, .95, .82, .06)): q = np.linspace(a0, a1, 16); s.poli(np.concatenate([np.stack([np.cos(q), np.sin(q)], 1)*r*k, (np.stack([np.cos(q), np.sin(q)], 1)*r*(k-w*np.sin(np.linspace(0, np.pi, 16))[:, None]))[::-1]])+[x, y], '#ffffff', .95*a)
    def aro(s, x, y, r, w, cor='#fff6d8', a=1., achata=1.):
        t = np.linspace(0, 2*np.pi, 120); g = np.sin(t*3+x)*.4+np.sin(t*7)*.25; e = np.stack([np.cos(t), np.sin(t)*achata], 1); s.poli(np.concatenate([e*(r+w*(.6+.3*g))[:, None], (e*(r-w*(.6-.2*g))[:, None])[::-1]])+[x, y], cor, a)
    def velocidade(s, f, cx=W/2, cy=H*.42, n=34, a=.8, cor='#ffffff', livre=620):
        g = np.random.default_rng(f//2)
        for _ in range(n): an = g.uniform(0, 6.283); r0 = livre*g.uniform(1., 1.7); r1 = 2200; w = g.uniform(5, 20); d = np.array([math.cos(an), math.sin(an)*1.35]); m = np.array([-d[1], d[0]]); c = np.array([cx, cy]); s.poli([c+d*r0, c+d*r1+m*w, c+d*r1-m*w], cor, a)
    # ---------- texto ----------
    def texto(s, x, y, t, tam, cor, a=1., anc='mm', g='800ExtraBold', cont=10, tinta=(16, 9, 14), brilho=False):
        if a <= .01: return
        f = fonte(tam, g); c = tuple(int(v*255) for v in hx(cor)) if isinstance(cor, str) else tuple(cor); l = f.getlength(t); P = 40; im = Image.new('RGBA', (int(l)+2*P+20, int(tam*1.5)+2*P), (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = (P+10, P+tam*.62); so = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(so).text((q[0], q[1]+tam*.05), t, font=f, fill=(0, 0, 0, 170), anchor='lm', stroke_width=int(cont*1.1)); im = Image.alpha_composite(im, so.filter(ImageFilter.GaussianBlur(tam*.045))); d = ImageDraw.Draw(im)
        d.text(q, t, font=f, fill=(*tinta, 255), anchor='lm', stroke_width=int(cont), stroke_fill=(*tinta, 255))
        if brilho: # palavra dourada: clara em cima, âmbar embaixo
            m = Image.new('L', im.size, 0); ImageDraw.Draw(m).text(q, t, font=f, fill=255, anchor='lm'); yy = np.clip((np.arange(im.size[1])-(q[1]-tam*.36))/(tam*.72), 0, 1)[:, None, None]; gr = np.broadcast_to((hx('#ffdc62')*(1-yy)+hx('#e8a11c')*yy)*255, (im.size[1], im.size[0], 3)); im.paste(Image.fromarray(gr.astype('uint8')), (0, 0), m)
        else: d.text(q, t, font=f, fill=(*c, 255), anchor='lm')
        if a < .99: im.putalpha(im.getchannel('A').point(lambda v: int(v*a)))
        ox = {'l': 0, 'm': l/2, 'r': l}[anc[0]]; s.topo.alpha_composite(im, (max(0, int(x-ox-q[0])), max(0, int(y-q[1])))) if x-ox-q[0] < W and y-q[1] < H else None; s.usat = True
    def legenda(s, L, t, y=1370, tam=106):
        """L = [(início, fim, [(palavra, segundo em que é dita, dourada?)])]: a palavra entra quando é falada, com um pulinho"""
        for a, b, P in L:
            if not a <= t < b: continue
            tm = tam; esp = larg(' ', tm)*1.05
            while sum(larg(w, tm) for w, _, _ in P)+esp*(len(P)-1) > 1280: tm -= 4; esp = larg(' ', tm)*1.05
            x = W/2-(sum(larg(w, tm) for w, _, _ in P)+esp*(len(P)-1))/2; some = lim((b-t)/.07)
            for w, q, am in P: u = lim((t-q+.05)/.10); l = larg(w, tm); u > 0 and s.texto(x+l/2, y+(1-u)*16, w, tm*(1+.07*math.sin(math.pi*u)), am if isinstance(am, str) else '#ffffff', u*some, brilho=am == 1, cont=tm*.095); x += l+esp
    def caixa(s, x0, y0, x1, y1, r, cor, a=1., borda=None, bw=5):
        q = 2; w, h = int(x1-x0+bw*4), int(y1-y0+bw*4); im = Image.new('RGBA', (w*q, h*q), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = tuple(int(v*255) for v in hx(cor)) if isinstance(cor, str) else cor; e = bw*2*q; d.rounded_rectangle((e, e, (w*q-e), (h*q-e)), r*q, fill=(*c, int(255*a)), outline=(*(int(v*255) for v in hx(borda)), int(255*min(1, a*1.2))) if borda else None, width=bw*q if borda else 0); im = im.resize((w, h), Image.LANCZOS); px, py = int(x0-bw*2), int(y0-bw*2)
        if px > -w and py > -h: s.topo.alpha_composite(im.crop((max(0, -px), max(0, -py), w, h)), (max(0, px), max(0, py))); s.usat = True
    def hud(s, nivel, vida, folego, a=1., x=128, y=392, dano=None, treme=0.):
        """canto de cima: círculo com o nível, barra de vida e de fôlego"""
        if a <= .01: return
        x += treme; s.caixa(x+18, y-46, x+330, y+46, 20, '#151428', .80*a, '#3b3a5c', 3); s.caixa(x-54, y-54, x+54, y+54, 54, '#1b1c38', .97*a, '#e8b84a', 6); s.texto(x, y-3, str(nivel), 66, '#ffffff', a, g='800ExtraBold', cont=3)
        for j, (v, c, c2) in enumerate(((vida, '#e8485a', '#ff8a94'), (folego, '#46a6e8', '#9adcff'))):
            yy = y-21+j*40; s.caixa(x+92, yy-13, x+316, yy+13, 8, '#07070f', .95*a); w = 218*lim(v)
            if j == 0 and dano is not None and dano > v: s.caixa(x+95, yy-10, x+95+218*lim(dano), yy+10, 6, '#fff0d0', a)
            if w > 6: s.caixa(x+95, yy-10, x+95+w, yy+10, 6, c, a); s.caixa(x+97, yy-9, x+93+w, yy-3, 3, c2, .9*a)
            if j == 0: s.texto(x+74, yy-2, '♥', 34, c, a, g='Black', cont=2) if False else s._coracao(x+76, yy, 12, c, a)
            else: s._gota(x+76, yy, 12, c, a)
    def _forma(s, P, cor, a):
        P = np.array(P); m0 = P.min(0)-4; q = 4; im = Image.new('RGBA', tuple(((P.max(0)-m0+8)*q).astype(int)), (0, 0, 0, 0)); ImageDraw.Draw(im).polygon([tuple(p) for p in (P-m0)*q], fill=(*(int(v*255) for v in hx(cor)), int(255*a))); im = im.resize((im.size[0]//q, im.size[1]//q), Image.LANCZOS); s.topo.alpha_composite(im, (int(m0[0]), int(m0[1]))); s.usat = True
    def _coracao(s, x, y, r, cor, a=1.): t = np.linspace(0, 6.283, 40); s._forma(np.stack([x+16*np.sin(t)**3*r/16, y-(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))*r/16], 1), cor, a)
    def _gota(s, x, y, r, cor, a=1.): t = np.linspace(-2.5, 2.5+3.283, 30); P = [(x, y-r*1.25)]+[(x+math.cos(q)*r*.75, y+r*.30+math.sin(q)*r*.75) for q in np.linspace(-.55, 3.69, 24)]; s._forma(P, cor, a)
    def bicho(s, x, y, nivel, nome, vida, a=1., alvo=None, dano=None):
        """placa do bicho com fio até ele"""
        if a <= .01: return
        l = larg(nome, 58, 'SemiBold'); w = l+250
        if alvo: s.poli([(x-3, y+50), (x+3, y+50), (alvo[0]+2, alvo[1]), (alvo[0]-2, alvo[1])], '#8af0b0', .8*a); s.aro(*alvo, 26, 5, '#8af0b0', .9*a, .6)
        s.caixa(x-w/2, y-62, x+w/2, y+58, 20, '#12142a', .88*a, '#4a4c74', 3); s.caixa(x-w/2+26, y-44, x-w/2+166, y+12, 14, '#f0c04c', a); s.texto(x-w/2+96, y-17, f'Nv. {nivel}', 46, '#2a1a10', a, g='800ExtraBold', cont=0); s.texto(x-w/2+190, y-18, nome, 58, '#ffffff', a, 'lm', g='SemiBold', cont=0); s.caixa(x-w/2+26, y+24, x+w/2-26, y+42, 9, '#07070f', a); ww = (w-56)*lim(vida); dano and s.caixa(x-w/2+28, y+26, x-w/2+28+(w-56)*lim(dano), y+40, 7, '#fff0d0', a); ww > 8 and s.caixa(x-w/2+28, y+26, x-w/2+28+ww, y+40, 7, '#f0703a', a)
    def relogio(s, seg, a=1., x=W/2, y=430, tam=170, alerta=False, pulo=0., rotulo=''):
        if a <= .01: return
        t = f'{int(seg)//60:02d}:{int(seg)%60:02d}'; tm = tam*(1+.12*pulo); w = larg('00:00', tm)+110; s.caixa(x-w/2, y-tm*.62, x+w/2, y+tm*.62, 30, '#3a0d1a' if alerta else '#12142a', .86*a, '#ff5a5a' if alerta else '#e8b84a', 6); s.texto(x, y-4, t, tm, '#ff8a7a' if alerta else '#ffffff', a, cont=4); rotulo and s.texto(x, y-tm*.62-46, rotulo, 58, '#ffdc62', a, cont=7)
    # ---------- junta ----------
    def junta(s, im):
        if s.usal: im = im+cv2.resize(s.luz, (W, H), interpolation=cv2.INTER_LINEAR)*(1.05-np.clip(im, 0, 1)*.6)
        if s.usa: im = im*(1-s.t[..., 3:])+s.t[..., :3]
        return im
    def texto_por_cima(s, im):
        if not s.usat: return im
        t = np.asarray(s.topo).astype(np.float32)/255; return im*(1-t[..., 3:])+t[..., :3]*t[..., 3:]
if __name__ == '__main__':
    import sys, time; T = Tela(); t0 = time.time(); im = np.zeros((H, W, 3), np.float32)+hx('#3a4676'); T.chama(300, 1000, 460, 130, 10); T.jato((1300, 1500), (200, 1750), 40, 230, 10, .95); T.estrela(1100, 800, 190, 0); T.faiscas(1100, 800, .10); T.poeira(400, 2300, .18); T.espuma(1050, 2250, 150); T.bolha(700, 700, 150); T.bolha(880, 940, 60); T.brasas(12)
    T.hud(1, .7, .9); T.bicho(960, 400, 40, 'Dragão de Brasa', .8); T.relogio(60, y=640, x=720, rotulo='ELE VOLTA EM'); T.legenda([(0, 9, [('E', 0, 0), ('ACORDOU', .1, 0), ('COM', .2, 0), ('FOME.', .3, 1)])], 1.); im = T.texto_por_cima(T.junta(im)); cv2.imwrite(sys.argv[1], (im.clip(0, 1)[..., ::-1]*255).astype('uint8')); print(round(time.time()-t0, 2))
