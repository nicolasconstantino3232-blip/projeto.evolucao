"""ELENCO QUE FALTAVA de Mistura Proibida: dora (som), juno (gelo), icaro (gravidade), bento (planta), colado (cola), salina (diretora) e Fera, a lama com o pano do brasão no peito."""
from turma import *; import turma as TU; from modelo2 import _dir, fluxo
def chanel(g, el=46, comp=-24, n=22, larg=.034):
    T = base_(g, el, 60, 16)
    for i in range(n): a = -112+224*i/(n-1); T.append((fluxo(a, 62, a*1.05, comp, 1.06, .12, 1.10, a*.03, 8), larg, .020, i % 3, .18))
    return T
def dora_c(): g = np.random.default_rng(21); T = chanel(g, 40, -34); T += [(fluxo(a, 66, a*.8, 14, 1.08, .14, 1.12, 0, 7), .030, .016, i % 3, .2) for i, a in enumerate(np.linspace(-46, 46, 9))]; return T   # franja comprida que tapa a testa
def juno_c(): # trança longa e franja lisa puxada
    g = np.random.default_rng(22); T = base_(g, 50, 70, 10); c = _dir(170, 40)*R*1.05
    for i in range(13): a = -66+i*11; T.append((fluxo(a*.35, 74, a, 20-abs(a)*.42, 1.07+.004*(i % 3), .13, 1.11, -6, 8), .040, .018, i % 3, .1))
    for i in range(9): b = c+V((.05*math.sin(i*1.9), R*.12+.01*i, -R*.26*i)); T.append(([b, b+V((.03*(-1)**i, .02, -R*.16)), b+V((0, .02, -R*.36))], .046-.002*i, .034, i % 3, .1))
    return T
def icaro_c(): # cabelo que flutua para cima
    g = np.random.default_rng(23); T = base_(g, 46, 58, 14)
    for i in range(30): a = i*2.39996; q = 90-52*math.sqrt(i/30); d = _dir(math.degrees(a) % 360-180, q); T.append(([d*R, d*R*1.16+V((0, 0, R*.10)), d*R*1.26+V((g.normal(0, .02), 0, R*.34)), d*R*1.24+V((g.normal(0, .03), 0, R*.62))], .040, .022, i % 3, .3))
    return T
def bento_c(): # crespo redondo com brotos
    g = np.random.default_rng(24); T = base_(g, 44, 60, 14)
    for i in range(70): a = i*2.39996; q = 88-74*math.sqrt(i/70); d = _dir(math.degrees(a) % 360-180, q); T.append(([d*R, d*R*1.12, d*R*1.24+V(g.normal(0, .012, 3))], .040, .030, i % 3, .4))
    return T
def colado_c(): g = np.random.default_rng(25); T = base_(g, 44, 60, 18); T += [(fluxo(a, 60, a*.5, 30, 1.08, .10, 1.3, 0, 6), .030, .012, i % 3, .3) for i, a in enumerate(np.linspace(-70, 70, 12))]; return T
def salina_c(): # coque branco alto e risca no meio
    g = np.random.default_rng(26); T = base_(g, 52, 78, 8)
    for l in (-1, 1): T += [(fluxo(l*(3+j*2), 78-j*4, l*(72+j*9), 6-j*3, 1.05+.01*j, .10, 1.08, 0, 8), .034, .014, j % 3, .1) for j in range(7)]
    c = V((0, R*.18, R*1.24)); T += [([c+V((math.cos(a)*R*.36, math.sin(a)*R*.36, -R*.22)), c+V((math.cos(a+1)*R*.42, math.sin(a+1)*R*.42, 0)), c+V((math.cos(a+2)*R*.26, math.sin(a+2)*R*.26, R*.26))], .040, .026, i % 3, .1) for i, a in enumerate(np.linspace(0, 6.28, 11, endpoint=False))]; return T
def dora(): return aluno('dora', '#e8b48c', '#8a3a78', '#d070a8', '#a04a7a', '#e0609a', dora_c, '#7a3a6a', '#4a1a40', rubor=.40, sono=.15, cilio=1)
def juno(): return aluno('juno', '#f4d8c4', '#a8d0ea', '#e8f8ff', '#4a8ac8', '#5ab0ea', juno_c, '#3a6ab0', '#4a6a90', .72, rubor=.25, sono=.42, cilio=1)
def icaro(): return aluno('icaro', '#8a5838', '#3a2a6a', '#7a5ac8', '#6a4ab8', '#8a5ae0', icaro_c, '#5a3aa0', '#241a48', rubor=.15, sono=.62)
def bento(): return aluno('bento', '#6e4228', '#2f3a22', '#5a7a34', '#5a8a3a', '#5fb84a', bento_c, '#5a7a34', '#1f1a12', rubor=.20, sono=.10)
def colado(): return aluno('colado', '#f0c8a0', '#c8642e', '#f0a050', '#6a5a3a', '#f0ece0', colado_c, '#8a8a90', '#8a4420', rubor=.5, sono=.0)
def paleto(d, X, B, Y, c):
    es, ln = E.mul(c, .74), E.mul(c, .40)
    for F in (X, B): [E.vinco(d, F, Y, l, v, .05, es, 24) for l in (-1, 1) for v in (.30, .60)]
    d.polygon([(X(-.30), Y(1)), (X(.30), Y(1)), (X(0), Y(.50))], fill='#3a4a56'); [d.polygon([(X(l*.08), Y(1)), (X(l*.52), Y(1)), (X(l*.44), Y(.74)), (X(0), Y(.42))], fill='#ffffff', outline=ln) for l in (-1, 1)]; d.line((X(0), Y(.42), X(0), Y(0)), fill=ln, width=10); [d.ellipse((X(.10)-15, Y(v)-15, X(.10)+15, Y(v)+15), fill=MOST, outline=ln, width=5) for v in (.32, .16)]; logo(d, X(.52), Y(.62), 90)
def salina():
    h = troca_rosto(E.Morador('salina', pele='#ecc8b0', sombra='#c8bccc', cabelo='#e4e6ee', risco='#ffffff', iris='#5a7a8a', cab=dict(semente=3, alto=(0, 0), ondas=(8, .03), franja=.42, bico=0), penteado=salina_c, rosto_=dict(), extra=None, cinto='#3a4a56', bota='#3a3a4a', biqueira='#2a2a38', cano=.10, kit=[], roupa=dict(tronco='#dfe4ea', manga='#dfe4ea', calca='#46505e', punho='#3a4a56', punho_liso=1, detalhe='#ffffff'), arte=dict(tronco=paleto, manga=lambda d, X, B, Y, c: [E.vinco(d, F, Y, l, v, .03, E.mul(c, .78)) for F in (X, B) for l, v in ((-1, .4), (1, .3))], calca=calca_escola())), sobrancelha='#8a909e', iris_='#5a7a8a', rubor=.08, sono=.45, cilio=1); return h
# ---------- fera ----------
from monstros import *
from pecas_cel import tinta2
def m_lama():
    m = bpy.data.materials.get('lama')
    if m: return m
    m = tinta2('lama', '#a06c46', '#a87c8c'); t = m.node_tree; o = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL')
    for e in [n for n in t.nodes if n.type == 'EMISSION']: # as manchas da malha entram na cor
        x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.clamp_result = False; x.inputs[0].default_value = 1; v = t.nodes.new('ShaderNodeAttribute'); v.attribute_name = 'cor'; t.links.new(v.outputs[0], x.inputs[7]); l = e.inputs[0].links
        if l: t.links.new(l[0].from_socket, x.inputs[6])
        else: x.inputs[6].default_value = e.inputs[0].default_value
        t.links.new(x.outputs[2], e.inputs[0])
    return m
class Fera(Monstro):
    """corcunda de lama com braços compridos que viram marreta; olhos fundos acesos, boca que rasga, pedras do piso no lombo. 3 m na malha; use esc=2"""
    traco = .016; cor_luz = '#ffd05a'; pot = 0.; foco = (0, -.8, 2.)
    def monta(s):
        L = m_lama(); s.osso('tr', (0, 0, .9)); s.osso('cab', (0, -.35, 2.05), 'tr'); s.osso('queixo', (0, -.45, 1.82), 'cab')
        for l, k in ((1, 'D'), (-1, 'E')): s.osso('om'+k, (l*.85, -.05, 2.05), 'tr'); s.osso('an'+k, (l*1.35, -.20, 1.30), 'om'+k); s.osso('ma'+k, (l*1.45, -.45, .55), 'an'+k)
        B = [C_('r', (0, .1, -.1), (0, .1, .5), 1.25, .85, (1, .8, .55)), C_('tr', (0, .05, .7), (0, .10, 1.7), .78, 1.02, (1, .78, 1)), C_('tr', (-.7, .1, 2.0), (.7, .1, 2.0), .56, .56), E_('tr', (0, .35, 2.25), (.75, .6, .55)), C_('cab', (0, -.35, 2.05), (0, -.62, 2.12), .46, .44, (1.1, 1, .92)), C_('queixo', (-.22, -.72, 1.74), (.22, -.72, 1.74), .20, .20, (1, 1.2, .8))]
        for l, k in ((1, 'D'), (-1, 'E')):
            B += [C_('om'+k, (l*.85, 0, 2.05), (l*1.35, -.2, 1.30), .44, .30), C_('an'+k, (l*1.35, -.2, 1.30), (l*1.45, -.45, .62), .30, .42), E_('ma'+k, (l*1.46, -.50, .42), (.50, .50, .44))]; B += [C_('ma'+k, (l*1.46+q*.24, -.78, .40), (l*1.46+q*.30, -1.02, .16), .15, .11) for q in (-1, 0, 1)]
        tira = [C_('cab', (-.26, -1.06, 1.90), (.26, -1.06, 1.90), .13, .13, (1, 1.6, .8))]+[E_('cab', (l*.20, -1.03, 2.22), (.12, .16, .10)) for l in (-1, 1)]
        desl = lambda P: ruido(P, 3.2, 3)*.055+np.maximum(0, np.sin(P[..., 0]*7+ruido(P, 2.4, 8)*2.5))**3*.05*ps(P[..., 2], .2, 1.2)
        def cor(v, n, dt): k = ruido(v, 2.3, 5); c = np.where((k > .35)[:, None], [1.28, 1.20, 1.08], np.where((k < -.45)[:, None], [.78, .74, .82], [1., 1., 1.])); c = np.where((n[:, 2] > .62)[:, None], c*[1.22, 1.18, 1.05], c); return np.where((dt < .045)[:, None], [.24, .14, .20], c)
        s.massa(L, B, k=.13, vox=.055, tira=tira, kt=.03, desl=desl, cor=cor, mist=.12); O = aceso('fera_olho', '#ffd45a', 1.); P = tinta2('fera_pupila', '#7a2a1a')
        for l in (-1, 1): s.bola(O, (l*.20, -.93, 2.22), .088, 'cab', m=12, traco=False); s.bola(P, (l*.19, -1.005, 2.215), .030, 'cab', m=8, traco=False)
        g = np.random.default_rng(9); R_ = tinta2('fera_laje', '#d8b890')
        for i in range(13): a, z = g.uniform(-1.1, 1.1), g.uniform(1.5, 2.6); s.pedra_cristal(R_, (a*.85, .42+.25*g.random(), z), (a*.7, 1., .6+g.uniform(-.2, .7)), g.uniform(.22, .48), g.uniform(.12, .22), 'tr', 4)
        for l, k in ((1, 'D'), (-1, 'E')): [s.pedra_cristal(R_, (l*1.46+q*.22, -.30, .74), (q*.4, .1, 1), .22, .11, 'ma'+k, 4) for q in (-1, 1)]
        for i in range(7): x = -.27+i*.09; s.dente((x, -1.02, 2.0 if i % 2 else 1.80), (0, -.15, -1 if i % 2 else 1), .13, .035, 'cab' if i % 2 else 'queixo', R_)
    def _fecha(s): super()._fecha(); s._pano()
    def _pano(s):
        """o retalho de uniforme preso no peito: a pista"""
        im = Image.new('RGBA', (900, 1000)); d = ImageDraw.Draw(im); g = np.random.default_rng(3); b = [(60+i*60, 960+(-1)**i*38+g.normal(0, 14)) for i in range(14)]; P = [(70, 50), (450, 20), (850, 70), (870, 500)]+b[::-1]+[(40, 480)]; d.polygon(P, fill='#24705f'); d.line(P+P[:1], fill='#12332e', width=20); d.line([(70, 50), (450, 20), (850, 70)], fill=MOST, width=34); logo(d, 450, 430, 250); q = No('pano_fera'); t = q.n('ShaderNodeTexImage', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=pil_img('pano_fera', im), extension='EXTEND'); m = q.fim(q.n('ShaderNodeMixShader', {0: t.outputs[1], 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: q.mistura(1., t.outputs[0], (.92, .86, .94, 1), 'MULTIPLY')}).outputs[0]}).outputs[0]); N = 10
        v = np.array([((i/N-.5)*.92, -1.0+.42*((i/N-.5)*2)**2-.05*math.sin(j*1.1+i*.8)+.02*j, 1.62-j/N*1.0) for j in range(N+1) for i in range(N+1)], float); s.pano = malha('pano', v, [(j*(N+1)+i, j*(N+1)+i+1, (j+1)*(N+1)+i+1, (j+1)*(N+1)+i) for j in range(N) for i in range(N)], m, [(i/N, 1-j/N) for j in range(N+1) for i in range(N+1)], pai=s.raiz); W = np.zeros((len(v), len(s.ordem)), np.float32); W[:, s.ordem.index('tr')] = 1; s.obj.append((s.pano, v, W))
if __name__ == '__main__':  # python elenco2.py gente|fera saida.png
    from desenho import *; from mata import camera, mira
    q, aq = sys.argv[1:3]; limpar(); cam = camera(900); luz_gente()
    if q == 'gente':
        for i, f in enumerate((dora, juno, icaro, bento, colado, salina)):
            F = Folha(f(), lugar=((i % 3-1)*.95, 1.4*(i//3), 0), giro=(12, 0, -12)[i % 3]); x, y = (i % 3-1)*.95, 1.4*(i//3); F.pes('E', ((x-.12, y), -8)); F.pes('D', ((x+.12, y), 8)); F.col('brE', (0, (16, 12, 8, 34))); F.col('brD', (0, (40, 20, 20, 96))); F.rosto((-99, dict(boca=('fala', 'torta', 'traco', 'sorriso', 'dentes', 'traco')[i]))); F.assa(1); F.pose(0);
        mira(cam, V((0, -6, 3.6)), V((0, .5, .75)), 40)
    else: f = Fera(); f.pose(esc=2., osso=dict(omD=(.0, -.5, .0), queixo=(-.35, 0, 0), omE=(-1.2, .3, 0))); mira(cam, V((1.5, -19, 1.8)), V((0, 0, 3.3)), 34)
    sc = bpy.context.scene; sc.cycles.samples = 6; sc.render.film_transparent = False; sc.world.node_tree.nodes['Background'].inputs[0].default_value = srgb('#c8b0a8'); sc.world.node_tree.nodes['Background'].inputs[1].default_value = 1; sc.render.filepath = aq; bpy.ops.render.render(write_still=True); print('OK')
