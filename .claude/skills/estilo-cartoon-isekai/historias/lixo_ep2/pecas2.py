"""PEÇAS DO EPISÓDIO 2: elenco em roupa de praia, gigante de gelo, crosta que sobe no guarda, asas que congelam, sal, isopor, luva.
python pecas2.py saida.png"""
from praia import *; import praia as PA; _d = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(_d, *p)) for p in (("..", "sem_poder"), ("..", "mistura"), (".",))]; import cenas as CN, cenas_a as CA_; from cenas_a import em_pe, vive, corpo, alcanca; from cenas_b import rel, Bicho, sua; from pecas_sp import Graos, ico, sm, jato, estouro, monte, C_, E_, ruido, Monstro; from monstros import aceso; from desenho import *; from parte4_planos import Asas as Asas0, costas, some, raiz; import elenco as E; from objetos_cel import Celular
D = dict
# ---------- roupas ----------
def florida(c1='#ffffff', c2='#ffd23a', fundo=None):
    def f(d, X, B, Y, c):
        g = np.random.default_rng(3)
        for i in range(26):
            x, y, t = g.uniform(0, 900), g.uniform(0, 1800), g.uniform(50, 84); q = g.uniform(0, 6); [E.oval(d, x+math.cos(q+k*1.257)*t*.62, y+math.sin(q+k*1.257)*t*.62, t*.44, t*.44, fill=c1 if i % 2 else c2) for k in range(5)]; E.oval(d, x, y, t*.28, t*.28, fill='#ff7a2a' if i % 2 else '#ffffff')
        d.line((X(0), Y(1), X(0), Y(0)), fill=E.mul(c, .55), width=12); [E.oval(d, X(.0), Y(v), 20, 20, fill='#fff6e0', outline=E.mul(c, .4), width=6) for v in (.80, .58, .36, .14)]; d.polygon([(X(-.44), Y(1)), (X(.44), Y(1)), (X(0), Y(.74))], fill='#c27d52', outline=E.mul(c, .4)); [d.polygon([(X(l*.44), Y(1)), (X(l*.70), Y(.92)), (X(l*.22), Y(.72)), (X(0), Y(.74))], fill=E.mul(c, 1.2), outline=E.mul(c, .4)) for l in (-1, 1)]
    return f
def curta(pele, v=.40, faixa='#fff6e0', flor=False):
    """manga ou calça curta: pano até v, pele dali para baixo"""
    def f(d, X, B, Y, c):
        if flor: g = np.random.default_rng(5); [[E.oval(d, x+math.cos(k*1.257)*34, y+math.sin(k*1.257)*34, 26, 26, fill='#fff') for k in range(5)] for x, y in zip(g.uniform(0, 900, 9), g.uniform(Y(0), Y(v), 9) if Y(0) < Y(v) else g.uniform(Y(v), Y(0), 9))]
        a, b = sorted((Y(v), Y(1.02))); d.rectangle((0, a, 900, b), fill=pele); a, b = sorted((Y(v), Y(v-.05))); d.rectangle((0, a, 900, b), fill=faixa); d.line((0, Y(v), 900, Y(v)), fill=E.mul(c, .32), width=12)
    return f
def regata(txt, cor2='#fff6e0', listra=False):
    def f(d, X, B, Y, c):
        if listra: [d.rectangle((0, Y(v+.09), 900, Y(v)), fill=cor2) for v in np.arange(.02, 1, .18)]
        else: [d.rectangle((0, Y(a), 900, Y(b)), fill=cor2) for a, b in ((.30, .24), (.20, .14))]
        for F in (X, B): d.rounded_rectangle((F(-.62), Y(.74), F(.62), Y(.50)) if F(.62) > F(-.62) else (F(.62), Y(.74), F(-.62), Y(.50)), 16, fill='#fff6e0', outline=E.mul(c, .35), width=9); d.text((F(0), Y(.62)), txt, font=E.fonte_(58), fill='#c8281e', anchor='mm')
    return f
def rr(h, **k): return troca_rosto(h, **k)
def nina(): return rr(E.Enluvada('nina', pele='#c27d52', sombra='#cfc4c4', cabelo='#b8451c', risco='#7a3a20', iris='#1f9a86', cab=dict(semente=4, alto=(.02, 0), ondas=(8, .05), franja=.50, bico=0), penteado=E.abacaxi, rosto_=dict(cilios=1, sardas=True, labio='#a8503e'), extra=None, graxa=[(-.44, -.20, .12)], cinto='#2b2731', bota='#e2483a', biqueira='#f6efe0', cano=.205, kit=[E.bobes()], roupa=dict(tronco='#2f8fd0', manga='#2f8fd0', calca='#ffb02f', punho='#ffd23a', punho_liso=1, luva='#ffd23a', detalhe='#f6efe0'), arte=dict(tronco=florida(), manga=curta('#c27d52', .30), calca=curta('#c27d52', .44))), sobrancelha='#4e1a12', sujo=[(-.56, -.20, .11)], rubor=.10, iris_='#2c5a40')
def guarda(): return rr(E.Morador('guarda', pele='#e6a582', sombra='#d2c6c8', cabelo='#cfc8c0', risco='#7a7480', iris='#4a6a8a', cab=dict(semente=5, alto=(-.10, 0), ondas=(6, .02), franja=.30, bico=0), penteado=E.gomalina, rosto_=dict(), extra=None, cinto='#fff6e0', bota='#4a3240', biqueira='#7a5a62', cano=.120, kit=[elmo(), bigode()], roupa=dict(tronco='#e8382e', manga='#e6a582', calca='#e8382e', punho='#e6a582', punho_liso=1, luva='#e6a582', detalhe='#fff6e0'), arte=dict(tronco=regata('GUARDA'), calca=curta('#e6a582', .36))), sobrancelha='#8a807e', rubor=.45)
def boia_pato():
    """boia de pato na cintura do herói"""
    def cria(s):
        r_ = raiz('pato'); am, la, pr, br = tinta2('pato_am', '#ffdc3a', '#e0902a'), tinta2('pato_la', '#ff7a2a', '#c04a2a'), tinta2('pato_pr', '#2a1620', '#2a1620'), tinta2('pato_br', '#ffffff', '#c8d0f0'); n = 36; tubo_('pato_anel', [(math.cos(a)*.235, math.sin(a)*.205, 0) for a in np.linspace(0, 2*math.pi, n+1)], [.082, .082], am, 16, 48, .007, r_); tubo_('pato_pesc', [(0, -.25, .02), (0, -.315, .09), (0, -.315, .19), (0, -.325, .25)], [.055, .050, .062, .02], am, 14, 14, .006, r_); tubo_('pato_bico', [(0, -.36, .195), (0, -.41, .185), (0, -.435, .18)], [.030, .024, .008], la, 10, 6, .005, r_, .55)
        for l in (-1, 1): tubo_('pato_olho', [(l*.045, -.345, .222), (l*.055, -.358, .222)], [.017, .015], br, 10, 2, .003, r_); tubo_('pato_pup', [(l*.053, -.358, .222), (l*.058, -.364, .222)], [.009, .008], pr, 8, 2, .0, r_)
        tubo_('pato_rabo', [(0, .25, .04), (0, .33, .12)], [.05, .01], am, 10, 5, .006, r_); r_.parent = s.raiz; r_.rotation_mode = 'QUATERNION'
        def m(p, G): h = V(p['quadril']); r_.location = h+V((0, 0, .09)); r_.rotation_quaternion = (Matrix.Rotation(p.get('tomba', 0), 3, 'Y')@Matrix.Rotation(p.get('inclina', 0), 3, 'X')).to_quaternion()
        return m
    return cria
def valente(pato=True):
    return rr(E.Morador('valente', pele='#edb98e', sombra='#d6ccc6', cabelo='#e8a41c', risco='#a8701c', iris='#2f7ad0', cab=dict(semente=6, alto=(.05, 0), ondas=(8, .04), franja=.46, bico=0), penteado=E.juba, rosto_=dict(), extra=None, cinto='#c0283c', bota='#e0a424', biqueira='#fff0b0', cano=.170, kit=[E.ombreira('E', '#f2b62a', 3, None, .040, False, 1.12), E.ombreira('D', '#f2b62a', 3, None, .040, False, 1.12), E.joelheira('#f2b62a', 'ED', None), E.capa()]+([boia_pato()] if pato else []), roupa=dict(tronco='#f2b62a', manga='#c0283c', calca='#f4ead8', punho='#f2b62a', punho_liso=1, luva='#c0283c', detalhe='#fff0b0'), arte=dict(tronco=E.couraca(), manga=E.manga_ouro(), calca=E.calca_ouro())), sobrancelha='#a8701c', rubor=.18)
POVO = (('#c98a62', '#3a2418', '#ff7a4a', '#2fa0d8', 'gomalina'), ('#f0c8a0', '#e8a41c', '#3fc07a', '#ffb02f', 'juba'), ('#7a4a30', '#2a1a1a', '#ffd23a', '#8a5ad8', 'abacaxi'), ('#e6a582', '#8a3a20', '#ff7ab0', '#3f8ae8', 'juba'), ('#a86a44', '#4a2a1a', '#6ad0e0', '#ff5a5a', 'gomalina'), ('#f4d0b4', '#6a4a8a', '#fff0d0', '#3fc07a', 'abacaxi'))
def banhista(i):
    p, c, t, b, pe = POVO[i % 6]; return rr(E.Morador('povo%d' % i, pele=p, sombra='#cfc4c4', cabelo=c, risco=E.mul_hex(c, .6) if hasattr(E, 'mul_hex') else MT_mul(c, .6), iris='#4a3a2a', cab=dict(semente=i, alto=(0, 0), ondas=(7, .04), franja=.46, bico=0), penteado=getattr(E, pe), rosto_=dict(), extra=None, cinto='#fff6e0', bota=p, biqueira=p, cano=.06, kit=[], roupa=dict(tronco=t, manga=t, calca=b, punho=p, punho_liso=1, luva=p, detalhe='#fff'), arte=dict(tronco=florida() if i % 2 else regata('SOL', listra=True), manga=curta(p, .30), calca=curta(p, .42))), sobrancelha=MT_mul(c, .7), rubor=.3, sono=0.)
# ---------- gigante ----------
def gelo_gig():
    """gelo do gigante: mais escuro que o do castelo, para ele saltar do fundo"""
    g = H['gelo']; H['gelo'] = dict(frio=('#1f58b8', '#4aa0ea', '#b4e6ff'), fim=('#4a50b8', '#8fa4ee', '#ffe0d0')).get('fim' if H['dir'][0] < 0 else 'frio'); m = gelo('gig_gelo', 1., risca=True, corte=(.48, .80)); H['gelo'] = g; return m
class GiganteGelo(Monstro):
    """3 m: pedras de gelo encaixadas, ombros de cristal, punhos enormes, barba de pingentes, coroa torta, olhos acesos"""
    traco = .020; cor_luz = '#8fe8ff'; pot = 0.; foco = (0, -.8, 2.)
    def monta(s):
        G = gelo_gig(); N = gelo('gig_neve', 1.06, risca=False); K = tinta2('gig_esc', '#1c3f86', '#122a60'); s.osso('tr', (0, 0, .9)); s.osso('cab', (0, -.20, 2.25), 'tr'); s.osso('queixo', (0, -.35, 2.30), 'cab')
        for l, k in ((1, 'D'), (-1, 'E')): s.osso('om'+k, (l*.95, -.05, 2.05), 'tr'); s.osso('an'+k, (l*1.40, -.15, 1.30), 'om'+k); s.osso('ma'+k, (l*1.50, -.35, .55), 'an'+k)
        R = lambda c, r, sd, o, q=1., n=30: s.rocha(G, c, r, sd, o, (q, q, q), n, 26)
        R((0, .05, .12), (1.05, .85, .50), 1, 'r', .86); R((0, .05, .72), (.78, .62, .55), 2, 'tr', .93); R((0, 0, 1.52), (1.02, .74, .78), 3, 'tr'); R((.34, -.34, 1.66), (.46, .34, .42), 4, 'tr', 1.05); R((-.34, -.34, 1.66), (.46, .34, .42), 5, 'tr', 1.05); R((0, -.24, 2.66), (.50, .46, .50), 6, 'cab', 1.02); s.bola(G, (0, -.50, 2.35), (.32, .24, .15), 'queixo', m=10); R((0, -.56, 2.92), (.46, .20, .11), 8, 'cab', 1.12)
        for l, k in ((1, 'D'), (-1, 'E')):
            R((l*.98, 0, 2.12), (.52, .50, .46), 9+l, 'om'+k, 1.04); R((l*1.24, -.06, 1.66), (.30, .30, .44), 12+l, 'om'+k, .92); R((l*1.44, -.20, 1.08), (.40, .40, .50), 15+l, 'an'+k); R((l*1.50, -.42, .46), (.52, .50, .44), 18+l, 'ma'+k, 1.03); [R((l*1.50+q*.24, -.80, .36), (.17, .22, .19), 30+q+l*4, 'ma'+k, 1.08, 20) for q in (-1, 0, 1)]
            for a, b, h, r in ((.98, .10, .95, .17), (1.25, .05, .75, .14), (.72, .18, .70, .13), (1.1, -.18, .5, .10)): s.pedra_cristal(G, (l*a, b, 2.36), (l*.45*(a-.4), .15, 1), h, r, 'om'+k, 5)
            for q in range(3): s.pedra_cristal(G, (l*1.70, -.1, .90+.2*q), (l*1, .2, .7), .42, .08, 'an'+k, 5)
            s.bola(aceso('gig_olho', '#eafcff', 1.), (l*.19, -.665, 2.72), (.115, .05, .085), 'cab', m=12, traco=False); s.bola(aceso('gig_iris', '#1f8cf0', 1.), (l*.17, -.708, 2.715), (.050, .02, .055), 'cab', m=10, traco=False); s.tubo(K, [(l*.05, -.70, 2.78), (l*.20, -.715, 2.84), (l*.36, -.64, 2.93)], [.03, .05, .03], 'cab', 8, n=8, traco=False)
        s.bola(K, (0, -.66, 2.47), (.27, .07, .085), 'cab', m=14, traco=False)
        for i, x in enumerate(np.linspace(-.20, .20, 5)): s.pedra_cristal(N, (x, -.70, 2.53), (0, 0, -1), .10, .035, 'cab', 4)
        for i, x in enumerate(np.linspace(-.17, .17, 4)): s.pedra_cristal(N, (x, -.72, 2.42), (0, 0, 1), .08, .03, 'queixo', 4)
        for i in range(11): a = -1.25+2.5*i/10; s.pedra_cristal(G, (math.sin(a)*.34, -.30-math.cos(a)*.38, 2.28), (math.sin(a)*.1, -.05, -1), .34+.40*math.cos(a)**2+.08*(i % 2), .075, 'queixo', 5, (1.08, 1.06, 1.04))
        for i in range(7): a = -1.3+2.6*i/6; s.pedra_cristal(G, (math.sin(a)*.40, -.22-math.cos(a)*.20, 3.02), (math.sin(a)*.5, -.1, 1), .34+.30*math.cos(a)+.1*(i % 2), .10, 'cab', 5)
        g = np.random.default_rng(3)
        for i in range(9): a = g.uniform(1.0, 5.3); s.pedra_cristal(G, (math.sin(a)*.6, -math.cos(a)*.45+.1, 1.7+g.uniform(-.3, .3)), (math.sin(a), -math.cos(a), .9), g.uniform(.4, .8), .11, 'tr', 5)
        for i in range(12): a = i*.5236; s.pedra_cristal(G, (math.sin(a)*.9, math.cos(a)*.75, -.05), (math.sin(a)*.8, math.cos(a)*.8, 1), .5+.25*(i % 3), .13, 'r', 5)
        for c, r, o in (((0, .05, 2.24), (.55, .42, .10), 'tr'), ((.98, .02, 2.50), (.34, .32, .09), 'omD'), ((-.98, .02, 2.50), (.34, .32, .09), 'omE')): s.bola(N, c, r, o, m=14)
class Gigante(Bicho):
    def __init__(s, pos, giro=0., esc=1.5): s.f = GiganteGelo(); s.pos = Coluna([(0, pos, 'c')]); s.giro = Coluna([(0, giro, 'c')]); s.esc = esc; s.C = {k: Coluna([(0, v, 'c')]) for k, v in s.N0.items()}
    N0 = dict(tr=(0, 0, 0), cab=(0, 0, 0), queixo=(0, 0, 0), omD=(0, 0, 0), omE=(0, 0, 0), anD=(0, 0, 0), anE=(0, 0, 0), maD=(0, 0, 0), maE=(0, 0, 0))
# ---------- gelo no guarda ----------
class Crosta:
    """gelo que sobe no corpo. em(pos, altura): o bloco é uma casca facetada, com pontas na beirada que nascem quando o gelo chega nelas"""
    def __init__(s, nome='crosta', raio=.34, sem=1):
        s.raiz = raiz(nome); g = np.random.default_rng(sem); s.n, s.m = 11, 9; s.R = raio*(1+g.normal(0, .06, (40, s.n))); s.A = np.linspace(0, 2*math.pi, s.n, endpoint=False)+g.normal(0, .07, s.n); n, m = s.n, s.m; s.o = malha(nome, [(0, 0, 0)]*(n*m+1), [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(m-1) for j in range(n)]+[((m-1)*n+j, (m-1)*n+(j+1) % n, n*m) for j in range(n)], gelo('gelo_crosta', 1., .62), liso=False, cor=[(1, 1, 1, 1)]*(n*m+1), pai=s.raiz); tracar(s.o, TR(), .009)
        s.P = []; mt = gelo('gelo_ponta', 1.04, .25)
        for i in range(34): z = .0 if i < 14 else g.uniform(.15, 1.75); a = g.uniform(0, 6.283); h = g.uniform(.16, .40)*(1 if i < 14 else .75); r = raio*(.95 if i >= 14 else 1.12); o = malha('ponta', [(math.cos(q)*h*.22, math.sin(q)*h*.22, 0) for q in np.linspace(0, 6.283, 5, endpoint=False)]+[(0, 0, h)], [(j, (j+1) % 5, 5) for j in range(5)], mt, liso=False, cor=[(1, 1, 1, 1)]*6, pai=s.raiz); tracar(o, TR(), .007); d = V((math.cos(a), math.sin(a), 1.5 if i < 14 else .8)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.location = (math.cos(a)*r*.92, math.sin(a)*r*.80, z); s.P.append((o, z))
    def em(s, pos, h, base=0.):
        esc = h-base < .03; some(s.raiz, esc); s.raiz.location = pos
        if esc: return
        n, m = s.n, s.m; v = np.zeros((n*m+1, 3)); z = np.linspace(base, h, m)
        for i in range(m): k = z[i]/1.9*36; a = int(k) % 39; f = k-int(k); r = (s.R[a]*(1-f)+s.R[a+1]*f)*(1.22-.30*min(1, z[i]/.5)-.10*lim((z[i]-1.25)/.3)); v[i*n:(i+1)*n] = np.stack([np.cos(s.A)*r, np.sin(s.A)*r*.84, z[i]+(.05*np.sin(s.A*3+1) if i == m-1 else 0*s.A)], 1)
        v[-1] = (0, 0, h); s.o.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); s.o.data.update()
        for o, zp in s.P: k = lim((h-zp)/.14) if zp >= base-.01 else 0; o.hide_render = k < .05; o.scale = (k,)*3
class Asas(Asas0):
    """as asas azuis do voto; gelada(k) cobre de gelo e pendura pingentes"""
    def __init__(s):
        super().__init__(); s.K = []; s.pg = []
        for n in ('asa_mem', 'asa_osso'):
            m = bpy.data.materials[n]; t = m.node_tree; e = next(q for q in t.nodes if q.type == 'EMISSION'); src = e.inputs[0].links[0].from_socket; no = t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5.; tc = t.nodes.new('ShaderNodeTexCoord'); t.links.new(tc.outputs['Object'], no.inputs['Vector']); th = t.nodes.new('ShaderNodeMath'); th.operation = 'LESS_THAN'; t.links.new(no.outputs[0], th.inputs[0]); th.inputs[1].default_value = 0.; x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; t.links.new(th.outputs[0], x.inputs[0]); t.links.new(src, x.inputs[6]); x.inputs[7].default_value = srgb('#e8faff'); t.links.new(x.outputs[2], e.inputs[0]); s.K.append(th.inputs[1])
        mt = gelo('gelo_ponta', 1.04, .25)
        for l, r_ in s.L:
            for i in range(9): u = i/8; o = malha('ping', [(math.cos(q)*.026, math.sin(q)*.026, 0) for q in np.linspace(0, 6.283, 5, endpoint=False)]+[(0, 0, -.20-.14*(i % 3))], [(j, 5, (j+1) % 5) for j in range(5)], mt, liso=False, cor=[(1, 1, 1, 1)]*6, pai=r_); tracar(o, TR(), .006); o.location = (l*(.18+1.05*u), 0, -.20+.48*u**2); s.pg.append((o, .3+.06*i))
    def gelada(s, k): [setattr(q, 'default_value', .28+.5*k if k > .01 else 0.) for q in s.K]; [(setattr(o, 'hide_render', k < a), setattr(o, 'scale', (1, 1, lim((k-a)/.3)))) for o, a in s.pg]
# ---------- objetos ----------
def _ponha(r, p, z=(0, 0, 1), face=(0, -1, 0), k=1.): from_ = __import__('objetos_cel').eixos; r.matrix_world = Matrix.Translation(V(p))@from_(z, face)@Matrix.Scale(k, 4)
class Peca3:
    def poe(s, p, z=(0, 0, 1), face=(0, -1, 0), k=1.): _ponha(s.raiz, p, z, face, k)
class Picole(Peca3):
    def __init__(s): s.raiz = raiz('picole'); tubo_('pi_p', [(0, 0, -.07), (0, 0, .03)], [.010, .010], tinta2('pi_pau', '#e8c88a', '#b8905a'), 8, 2, .004, s.raiz, .6); tubo_('pi_a', [(0, 0, .02), (0, 0, .035), (0, 0, .085)], [.030, .036, .036], tinta2('pi_rosa', '#ff5a8a', '#c83a7a'), 16, 6, .0055, s.raiz, .55); tubo_('pi_b', [(0, 0, .085), (0, 0, .135), (0, 0, .158), (0, 0, .168)], [.036, .036, .026, .008], tinta2('pi_am', '#ffd23a', '#e8902a'), 16, 8, .0055, s.raiz, .55)
class SacoSal(Peca3):
    """saco de pano branco com SAL escrito; boca em +z, origem no meio"""
    def __init__(s):
        s.raiz = raiz('sacosal'); pa = tinta2('sal_pano', '#fff4dc', '#b8a8d0'); tubo_('sal_c', [(0, 0, -.20), (0, 0, -.19), (0, 0, -.06), (0, 0, .08), (0, 0, .15), (0, 0, .185), (0, 0, .22)], [.10, .150, .165, .140, .085, .075, .105], pa, 18, 22, .007, s.raiz, .8); tubo_('sal_n', [(0, 0, .215), (0, 0, .232)], [.092, .06], tinta2('sal_gr', '#ffffff', '#d4e4ff'), 16, 3, .0, s.raiz, .8); im = Image.new('RGB', (512, 320), '#fff4dc'); d = ImageDraw.Draw(im); d.rounded_rectangle((8, 8, 504, 312), 40, fill='#2f8fe0', outline='#1a3a78', width=12); d.text((256, 164), 'SAL', font=E.fonte_(230), fill='#ffffff', anchor='mm'); n = 10; v = [(math.sin(a)*.171, -math.cos(a)*.171*.8, z) for z in (-.115, .055) for a in np.linspace(-.72, .72, n)]; malha('sal_rot', v, [(i, i+1, n+i+1, n+i) for i in range(n-1)], M.chapado('sal_rot', '#ffffff', pil_img('sal_rot', im)), [(i/(n-1), j) for j in (0, 1) for i in range(n)], pai=s.raiz)
class Isopor(Peca3):
    """caixa de isopor aberta com gelo picado e latinhas; origem no chão, boca para cima"""
    def __init__(s):
        s.raiz = raiz('isopor'); b = tinta2('iso_b', '#f6f8ff', '#a8b4dc'); a = tinta2('iso_a', '#2f8fe0', '#1f5aa8'); w, d_, h, e = .30, .21, .34, .035; J = lambda n, c, t, m: tracar(malha(n, [(c[0]+x*t[0]/2, c[1]+y*t[1]/2, c[2]+z*t[2]/2) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], m, liso=False, pai=s.raiz), TR(), .007); J('iso1', (0, -d_, h/2), (w*2+e, e, h), b); J('iso2', (0, d_, h/2), (w*2+e, e, h), b); J('iso3', (-w, 0, h/2), (e, d_*2, h), b); J('iso4', (w, 0, h/2), (e, d_*2, h), b); J('iso5', (0, -d_-.02, h*.42), (w*2*.9, .012, h*.34), a); J('iso6', (0, d_+.16, h*.52), (w*2+e, e, h*1.08), b)
        g = np.random.default_rng(2); K = gelo('gelo_cubo', 1.05, risca=False); v, f = [], []
        for i in range(60): R_ = Euler(g.uniform(0, 6, 3)).to_matrix(); c = V((g.uniform(-w*.86, w*.86), g.uniform(-d_*.78, d_*.78), h-.07+g.uniform(0, .07))); k = len(v); v += [tuple(c+R_@V((x, y, z))*.034) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]; f += [tuple(k+q for q in t) for t in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5))]
        tracar(malha('iso_gelo', v, f, K, liso=False, cor=[(1, 1, 1, 1)]*len(v), pai=s.raiz), TR(), .004); [lata_(s.raiz, (x, y, h+.01), c) for x, y, c in ((-.16, .03, '#ff5a4a'), (.04, -.06, '#3fc07a'), (.18, .05, '#ffb02f'))]
def lata_(pai, p, cor='#ff5a4a', k=1.): x, y, z = p; c = cor[1:]; tubo_('lt'+c, [(x, y, z-.06), (x, y, z-.05), (x, y, z+.055), (x, y, z+.07)], [.030, .037, .037, .028], tinta2('lt'+c, cor, MT_mul(cor, .6)), 16, 8, .005, pai); tubo_('ltf'+c, [(x, y, z-.02), (x, y, z+.025)], [.0382, .0382], tinta2('lt_f', '#fff6e0', '#c8b8d8'), 16, 2, .0, pai); tubo_('ltt'+c, [(x, y, z+.066), (x, y, z+.073)], [.028, .026], tinta2('lt_t', '#d8e0f0', '#98a4c8'), 14, 2, .003, pai)
class Lata(Peca3):
    def __init__(s, cor='#ff5a4a'): s.raiz = raiz('lata'); lata_(s.raiz, (0, 0, 0), cor); s.ge = tubo_('lata_gelo', [(0, 0, -.062), (0, 0, .03), (0, 0, .066)], [.0395, .0395, .036], gelo('gelo_lata', 1.1, .35, False), 9, 5, .004, s.raiz)
class Luva(Peca3):
    """luva de borracha amarela, velha: rasgada, desbotada, com remendo. dedos em +z, palma em -y"""
    def __init__(s, cor='#e0b43a'):
        s.raiz = raiz('luva'); a = tinta2('luva_v', cor, '#9a6a3a'); tubo_('lu_p', [(0, 0, -.22), (0, 0, -.20), (0, 0, -.07), (0, 0, -.02), (0, 0, .05), (0, 0, .07)], [.066, .066, .046, .052, .056, .044], a, 16, 18, .0065, s.raiz, .55); [tubo_('lu_d', [(x, 0, .05), (x*1.25, -.006, .10), (x*1.42, -.016, .05+h)], [.0155, .016, .010], a, 10, 8, .005, s.raiz) for x, h in ((-.040, .10), (-.013, .125), (.014, .118), (.040, .092))]; tubo_('lu_po', [(.045, 0, .0), (.082, -.012, .035), (.095, -.02, .075)], [.018, .018, .010], a, 10, 8, .005, s.raiz); tubo_('lu_b', [(math.cos(q)*.069, math.sin(q)*.039, -.215) for q in np.linspace(0, 6.283, 25)], [.008, .008], tinta2('luva_b', '#c8902a', '#8a5a2a'), 7, 24, .004, s.raiz)
        re = tinta2('luva_r', '#c8452e', '#8a2a2a'); malha('lu_rem', [(x, -.0315, z) for x, z in ((-.022, -.030), (.024, -.024), (.020, .022), (-.026, .016))], [(0, 1, 2, 3)], re, liso=False, pai=s.raiz); [tubo_('lu_pt', [(x, -.034, z), (x+.012, -.034, z+.004)], [.003, .003], tinta2('luva_l', '#fff6e0', '#fff6e0'), 5, 2, .0, s.raiz) for x, z in ((-.034, -.02), (-.036, .004), (.018, -.016), (.016, .008))]; malha('lu_ras', [(.03, -.031, -.15), (.052, -.027, -.13), (.036, -.031, -.10), (.040, -.030, -.13)], [(0, 1, 3), (3, 1, 2)], tinta2('luva_f', '#4a2a2a', '#4a2a2a'), liso=False, pai=s.raiz)
class Lingua:
    """da boca até o gelo, esticando"""
    def __init__(s): s.m = tinta2('lingua', '#ff8a9c', '#ee5a78'); s.o = None; s.raiz = raiz('lingua')
    def poe(s, a, b, r=.034, fora=None):
        for o in list(s.raiz.children): bpy.data.objects.remove(o)
        a, b = V(a), V(b); m = (a+b)/2+V((0, 0, -.25*(b-a).length)); L = [a, m, b] if fora is None else [a, a+V(fora)*min(1, (b-a).length*4), m, b]; tubo_('ling', L, [r*.9, r*.75, r*1.25] if fora is None else [r*.9, r*.9, r*.75, r*1.25], s.m, 12, 14, .006, s.raiz, .6)
class Gota:
    """molécula d'água com cara: bola azul, olhos, dois braços. mao(l) alcança o ponto dado"""
    def __init__(s, r=.30, cor='#4ab4ff', som='#2a6fd0', nome='gota'):
        s.raiz = raiz(nome); s.r = r; m = tinta2(nome+'_c', cor, som); tubo_(nome, [(0, 0, -r*math.cos(a)) for a in np.linspace(.05, 3.09, 15)], [max(.01, r*math.sin(a)) for a in np.linspace(.05, 3.09, 15)], m, 28, 28, .012, s.raiz); tubo_(nome+'_b', [(-r*.42, -r*.80, r*.52), (-r*.24, -r*.80, r*.66)], [r*.10, r*.06], tinta2('gota_br', '#ffffff', '#ffffff'), 8, 4, 0, s.raiz); s.ol = []
        for l in (-1, 1): a = tubo_(nome+'_o', [(l*r*.32, -r*.86, r*.10), (l*r*.33, -r*1.0, r*.10)], [r*.21, r*.17], tinta2('gota_br', '#ffffff', '#ffffff'), 14, 2, .006, s.raiz); b = tubo_(nome+'_p', [(l*r*.29, -r*.99, r*.10), (l*r*.29, -r*1.05, r*.10)], [r*.10, r*.09], tinta2('gota_pr', '#1a1a3a', '#1a1a3a'), 10, 2, 0, s.raiz); s.ol += [a, b]
        s.bo = dict(riso=tubo_(nome+'_r', [(-r*.22, -r*.97, -r*.22), (0, -r*1.0, -r*.34), (r*.22, -r*.97, -r*.22)], [r*.045, r*.06, r*.045], tinta2('gota_pr', '#1a1a3a', '#1a1a3a'), 8, 10, 0, s.raiz), susto=tubo_(nome+'_s', [(0, -r*.92, -r*.30), (0, -r*1.02, -r*.30)], [r*.15, r*.13], tinta2('gota_pr', '#1a1a3a', '#1a1a3a'), 12, 2, 0, s.raiz)); s.br = raiz(nome+'_br'); s.mb = tinta2(nome+'_c', cor)
    def poe(s, p, maos=(None, None), boca='riso', giro=0.):
        s.raiz.location = p; s.raiz.rotation_euler = (0, 0, giro); [setattr(o, 'hide_render', k != boca) for k, o in s.bo.items()]
        for o in list(s.br.children): bpy.data.objects.remove(o)
        for l, q in zip((-1, 1), maos):
            a = V(p)+V((l*s.r*.86, -.02, -s.r*.1)); q = V(q) if q is not None else a+V((l*s.r*.5, -.05, -s.r*.4)); tubo_('gbr', [a, (a+q)/2+V((0, -.04, -.08)), q], [s.r*.15, s.r*.12, s.r*.13], s.mb, 10, 10, .008, s.br); tubo_('gma', [q+V((0, 0, -.045*s.r/.3)), q, q+V((0, 0, .045*s.r/.3))], [.02, s.r*.24, .02], s.mb, 12, 8, .008, s.br)
class Cubo(Peca3):
    """grão de sal com cara de folgado"""
    def __init__(s, r=.17):
        s.raiz = raiz('graosal'); m = tinta2('sal_cubo', '#ffffff', '#b8c4f0'); tracar(malha('sal_cubo', [(x*r, y*r, z*r) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], m, liso=False, pai=s.raiz), TR(), .013); p = tinta2('gota_pr', '#1a1a3a', '#1a1a3a')
        for l in (-1, 1): tubo_('sc_o', [(l*r*.38, -r*1.0, r*.22), (l*r*.38, -r*1.05, r*.22)], [r*.15, r*.15], p, 12, 2, 0, s.raiz); tubo_('sc_s', [(l*r*.14, -r*1.06, r*.44), (l*r*.62, -r*1.06, r*.56)], [r*.075, r*.075], p, 6, 2, 0, s.raiz)
        tubo_('sc_b', [(-r*.28, -r*1.04, -r*.34), (0, -r*1.04, -r*.42), (r*.34, -r*1.04, -r*.24)], [r*.06, r*.07, r*.06], p, 6, 8, 0, s.raiz)
if __name__ == '__main__':
    limpar(); cam = MT.camera(1100); monta('sol', onda_=False, orla=False); luz_gente('#fff6e8'); L = [(nina(), -2.0, D(boca='torta')), (guarda(), -.9, D(boca='sorriso', sono=.1)), (valente(), .25, D(boca='riso', sono=0.)), (banhista(0), 3.1, D(boca='o')), (banhista(2), 3.9, D(boca='riso')), (banhista(1), 4.7, D(boca='grito'))]
    for h, x, ro in L: F = em_pe(h, x, 0, 0); F.rosto((-99, ro)); F.col('brE', (0, (10, 30, 0, 40))); F.assa(1); F.pose(0)
    Gigante((1.4, 5.2, 0), 0.).poe(0); Crosta().em((-.9, 0, 0), .8); A_ = Asas(); A_.poe(Matrix.Translation((-4., 2, 1.9)), 10.); A_.gelada(.6); I = Isopor(); I.raiz.location = (-1.6, -1.3, 0); SacoSal().poe((-.9, -1.4, .2)); Lata().poe((-.4, -1.4, .1)); Luva().poe((.0, -1.5, .3)); Picole().poe((.4, -1.5, .1)); Lingua().poe((.7, -1.4, .3), (1.2, -1.4, .3)); Gota().poe((1.8, -1.2, .4)); Cubo().poe((2.6, -1.2, .3))
    sc = bpy.context.scene; MT.mira(cam, (.6, -9.5, 2.2), (.6, 1, 1.6), 34); sc.render.resolution_y = 1100; cam.data.sensor_fit = 'HORIZONTAL'; sc.cycles.samples = 5; sc.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True); print('OK')
