"""PEÇAS DE SEM PODER: otto() (cheiro), plateia, Graos (areia, cola e fumaça em gomos 3D de tinta chapada, que passam por trás e pela frente das pessoas) e o GiganteAreia."""
import sys, os; _d = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(_d, *p)) for p in (('..', 'lixo_lendario'), ('..', 'lixo_cel'), ('..', 'mistura'), ('.',))]
from cenas_b import *; import cenas as CN, cenas_a as CA_, falas_sp as FS, patio_rico as PR; CN.FL = CA_.FL = FL = FS; CA_.N_.update(dict(FS.CORTES)); from monstros import *
def tigela(): # corte de tigela, reto na testa
    g = np.random.default_rng(31); T = base_(g, 40, 58, 6)
    for i in range(24): a = -140+280*i/23; T.append((fluxo(a, 80, a*.06, -58, 1.06, .16, 1.12, 0, 8), .040, .030, i % 3, .1))
    return T
base_, fluxo = TU.base_, TU.fluxo
def otto(): return TU.aluno('otto', '#f2cdb0', '#c9842e', '#f0b85a', '#4a6a2a', '#a4d03a', tigela, '#7aa02e', '#8a5a1c', rubor=.55, sono=.10)
FIG = [('#f0c8a0', '#3a2a22', '#7a5a44', '#3f9fe0', 'rav'), ('#8a5838', '#1e1a22', '#4a4258', '#e2bc62', 'cha'), ('#e8b48c', '#a8502c', '#e08a4a', '#5fb85a', 'chn'), ('#d79a6c', '#23283a', '#4a587a', '#f0602a', 'tig'), ('#f4d8c4', '#e6c878', '#fff0b8', '#8a5ac8', 'chn'), ('#6e4228', '#2a1a1c', '#6a3a34', '#5ab0ea', 'ben'), ('#ecc09a', '#5a3a6a', '#9a70b8', '#e0609a', 'cha'), ('#b87a50', '#2a2420', '#5a4a40', '#a4d03a', 'rav')]
PENT = dict(rav=lambda: TU.redemoinho(41), cha=lambda: TU.rabo_chama(42), chn=lambda: E2.chanel(np.random.default_rng(43)), tig=tigela, ben=E2.bento_c)
def figurante(i): p, c, r, g, k = FIG[i % len(FIG)]; return TU.aluno('fig%d' % i, p, c, r, '#4a3a2a', g, PENT[k], ('#5a6a8a', '#8a4a4a', '#4a7a6a')[i % 3], TU.E.mul(c, .8) if isinstance(TU.E.mul(c, .8), str) else c, rubor=.25, sono=.05)
def leve(h):
    """figurante de rascunho: as 50 mechas viram uma peça parada, cadarço e ilhós somem. De 125 peças para 40"""
    if os.environ.get('LEVE') != '1': return h
    def ts(o): return [o]+[x for c in o.children for x in ts(c)]
    O = [o for o in ts(h.raiz) if o.type == 'MESH']; M = [o for o in O if 'mecha' in o.name]; h.tufos = []
    for o in O:
        if any(k in o.name for k in ('gm', 'cad', 'ling', 'reb', 'orl')): o.hide_render = o.hide_viewport = True
        [o.modifiers.remove(m) for m in list(o.modifiers) if m.type == 'SOLIDIFY']
    if M:
        with bpy.context.temp_override(active_object=M[0], object=M[0], selected_objects=M, selected_editable_objects=M): bpy.ops.object.join()
    return h
RODA = 5.7
BR = [(14, 12, 10, 30), (40, 16, 40, 118), (96, 14, 40, 130), (30, 22, 30, 100)]   # como cada um espera: braço solto, cruzado, mão na boca, punhos
def lugar_roda(a, r=RODA): a = a*G; return r*math.cos(a), r*math.sin(a), a/G-90.   # giro que olha para o meio
class Plateia:
    """a roda de alunos. susto = quadros em que todos recuam e abrem a boca; festa = a partir de quando comemoram"""
    def __init__(s, n, angs, susto=(), festa=None, olha=None):
        s.F = []
        for i, a in enumerate(angs if os.environ.get('PLAT', '1') == '1' else []):   # PLAT=0: ensaio rápido sem a plateia
            g = np.random.default_rng(100+i); x, y, gi = lugar_roda(a, RODA+g.uniform(-.15, .35)); F = em_pe(leve(figurante(i)), x, y, gi, .12); vive(F, n, 200+i, c=(-6, 0, 0)); d = float(g.integers(0, 5)); K = [(0, *BR[i % len(BR)])]; R_ = [(-99, D(boca=('riso', 'o', 'fala', 'sorriso')[i % 4], olho=1.05, sobr=.2, sobry=.3))]
            for q in susto: b = K[0][1:5]; K += [(q-1+d, *b), (q+6+d, 60, 40, 0, 100, 's'), (q+24+d, 54, 36, 0, 104), (q+38+d, *b, 's')]; R_ += [(q+2+d, D(boca='o', olho=1.3, sobr=-.5, sobry=1.)), (q+34+d, R_[0][1])]
            if festa is not None:
                K = [k for k in K if k[0] < festa]; h = 14+int(g.integers(0, 4)); K += [(festa+d, *K[-1][1:5])]+[(festa+8+d+j*h, 158 if j % 2 == 0 else 128, 22, 0, 24 if j % 2 == 0 else 60, 's') for j in range(9)]; R_ += [(festa+3+d, D(boca='grito' if i % 2 else 'riso', olho=1., sobr=.3, sobry=.6))]
                for j in range(9): t = festa+8+d+j*h; F.col('lugar', (t-1, (x, y, 0)), (t+h*.45, (x, y, .13 if j % 2 == 0 else 0), 'd'), (t+h*.9, (x, y, 0), 'a')) if i % 2 == 0 and j % 2 == 0 else None
            if i % 2 == 0 and festa is not None: F.col('ar', (0, 0.), (festa+6, 0.), (festa+9, 1.)); F.col('voE', (0, (-.10, .02, .0, 10))); F.col('voD', (0, (.10, .02, .0, 10)))
            rel(F, *K); F.rosto(*R_); F.assa(n); s.F.append(F)
    def poe(s, f): # no rascunho, metade da plateia muda de desenho em cada quadro
        [F.pose(f) for i, F in enumerate(s.F) if not getattr(s, 'ja', 0) or os.environ.get('METADE') != '1' or (i+int(f)) % 2 == 0]; s.ja = 1
# ---------- gomos ----------
_ico = None
def ico():
    global _ico
    if _ico is None: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); o = bpy.context.object; v = np.array([p.co[:] for p in o.data.vertices]); f = [tuple(p.vertices) for p in o.data.polygons]; bpy.data.objects.remove(o); _ico = v, f
    return _ico
class Graos:
    """até N gomos por quadro. em(P, r): P (n, 3) no mundo, r (n,) ou (n, 3)"""
    def __init__(s, nome, cor, sombra, N=760, traco=.007):
        v, f = ico(); s.N, s.k = N, len(v); s.v = v; F = [tuple(i+j*s.k for i in q) for j in range(N) for q in f]; s.o = malha(nome, np.zeros((N*s.k, 3))-50., F, tinta2(nome, cor, sombra), liso=True); traco and tracar(s.o, TR(), traco); s.o['efeito'] = 1
    def em(s, *PR_):
        PR_ = [(p, r) if p is None or not len(p) else (np.atleast_2d(p)[q_], np.asarray(r, float)[q_]) for p, r in PR_ for q_ in [None if p is None else (np.asarray(r, float).max(-1) if np.ndim(r) == 2 else np.asarray(r, float)) > .014]]   # gomo menor que o traço vira pinta preta
        L = [(np.atleast_2d(p), (np.repeat(np.asarray(r, float)[:, None], 3, 1) if np.ndim(r) == 1 else np.asarray(r, float))) for p, r in PR_ if p is not None and len(p)]; V_ = np.full((s.N, s.k, 3), -50.); s.o.hide_render = not L; s.o.hide_viewport = not L
        if L: P, r = np.concatenate([p for p, _ in L])[:s.N], np.concatenate([r for _, r in L])[:s.N]; V_[:len(P)] = P[:, None]+s.v[None]*r[:, None]
        s.o.data.vertices.foreach_set('co', V_.astype(np.float32).ravel()); s.o.data.update()
def sm(x): x = np.clip(x, 0, 1); return x*x*(3-2*x)
def jato(f, f0, f1, A_, B_, n=70, vida=11., esp=.16, r=.10, arco=0., sem=0, abre=1.):
    """areia que sai de A_ e vai até B_: fino na mão, grosso na ponta"""
    n, r = int(n*2.2), r*.66; g = np.random.default_rng(900+sem); b = g.uniform(f0, f1, n); u = (f-b)/vida; q = g.normal(0, 1, (n, 3)); t = g.uniform(.5, 1.4, n); k = (u > 0) & (u < 1); A_, B_ = np.array(A_), np.array(B_); u_ = u[:, None]; P = A_+(B_-A_)*u_+q*esp*(.25+abre*u_); P[:, 2] += arco*4*u*(1-u); P[:, 2] = np.maximum(P[:, 2], .03); return P[k], (r*t*(.45+.9*np.sin(np.pi*np.clip(u, 0, 1))**.7))[k]
def estouro(f, f0, c, n=60, v=.10, sobe=.13, dur=26, r=.10, sem=0, chao=1.):
    n, r = int(n*2), r*.66; g = np.random.default_rng(700+sem); t = f-f0
    if t < 0 or t > dur: return None, None
    a = g.uniform(0, 6.283, n); e = g.uniform(.25, 1., n); P = np.array(c)+np.stack([np.cos(a)*v*e*t*(1-.012*t), np.sin(a)*v*e*t*(1-.012*t), sobe*g.uniform(.3, 1., n)*t-.0075*t*t], 1); P[:, 2] = np.maximum(P[:, 2], .02); return P, r*g.uniform(.5, 1.4, n)*max(0., min(1, t/2+.3))*min(1, (dur-t)/9)
def monte(c, R_, h, k=1., n=60, sem=0, r=.13):
    """areia amontoada: k 0 a 1 = quanto já subiu"""
    if k <= .01: return None, None
    n, r = int(n*2.2), r*.62; g = np.random.default_rng(500+sem); a = g.uniform(0, 6.283, n); q = np.sqrt(g.uniform(0, 1, n)); z = h*(1-q)**1.1*k*g.uniform(.7, 1., n); return np.array(c)+np.stack([np.cos(a)*q*R_*k**.4, np.sin(a)*q*R_*k**.4, z], 1), r*g.uniform(.7, 1.35, n)*min(1, k*1.6)
class Aneis:
    """a voz: anéis inteiros que saem da boca e crescem"""
    def __init__(s, cor, sombra, n=4):
        s.L = []; m = tinta2('sp_som', cor, sombra); N, K = 48, 8
        for j in range(n): v = [((1+.045*math.cos(b))*math.cos(a), .045*math.sin(b), (1+.045*math.cos(b))*math.sin(a)) for a in np.linspace(0, 2*math.pi, N, endpoint=False) for b in np.linspace(0, 2*math.pi, K, endpoint=False)]; o = malha('anel%d' % j, v, [(i*K+k, i*K+(k+1) % K, ((i+1) % N)*K+(k+1) % K, ((i+1) % N)*K+k) for i in range(N) for k in range(K)], m); tracar(o, TR(), .006); s.L.append(o)
    def em(s, P): # [(centro, giro, raio) ou None]
        for o, p in zip(s.L, P): o.hide_render = o.hide_viewport = p is None; p and (setattr(o, 'location', p[0]), setattr(o, 'rotation_euler', (0, 0, p[1])), setattr(o, 'scale', (p[2], 1.4, p[2])))
class GiganteAreia(Monstro):
    """o Gael em areia: ombro largo, marreta de areia nas mãos, o cabelo repartido dele em ondas, dois olhos acesos. 3 m na malha"""
    traco = .016; cor_luz = '#ffd05a'; pot = 0.; foco = (0, -.8, 2.)
    def monta(s):
        L = tinta2('gig_areia', '#efc77e', '#b98a94'); s.osso('tr', (0, 0, .9)); s.osso('cab', (0, -.20, 2.25), 'tr'); s.osso('queixo', (0, -.40, 2.18), 'cab')
        for l, k in ((1, 'D'), (-1, 'E')): s.osso('om'+k, (l*.85, -.05, 2.05), 'tr'); s.osso('an'+k, (l*1.35, -.20, 1.30), 'om'+k); s.osso('ma'+k, (l*1.45, -.45, .55), 'an'+k)
        B = [C_('r', (0, .1, -.1), (0, .1, .45), 1.05, .50, (1, .8, .55)), C_('tr', (0, .05, .75), (0, .05, 1.65), .34, .74, (1, .70, 1)), C_('tr', (-.80, .05, 2.0), (.80, .05, 2.0), .44, .44), E_('cab', (0, -.36, 2.78), (.50, .48, .54)), C_('queixo', (-.15, -.62, 2.42), (.15, -.62, 2.42), .19, .19, (1, 1.1, .8))]
        for l, k in ((1, 'D'), (-1, 'E')):
            B += [C_('om'+k, (l*.85, 0, 2.05), (l*1.35, -.2, 1.30), .44, .30), C_('an'+k, (l*1.35, -.2, 1.30), (l*1.45, -.45, .62), .30, .42), E_('ma'+k, (l*1.46, -.50, .42), (.54, .54, .48))]; B += [C_('ma'+k, (l*1.46+q*.25, -.80, .44), (l*1.46+q*.26, -.98, .28), .17, .15) for q in (-1, 0, 1)]
            for j in range(5): B.append(C_('cab', (l*.10, -.62+.17*j, 3.36-.03*j), (l*(.66+.03*j), -.78+.26*j, 2.98-.09*j), .20, .10))   # as ondas do cabelo dele
        tira = [C_('cab', (-.17, -.98, 2.50), (.17, -.98, 2.50), .10, .10, (1, 1.6, .8))]+[E_('cab', (l*.21, -.86, 2.84), (.13, .16, .10)) for l in (-1, 1)]; desl = lambda P: ruido(P, 2.6, 3)*.035+np.sin(P[..., 2]*17+ruido(P, 1.7, 8)*3.)*.012
        def cor(v, n, dt): c = np.where((np.sin(v[:, 2]*17+ruido(v, 1.7, 8)*3.) > .72)[:, None], [.86, .80, .82], [1., 1., 1.]); c = np.where((n[:, 2] > .62)[:, None], [1.12, 1.12, 1.10], c); return np.where((dt < .018)[:, None], [.34, .20, .26], c)
        s.massa(L, B, k=.055, vox=.05, tira=tira, kt=.02, desl=desl, cor=cor, mist=.12); O = aceso('gig_olho', '#fff2a8', 1.); P = tinta2('gig_pup', '#8a4a1a')
        for l in (-1, 1): s.bola(O, (l*.21, -.79, 2.84), .10, 'cab', m=12, traco=False); s.bola(P, (l*.19, -.878, 2.835), .036, 'cab', m=8, traco=False); s.tubo(tinta2('gig_sobr', '#a8743a'), [(l*.08, -.92, 2.90), (l*.22, -.93, 2.98), (l*.38, -.82, 3.05)], [.035, .055, .03], 'cab', 8, n=8, traco=False)
        lama = E2.m_lama().node_tree and L   # manchas da malha entram na cor, como na fera
        t = L.node_tree
        for e in [n for n in t.nodes if n.type == 'EMISSION']:
            x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.clamp_result = False; x.inputs[0].default_value = 1; v = t.nodes.new('ShaderNodeAttribute'); v.attribute_name = 'cor'; t.links.new(v.outputs[0], x.inputs[7]); l = e.inputs[0].links
            if l: t.links.new(l[0].from_socket, x.inputs[6])
            else: x.inputs[6].default_value = e.inputs[0].default_value
            t.links.new(x.outputs[2], e.inputs[0])
class Gigante(Bicho):
    def __init__(s, pos, giro=0., esc=1.45): s.f = GiganteAreia(); s.pos = Coluna([(0, pos, 'c')]); s.giro = Coluna([(0, giro, 'c')]); s.esc = esc; s.C = {k: Coluna([(0, v, 'c')]) for k, v in s.N0.items()}
if __name__ == '__main__':   # python pecas_sp.py saida.png
    limpar(); cam = MT_.camera(1100) if 'MT_' in globals() else __import__('mata').camera(1100); from mata import mira; CN.luz_gente('#ecdcd8') if hasattr(CN, 'luz_gente') else None
    F = em_pe(otto(), -1.1, 0, 10); F.rosto((-99, D(boca='sorriso', olho=1.1))); F.assa(1); F.pose(0); P = [em_pe(figurante(i), -2.4+i*.8, 2.2, 0) for i in range(8)]; [(q.assa(1), q.pose(0)) for q in P]
    B = Gigante((3.2, 4.5, 0), -18.); B.col('omD', (0, (-1.2, .5, 0))); B.col('queixo', (0, (.35, 0, 0))); B.poe(0); g = Graos('sp_areia', '#f0cc84', '#b98a94'); g.em(monte((.7, -.2, 0), .5, .5, 1.)); c = Graos('sp_fumo', '#a8d84a', '#6a9a5a', 60, .012); c.em(estouro(9, 0, (-.2, -.4, .9), 14, .05, .08, r=.2))
    mira(cam, V((.4, -9., 2.4)), V((.6, 1., 1.7)), 26); sc = bpy.context.scene; sc.cycles.samples = 6; sc.world.node_tree.nodes['Background'].inputs[0].default_value = srgb('#b8b4d0'); sc.world.node_tree.nodes['Background'].inputs[1].default_value = 1; sc.render.film_transparent = False; sc.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True); print('OK')
