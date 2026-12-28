"""A SÉRIE VIRA JOGO: quando o Téo vê a cidade verde a tela liga como um jogo (vida, carga, área descoberta, missão, ficha dos bichos) e termina congelada numa escolha A/B para o público votar.
python3 jogo_hud.py <pasta com os quadros acabados NNN.jpg> <saida> [passo] [a b]      LINHA = ordem das cenas; quadro final congela por GELO quadros"""
import sys, os, glob, json, cv2, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter; from multiprocessing import Pool
AQ = os.path.dirname(os.path.abspath(__file__)); W, H, Q = 720, 1280, 2; CARTAS = os.environ.get('CARTAS', os.path.join(AQ, 'cartas')); GELO = 234; VOZ = json.load(open(os.path.join(AQ, 'voz', 'falas_jogo.json'))); PAL = json.load(open(os.path.join(AQ, 'voz', 'tempos_jogo.json')))
LINHA = [('cara', 150, 240), ('espia', 0, 150), ('longe', 240, 336), ('manada', 336, 462), ('galope', 462, 612), ('cervos', 612, 738), ('capivaras', 738, 828), ('escolha', 828, 936)]; QUADROS = [(c, q) for c, a, b in LINHA for q in range(a, b)]; INI = {}; [INI.setdefault(c, i) for i, (c, q) in enumerate(QUADROS)]; FIM = len(QUADROS); TOTAL = FIM+GELO; LIGA = 46
fonte = lambda t, g='Black': ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{g}.otf', int(t*Q)); ss = lambda x, a, b: (lambda t: t*t*(3-2*t))(min(1, max(0, (x-a)/(b-a)))); quica = lambda x: 1-(1-min(1, max(0, x)))**3*np.cos(min(1, max(0, x))*4.2)
AMB, VERDE, AZUL, VERM, VIDRO = (255, 190, 60), (120, 232, 120), (110, 214, 255), (255, 84, 66), (12, 22, 36)
class Tela:
    """camada transparente no dobro do tamanho, com brilho próprio"""
    def __init__(s): s.im = Image.new('RGBA', (W*Q, H*Q)); s.d = ImageDraw.Draw(s.im); s.br = Image.new('RGBA', (W*Q, H*Q)); s.b = ImageDraw.Draw(s.br); s.sombras = []
    def caixa(s, x0, y0, x1, y1, r=16, cor=VIDRO, a=.74, borda=(235, 245, 255), ba=.85, l=2.): s.d.rounded_rectangle([v*Q for v in (x0, y0, x1, y1)], r*Q, fill=cor+(int(255*a),), outline=borda+(int(255*ba),), width=int(l*Q))
    def texto(s, x, y, t, tam, cor=(255, 255, 255), a=1., anc='lm', g='Black', contorno=0., brilho=0.):
        f = fonte(tam, g); s.d.text((x*Q, y*Q), t, font=f, fill=cor+(int(255*a),), anchor=anc, stroke_width=int(contorno*Q), stroke_fill=(8, 12, 20, int(255*a))); brilho and s.b.text((x*Q, y*Q), t, font=f, fill=cor+(int(255*a*brilho),), anchor=anc)
    larg = staticmethod(lambda t, tam, g='Black': fonte(tam, g).getlength(t)/Q)
    def abre(s, x0, y0, x1, y1, u, **k):
        """painel nasce como luz: risco (0 a .35), caixa (.35 a .8); devolve quanto do texto já pode aparecer"""
        cy = (y0+y1)/2; cx = (x0+x1)/2; a = ss(u, 0, .35); b = ss(u, .30, .75); w = (x1-x0)/2*a; h = max(1.2, (y1-y0)/2*b); s.caixa(cx-w, cy-h, cx+w, cy+h, min(16, h), **k); b < 1 and s.b.line([(cx-w)*Q, cy*Q, (cx+w)*Q, cy*Q], fill=(255, 255, 255, int(230*(1-b))), width=5*Q); return ss(u, .70, 1.)
    def junta(s, x):
        for x0, y0, x1, y1, f in s.sombras: # escurece de leve atrás do texto solto: branco sobre branco não se lê
            m = np.zeros((H//4, W//4), np.float32); cv2.rectangle(m, (int(x0/4), int(y0/4)), (int(x1/4), int(y1/4)), float(f), -1); x = x*(1-cv2.resize(cv2.GaussianBlur(m, (0, 0), 7), (W, H))[..., None])
        a = np.asarray(s.im.resize((W, H), Image.LANCZOS), np.float32)/255; g = np.asarray(s.br.resize((W//2, H//2), Image.BILINEAR), np.float32)/255; g = g[..., :3]*g[..., 3:]; g = cv2.resize(cv2.GaussianBlur(g, (0, 0), 5)*1.1+cv2.GaussianBlur(g, (0, 0), 16)*.8, (W, H)); x = x*(1-a[..., 3:])+a[..., :3]*a[..., 3:]; return 1-(1-np.clip(x, 0, 1))*(1-np.clip(g, 0, 1))
def coracao(d, cx, cy, r, cor): P = [(cx+r*16*np.sin(t)**3/16, cy-r*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))/15) for t in np.linspace(0, 6.283, 60)]; d.polygon([(a*Q, b*Q) for a, b in P], fill=cor)
def heroi(T, u, k, pisca=0.): # círculo, linha, barras, valores (H5)
    x, y = 84, 178; a = quica(u/.35); r = 50*a; T.d.ellipse([(x-r)*Q, (y-r)*Q, (x+r)*Q, (y+r)*Q], fill=VIDRO+(215,), outline=AMB+(255,), width=4*Q); u > .25 and T.texto(x, y-9, '1', 46, a=ss(u, .25, .5), anc='mm'); u > .25 and T.texto(x, y+25, 'NÍVEL', 18, AMB, ss(u, .25, .5), 'mm', 'Bold')
    if u > .3:
        v = ss(u, .3, .6); T.texto(x+62, y-36, 'TÉO', 30, a=v, contorno=1.6); [(coracao(T.d, x+76+i*34*v, y+1, 17*v, (10, 14, 22, 200)), coracao(T.d, x+76+i*34*v, y+1, 14*v*(1+.10*np.sin(k*.21-i*.5)**8), (232, 48, 58, 255))) for i in range(3)]; w = 168*ss(u, .5, 1.); T.caixa(x+62, y+24, x+62+172*v, y+41, 8, (20, 16, 10), .85, l=1.5); w > 6 and T.d.rounded_rectangle([(x+64)*Q, (y+26)*Q, (x+64+w*.52)*Q, (y+39)*Q], 6*Q, fill=AMB+(255,)); u > .8 and T.texto(x+242, y+33, 'CARGA', 21, AMB, ss(u, .8, 1), 'lm', 'Bold', 1.8)
def placa(T, u, sai, titulo, nome, sub, cor=AMB, y=330, tn=60): # área descoberta
    a = 1-sai; w = 300*ss(u, 0, .35); [T.d.polygon([((360-w)*Q, yy*Q), (360*Q, (yy-2.2)*Q), ((360+w)*Q, yy*Q), (360*Q, (yy+2.2)*Q)], fill=cor+(int(255*a),)) for yy in (y-52, y+52)]; v = ss(u, .3, .6)*a
    if v > 0:
        while Tela.larg(nome, tn) > 610: tn -= 1
        T.sombras += [(170, y-88, 550, y-62, .5*v), (170, y+66, 550, y+92, .5*ss(u, .6, 1.)*a)]; T.texto(360, y-76, titulo, 26, cor, v, 'mm', 'Black', 2.5); T.texto(360, y+2, nome, tn, a=v, anc='mm', contorno=3.5, brilho=.35*(1-ss(u, .5, 1.))); T.texto(360, y+79, sub, 31, (240, 247, 255), ss(u, .6, 1.)*a, 'mm', 'Bold', 2.5)
def ficha(T, x, y, u, nome, nv, linha, cor, alvo=None, ang=1, lw=None): # placa do bicho ligada ao corpo por um fio
    lw = lw or max(270, Tela.larg(nome, 35)+150, Tela.larg(linha, 27, 'Bold')+40); x = min(max(x, 24), W-24-lw); e = T.abre(x, y, x+lw, y+114, u, cor=VIDRO)
    if alvo and u > .2 and 30 < alvo[0] < 690: v = ss(u, .2, .6); p = (min(max(alvo[0], x+24), x+lw-24), y+114 if alvo[1] > y else y); T.d.line([p[0]*Q, p[1]*Q, (p[0]+(alvo[0]-p[0])*v)*Q, (p[1]+(alvo[1]-p[1])*v)*Q], fill=(255, 255, 255, 215), width=int(2*Q)); r = 6*v; T.d.ellipse([(alvo[0]-r)*Q, (alvo[1]-r)*Q, (alvo[0]+r)*Q, (alvo[1]+r)*Q], outline=(255, 255, 255, int(255*v)), width=2*Q)
    if e > 0: T.d.rounded_rectangle([(x+14)*Q, (y+15)*Q, (x+108)*Q, (y+55)*Q], 9*Q, fill=(255, 206, 64, int(255*e))); T.texto(x+61, y+35, f'NV {nv}', 26, (40, 26, 6), e, 'mm'); T.texto(x+122, y+35, nome, 35, a=e); T.texto(x+16, y+84, linha, 27, cor, e, 'lm', 'Bold')
def legenda(T, k): # mesma legenda do episódio: até 4 palavras por vez, a que está sendo dita em âmbar
    s = k/30
    for n in ('j1', 'j2'):
        W_ = PAL[n]; t0 = VOZ[n]; fim = t0+W_[-1][1]
        if not t0-.02 <= s < fim+.10: continue
        G_ = {'j1': (3, 6, 9), 'j2': (3, 5)}[n]; i = max((j for j, w in enumerate(W_[:-1]) if t0+w[1] <= s+.03), default=0); a = 0
        for b in G_:
            if i < b: break
            a = b
        P_ = [w[0] for w in W_[a:b]]; tm = 46; e_ = Tela.larg(' ', tm); x = 360-(sum(Tela.larg(p, tm) for p in P_)+e_*(len(P_)-1))/2
        T.sombras.append((x-6, 984, 726-x, 1036, .62))
        for j, p in enumerate(P_): on = a+j == i; T.texto(x, 1010, p, tm, AMB if on else ((255, 255, 255) if a+j < i else (214, 220, 230)), 1, 'lm', contorno=4.5); x += Tela.larg(p, tm)+e_
def missao(T, u, sai, t1, t2): x0 = 34-520*(1-ss(u, 0, .5))-540*sai; T.caixa(x0, 246, x0+470, 338, 14); T.d.polygon([((x0+32)*Q, 271*Q), ((x0+48)*Q, 292*Q), ((x0+32)*Q, 313*Q), ((x0+16)*Q, 292*Q)], fill=AMB+(255,)); T.texto(x0+62, 272, t1, 22, AMB, 1, 'lm', 'Bold'); T.texto(x0+62, 308, t2, 31)
def ar(T, u, sai): # a lei da cidade era mentira: o medidor vira de veneno para limpo
    y = 452; e = T.abre(130, y, 590, y+84, min(u*3.2, 1)*(1-sai)); y += 4; k = ss(u, .47, .53)
    if e > 0 and sai < .5:
        T.texto(154, y+38, 'AR LÁ FORA', 30, (235, 245, 255), e, 'lm', 'Bold'); 
        if k < 1: T.texto(566, y+38, 'VENENO', 34, VERM, e*(1-k), 'rm'); r = ss(u, .37, .45); r > 0 and T.d.line([412*Q, (y+41)*Q, (412+158*r)*Q, (y+36)*Q], fill=(255, 255, 255, int(255*(1-k))), width=5*Q)
        if k > 0: T.texto(566, y+38, 'LIMPO', 36+9*(1-k), VERDE, k, 'rm', brilho=.8*(1-ss(u, .55, .75)))
def falha(x, k, f): # a imagem engasga: faixas fora do lugar e cores separadas
    g = np.random.default_rng(k*13+5); y = x.copy(); n = int(3+9*f)
    for _ in range(n): a = g.integers(0, H-40); h = g.integers(6, 90); y[a:a+h] = np.roll(y[a:a+h], int(g.normal(0, 60)*f), 1)
    d = int(14*f)+1; y[..., 0] = np.roll(y[..., 0], d, 1); y[..., 2] = np.roll(y[..., 2], -d, 1); return y*(1+.35*f*(g.random()-.3))
def linhas(x, f): yy = np.arange(H)[:, None, None]; return x*(1-.16*f*(yy % 4 < 2))
def carta(T, base, x, y, w, h, let, nome, sub, cor, img, u, pulso, k): # opção: gira ao entrar, imagem primeiro, texto depois (H9)
    if u <= 0: return base
    gi = max(.03, abs(np.cos((1-ss(u, 0, .55))*np.pi*1.5))); w2 = w*gi*(1+.02*pulso); h2 = h*(1+.02*pulso); cx, cy = x+w/2, y+h/2+40*(1-quica(u/.6)); x0, y0, x1, y1 = cx-w2/2, cy-h2/2, cx+w2/2, cy+h2/2; hi = h2*.47
    s_ = Image.new('RGBA', (int(w2*Q), int(h2*Q))); fo = img.resize((max(1, int(w2*Q*1.12)), int(w*Q*1.12*img.height/img.width))); desl = int(.06*fo.height*np.sin(k*.02)); s_.paste(fo, (-(fo.width-s_.width)//2, int(hi*Q-fo.height)//2+desl)); d = ImageDraw.Draw(s_); d.rectangle([0, hi*Q, s_.width, s_.height], fill=(14, 20, 32, 250)); br = Image.new('RGBA', s_.size); bd = ImageDraw.Draw(br); p = ((k*.011+(let == 'B')*.35) % 1.6-.3)*s_.width; bd.polygon([(p, 0), (p+50*Q, 0), (p-60*Q, s_.height), (p-110*Q, s_.height)], fill=(255, 255, 255, 34)); s_ = Image.alpha_composite(s_, br); ms = Image.new('L', s_.size); ImageDraw.Draw(ms).rounded_rectangle([0, 0, s_.width-1, s_.height-1], 22*Q, fill=255); s_.putalpha(Image.fromarray(np.minimum(np.asarray(s_.split()[3]), np.asarray(ms)))); T.im.alpha_composite(s_, (max(0, int(x0*Q)), int(y0*Q))); T.d.rounded_rectangle([v*Q for v in (x0, y0, x1, y1)], 22*Q, outline=cor+(255,), width=int(5*Q)); T.b.rounded_rectangle([v*Q for v in (x0, y0, x1, y1)], 22*Q, outline=cor+(int(min(255, 110+90*pulso)),), width=int(6*Q))
    e = ss(u, .62, .85)
    if e > 0:
        r = 35; yy = y0+hi; T.d.ellipse([(cx-r)*Q, (yy-r)*Q, (cx+r)*Q, (yy+r)*Q], fill=cor+(int(255*e),), outline=(255, 255, 255, int(255*e)), width=4*Q); T.texto(cx, yy-1, let, 42, (20, 16, 12), e, 'mm'); T.texto(cx, yy+66, nome, 47, a=e, anc='mm'); [T.texto(cx, yy+109+i*33, l, 28, (222, 232, 244), e, 'mm', 'Bold') for i, l in enumerate(sub)]
def um(k):
    c, q = QUADROS[min(k, FIM-1)]; im = cv2.imread(f'{P}/{q:03d}.jpg')
    if im is None: return None
    x = cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32)/255; T = Tela(); t = k-INI[c]; pt = ALVO.get(str(k), {})
    gl = max((1-abs(k-z)/w_ if abs(k-z) < w_ else 0) for z, w_ in ((LIGA, 5), (LIGA+9, 3), (INI['escolha']+33, 5), (INI['escolha']+41, 3))); u = (k-LIGA-8)/26
    if k >= FIM: # congela: a cor vai embora e a câmera ainda chega um pouco
        v = k-FIM; z = 1+.10*ss(v, 4, 34)+.02*ss(v, 30, 216); M = cv2.getRotationMatrix2D((W*.5, H*.86), 0, z); x = cv2.warpAffine(x, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); f = ss(v, 0, 7); lu = x@np.array([.3, .59, .11], np.float32); x = x*(1-.72*f)+lu[..., None]*np.array([.80, .95, 1.18], np.float32)*.72*f; yy = np.linspace(0, 1, H)[:, None, None]; x = x*(1-f*(.12+.55*np.clip((yy-.43)/.14, 0, 1)))+(.34*max(0, 1-v/5) if v < 5 else 0)
    if gl > 0: x = np.clip(falha(x, k, gl), 0, 1)
    if k >= LIGA: x = linhas(x, .55*max(0, 1-(k-LIGA)/40)+.0)
    if u > 0: heroi(T, u, k)
    legenda(T, k)
    if c == 'espia': t > 6 and t < 96 and placa(T, (t-6)/24, ss(t, 84, 96), 'NOVA ÁREA DESCOBERTA', 'CIDADE VERDE', 'ninguém pisa aqui há 80 anos'); 
    ka = k-INI['espia']-84; 0 < ka < 100 and ar(T, ka/92, ss(ka, 90, 100))
    if c == 'longe': t > 18 and missao(T, (t-18)/14, 0, 'MISSÃO NOVA', 'Quem mentiu sobre o ar?')
    if c == 'manada': missao(T, 1, ss(t, 40, 54), 'MISSÃO NOVA', 'Quem mentiu sobre o ar?') if t < 54 else None; t > 44 and ficha(T, 330, 236, min((t-44)/16, (112-t)/8), 'MANADA SELVAGEM', 12, 'perigo: ela não freia', AMB, pt.get('a'))
    if c == 'galope': t > 34 and ficha(T, 300, 330, min((t-34)/16, (150-t)/8), 'CAVALO SELVAGEM', 12, 'dá para montar, se você alcançar', VERDE, pt.get('a'))
    if c == 'cervos': t > 58 and ficha(T, 330, 262, min((t-58)/16, (126-t)/8), 'CERVO GUARDIÃO', 30, 'ele já viu você', AZUL, pt.get('a'))
    if c == 'capivaras': t > 14 and ficha(T, 150, 470, min((t-14)/16, (90-t)/8), 'CAPIVARA', 99, 'nível máximo. só quer paz.', VERDE, pt.get('a'))
    if c == 'escolha' and k < FIM+8:
        if 26 <= t and k < FIM:
            for z, w_, x_, y_ in ((30, 'TOC…', 470, 606), (40, 'TOC-', 440, 676), (44, 'TOC', 568, 676)): (z <= t < 84) and T.texto(x_, y_, w_, 54*(1+.45*max(0, 1-(t-z)/4)), AMB, 1-ss(t, 72, 84), 'lm', contorno=4)
        if t > 50 and k < FIM: v = (t-50)/14; e = T.abre(76, 234, 644, 326, v, cor=(52, 12, 14), borda=VERM, a=.86); nm = 'TÉO' if (t//3) % 4 else ('T#O', '?ÉO', 'T_O')[(t//12) % 3]; e > 0 and (T.texto(360, 261, 'JOGADOR 2 ENTROU NO JOGO', 32, (255, 220, 210), e, 'mm'), T.texto(360, 300, f'nome: {nm}', 30, (255, 120, 100), e, 'mm', brilho=.5))
    if k >= FIM:
        v = k-FIM; pu = lambda f_: .30+.25*np.sin(v*.16+f_); fala_ = lambda n, i, d: (lambda s0: ss(v, s0-3, s0+3)*(1-ss(v, s0+d, s0+d+12)))((VOZ[n]+PAL[n][i][1])*30-FIM); hA, hB = fala_('j4', 2, 26), fala_('j4', 4, 26); a = ss(v, 8, 18); T.texto(360, 512, 'O QUE O TÉO FAZ?', 50+10*(1-a), a=a, anc='mm', contorno=4, brilho=.5*(1-ss(v, 18, 40))); ca = lambda n: Image.open(f'{CARTAS}/{n}.jpg').convert('RGB')
        carta(T, x, 40, 552, 312, 398, 'A', 'SAIR', ('entrar na cidade', 'verde. o buraco', 'fecha atrás dele'), VERDE, ca('a'), (v-18)/24, pu(0)+1.6*hA, v); carta(T, x, 368, 552, 312, 398, 'B', 'VOLTAR', ('contar para todo', 'mundo. ninguém', 'vai acreditar'), (255, 150, 60), ca('b'), (v-28)/24, pu(3.1)+1.6*hB, v)
        if v > 56: # contagem de 5 a 1
            n = 5-(v-56)/30; w = 640*max(0, n/5); T.caixa(40, 966, 680, 982, 8, (10, 14, 22), .85, l=1.5); w > 14 and T.d.rounded_rectangle([42*Q, 968*Q, (38+w)*Q, 980*Q], 5*Q, fill=(AMB if n > 2 else VERM)+(255,)); e = ss(v, 60, 74); T.texto(360, 1022, 'COMENTE  A  OU  B', 44*(1+.03*pu(0)), AMB, e, 'mm', contorno=4, brilho=.4*pu(0)); T.texto(360, 1070, 'a mais votada vira o próximo episódio', 31, (240, 246, 255), ss(v, 72, 86), 'mm', 'Bold', 2.2)
    x = T.junta(x); cv2.imwrite(f'{S}/{k:04d}.jpg', (np.clip(x, 0, 1)*255+.5).astype('uint8')[..., ::-1], [1, 95]); return k
if __name__ == '__main__':
    P, S = sys.argv[1:3]; ps = int(sys.argv[3]) if len(sys.argv) > 3 else 1; a, b = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, TOTAL); os.makedirs(S, exist_ok=True); ALVO = json.load(open(f'{AQ}/jogo_alvos.json')) if os.path.exists(f'{AQ}/jogo_alvos.json') else {}; L = [int(x) for x in os.environ['QUAIS'].split(',')] if os.environ.get('QUAIS') else list(range(a, b, ps))
    with Pool(int(os.environ.get('NUCLEOS', 3))) as p: R = [r for r in p.imap_unordered(um, L, 2) if r is not None]
    print('jogo', len(R), 'de', len(L), 'quadros; total do trecho', TOTAL)
