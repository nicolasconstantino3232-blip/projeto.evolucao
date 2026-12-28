"""O TÉO NO TETO DE VERDADE: o fim do voo e a cena do parafuso que cai para cima. Mesmo uso do ep1.py: python solda_teto.py <pasta> <a> <b> [passo] [largura] [amostras] · ou <pasta> servidor (fila em <pasta>/fila, relê este arquivo a cada pedido).
Truque: a cena é pensada em pé diante de uma parede (x = distância do buraco, z = da cabeça aos pés) e o EIXO deita tudo: parede vira teto, "para a frente" vira "para cima". P(p) leva um ponto dessa parede para o mundo."""
import sys, os; SERV_ = sys.argv[2] == 'servidor'; ARGV_ = list(sys.argv); AQ_ = os.path.dirname(os.path.abspath(__file__)); X_ = open(os.path.join(AQ_, 'ep1.py')).read(); exec(compile(X_[:X_.index('# ==== fim da parte relida')], os.path.join(AQ_, 'ep1.py'), 'exec'), globals())
# ==== teto: daqui para baixo é relido ====
CENAS = [('voo', 492, 987), ('teto', 987, 1449)]
HC = V((-4.5, -32.5, 79.30)); RT = Matrix.Translation(HC)@Matrix.Rotation(PI/2, 4, 'Y')@Matrix.Translation(-V((PX, HY, HZ))); P = lambda p: RT@V(p); BANCO, PISO = .66, 1.42   # do teto até o encosto do banco e até o piso do andaime
if 'EIXO' not in globals(): EIXO = bpy.data.objects.new('eixo', None); sc.collection.objects.link(EIXO); EIXO.matrix_world = RT
def monta_teto():
    if 'teto' in GR: return
    a0 = set(sc.objects); g_ = np.random.default_rng(17); b = B()
    anel(b, PX, 'chapa', (1.05, 1., .95)); anel(b, PX-.03, 'ferro', .6)
    for y in np.arange(-5.2, 4.6, 2.1): # chapas remendadas em volta do buraco, sobrepostas como telha
        for z in np.arange(-5.4, 5.2, 2.3):
            if abs(y+1.05) < 1.75 and abs(z+1.15) < 1.75: continue
            w, h = g_.uniform(2.2, 2.8), g_.uniform(2.4, 3.0); w = min(w, 1.95) if y == -3.1 or abs(y+3.1) < .1 else w; h = min(h, 1.75) if abs(z+3.1) < .1 else h; x = PX-g_.uniform(.03, .15); q = g_.uniform(.6, 1.15); b.caixa(('chapa', 'zinco', 'lata', 'ferro')[g_.integers(4)], (x-.03, HY+y, HZ+z), (x, HY+y+w, HZ+z+h), (q, q*.97, q*.93), (g_.normal(0, .03), 0, 0)); [b.rolo('ferro', (x-.02, HY+y+k, HZ+z+h_), (x+.028, HY+y+k, HZ+z+h_), .032, 7, 1.6) for k in np.linspace(.18, w-.18, 4) for h_ in (.12, h-.12)]
    for u in (-1.62, 1.62): b.caixa('ferro', (PX-.02, HY-5, HZ+u-.07), (PX+.13, HY+5, HZ+u+.07), 1.1); [b.rolo('ferro', (PX+.12, HY+k, HZ+u), (PX+.155, HY+k, HZ+u), .036, 8, 1.8) for k in np.arange(-4.6, 4.7, .62)]   # duas vigas que seguram o remendo
    for y0, z0, y1, z1 in ((-1.30, -1.2, -.98, 1.2), (.98, -1.2, 1.30, 1.2)): b.caixa('zinco', (PX-.02, HY+y0, HZ+z0), (PX+.022, HY+y1, HZ+z1), .9); [b.rolo('ferro', (PX, HY+(y0+y1)/2, HZ+z), (PX+.045, HY+(y0+y1)/2, HZ+z), .03, 8, 1.9) for z in np.linspace(z0+.12, z1-.12, 6)]
    o = b.obj('teto_teo'); o.parent = EIXO; b = B(); BX, BY = [-9.2, -6.6, -3.9, -.92, .92, 3.9, 6.6, 9.4, 12.2, 15.], [-9.4, -6.6, -3.9, -.92, .92, 3.9, 6.6, 9.4, 12.2, 15., 18.]   # segunda camada, por cima: fecha as frestas e o rombo velho da casca, e só abre no buraco dele
    for x_a, x_b in zip(BX, BX[1:]):
        for y_a, y_b in zip(BY, BY[1:]):
            if x_a == -.92 and y_a == -.92: continue
            z = HC.z+.42+g_.uniform(0, .10); q = g_.uniform(.55, 1.1); ea, eb = (.0 if x_a == .92 else .16), (.0 if x_b == -.92 else .16); fa, fb = (.0 if y_a == .92 else .16), (.0 if y_b == -.92 else .16); b.caixa(('chapa', 'zinco', 'ferro', 'chapa')[g_.integers(4)], (HC.x+x_a-ea, HC.y+y_a-fa, z), (HC.x+x_b+eb, HC.y+y_b+fb, z+.03), (q, q*.95, q*.88))
    b.obj('teto_dobro')
    b = B(); x0, x1, zp = HC.x-2.9, HC.x+1.75, HC.z-PISO; zb = HC.z-BANCO   # andaime: tábuas com vão entre elas, para a cidade aparecer lá embaixo
    for y, w in ((-.98, .30), (-.64, .24), (.42, .30), (.76, .30), (1.10, .24)): b.caixa('madeira' if 'madeira' in MT else 'chapa', (x0+g_.uniform(-.1, .1), HC.y+y, zp-.045), (x1+g_.uniform(-.1, .1), HC.y+y+w, zp), (1.25*g_.uniform(.8, 1.1), .95, .70), (0, 0, g_.normal(0, .008)))
    [b.rolo('ferro', (x, HC.y-1.10, zp-.09), (x, HC.y+1.45, zp-.09), .042, 9, 1.3) for x in (x0+.25, HC.x-.9, x1-.25)]; [b.rolo('faixa', (x, HC.y-1.12, zp-.09), (x, HC.y-1.09, zp-.09), .05, 9) for x in (x0+.25, HC.x-.9, x1-.25)]
    for x in (x0+.25, x1-.25):
        for y in (-1.06, 1.41): b.rolo('borr', (x, HC.y+y, zp-.08), (x+(.10 if x > HC.x else -.10), HC.y+y*1.04, HC.z+.05), .016, 7, 1.6); b.rolo('zinco', (x, HC.y+y, zp-.02), (x, HC.y+y, zp+.14), .028, 8, 1.6)
    b.rolo('ferro', (x0+.25, HC.y+1.40, zp+.62), (x1-.25, HC.y+1.40, zp+.62), .024, 8, 1.4)
    cou = (1.15, .34, .20); cl = (1.45, .50, .30)   # banco de carro deitado sobre dois caixotes
    [b.caixa('lata', (HC.x+a, HC.y-.27, zp), (HC.x+a+.42, HC.y+.27, zb-.13), (1.2, .85, .4) if a < -.6 else (.5, .95, 1.1)) for a in (-1.08, -.32)]; [b.caixa('zinco', (HC.x+a-.02, HC.y-.29, z), (HC.x+a+.44, HC.y+.29, z+.03), 1.3) for a in (-1.08, -.32) for z in (zp+.02, zp+.30, zb-.17)]
    for i, (a, c, h) in enumerate(((-1.42, -.98, .0), (-.95, -.50, .015), (-.47, .02, .0), (.045, .27, -.085))): b.rolo('pano', (HC.x+(a+c)/2, HC.y-.29, zb-.085+h), (HC.x+(a+c)/2, HC.y+.29, zb-.085+h), .001, 4); b.caixa('pano', (HC.x+a, HC.y-.29, zb-.13), (HC.x+c, HC.y+.29, zb-.006+h), cou); [b.rolo('pano', (HC.x+a+.02, HC.y+s*.285, zb-.065+h), (HC.x+c-.02, HC.y+s*.285, zb-.065+h), .062, 26, cl) for s in (-1, 1)]; b.rolo('breu', (HC.x+c+.012, HC.y-.29, zb-.012), (HC.x+c+.012, HC.y+.29, zb-.012), .010, 6)
    b.caixa('lata', (HC.x-2.2, HC.y+.62, zp), (HC.x-1.62, HC.y+1.02, zp+.30), (1.5, .55, .45)); b.caixa('lata', (HC.x-2.22, HC.y+.60, zp+.27), (HC.x-1.60, HC.y+1.04, zp+.34), (1.6, .6, .5)); [b.rolo('zinco', (HC.x+x, HC.y+y, zp), (HC.x+x, HC.y+y, zp+h), r_, 14, c) for x, y, h, r_, c in ((-2.5, .95, .32, .13, 1.4), (1.25, 1.1, .26, .12, (1.6, 1.2, .5)), (-.95, 1.22, .40, .10, (.6, 1.3, 1.5)))]
    for k in range(5): q = V((HC.x-1.2+.16*k, HC.y+.95-.05*k, zp+.012*k)); b.caixa(('chapa', 'zinco', 'lata')[k % 3], q, q+V((.55, .42, .014)), 1.2, (0, 0, .2*k))
    [d9.cabo(b, (HC.x+a, HC.y+1.0, HC.z-.06), (HC.x+c, HC.y+1.25, HC.z-.10), q, .018, 14, 'borr', 1.9) for a, c, q in ((-3.6, -1.0, .34), (-1.0, 2.6, .42))]; b.obj('andaime')
    b = B(); b.rolo('ferro', (0, 0, 0), (0, 0, -.16), .007, 6, 1.6); b.rolo('lata', (0, 0, -.16), (0, 0, -.24), .085, 14, (1.5, .5, .4), .03); [b.rolo('ferro', (math.cos(a)*.075, math.sin(a)*.075, -.24), (math.cos(a)*.075, math.sin(a)*.075, -.44), .007, 5, 1.5) for a in np.arange(6)*1.047]; b.rolo('lamp', (0, 0, -.25), (0, 0, -.43), .050, 12, 1., .045); b.rolo('lata', (0, 0, -.44), (0, 0, -.49), .085, 14, (1.5, .5, .4)); G_['lampt'] = b.obj('lampiao_teto', (HC.x-1.75, HC.y+.75, HC.z-.10))
    im = Image.new('RGBA', (900, 420), (0, 0, 0, 0)); escrita(ImageDraw.Draw(im), 60, 130, 230, '#e9e2cc')   # TÉO nos remendos antigos
    for i, (y, z, w) in enumerate(((-1.95, .95, .95), (2.2, -1.1, .8))): h = w*420/900; o = decalque('marca_t%d' % i, im, [(PX+.040, HY+y+h/2, HZ+z-w/2), (PX+.040, HY+y+h/2, HZ+z+w/2), (PX+.040, HY+y-h/2, HZ+z+w/2), (PX+.040, HY+y-h/2, HZ+z-w/2)]); o.parent = EIXO
    luz = [o for o in sc.objects if o.name.startswith('luz_buraco')]; G_['ceu_t'] = []
    for o in luz[:1]:
        c = o.copy(); c.data = o.data.copy(); sc.collection.objects.link(c); c.parent = EIXO; c.name = 'ceu_teto'; G_['ceu_t'].append(c)
        for v in c.data.vertices: v.co = V((PX-.75, HY+(v.co.y-HY)*2.3, HZ+(v.co.z-HZ)*2.3))
    ch = [o for o in sc.objects if o.name.startswith('casca')][0]; import bmesh; bm = bmesh.new(); bm.from_mesh(ch.data)   # a casca abre só em cima do buraco dele
    fr = [q for q in bm.faces if (V((q.calc_center_median().x-HC.x, q.calc_center_median().y-HC.y))).length < 3.3]; bmesh.ops.delete(bm, geom=fr, context='FACES'); bm.to_mesh(ch.data); bm.free()
    GR['teto'] = [o for o in sc.objects if o not in a0]
def prepara():
    """liga o teto novo, apaga a oficina da parede, deita o Téo no EIXO"""
    'luva' in G_ and [setattr(n, 'image', G_['luva'][k]) for k, n in G_['fno'].items()]
    coisas(); monta_teto(); limpa(('teto',)); [setattr(o, 'hide_render', True) for o in sc.objects if o.name.startswith(('trapo', 'pano_rasgado'))]
    for o in (teo.raiz, G_['paraf'], *[q.o for q in (G_['tira'], G_['toco'], G_['no'], *G_['franja'])]):
        if o.parent is None: o.parent = EIXO
    [setattr(o, 'hide_render', True) for o in big.raiz.children_recursive] if False else None
    L = G_['lt'] = dict(az=lampada(P((PX+.16, HY, HZ)), AZ, 46, .30), fo=lampada(HC, FO, 0, .05), lam=lampada(HC+V((-1.75, .60, -.42)), '#ffb45a', 22, .06), cid=lampada(HC+V((-1.2, -1.7, -1.7)), '#ff9c58', 60, .5), fri=lampada(HC+V((1.7, -1.9, -.45)), '#cfdcf0', 62, .4), cara=lampada(HC, AZ, 0, .18))
GF = -PI/2; BAT = (0., .42, .63); T0 = .95; T1 = 3.42; T2 = 4.72; T_CAI = T2+BAT[1]; T_VOLTA = 8.35; T_PEITO = T_VOLTA+.36; T_TOC = 12.15; T_SOBE = 13.75; FIMT = 15.4
BO_ = (.315, -.035, -.17)   # boca do bolso do peito, na conta da parede
CORTE = dict(largo=0., poco=3.05, ouve=6.05, volta=7.95, mao=9.85, rosto=11.45, sobe=T_SOBE)
RZT = lambda c: {k: v for k, v in c.items()}
def deita(t, f, **q):
    """pose base: deitado no banco, joelhos dobrados, pés no banco, respiração na barriga"""
    p = dict(quadril=(0, 0, .885), inclina=.03+.010*math.sin(t*2.1), peE=(-.13, .118, .235), peD=(.13, .118, .200), bicoE=PI/2, bicoD=PI/2, cotE=(-1, .5, -.5), cotD=(1, .5, -.5), queixo=.02, olhar=0., cabeca=.02*math.sin(t*1.3), rosto=dict(boca='traco'), pano=(.02+.015*math.sin(t*2.7), .02, .02)); p.update(q); pos = p.pop('pos', (PX+BANCO-.128, HY+.02, CHAO))
    for c in 'ED': F = p.get('dedos'+c, .45); F = F if hasattr(F, '__len__') else (F,)*5; p['dedos'+c] = tuple(max(0, min(1, x+.04*math.sin(t*3.1+k*1.3+(c == 'D')))) for k, x in enumerate(F))
    if teo.raiz.parent is None: teo.raiz.parent = EIXO
    em(teo, pos, GF, **p)
BORDA = [V((PX-.075, HY+u*1.02, HZ+v*1.02)) for u, v in RB]
def brasa_(a, b): n_ = len(BORDA); L = [P(BORDA[int(i) % n_].lerp(BORDA[(int(i)+1) % n_], i % 1)) for i in np.linspace(b, a, 34)]; EF.append(['costura']+L); return L[-1]
def solda_mao(t, f, s0, tam_=1., liga=1.):
    """a mão direita corre a borda com a chama; devolve o ponto da emenda no mundo e onde a mão fica (na parede)"""
    n_ = len(BORDA); p = BORDA[int(s0) % n_].lerp(BORDA[(int(s0)+1) % n_], s0 % 1); j = V((.02*math.sin(f*1.1), .014*math.sin(f*1.7), .012*math.sin(f*2.3))); return p, p+V((.19, -.02, -.03))+j*liga
def fogo_mao(t, f, p, k, tam_=.05):
    fk = fogo_(f); h = P(mao(teo, 'D')); L = G_['lt']['fo']; L.data.energy = 13*fk*k*(1.5 if f % 5 < 2 else .8); L.location = h+V((-.02, -.06, .02))
    if k > .03: ef('fogo', tuple(h), tam_*fk*k); ef('jato', tuple(h), tuple(P(p)), .030*fk*k); ef('solda', tuple(P(p)), .42*k)
_a = X_[X_.index('def arruma('):X_.index('def aponta(')]; exec(_a.replace('cam.matrix_world.translation', '(RT.inverted()@cam.matrix_basis.translation)').replace('P_.matrix_world = M_', 'P_.matrix_basis = M_'), globals())   # o pano se vira para a câmera: aqui ela também entra no espaço da parede
def cidade_viva(t): d9.anima_cidade(t+19.5)
def atua(t, f, pl):
    """o que o Téo, o parafuso e as luzes fazem em cada momento"""
    L = G_['lt']; bat = [b_+x for b_ in (T0, T1, T2) for x in BAT]+[-1.85+x for x in BAT]; ult = min(abs(t-x) for x in bat); cai = t-T_CAI; L['cara'].data.energy = 0; G_['paraf'].hide_render = False
    if t < CORTE['ouve']:
        s0 = 20.6-min(1., max(0, (t+16.5)/(16.5+T_CAI)))*4.4; p, md = solda_mao(t, f, s0); brasa_(s0, 21.2); d_ = longe_da_parede(t, (-1.85, T0, T1, T2), .11); toque = V((PX+.015, HY+.53, HZ-.04)); beira = V((PX+.02, HY+.43, HZ-.02)); ponta = toque.lerp(beira, e(t, T2+.12, T_CAI))+V((d_, .010*math.sin(t*2), -.2*d_)); hm = ponta+V((.118, .004, -.030)); solto = cai > 0
        if solto: hm = V((PX+.15, HY+.36, HZ-.04)).lerp(V((PX+.24, HY+.24, HZ-.10)), e(cai, 0, .18)).lerp(V((PX+.33, HY+.40, HZ-.26)), e(cai, .30, .85))
        gin = .03*math.sin(max(0., 1-ult/.22)*PI) if ult < .22 else 0.; ri = dict(boca='sorriso', sobr=-.35, sobry=.15, olho=.80, px=.35, py=.1)
        deita(t, f, maoDw=tuple(md if not solto else V(md).lerp(V((PX+.36, HY-.42, HZ-.20)), e(cai, .06, .45))), dedosD=MA['cinco'] if not solto else MA['aberta'], maoEw=tuple(hm), dedosE=(.62, .74, .80, .85, .55) if not solto else MA['aberta'], olhar=.20-.20*e(cai, .02, .2), cabeca=.05*math.sin((t-T0)*2*PI/1.38)*(cai < 0), queixo=.02+gin-.06*e(cai, .05, .3), inclina=.03+.10*e(cai, .02, .2)*(1-e(cai, .5, .9)), rosto=ri if cai < .03 else dict(boca='o', olho=1.25, sobr=.35, sobry=.95, px=0, py=.1))
        if not solto: arruma(aponta(V(mao(teo, 'E'))+V((-.010, -.002, .004)), (-1, -.05, .22), t*.5), tira=False)
        else: # escapa da mão e cai PARA CIMA: devagar no começo, depois puxado para dentro da luz
            u = cai/.80; o = beira+V((.03, .02, 0)); o = V((o.x-.10*u-1.05*max(0, u)**2.4, mix(o.y, HY+.04, e(u, 0, .8)), mix(o.z, HZ+.08, e(u, 0, .8)))); arruma(Matrix.Translation(o)@Matrix.Rotation(cai*11, 4, 'Y')@Matrix.Rotation(cai*6+1., 4, 'X'), tira=False, some=u > 1.0)
        fogo_mao(t, f, p, 1-e(cai, .02, .22), .050 if pl == 'largo' else .036)
        for x in bat: # cada batida cospe chama na emenda
            a_ = t-x
            if 0 <= a_ < .30 and x < T_CAI+.01: k = (1-a_/.30)**.8; [ef('fogo', tuple(P(BORDA[int(i) % 30])), .060*k*w_*(1. if pl == 'largo' else .7)) for i, w_ in ((s0+.9, 1.), (s0+2.2, .7))]; L['fo'].data.energy += 18*k
    elif t < CORTE['volta']: # nada cai de volta. ele espera, vira a orelha para o buraco
        q = t-CORTE['ouve']; o_ = e(q, .55, .95); brasa_(16.2, 21.2); L['fo'].data.energy = 0; pis = dict(boca='traco', sobr=.30, sobry=.8, px=.0, py=.2, olho=1.05)
        deita(t, f, maoDw=(PX+.40, HY-.36, HZ-.24), maoEw=tuple(v3((PX+.33, HY+.40, HZ-.26), (PX+.36, HY+.30, HZ+.16), o_)), dedosD=MA['aberta'], dedosE=tuple(v3(MA['aberta'][:3], (.10, .08, .12), o_))+(.2, .15), palmaE=.9*o_, inclina=.03+.09*o_, olhar=.34+.46*o_, cabeca=.08*o_, queixo=-.04, rosto=pis if q < .5 else dict(boca='o', sobr=.2, sobry=.75, olho=1.12, px=-.8*o_, py=.2)); arruma(Matrix.Translation((PX, HY, HZ-90)), tira=False, some=True)
    elif t < CORTE['mao']: # o buraco devolve: desce rodando com o pano aberto e bate no peito dele
        q = t-T_VOLTA; u = q/.36; brasa_(16.2, 21.2); L['fo'].data.energy = 0; ps = e(t, T_PEITO-.04, T_PEITO+.08); de = math.exp(-max(0, t-T_PEITO)*5)*(t > T_PEITO); ol = e(t, T_PEITO+.30, T_PEITO+.60)
        deita(t, f, maoDw=tuple(v3((PX+.40, HY-.36, HZ-.24), (PX+.50, HY-.40, HZ-.52), ps)), maoEw=tuple(v3((PX+.36, HY+.30, HZ+.16), (PX+.46, HY+.46, HZ-.12), ps)), dedosD=MA['aberta'], dedosE=MA['aberta'], inclina=.12-.05*ps+.10*de+.16*ol, olhar=.80*(1-e(t, T_VOLTA-.10, T_VOLTA+.15))+.22*ol, queixo=-.04+.10*de+.42*ol, quadril=(0, .012*de, .885), rosto=dict(boca='o', sobr=.2, sobry=.75, olho=1.12, px=-.5) if t < T_PEITO else dict(boca='dentes', olho=.1, sobr=-.3) if t < T_PEITO+.16 else dict(boca='o', olho=1.25, sobr=.35, sobry=.95, py=-.8*ol))
        pe_ = V((PX+BANCO-.115-.135-.05*ol, HY+.005, CHAO+1.10)); o = V((PX-.25, HY-.02, HZ+.02)).lerp(pe_, max(0, u)**1.8) if u < 1 else pe_+V((-.035*abs(math.sin(min(1, (t-T_PEITO)/.30)*PI*2))*max(0, 1-(t-T_PEITO)/.30), 0, 0)); gi = (1-min(1, max(0, u)))*9.
        arruma(Matrix.Translation(o)@Matrix.Rotation(.5+gi*.3, 4, 'X')@Matrix.Rotation(gi, 4, 'Y'), balanco=(-.10*(u < 1), .04), solto=False, some=u < 0, comp=.150)
    elif t < CORTE['rosto']: # o pano do buraco ao lado da ponta do cachecol: iguais
        w_ = t-CORTE['mao']; ju = e(w_, .40, .95); L['fo'].data.energy = 0; L['cara'].location = P((PX-.30, HY-.22, HZ+.10)); L['cara'].data.energy = 9.; x_ = PX+BANCO-.115
        hE = V((x_-.27, HY+.10+.05*(1-ju), CHAO+1.26)); hD = V((x_-.28, HY-.10-.06*(1-ju), CHAO+1.23)); pE = V((x_-.27-.036, HY+.045, CHAO+1.09))
        R_ = Matrix.Rotation(-GF, 3, 'Z'); lo = lambda p_: tuple(R_@(V(p_)-V((x_, HY-.02, CHAO))))
        deita(t, f, maoEw=tuple(hE), maoDw=tuple(hD), cotE=(-1, .3, -.8), cotD=(1, .3, -.8), palmaE=.2, palmaD=-.2, dedosE=(.55, .62, .72, .80, .45), dedosD=(.55, .62, .72, .80, .45), inclina=.22, queixo=.46, ponta=lo(pE), pega=lo(hE+V((-.034, -.030, -.010))), pano=(0, .02, 0), rosto=dict(boca='traco', olho=.92, sobr=-.30, sobry=.35, px=.35*math.sin(min(1., w_/.9)*2*PI), py=-.8) if w_ < 1.02 else dict(boca='o', olho=1.28, sobr=.4, sobry=1., py=-.75)); arruma(aponta(V(mao(teo, 'D'))+V((-.046, .030, -.006)), (-.1, -1, .10), .4), balanco=(.0, .006*math.sin(t*2.7)), comp=.140)
    elif t < T_SOBE: # olha para dentro do buraco. toc… toc-toc
        q = t-CORTE['rosto']; toc = [t-T_TOC-x for x in BAT]; pul = sum(math.exp(-a_*13)*math.sin(min(a_, .24)*13) for a_ in toc if a_ > 0); re = e(t, T_TOC+.02, T_TOC+.14); va = e(t, T_TOC+1.0, T_TOC+1.58); bo, en, vD = e(t, T_TOC+.76, T_TOC+1.02), e(t, T_TOC+1.02, T_TOC+1.17), e(t, T_TOC+1.17, T_TOC+1.62); brasa_(16.2, 21.2)   # guarda o parafuso no bolso do avental (bo leva a mão, en enfia) e só então sobe os braços
        mD_ = v3(v3((PX+.36, HY-.24, HZ-.20), (PX+BO_[0], HY+BO_[1], HZ+BO_[2]), bo), (PX+BO_[0]+.01, HY+BO_[1], HZ+BO_[2]-.06), en)
        deita(t, f, pos=(PX+BANCO-.115-.10*vD, HY-.02, CHAO), maoDw=tuple(v3(mD_, (PX+.05, HY-.35, HZ+.27), vD)), maoEw=tuple(v3((PX+.34, HY+.22, HZ-.16), (PX+.05, HY+.35, HZ+.27), va)), dedosD=.5 if vD < .3 else MA['garra'], dedosE=.5 if va < .3 else MA['garra'], inclina=.10+.06*re+.34*vD, queixo=.08*(1-re)-.16*vD, olhar=0, cabeca=.10*e(t, T_TOC+.70, T_TOC+.95)*(1-va), rosto=dict(boca='traco', olho=1.02, sobr=.30, sobry=.6, py=mix(-.5, .1, e(q, .1, .5))) if t < T_TOC else dict(boca='o', olho=1.3-.02*pul, sobr=.4, sobry=1., py=.15) if t < T_TOC+1.0 else dict(boca='traco', olho=1.1, sobr=-.45, sobry=.3, py=.3))
        L['fo'].data.energy = 0; L['cara'].location = P((PX-.30, HY-.22, HZ+.10)); L['cara'].data.energy = 10.*(1+1.6*max(0, pul)); arruma(aponta(V(mao(teo, 'D'))+V((-.02+.20*en, 0, .01-.03*en)), (-.4, -1+.9*bo, .1-1.*bo), .4), balanco=(-.02, .01), comp=.14-.11*en, some=en > .97)
    else: # senta debaixo da luz e enfia a cabeça
        q = t-T_SOBE; zb = HC.z-BANCO; teo.raiz.parent = None; so = e(q, .05, .75); so2 = e(q, .80, 1.45); pas = .018*math.sin(q*PI*3)*(1-so2); L['fo'].data.energy = 0; mE, mD = P((PX+.045, HY+.47, HZ-.02)), P((PX+.045, HY-.47, HZ-.02))
        em(teo, (HC.x+.10-.07*so, HC.y+.01, zb), GF, quadril=(pas, .02, .13+.05*so+.22*so2), inclina=mix(-.16, .05, so), maoEw=tuple(mE), maoDw=tuple(mD), cotE=(-.5, .5, -1), cotD=(.5, .5, -1), dedosE=MA['garra'], dedosD=MA['garra'], peE=(-.17, mix(-.42, -.02, so2), .0), peD=(.17, mix(-.36, .12, so2), .0), queixo=-.40+.25*so, olhar=.10*math.sin(q*2.5), rosto=dict(boca='traco', olho=1.1, sobr=-.3, sobry=.4, py=.6), pano=(.02, -.03, .05+.05*so+.02*math.sin(q*9))); arruma(Matrix.Translation((PX, HY, HZ-90)), some=True)
def camera_teto(t, f, pl, q):
    tr = lambda a, k, v=9.: k*math.exp(-(t-a)*v) if t > a else 0.; W = lambda x, y, z: tuple(HC+V((x, y, z))); fri, qui = '#c4d4e8', '#ecd6c4'
    if pl == 'largo': c = spline([(0., W(-.62, -2.45, -.66), W(.0, .20, -.48), 23.), (3.2, W(-.55, -2.00, -.62), W(.06, .15, -.42), 25.)], t); fo, tin, la = (2.8, .7), fri, (-.4, .35, .8)
    elif pl == 'poco': c = spline([(0., W(-.02, .0, 1.34), W(.02, .0, -1.), 14.6), (3., W(.02, .0, 1.24), W(.06, .0, -1.), 15.4)], q); fo, tin, la = (1.70, .7), qui, (.2, .7, .6)
    elif pl == 'ouve': c = spline([(0., W(.12, -1.42, -.42), W(.10, .02, -.44), 23.), (1.9, W(.16, -1.28, -.42), W(.13, .02, -.44), 24.5)], q); fo, tin, la = (1.4, .75), fri, (-.3, .3, .9)
    elif pl == 'volta': c = spline([(0., W(-.92, -1.22, -.24), W(.02, .02, -.30), 19.), (1.9, W(-.82, -1.08, -.22), W(.06, .02, -.42), 21.)], q); fo, tin, la = (1.7, .75), fri, (.3, .3, .9)
    elif pl in ('mao', 'rosto'): # de dentro do buraco, uma tomada só: as duas pontas iguais, depois sobe para o rosto dele
        c = spline([(0., W(-.15, .0, .52), W(-.12, .0, -1.), 26.), (1.35, W(-.14, .0, .47), W(-.11, .0, -1.), 26.5), (2.15, W(.06, .0, .92), W(.10, .0, -1.), 23.5), (3.0, W(.12, .0, .95), W(.16, .0, -1.), 24.5), (3.9, W(.10, .0, 1.08), W(.14, .0, -1.), 20.)], t-CORTE['mao']); z_ = e(t, CORTE['mao']+1.3, CORTE['mao']+2.1); fo, tin, la = (mix(.66, 1.42, z_), .7), '#e2dcd2', (.1, .8, .5)
    else: c = spline([(0., W(-1.35, -1.75, -.98), W(-.05, .0, -.32), 19.5), (1.65, W(-1.18, -1.50, -.94), W(-.02, .0, -.24), 21.)], q); fo, tin, la = (2.1, .72), fri, (.2, .2, .95)
    k = tr(T_PEITO, .02)*(pl == 'volta')+sum(tr(T_TOC+x, .016, 14.) for x in BAT)*(pl == 'rosto'); mira(V(c[:3])+treme(f, k), V(c[3:6]), float(c[6]), (.012*math.sin(t*.9) if pl not in ('poco', 'mao', 'rosto') else .02*math.sin(t*.8)), tin, la, .80); EXTRA['foco'] = fo
def teto(t, f, novo):
    if novo: prepara()
    cidade_viva(t); pl = max((v, k) for k, v in CORTE.items() if v <= max(0, t))[1]; q = t-CORTE[pl]; camera_teto(t, f, pl, q); atua(t, f, pl); poco = pl in ('poco', 'mao', 'rosto'); L = G_['lt']; L['az'].data.energy = 0 if poco else 46*(1+.05*math.sin(t*7)); [setattr(o, 'hide_render', poco) for o in G_['ceu_t']]
    L['fri'].location = HC+V(dict(volta=(-1.1, -1.5, -.30), sobe=(-1.3, -1.7, -.80), ouve=(.2, -1.7, -.42)).get(pl, (1.7, -1.9, -.45))); L['fri'].data.energy = dict(volta=44, sobe=66, ouve=46).get(pl, 62)
    if pl == 'poco': L['cara'].location = P((PX-.30, HY-.22, HZ+.10)); L['cara'].data.energy = 11.
    if pl in ('largo', 'ouve', 'volta', 'sobe'): ef('buraco', tuple(HC), .55, V((.02, .04, -1)), dict(largo=.30, ouve=.16, volta=.18, sobe=.34)[pl]); ef('brilho_buraco', tuple(HC), .24)
    G_['lampt'].rotation_euler = (.05*math.sin(t*2.2), .06*math.sin(t*1.7), 0); bp = HC+V((1.02, .60, -PISO)); al = P(mao(teo, 'E')) if teo.raiz.parent else HC; big.pose(tuple(bp), -1.05, alvo=tuple(al), t=t, senta=1., late=.8*abs(math.sin(t*15))*(T_TOC < t < T_TOC+.9), abana=.8 if t < T_CAI else .15); [setattr(o, 'hide_render', False) for o in big.raiz.children_recursive if o.type == 'MESH']
    EXTRA['ganho'] = 1.10
    if pl == 'sobe': EXTRA['clarao'] = .30*e(q, 1.35, 1.66)
CAMINHO_T = [(0., (22, -168, 138), (0, -20, 44), 19), (3., (17.5, -128, 110.5), (0, 2, 50), 19), (6., (10.5, -91, 87.5), (0, 14, 46), 18), (8.3, (5.8, -67, 75.8), (0, 18, 42), 17), (10.6, (2.2, -51.5, 73.9), (-1.2, -6, 60), 17), (12.8, (-.9, -41.6, 75.3), (-3.8, -26, 74.6), 17.5), (14.8, (-2.4, -36.7, 77.55), (-4.6, -31.6, 78.35), 18), (16.5, tuple(HC+V((-.62, -2.45, -.66))), tuple(HC+V((.0, .20, -.48))), 23.)]
def voo(t, f, novo):
    if novo: prepara(); cria_fora(); [setattr(a_[1], 'hide_render', False) for a_ in d9.ANIMA if a_[1].name == 'gente0.067']
    [setattr(o, 'hide_render', t > 10.2) for o in GR['fora']]; tt = t-16.5; cidade_viva(tt); atua(tt, f, 'largo'); L = G_['lt']; L['az'].data.energy = 46*(1+.05*math.sin(tt*7)); [setattr(o, 'hide_render', t < 7.9) for o in G_['ceu_t']]
    c = spline(CAMINHO_T, t); ch = e(t, 13., 16.4); mira(V(c[:3])+V((.05*math.sin(t*1.1), 0, .04*math.sin(t*.9+1)))*(1-e(t, 13., 16.)), V(c[3:6]), float(c[6]), .025*math.sin(t*.45+.3)*(1-e(t, 11., 16.)), '#c4d4e8', tuple(v3((-.9, -.1, .2), (-.4, .35, .8), ch)), mix(.62, .80, ch)); dd = V((.45, 1, .04)).normalized(); d9.anima_cidade(t+3, (V((7., -46, 65.5))-dd*5*14.2, dd, 5.))
    if t < 7.6: EF.clear()
    else: ef('buraco', tuple(HC), .55, V((.02, .04, -1)), .45); t > 12.5 and ef('brilho_buraco', tuple(HC), .24)
    if t < 6.: [ef('nuvem', p, r_, a_) for p, r_, a_ in (((7, -146, 116), 11, .75), ((30, -138, 112), 14, .7), ((-12, -118, 100), 16, .6), ((40, -104, 94), 19, .55), ((4, -106, 84), 11, .45), ((-46, -70, 98), 26, .45), ((58, -30, 104), 30, .4))]
    ares(t); G_['lampt'].rotation_euler = (.05*math.sin(tt*2.2), .06*math.sin(tt*1.7), 0); big.pose(tuple(HC+V((1.02, .60, -PISO))), -1.05, alvo=tuple(P(mao(teo, 'E'))), t=tt, senta=1., abana=.8); EXTRA['ganho'] = mix(1.38, 1.10, e(t, 5.6, 9.2))
    if t < 9.4: EXTRA['ceu'] = 1
    if t > 14.: EXTRA['foco'] = (2.8, .7*e(t, 14.6, 16.4))
FN = dict(voo=voo, teto=teto)
def toques(a, b, passo):
    """prova de que o Téo não atravessa o banco, o teto nem o andaime, e de que a câmera tem folga: conta triângulos que se cruzam por peça"""
    from mathutils.bvhtree import BVHTree as BT
    arv = lambda o: BT.FromPolygons([o.matrix_world@v.co for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons]); fx = None; ruim = {}; ant = None
    for f in range(a, b, passo):
        EF.clear(); EXTRA.clear(); c, i = ('voo', 492) if f < 987 else ('teto', 987); novo = fx is None or ant != c; ant = c; FN[c]((f-i)/30, f, novo); bpy.context.view_layer.update()
        if fx is None: fx = {o.name.split('.')[0]: arv(o) for o in GR['teto'] if o.type == 'MESH' and o.name.startswith(('teto', 'andaime'))}
        for nm, L in (('teo', teo.raiz.children_recursive), ('cão', big.raiz.children_recursive), ('paraf', [G_['paraf']])):
            for o in L:
                if o.type != 'MESH' or o.hide_render: continue
                x = arv(o)
                for k, v in fx.items():
                    n = v.overlap(x)
                    if n: q = sum((o.matrix_world@x_ for x_ in [o.data.polygons[j].center for _, j in n]), V())/len(n)-HC; ruim.setdefault((nm, k, o.name), []).append((f, len(n), [round(y, 2) for y in q]))
        p = cam.matrix_world.translation; d = min(v.find_nearest(p)[3] for v in fx.values())
        if d < .12: ruim.setdefault('câmera', []).append((f, round(d, 2)))
    for k, v in ruim.items(): print('TOCA', k, len(v), v[0], v[-1], flush=True)
    print('TOQUES fim', len(ruim), flush=True)
# ==== fim do teto ====
if SERV_:
    PA = ARGV_[1]; os.makedirs(PA+'/fila', exist_ok=True); print('pronto', flush=True)
    while True:
        L_ = sorted(x for x in os.listdir(PA+'/fila') if not x.endswith('.t'))
        if 'sair' in L_: break
        if not L_: time.sleep(.3); continue
        p_ = open(PA+'/fila/'+L_[0]).read().split(); os.remove(PA+'/fila/'+L_[0])
        try: x_ = open(os.path.join(AQ_, 'solda_teto.py')).read(); exec(compile(x_[x_.index('# ==== teto: daqui'):x_.index('# ==== fim do teto')], 'solda_teto', 'exec'), globals()); (varre if p_[0] == 'varre' else toques if p_[0] == 'toques' else lambda *a: roda(p_[0], *a))(*[int(x) for x in p_[1:]]); print('FEITO', p_[1:], flush=True)
        except Exception: traceback.print_exc(); sys.stderr.flush(); print('ERRO', flush=True)
else: SERV = False; roda(ARGV_[1], *[int(x) for x in ARGV_[2:]])
