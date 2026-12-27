"""EPISÓDIO 1, "Não Fecha", em movimento. python ep1.py <pasta> <a> <b> [passo] [largura] [amostras]   ·   python ep1.py <pasta> servidor: fica aberto e atende <pasta>/fila/* = "destino a b passo largura amostras", relendo este arquivo a cada pedido.
Saída: <pasta>/NNN.exr + pontos_*.json; acaba.py desenha poderes, céu e borrão; ep1_monta.py põe textos e som.
Tudo é um lugar só: a mesma cidade em todas as cenas, e a luz de cada poder nasce onde a mão está."""
import sys, os, time, json, math, traceback; PA = sys.argv[1]; SERV = sys.argv[2] == 'servidor'; ARGS = sys.argv[2:]
sys.argv = ['quadros.py', PA, '1', 'rapido']; AQ = os.path.dirname(os.path.abspath(__file__)); T_ = open(os.path.join(AQ, 'quadros.py')).read(); T_ = T_[:T_.index("print('mundo'")]
T_ = T_.replace("for y in np.arange(-62, -20.4, 2.3):", "for y in np.arange(-36, -20.4, 2.3):").replace("for z in np.arange(0, 82, 2.5):", "for z in np.arange(52, 80, 2.5):").replace("for y in np.arange(-60, -20, 6.): b.caixa('ferro', (PX+.0, y-.14, 26)", "for y in np.arange(-35, -20, 7.): b.caixa('ferro', (PX+.0, y-.14, 52)").replace("for z in np.arange(28, 78, 12) if not", "for z in np.arange(53, 76, 12) if y < -21 and not").replace("d9.ar()", "d9.ar('alto')")   # a parede do buraco vira um painel pendurado no teto, para o drone ver a cidade toda
exec(compile(T_, 'quadros', 'exec'), globals()); r.use_persistent_data = True; sc.view_layers[0].use_pass_object_index = True; sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 2
from elenco_doca9 import Bigorna
d9.leve()
for a_ in [a for a in d9.ANIMA if a[1].name in ('gente0.071', 'gente1.015', 'gente4.034')]: d9.ANIMA.remove(a_); bpy.data.objects.remove(a_[1])   # os três que a varredura ainda pegou
print('mundo', round(time.time()-t0) if 't0' in globals() else '', flush=True)
# ==== daqui para baixo é relido a cada pedido do servidor ====
CENAS = [('poderes', 0, 285), ('muro', 285, 492), ('drone', 492, 987), ('solda', 987, 1287)]   # apresentação. Falta voltar com ('cabo', 108 quadros) e ('mercado', 90), mais lentos e sem bonde na parede
for i, h in enumerate((teo, lia, mag, con, *POVO), 1): [setattr(o, 'pass_index', i) for o in h.raiz.children_recursive]
e = lambda t, a, b: suave(lim((t-a)/(b-a))); v3 = lambda a, b, u: V(a).lerp(V(b), u); sen = lambda t, w, k=1., fase=0.: k*math.sin(t*w+fase)
def treme(f, k): return V((math.sin(f*2.13)+.6*math.sin(f*3.71+1), math.sin(f*2.57+2)*.5, math.sin(f*2.91+4)+.6*math.sin(f*4.3)))*k
def fogo_(f, k=1.): return k*(.86+.14*math.sin(f*1.7)+.10*math.sin(f*2.9+1))
G_ = globals().get('G_', {}); VEL = {}; EXTRA = {}
if 'gaiv' not in G_: import types; m_ = types.ModuleType('d9b'); x_ = open(d9.__file__).read(); i_ = x_.index('def m_gaivota'); exec(x_[i_:x_.index('def fora()')], d9.__dict__); G_['gaiv'] = d9.m_gaivota(); [setattr(a_[1], 'data', G_['gaiv']) for a_ in d9.ANIMA if a_[0] == 'ave']
def spline(K, t):
    """caminho liso (Hermite monótono não: Catmull-Rom com tempos) por pontos (t, valores...)"""
    K = [(k[0], np.array(sum((list(x) if hasattr(x, '__len__') else [x] for x in k[1:]), []), float)) for k in K]; t = max(K[0][0], min(K[-1][0], t)); i = max(0, min(len(K)-2, sum(1 for k in K if k[0] <= t)-1)); (a, p), (b, q) = K[i], K[i+1]; h = b-a; u = (t-a)/h
    m = lambda j: np.zeros_like(p) if j in (0, len(K)-1) and j else ((K[1][1]-K[0][1])/(K[1][0]-K[0][0]) if j == 0 else (K[j+1][1]-K[j-1][1])/(K[j+1][0]-K[j-1][0])); return p*(2*u**3-3*u*u+1)+m(i)*h*(u**3-2*u*u+u)+q*(3*u*u-2*u**3)+m(i+1)*h*(u**3-u*u)
COST = [V((PX+.03, HY+u*1.03, HZ+v_*1.03)) for u, v_ in RB]
def costura(t0_, t1_):
    """a solda: pedaço da borda do buraco que já está em brasa"""
    n_ = len(COST); a = [COST[int(i) % n_].lerp(COST[(int(i)+1) % n_], i % 1) for i in np.linspace(t0_, t1_, 14)]; EF.append(['costura']+a); return a[-1]
FAC = dict(calma=lambda u: u*u*(3-2*u), sai=lambda u: 1-(1-u)**3, entra=lambda u: u**2.6, bate=lambda u: u**4, reto=lambda u: u, passa=lambda u: (lambda q: q*q*(3-2*q))(u)+.10*math.sin(u*math.pi*2)*(1-u))
def toca(K, t):
    """K = [(tempo, facilidade, dict)]: cada valor vai do quadro-chave anterior ao próximo; o que não muda fica"""
    ac = {}; ks = set().union(*[k[2] for k in K]); o = {}
    for n in ks:
        L = [(k[0], k[1], k[2][n]) for k in K if n in k[2]]
        if t <= L[0][0]: o[n] = L[0][2]; continue
        if t >= L[-1][0]: o[n] = L[-1][2]; continue
        i = max(j for j in range(len(L)) if L[j][0] <= t); a, b = L[i], L[i+1]; u = FAC[b[1]]((t-a[0])/(b[0]-a[0])); A, B_ = a[2], b[2]
        if isinstance(A, dict) or isinstance(A, str): o[n] = A if t < b[0]-.02 else B_
        elif hasattr(A, '__len__') or hasattr(B_, '__len__'): A = A if hasattr(A, '__len__') else (A,)*len(B_); B_ = B_ if hasattr(B_, '__len__') else (B_,)*len(A); o[n] = tuple(x+(y-x)*u for x, y in zip(A, B_))
        else: o[n] = A+(B_-A)*u
    return o
def age(h, K, t, f, **mais):
    """toca a pose: posição, mãos e pés em pontos do mundo; dedos, respiração e pano com vida própria"""
    p = toca(K, t); pos, giro = p.pop('pos'), p.pop('giro'); R_ = Matrix.Rotation(-giro, 3, 'Z')
    for c in 'ED':
        if 'pe'+c+'w' in p:
            a_, b_ = V(toca([(k[0], k[1], {'q': k[2]['pe'+c+'w']}) for k in K if 'pe'+c+'w' in k[2]], t-.035)['q']), V(toca([(k[0], k[1], {'q': k[2]['pe'+c+'w']}) for k in K if 'pe'+c+'w' in k[2]], t+.035)['q']); vv = (b_-a_).length/.07; q = R_@(V(p.pop('pe'+c+'w'))-V(pos)); q.z += min(.13, vv*.045); p['pe'+c] = tuple(q); p['bico'+c] = p.get('bico'+c, 0)-min(.5, vv*.14)
        for n in ('dedos'+c,): F = p.get(n, .4); F = F if hasattr(F, '__len__') else (F,)*5; p[n] = tuple(max(0, min(1, x+.045*math.sin(t*3.1+k*1.3+(c == 'D')))) for k, x in enumerate(F))
    q = p.get('quadril', (0, 0, .885)); p['quadril'] = (q[0], q[1], q[2]+.004*math.sin(t*2.6)); p.update(mais); em(h, tuple(pos), giro, **p)
def solta(o):
    if o.animation_data: o.animation_data_clear()
# ---------- a oficina pendurada: tudo que o Téo usa ----------
if 'oficina' not in GR:
    a0 = set(sc.objects); g_ = np.random.default_rng(31); b = B(); q = V((PX+.30, -23.1, 63.))
    b.caixa('lata', q+V((-.20, -.42, 0)), q+V((.22, .42, .34)), (1.4, .55, .45)); b.caixa('lata', q+V((-.22, -.44, .30)), q+V((.24, .44, .40)), (1.5, .6, .5)); b.rolo('ferro', q+V((0, -.18, .50)), q+V((0, .18, .50)), .022, 8, 1.6); [b.rolo('ferro', q+V((0, y, .38)), q+V((0, y, .50)), .018, 6, 1.6) for y in (-.18, .18)]   # caixa de ferramentas
    [b.rolo('zinco', (PX+x, y, 63.), (PX+x, y, 63.+h), r_, 14, c, r_*1.12) for x, y, h, r_, c in ((1.55, -23.0, .30, .15, 1.3), (1.30, -22.5, .22, .11, (1.6, 1.2, .5)), (.95, -22.2, .46, .13, (.6, 1.3, 1.5)))]; b.rolo('borr', (PX+.02, -22.6, 64.9), (PX+.10, -22.6, 64.9), .34, 26, 1.8); b.rolo('chapa', (PX+.02, -22.6, 64.9), (PX+.12, -22.6, 64.9), .20, 20)
    [b.rolo('borr', (PX+.12+.02*k, -22.6+math.cos(a)*(.24+.025*k), 64.9+math.sin(a)*(.24+.025*k)), (PX+.12+.02*k, -22.6+math.cos(a+.45)*(.24+.025*k), 64.9+math.sin(a+.45)*(.24+.025*k)), .020, 6, (3., 1.2, .8) if k == 1 else 2.) for k in range(3) for a in np.arange(14)*.45]   # rolo de cabo
    [b.caixa(('chapa', 'zinco', 'lata')[i % 3], (PX+.10+.05*i, -22.1-.05*i, 63.), (PX+.13+.05*i, -21.65-.05*i, 64.05-.08*i), 1.2, (0, -.16, 0)) for i in range(4)]; b.caixa('grade', (PX+.02, -30.15, 63.), (PX+1.93, -21.65, 63.012), 1.1); b.caixa('faixa', (PX+1.84, -30.2, 62.90), (PX+1.99, -21.6, 63.02))
    [b.rolo('ferro', (PX+.02, y, z), (PX+.02, y+w, z), .035, 8, 1.5) for y, z, w in ((-29.8, 66.4, 8.), (-29.8, 66.7, 8.))]; [b.rolo('bronze', (PX+.10, y, 62.), (PX+.10, y, 70.), .055, 10) for y in (-28.6, -28.4)]; [d9.cabo(b, (PX+.06, y0, z0), (PX+.06, y1, z1), q_, .022, 12, 'borr', 2.) for y0, z0, y1, z1, q_ in ((-28.4, 66.9, -26.9, 66.6, .3), (-25.0, 66.7, -22.6, 65.3, .35), (-29.6, 65.6, -28.6, 65.1, .25))]
    b.caixa('ferro', (PX, -24.32, 65.93), (PX+.62, -24.28, 65.97), 1.5); b.rolo('ferro', (PX+.02, -24.3, 65.55), (PX+.50, -24.3, 65.93), .016, 6, 1.5); b.obj('oficina')
    b = B(); b.rolo('ferro', (0, 0, 0), (0, 0, -.22), .007, 6, 1.6); b.rolo('lata', (0, 0, -.22), (0, 0, -.30), .085, 14, (1.5, .5, .4), .03); [b.rolo('ferro', (math.cos(a)*.075, math.sin(a)*.075, -.30), (math.cos(a)*.075, math.sin(a)*.075, -.52), .007, 5, 1.5) for a in np.arange(6)*1.047]; b.rolo('lamp', (0, 0, -.31), (0, 0, -.51), .050, 12, 1., .045); b.rolo('lata', (0, 0, -.52), (0, 0, -.57), .085, 14, (1.5, .5, .4)); LAMP = b.obj('lampiao', (PX+.58, -24.3, 65.92))
    b = B(); L_ = .68; b.caixa('chapa', (-.015, -L_, -L_*.97), (.015, L_, L_*.97), (1.15, 1.1, 1.)); [b.caixa('ferro', (.0, y0, z0), (.03, y1, z1), 1.4) for y0, y1, z0, z1 in ((-L_, L_, -.66, -.60), (-L_, L_, .60, .66), (-L_, -L_+.06, -.66, .66), (L_-.06, L_, -.66, .66))]; [b.rolo('ferro', (.02, y, z), (.045, y, z), .024, 8, 1.9) for y in np.linspace(-.62, .62, 6) for z in (-.63, .63)]; [b.rolo('ferro', (.02, y, z), (.045, y, z), .024, 8, 1.9) for z in np.linspace(-.40, .40, 4) for y in (-.65, .65)]; TAMPA = b.obj('tampa')
    im = Image.new('RGBA', (900, 420), (0, 0, 0, 0)); escrita(ImageDraw.Draw(im), 60, 110, 240, '#efe6cc'); TX = decalque('tampa_teo', im, [(.034, -.50, -.26), (.034, .46, -.26), (.034, .46, .19), (.034, -.50, .19)]); TX.parent = TAMPA
    g3 = np.random.default_rng(6); W_ = 512; yy_ = np.linspace(0, 1, W_)[:, None, None]; ceu = np.array([70, 150, 226.])*(1-yy_)+np.array([190, 232, 250.])*yy_; ceu = np.repeat(ceu, W_, 1); im = Image.fromarray(ceu.astype('uint8')); d_ = ImageDraw.Draw(im)   # do outro lado é dia: céu azul com nuvem (a pista do episódio)
    for cx, cy, w_ in ((150, 330, 1.), (390, 210, .7), (330, 430, 1.2), (90, 160, .45)): [d_.ellipse((cx+x*w_-q_*w_, cy-h_*w_-q_*w_, cx+x*w_+q_*w_, cy-h_*w_+q_*w_), fill=c_) for c_, dy in (('#b9dcf2', 10), ('#f6fcff', 0)) for x, h_, q_ in ((-80, -dy, 26), (-44, 16-dy, 38), (0, 30-dy, 50), (46, 14-dy, 40), (84, -dy, 28))]
    m_ = bpy.data.materials.new('dia'); m_.use_nodes = True; N_ = m_.node_tree.nodes; N_.clear(); ti = N_.new('ShaderNodeTexImage'); ti.image = pil_img('dia', im); em_ = N_.new('ShaderNodeEmission'); em_.inputs[1].default_value = .62; so = N_.new('ShaderNodeOutputMaterial'); m_.node_tree.links.new(ti.outputs[0], em_.inputs[0]); m_.node_tree.links.new(em_.outputs[0], so.inputs[0]); lb = [o for o in sc.objects if o.name.startswith('luz_buraco')][0]; lb.data.materials.clear(); lb.data.materials.append(m_); uv = lb.data.uv_layers.new(name='dia') if not lb.data.uv_layers else lb.data.uv_layers[0]; [setattr(uv.data[i], 'uv', q_) for i, q_ in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    big = Bigorna(); GR['oficina'] = [o for o in sc.objects if o not in a0]
CHAO = 63.012
# ---------- o que acontece na plataforma (tb = segundos desde o primeiro plano) ----------
GI = -PI/2; T_OUVE, T_OMBRO, T_PEGA, T_BATE, T_SELA = 2.40, 5.10, 6.10, 7.80, 8.05
pes = lambda p, g_, a=.12, d=.0: dict(peEw=tuple(V((*p, CHAO))+Matrix.Rotation(g_, 3, 'Z')@V((-a, d, 0))), peDw=tuple(V((*p, CHAO))+Matrix.Rotation(g_, 3, 'Z')@V((a, -d, 0))), pos=(*p, CHAO), giro=g_)
SER, OUV, TANTO, FORCA, OK_ = dict(boca='traco', sobr=-.3, olho=.72), dict(boca='o', sobr=.2, sobry=.75, olho=1.12, px=-.8), dict(boca='traco', sobr=.30, sobry=.85, px=.4, olho=.8), dict(boca='dentes', sobr=-.7, olho=.8), dict(boca='sorriso', sobr=-.35, sobry=.2, px=.3)
RZ = lambda x, y, z, a, b=0., c=0.: Matrix.Translation((x, y, z))@Matrix.Rotation(a, 4, 'Z')@Matrix.Rotation(b, 4, 'Y')@Matrix.Rotation(c, 4, 'X')
def tampa_em(t):
    """a chapa: encostada no corrimão → gira nas mãos → no buraco. devolve matriz"""
    K = [(T_PEGA+.42, (-.52, -24.70, CHAO+.665, PI, .20, 0.)), (T_PEGA+.64, (-.86, -25.04, CHAO+.86, PI*.76, .06, .10)), (T_PEGA+.90, (-1.38, -25.30, CHAO+.88, PI*.42, .0, .12)), (T_BATE-.16, (-1.66, -25.88, HZ+.02, .10, -.10, .04)), (T_BATE, (PX+.045, HY, HZ+.01, 0., 0., 0.))]
    if t <= K[0][0]: return RZ(*K[0][1])
    if t >= K[-1][0]: return RZ(*K[-1][1])
    i = max(j for j in range(5) if K[j][0] <= t); u = (t-K[i][0])/(K[i+1][0]-K[i][0]); m = lambda j: [(K[min(4, j+1)][1][q]-K[max(0, j-1)][1][q])/(K[min(4, j+1)][0]-K[max(0, j-1)][0])*(K[i+1][0]-K[i][0])*(0 < j < 4) for q in range(6)]; a, b_, ma, mb = K[i][1], K[i+1][1], m(i), m(i+1)
    if i == 3: u = u**2; return RZ(*[x+(y-x)*u for x, y in zip(a, b_)])
    return RZ(*[(2*u**3-3*u**2+1)*x+(u**3-2*u**2+u)*p+(3*u**2-2*u**3)*y+(u**3-u**2)*q for x, y, p, q in zip(a, b_, ma, mb if i < 2 else [0]*6)])
def oficina(t, f, longe=False):
    """Téo, Bigorna e as coisas da plataforma: solda com o poder, escuta o buraco, dá de ombros, pega a chapa no corrimão, tampa e sela com a palma"""
    M_ = tampa_em(t); TAMPA.matrix_world = M_; bt = max(0., t-T_BATE); so_ = t < T_OUVE; p = costura(1.4, 1.6+min(1., max(0, (t+16.5)/(16.5+T_OUVE)))*4.6) if t < T_BATE-.05 else None; w = lambda y, z, x=.0: tuple(M_@V((x, y, z)))
    j = V((.05*math.sin(f*1.1), .018*math.sin(f*1.7), .015*math.sin(f*2.3))) if so_ else V((0, 0, 0)); md = tuple((p if so_ else V((-2.1, -25.6, 64.7)))+V((.13, .04, -.01))+j)
    A, B_, C, D, E_, F_ = pes((-1.62, -25.14), GI+.50, .13, .05), pes((-1.70, -25.02), -.42, .15, .03), pes((-1.36, -25.02), -.20, .13), pes((-1.16, -24.84), 1.25, .14, .06), pes((-1.28, -24.86), -.35, .13, .02), pes((-1.42, -25.76), GI+.12, .16, .08); G_f = pes((-1.38, -25.56), -.62, .14, .02)
    K = [(-9., 'reto', dict(maoE=(-.24, -.10, .74), dedosE=MA['solta'], inclina=.10, tomba=0., torce=0., cabeca=-.04, queixo=.02, olhar=.10, rosto=SER, quadril=(0, 0, .872), **A)),
         (T_OUVE-.05, 'reto', dict(maoE=(-.24, -.10, .74), dedosE=MA['solta'], inclina=.10, tomba=0., torce=0., cabeca=-.04, queixo=.02, olhar=.10, quadril=(0, 0, .872), **A)),
         (T_OUVE+.14, 'sai', dict(cabeca=.10, queixo=-.10, olhar=.34, inclina=.0, rosto=OUV)),
         (T_OUVE+.58, 'passa', dict(maoE=(-.30, -.20, 1.33), cotE=(-.05, .25, -1), dedosE=(.10, .08, .12, .2, .15), inclina=.10, tomba=-.24, cabeca=-.40, queixo=-.02, olhar=-.12, quadril=(-.05, 0, .850), **B_)),
         (T_OMBRO, 'calma', dict(maoE=(-.31, -.19, 1.34), cotE=(-.05, .25, -1), dedosE=(.08, .06, .10, .15, .15), inclina=.12, tomba=-.27, cabeca=-.44, queixo=.03, olhar=-.16, quadril=(-.06, 0, .842), rosto=OUV, **B_)),
         (T_OMBRO+.26, 'passa', dict(maoE=(-.36, -.24, 1.12), cotE=(-1, .3, -.5), dedosE=MA['aberta'], inclina=-.06, tomba=0., cabeca=.20, queixo=-.04, olhar=.10, rosto=TANTO, quadril=(0, 0, .885), **C)),
         (T_PEGA, 'calma', dict(maoE=(-.37, -.24, 1.13), dedosE=MA['aberta'], inclina=-.05, tomba=0., cabeca=.16, queixo=0., olhar=.05, quadril=(0, 0, .885), rosto=TANTO, **C)),
         (T_PEGA+.38, 'passa', dict(maoE=(-.30, -.30, .70), dedosE=MA['garra'], inclina=.40, cabeca=.0, queixo=.02, olhar=-.10, rosto=FORCA, quadril=(0, .06, .760), cotE=(-1, .3, -.5), **D)),
         (T_PEGA+.64, 'calma', dict(inclina=.02, quadril=(0, 0, .850), queixo=-.06)), (T_PEGA+.90, 'calma', dict(inclina=-.06, quadril=(0, .01, .885), queixo=-.14, **E_)), (T_BATE-.16, 'calma', dict(inclina=-.12, quadril=(0, .04, .890), queixo=-.05, olhar=.10, **F_)), (T_BATE, 'bate', dict(inclina=.26, quadril=(0, -.05, .830), queixo=.08)),
         (T_BATE+.18, 'sai', dict(inclina=.12, quadril=(0, 0, .860), **F_)), (T_SELA+.42, 'reto', dict(rosto=FORCA, inclina=.12, cabeca=0., olhar=.10, quadril=(0, 0, .860), **F_)), (T_SELA+.62, 'passa', dict(inclina=-.03, tomba=0., cabeca=-.12, queixo=-.06, olhar=.30, rosto=OK_, quadril=(.02, 0, .880), **G_f))]
    pega, larga = T_PEGA+.38, T_BATE+.10; mE = w(.60, .10, .06) if pega <= t < larga else None
    MD = [(-9., 'reto', dict(m=md)), (T_OUVE, 'reto', dict(m=md)), (T_OUVE+.50, 'calma', dict(m=(-1.50, -25.30, 63.92))), (T_OMBRO, 'reto', dict(m=(-1.50, -25.30, 63.92))), (T_OMBRO+.26, 'passa', dict(m=(-1.01, -25.18, 64.14))), (T_PEGA, 'reto', dict(m=(-1.01, -25.18, 64.14))), (pega, 'passa', dict(m=w(-.60, .10, .06))), (T_BATE+.05, 'reto', dict(m=w(-.60, .10, .06))), (T_SELA, 'calma', dict(m=(PX+.13, HY+.30, HZ+.40))), (T_SELA+.36, 'reto', dict(m=(PX+.13, HY+.30, HZ+.40))), (T_SELA+.62, 'passa', dict(m=(-1.35, -25.86, 64.10)))]
    mD = w(-.60, .10, .06) if pega <= t < T_BATE+.05 else toca(MD, t)['m']; pu = e(t, T_OUVE+.35, T_OUVE+.8)*(1-e(t, T_OMBRO, T_OMBRO+.35))
    mais = dict(maoDw=mD, dedosD=MA['cinco'] if t < T_OUVE+.3 or T_BATE < t < T_SELA+.45 else MA['garra'] if pega-.1 <= t else MA['aberta'] if t > T_OMBRO+.1 else MA['solta'], pano=(.10+sen(t, 3.1, .04)+.24*pu*(1+.3*math.sin(t*23)), .10+.18*pu, .03+sen(t, 4.3, .02)))
    if mE: mais['maoEw'] = mE; mais['dedosE'] = MA['garra']
    if T_OMBRO+.10 < t < T_PEGA: mais['quadril'] = (0, 0, .885+.022*math.sin((t-T_OMBRO-.10)/(T_PEGA-T_OMBRO-.10)*PI))
    age(teo, K, t, f, **mais); h = V(mao(teo, 'D')); fk = fogo_(f); arde = (1-e(t, T_OUVE-.05, T_OUVE+.15)) if t < 3 else e(t, T_SELA-.02, T_SELA+.08)*(1-e(t, T_SELA+.40, T_SELA+.60))
    if arde > .03: G_['l'][1].data.energy = 34*fk*arde*(1.5 if f % 5 < 2 else .8); G_['l'][1].location = h+V((.10, -.04, .12)); ef('fogo', tuple(h), .085*fk*arde)
    else: G_['l'][1].data.energy = 0
    if so_ and p: ef('jato', tuple(h), tuple(p), .035*fk); ef('solda', tuple(p), 1.)
    aberto = 1-e(t, T_BATE-.14, T_BATE); G_['l'][0].data.energy = G_['az']*aberto*(1+.05*math.sin(t*7)); aberto > .02 and (ef('buraco', (PX, HY, HZ), .6, V((1, .28, -.42)), aberto*(.7 if longe else .30)), ef('brilho_buraco', (PX, HY, HZ), (.5 if longe else .22)*max(.3, aberto)))
    if t > T_SELA: # a brasa corre a beira da chapa inteira
        u = e(t, T_SELA+.02, T_SELA+.44); Q = [V((PX+.09, HY+y, HZ+z)) for y, z in ((.66, .66), (-.66, .66), (-.66, -.64), (.66, -.64), (.66, .66))]
        for sg in (0, 1):
            n_ = max(2, int(24*u)); pt = [(lambda s_: Q[int(s_)].lerp(Q[int(s_)+1], s_ % 1) if s_ < 4 else Q[4])((2*k/24 if sg else 4-2*k/24)) for k in range(n_+1)]; EF.append(['costura']+pt); u < .99 and ef('solda', tuple(pt[-1]), .8)
    if 0 <= t-T_BATE < 1.: ef('po', (PX+.08, HY, HZ), .85, (t-T_BATE)*30)
    # lampião: balança com o vento do buraco e leva um tranco quando a chapa bate
    a1 = .10*math.sin(t*2.2)+.12*pu*math.sin(t*5.); a2 = (.55*math.exp(-bt*1.3)*math.sin(bt*7.4)) if t > T_BATE else 0.; LAMP.rotation_euler = (a1+a2*.5, .06*math.sin(t*1.7)+a2, 0); G_['l'][2].location = LAMP.matrix_basis@V((0, 0, -.41))
    ca = tuple((teo.raiz.matrix_basis@teo.cb.matrix_basis).translation); re_ = e(t, T_PEGA+.05, T_PEGA+.60); big.pose(tuple(v3((-.84, -25.62, CHAO), (-.60, -26.30, CHAO), re_)+V((0, 0, .05*abs(math.sin(t*18))*(0 < re_ < 1)))), -1.42 if t < T_OMBRO else mix(-1.42, -1.95, e(t, T_OMBRO, T_OMBRO+.4)), alvo=tuple(p) if so_ and p else ((PX+.3, HY+.1, HZ) if t < T_OMBRO else (ca if t < T_PEGA+.4 or t > T_SELA+.3 else tuple(M_.translation))), t=t, senta=1.-e(t, T_BATE-.02, T_BATE+.08)*(1-e(t, T_SELA+.1, T_SELA+.35)), late=max(0, math.sin(t*16))*(T_BATE+.05 < t < T_SELA+.4)+.25*so_*abs(math.sin(t*6)), abana=.3+.7*so_+1.*(t > T_SELA), pata=.5*e(t, T_OMBRO, T_OMBRO+.2)*(1-e(t, T_PEGA-.1, T_PEGA)))
    VEL.clear()
def cria_fora():
    if 'fora' not in GR: GR['fora'] = d9.fora()
    [setattr(o, 'hide_render', False) for o in GR['fora']]
def monta_oficina():
    'luva' in G_ and [setattr(n, 'image', G_['luva'][k]) for k, n in G_['fno'].items()]   # depois da cena da ferrugem, a luva volta
    limpa(('parede', 'oficina')); trapo(); [setattr(o, 'hide_render', True) for o in sc.objects if o.name.startswith(('trapo_c', 'pano_rasgado'))]; lampada((PX+.22, HY, HZ), AZ, 90, .32); lampada((-1.5, -25.5, 64.5), FO, 20, .05); lampada((PX+.58, -24.3, 65.5), '#ffb45a', 26, .05); lampada((-.45, -27.6, 65.6), '#cfdcf0', 170, .5); lampada((.7, -23.6, 65.8), '#ff9450', 150, .3); G_['l'] = list(LUZQ); G_['az'] = 90
# ---------- quem tem poder: três retratos no mercado, um de cada vez ----------
def poderes(t, f, novo):
    A_, B_ = 3.15, 6.30
    if novo:
        limpa(('mercado',)); G_['p'] = [lampada((0, 0, 0), FO, 0, .06), lampada((0, 0, 0), AZ, 0, .06), lampada((0, 0, 0), RX, 0, .12), lampada((X0-1.4, Y0-4.6, 2.7), '#ffdcb0', 110, .35), lampada((X0+1.8, Y0-1.2, 2.6), '#7fb4e8', 90, .3)]; G_['cr'] = d9.por(d9.KIT['carro'][2], (0, 0, 0)); LUZQ.append(G_['cr']); g_ = np.random.default_rng(8); G_['pl'] = []
        for i in range(9): b = B(); w = g_.uniform(.10, .24); b.caixa(('chapa', 'lata', 'zinco')[i % 3], (-w, -.015, -w*.7), (w, .015, w*.7), 1.3); o = b.obj('placa_ima'); G_['pl'].append((o, g_.uniform(0, 6.28), g_.uniform(1.0, 1.7), g_.uniform(1.5, 2.9))); LUZQ.append(o)
    d9.anima_cidade(t+40.); [setattr(l.data, 'energy', 0) for l in G_['p'][:3]]; cena = 0 if t < A_ else 1 if t < B_ else 2; [setattr(o, 'hide_render', cena != 2) for o in [G_['cr']]+[q[0] for q in G_['pl']]]; [setattr(h.raiz, 'location', LONGE) for h in (teo, lia, mag, *POVO)]; EXTRA['foco'] = (2.9, .62)
    fundo = [(POVO[0], (X0-1.9, Y0+2.2, 0), 1.2), (POVO[1], (X0+1.5, Y0+3.4, 0), -.8), (POVO[3], (X0-.2, Y0+4.6, 0), .3)]; [em(h, p, g_+.05*math.sin(t*.8+i), maoE=(-.22, -.18, .98+.03*math.sin(t*1.7+i)), maoD=(.22, -.20, 1.0+.03*math.sin(t*1.3+i)), dedosE=.4, dedosD=.4, olhar=.2*math.sin(t*.6+i*2), quadril=(0, 0, .883+.004*math.sin(t*2.1+i)), rosto=dict(boca='traco')) for i, (h, p, g_) in enumerate(fundo)]
    if cena == 0: # Téo: a chama nasce na palma e ele fecha a mão devagar
        q = t; k = e(q, .35, 1.15); fk = fogo_(f)*k; P = (X0-.30, Y0-2.7, 0); em(teo, P, -.20, maoD=tuple(v3((.26, -.06, .95), (.37, -.26, 1.17+.012*math.sin(q*2)), e(q, 0, .9))), cotD=(1, .3, -.7), palmaD=1.2*e(q, .1, .9), dedosD=tuple(mix(.55, x, e(q, .3, 1.)) for x in MA['aberta']), abreD=.5*k, maoE=(-.24, .0, .86), dedosE=.4, olhar=.30*e(q, .2, .8), queixo=.12*e(q, .2, .8)*(1-e(q, 1.9, 2.4)), cabeca=.07*math.sin(q*.9), quadril=(.012*math.sin(q*.9), 0, .885+.004*math.sin(q*2.4)), rosto=dict(boca='traco', sobr=-.2, px=.6) if q < 1.95 else dict(boca='sorriso', sobr=-.4, sobry=.2, px=.1), pano=(.03+sen(q, 2.1, .02), .05, sen(q, 2.7, .012)))
        h = V(mao(teo, 'D')); G_['p'][0].location = h+V((0, -.06, .16)); G_['p'][0].data.energy = 24*fk; k > .03 and ef('fogo', tuple(h+V((0, 0, .05))), .080*fk)
        mira((X0-.72+.10*q, Y0-5.30+.11*q, 1.30+.02*q), (X0-.18, Y0-2.7, 1.42), 21.5, 0., '#f4d2ae', (-.6, .5, .5), .66)
    elif cena == 1: # Lia: o arco vai de uma mão à outra
        q = t-A_; k = e(q, .25, .8); P = (X0+.55, Y0-2.5, 0); ab = mix(.12, .33, e(q, .5, 1.7))+.012*math.sin(q*3); em(lia, P, .24, maoD=(ab, -.34, 1.12), maoE=(-ab, -.34, 1.10), cotD=(1, .35, -.6), cotE=(-1, .35, -.6), dedosD=MA['aberta'], dedosE=MA['aberta'], abreD=.6*k, abreE=.6*k, palmaD=.5, palmaE=-.5, olhar=0., queixo=.14*(1-e(q, 1.7, 2.2)), cabeca=.06*math.sin(q*1.1+1), quadril=(-.012*math.sin(q*.9), 0, .885+.004*math.sin(q*2.4)), rosto=dict(boca='sorriso', sobr=-.4, py=.4) if q < 1.8 else dict(boca='riso', sobr=-.45, sobry=.2))
        a_, c_ = V(mao(lia, 'E')), V(mao(lia, 'D')); m = a_.lerp(c_, .5); G_['p'][1].location = m+V((0, -.10, .04)); G_['p'][1].data.energy = 13*k*(.75+.35*math.sin(f*2.7)*math.sin(f*1.3)); k > .05 and (ef('raio', tuple(a_), tuple(c_), 3.4*k), ef('raio', tuple(c_+V((0, 0, .03))), tuple(a_+V((0, 0, -.03))), 2.2*k))
        mira((X0+1.42-.10*q, Y0-5.05+.10*q, 1.22+.02*q), (X0+.52, Y0-2.5, 1.38), 21.5, 0., '#d8dcf0', (.6, .4, .5), .62)
    else: # Magna: um carro inteiro sobe por cima dela
        q = t-B_; k = e(q, .20, 2.2); P = (X0+.05, Y0-3.95, 0); G_['p'][3].location.y = Y0-6.2; em(mag, P, -.06, maoE=tuple(v3((-.38, -.22, 1.02), (-.50, -.16, 1.72), k)), maoD=tuple(v3((.38, -.22, 1.02), (.50, -.16, 1.74), k)), cotE=(-1, .2, -.4), cotD=(1, .2, -.4), dedosE=MA['garra'], dedosD=MA['garra'], queixo=mix(.05, -.16, k), quadril=(0, 0, .872+.004*math.sin(q*2.6)), peE=(-.18, .06, 0), peD=(.18, -.06, 0), rosto=dict(boca='dentes', sobr=-.7) if .5 < q < 2.3 else dict(boca='sorriso', sobr=-.5), pano=(0, .06+.05*k, .03*k))
        z = mix(.03, 2.62, k)+.03*math.sin(q*2.2)*k; G_['cr'].location = (X0-.15, Y0-2.48, z); G_['cr'].rotation_euler = (.12*k+.02*math.sin(q*1.7)*k, .08*math.sin(q*1.2)*k, .10+.03*q); G_['p'][2].location = (X0+.05, Y0-3.5, 2.25); G_['p'][2].data.energy = 130*k*fogo_(f); a_, c_ = V(mao(mag, 'E')), V(mao(mag, 'D')); k > .05 and [ef('arco', tuple(o), tuple(V(G_['cr'].location)+V(p)), 4.*k) for o, p in ((a_, (-1.1, -.5, .1)), (c_, (1.1, -.5, .15)))]
        for i, (o, a, ra, h) in enumerate(G_['pl']): u_ = e(q, .1+.1*i, 1.4+.1*i); o.location = (X0+.05+(1 if i % 2 else -1)*(.62+.42*ra), Y0-4.5-.13*(i % 5), mix(.05, .15+h*.78, u_)+.04*math.sin(q*2+i)*u_); o.rotation_euler = ((1.57*(1-u_)+(q*.5+i)*u_), .3*u_*math.sin(i), a)   # só pelos lados, na frente do carro: nunca cruzam com ela
        mira((X0-.62+.10*q, Y0-8.0+.12*q, .72+.03*q), (X0+.05, Y0-3.55, 1.92), 19.5, -.02, '#e4c8e0', (.5, .2, .6), .60); EXTRA['foco'] = (4.2, .6)
    ef('vapor', (X0-2.6, Y0+4.5, 1.2), 1.1); ef('vapor', (X0+3., Y0+1.4, 1.2), .9)
# ---------- o preço: a mão dele enferruja, e atrás há uma parede inteira de gente ----------
def ferrugem_niveis():
    """8 estágios da ferrugem na mão nua do Téo: mancha que cresce sem pular"""
    from elenco_doca9 import enferruja
    if 'fn' in G_: return
    G_['fn'] = []; ms = {t.o.data.materials[0].name: [n for n in t.o.data.materials[0].node_tree.nodes if n.type == 'TEX_IMAGE'][0] for t in teo.maos[1][1]+[teo.maos[1][2]]}; G_['luva'] = {k: n.image for k, n in ms.items()}; G_['fno'] = ms
    pe_ = {}
    for k, n in ms.items(): w, a = n.image.size; p = np.ones((a, w, 4), np.float32); p[..., :3] = np.array([0xa8, 0x6f, 0x47], np.float32)/255; i_ = bpy.data.images.new('nua', w, a, alpha=True); i_.pixels.foreach_set(p.ravel()); i_.pack(); pe_[k] = i_
    for nv in np.linspace(.16, .93, 18):
        [setattr(n, 'image', pe_[k]) for k, n in ms.items()]; mk = teo.maos; teo.maos = [mk[1]]; enferruja(teo, float(nv), ('#f59a48', '#5a2a16')); teo.maos = mk; G_['fn'].append({k: n.image for k, n in ms.items()})
def muro(t, f, novo):
    if novo: limpa(('muro',)); ferrugem_niveis(); G_['p'] = [lampada((0, 0, 0), FO, 0, .08), lampada((-4.5, MY-4, 4.5), '#4a7ab0', 220, .5), lampada((2.6, MY-4.6, 2.8), '#ffb47a', 46, .3), lampada((-.2, MY-2.6, 4.4), '#ffcf9a', 0, .4), lampada((-.5, MY-3.7, 2.1), '#ffd0a0', 0, .15)]
    d9.anima_cidade(t+60.); u = e(t, 1.9, 4.2); L_ = G_['fn'][int(round(u*(len(G_['fn'])-1)))]; [setattr(n, 'image', L_[k]) for k, n in G_['fno'].items()]
    # primeiro a mão (a ferrugem cresce nela), depois ele vira com o fogo e a câmera recua até caber a parede
    P = (.55, MY-2.25, 0); o_ = e(t, 4.15, 5.35); gi = PI*1.16*o_-.10*(1-o_); pa = math.sin(o_*PI); mexe = lambda i: .10*math.sin(t*1.7+i*.8)+.10*math.sin(t*3.9+i)*u
    em(teo, P, gi, maoD=tuple(v3((.20, -.33, 1.36+.008*math.sin(t*2.1)), (.22, -.44, 1.42), o_)), cotD=tuple(v3((1, -.15, -1.1), (.9, .3, -.7), o_)), palmaD=mix(.0, 1.0, o_), dedosD=tuple(max(0, mix((.10, .06, .08, .12, .20)[i]+mexe(i), MA['aberta'][i], o_)) for i in range(5)), abreD=.55, maoE=tuple(v3((.05, -.30, 1.14), (-.25, -.02, .85), o_)), dedosE=.5, olhar=mix(.12, .42*math.sin(o_*PI)+.10, o_), queixo=mix(.10, -.14, o_), cabeca=.04*math.sin(t), quadril=(0, 0, .885+.004*math.sin(t*2.3)-.02*pa), rosto=dict(boca='traco', sobr=mix(-.15, -.45, min(1, u/.45)), sobry=.2, px=.5, py=.1) if u < .45 else dict(boca='o', olho=1.12, sobr=-.6, sobry=.5, px=.5), peE=(-.10, .10*o_, .07*pa*(o_ < .5)), peD=(.10, -.10*o_, .07*pa*(o_ >= .5)), pano=(.03+.12*pa, .05+sen(t, 2.1, .015)+.10*pa, .04*pa))
    a = V(mao(teo, 'D')); ac = e(t, 4.4, 4.95); fk = fogo_(f)*ac; ac > .03 and ef('fogo', tuple(a+V((0, 0, .07))), .125*fk); G_['p'][0].location = a+V((0, -.02, .24)); G_['p'][0].data.energy = 330*fk; G_['p'][3].data.energy = 210*o_; G_['p'][4].data.energy = 26*(1-o_)
    h0 = V(P)+V((.22, -.34, 1.42)); c = spline([(0., tuple(h0+V((-.34, -1.30, .06))), tuple(h0+V((-.20, .02, -.02))), 25.), (3.8, tuple(h0+V((-.28, -1.13, .06))), tuple(h0+V((-.21, .02, -.01))), 24.5), (5.6, (-.02, MY-4.9, 1.42), (-.05, MY, 1.74), 20.), (6.9, (-.10, MY-5.45, 1.32), (-.05, MY, 1.94), 19.5)], t); mira(V(c[:3]), V(c[3:6]), float(c[6]), .01*math.sin(t*.8), '#f0c49c', (.5, .3, .4), .60); EXTRA['foco'] = (mix(1.25, 3.6, e(t, 3.8, 5.4)), .7)
# ---------- CENA 1: o drone ----------
CAMINHO = [(0., (22, -168, 138), (0, -20, 44), 19), (3., (17.5, -128, 110.5), (0, 2, 50), 19), (6., (10.5, -91, 87.5), (0, 14, 46), 18), (8.3, (5.8, -67, 75.8), (0, 18, 42), 17), (10.7, (2.0, -49, 70.2), (-.4, 10, 45), 16.5), (13.1, (1.5, -38., 67.5), (-.9, -10, 56), 16.8), (15.1, (.55, -31.6, 65.95), (-1.6, -24.7, 64.0), 17), (16.5, (-.50, -28.02, 64.78), (-1.80, -25.62, 64.22), 16.6)]
def drone(t, f, novo):
    if novo: cria_fora(); monta_oficina()
    [setattr(o, 'hide_render', t > 10.2) for o in GR['fora']]
    c = spline(CAMINHO, t); mira(V(c[:3])+V((.05*math.sin(t*1.1), 0, .04*math.sin(t*.9+1)))*(1-e(t, 13., 16.)), V(c[3:6]), float(c[6]), .025*math.sin(t*.45+.3)*(1-e(t, 11., 16.)), '#c4d4e8', (-.9, -.1, .2), .62); dd = V((.45, 1, .04)).normalized(); d9.anima_cidade(t+3, (V((7., -46, 65.5))-dd*5*14.2, dd, 5.))
    oficina(t-16.5, f, True)
    if t < 7.6: EF.clear()   # a solda ainda está debaixo do teto
    if t < 6.: [ef('nuvem', p, r_, a_) for p, r_, a_ in (((7, -146, 116), 11, .75), ((30, -138, 112), 14, .7), ((-12, -118, 100), 16, .6), ((40, -104, 94), 19, .55), ((4, -106, 84), 11, .45), ((-46, -70, 98), 26, .45), ((58, -30, 104), 30, .4))]
    [ef('facho', p, (p[0]*.6+38*math.sin(t*w_+k_), p[1]+30*math.cos(t*w_*.8+k_), p[2]+64), c_) for p, w_, k_, c_ in (((-46, 44, 40), .28, .4, '#ffd8a0'), ((48, 70, 44), .24, 2., '#a8d4ff'), ((0, 104, 40), .30, 4., '#ffe0b0'))]
    [ef('vapor', p, w_) for p, w_ in (((-24, 6, 26), 5), ((26, 34, 30), 6), ((-34, 62, 50), 8), ((12, 84, 18), 7), ((42, 96, 58), 9), ((-8, 110, 50), 10), ((30, -8, 34), 5))]
    EXTRA['ganho'] = mix(1.38, 1.08, e(t, 5.6, 9.2))
    if t < 9.4: EXTRA['ceu'] = 1
# ---------- CENA 2: solda, escuta, tampa ----------
def solda(t, f, novo):
    if novo and 'l' not in G_ or novo: monta_oficina(); [setattr(o, 'hide_render', True) for o in GR.get('fora', [])]
    bt = t-T_BATE; tr = .05*math.exp(-bt*6) if bt > 0 else 0; u = e(t, 0, 2.6); u2 = e(t, T_PEGA+.2, T_BATE+.3); d9.anima_cidade(t+19.5)
    c_ = spline([(0., (-.50, -28.02, 64.78), (-1.80, -25.62, 64.22), 16.6), (2.6, (-.62, -27.86, 64.62), (-1.76, -25.58, 64.16), 16.8), (T_OMBRO, (-.95, -27.52, 64.40), (-1.74, -25.42, 64.14), 17.4), (T_PEGA+.30, (-1.30, -27.52, 64.36), (-1.22, -25.20, 64.02), 17.2), (T_PEGA+1.05, (-1.16, -27.72, 64.46), (-1.36, -25.40, 64.08), 17.), (T_BATE+.05, (-.72, -27.74, 64.54), (-1.86, -25.66, 64.22), 17.4), (10., (-.66, -27.52, 64.48), (-1.80, -25.62, 64.18), 17.8)], t)
    mira(V(c_[:3])+treme(f, tr), V(c_[3:6]), float(c_[6]), .02*math.sin(t*.9), '#d8dcea', (-.70, .30, .45), .70); EXTRA['foco'] = (2.4, .8); oficina(t, f)
# ---------- CENA 3: pula da plataforma, corre no teto do bonde, atravessa a cidade ----------
RUMO = [(0., (-1.15, -23.1, 63.01), (0, 0, 0), 0), (.34, (-1.08, -21.85, 63.01), (0, 0, 0), 0), (.60, (-.95, -20.2, 62.75), (0, 0, 0), 0), (.95, (-.2, -15.6, 58.9), (0, 0, 0), 0), (1.45, (2.3, -6.0, 50.2), (0, 0, 0), 0), (1.95, (5.2, 5.6, 42.2), (0, 0, 0), 0), (2.36, (7.6, 15.4, 37.1), (0, 0, 0), 0), (2.48, (8.05, 17.4, 36.88), (0, 0, 0), 0), (2.86, (8.75, 24.4, 36.88), (0, 0, 0), 0), (3.12, (9.1, 30., 35.4), (0, 0, 0), 0), (3.7, (9.9, 42., 26.5), (0, 0, 0), 0)]
OLHO_ = [(0., (.7, 4.7, 1.0), (.15, .2, .72), 18), (.40, (1.3, 3.5, .9), (0, 0, .75), 17.5), (.72, (2.4, 1.2, 2.2), (0, .1, .6), 16.5), (.88, (2.3, -1.0, 2.8), (0, .2, .5), 16.5), (1.04, (1.3, -2.9, 3.1), (.1, .9, .0), 16.5), (1.45, (-.9, -3.9, 2.7), (.5, 3., -.6), 17), (1.95, (-2.9, -2.9, 1.9), (.4, 1.3, .3), 17.5), (2.36, (-3.6, -.9, .85), (.2, .5, .85), 18), (2.86, (-3.2, 1.5, .55), (0, .1, .95), 18), (3.2, (-1.9, 3.4, .1), (0, -.2, 1.05), 18), (3.7, (-.9, 2.9, .5), (0, 0, 1.15), 18.5)]
def cabo(t, f, novo):
    P_ = lambda q: V(spline(RUMO, q)[:3]); T1, T2 = 2.44, 2.88
    if novo:
        limpa(('parede', 'oficina')); cria_fora(); b = B(); X = [P_(q)+V((0, 0, 2.02)) for q in np.linspace(.30, 3.7, 60)]; X = [X[0]+(X[0]-X[2])*6+V((0, 0, .4))]+X+[X[-1]+(X[-1]-X[-3])*9]; [b.rolo('ferro', p, q, .017, 6, 2.) for p, q in zip(X, X[1:])]; LUZQ.append(b.obj('cabo_teo')); b = B(); b.rolo('bronze', (-.05, 0, .11), (.05, 0, .11), .10, 14, 1.4); b.caixa('ferro', (-.02, -.02, -.03), (.02, .02, .10), 1.6); b.rolo('ferro', (-.12, 0, -.03), (.12, 0, -.03), .018, 8, 1.6); G_['rol'] = b.obj('roldana'); LUZQ.append(G_['rol'])
        b = B(); d9.cabo(b, (6.9, -10, 41.6), (10.4, 52, 40.2), .9, .055, 24, 'ferro', 1.6); LUZQ.append(b.obj('cabo_onibus')); G_['bt'] = d9.por(d9.KIT['onibus'][0], (0, 0, 0)); LUZQ.append(G_['bt']); G_['gx'] = [d9.por(d9.m_gancho(), (0, 0, 0)) for _ in (0, 1)]; LUZQ.extend(G_['gx'])
        b = B(); d9.cabo(b, (-15, 29.4, 40.3), (16, 31., 39.6), 1.2, .02, 24, 'borr', 1.4); LUZQ.append(b.obj('varal')); G_['fl'] = []
        for i in range(15): c_ = [(.85, .22, .16), (.92, .76, .30), (.22, .56, .62), (.86, .84, .74)][i % 4]; b = B(); w_, h_ = (.34, .62) if i % 3 else (.46, .95); b.caixa('pano', (-w_, -.012, -h_), (w_, .012, 0), c_); o = b.obj('pano_varal'); u = .56+i*.021*1.6; o.location = V((-15, 29.4, 40.3)).lerp(V((16, 31., 39.6)), u)-V((0, 0, 1.2*4*u*(1-u))); G_['fl'].append((o, u)); LUZQ.append(o)
        lampada((0, 0, 0), '#ffc070', 40); lampada((0, 0, 0), '#ffb468', 420, .5); lampada((0, 0, 0), '#8fc0f0', 260, .5); G_['l'] = [x for x in LUZQ if x.type == 'LIGHT']; lampada((PX+.58, -24.3, 65.5), '#ffb45a', 60, .05); lampada((.3, -19.6, 65.6), '#c8dcf4', 420, .4)
    d9.anima_cidade(t+16.6, (V((3, 0, 47)), V((.2, .9, -.25)), 7.)); P = P_(t); d_ = (P_(t+.03)-P_(t-.03)); an = math.atan2(d_.x, -d_.y); o_ = spline(OLHO_, t); vo = e(t, .5, 1.)
    # o bonde afunda e balança quando ele pisa
    q1, q2 = t-T1, t-T2; ba = (-.16*math.exp(-q1*4)*math.sin(q1*11) if q1 > 0 else 0)+(.13*math.exp(-q2*3)*math.sin(q2*9) if q2 > 0 else 0); ro = .035*math.sin(t*1.7)+(.05*math.exp(-q1*2)*math.sin(q1*7) if q1 > 0 else 0); TE = 36.90; G_['bt'].location = (9.65, 20.9, TE-2.72+ba); G_['bt'].rotation_euler = (ro, 0, PI/2-.04); [setattr(g_, 'location', (9.6+k*.1, 20.9+k*2.7, TE-.02+ba)) for g_, k in zip(G_['gx'], (-1, 1))]
    for i, (o, u) in enumerate(G_['fl']): x = o.location.x; q = t-3.10-.02*abs(x-9.1); k = math.exp(-((x-9.1)/1.9)**2); o.rotation_euler = (.10*math.sin(t*3+i)+(1.9*k*math.exp(-q*2.2)*math.cos(q*8) if q > 0 else 0), .05*math.sin(t*2+i), .05*math.sin(i))
    corre_ = T1 <= t < T2; pi_ = lambda k: ((t-T1)/(T2-T1)*2+k*.5) % 1.; b_, c_ = sen(t, 5.2, .10), sen(t, 3.7, .08, 1)
    if t < .36: # prende a roldana, dois passos e pula
        u = t/.36; k1 = math.sin(u*PI*2); p = dict(inclina=.16+.18*e(t, .2, .36), quadril=(0, 0, .86-.10*e(t, .16, .30)+.06*e(t, .30, .36)), peE=(-.10, .24*k1, max(0, .14*math.cos(u*PI*2))), peD=(.10, -.24*k1, max(0, -.14*math.cos(u*PI*2))), bicoE=.3*max(0, k1), bicoD=.3*max(0, -k1), rosto=dict(boca='dentes', sobr=-.5, olho=1.), queixo=-.05, maoE=(-.12, .02, 1.74), dedosE=MA['punho'])
    elif corre_: L_ = [pi_(k) for k in (0, 1)]; ps = [((-.10, .10)[k], (.30-.60*q*1.7 if q < .59 else -.70+(q-.59)/.41*1.0), 0. if q < .59 else .30*math.sin((q-.59)/.41*PI)) for k, q in enumerate(L_)]; p = dict(inclina=-.02, quadril=(0, 0, .80+.04*abs(math.sin((t-T1)/(T2-T1)*PI*4))), peE=ps[0], peD=ps[1], bicoE=.5*(L_[0] > .5), bicoD=.5*(L_[1] > .5), rosto=dict(boca='riso', sobry=.6, olho=1.15, px=-.3), queixo=-.02, maoE=(-.46, .12+.2*math.sin(L_[0]*6.28), 1.05), dedosE=MA['aberta'])
    else:
        ch = e(t, T1-.16, T1) if t < T1 else 1-e(t, T2, T2+.22); re = e(t, 3.02, 3.14)*(1-e(t, 3.3, 3.5)); p = dict(inclina=mix(-.20+b_*.5, .0, ch)-.16*re, quadril=(0, 0, .885), peE=v3((-.14, .34+b_, .22), (-.10, -.12, .05), ch)[:], peD=v3((.16, .12-b_, .36+c_*.4), (.10, .16, .10), ch)[:], bicoE=.7*(1-ch), bicoD=.7*(1-ch), queixo=-.05, rosto=dict(boca='grito' if t < .95 else 'riso', sobry=.6 if t < .95 else .5, olho=1.2 if t < .95 else 1.1, px=-.3), maoE=(-.52+b_*.4, .10, 1.12+c_), dedosE=MA['aberta'])
        p['peE'], p['peD'] = tuple(p['peE']), tuple(p['peD'])
        if 3.02 < t < 3.4: p['maoE'] = (-.62, -.10, 1.62)
    em(teo, tuple(P+V((0, 0, ba if corre_ else 0))), an, maoD=(.10, .02, 1.80), cotD=(1, .2, .2), dedosD=MA['punho'], olhar=(-.3 if t < .6 else mix(-.3, 0., e(t, .6, 1.)))+.80*e(t, 1.7, 2.3)*(1-.5*e(t, 2.9, 3.3)), pano=(sen(t, 13., .03), (.34+sen(t, 17., .05))*max(.3, vo), .16+sen(t, 11., .04)), **p)
    h = V(mao(teo, 'D')); G_['rol'].location = h+V((0, 0, .03)); G_['rol'].rotation_euler = (0, 0, an); L = G_['l']; L[0].location = h+V((0, -.3, .3)); L[0].data.energy = 4.5*vo*fogo_(f); dl = V((o_[0], o_[1], 0)).normalized(); L[1].location = P+dl*2.6+V((dl.y*2.2, -dl.x*2.2, 2.2)); L[2].location = P-dl*2.2+V((-dl.y*1.6, dl.x*1.6, 2.6)); L[1].data.energy = 300; L[2].data.energy = 330
    tr = .010*vo+(.05*math.exp(-q1*9) if q1 > 0 else 0); mira(P+V(o_[:3])+treme(f, tr), P+V((0, 0, .7))+V(o_[3:6]), float(o_[6]), (-.02 if t < .5 else mix(-.22, .05, e(t, .9, 2.3)))+.10*math.sin(t*2.1)*vo, '#ffe0c0' if t > .8 else '#d8d4e0', (.3, .4, .7), .72)
    vo > .1 and ef('faisca', tuple(h+V((0, 0, .16))), .30*vo); vo > .5 and ef('riscos', .75*vo*(1 if not corre_ else .6))
    if corre_: [ef('solda', tuple(P+Matrix.Rotation(an, 3, 'Z')@V(p['pe'+c])), .35) for c, k in (('E', 0), ('D', 1)) if pi_(k) < .5]
    big.pose((-.95, mix(-24.6, -22.1, e(t, .05, .5)), CHAO+.10*abs(math.sin(t*11))*(t < .5)), PI-.15, alvo=tuple(P+V((0, 0, 1))), t=t, senta=.0, late=max(0, math.sin(t*15))*(t > .4), abana=1.); LAMP.rotation_euler = (.2*math.sin(t*4), 0, 0)
    a_ = t+5.2; TAMPA.matrix_world = tampa_em(9.); u_ = 1-e(t, 0, .8); Q = [V((PX+.09, HY+y, HZ+z)) for y, z in ((.66, .66), (-.66, .66), (-.66, -.64), (.66, -.64), (.66, .66))]; t < 1. and EF.append(['costura']+[Q[int(k/6)].lerp(Q[min(4, int(k/6)+1)], (k % 6)/6) for k in range(25)])
    [ef('vapor', p_, w_) for p_, w_ in (((-10, 12, 26), 5), ((12, 40, 24), 6), ((-6, 50, 34), 8), ((2, 24, 18), 5))]; VEL[1] = tuple(P_(t+1/30)-P); EXTRA['ceu'] = 1; EXTRA['ganho'] = 1.12
# ---------- CENA 4: cai no mercado, Lia liga a máquina com raio, a sirene toca ----------
def povo(t, f, alto, novo):
    """o mercado trabalha: estivador leva uma caixa, catadora passa andando, soldadora conserta uma peça e feirante mostra a mercadoria. Na sirene, todos param e olham para cima"""
    est, cat, sol, fei = POVO; B_ = d9.Bloco
    if novo or 'cx' not in G_: b = B_(); b.caixa('cont', (-.21, -.16, -.14), (.21, .16, .14)); [b.rolo('ferro', (x, -.165, -.14), (x, -.165, .14), .012, 6) for x in (-.13, 0, .13)]; b.rolo('lamp', (.05, 0, .14), (.05, 0, .19), .05, 8); G_['cx'] = b.obj('caixa_est'); LUZQ.append(G_['cx']); b = B_(); b.caixa('lata', (-.42, -.26, 0), (.42, .26, .74), (1.1, .8, .5)); b.rolo('ferro', (-.12, -.05, .74), (.16, .02, .86), .055, 10, 1.4); b.caixa('zinco', (.10, -.16, .74), (.34, .10, .80), 1.3); o = b.obj('bancada_sol'); o.location = (X0-1.55, Y0+2.35, 0); LUZQ.append(o); G_['ls'] = lampada((X0-1.50, Y0+2.10, 1.02), FO, 0, .05)
    pr = lambda q: tuple(q)
    def passo_(pos, giro, u, para, v=1., **k): # caminhada simples: pé que apoia vai para trás, o outro passa no ar; braço contrário
        q = {}; w = 1-para
        for c, l, o_ in (('E', -1, 0.), ('D', 1, math.pi)): a = u+o_; q['pe'+c] = (l*.078, -.24*math.cos(a)*w, .10*max(0, math.sin(a))*w); q['bico'+c] = (-.45*max(0, math.sin(a+.7))+.18*max(0, math.cos(a))*0)*w
        q['maoE'] = pr(v3((-.24, .22*math.cos(u), .92), (-.25, -.02, .83), para)); q['maoD'] = pr(v3((.24, -.22*math.cos(u), .92), (.25, -.02, .83), para)); q['quadril'] = (.014*math.sin(u)*w, 0, .872+.012*abs(math.sin(u))*w+.008*para); q['torce'] = .10*math.cos(u)*w; return {**q, **k}
    ts = 2.02; d = min(t, ts+.12); X = X0+2.5-1.05*d; pa = e(t, ts-.02, ts+.22); em(cat, (X, Y0+3.5, 0), mix(-PI/2-.12, -.35, pa*.8), pano=(.05*(1-pa), .06+sen(t, 6., .015), .02), queixo=-.36*alto, rosto=dict(boca='sorriso', px=-.4) if not alto else SUSTO, **passo_(0, 0, d*1.05/.24*PI/2*.98, pa))
    p1 = V((X0-2.55+.55*min(t, ts), Y0+4.4, 0)); g1 = PI/2+.10; em(est, tuple(p1), g1, inclina=-.06, queixo=-.30*alto, rosto=dict(boca='traco', sobr=-.2) if not alto else SUSTO, **{**passo_(0, 0, min(t, ts)*.55/.24*PI/2, pa), 'maoE': (-.205, -.36, 1.04), 'maoD': (.205, -.36, 1.04), 'cotE': (-1, .3, -.6), 'cotD': (1, .3, -.6), 'dedosE': .55, 'dedosD': .55}); G_['cx'].location = p1+Matrix.Rotation(g1, 3, 'Z')@V((0, -.44, 1.10)); G_['cx'].rotation_euler = (0, .02*math.sin(t*9), g1)
    k = 1-alto; em(sol, (X0-1.62, Y0+2.92, 0), .10, inclina=.20*k, maoDw=pr(v3((X0-1.50, Y0+2.36, 1.02), (X0-1.30, Y0+2.75, .95), alto)), maoEw=pr(v3((X0-1.80, Y0+2.38, .98), (X0-1.92, Y0+2.75, .95), alto)), dedosD=.6, dedosE=.5, queixo=.26*k-.36*alto, olhar=sen(t, 1.7, .06), rosto=dict(boca='traco', sobr=-.4) if not alto else SUSTO); G_['ls'].data.energy = 26*k*fogo_(f, 1.)*(1 if (f//7) % 3 else .15)
    if k > .5 and (f//7) % 3: ef('fogo', (X0-1.50, Y0+2.14, .98), .05)
    ac = .5+.5*math.sin(t*5.2); em(fei, (X0+1.62, Y0+2.35, 0), -.42, maoD=pr(v3((.34, -.24, 1.42+.10*ac), (.25, -.04, .86), alto)), cotD=(1, .2, -.5), dedosD=MA['aberta'], maoE=(-.20, -.30, 1.10), dedosE=.45, queixo=-.36*alto, olhar=-.35*k, rosto=dict(boca='riso' if (f//9) % 2 else 'fala', sobry=.3) if not alto else SUSTO)
def mercado(t, f, novo):
    TC, TP, TR, TS = .30, .86, 1.36, 2.02   # cai no carro · pisa na poça · raio · sirene
    if novo:
        q4(); G_['l'] = [x for x in LUZQ if x.type == 'LIGHT']; G_['ima'] = [x for x in LUZQ if x.name.startswith('ima')][0]; G_['carro'] = d9.por(d9.KIT['carro'][1], (0, 0, 0)); LUZQ.append(G_['carro']); lampada((X0-1.1, Y0-2.6, 2.6), '#ffcf98', 70, .3); lampada((X0-1.7, Y0+1.2, 3.4), RO, 0, .2); lampada((X0+2.2, Y0-3., 4.5), RO, 0, .3); G_['r'] = LUZQ[-2:]; G_['mq'] = lampada((X0+1.25, Y0-1.0, 1.8), '#ffe0a0', 0, .1); G_['lz'] = [(o, o['cheia']) for o in sc.objects if 'cheia' in o]
        b = B(); n_ = 26; g_ = np.random.default_rng(5); P_ = [(X0-.62+math.cos(a_)*q*1.15, Y0-1.32+math.sin(a_)*q*.55, .0) for a_, q in zip(np.arange(n_)/n_*6.283, .78+.14*np.sin(np.arange(n_)*1.7)+g_.uniform(-.05, .05, n_))]; ce.malha('poca_mercado', P_, [tuple(range(n_))], bpy.data.materials.get('poca_ep') or poca_mat()); pc_ = [o for o in sc.objects if o.name.startswith('poca_mercado')][-1]; LUZQ.append(pc_); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); teo.raiz.location = LONGE; hs = [sc.ray_cast(dg, V((x_, y_, .5)), V((0, 0, -1))) for x_, y_, _ in P_[::3]]; hs = [h_[1].z for h_ in hs if h_[0] and h_[1].z < .2]; pc_.location.z = max(hs+[0])+.004; print('poca z', pc_.location.z, flush=True)
    d9.anima_cidade(t+31.); C0 = V((X0-2.15, Y0-.35, 0)); q = t-TC; af = (-.13*math.exp(-q*5)*math.cos(q*15) if q > 0 else 0); q_ = t-.70; af += (.07*math.exp(-q_*5)*math.cos(q_*14) if q_ > 0 else 0); G_['carro'].location = C0+V((0, -.75, af)); G_['carro'].rotation_euler = (.0+af*.3, af*.35, .22); TETO = 1.20+af
    P0, P1 = V((X0-2.15, Y0-.55, 0)), V((X0-.62, Y0-1.20, 0)); FIC = V((X0-.55, Y0-.92, 0))
    if t < TC: u = t/TC; pos = P0+V((-.9*(1-u), -.4*(1-u), TETO+3.4*(1-u)**1.0*(1+.4*u)*1.)); gi = .9; p = dict(maoE=(-.44, -.10, 1.60), maoD=(.46, -.06, 1.62), dedosE=MA['aberta'], dedosD=MA['aberta'], peE=(-.13, -.10, .14), peD=(.13, .06, .20), inclina=.05, quadril=(0, 0, .86), rosto=dict(boca='grito', sobry=.6, olho=1.15), queixo=.1)
    elif t < .70: k = math.exp(-q*7)*math.cos(q*10); pos = P0+V((0, 0, TETO)); gi = .9; p = dict(maoE=(-.42, -.20, 1.05-.25*k), maoD=(.44, -.16, 1.05-.25*k), dedosE=MA['aberta'], dedosD=MA['aberta'], peE=(-.17, .02, 0), peD=(.17, -.08, 0), inclina=.30*k+.10, quadril=(0, -.02*k, .86-.30*max(-.1, k)), rosto=dict(boca='dentes' if q < .12 else 'riso', sobry=.4, olho=1.), queixo=.15*k)
    elif t < TP: u = (t-.70)/(TP-.70); pos = V((*(P0.lerp(P1, u)).xy, TETO*(1-u*u)+.42*4*u*(1-u))); gi = mix(.9, .55, u); p = dict(maoE=(-.46, -.02, 1.44), maoD=(.46, -.06, 1.40), dedosE=MA['aberta'], dedosD=MA['aberta'], peE=(-.12, -.22+.1*u, .16*(1-u)), peD=(.12, .16-.1*u, .22*(1-u)), inclina=.08, quadril=(0, 0, .88), rosto=dict(boca='riso', sobry=.6, olho=1.1), queixo=0.)
    else:
        w = t-TP; k = math.exp(-w*8)*math.cos(w*11); u = e(t, TP+.14, TP+.46); pos = P1.lerp(FIC, u); gi = mix(.55, .30, u); alto = e(t, TS+.10, TS+.42); bate = e(t, TP+.30, TP+.50)*(1-e(t, TR+.22, TR+.42))
        p = dict(maoE=v3((-.40, -.18, 1.05-.2*k), (-.27, -.14, .84), max(u, alto)), maoD=v3((.42, -.18, 1.05-.2*k), (.22, -.30, 1.34), bate*(1-alto)) if alto < .5 else (.26, -.10, .86), dedosE=.4, dedosD=MA['aberta'] if bate > .3 else .4, peE=(-.14, .03, 0), peD=(.14, -.06, 0), inclina=.24*max(0, k)-.05*alto, quadril=(0, 0, .872-.22*max(-.1, k)+.004*math.sin(t*3)), rosto=dict(boca='riso', sobry=.6, px=.8) if t < TS else SUSTO, queixo=-.36*alto, olhar=mix(.40, -.10, alto), cabeca=-.06*(1-alto)); p['maoE'], p['maoD'] = tuple(p['maoE']), tuple(p['maoD'])
    ve = .6 if t < TP else .22*math.exp(-(t-TP)*3); em(teo, tuple(pos), gi, pano=(0, .10+ve*.4+sen(t, 9., .02), .03+ve*.2), **p); alto = e(t, TS+.16, TS+.50)
    vi = e(t, .42, .72)*(1-e(t, 1.02, 1.20)); a = e(t, TR-.20, TR-.02); ri = e(t, TR+.1, TR+.3)
    em(lia, (X0+.55, Y0-.95, 0), mix(-.25, -.75, vi), maoDw=tuple(v3(v3((X0+.80, Y0-1.30, 1.10), (X0+1.05, Y0-.98, 1.52), a), (X0+.85, Y0-1.20, .90), alto)), cotD=(.8, .5, -.6), dedosD=MA['aberta'], abreD=.8*a, maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1), olhar=mix(mix(.35, -.45, vi), -.15, max(ri*.6, alto)), cabeca=.08*(1-alto)+sen(t, 2., .03), queixo=-.34*alto, rosto=dict(boca='o', olho=1.1, sobry=.6, px=-.8) if .42 < t < 1.02 else (SUSTO if alto > .3 else dict(boca='sorriso', sobr=-.5, sobry=.1, px=.5 if t < TR else -.6)), quadril=(0, 0, .885+sen(t, 3., .004)))
    povo(t, f, alto, novo)
    k = e(t, .15, 1.1)*(1-e(t, TS+.2, TS+.36)**2); em(mag, (X0-.42, Y0+3.2, 0), .15, maoE=(-.40, -.20, mix(1.1, 1.66, k)), maoD=(.40, -.25, mix(1.1, 1.64, k)), dedosE=MA['aberta'], dedosD=MA['aberta'], queixo=-.3*alto, rosto=dict(boca='traco') if t < TS else SUSTO); cai_ = e(t, TS+.2, TS+.40)**2; G_['ima'].location.z = mix(mix(-1.55, .10, k)+sen(t, 4., .03), -2.42, cai_)   # na sirene ela solta tudo: as chapas caem no chão, nunca param na altura do rosto
    on = 0. if t < TR else fogo_(f, 1.)*(1.8 if t < TR+.10 else 1.)*(1-e(t, TR+.34, TR+.44)); a_ = V(mao(lia, 'D')); G_['l'][0].data.energy = 34*on; G_['l'][0].location = a_+V((0, -.15, 0)); li = e(t, TR+.03, TR+.10); apaga = e(t, TS-.02, TS+.04); G_['mq'].data.energy = 60*li*(1-apaga)*(1 if t > TR+.3 else (1.6 if f % 4 < 2 else .5))
    [setattr(o.data, 'energy', v_*(1-.80*apaga)*(1+.35*li*(1-apaga))) for o, v_ in G_['lz']]; gr_ = (t-TS)*5.2; pu = apaga*(.55+.45*math.sin(gr_*1.)); G_['r'][0].data.energy = 1300*pu; G_['r'][1].data.energy = 1500*apaga*(.55-.45*math.sin(gr_))
    c_ = spline([(0., (X0-1.05, Y0-4.6, .75), (X0-1.75, Y0-.3, 2.35), 19), (.32, (X0-1.05, Y0-4.45, .80), (X0-1.70, Y0-.4, 1.95), 19), (.88, (X0-.35, Y0-4.35, .95), (X0-.55, Y0-.6, 1.30), 19.5), (1.36, (X0+.45, Y0-4.15, 1.20), (X0+.10, Y0-.4, 1.52), 20), (2.02, (X0+.42, Y0-3.75, 1.10), (X0+.05, Y0-.3, 1.62), 20), (2.5, (X0+.18, Y0-3.75, .62), (X0-.05, Y0+.2, 2.25), 18.5), (3.0, (X0+.10, Y0-3.70, .50), (X0-.05, Y0+.4, 2.45), 18)], t); tr = (.06*math.exp(-q*8) if q > 0 else 0)+(.03*math.exp(-(t-TP)*9) if t > TP else 0)+(.05*math.exp(-(t-TR)*8) if t > TR else 0)+.012*apaga
    mira(V(c_[:3])+treme(f, tr), V(c_[3:6]), float(c_[6]), .02, '#f4d2ae' if apaga < .5 else '#f09a88', (-.6, .5, .5), mix(.62, .50, apaga))
    EXTRA['foco'] = (4.2, .55)
    if 0 <= q < .9: ef('po', (P0.x, P0.y-.3, 1.25), .55, q*30)
    if t >= TP: ef('agua', (P1.x, P1.y, .03), .62, (t-TP)*30)
    if on > .05: ef('raio', tuple(a_), (X0+1.20, Y0-.62, 1.72), 9.); ef('raio', tuple(a_), (X0+1.45, Y0-.62, 1.92), 6.)
    if TR <= t < TR+.07: EXTRA['clarao'] = .35
    if apaga > .1: ef('sirene', (X0-1.7, Y0+4.6, 5.6), RO, gr_); ef('sirene', (X0+4.6, Y0+8.6, 6.6), RO, gr_+1.6)
    ef('vapor', (X0-2.6, Y0+4.5, 1.2), 1.1); ef('vapor', (X0+3., Y0+1.4, 1.2), .9); z = G_['ima'].location.z; k > .1 and (ef('ima', (X0-.80, Y0+3.1, mix(1.15, 1.7, k)), (X0-.1, Y0+3.1, 2.7+z)), ef('ima', (X0-.02, Y0+3.1, mix(1.15, 1.68, k)), (X0-.9, Y0+3.1, 2.5+z)))
    if t < TC or .70 < t < TP: VEL[1] = tuple((pos-G_.get('pant', pos))) if (pos-G_.get('pant', pos)).length < .8 else (0, 0, 0)
    G_['pant'] = pos.copy()
def poca_mat():
    m = bpy.data.materials.new('poca_ep'); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (.012, .014, .020, 1); p.inputs['Roughness'].default_value = .05; p.inputs['Specular IOR Level'].default_value = 1.; no = m.node_tree.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5.; bu = m.node_tree.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .05; m.node_tree.links.new(no.outputs[0], bu.inputs['Height']); m.node_tree.links.new(bu.outputs[0], p.inputs['Normal']); return m
FN = dict(poderes=poderes, muro=muro, drone=drone, solda=solda, cabo=cabo, mercado=mercado)
def converte():
    s_ = []
    for x in EF:
        q = [x[0]]
        for i, y in enumerate(x[1:]):
            if x[0] in ('costura', 'facho', 'jato', 'agua', 'po'): q.append(ponto(V(y)) if hasattr(y, '__len__') and not isinstance(y, str) and len(y) == 3 else y)
            elif isinstance(y, V): q.append(ponto(y) if not (x[0] in ('buraco', 'laser') and i in (1, 2)) else ponto(x[1]+y.normalized()*(x[3] if x[0] == 'laser' else 6.)))
            else: q.append(y)
        s_.append(q)
    return s_
def luz_cheia(guarda=False):
    """a sirene baixa as luzes do mercado: a força original fica guardada no próprio objeto e volta antes de cada cena, senão a rodada seguinte sai mais escura e o vídeo pisca"""
    guarda and bpy.context.view_layer.update()
    for o in sc.objects:
        if guarda and 'cheia' not in o and o.type == 'LIGHT' and o not in LUZQ and (o.matrix_world.translation-V((X0, Y0, 2))).length < 22: o['cheia'] = o.data.energy
        if 'cheia' in o: o.data.energy = o['cheia']
def roda(D, QA, QB, PASSO=1, LG=432, AMO=6):
    os.makedirs(D, exist_ok=True); r.resolution_x, r.resolution_y = LG, LG*16//9; sc.cycles.samples = AMO; bpy.app.debug_value = 0; r.use_file_extension = True; J = {}; atual = None; arq = f'{D}/pontos_{QA}_{os.getpid()}.json'
    for c, a, b in CENAS:
        for f in range(a, b):
            if not QA <= f < QB or (f-QA) % PASSO or (os.path.exists(f'{D}/{f:03d}.exr') and not SERV): continue
            t1 = time.time(); EF.clear(); VEL.clear(); EXTRA.clear(); novo = atual != c; atual = c; novo and luz_cheia(True); sc.frame_set(f); FN[c]((f-a)/30, f, novo)
            if novo: EF.clear(); VEL.clear(); EXTRA.clear(); FN[c]((f-a)/30, f, False)
            bpy.context.view_layer.update(); t2 = time.time(); W_ = cam.matrix_world.inverted(); J[f] = dict(lente=cam.data.lens/24, e=converte(), hora=time.time(), f=f, sem=a+1, cena=c, cam=[list(x) for x in W_][:3], vel={str(k): v for k, v in VEL.items()}, **EXTRA); r.filepath = f'{D}/{f:03d}.exr'; bpy.ops.render.render(write_still=True); json.dump(J, open(arq+'.t', 'w')); os.replace(arq+'.t', arq); print('quadro', f, c, round(time.time()-t1, 1), 'pose', round(t2-t1, 1), 'render', round(time.time()-t2, 1), flush=True)
def varre(QA=0, QB=1287, PASSO=30):
    """prova de que NADA ATRAVESSA PAREDE: em cada quadro pedido, cruza triângulo por triângulo tudo que se mexe com a cidade parada, e mede a folga da câmera"""
    from mathutils.bvhtree import BVHTree as BT
    def arv(L): vs, fs = [], []; [(fs.extend(tuple(len(vs)+i for i in p.vertices) for p in o.data.polygons), vs.extend(o.matrix_world@v.co for v in o.data.vertices)) for o in L if o.type == 'MESH']; return BT.FromPolygons(vs, fs) if fs else None
    t0_ = time.time(); bpy.context.view_layer.update(); A1 = arv(d9.FIXO); print('árvore', round(time.time()-t0_), flush=True); ruim = {}; tot = 0; atual = None; mv = [(a, [a[1]]+([a[6]] if a[0] == 'bonde' else [])) for a in d9.ANIMA]; ant = None
    for c, a, b in CENAS:
        for f in range(a, b, PASSO):
            if not QA <= f < QB: continue
            EF.clear(); EXTRA.clear(); novo = atual != c; atual = c; FN[c]((f-a)/30, f, novo); bpy.context.view_layer.update()
            if novo: A2 = arv([o for k in ('parede', 'oficina', 'muro', 'mercado', 'fora') for o in GR.get(k, []) if not o.hide_render and o.name not in ('tampa', 'lampiao') and o.parent is None and (k != 'fora' or f < 796)]); ant = None
            for k, L in mv:
                for o in L:
                    if o.location.z < -100 or o.hide_render: continue
                    dz = .07 if k[0] in ('gente', 'anda') else 0; M_ = o.matrix_world; T_v = [M_@v.co+V((0, 0, dz)) for v in o.data.vertices]; B_ = BT.FromPolygons(T_v, [tuple(p.vertices) for p in o.data.polygons]); tot += 1; n = sum(len(B_.overlap(x)) for x in (A1, A2) if x)
                    if n: ruim.setdefault((k[0], o.name), []).append((f, n))
            for nm, L, dz in [('carro', [G_['cr']], .06)]*(c == 'poderes' and 'cr' in G_)+[('placa', [q_[0] for q_ in G_['pl']], .0)]*(c == 'poderes' and 'pl' in G_)+[(k, [o for o in h.raiz.children_recursive if o.type == 'MESH'], .04) for k, h in (('teo', teo), ('lia', lia), ('mag', mag))]: # quem atua
                for o in L:
                    if o.hide_render or o.matrix_world.translation.z < -50 or abs(o.matrix_world.translation.x) > 500: continue
                    M_ = o.matrix_world; B_ = BT.FromPolygons([M_@v.co+V((0, 0, dz)) for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons]); tot += 1; L_ = [M_@o.data.polygons[i].center for x in (A1, A2) if x for i, _ in B_.overlap(x)]; n = len(L_)
                    if n: m_ = sum(L_, V())/n; ruim.setdefault((nm, c, o.name), []).append((f, n, [round(v, 2) for v in m_], 'cidade' if B_.overlap(A1) else 'cena'))
            p = cam.matrix_world.translation.copy(); d = min((x.find_nearest(p)[3] or 99) for x in (A1, A2) if x); cor = ant is not None and any(x.ray_cast(ant, (p-ant).normalized(), (p-ant).length)[0] for x in (A1, A2) if x and (p-ant).length > 1e-4); ant = p
            if d < .25 or cor: ruim.setdefault(('câmera', c), []).append((f, round(d, 2), cor))
    print('VARRIDA', tot, 'posições;', len(ruim), 'problemas', {k: v[:4] for k, v in sorted(ruim.items(), key=str)}, round(time.time()-t0_), 's', flush=True)
# ==== fim da parte relida ====
if SERV:
    os.makedirs(PA+'/fila', exist_ok=True); print('pronto', flush=True)
    while True:
        L = sorted(os.listdir(PA+'/fila')); L = [x for x in L if not x.endswith('.t')]
        if 'sair' in L: break
        if not L: time.sleep(.3); continue
        try: p_ = open(PA+'/fila/'+L[0]).read().split(); os.remove(PA+'/fila/'+L[0])
        except (FileNotFoundError, IndexError): continue
        try: x_ = open(os.path.join(AQ, 'ep1.py')).read(); exec(compile(x_[x_.index('# ==== daqui'):x_.index('# ==== fim da')], 'ep1', 'exec'), globals()); (varre if p_[0] == 'varre' else lambda *a: roda(p_[0], *a))(*[int(x) for x in p_[1:]]); print('FEITO', p_[1:], flush=True)
        except Exception: traceback.print_exc(); sys.stderr.flush(); print('ERRO', flush=True)
else: roda(PA, *[int(x) for x in ARGS])
