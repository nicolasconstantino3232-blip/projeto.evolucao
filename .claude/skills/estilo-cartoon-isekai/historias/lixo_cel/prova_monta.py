"""MONTAGEM da prova de movimento em 1440x2560: python3 prova_monta.py compoe|acaba <pasta> [i0 i1 passo] ; LISTA=1,2,3 para quadros soltos.
compoe: cenário pintado (chaves levadas pela câmera) + sombra de quem se mexe + bonecos + efeitos → c####.jpg · acaba: desfoque de movimento, cor, texto → j####.jpg"""
import sys, os, json, glob, math, time, numpy as np, cv2; from multiprocessing import Pool
import pinta as P, fundo_vivo as FV; from tela import Tela, fonte, hx, lim, sua, W, H; from PIL import Image, ImageDraw
E, V0, S_ = 170, 94, 70
def cam(j): return FV.Camera(j['M'], j['lente'], j['W'], j['H'])
def px(C, p): q = np.linalg.inv(C.M)@np.append(np.array(p, float), 1.); return C.W/2+C.f*q[0]/-q[2], C.H/2-C.f*q[1]/-q[2], C.f/-q[2]   # x, y, pontos por metro
_K = {}
def chave(pa, i):
    """quadro-chave já pintado, com sol e sem sol: a pincelada fica grudada na pedra e não ferve"""
    if i not in _K:
        [_K.pop(k) for k in sorted(_K)[:-1]] if len(_K) > 1 else None
        d = FV.le(f'{pa}/f{i:04d}.exr'); s = lambda x: P.kuwahara(P.tira_ponto(P.srg(np.maximum(x, 0)).astype(np.float32)), 5).astype(np.float32); _K[i] = (dict(cor=s(d['cor']), sol=s(np.maximum(d['cor']-d['sol'], 0)*np.array([.96, .98, 1.10], np.float32)), z=d['z']), cam(json.load(open(f'{pa}/f{i:04d}.json'))))
    return _K[i]
def grito(T, t, x, y, tam, ang, a, cor=('#fff2b8', '#ffb02e')):
    """palavra de quadrinho: torta, contorno grosso escuro, borda clara por fora"""
    f = fonte(tam); l = int(f.getlength(t)); m = int(tam*.5); im = Image.new('RGBA', (l+2*m, int(tam*1.3)+2*m), (0, 0, 0, 0)); d = ImageDraw.Draw(im); q = (im.size[0]//2, im.size[1]//2); d.text((q[0]+tam*.03, q[1]+tam*.05), t, font=f, anchor='mm', fill=(30, 10, 30, 255), stroke_width=int(tam*.13), stroke_fill=(30, 10, 30, 255)); d.text(q, t, font=f, anchor='mm', fill=(52, 16, 44, 255), stroke_width=int(tam*.085), stroke_fill=(52, 16, 44, 255))
    k = Image.new('L', im.size, 0); ImageDraw.Draw(k).text(q, t, font=f, anchor='mm', fill=255); yy = np.clip((np.arange(im.size[1])-(q[1]-tam*.36))/(tam*.72), 0, 1)[:, None, None]; gr = np.broadcast_to((hx(cor[0])*(1-yy)+hx(cor[1])*yy)*255, (im.size[1], im.size[0], 3)); im.paste(Image.fromarray(gr.astype('uint8')), (0, 0), k); im = im.rotate(ang, Image.BICUBIC, expand=True); a < .99 and im.putalpha(im.getchannel('A').point(lambda v: int(v*a))); X, Y = int(x-im.size[0]/2), int(y-im.size[1]/2); T.topo.alpha_composite(im.crop((max(0, -X), max(0, -Y), *im.size)), (max(0, X), max(0, Y))); T.usat = True
CINZA = ('#5d5a86', '#8d8ab4', '#c4c2e0'); PO = ('#6f5f7e', '#a08fa4', '#d6c6c8')
def nuvem(T, x, y, idade, r, semente, cor=PO, dur=.55, abre=1., n=9):
    """pé de poeira: bolotas pequenas que se encostam (um corpo só), rasgam e somem; contorno nenhum"""
    e = idade/dur
    if not 0 <= e < 1: return
    g = np.random.default_rng(semente+3); ab = 1-math.exp(-4*e); B = [(x+g.normal(0, .75)*r*abre*(.4+ab), y-abs(g.normal(0, .42))*r*(.4+1.3*e)-r*.15, r*g.uniform(.30, .58)*(.55+.6*ab)*(1-sua((e-.35)/.65)*g.uniform(.55, 1.))) for _ in range(n)]; a = .80*(1-sua((e-.45)/.55))
    for c, d, k in ((cor[1], 0, 1.), (cor[2], -.22, .62)): [T.bola(p+q*d*.6, o+q*d, q*k, c, a, borra=1.4) for p, o, q in B if q*k > 2]
def efeitos(T, f, C, D):
    bo, fo, ba = D['bo'], D['fo'], D['ba']; q = lambda p: px(C, p); x, y, m = q(fo[f])
    for k in range(0, E-30, 46): # bafo de quem dorme: sai no fim de cada respiração
        i = f-(k+30); 0 <= i < 34 and nuvem(T, q(fo[min(f, k+30)])[0]-m*.05, q(fo[min(f, k+30)])[1]+m*.12, i/30, m*.10, k, CINZA, 1.1, .7, 7)
    for b in (V0, V0+28): # poeira da varrida
        for j in (9, 12, 15): i = f-b-j; 0 <= i < 18 and nuvem(T, q(ba[b+j])[0], q(ba[b+j])[1]-6, i/30, q(ba[b+j])[2]*.085, b+j)
    X, Y, M = q(bo[f]); t = f-E
    if -20 <= t < 0: # puxando o ar: riscos entram na boca e a brasa acende lá dentro
        u = sua((t+20)/18); g = np.random.default_rng(f//2)
        for _ in range(int(3+9*u)): a = g.uniform(0, 6.283); r = g.uniform(.45, 1.5)*M; r1 = r*g.uniform(.55, .75); T.risco((X+math.cos(a)*r, Y+math.sin(a)*r*.8), (X+math.cos(a)*r1, Y+math.sin(a)*r1*.8), 7, '#e8f0ff', .75*u)
        T.claro(X, Y, M*.55, '#ff7a20', .55*u)
    if 0 <= t < 26:
        x0, y0, m0 = q(bo[E+4]); T.claro(X, Y, M*.9, '#ff9a3c', .75*max(0, 1-t/9))
        for i, (d, r, dx, dy, vx, vy) in enumerate(((1, .24, -.05, .16, -.030, .012), (2, .28, -.30, .22, -.045, .010), (3, .26, .30, .20, .034, .012), (4, .30, -.62, .34, -.050, .006), (6, .24, .05, .42, -.012, .014))): j = t-d; j >= 0 and nuvem(T, x0+m0*(dx+vx*j), y0+m0*(dy+vy*j), j/30, m0*r, 40+i, CINZA, .80, 1.2, 12)   # sai da boca, para baixo e para os lados: o rosto fica livre
        for d in (1, 3): j = t-d; 0 <= j and T.faiscas(x0, y0, j/30, 34, 1.15, d, queda=.8)
        if 1 <= t < 9: T.aro(x0, y0, m0*(.35+.42*t), 34*(1-t/9), '#fff2c8', .8*(1-t/9), .8)
        if 1 <= t < 12: T.velocidade(f, x0, y0, 30, .55*(1-t/12), '#f2f4ff', 360+t*70)
    for d in (30, 36, 44): i = t-d; 0 <= i < 26 and nuvem(T, x-m*.04, y+m*.12, i/30, m*.07, d, CINZA, .85, .6, 5)   # fumacinha de vergonha
    if f < E-30: # zzz
        for k in range(0, E-30, 40):
            i = f-k-12
            if 0 <= i < 66: a = min(1, i/8, (66-i)/14); u = i/66; T.texto(x+m*(.42+.10*math.sin(i*.11)+.14*u), y-m*(.55+.75*u), 'Z', 60+62*u, '#eef2ff', .95*a, cont=8, tinta=(38, 22, 58))
def compoe(a):
    pa, f = a; aq = f'{pa}/c{f:04d}.jpg'; J = json.load(open(f'{pa}/g{f:04d}.json')); C = cam(J); KS = sorted(int(os.path.basename(x)[1:5]) for x in glob.glob(pa+'/f*.json')); i = max([k for k in KS if k <= f], default=KS[0]); j = min([k for k in KS if k > i], default=None); ka, Ca = chave(pa, i); kb, Cb = chave(pa, j) if j is not None and f > i else (None, None); im, so = FV.entre(ka, Ca, kb, Cb, C, (f-i)/(j-i) if kb is not None else 0.)
    v = cv2.imread(f'{pa}/s{f:04d}.png').min(2).astype(np.float32)/255; hz = int(v.shape[0]*.60)+2; V = np.clip((P.lin(v)/.70-.22)/.55, 0, 1); V[:hz] = 1; V = cv2.GaussianBlur(cv2.resize(cv2.medianBlur(V.astype(np.float32), 3), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 2.6)[..., None].clip(0, 1); im = im*V+so*(1-V)
    if os.path.exists(f'{pa}/b{f:04d}.png'): # luz do espirro no chão, com a sombra na cor dela
        t = f-E; b = P.lin(cv2.imread(f'{pa}/b{f:04d}.png').min(2).astype(np.float32)/255); b[:hz] = 0; b = cv2.GaussianBlur(cv2.resize(cv2.medianBlur(b.astype(np.float32), 3), (W, H), interpolation=cv2.INTER_CUBIC), (0, 0), 2.2)[..., None].clip(0, 1.4); im = im+(so*2.6+.05)*b*np.array([1.0, .47, .13], np.float32)*(.45, 1., 1., .92, .80, .66, .52, .38, .24, .12)[t]
    g = cv2.imread(f'{pa}/g{f:04d}.png', -1).astype(np.float32)/255; al = g[..., 3:]; g = np.dstack([g[..., 2::-1]*al, al])
    if os.path.exists(f'{pa}/m{f:04d}.png'): # monte de folhas em volta do dragão, na sombra dele: tapa a linha onde a barriga encontra o chão
        m = cv2.imread(f'{pa}/m{f:04d}.png', -1).astype(np.float32)/255; ma = m[..., 3:]; m = np.dstack([m[..., 2::-1]*ma*np.array([.70, .62, .86], np.float32), ma]); g = m+g*(1-ma); al = g[..., 3:]
    b = cv2.resize(al[..., 0], (W//4, H//4), interpolation=cv2.INTER_AREA); b = np.roll(b, 5, 0); b[:int(H/4*.62)] = 0; b = cv2.resize(cv2.GaussianBlur(b, (0, 0), 5.5), (W, H))[..., None]; im = im*(1-.42*b*np.array([1., 1., .82], np.float32))   # contato com o chão
    im = P.junta(im, g, W, raio=0); T = Tela(); efeitos(T, f, C, np.load(pa+'/folhas.npz')); im = T.junta(im); cv2.imwrite(aq, (im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), [1, 98]); return f
def acaba(a):
    pa, f = a; import importlib.util as iu; sp = iu.spec_from_file_location('pf', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lixo_lendario', 'prova_fim.py')); pf = iu.module_from_spec(sp); sp.loader.exec_module(pf); L = lambda i: P.lin(cv2.imread(f'{pa}/c{i:04d}.jpg')[..., ::-1].astype(np.float32)/255).astype(np.float32) if os.path.exists(f'{pa}/c{i:04d}.jpg') else None
    im = P.srg(pf.borra(L(f), L(f-1), L(f+1), .40, 9, 60.)).astype(np.float32); im = P.final(im, f); C = cam(json.load(open(f'{pa}/g{f:04d}.json'))); D = np.load(pa+'/folhas.npz'); T = Tela(); efeitos(T, f, C, D); t = f-E-1
    if 0 <= t < 30: pop = 1.+.35*math.exp(-t/2.2)*math.cos(t*1.25); tr = 7*math.exp(-t/7); grito(T, 'ATCHIM!', 640+tr*math.sin(t*2.3), 560+tr*math.cos(t*2.9)-t*1.2, 300*pop, 7+2*math.sin(t*1.7)*math.exp(-t/6), min(1, (30-t)/7))
    im = T.texto_por_cima(im); cv2.imwrite(f'{pa}/j{f:04d}.jpg', (im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), [1, 96]); return f
if __name__ == '__main__':
    q, pa = sys.argv[1:3]; i0, i1, st = [int(x) for x in (sys.argv[3:6] or (0, 245, 1))]; L = [int(x) for x in os.environ['LISTA'].split(',')] if 'LISTA' in os.environ else list(range(i0, i1, st)); cv2.setNumThreads(1); n = int(os.environ.get('NUCLEOS', 4)); t0 = time.time(); fn = compoe if q == 'compoe' else acaba
    with Pool(n) as po: [None for _ in po.imap(fn, [(pa, f) for f in L], chunksize=max(1, len(L)//n))]
    print('FEITO', q, len(L), round(time.time()-t0, 1), flush=True)
