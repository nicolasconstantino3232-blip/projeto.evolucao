"""EPISÓDIO 1, "Sessenta segundos": as cenas novas, no mesmo molde da prova (p_<nome>(t) monta o quadro). Vem depois de prova.py. DUR_ = segundos de cada cena; BC = boca pela voz gravada."""
import boca_dragao as bd
_BJ = __import__('json').load(open(AQ0+'/voz/bocas.json')); BL = dict(_='', f='fala', o='o', e='riso', d='dentes', g='grito')
def bcv(k, t, ini, calado='traco', grito='fala', serio=False):
    """boca da fala k que começa em ini; grito só quando a fala é gritada; serio troca a boca larga do som de E e I, que parece sorriso, pela de dentes"""
    s = _BJ[k]; i = int((t-ini)*30); return (lambda b: (grito if b == 'grito' else 'dentes' if serio and b == 'riso' else b) or calado)(BL[s[i]]) if 0 <= i < len(s) else calado
def novo(k, f): # objeto de cena criado uma vez; nome começa com 'gota' ou 'po_' etc. para sumir sozinho entre as cenas
    return uma(k, f)
def ESC(): return uma('escova', lambda: PROP.setdefault('ESC', pc.escova()))
def BO(): return uma('boca', lambda: (lambda b: (b.escovado('cima', 6), b)[1])(bd.Boca(4.6)))
def _sob(): # terra escura embaixo das lajes: sem ela o céu aparece pela fresta
    m = bpy.data.materials.new('sob_chao'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.006, .005, .004, 1); b.inputs['Roughness'].default_value = 1.; b.inputs['Specular IOR Level'].default_value = 0.; return ce.malha('sob_chao', [(-7.5, -10, -.297), (7.5, -10, -.297), (7.5, 24.2, -.297), (-7.5, 24.2, -.297)], [(0, 1, 2, 3)], m)
def salao(k=0.): uma('sob', _sob); breu(k, (lambda y: 1.) if k < .5 else (lambda y: 0.))
def dirige(o, p, x, z): # objeto em p com eixo X e Z dados
    x, z = V(x).normalized(), V(z); z = (z-x*z.dot(x)).normalized(); y = z.cross(x); M_ = Matrix((x, y, z)).transposed(); pc.some(o, False); o.location = p; o.rotation_euler = M_.to_euler()
# ---------- 1: dentro da boca ----------
FIO = 26   # pressa da escovada, rad/s
def _boca():
    a = Ator(NI, (-.04, 4.80, 0), .10, quadril=(0, .02, .90), inclina=.20, torce=.10, maoE=(-.33, -.36, 1.02), maoD=(.30, -.42, 1.36), dedosD=.95, dedosE=.55, cotE=(-1, .3, -.5), cotD=(1, .4, -.6), peE=(-.12, .04, 0), peD=(.13, -.04, 0), bicoE=.25, bicoD=.30, queixo=-.12, olhar=.42, cabeca=-.06); a.folego = 1.1
    a.em(.30, olhar=.40).em(.52, olhar=.02, queixo=-.04, cabeca=.07).em(1.40, olhar=.06).em(1.66, olhar=.40, cabeca=-.06, queixo=-.12).em(2.30, olhar=.38).em(2.62, olhar=.0, queixo=-.02, cabeca=.02)
    a.em(2.86, inclina=.20, torce=.10, maoE=(-.33, -.36, 1.02), dedosE=.55).em(3.36, inclina=.34, torce=-.06, quadril=(-.02, -.05, .89), queixo=-.16, olhar=-.02, maoE=(-.24, -.46, 1.24), cotE=(-1, .3, -.9), dedosE=(.95, .05, 1., 1., .8), punhoE=(-.2, 0), cabeca=.0).em(4.50, inclina=.33, maoE=(-.23, -.46, 1.25), queixo=-.15).em(4.80, inclina=.30, queixo=-.06, cabeca=.10, maoE=(-.25, -.44, 1.20)).em(5.36, inclina=.29, queixo=-.03, cabeca=.11, dedosE=(.95, .15, 1., 1., .8))
    a.em(5.62, olhar=.0).em(5.86, inclina=.20, torce=.10, quadril=(0, .02, .90), maoE=(-.33, -.36, 1.02), dedosE=.55, olhar=.42, queixo=-.12, cabeca=-.06); a.pisca(.50, 2.60, 5.16)
    a.cara(-1, boca='traco', sobr=.25, sobry=-.1, olho=.92, px=.25).cara(.46, boca='traco', sobr=.0, sobry=.15, olho=1.).cara(1.60, boca='traco', sobr=.2, sobry=-.05, olho=.92, px=.2).cara(2.58, boca='traco', sobr=-.1, sobry=.25, olho=1.05).cara(3.40, boca='traco', sobr=-.2, sobry=.55, olho=1.16).cara(4.76, boca='traco', sobr=.1, sobry=-.25, olho=.70).cara(5.78, boca='traco', sobr=.3, sobry=-.1, olho=.95, px=.25); return a.roda(6.4)
def _espuma_dente(n=420):
    g = np.random.default_rng(3); b, p, r_, _ = BO().dente['cima', 6]; u = g.uniform(.18, .92, n); an = g.uniform(-2.9, .1, n); q = np.array(b)[None]*(1-u[:, None])+np.array(p)[None]*u[:, None]; R_ = r_*np.clip(1-u**1.55, 0, 1)**.80*.96; ra = .004+.015*g.random(n)**2.4; return dict(p=q+np.stack([np.cos(an)*R_, np.sin(an)*R_*.86, 0*u], 1), r=ra, n=np.sort(g.uniform(-2.5, 6., n)), cai=g.uniform(0, .035, n), fa=g.uniform(0, 6, n))
def esfrega(t): # 0..1 quanto a mão está escovando, e a fase
    k = 1-A.e(t, 2.62, 2.86)+A.e(t, 5.74, 5.98); return k, t*FIO*(1 if t < 4 else 1.18)
def p_boca(t):
    salao(0.); B = BO(); B.mostra(True); B.limpa(A.e(t, 0, 6)*.75+.1); a = uma('a1', _boca); k, f = esfrega(t); b, p, r_, _ = B.dente['cima', 6]; d = (p-b).normalized(); so_ = math.sin(f)*k; lado = V((.10, -1., .06)).normalized(); c = b.lerp(p, .60+.13*so_)+lado*(r_*.62+.058); eixo = V((-.34, -.06, .92)).normalized(); W = c-eixo*.27   # onde a mão segura o cabo
    def g_(t_, at, q, pos, gi): G = gesto.Rz(-gi); q['maoD'] = tuple(G@(W-pos)+V((0, .0, -.0))); q['dedosD'] = (.95,)*5; q['torce'] = q.get('torce', 0)+.035*so_; q['cabeca'] = q.get('cabeca', 0)+.018*math.sin(f+.8)*k; q['tomba'] = q.get('tomba', 0)+.012*so_; return {}
    a.guia = g_; a.pose(t, dict(boca=bcv('e_nove', t, .45, 'traco'))); m = NI.maos[1][0].matrix_world@V((0, 0, .062)); dirige(ESC(), m+eixo*.27, -lado, eixo); bota(VA, (-.50, 4.36, .60), (-.42, 4.34, 2.0))
    z = uma('ed', _espuma_dente); vi = np.clip((t-z['n'])/.15, 0, 1); P = z['p'].copy(); P[:, 2] -= z['cai']*np.clip(t-z['n'], 0, 4)*.5; P[:, 0] += .003*np.sin(f+z['fa'])*k; uma('ed_o', lambda: Espuma('gota_dente', len(vi))).poe(P, z['r']*vi)
    n = 260; gj = uma('ed_j', lambda: (lambda g: dict(n=np.sort(np.concatenate([g.uniform(-.4, 2.8, 170), g.uniform(5.8, 6.3, 90)])), v=np.stack([g.normal(-.3, .7, n), g.uniform(-1.1, .3, n), g.uniform(-.2, 1.4, n)], 1), p=np.array(c)[None]+g.normal(0, .05, (n, 3)), vida=g.uniform(.3, .7, n), tam=g.uniform(.003, .008, n)))(np.random.default_rng(5))); P, Ve, T_, _ = faisca(t, gj); uma('ed_g', lambda: Espuma('gota_respingo', n)).poe(P, T_, Ve)
    lz('key', '#ffe6c8', 72, (-.45, 2.9, 1.65), .35); so('key', 'nina'); lz('dentro', '#ff8a68', 3.5, (.45, 3.2, 1.25), .25); lz('dente', '#fff0d8', 15, (-.05, 3.55, 1.35), .15); so('dente', 'dentes'); lz('tras', '#ffb060', 210, (1.6, 7.2, 3.0), .4); lz('frio', '#9cc4f4', 170, (-2.0, 7.5, 2.6), .5); seco('tras')
    bota(DRO, (1.05, 9.6, .10), (1.25, 9.55, .95)); lz('rec', '#ff2818', 5*(math.sin(t*2*PI*1.0) > 0), (1.0, 9.35, .28), .02)
    cam_(t, (0, (.05, 2.62, 1.16), (.0, 4.90, 1.265), 23.5, .035), (3.0, (.03, 2.72, 1.18), (-.01, 4.90, 1.27), 25, .015), (4.6, (.01, 2.82, 1.20), (-.02, 4.90, 1.29), 27, .0), (6.2, (.0, 2.84, 1.20), (-.01, 4.90, 1.29), 27, -.01), mao_=.8); return dict(foco=NI)
DUR_ = dict(boca=6.2)
# ---------- 2: o bicho inteiro ----------
# desabado de barriga, focinho para o portão, queixo no chão e a boca escorada pela vassoura; é a boca da cena 1 vista de fora
MORTO = dict(pos=(0, -.62, -1.72), giro=PI, acao='Idle Stand', quadro=40, esc=6.8, olhos=0., osso=dict(p0=(1.35, 0, 0), p1=(.4, 0, -.06), p2=(-.2, 0, -.06), p3=(-.6, 0, -.06), cab=(-2.95, 0, -.05), queixo=(1.05, 0, 0), braE=(.25, 1.15, 0), braD=(.25, -1.15, 0), c0=(.12, 0, 0), c1=(.12, 0, 0), r0=(.36, 0, .1), r3=(-.12, 0, .5), r6=(-.1, 0, .6), asaE=(-.15, 1.9, -.9), asaD=(-.15, -1.75, 1.0), **{'DEF-thigh.L_0112': (0, 1., 0), 'DEF-thigh.L.001_0113': (0, .7, 0), 'DEF-thigh.R_0132': (0, -1., 0), 'DEF-thigh.R.001_0133': (0, -.7, 0)}))
def _bicho():
    a = Ator(NI, (1.02, 5.30, 0), PI+.05, quadril=(.04, .02, .87), inclina=.02, torce=-.12, maoE=(-.34, .02, .80), maoD=(.33, -.16, 1.20), dedosD=.95, dedosE=.4, cotD=(1, .5, -.4), peE=(-.13, .05, 0), peD=(.14, -.06, 0), olhar=.55, queixo=.02); a.folego = 1.1
    a.em(.10, olhar=.55).em(.42, olhar=.06, torce=.02, queixo=-.04, cabeca=.05).em(1.35, olhar=.0, cabeca=-.03, maoE=(-.34, -.02, .82)).em(1.62, maoE=(-.22, -.34, 1.10), abreE=.6, dedosE=.25, palmaE=1.2, inclina=-.03).em(2.45, maoE=(-.24, -.32, 1.06), cabeca=.08).em(2.85, maoE=(-.31, -.04, .84), dedosE=.4, abreE=0., palmaE=0., cabeca=.02, inclina=.0, queixo=.0); a.pisca(.24, 1.5, 3.2)
    a.cara(-1, boca='traco', sobr=.1, olho=.95).cara(.30, boca='traco', sobr=.05, sobry=.05, olho=.85).cara(3.1, boca='sorriso', sobr=.05, sobry=.12, olho=.82); return a.roda(5.2)
def p_bicho(t):
    salao(0.); a = uma('a2', _bicho); DG.pose(**MORTO); DG.mostra(True); DG.val['viva'].default_value = .0; a.pose(t, dict(boca=bcv('e_ganho', t, .40, 'traco')) if t < 3.1 else None); bota(VA, (-.50, 4.36, .52), (-.42, 4.34, 2.0)); m = NI.maos[1][0].matrix_world; E_ = ESC(); dirige(E_, m@V((0, 0, .062)), (.1, .3, .95), (0, -1, 0)) if False else pc.some(E_)
    lz('key', '#ffe0bc', 150, (1.6, 8.4, 2.6), .5); so('key', 'nina'); lz('tras', '#ffb060', 520, (-3.2, .5, 4.6), .8); lz('tras2', '#ffb060', 420, (3.4, -2.5, 4.4), .8); lz('frio', '#9cc4f4', 420, (0., -6.5, 5.8), 1.); lz('luva', '#ffcf9a', 420, (-2.4, 8.2, 2.6), .7); so('luva', 'dragao')
    cam_(t, (0, (.86, 7.25, 1.36), (.72, 5.0, 1.34), 25, .02), (.45, (.84, 7.45, 1.36), (.66, 5.0, 1.36), 24, .02), (2.6, (.42, 10.2, 1.25), (.10, 3.0, 1.95), 18.5, .0), (4.6, (.20, 10.1, 1.0), (.02, 2.0, 2.05), 16.5, .0)); return dict(foco=NI)
# ---------- 3: o balde ----------
def m_agua():
    """água com sabão: transparente, morna no fundo, espelha as tochas"""
    if 'gota_agua' in bpy.data.materials: return bpy.data.materials['gota_agua']
    s = No('gota_agua'); tc = s.n('ShaderNodeNewGeometry').outputs['Position']; n1 = s.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 14., 'Detail': 3.}).outputs[0]; N = s.n('ShaderNodeBump', {'Height': n1, 'Strength': .25, 'Distance': .02}).outputs[0]; fr = s.n('ShaderNodeFresnel', {'IOR': 1.36, 'Normal': N}).outputs[0]; esp = s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeTexNoise', {'Vector': tc, 'Scale': 5., 'Detail': 6., 'Roughness': .7}).outputs[0], 1: .42, 2: .66, 3: .22, 4: .92}).outputs[0]   # sabão: véu leitoso com ilhas de espuma
    leite = s.n('ShaderNodeMixShader', {0: .45, 1: s.n('ShaderNodeBsdfDiffuse', {0: srgb('#dcecf0'), 'Normal': N}).outputs[0], 2: s.n('ShaderNodeBsdfTranslucent', {0: srgb('#e8f4f4')}).outputs[0]}).outputs[0]; corpo = s.n('ShaderNodeMixShader', {0: esp, 1: s.n('ShaderNodeBsdfTransparent', {0: (.86, .92, .95, 1)}).outputs[0], 2: leite}).outputs[0]
    return s.fim(s.n('ShaderNodeMixShader', {0: s.conta('ADD', .04, fr), 1: corpo, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .06, 'Normal': N}).outputs[0]}).outputs[0])
def m_gota():
    """gota solta: quase invisível no meio, brilho só na borda; nunca leitosa, senão vira pedrinha"""
    if 'gota_clara' in bpy.data.materials: return bpy.data.materials['gota_clara']
    s = No('gota_clara'); fa = s.n('ShaderNodeLayerWeight', {'Blend': .30}).outputs['Facing']; k = s.n('ShaderNodeMapRange', {0: fa, 1: .25, 2: 1., 3: .03, 4: .62}).outputs[0]
    return s.fim(s.n('ShaderNodeMixShader', {0: k, 1: s.n('ShaderNodeMixShader', {0: .07, 1: s.n('ShaderNodeBsdfTransparent', {0: (1, 1, 1, 1)}).outputs[0], 2: s.n('ShaderNodeBsdfTranslucent', {0: srgb('#f4fafc')}).outputs[0]}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .10}).outputs[0]}).outputs[0])   # muitas gotas juntas clareiam, como água batida; tingir cada uma escurecia o jato
class Lencol:
    """lençol de água que abre no chão: frente irregular, borda gorda, onda que corre para fora"""
    def __init__(s, nome='gota_lencol', nr=70, na=150):
        s.nr, s.na = nr, na; F = [(i*na+j, i*na+(j+1) % na, (i+1)*na+(j+1) % na, (i+1)*na+j) for i in range(nr-1) for j in range(na)]; me = bpy.data.meshes.new(nome); me.from_pydata([(0, 0, 0)]*(nr*na), [], F); me.polygons.foreach_set('use_smooth', [True]*len(F)); me.materials.append(m_agua()); s.me = me; s.o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(s.o); s.o.visible_shadow = False
    def frente(s, a, t): # alcance em cada direção
        return (1+.10*np.sin(3*a+1)+.07*np.sin(7*a+2.3)+.05*np.sin(13*a+.5)+.03*np.sin(23*a+t*2))
    def poe(s, t, c, R, dire=(0, -1), alonga=1.6):
        a = np.linspace(0, 2*PI, s.na, endpoint=False); r = np.linspace(0, 1, s.nr)**.8; k = 1-math.exp(-2.6*max(0, t)); al = R*k*s.frente(a, t); co = np.cos(a-math.atan2(dire[1], dire[0])); al = al*(1+(alonga-1)*np.clip(co, 0, 1)**2); RR, AA = np.meshgrid(r, a, indexing='ij'); X = c[0]+RR*al[None]*np.cos(AA); Y = c[1]+RR*al[None]*np.sin(AA); g = math.exp(-1.5*t); Z = .004+.012*np.exp(-((RR-.95)/.035)**2)+g*np.minimum(.075, .17*al)[None]*np.exp(-((RR-.80)/(.16+.10*g))**2)*(.75+.25*np.sin(5*AA+1.7)*np.sin(9*AA+t*6))+.012*g*np.sin(RR*26-t*17)*RR; Z = np.where(RR >= .999, .0, Z); s.me.vertices.foreach_set('co', np.stack([X, Y, Z], -1).astype(np.float32).ravel()); s.me.update(); s.o.hide_render = bool(t <= 0); return al
class Filme:
    """água no ar: fita grossa que sai do balde e se rasga em gotas"""
    def __init__(s, n=2600, seme=2):
        g = np.random.default_rng(seme); s.n = n; s.t0 = np.sort(g.uniform(0, .26, n)); s.l = g.normal(0, 1, n); s.h = g.normal(0, 1, n); s.r = .0022+.0095*g.random(n)**4.; s.e = Espuma('gota_jorro', n); s.e.me.materials.clear(); s.e.me.materials.append(m_gota())
    def poe(s, t, boca, vel, lado, g_=9.8):
        d = np.maximum(t-s.t0, 0)[:, None]; v = np.array(vel)[None]*(1-.55*(s.t0/.26)[:, None])+np.array(lado)[None]*s.l[:, None]*.55+np.array([0, 0, 1.])*s.h[:, None]*.35; P = np.array(boca)[None]+v*d; P[:, 2] -= .5*g_*d[:, 0]**2; V_ = v.copy(); V_[:, 2] -= g_*d[:, 0]; vi = (d[:, 0] > 0)*(P[:, 2] > .005); s.e.poe(P, s.r*vi, V_, .010); return P, vi
class Lamina:
    """água jogada de balde: lâmina contínua que abre em leque, ondula e se rasga conforme envelhece"""
    def __init__(s, nu=64, nv=70):
        s.nu, s.nv = nu, nv; F = [(i*nu+j, i*nu+j+1, (i+1)*nu+j+1, (i+1)*nu+j) for i in range(nv-1) for j in range(nu-1)]; me = bpy.data.meshes.new('gota_lamina'); me.from_pydata([(0, 0, 0)]*(nu*nv), [], F); me.polygons.foreach_set('use_smooth', [True]*len(F)); s.at = me.attributes.new('rasgo', 'FLOAT', 'POINT'); s.q = me.attributes.new('onde', 'FLOAT_VECTOR', 'POINT'); s.me = me; g = np.random.default_rng(8)
        U, W = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv)); s.U, s.W = U, W; s.fa = g.uniform(0, 6, 8); s.q.data.foreach_set('vector', np.stack([U*1.5, W*2.2, U*0], -1).astype(np.float32).ravel()); m = m_agua().copy(); m.name = 'gota_lamina'; me.materials.append(m); t = m.node_tree; k = No.__new__(No); N_ = t.nodes; out = next(n for n in N_ if n.type == 'OUTPUT_MATERIAL'); sh = out.inputs[0].links[0].from_socket
        at = N_.new('ShaderNodeAttribute'); at.attribute_name = 'rasgo'; on = N_.new('ShaderNodeAttribute'); on.attribute_name = 'onde'; no = N_.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 3.4; no.inputs['Detail'].default_value = 4.; t.links.new(on.outputs['Vector'], no.inputs['Vector']); lt = N_.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; t.links.new(no.outputs[0], lt.inputs[0]); t.links.new(at.outputs['Fac'], lt.inputs[1]); tr = N_.new('ShaderNodeBsdfTransparent'); mx = N_.new('ShaderNodeMixShader'); t.links.new(lt.outputs[0], mx.inputs[0]); t.links.new(sh, mx.inputs[1]); t.links.new(tr.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], out.inputs[0])
        s.o = bpy.data.objects.new('gota_lamina', me); bpy.context.scene.collection.objects.link(s.o)
    def poe(s, t, boca, vel, g_=9.8, larg=.13, leque=.95):
        U, W, f = s.U, s.W, s.fa; t0 = W*.24; d = np.maximum(t-t0, 0); vl = 1-.5*W; al = larg+leque*d*(1+.15*np.sin(f[0]+W*7)); X = boca[0]+U*al+vel[0]*vl*d+.05*d*np.sin(9*W+f[1]+4*U); Y = boca[1]+vel[1]*vl*d*(1-.16*U**2+.06*np.sin(U*9+f[2])); Z = boca[2]+(vel[2]*vl+.30*np.cos(U*2.2+f[3]))*d-.5*g_*d*d+.10*d*np.sin(U*11+W*8+f[4])*np.minimum(1, d*5); vivo = (t > t0)
        ra = .24+.95*np.clip(d-.06, 0, 1)+.45*np.clip(np.abs(U)-.78, 0, 1)/.22*(.4+d)+.35*np.clip(.10-W, 0, 1)/.10*np.clip(d*3, 0, 1); ra = np.where(vivo & (Z > .01), ra, 2.); s.at.data.foreach_set('value', ra.astype(np.float32).ravel()); s.me.vertices.foreach_set('co', np.stack([X, Y, np.maximum(Z, .004)], -1).astype(np.float32).ravel()); s.me.update(); s.o.hide_render = not vivo.any() or bool((ra > 1.5).all())
JOGA = .74; PING = (.25, 3.55)
def _balde():
    a = Ator(NI, (.05, 5.25, 0), .05, quadril=(.02, .04, .82), inclina=.12, torce=.75, maoE=(.02, -.10, .78), maoD=(.40, .16, .70), dedosE=.95, dedosD=.95, cotE=(-1, .3, -.2), cotD=(1, .5, -.1), peE=(-.18, -.14, 0), peD=(.20, .16, 0), olhar=-.45, queixo=-.05)
    a.em(.12, torce=.75).em(.46, torce=1.05, quadril=(.05, .09, .78), maoD=(.44, .30, .74), maoE=(.12, .06, .80), inclina=.08).em(JOGA, torce=-.10, quadril=(-.02, -.10, .80), inclina=.42, maoD=(.28, -.50, .92), maoE=(.04, -.50, .82), olhar=.05, queixo=-.12).em(.98, torce=-.42, maoD=(.30, -.56, 1.02), maoE=(.06, -.54, .90), inclina=.34).em(1.40, torce=-.12, quadril=(0, -.02, .87), inclina=.08, maoD=(.26, -.24, .82), maoE=(-.26, -.10, .92), dedosE=.45, olhar=.0, queixo=.0).em(2.3, torce=.02, olhar=.10, queixo=.02, maoD=(.27, -.16, .78))
    a.passo('E', .50, .70, (-.12, 4.86), .15, .10).passo('D', 1.06, 1.30, (.22, 5.06), .3, .06); a.cara(-1, boca='traco', sobr=.3, olho=.95).cara(.55, boca='dentes', sobr=.45, olho=.9).cara(1.05, boca='sorriso', sobr=.1, sobry=.1, olho=.95); a.pisca(1.22); return a.roda(2.6)
def BAL(): return uma('balde', lambda: PROP.setdefault('BAL', pc.balde()))
def _ilhas(n=6500): # espuma no chão: ilhas de bolha miúda encostada uma na outra, mais altas no miolo; nunca bolinha solta e espalhada
    g = np.random.default_rng(31); C = [(g.uniform(0, 2*PI), g.random()**.5*.94, .05+.13*g.random()**2) for _ in range(46)]; k = g.choice(len(C), n, p=(lambda w: w/w.sum())(np.array([c[2]**1.6 for c in C]))); c = np.array(C)[k]; r_ = np.sqrt(g.random(n))*c[:, 2]; f = g.uniform(0, 2*PI, n); x = c[:, 1]*np.cos(c[:, 0])+r_*np.cos(f); y = c[:, 1]*np.sin(c[:, 0])+r_*np.sin(f)*.8; u = np.hypot(x, y); mi = 1-(r_/c[:, 2])**2; r = (.0016+.0040*g.random(n)**2.5)*(.7+.6*mi); return dict(a=np.arctan2(y, x) % (2*PI), u=np.minimum(u, 1.), r=r, z=r*.4+mi*c[:, 2]*.10*g.random(n), n=.5*u*g.uniform(.6, 1.1, n), s=g.random(n))
def p_balde(t):
    salao(0.); a = uma('a3', _balde); a.pose(t); M_ = NI.maos[1][0].matrix_world; m = M_@V((0, 0, .062)); y = a.em_t(t); gi = float(y['vira'][0])+float(y['torce'][0]); f = gesto.Rz(gi)@V((0, -1, 0)); lan = A.e(t, .46, JOGA)*(1-A.e(t, 1.02, 1.4)); up = V((0, 0, 1)).lerp(f+V((0, 0, -.10)), lan*.92).normalized(); re = V((0, 0, 1)).cross(f); o = BAL(); dirige(o, m-up*.10-f*0., re, up); o.location = m-(o.rotation_euler.to_matrix()@V((0, -.172, .108))); b = o.location+up*.30
    B0 = uma('b0', lambda: V((.10, 4.52, .98))); uma('jr', Filme).poe(t-JOGA+.03, B0, (.10, -2.6, .9), (1, 0, 0)); uma('lm', Lamina).poe(t-JOGA+.03, B0, (.10, -2.6, .9)); d = t-JOGA-.30; al = uma('lc', Lencol).poe(d, (.20, 3.45), 1.55, (.05, -1))
    n = 6500; z = uma('eb', _ilhas); q_ = np.interp(z['a'], np.linspace(0, 2*PI, len(al), endpoint=False), al, period=2*PI)*z['u']*.98; k = np.clip((d-z['n']*.5)/.15, 0, 1)*(d > 0)*(1-.35*np.clip((d-z['n']-.5)/1.2, 0, 1)*z['s']); P = np.stack([.20+np.cos(z['a'])*q_, 3.45+np.sin(z['a'])*q_, z['z']+.004], 1); uma('eb_o', lambda: Espuma('gota_chao', n)).poe(P, z['r']*k)
    lz('key', '#ffe0bc', 170, (-1.5, 2.6, 2.1), .4); so('key', 'nina'); lz('tras', '#ffb060', 200, (1.9, 7.6, 3.0), .4); lz('frio', '#9cc4f4', 170, (-2.4, 7.0, 2.8), .5); seco('tras', 'frio')
    cam_(t, (0, (.62, 2.30, .34), (.10, 5.1, 1.04), 23, .02), (JOGA, (.58, 2.22, .30), (.10, 5.0, 1.00), 23, .0), (2.4, (.46, 1.92, .30), (.12, 4.8, .82), 21, -.02), mao_=.9, treme=.012*math.exp(-max(0, d)*6)*(d > 0)); return dict(foco=NI)
DUR_ = dict(boca=6.2, bicho=4.6, balde=2.4)
# ---------- 4: a espada no meio dos dentes ----------
SOLTA = .92; PRESA = (V((.03, 4.44, .62)), V((-.02, 4.80, 1.12)))   # ponta quebrada entre os dentes, cabo na direção dela
def _espada():
    a = Ator(NI, (.02, 5.12, 0), .02, quadril=(0, .06, .76), inclina=.30, maoE=(-.05, -.36, 1.06), maoD=(.05, -.32, 1.12), dedosE=.95, dedosD=.95, cotE=(-1, .5, -.2), cotD=(1, .5, -.2), peE=(-.15, .20, 0), peD=(.12, -.50, .42), queixo=.22, olhar=.0); a.folego = 1.6
    a.em(.10, inclina=.22, quadril=(0, .10, .75)).em(.30, inclina=-.12, quadril=(0, .20, .74), queixo=-.05).em(.44, inclina=.16, quadril=(0, .10, .75), queixo=.18).em(.86, inclina=-.34, quadril=(.0, .28, .72), queixo=-.20, torce=.10)
    a.em(SOLTA, solto=0.).em(1.06, lugar=(.04, 5.36, 0), inclina=-.38, quadril=(.02, .04, .80), maoD=(.24, -.40, 1.30), maoE=(-.42, -.18, 1.22), dedosE=.15, abreE=.9, queixo=-.10, torce=-.16).em(1.34, lugar=(.05, 5.44, 0), inclina=.06, quadril=(.03, 0, .87), maoD=(.27, -.38, 1.12), maoE=(-.27, -.06, .90), dedosE=.4, queixo=.02, olhar=.32, torce=-.04)
    a.em(1.75, maoD=(.25, -.40, 1.16), olhar=.36, cabeca=.05, queixo=.04).em(2.20, olhar=.05, cabeca=-.04, queixo=-.02).em(2.55, olhar=.02).em(3.00, olhar=-.02, cabeca=.10, queixo=-.03).em(3.42, maoD=(.30, -.30, 1.02), torce=.10, quadril=(.05, 0, .86)).em(3.66, maoD=(.40, .06, 1.42), torce=.42, cotD=(1, .3, .3), dedosD=.95, inclina=-.02).em(3.80, dedosD=.1, abreD=.8, maoD=(.40, .16, 1.38)).em(4.2, maoD=(.32, -.05, .95), torce=.12)
    a.passo('D', SOLTA-.02, 1.16, (.22, 5.26), .28, .14).passo('E', 1.08, 1.30, (-.12, 5.50), -.12, .08).passo('D', 1.34, 1.52, (.20, 5.40), .25, .05); a.empurra(SOLTA, inclina=-2.2, quadril=(0, 1.2, .3)); a.pisca(1.30, 2.10, 3.02)
    a.cara(-1, boca='dentes', sobr=.55, sobry=-.2, olho=.55).cara(SOLTA-.02, boca='o', sobr=-.2, sobry=.7, olho=1.18).cara(1.36, boca='traco', sobr=.0, sobry=.0, olho=.85, px=.3, py=-.2).cara(1.62, boca='traco', sobr=.05, sobry=-.2, olho=.62, px=.3, py=-.2).cara(2.18, boca='traco', sobr=.0, sobry=-.2, olho=.62).cara(3.9, boca='traco', sobr=.0, sobry=-.1, olho=.8); return a.roda(4.2)
SACO_ = V((.98, 6.20, 0))
def p_espada(t):
    salao(0.); B = BO(); B.mostra(True); B.limpa(.85); a = uma('a4', _espada); k = A.e(t, SOLTA, SOLTA+.10); tr = .010*math.sin(t*70)*(t < SOLTA)*A.e(t, .1, .8); pu = .05*A.e(t, .44, .90)*(1-k); pt, cb = PRESA; ei = (cb-pt).normalized(); ca = cb+ei*pu+V((tr, 0, tr*.5))
    def g_(t_, at, q, pos, gi):
        G = gesto.Rz(-gi)
        for c, o_ in (('D', .02), ('E', -.085)): w = 1-(A.e(t, SOLTA, SOLTA+.12) if c == 'D' else A.e(t, SOLTA-.02, SOLTA+.08)); q['mao'+c] = tuple(V(q['mao'+c]).lerp(G@(ca-ei*o_-pos), w))
        return {}
    a.guia = g_; a.pose(t, dict(boca=bcv('e_lixo', t, 1.12, 'traco')) if t > 1.12 else None); voa = max(0, t-3.74)
    m = NI.maos[1][0].matrix_world@V((0, 0, .062)); d_ = (-ei).lerp(V((-.18, .05, 1.)), A.e(t, SOLTA, 1.30)).normalized()
    if t < 3.74: bota(MEIA, m+d_*.085, m+d_*1.085, .3*A.e(t, 1.5, 2.4))
    else: p0 = uma('esp_v', lambda: m.copy()); u = min(1., voa/.36); p = p0.lerp(SACO_+V((0, 0, .75)), u)+V((0, 0, 1))*(.62*4*u*(1-u)); an = u*9.; bota(MEIA, p, p+V((math.sin(an)*.8, .2, math.cos(an)))); voa > .36 and pc.some(MEIA)
    pc.some(SA, False); SA.location = SACO_; SA.scale = (1+.05*math.exp(-max(0, voa-.36)*9)*math.sin(max(0, voa-.36)*40)*(voa > .36),)*3; SA.rotation_euler = (0, 0, .5)
    n = 90; uma('fp', lambda: Espuma('gota_baba', n)).poe(*(lambda P, Ve, T_, C: (P, T_, Ve))(*faisca(t, uma('fpz', lambda: jorro(n, tuple(PRESA[0]+V((0, .06, .10))), 1.2, 1.9, SOLTA, .03, .012, .7, 6, (0, .8, 0))))))
    lz('key', '#ffe6c8', 80, (-.75, 3.0, 1.7), .35); so('key', 'nina'); lz('dentro', '#ff8a68', 3.5, (.45, 3.2, 1.25), .25); lz('dente', '#fff0d8', 14, (-.05, 3.55, 1.35), .15); so('dente', 'dentes'); lz('tras', '#ffb060', 210, (1.6, 7.6, 3.0), .4); lz('frio', '#9cc4f4', 170, (-2.0, 7.9, 2.6), .5); seco('tras'); bota(VA, (-.50, 4.36, .60), (-.42, 4.34, 2.0))
    cam_(t, (0, (-.34, 2.74, 1.06), (.06, 4.9, 1.08), 23, -.05), (SOLTA, (-.32, 2.86, 1.06), (.05, 4.9, 1.05), 24, -.04), (1.5, (-.28, 2.95, 1.18), (.10, 5.3, 1.17), 27, -.01), (3.9, (-.24, 3.08, 1.20), (.13, 5.4, 1.19), 28.5, .0), mao_=1., treme=.014*math.exp(-max(0, t-SOLTA)*8)*(t > SOLTA)); return dict(foco=NI)
# ---------- 5: o celular ----------
def tela2():
    im = Image.new('RGB', (564, 1176), '#f4ecdc'); d = ImageDraw.Draw(im); F = ce.fonte; t = lambda y, s, n, c='#2a2230', x=282: d.text((x, y), s, font=F(n), fill=c, anchor='mm'); d.rectangle((0, 0, 564, 70), fill='#1c1a26'); t(36, '10:42', 38, '#f4ecdc', 90); d.rectangle((440, 22, 510, 52), outline='#f4ecdc', width=4); d.rectangle((446, 28, 462, 46), fill='#e23a2a')
    d.rectangle((0, 70, 564, 420), fill='#c8281e'); t(150, 'LEILÃO', 116, '#fff6e4'); t(250, 'DA OFICINA', 72, '#fff6e4'); d.rounded_rectangle((92, 306, 472, 394), 20, fill='#ffd24a'); t(350, 'AMANHÃ', 74, '#3a1010')
    d.rectangle((0, 420, 564, 790), fill='#8fb4c8'); d.polygon([(70, 560), (282, 450), (494, 560)], fill='#8e3626'); d.rectangle((104, 560, 460, 740), fill='#e0b264'); d.rectangle((196, 612, 368, 740), fill='#5a5a66'); [d.line((196, y, 368, y), fill='#74747f', width=5) for y in range(630, 740, 22)]; t(586, 'OFICINA DA VÓ', 34, '#5a2a1a'); d.rectangle((0, 740, 564, 790), fill='#6a6660')
    d.line([(120, 474), (450, 720)], fill='#c8281e', width=26); d.line([(450, 474), (120, 720)], fill='#c8281e', width=26); t(870, 'FALTAM', 78); t(985, 'R$ 20.000', 88, '#b81c14'); d.rounded_rectangle((70, 1070, 494, 1134), 30, fill='#2a2230'); t(1102, 'você tem R$ 12,50', 42, '#f4ecdc')
    for p, w in (([(430, 0), (380, 210), (460, 420), (340, 700), (390, 1176)], 4), ([(380, 210), (190, 330), (60, 300)], 3), ([(460, 420), (564, 520)], 3), ([(340, 700), (150, 790), (0, 770)], 3)): d.line(p, fill='#ffffff', width=w); d.line([(x+3, y+2) for x, y in p], fill='#4a4a52', width=2)
    return im
def _novo_cel():
    antes = bpy.data.materials.get('tela_'); antes and setattr(antes, 'name', 'tela_velha'); o = pc.celular(tela2()); PROP['CE2'] = o; [m.node_tree.nodes for m in []]; return o
CE2 = lambda: uma('cel2', _novo_cel); CP = V((-.115, 4.18, 1.215))
def _cel():
    a = Ator(NI, (.20, 5.02, 0), .10, quadril=(0, 0, .87), inclina=.12, maoE=(-.24, -.60, 1.10), maoD=(.27, -.14, .84), dedosE=(.42, .34, .36, .40, .15), dedosD=.35, cotE=(-1, .4, -.6), queixo=.10, olhar=-.36, cabeca=-.05); a.folego = 1.15
    a.em(.55, olhar=-.36, queixo=.10).em(1.05, olhar=-.34, queixo=.06, quadril=(.01, 0, .868)).em(1.36, olhar=-.02, queixo=-.04, cabeca=.04).em(2.0, olhar=.0, cabeca=.08, queixo=-.03, inclina=.10).em(2.75, olhar=-.03, cabeca=.10, queixo=.03).em(3.3, queixo=.10, cabeca=.05, inclina=.15, quadril=(0, 0, .855)); a.pisca(.30, 1.28, 2.62)
    a.cara(-1, boca='traco', sobr=-.25, sobry=.10, olho=.90, px=-.4, py=-.2).cara(1.30, boca='traco', sobr=-.20, sobry=.15, olho=.86).cara(2.70, boca='triste', sobr=-.35, sobry=.1, olho=.78); return a.roda(3.5)
def p_cel(t):
    salao(0.); a = uma('a5', _cel); vib = .0035*math.sin(t*190)*(t < .42); w = CP+V((.004*math.sin(t*2.1)+vib, .003*math.sin(t*1.7), .005*math.sin(t*2.6)-.10*(1-A.e(t, -.2, .30)))); c = CE2(); pc.some(c, False); c.location = w; n_ = (V((-.02, 3.0, 1.30))-w).normalized(); c.rotation_euler = Matrix((V((0, 0, 1)).cross(-n_).normalized()*1, -n_, V((0, 0, 1)))).transposed().to_euler(); c.rotation_euler.rotate_axis('Z', PI); c.scale = (1.9,)*3
    def g_(t_, at, q, pos, gi): q['maoE'] = tuple(gesto.Rz(-gi)@(w+V((-.115, .055, -.135))-pos)); return {}
    a.guia = g_; a.pose(t, dict(boca=bcv('e_faltam', t, .20, 'traco')) if t < 3.2 else None)
    lz('key', '#ffe0bc', 90, (.9, 3.4, 1.9), .35); so('key', 'nina'); lz('tela', '#e8d8c8', 9, tuple(w+V((.05, -.10, .10))), .12); so('tela', 'nina'); lz('tras', '#ffb060', 170, (1.9, 7.6, 3.0), .4); lz('frio', '#9cc4f4', 150, (-2.4, 7.0, 2.8), .5); seco('tras', 'frio')
    cam_(t, (0, (-.05, 3.10, 1.30), (-.03, 4.6, 1.265), 30, -.02), (1.3, (-.03, 3.12, 1.31), (.00, 4.6, 1.275), 31, -.01), (3.3, (.02, 3.18, 1.32), (.05, 4.6, 1.28), 33, .01), mao_=.7); return dict(foco=NI)
DUR_ = dict(boca=6.2, bicho=4.6, balde=2.4, espada=4.1, cel=3.3)
# ---------- 6: a traição no portão ----------
def portao_(a): ms.portao(a); CID and ci.vive(61.)
def folha2(l, a, q, z=1.1): return V((l*(1.98-q*math.cos(a)), 21.7+q*math.sin(a), z))
def dia(k=1.): # tarde entrando pelo portão aberto
    lz('dia', '#ffdca8', 520*k, (0, 24.6, 3.6), 1.1); lz('dia2', '#ffe6c0', 300*k, (.4, 20.6, 4.2), .9)
def _tchau():
    a = Ator(VL, (-.22, 23.60, 0), PI-.02, quadril=(.03, 0, .87), inclina=-.08, torce=-.10, maoE=(-.27, .02, .92), maoD=(.44, -.12, 1.62), dedosE=.95, dedosD=.05, abreD=.8, cotD=(1, .3, -.2), peE=(-.15, .03, 0), peD=(.16, -.05, 0), queixo=-.12, olhar=-.10); a.folego = 1.1
    for i in range(6): a.em(.12+i*.27, maoD=(.44+(.13 if i % 2 else -.08), -.12, 1.62), punhoD=(.30 if i % 2 else -.30), quadril=(.03+(.02 if i % 2 else -.02), 0, .87), cabeca=(.05 if i % 2 else -.05))
    a.em(1.72, maoD=(.46, -.12, 1.58), punhoD=0.).em(2.0, olhar=.55, queixo=-.02, cabeca=.05, maoD=(.40, -.16, 1.42)).em(2.45, maoD=(.30, -.16, 1.10), dedosD=.35, abreD=.2, olhar=.62, torce=.12).em(3.2, olhar=.62); a.pisca(.7, 1.86)
    a.cara(-1, boca='riso', sobr=.1, sobry=.2, olho=.95).cara(1.95, boca='sorriso', sobr=.0, sobry=.25, olho=1.02).cara(2.4, boca='traco', sobr=-.1, sobry=.35, olho=1.08); return a.roda(3.4)
def rua_(): # calçada escura fora do portão, para a beira do quadro não dar no vazio
    def f():
        g = np.random.default_rng(8); K = ce.Monte(); m = next(x for x in bpy.data.materials if x.name.startswith('laje')); y = 17.
        while y < 31: # paralelepípedo gasto, na mesma pedra do salão
            h = g.uniform(.30, .42); x = -7+g.uniform(-.3, 0)
            while x < 7: w = g.uniform(.34, .62); ms.caixa(K, m, (x+.014, y+.014, -.75), (x+w-.014, y+h-.014, -.315+g.uniform(-.012, .0)), g.uniform(.70, 1.05)); x += w
            y += h
        antes = set(bpy.data.objects); K.fim(.012); o = (set(bpy.data.objects)-antes).pop(); o.name = 'gota_rua'; return o
    uma('rua', f).hide_render = CID
def _fas():
    """braços da torcida com celular no alto, só na beira do quadro e fora de foco"""
    L = []
    for i, (x, y, z, c) in enumerate(((1.62, 26.15, .98, '#3c6cc0'), (-.62, 26.25, 1.02, '#c0483c'), (.86, 26.35, .72, '#3f9a68'))):
        o = bpy.data.objects.new('gota_fa%d' % i, None); bpy.context.scene.collection.objects.link(o); antes = set(bpy.data.objects); m1 = bpy.data.materials.new('fa_m%d' % i); m1.use_nodes = True; m1.node_tree.nodes['Principled BSDF'].inputs[0].default_value = srgb(c); m2 = bpy.data.materials.new('fa_p%d' % i); m2.use_nodes = True; m2.node_tree.nodes['Principled BSDF'].inputs[0].default_value = srgb(('#d8a27c', '#8a5638', '#edb98e')[i])
        ce.tubo('gota_ma', [V((0, .10, -.75)), V((0, .04, -.40)), V((0, 0, -.13))], [.075, .062, .050], m1, 12, 12); ce.tubo('gota_mb', [V((0, 0, -.15)), V((0, 0, -.02)), V((0, 0, .05))], [.040, .052, .030], m2, 12, 10); K = ce.Monte(); pc.caixa(K, pc.MT['preto'], (-.052, -.012, .0), (.052, .006, .200), 1.); K.fim(.006); s_ = No('fa_t%d' % i); t_ = s_.fim(s_.n('ShaderNodeEmission', {0: s_.n('ShaderNodeTexImage', {0: s_.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=bpy.data.images.load(AQ0+'/arte/tela_fa.jpg', check_existing=True)).outputs[0], 1: 1.1}).outputs[0]); ce.malha('gota_mt', [(-.045, .0075, .010), (.045, .0075, .010), (.045, .0075, .190), (-.045, .0075, .190)], [(0, 1, 2, 3)], t_, [(1, 0), (0, 0), (0, 1), (1, 1)])
        for n in set(bpy.data.objects)-antes: n.name = 'gota_fa%d_%s' % (i, n.name); n.parent = o
        L.append((o, V((x, y, z)), i))
    return L
def fas(t):
    for o, p, i in uma('fas', _fas):
        o.location = p+V((.03*math.sin(t*3.1+i*2), 0, .05*abs(math.sin(t*4.2+i*1.7)))); o.rotation_euler = (0, .10*math.sin(t*2.3+i), .15*(i-1)); o.hide_render = False; [setattr(c, 'hide_render', False) for c in o.children_recursive]
def _guarda():
    a = Ator(TE, (1.12, 23.32, 0), -PI/2-.75, quadril=(0, 0, .88), inclina=.04, maoE=(-.26, -.10, .86), maoD=(.24, -.40, 1.05), dedosD=.95, dedosE=.4, peE=(-.12, .04, 0), peD=(.13, -.05, 0), olhar=.25)
    a.em(1.25, olhar=.1).em(1.55, vira=-PI/2-.95, olhar=.10, inclina=.10, queixo=.0).em(2.6, inclina=.12, cabeca=.08).em(3.2, cabeca=.06); a.cara(-1, boca='traco').pisca(1.4); return a.roda(3.4)
def p_portao(t):
    salao(0.); rua_(); ab = 1.22+.03*math.sin(t*1.3); portao_(ab); dia(1.); fas(t); v = uma('av', _tchau); g_ = uma('ag', _guarda); v.pose(t); al = folha2(1, ab, 1.66, 1.22)
    def gu(t_, at, q, pos, gi): q['maoD'] = tuple(gesto.Rz(-gi)@(al+V((-.03, -.02, 0))-pos)); return {}
    g_.guia = gu; g_.pose(t, dict(boca=bcv('e_guarda', t, 1.42, 'traco'))); em_longe(t)
    lz('kv', '#ffe2b8', 210, (-2.2, 26.6, 2.8), .5); so('kv', 'VL'); lz('kt', '#ffe2b8', 150, (2.8, 26.2, 2.6), .5); so('kt', 'TE'); lz('chao', '#ffd8a0', 90, (.5, 27.4, 2.2), .8)
    cam_(t, (0, (.66, 27.6, 1.40), (.40, 23.2, 1.40), 22, -.02), (1.6, (.60, 27.25, 1.44), (.42, 23.2, 1.40), 22.5, -.01), (3.2, (.56, 26.85, 1.48), (.44, 23.2, 1.40), 23.5, .0), mao_=1.2); return dict(foco=VL)
def _acena(): # lá no fundo do salão, com a escova no alto
    a = Ator(NI, (1.02, 5.62, 0), PI, quadril=(0, 0, .87), inclina=-.04, maoE=(-.30, -.05, .84), maoD=(.50, -.14, 1.56), dedosD=.95, dedosE=.4, cotD=(1, .2, -.5), peE=(-.13, .02, 0), peD=(.14, -.02, 0), queixo=-.05)
    for i in range(34): a.em(-.5+i*.20, maoD=(.52+(.12 if i % 2 else -.10), -.14, 1.56+(.0 if i % 2 else .05)), punhoD=(.35 if i % 2 else -.35), quadril=(.02 if i % 2 else -.02, 0, .87), cabeca=(.07 if i % 2 else -.07))
    a.cara(-1, boca='riso', sobr=.0, sobry=.25, olho=.95).pisca(.6, 2.2); return a.roda(6.)
def em_longe(t): a = uma('an', _acena); a.pose(t % 5.8); DG.pose(**MORTO); DG.mostra(True); DG.val['viva'].default_value = 0.; bota(VA, (-.50, 4.36, .52), (-.42, 4.34, 2.0)); E_ = ESC(); pc.some(E_, False); m = NI.maos[1][0].matrix_world; d = (m.to_3x3()@V((0, 0, 1))).normalized(); q = V((d.x*.7, -.05, 1.)).normalized(); dirige(E_, m@V((0, 0, .062))+q*.16, (0, 1, 0), q)
def p_olha(t): # o que o Valente vê
    salao(0.); em_longe(t+.3); dia(.55); lz('key', '#ffe0bc', 330, (1.8, 9.4, 2.4), .5); so('key', 'nina'); lz('luva', '#ffcf9a', 420, (-2.4, 8.2, 2.6), .7); so('luva', 'dragao'); lz('tras', '#ffb060', 420, (-3.2, .5, 4.6), .8)
    cam_(t, (0, (-.30, 21.0, 1.62), (.62, 5.4, 1.34), 62, -.01), (1.5, (-.28, 20.6, 1.62), (.66, 5.4, 1.32), 68, -.01), mao_=1.6); return dict(foco=NI)
def _ninguem():
    a = Ator(VL, (-.30, 23.55, 0), PI+1.15, quadril=(0, 0, .87), torce=.35, olhar=.75, maoE=(-.24, -.10, .84), maoD=(.30, -.22, 1.02), dedosE=.5, dedosD=.4, peE=(-.13, .02, 0), peD=(.14, -.04, 0), queixo=.0)
    a.em(.42, vira=PI+1.15, olhar=.75, torce=.35).em(.95, vira=PI+.22, olhar=.28, torce=.10, queixo=-.22, cabeca=.04).em(1.35, queixo=-.20, olhar=.22).em(1.62, queixo=.02, olhar=-.30, cabeca=-.05).em(1.98, olhar=-.28).em(2.22, vira=PI+.06, olhar=.06, queixo=-.04, cabeca=.06, torce=-.05, inclina=-.03).em(2.75, maoD=(.20, -.42, 1.24), palmaD=.6, dedosD=.1, abreD=.4).em(3.3, maoD=(.24, -.36, 1.14), cabeca=.10).em(4.0, cabeca=.08)
    a.passo('E', .50, .72, (-.16, 23.55), PI+.3, .05).passo('D', .74, .96, (-.43, 23.60), PI+.2, .05); a.pisca(.50, 1.50, 2.12, 3.3)
    a.cara(-1, boca='traco', sobr=-.1, sobry=.35, olho=1.08).cara(.92, boca='traco', sobr=-.25, sobry=.3, olho=1.0, py=.35).cara(1.58, boca='traco', sobr=-.2, sobry=.2, olho=.95, px=-.35).cara(2.14, boca='traco', sobr=.15, sobry=.0, olho=.80).cara(2.26, boca='sorriso', sobr=.12, sobry=.15, olho=.86); return a.roda(4.2)
def p_ninguem(t):
    salao(0.); portao_(1.12); dia(1.); a = uma('aq', _ninguem); a.pose(t, dict(boca=bcv('e_ninguem', t, 2.40, 'sorriso')) if t > 2.40 else None); em_longe(t+1.8)
    lz('kv', '#ffe2b8', 120, (-1.7, 25.7, 2.5), .4); so('kv', 'VL'); lz('key', '#ffe0bc', 160, (2.4, 9.2, 2.8), .5); so('key', 'nina')
    cam_(t, (0, (.20, 25.95, 1.50), (-.10, 23.4, 1.36), 29, .0), (2.2, (.14, 25.78, 1.48), (-.12, 23.4, 1.36), 30, .0), (4.1, (.06, 25.60, 1.46), (-.14, 23.4, 1.36), 31, .01), mao_=.8); return dict(foco=VL, abre=2.0)
def _solta_mao():
    a = Ator(NI, (.72, 7.55, 0), PI+.06, quadril=(0, 0, .87), inclina=-.03, maoE=(-.29, -.04, .84), maoD=(.52, -.14, 1.58), dedosD=.95, dedosE=.4, cotD=(1, .2, -.5), peE=(-.13, .03, 0), peD=(.14, -.03, 0), queixo=-.04)
    for i in range(6): a.em(-.7+i*.20, maoD=(.52+(.12 if i % 2 else -.10), -.14, 1.58), punhoD=(.35 if i % 2 else -.35), quadril=(.02 if i % 2 else -.02, 0, .87))
    a.em(.50, maoD=(.50, -.16, 1.56), punhoD=0., quadril=(0, .03, .865), queixo=.02).em(1.00, maoD=(.48, -.18, 1.50)).em(1.75, maoD=(.36, -.22, 1.10), queixo=.05, quadril=(0, .02, .855), inclina=.03).em(2.2, maoD=(.32, -.20, .98)); return a.roda(2.4)
BATE = .62
def p_clang(t): # o portão fecha na cara dela
    salao(0.); q = A.lim(t/BATE); a = 1.22*(1-q**2.3); a += .05*math.sin((t-BATE)*38)*math.exp(-(t-BATE)*8) if t > BATE else 0; portao_(max(0., a)); d = t-BATE; h = uma('ac', _solta_mao); h.pose(t); E_ = ESC(); pc.some(E_, False); m = NI.maos[1][0].matrix_world; k = (m.to_3x3()@V((0, 0, 1))).normalized(); z = V((k.x*.7, .05, 1.)).normalized(); dirige(E_, m@V((0, 0, .062))+z*.16, (0, -1, 0), z)
    ab = a/1.22; lz('dia', '#ffdca8', 620*max(.0, ab), (0, 24.6, 3.6), 1.1); lz('fresta', '#ffe6c0', 420*max(.10, ab), (0, 20.9, 3.0), .9); lz('key', '#a8c4ee', 60, (-1.4, 4.6, 2.6), .5); so('key', 'nina'); lz('contra', '#ffd8a0', 260*(.35+.65*ab), (.1, 12.5, 3.4), .5); so('contra', 'nina')
    uma('Cp', lambda: Bafo('po_clang', 70, '#b8a48c')).poe(*poeira(t, uma('cpz', lambda: esparrama(70, (0, 21.1, 0), 1.9, 2.0, .9, .06, .42, 1.3, .20, 12, BATE)))) if d > 0 else None
    lz('faisca', '#ffb060', 90*math.exp(-max(0, d)*22)*(d > 0), (0, 21.3, 1.4), .06); uma('Cf', lambda: Brasas('brasa_clang', 70, 3.2)).poe(*faisca(t, uma('cfz', lambda: jorro(70, (0, 21.45, 1.35), 2.6, 1.8, BATE, .03, .016, .8, 9, (0, -1.6, 0)))))
    cam_(t, (0, (.16, 4.55, 1.52), (.30, 12.0, 1.62), 27, .0), (BATE, (.17, 4.60, 1.52), (.30, 12.0, 1.62), 27.5, .0), (2.2, (.20, 4.95, 1.50), (.32, 12.0, 1.62), 28.5, .0), mao_=.8, treme=.055*math.exp(-max(0, d)*7)*(d > 0)); return dict(foco=NI)
def _viu():
    a = Ator(NI, (.72, 7.55, 0), PI+.06, quadril=(0, .02, .86), inclina=.02, maoE=(-.29, -.04, .84), maoD=(.36, -.24, 1.12), dedosD=.95, dedosE=.35, cotD=(1, .3, -.5), peE=(-.13, .03, 0), peD=(.14, -.03, 0), queixo=.02, olhar=-.02)
    a.em(.5, cabeca=.0).em(.75, inclina=-.03, quadril=(0, .04, .872), queixo=-.03).em(1.2, inclina=.03, queixo=.05, cabeca=.05, quadril=(0, .02, .855)).em(2.0, maoD=(.30, -.22, .98), queixo=.07).em(2.5, queixo=.07); a.pisca(.30, 1.02, 1.95); a.folego = 1.35
    a.cara(-1, boca='traco', sobr=-.35, sobry=.45, olho=1.10).cara(1.05, boca='traco', sobr=-.45, sobry=.25, olho=1.02).cara(1.95, boca='triste', sobr=-.45, sobry=.15, olho=.95); return a.roda(2.7)
def p_viu(t):
    salao(0.); a = uma('aw', _viu); a.pose(t, dict(boca=bcv('e_viu', t, .42, 'triste', serio=True)) if t < 2.0 else None); DG.pose(**MORTO); DG.mostra(True); DG.val['viva'].default_value = 0.; bota(VA, (-.50, 4.36, .52), (-.42, 4.34, 2.0)); E_ = ESC(); pc.some(E_, False); m = NI.maos[1][0].matrix_world; dirige(E_, m@V((0, 0, .062))+V((.02, .05, .16)), (0, 1, 0), (.10, .25, 1.))
    lz('key', '#ffe0c0', 60, (1.7, 9.7, 2.2), .4); so('key', 'nina'); lz('grade', '#cfe0ff', 34, (-1.2, 9.4, 1.9), .4); so('grade', 'NI'); lz('tras', '#ffb060', 420, (-3.2, .5, 4.6), .8); lz('luva', '#ffcf9a', 160, (-2.4, 8.2, 2.6), .7); so('luva', 'dragao')
    cam_(t, (0, (.52, 9.75, 1.36), (.68, 7.4, 1.33), 31, .0), (2.5, (.58, 9.42, 1.37), (.70, 7.4, 1.35), 34, .01), mao_=.7); return dict(foco=NI)
# ---------- 7: presa ----------
def _presa():
    a = Ator(NI, (.215, 21.16, 0), PI, quadril=(0, 0, .87), inclina=.08, maoE=(-.12, -.52, 1.16), maoD=(.10, -.52, 1.18), dedosE=.95, dedosD=.95, cotE=(-1, .2, -.8), cotD=(1, .2, -.8), peE=(-.15, .10, 0), peD=(.15, -.10, 0), queixo=-.02); a.folego = 1.5
    for t0 in (.12, .42, .72): a.em(t0, quadril=(0, .12, .84), inclina=.26, queixo=-.10).em(t0+.13, quadril=(0, -.05, .87), inclina=-.02, queixo=.06)
    a.em(1.0, quadril=(0, .0, .87), inclina=.10, queixo=.08).em(1.25, olhar=.0, queixo=-.02).em(1.72, olhar=.32, cabeca=.05).em(2.10, olhar=.30).em(2.32, olhar=-.02, queixo=.16).em(2.95, queixo=.14, olhar=-.06).em(3.22, queixo=-.06, olhar=-.20, cabeca=-.06).em(4.0, queixo=-.02, olhar=.0, cabeca=.10, inclina=.14)
    a.pisca(1.05, 1.66, 2.28, 3.16, 3.95); a.cara(-1, boca='dentes', sobr=.4, olho=1.0).cara(.95, boca='traco', sobr=-.3, sobry=.2, olho=1.02).cara(1.7, boca='traco', sobr=-.2, sobry=.1, olho=.95, px=.3).cara(2.32, boca='traco', sobr=-.25, sobry=.1, olho=.9, py=-.3).cara(3.2, boca='triste', sobr=.25, sobry=-.05, olho=.85).cara(4.05, boca='traco', sobr=.1, olho=.9); return a.roda(4.6)
def p_grade(t):
    salao(0.); ba = sum(math.exp(-(t-c)*9)*math.sin((t-c)*42)*(t > c) for c in (.25, .55, .85)); portao_(max(0., .012*ba)); a = uma('ap', _presa); pu = .030*sum(math.exp(-((t-c)/.07)**2) for c in (.12, .42, .72)); so_ = A.e(t, 2.22, 2.46)*(1-A.e(t, 2.95, 3.2))
    def g_(t_, at, q, pos, gi):
        R = gesto.Rz(-gi)
        for c, x in (('E', .330), ('D', .105)): q['mao'+c] = tuple(V(q['mao'+c]).lerp(R@(V((x, 21.715-pu, 1.15))-pos), 1) if c == 'D' or so_ < .001 else (R@(V((x, 21.715-pu, 1.15))-pos)).lerp(V((-.12, -.30, 1.10)), so_))
        so_ > .02 and q.update(palmaE=-1.5*so_, dedosE=tuple(mix(x, .15, so_) for x in q['dedosE'])); return {}
    a.guia = g_; a.pose(t, dict(boca=bcv('e_sem', t, 1.10, 'traco', serio=True)) if t > 1.05 else None); DG.pose(**MORTO); DG.mostra(True); DG.val['viva'].default_value = 0.
    lz('rua', '#ffe2b8', 95, (1.3, 23.7, 2.3), .4); so('rua', 'nina'); lz('beira', '#ffcf9a', 60, (-1.6, 23.0, 1.0), .4); lz('tras', '#ffb060', 260, (-1.6, 17.5, 3.0), .5); so('tras', 'NI')
    cam_(t, (0, (.36, 23.55, 1.12), (.215, 21.1, 1.30), 26, .03), (1.0, (.35, 23.45, 1.14), (.215, 21.1, 1.32), 27, .02), (4.2, (.30, 23.10, 1.24), (.215, 21.1, 1.37), 30, .0), mao_=.9, treme=.010*abs(ba)); return dict(foco=NI)
# ---------- 8: o saco treme ----------
SC_ = V((-.22, 9.75, 0)); AZUL = lambda k: np.stack([.10+.75*k**3, .42+.55*k**2, 1.*np.ones_like(k)], 1)
def treme_saco(t, q=(.30, .52, .98, 1.12, 1.26)): return sum(math.exp(-(t-c)*8)*math.sin((t-c)*46)*(t > c) for c in q)
def _saco():
    a = Ator(NI, (-.95, 13.4, 0), .0, quadril=(0, 0, .87), inclina=.06, maoE=(-.27, -.10, .86), maoD=(.27, -.12, .88), dedosE=.4, dedosD=.4, peE=(-.13, -.05, 0), peD=(.14, .06, 0), queixo=.10)
    a.em(.40, lugar=(-.95, 13.4, 0)).em(.78, lugar=(-.93, 12.8, 0), inclina=.10).em(1.18, lugar=(-.91, 12.1, 0)).em(1.60, lugar=(-.90, 11.45, 0), inclina=.10, queixo=.20).em(1.95, quadril=(0, .05, .62), inclina=.34, queixo=.05, maoE=(-.28, -.34, .72), maoD=(.26, -.40, .86), lugar=(-.88, 11.25, 0)).em(2.6, quadril=(0, .05, .60), cabeca=.12).em(3.4, cabeca=.08, inclina=.38)
    a.passo('D', .36, .60, (-.80, 12.80), .05).passo('E', .64, .88, (-1.06, 12.25), -.05).passo('D', .92, 1.16, (-.76, 11.70), .10).passo('E', 1.20, 1.46, (-1.02, 11.25), -.1).passo('D', 1.50, 1.74, (-.70, 11.10), .2)
    a.cara(-1, boca='o', sobr=-.2, sobry=.4, olho=1.12, py=-.3).cara(1.5, boca='traco', sobr=.05, sobry=.2, olho=1.02, py=-.3).cara(3.05, boca='sorriso', sobr=.25, sobry=.0, olho=.86, py=-.2); a.pisca(.84, 1.62, 2.95); return a.roda(3.6)
def p_saco(t):
    salao(0.); portao_(0.); a = uma('as', _saco); a.pose(t, dict(boca=bcv('e_disso', t, 1.02, 'traco')) if 1.0 < t < 3.1 else None); tr = treme_saco(t); pc.some(SA, False); SA.location = SC_+V((.018*tr, 0, .012*abs(tr))); SA.rotation_euler = (.05*tr, .07*tr, .9); SA.scale = (1+.02*tr, 1-.02*tr, 1+.04*tr); br = sum(math.exp(-(t-c)*7)*(t > c) for c in (.30, .52, .98, 1.12, 1.26))+.25*A.e(t, .3, .6)
    lz('caco_l', '#58c4ff', 46*br, tuple(SC_+V((.02, .04, 1.02))), .10); seco('caco_l'); z = uma('asz', lambda: [jorro(46, tuple(SC_+V((0, 0, .80))), .8, 1.9, c, .05, .006, .6, 3+i) for i, c in enumerate((.30, .52, .98, 1.26))])
    for i, k in enumerate(z): P, Ve, T_, C = faisca(t, k); uma('Bs%d' % i, lambda: Brasas('brasa_s%d' % i, 46, 5.)).poe(P, Ve, T_, AZUL(np.clip(T_/.006, 0, 1)))
    lz('key', '#ffe0bc', 110, (-1.7, 9.4, 2.2), .4); so('key', 'nina'); lz('tras', '#ffb060', 300, (1.8, 14.6, 3.2), .5); seco('tras')
    cam_(t, (0, (-.98, 7.70, .70), (-.62, 12.2, 1.05), 23, -.03), (1.7, (-.94, 7.80, .74), (-.60, 11.6, .95), 24, -.02), (3.3, (-.88, 7.95, .80), (-.58, 11.2, .90), 26, .0), mao_=.9); return dict(foco=NI)
# ---------- 9: o conserto ----------
def FI(): return uma('fita', lambda: (lambda f: [PROP.setdefault('FX%d' % i, o) for i, o in enumerate(f)])(pc.fita()))
P9 = V((-.95, 10.15, 0)); CAI = 3.46; LK = lambda x, y, z: P9+V((-x, -y, z))   # ela olha para o portão: x dela é -x do mundo
def cabo9(t): # (base da vassoura, direção) no mundo
    u = A.e(t, 2.46, 2.86); an = A.e(t, 2.40, 2.52)*(1-u); B = LK(-.58, -.42, .16-.06*an).lerp(LK(.30, -.34, .52), u); d = V((-.72, .02, .69)).lerp(V((-.03, .05, 1.)), u).normalized(); m = .012*math.sin(t*2.1)*u; return B+V((0, 0, m)), d
def _conserta():
    a = Ator(NI, tuple(P9), PI, quadril=(0, .10, .46), inclina=.34, maoE=(-.14, -.42, .60), maoD=(.36, -.44, 1.04), dedosE=.95, dedosD=.8, cotE=(-1, .3, -.3), cotD=(1, .3, -.2), peE=(-.17, -.16, 0), peD=(.17, .34, .02), queixo=.08, olhar=.28, cabeca=.06); a.folego = 1.4
    a.em(.62, olhar=.10, queixo=-.02, inclina=.18).em(.95, queixo=-.16, cabeca=-.10).em(1.05, queixo=.04, cabeca=.10).em(1.22, inclina=.36, olhar=.28, queixo=.10, cabeca=.0).em(1.82, inclina=.22, olhar=.10, torce=.10).em(2.05, torce=-.16, cabeca=.08).em(2.30, torce=.14, cabeca=-.08).em(2.44, quadril=(0, .12, .38), inclina=.42, torce=0., olhar=0., queixo=.10)
    a.em(2.74, quadril=(.03, 0, .885), inclina=-.10, torce=-.10, queixo=-.10, olhar=.0, cabeca=-.06).em(3.30, quadril=(.03, 0, .88), cabeca=-.09).em(CAI+.10, queixo=-.26, olhar=-.20, cabeca=.0, inclina=-.06).em(CAI+.50, queixo=.24, olhar=-.10, inclina=.10).em(CAI+.70, queixo=.10, quadril=(.02, .04, .85)).em(CAI+.95, olhar=.22, cabeca=.08, queixo=.12, inclina=.16).em(CAI+1.25, olhar=-.22, cabeca=-.08).em(CAI+1.55, olhar=.10, cabeca=.06).em(5.6, olhar=.0)
    a.passo('D', 2.52, 2.74, (P9.x-.17, P9.y+.05), PI-.25, .12).passo('E', 2.66, 2.84, (P9.x+.15, P9.y+.02), PI+.22, .05); a.pisca(1.10, 2.36, CAI+.62)
    a.cara(-1, boca='traco', sobr=.35, sobry=-.1, olho=.85, px=.3, py=-.25).cara(.62, boca='dentes', sobr=.5, sobry=-.1, olho=.75).cara(1.0, boca='sorriso', sobr=.3, olho=.85).cara(1.22, boca='traco', sobr=.35, olho=.85, px=.3, py=-.2).cara(1.82, boca='dentes', sobr=.55, sobry=-.15, olho=.6).cara(2.44, boca='traco', sobr=.3, olho=.8).cara(2.62, boca='riso', sobr=.25, sobry=.15, olho=.98).cara(CAI+.04, boca='traco', sobr=-.1, sobry=.3, olho=1.05, py=.35).cara(CAI+.40, boca='o', sobr=-.4, sobry=.5, olho=1.18, py=-.3); return a.roda(5.7)
def queda(t, p0, v0, chao): # solta, cai, quica uma vez
    g = 9.8; tq = (v0.z+math.sqrt(v0.z**2+2*g*max(.001, p0.z-chao)))/g
    if t < tq: return p0+v0*t-V((0, 0, .5*g*t*t)), t
    d = t-tq; vq = .24*(g*tq-v0.z); td = 2*vq/g; q = p0+V((v0.x, v0.y, 0))*(tq+min(d, td)*.6); q.z = chao+max(0, vq*d-.5*g*d*d) if d < td else chao; return q, tq
def p_conserto(t):
    salao(0.); portao_(0.); a = uma('ak', _conserta); B, d = cabo9(t); at_ = lambda s_: B+d*s_; J = 1.33; solta = max(0, t-CAI); sg = B.copy()
    def g_(t_, at, q, pos, gi):
        R = gesto.Rz(-gi); L_ = lambda w: R@(w-pos); e1, e2 = d.orthogonal().normalized(), None; e2 = d.cross(e1); vo = t*2*PI*3.1; up = A.e(t, 2.46, 2.86)
        E = at_(mix(.62, .52, up)); D = at_(J)+(e1*math.cos(vo)+e2*math.sin(vo))*.085
        if t >= .62: k = A.e(t, .66, .92); D = at_(J).lerp(LK(.52, -.40, 1.24), k)-V((0, 0, .05*A.e(t, .94, 1.02)))
        if t >= 1.22: k = A.e(t, 1.24, 1.50); D = LK(.62, -.52, 1.34).lerp(at_(J+.10)+e1*.03, k)
        if t >= 1.82: tw = math.sin((t-1.82)*2*PI*2.1); D = at_(J-.10)+e1*.02*tw; E = at_(.62)-e1*.02*tw
        if t >= 2.40: D = at_(mix(J-.10, .98, A.e(t, 2.42, 2.7)))
        q['maoE'], q['maoD'] = tuple(L_(E)), tuple(L_(D)); return {}
    a.guia = g_; a.pose(t, dict(boca=bcv('e_nao', t, CAI+.72, 'o')) if t > CAI+.7 else None); bota(VA, B, B+d, .3)
    FX, RL, TR = FI(); cr = A.e(t, .02, .60); o0 = at_(J-.08); pc.some(FX, False); FX.location = o0; FX.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); FX.scale = (1, 1, .03+.15*cr); m = NI.maos[1][0].matrix_world@V((0, 0, .085))
    if t < 1.2:
        pc.some(RL, False); RL.location = m; RL.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
        if t < 1.02: h = NI.cb.matrix_world@V((0, 0, 0)); p0 = at_(J) if t < .62 else NI.raiz.matrix_world.inverted() and (NI.cb.matrix_world.translation+V((0, .20, -.055))); q = m; pc.some(TR, False); TR.location = p0; zt = (q-p0).normalized(); xt = zt.cross(V((0, 1, .1))).normalized(); TR.rotation_euler = Matrix((xt, zt.cross(xt), zt)).transposed().to_euler(); TR.scale = (1, 1, (q-p0).length*(1 if t < .95 else max(.05, 1-(t-.95)*14)))
    cx = d.orthogonal().normalized(); S0 = at_(J+.10)
    if solta <= 0: tr = .02*math.sin(t*60)*A.e(t, CAI-.16, CAI); w = V((d+cx*tr)).normalized(); bota(MEIA, S0, S0+w, .4)
    else:
        S1 = uma('s9', lambda: (cabo9(CAI)[0]+cabo9(CAI)[1]*(J+.10), cabo9(CAI)[1].copy())); p0, d0 = S1; gi = 1.9*A.e(solta, 0, .22); p, tq = queda(max(0, solta-.16), p0, V((-.75, .30, .1)), .03); an = gi+max(0, min(solta-.16, tq))*5.; an = min(an, PI/2+.0) if solta-.16 >= tq else an; w = V((-math.sin(an), .22*min(1, solta*3), math.cos(an))); w = w if solta-.16 < tq else V((-1, .22, .0)); bota(MEIA, p, p+w.normalized(), .4)
    C1_, C2_ = PROP['C1'], PROP['C2']
    if t >= 1.22:
        for i, (C_, l) in enumerate(((C1_, 1), (C2_, -1))):
            k = A.e(t, 1.24, 1.50) if i == 0 else 1.; j0 = at_(J+.02)+cx*l*.022
            if i == 1 and t < 1.82: continue
            if solta <= 0: p, w = (m-V((0, 0, .02)) if k < 1 and i == 0 else j0), (d+cx*l*.42).normalized()
            else: q0 = uma('c9%d' % i, lambda: cabo9(CAI)[0]+cabo9(CAI)[1]*(J+.02)+cx*l*.022); p, tq = queda(max(0, solta-.05-.10*i), q0, V(((-.10, -.38)[i], (.20, .55)[i], .3)), (.10, .03)[i]); s_ = min(1, solta*2.4); w = V((math.sin(s_*7+i), .3*s_, math.cos(s_*7+i))) if max(0, solta-.05-.10*i) < tq else V((.9, .4*(1-2*i), .08))
            bota(C_, p, p+w.normalized(), 0)
    az = math.exp(-abs(t-1.52)*9)*(1.22 < t < 1.82); lz('caco_l', '#58c4ff', 8*az+2.5*(t > 1.22), tuple(at_(J+.12)+V((.05, .10, .05))) if solta <= 0 else (P9.x-.3, P9.y+.5, .25), .08); seco('caco_l'); P, Ve, T_, C = faisca(t, uma('k9', lambda: jorro(60, tuple(cabo9(1.5)[0]+cabo9(1.5)[1]*(J+.1)), 1.0, 1.2, 1.50, .03, .006, .5, 5))); uma('Bk', lambda: Brasas('brasa_k', 60, 5.)).poe(P, Ve, T_, AZUL(np.clip(T_/.006, 0, 1)))
    f = A.e(t, CAI+.1, 5.5); DG.pose(**{**MORTO, 'some': .80*f}); DG.mostra(True); DG.val['viva'].default_value = 1.6*A.e(t, 3.3, 4.6); lz('acorda', '#ff7a30', 700*A.e(t, 3.5, 5.0), (.2, 2.6, 1.4), .7); seco('acorda'); z = uma('s9b', _solto_9); u = np.clip((t-CAI-z['n'])/z['vida'], 0, 1); k_ = np.where((u > 0) & (u < 1), np.sin(PI*u)**.5, 0.); Pz = z['p']+z['v']*(u*z['vida'])[:, None]; Pz[:, 0] += .18*np.sin(u*6+z['f']); uma('B9', lambda: Brasas('brasa_9', len(u), 5.)).poe(Pz, z['v'], z['tam']*k_, QUENTE(np.clip(k_, 0, 1)))
    lz('key', '#ffe0bc', 120, (-2.6, 12.4, 2.3), .4); so('key', 'nina'); lz('chao9', '#ffcf9a', 130, (.9, 11.6, 2.6), .5); lz('tras', '#ffb060', 300, (1.2, 7.2, 3.2), .5); seco('tras')
    H = LK(0, -.05, 1.02)
    if t < .62: c = LK(.36, -.45, 1.04); cam_(t, (0, tuple(c+V((.35, 1.20, .22))), tuple(c), 38, .04), (.62, tuple(c+V((.30, 1.05, .20))), tuple(c), 40, .02), mao_=1.2)
    elif t < 1.22: cam_(t, (.62, tuple(H+V((-.10, 1.45, .06))), tuple(H+V((-.14, 0, .03))), 33, -.03), (1.22, tuple(H+V((-.12, 1.36, .05))), tuple(H+V((-.14, 0, .03))), 34, -.03), mao_=1.2)
    elif t < 1.82: c = LK(.40, -.46, 1.12); cam_(t, (1.22, tuple(c+V((-.55, 1.10, .30))), tuple(c), 36, -.04), (1.82, tuple(c+V((-.48, .98, .28))), tuple(c), 39, -.02), mao_=1.2)
    elif t < 2.40: cam_(t, (1.82, tuple(H+V((.30, 1.75, -.10))), tuple(H+V((-.06, 0, -.10))), 28, .05), (2.40, tuple(H+V((.26, 1.62, -.10))), tuple(H+V((-.06, 0, -.10))), 29, .04), mao_=1.4)
    else: cam_(t, (2.40, (-1.12, 12.60, .40), (-1.02, 10.1, 1.10), 20, .02), (2.9, (-1.12, 12.55, .36), (-1.02, 10.1, 1.40), 19.5, -.01), (CAI, (-1.11, 12.45, .38), (-1.02, 10.1, 1.40), 20, -.01), (CAI+.6, (-1.10, 12.40, .60), (-1.02, 10.1, 1.02), 20.5, .0), (5.6, (-1.06, 12.10, .74), (-.96, 9.8, 1.06), 21.5, .0), mao_=1.)
    return dict(foco=NI)
def _solto_9(n=900): g = np.random.default_rng(19); return dict(p=np.stack([g.normal(0, 1.7, n), g.uniform(-3.5, 5., n), g.uniform(.2, 1.9, n)], 1), v=np.stack([g.normal(0, .15, n), g.normal(.1, .2, n), g.uniform(.35, 1.4, n)], 1), n=g.uniform(0, 1.6, n)**1., vida=g.uniform(.7, 1.6, n), tam=g.uniform(.004, .014, n), f=g.uniform(0, 6, n))
DUR_ = dict(boca=6.2, bicho=4.6, balde=2.4, espada=4.1, cel=3.3, portao=3.1, olha=1.5, ninguem=4.1, clang=2.2, viu=2.5, grade=4.5, saco=3.3, conserto=5.5)
# as peças no chão, onde caíram no conserto: valem até a cena em que elas se juntam
PEC = dict(MEIA=(V((-1.92, 10.98, .03)), V((-1, .22, 0))), C1=(V((-1.36, 10.90, .05)), V((.75, .62, .06))), C2=(V((-1.62, 11.28, .05)), V((.80, -.50, .05))))
def pecas_chao(t=0., k=0.):
    for n, (p, d) in PEC.items(): j = V((.006*math.sin(t*61+p.x*9), .006*math.sin(t*53+p.y*7), .010*abs(math.sin(t*47+p.x*5))))*k; bota(MEIA if n == 'MEIA' else PROP[n], p+j, p+j+d.normalized(), .4 if n == 'MEIA' else 0)
# ---------- 14: patina no sabão ----------
PISA, TOMBO = .92, 1.40
def _patina_nina():
    a = Ator(NI, (-.92, 10.66, 0), PI-.20, quadril=(.055, 0, .855), inclina=.02, torce=-.15, queixo=-.04, cabeca=.12, maoE=(-.23, -.05, 1.00), punhoE=(.3, 0), dedosE=.9, maoD=(.40, -.20, 1.01), dedosD=.95, peE=(-.18, .02, 0), peD=(.15, .10, 0)); a.folego = 1.1
    a.em(TOMBO-.02, quadril=(.055, 0, .855)).em(TOMBO+.03, lugar=(-.92, 10.66, .0), queixo=.16).em(TOMBO+.12, lugar=(-.92, 10.68, .085), queixo=-.10, inclina=-.05, maoE=(-.32, -.06, 1.06)).em(TOMBO+.27, lugar=(-.92, 10.68, 0), quadril=(.05, 0, .80), queixo=.12).em(TOMBO+.50, quadril=(.05, 0, .86), queixo=.0).em(2.45, olhar=-.02).em(2.72, olhar=-.50, cabeca=.05, queixo=.06, torce=-.24)
    a.em(TOMBO+.04, solto=0.).em(TOMBO+.10, solto=.55).em(TOMBO+.25, solto=0.); a.cara(-1, boca='sorriso', sobr=.30, olho=.62).cara(.2, boca='sorriso', sobr=.25, sobry=.1, olho=.12).cara(TOMBO+.02, boca='traco', sobr=-.2, sobry=.5, olho=1.12).cara(TOMBO+.55, boca='traco', sobr=.2, sobry=.2, olho=.75, px=.3).cara(2.6, boca='sorriso', sobr=.28, olho=.8, px=.35); return a.roda(3.2)
def _patina_fera():
    C = mais(POSE['chega'], queixo=(.55, 0, 0)); ESP_ = dict(braE=(-1.15, .75, 0), braD=(-1.25, -.65, 0), antE=(-.25, 0, 0), antD=(-.15, 0, 0)); ch = dict(p0=(1.05, 0, 0), p1=(.35, 0, .05), p2=(-.15, 0, .05), p3=(-.45, 0, .05), cab=(-1.65, 0, .05), queixo=(.12, 0, 0), c0=(.20, 0, 0), c1=(.16, 0, 0), r0=(.40, 0, -.3), r3=(.25, 0, .35), r6=(.30, 0, .5))
    f = Fera(DG, (.35, .4, 0), PI-.05, **C); f.K['corre'] = [(-9., VT_(.95)), (PISA, VT_(.95)), (PISA+.22, VT_(.35)), (TOMBO, VT_(.0))]; f.K['bate'] = [(-9., VT_((.45, 12.))), (PISA, VT_((.55, 14.))), (PISA+.25, VT_((1., 30.))), (TOMBO+.10, VT_((.85, 18.))), (2.2, VT_((.55, 10.))), (3., VT_((.35, 8.)))]
    f.em(0, pos=(.35, .6, 0)).em(PISA, pos=(.10, 4.9, 0), giro=PI+.02).em(PISA+.16, pos=(.02, 5.35, .10), giro=PI+.10, **mais(C, **ESP_, p0=(-.45, 0, 0), p1=(-.25, 0, 0), cab=(-.35, 0, .2), queixo=(.35, 0, 0))).em(TOMBO, pos=(-.02, 6.0, -1.02), giro=PI+.16, **{**ch, **ESP_}).em(TOMBO+.16, pos=(-.04, 6.25, -.86), **{**ch, **ESP_, 'cab': (-1.95, 0, .05), 'queixo': (.55, 0, 0)}).em(TOMBO+.40, pos=(-.06, 6.55, -1.04), giro=PI+.10, **{**ch, **ESP_}).em(2.25, pos=(-.08, 6.78, -1.04), giro=PI+.08, **{**ch, **ESP_}).em(3.0, **{**ch, **ESP_, 'cab': (-1.60, .06, .02), 'queixo': (.20, 0, 0)})
    f.K['olhos'] = [(-9., VT_(1.)), (2.35, VT_(1.)), (2.45, VT_(.15)), (2.58, VT_(1.))]; f.empurra(TOMBO, c0=(1.6, 0, 0), p2=(-2.4, 0, 0), r3=(3., 0, 0), r6=(4., 0, 0)); return f.roda(3.2)
def p_patina(t):
    a, f = uma('pa', _patina_nina), uma('pf', _patina_fera); breu(1., lambda y: 0.); f.pose(t, mist=('Run', (t*25) % 15, float(f.em_t(t)['corre'][0]))); DG.mostra(True); DG.val['viva'].default_value = .55-.20*A.e(t, TOMBO, 2.4); a.pose(t); vara_na_mao(NI, 'D', (math.sin(.06), 0, math.cos(.06)), .5); pecas_chao(t, .4*(t > TOMBO)*math.exp(-(t-TOMBO)*4) if t > TOMBO else 0); d = t-TOMBO; im = math.exp(-max(0, d)/.14)*(d > 0); nz = DG.ponta('queixo', (0, .8, -.2))
    poe_rastro('gota_e', 9., uma('rd2', lambda: rastro(1700, np.interp(np.linspace(-.6, .62, 60), (0, .30, .62), (-.70, -.80, -.92)), np.interp(np.linspace(-.6, .62, 60), (-.6, -.25, 0, .30, .62), (6.6, 7.9, 8.9, 10.0, 10.62)), np.linspace(-.6, .62, 60)))); poe_rastro('gota_c', 9., uma('rc2', lambda: rastro(1500, [-.12]*60, np.linspace(1.2, 6.6, 60), np.linspace(0, 1, 60))))
    def onda9(n=1500): g = np.random.default_rng(41); nas = np.sort(g.uniform(PISA+.02, 2.2, n)); y0 = np.interp(nas, (PISA, TOMBO, TOMBO+.4, 2.25), (7.6, 9.2, 9.9, 10.25)); l = g.choice([-1, 1], n); return dict(p=np.stack([-.05+l*g.uniform(.15, .75, n), y0-g.uniform(0, .8, n), np.full(n, .04)], 1), v=np.stack([l*g.uniform(.5, 4.2, n), g.uniform(-.6, 2.4, n), g.uniform(.6, 4.4, n)], 1), n=nas, vida=g.uniform(.4, 1.0, n), tam=g.uniform(.004, .018, n))
    P, Ve, T_, _ = faisca(t, uma('on9', onda9)); uma('Bo9', lambda: Espuma('gota_o9', 1500)).poe(P, T_*.9, Ve); uma('Bp9', lambda: Bafo('po_p9', 60)).poe(*poeira(t, uma('pz9', lambda: esparrama(60, (0, 8.4, 0), 1.0, 4.6, 1.2, .08, .55, 1.5, .15, 17, TOMBO)))); uma('B2', lambda: Brasas('brasa_b', 520, 3.4)).poe(*soltas(t+12)); uma('Pp9', lambda: Pedras('entulho_p9', 40, (0, 8.6, .02), .8, 2.6, 3.0, .10)).poe(d)
    lz('en1', '#ff8432', 170, (1.9, 7.6, 1.8), .6); lz('contra', '#ff9a50', 120, (-2.2, 8.4, 1.8), .5); lz('frio', '#9cc4f4', 560, (1.8, 13.2, 3.4), .9); lz('rosto', '#ffe0c0', 190, (-1.9, 12.8, 1.9), .4); so('rosto', 'nina'); lz('cara_f', '#ffc890', 420, tuple(nz+V((1.3, 1.6, 1.2))), .35); so('cara_f', 'dragao'); seco('en1', 'contra')
    cam_(t, (0, (.02, 14.10, .60), (-.36, 9.4, 1.28), 19, .01), (PISA, (.04, 13.90, .56), (-.36, 9.4, 1.20), 19.5, -.02), (TOMBO, (.06, 13.75, .50), (-.38, 9.6, 1.02), 20, .04), (2.2, (.04, 13.45, .95), (-.44, 9.8, .84), 21, .0), (3.1, (.0, 13.20, 1.15), (-.46, 9.8, .78), 22, .0), mao_=1.2, treme=.005+.10*im); return dict(foco=NI)
DUR_['patina'] = 3.0
# ---------- 15: lixo + lixo ----------
JUNTA = 1.62; PJ = V((-1.62, 10.45, 0))
def _junta():
    a = Ator(NI, (-1.10, 10.62, 0), PI+.55, quadril=(.02, 0, .86), inclina=.10, queixo=.22, olhar=.12, maoE=(-.12, -.34, 1.02), maoD=(.22, -.30, 1.10), dedosE=.95, dedosD=.95, cotE=(-1, .3, -.4), cotD=(1, .3, -.2), peE=(-.15, .06, 0), peD=(.16, -.10, 0)); a.folego = 1.5
    a.em(.34, queixo=.26, cabeca=.06, inclina=.14).em(.62, inclina=-.16, quadril=(0, .06, .84), queixo=.10, maoE=(-.10, -.34, 1.34), maoD=(.18, -.30, 1.50), torce=.10).em(.86, lugar=(-1.40, 10.40, 0), vira=PI+.20, inclina=.55, quadril=(0, .10, .60), queixo=-.05, maoE=(.12, -.42, .62), maoD=(.27, -.42, .90), torce=-.12).em(1.30, queixo=-.10, olhar=0.).em(1.52, quadril=(0, .12, .52), inclina=.60, queixo=-.10, maoE=(.14, -.42, .46), maoD=(.30, -.42, .74))
    a.em(JUNTA+.04, solto=0.).em(JUNTA+.16, lugar=(-1.50, 10.36, 0), quadril=(0, .02, .90), inclina=-.26, queixo=-.30, maoE=(-.40, -.14, 1.06), dedosE=.2, maoD=(.34, -.30, 1.36)).em(JUNTA+.62, vira=PI+.10, quadril=(.04, 0, .87), inclina=-.06, queixo=-.12, olhar=.10, maoE=(-.30, -.10, .96), dedosE=.95, maoD=(.40, -.24, 1.42), torce=-.15).em(3.1, maoD=(.40, -.25, 1.43), cabeca=-.06, queixo=-.08)
    a.passo('D', .66, .84, (-1.60, 10.22), PI-.05, .10).passo('E', .74, .92, (-1.20, 10.50), PI+.45, .08).passo('D', JUNTA+.02, JUNTA+.20, (-1.72, 10.34), PI-.25, .10).passo('E', JUNTA+.10, JUNTA+.30, (-1.32, 10.40), PI+.30, .07); a.empurra(JUNTA, inclina=-3.0, queixo=-2.); a.pisca(.50, JUNTA+.75)
    a.cara(-1, boca='traco', sobr=-.1, sobry=.3, olho=1.05, px=.2, py=-.35).cara(.50, boca='dentes', sobr=.5, olho=.8).cara(1.0, boca='o', sobr=-.3, sobry=.5, olho=1.2, py=-.35).cara(JUNTA, boca='o', sobr=-.4, sobry=.6, olho=1.25, py=.2).cara(JUNTA+.62, boca='sorriso', sobr=.35, olho=.9).cara(2.55, boca='riso', sobr=.40, olho=.92); return a.roda(3.4)
def _anel(): # onda de choque rente ao chão
    s_ = No('gota_anel'); at = s_.n('ShaderNodeAttribute', attribute_name='forca').outputs['Fac']; n1 = s_.n('ShaderNodeTexNoise', {'Vector': s_.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 6., 'Detail': 4.}).outputs[0]; k = s_.conta('MULTIPLY', at, s_.n('ShaderNodeMapRange', {0: n1, 1: .35, 2: .60}).outputs[0]); m = s_.fim(s_.n('ShaderNodeMixShader', {0: k, 1: s_.n('ShaderNodeBsdfTransparent').outputs[0], 2: s_.n('ShaderNodeEmission', {0: srgb('#58b8ff'), 1: 1.5}).outputs[0]}).outputs[0]); m.cycles.emission_sampling = 'NONE'
    na, nr = 96, 14; F = [(i*na+j, i*na+(j+1) % na, (i+1)*na+(j+1) % na, (i+1)*na+j) for i in range(nr-1) for j in range(na)]; me = bpy.data.meshes.new('gota_anel'); me.from_pydata([(0, 0, 0)]*(na*nr), [], F); me.materials.append(m); a = me.attributes.new('forca', 'FLOAT', 'POINT'); o = bpy.data.objects.new('gota_anel', me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; return o, me, na, nr
def anel(c, R, larg, alto, f):
    o, me, na, nr = uma('anel', _anel); o.hide_render = f < .02
    if f < .02: return
    a = np.linspace(0, 2*PI, na, endpoint=False); u = np.linspace(0, 1, nr); A_, U = np.meshgrid(a, u); r_ = R-larg+larg*U; z = .03+alto*np.sin(PI*U**2.2)*(1+.35*np.sin(A_*7)+.2*np.sin(A_*17)); me.vertices.foreach_set('co', np.stack([c[0]+np.cos(A_)*r_, c[1]+np.sin(A_)*r_, z], -1).astype(np.float32).ravel()); me.attributes['forca'].data.foreach_set('value', (f*U**2.5*(1-np.clip((U-.93)/.07, 0, 1)*.6)).astype(np.float32).ravel()); me.update()
def _raio9(n=9): # fios de eletricidade entre dois pontos: tubo fino que se refaz a cada 2 quadros
    s_ = No('gota_raio'); m = s_.fim(s_.n('ShaderNodeEmission', {0: srgb('#5cc0ff'), 1: 5.}).outputs[0]); m.cycles.emission_sampling = 'NONE'; K, nv = 15, 4; F = [(b*K*nv+i*nv+j, b*K*nv+i*nv+(j+1) % nv, b*K*nv+(i+1)*nv+(j+1) % nv, b*K*nv+(i+1)*nv+j) for b in range(n) for i in range(K-1) for j in range(nv)]; me = bpy.data.meshes.new('gota_raio'); me.from_pydata([(0, 0, 0)]*(n*K*nv), [], F); me.materials.append(m); o = bpy.data.objects.new('gota_raio', me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; return o, me, n, K, nv
def raios9(t, pares, gros=.006, solto=.16):
    """pares = [(de, para, força)]; até 9 por quadro"""
    o, me, n, K, nv = uma('raio9', _raio9); o.hide_render = not pares; X = np.zeros((n, K, nv, 3)); X[..., 2] = -50
    for b, (p, q, f) in enumerate(pares[:n]):
        g = np.random.default_rng(int(t*15)*31+b*7); p, q = np.array(p), np.array(q); d = q-p; L_ = np.linalg.norm(d)+1e-6; e1 = np.cross(d/L_, (.3, .8, .5)); e1 /= np.linalg.norm(e1); e2 = np.cross(d/L_, e1); u = np.linspace(0, 1, K); w = np.zeros((K, 2))
        for o_, am in ((3, 1.), (6, .5), (14, .28)): w += am*np.stack([np.interp(u, np.linspace(0, 1, o_+1), g.normal(0, 1, o_+1)) for _ in 'ab'], 1)
        w *= (np.sin(PI*u)**.6)[:, None]*solto*L_; c = p[None]+d[None]*u[:, None]+e1[None]*w[:, :1]+e2[None]*w[:, 1:]; r_ = gros*f*(.35+.65*np.sin(PI*u)**.5)
        for j in range(nv): an = j*2*PI/nv; X[b, :, j] = c+(e1*math.cos(an)+e2*math.sin(an))[None]*r_[:, None]
    me.vertices.foreach_set('co', X.astype(np.float32).ravel()); me.update()
def lendaria_(h, c, d, u=.45):
    d = (h.raiz.matrix_world.to_3x3()@V(d)).normalized(); g_ = h.maos['ED'.index(c)][0].matrix_world@V((0, 0, .062)); bota(LE, g_-d*1.42*u, g_-d*(1.42*u-1.)); return g_-d*1.42*u, d
def azul_(p, f, r=.10): lz('azul', '#48c0ff', 60*f, tuple(p), r); lz('azul2', '#6fd0ff', 22*f, tuple(V(p)+V((.1, .5, .5))), .3); seco('azul', 'azul2')
def p_junta(t):
    a, f = uma('ja', _junta), uma('pf', _patina_fera); breu(1., lambda y: 0.); T = t-JUNTA; f.pose(3.0+t*.15); DG.mostra(True); DG.val['viva'].default_value = .30; a.pose(t); w = A.e(t, .60, .86); g = A.e(t, 1.0, JUNTA)**1.6
    if T < 0:
        q = a.em_t(t); mE, mD = [NI.maos[i][0].matrix_world@V((0, 0, .062)) for i in (0, 1)]; d = (mD-mE); d.z = max(d.z, .10); d = d.normalized().lerp(V((.03, .04, 1.)), A.e(t, .55, .86)).normalized(); B = mD-d*.80; B.z = max(B.z, .03) if t > .84 else B.z; bota(VA, B, B+d)
        for i, (n, (p, e_)) in enumerate(PEC.items()):
            an = 2.1*i+g*9.; ra = (V((p.x, p.y, 0))-V((B.x, B.y, 0))).length*(1-g)+.05*g; a0 = math.atan2(p.y-B.y, p.x-B.x); z = p.z+(.38+.10*i)*g+.05*math.sin(t*31+i)*(t > .2)*(.15+g); P_ = V((B.x+math.cos(a0+g*9)*ra, B.y+math.sin(a0+g*9)*ra, z)); dd = V(e_).normalized().lerp(V((.05*math.cos(an), .05*math.sin(an), 1)), g).normalized(); tr = .006*math.sin(t*63+i)*A.e(t, .05, .3); P_.x += tr; bota(MEIA if n == 'MEIA' else PROP[n], P_, P_+dd, an)
        c = V((B.x, B.y, .25)); azul_(c, (.10+.10*math.sin(t*40)**2)*A.e(t, .05, .4)+.9*g, .08); ps = [(PEC[k][0]+V((0, 0, .05)), PEC[j][0]+V((0, 0, .05)), .7) for k, j in (('C1', 'C2'), ('C2', 'MEIA'))] if .15 < t < 1.0 and math.sin(t*37) > -.2 else []; g_ = np.random.default_rng(int(t*15)); ps += [(tuple(c+V((g_.normal(0, .5)*g, g_.normal(0, .5)*g, g_.uniform(-.2, .8)*g))), tuple(c), 1.) for _ in range(int(7*g))]; raios9(t, ps)
    else:
        im = math.exp(-T/.16); up = A.e(t, JUNTA+.05, JUNTA+.55); base, d = lendaria_(NI, 'D', (-.10*up+.02, -.10, -1.) , .60); azul_(base, 1.1*im+.34+.05*math.sin(t*27), .12); anel((PJ.x, PJ.y+.0), .3+5.2*(1-math.exp(-T*2.6)), 1.1, .13*math.exp(-T*1.2), .85*math.exp(-T*2.4)); g_ = np.random.default_rng(int(t*15)); raios9(t, [(tuple(base+V((g_.normal(0, .12), g_.normal(0, .12), g_.normal(0, .12)))), tuple(base+V((g_.normal(0, .45), g_.normal(0, .45), g_.normal(0, .40)))), .8) for _ in range(3 if T > .5 else 8)], solto=.20)
    n = 700; z = uma('jz', lambda: jorro(n, (PJ.x, PJ.y, .5), 6.5, 6.0, JUNTA, .05, .009, 1.1, 21)); P, Ve, T_, C = faisca(t, z); uma('Bj', lambda: Brasas('brasa_j', n, 2.6)).poe(P, Ve, T_, AZUL(np.clip(T_/.008, 0, 1))); uma('Pj', lambda: Bafo('po_j', 40, '#9ac4e0')).poe(*poeira(t, uma('pj', lambda: esparrama(40, (PJ.x, PJ.y, 0), .4, 4.4, 1.0, .08, .50, 1.3, .14, 23, JUNTA)))); uma('B2', lambda: Brasas('brasa_b', 520, 3.4)).poe(*soltas(t+15))
    im = math.exp(-max(0, T)/.14)*(T > 0); lz('en1', '#ff8432', 130, (1.9, 7.6, 1.8), .6); lz('frio', '#9cc4f4', 420, (1.2, 13.4, 3.4), .9); lz('rosto', '#ffe0c0', 120, (-2.9, 12.6, 1.9), .4); so('rosto', 'nina'); seco('en1')
    cam_(t, (0, (-1.95, 13.25, .34), (-1.42, 10.7, .62), 23, .03), (.80, (-1.93, 13.15, .36), (-1.46, 10.6, .74), 23, .0), (JUNTA, (-1.88, 12.95, .42), (-1.52, 10.5, .84), 24, -.03), (JUNTA+.45, (-1.70, 13.20, .40), (-1.56, 10.4, 1.32), 21, .02), (3.2, (-1.58, 12.80, .50), (-1.58, 10.4, 1.42), 22, .0), mao_=1.1, treme=.004+.02*g*(T < 0)+.09*im); return dict(foco=NI)
DUR_['junta'] = 3.2
# ---------- 16: o bote ----------
def estrela9(p, k, olho): # brilho de propaganda de pasta de dente, de frente para a câmera
    def f():
        s_ = No('gota_estrela'); m = s_.fim(s_.n('ShaderNodeEmission', {0: srgb('#fff8e8'), 1: 7.}).outputs[0]); m.cycles.emission_sampling = 'NONE'; v, F = [(0, 0, 0)], []
        for i in range(8): a = i*PI/4; R_ = (1. if i % 2 == 0 else .42); v += [(math.cos(a)*R_, math.sin(a)*R_, 0), (math.cos(a+PI/8)*.075, math.sin(a+PI/8)*.075, 0)]
        for i in range(16): F.append((0, 1+i, 1+(i+1) % 16))
        o = ce.malha('gota_estrela', v, F, m); o.visible_shadow = False; return o
    o = uma('estrela', f); o.hide_render = k < .02; o.location = p; o.rotation_euler = ((V(olho)-V(p)).to_track_quat('Z', 'Y').to_matrix()@Matrix.Rotation(k*.7, 3, 'Z')).to_euler(); o.scale = (max(.001, .30*k),)*3
CORTE_B = 1.02
def _bote_nina():
    a = Ator(NI, (-1.00, 11.25, 0), .12, quadril=(0, 0, .86), inclina=.06, maoE=(-.26, -.24, 1.02), maoD=(.34, -.30, 1.24), dedosE=.9, dedosD=.95, peE=(-.15, -.06, 0), peD=(.16, .08, 0), queixo=-.10); a.folego = 1.4
    a.em(.45, queixo=-.22, inclina=-.04).em(.80, quadril=(0, .06, .74), inclina=.18, torce=.75, maoD=(.52, .10, 1.10), maoE=(.24, -.24, 1.06)).em(1.0, quadril=(0, .08, .70)); a.passo('D', .60, .80, (-.84, 11.55), .6, .07); a.cara(-1, boca='traco', sobr=.3, olho=1.0).cara(.7, boca='dentes', sobr=.5, olho=.9); return a.roda(1.3)
def _bote_fera():
    ch = dict(p0=(1.05, 0, 0), p1=(.35, 0, .05), p2=(-.15, 0, .05), p3=(-.45, 0, .05), cab=(-1.65, 0, .05), queixo=(.12, 0, 0), c0=(.20, 0, 0), c1=(.16, 0, 0), r0=(.40, 0, -.3), r3=(.25, 0, .35), r6=(.30, 0, .5)); U = mais(POSE['ergue'], braD=(2.27, .11, 1.01), antD=(-.37, 0, 1.2), queixo=(.80, 0, 0), cab=(-.25, 0, 0)); BO_ = mais(POSE['sopro'], queixo=(1.05, 0, 0), cab=(-.35, 0, 0), p0=(-.1, 0, 0), p2=(.15, 0, 0))
    f = Fera(DG, (-.08, 6.78, -1.04), PI+.08, **ch); f.K['bate'] = [(-9., VT_((.45, 12.))), (.12, VT_((.6, 10.))), (.45, VT_((1., 14.))), (.75, VT_((1., 28.))), (1.1, VT_((.9, 34.)))]
    f.em(.02, **ch).em(.40, pos=(-.10, 6.0, .0), giro=PI+.12, **U).em(.62, pos=(-.12, 5.7, .05), giro=PI+.16, **U).em(.92, pos=(-.25, 7.6, .10), giro=PI+.20, **BO_).em(1.2, pos=(-.30, 8.2, .10), giro=PI+.20, **BO_); return f.roda(1.4)
def _encara(): # a mesma câmera da cena 1, dentro da boca: agora a boca é que vem
    a = Ator(NI, (.05, 6.75, 0), .10, quadril=(0, .07, .74), inclina=.16, torce=.80, queixo=-.06, olhar=-.55, maoE=(.26, -.20, 1.08), maoD=(.44, .04, 1.22), dedosE=.95, dedosD=.95, cotE=(-1, .2, -.4), cotD=(1, .3, .1), peE=(-.24, -.20, 0), peD=(.22, .22, 0)); a.folego = 1.5
    a.em(CORTE_B+.55, quadril=(0, .10, .68), torce=.98, inclina=.20).em(CORTE_B+.86, quadril=(0, .02, .74), torce=.40, inclina=.26); a.cara(-1, boca='dentes', sobr=.55, sobry=-.1, olho=.92); return a.roda(2.3)
def p_bote(t):
    breu(1., lambda y: 0.); uma('B2', lambda: Brasas('brasa_b', 520, 3.4)).poe(*soltas(t+18)); lz('frio', '#9cc4f4', 420, (1.2, 13.4, 3.4), .9)
    if t < CORTE_B:
        a, f = uma('oa', _bote_nina), uma('of', _bote_fera); f.pose(t); DG.mostra(True); DG.val['viva'].default_value = .35+.7*A.e(t, .1, .6); a.pose(t); w = A.e(t, .55, .82); base, d = lendaria_(NI, 'D', V((-.02, -.10, -1.)).lerp(V((-.42, -.42, -.70)), w), .60); azul_(base, .34, .12); g_ = np.random.default_rng(int(t*15)); raios9(t, [(tuple(base+V((g_.normal(0, .12), g_.normal(0, .12), g_.normal(0, .12)))), tuple(base+V((g_.normal(0, .4), g_.normal(0, .4), g_.normal(0, .35)))), .8) for _ in range(3)], solto=.2)
        go = A.e(t, .15, .5); q = DG.ponta('queixo', (0, .30, .15)); lz('goela', '#ff8a3a', 380*go, tuple(q), .12); lz('en1', '#ff8432', 330, (1.8, 8.6, 2.6), .6); nz = DG.ponta('cab', (0, 0, 0)); lz('cara_f', '#ffc890', 420, tuple(nz+V((1.2, 1.8, .6))), .35); so('cara_f', 'dragao'); seco('en1', 'goela'); lz('rosto', '#9cd4ff', 60, (-1.9, 12.9, 1.9), .4); so('rosto', 'nina')
        cam_(t, (0, (-1.62, 13.35, 1.22), (-.62, 9.6, 1.42), 20, -.02), (.5, (-1.62, 13.30, 1.10), (-.55, 9.4, 1.98), 19, .02), (CORTE_B, (-1.55, 13.05, 1.02), (-.62, 9.6, 1.70), 18, .05), mao_=1.6, treme=.006+.035*A.e(t, .25, .5)); return dict(foco=NI)
    T = t-CORTE_B; av = V((0, 1.2*A.e(T, -.10, 1.05), 0)); B = BO(); B.mostra(True, av.y); B.limpa(1.); a = uma('ob', _encara); a.pose(t); y = a.em_t(t); lan = y['torce'][0]; base, d = lendaria_(NI, 'D', (-.42, -.42, -.70), .60); azul_(base, .55, .12); g_ = np.random.default_rng(int(t*15)); raios9(t, [(tuple(base+V((g_.normal(0, .12), g_.normal(0, .12), g_.normal(0, .12)))), tuple(base+V((g_.normal(0, .4), g_.normal(0, .4), g_.normal(0, .35)))), .8) for _ in range(4)], solto=.2)
    olho = V((.02, 3.05, 1.16))+av; dt = B.dente['cima', 6]; p = V(dt[0]).lerp(V(dt[1]), .42)+V((-.06, -.20, .0))+av; k = max(0, 1-abs(T-.36)/.30)**.7 if T > .06 else 0; estrela9(p, k, olho); lz('dente', '#fff4e0', 22+30*k, tuple(p+V((-.25, -.35, .1))), .12); so('dente', 'dentes'); lz('dentro', '#ff7a40', 26, tuple(V((.0, 2.4, .9))+av), .35); lz('key', '#8fd0ff', 60, (-.8, 4.7, 1.9), .3); so('key', 'nina'); lz('quente', '#ffb070', 34, (.9, 4.6, .9), .3); so('quente', 'NI'); lz('tras', '#7fb8f0', 220, (1.6, 8.6, 3.0), .4); seco('tras', 'dentro')
    cam_(t, (CORTE_B, tuple(olho), (.03, 6.7, 1.16), 22, -.05), (2.0, tuple(olho+V((.0, .30, .02))), (.03, 6.7, 1.12), 20, .04), mao_=2., treme=.022); return dict(foco=NI)
# ---------- 17: uma varrida ----------
BATEU = .74; SEGURA = .16
def tempo9(t): return t if t < BATEU else max(BATEU, t-SEGURA)   # a pancada segura a imagem por 5 quadros
def _varre():
    a = Ator(NI, (-1.05, 11.00, 0), .05, quadril=(0, .08, .72), inclina=.20, torce=.55, queixo=-.06, maoE=(.16, -.30, .96), maoD=(.42, .04, 1.02), dedosE=.95, dedosD=.95, cotE=(-1, .2, -.4), cotD=(1, .3, .1), peE=(-.18, -.14, 0), peD=(.18, .16, 0)); a.folego = 1.4
    a.em(.26, vira=.55, quadril=(0, .10, .62), inclina=.26, torce=.95, maoD=(.46, .16, .98), maoE=(.22, -.22, .92)).em(.36, vira=.55).em(BATEU-.11, vira=.12-2*PI, torce=-.70, quadril=(0, -.10, .72), inclina=.24, maoD=(.10, -.50, .98), maoE=(-.18, -.42, .92), lugar=(-1.02, 10.72, 0)).em(BATEU+.22, vira=-.30-2*PI, torce=-1.0, quadril=(0, -.12, .60), inclina=.30, maoD=(-.12, -.48, .84), maoE=(-.38, -.30, .80), queixo=-.12).em(1.7, quadril=(0, -.10, .58), queixo=-.14).em(2.4, quadril=(0, -.08, .62))
    a.passo('E', .30, .44, (-1.10, 10.70), -PI*.7, .05).passo('D', .42, .58, (-1.16, 11.10), -PI*1.3, .06).passo('E', .56, .70, (-.80, 10.52), -2*PI+.35, .05).passo('D', .64, .80, (-1.30, 11.12), -2*PI-.5, .05)
    a.cara(-1, boca='dentes', sobr=.55, olho=.92).cara(.30, boca='grito', sobr=.55, olho=.85).cara(BATEU+.45, boca='dentes', sobr=.45, olho=.95).cara(1.6, boca='traco', sobr=.2, olho=1.0); return a.roda(2.7)
def _varre_fera():
    BO_ = mais(POSE['sopro'], queixo=(1.05, 0, 0), cab=(-.35, 0, 0), p0=(-.1, 0, 0), p2=(.15, 0, 0)); K_ = dict(p0=(-.55, 0, .55), p1=(-.35, 0, .55), p2=(-.10, 0, .50), p3=(.10, 0, .40), cab=(.30, .35, .35), queixo=(.25, 0, 0), c0=(-.12, 0, .12), c1=(-.16, 0, .15)); f = Fera(DG, (-.30, 5.2, .10), PI+.12, **BO_); f.K['bate'] = [(-9., VT_((1., 30.))), (BATEU, VT_((.9, 34.))), (BATEU+.3, VT_((1., 14.))), (2.6, VT_((.8, 18.)))]
    f.em(.0, pos=(-.30, 5.3, .10), giro=PI+.12).em(BATEU-.06, pos=(-.36, 6.45, .06), giro=PI+.12, **BO_).em(BATEU, **BO_).em(BATEU+.16, pos=(-.20, 5.9, .05), giro=PI-.10, **K_).em(BATEU+.6, pos=(-.10, 5.6, 0), **K_).em(2.5, pos=(-.10, 5.6, 0), **mais(K_, p0=(.1, 0, -.1), cab=(-.1, 0, 0))); f.empurra(BATEU+.01, p2=(-3., 0, 5.), cab=(-4., 3., 6.), c1=(-1.5, 0, 2.)); return f.roda(2.7)
def _rastro9(): # fita de luz por onde a lâmina passou
    s_ = No('gota_fita'); at = s_.n('ShaderNodeAttribute', attribute_name='forca').outputs['Fac']; m = s_.fim(s_.n('ShaderNodeMixShader', {0: s_.conta('MINIMUM', at, .92), 1: s_.n('ShaderNodeBsdfTransparent').outputs[0], 2: s_.n('ShaderNodeEmission', {0: s_.rampa(at, [(0., srgb('#1c6fd0')), (.5, srgb('#58c0ff')), (1., srgb('#eafaff'))]), 1: 2.4}).outputs[0]}).outputs[0]); m.cycles.emission_sampling = 'NONE'; K, nr = 90, 8; F = [(i*nr+j, i*nr+j+1, (i+1)*nr+j+1, (i+1)*nr+j) for i in range(K-1) for j in range(nr-1)]; me = bpy.data.meshes.new('gota_fita'); me.from_pydata([(0, 0, 0)]*(K*nr), [], F); me.materials.append(m); me.attributes.new('forca', 'FLOAT', 'POINT'); o = bpy.data.objects.new('gota_fita', me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; return o, me, K, nr
def lamina9(a, t): # posição da lâmina no mundo só pela conta do corpo: serve para o rastro sem posar de novo
    y = a.em_t(t); gi, to = float(y['vira'][0]), float(y['torce'][0]); G = gesto.Rz(gi); c = V(y['lugar'])+G@(V(y['quadril'])*1.); m = V(y['lugar'])+G@V(y['maoD']); e = V(y['lugar'])+G@V(y['maoE']); fr = (m-V((c.x, c.y, m.z))); fr.z = 0; fr = fr.normalized(); return m, (fr+V((0, 0, -.18))).normalized()
def p_varrida(t):
    T = tempo9(t); a, f = uma('ra', _varre), uma('rf', _varre_fera); breu(1., lambda y: 0.); f.pose(T); DG.mostra(True); d = T-BATEU; im = math.exp(-max(0, d)/.13)*(t > BATEU); DG.val['viva'].default_value = .9*(1-A.e(T, BATEU, BATEU+.5))+.05; a.pose(T, dict(boca=bcv('e_ha', t, .30, 'dentes', 'grito')) if .30 < t < 1.4 else None)
    m = NI.maos[1][0].matrix_world@V((0, 0, .062)); _, w = lamina9(a, T); base = m+w*.62; bota(LE, base, base-w); azul_(base+w*.1, .40+1.5*im, .14)
    o, me, K, nr = uma('ft', _rastro9); vis = T > .34 and d < .50; o.hide_render = not vis
    if vis:
        ts = np.linspace(max(.30, T-.30), min(T, BATEU+.20), K); X = np.zeros((K, nr, 3)); fo = np.zeros((K, nr))
        for i, x in enumerate(ts):
            mm, ww = lamina9(a, float(x)); mm = mm.lerp(m, 0) if i < K-1 else m
            for j in range(nr): X[i, j] = mm+ww*(.42+.44*j/(nr-1)); fo[i, j] = ((x-ts[0])/max(1e-4, ts[-1]-ts[0]))**1.4*(.25+.75*(j/(nr-1))**1.5)*(1-A.e(d, .12, .5))
        me.vertices.foreach_set('co', X.astype(np.float32).ravel()); me.attributes['forca'].data.foreach_set('value', fo.astype(np.float32).ravel()); me.update()
    pi = uma('pi9', lambda: tuple(lamina9(a, BATEU)[0]+lamina9(a, BATEU)[1]*.80)); n = 1100; P, Ve, T_, C = faisca(T+.045*(t > BATEU), uma('rz9', lambda: jorro(n, pi, 7.0, 4.5, BATEU, .04, .010, 1.0, 27, (0, -2.5, .5)))); k_ = np.clip(T_/.009, 0, 1); C2_ = np.where((np.arange(n) % 3 == 0)[:, None], QUENTE(k_), AZUL(k_)); uma('Br9', lambda: Brasas('brasa_r9', n, 3.2)).poe(P, Ve, T_, C2_); anel((pi[0], pi[1]), .2+6.5*(1-math.exp(-max(0, d)*2.8)), .9, .10*math.exp(-max(0, d)), .9*math.exp(-max(0, d)*2.6)*(d > 0)); uma('Pr9', lambda: Bafo('po_r9', 50, '#a8bccc')).poe(*poeira(T, uma('pr9', lambda: esparrama(50, (pi[0], pi[1]-.3, 0), .5, 5.5, 1.2, .08, .55, 1.5, .15, 29, BATEU)))); g_ = np.random.default_rng(int(t*15)); raios9(t, [(pi, tuple(V(pi)+V((g_.normal(0, .9), g_.normal(-.4, .9), g_.normal(.2, .7)))), 1.3) for _ in range(9)], .008, .2) if t > BATEU and d < .45 else None; uma('B2', lambda: Brasas('brasa_b', 520, 3.4)).poe(*soltas(t+20))
    kb = 1.-A.e(t, BATEU+.05, BATEU+SEGURA) if t >= BATEU else 0; estrela9(V(pi)+V((-.25, .15, .05)), kb, V((-3.15, 11.45, .80))); uma('estrela', lambda: None).scale = (1.25*kb+.001,)*3
    lz('en1', '#ff8432', 300*(1-.6*A.e(T, BATEU, BATEU+.5)), (1.6, 7.4, 2.4), .6); lz('frio', '#9cc4f4', 420, (.8, 13.6, 3.4), .9); lz('rosto', '#ffe0c0', 90, (-3.0, 9.4, 1.8), .4); so('rosto', 'nina'); nz = DG.ponta('cab', (0, 0, 0)); lz('cara_f', '#ffc890', 300, tuple(nz+V((-1.6, .9, .8))), .35); so('cara_f', 'dragao'); seco('en1')
    cam_(t, (0, (-3.05, 12.15, .92), (-.92, 10.3, 1.14), 21, -.03), (.60, (-3.12, 11.70, .84), (-.86, 10.0, 1.18), 20, .02), (BATEU+SEGURA, (-3.15, 11.45, .80), (-.82, 9.7, 1.16), 19.5, .05), (1.5, (-2.95, 12.0, .70), (-.92, 9.9, 1.10), 20, .0), (2.4, (-2.80, 12.25, .72), (-.95, 10.0, 1.05), 21, .0), mao_=1.4, treme=.006+.11*im); return dict(foco=NI)
DUR_.update(bote=2.0, varrida=2.4)
# ---------- 18: vira luz ----------
VIRA = 1.62   # corte: das costas para o rosto dela
def _luz9():
    a = Ator(NI, (-1.02, 10.72, 0), -.25, quadril=(0, -.08, .60), inclina=.28, torce=-.8, queixo=-.10, maoE=(-.38, -.26, .82), maoD=(-.02, -.46, .88), dedosE=.5, dedosD=.95, peE=(-.18, -.16, 0), peD=(.20, .22, 0)); a.folego = 1.8
    a.em(.55, quadril=(0, -.06, .62)).em(1.15, quadril=(0, 0, .86), inclina=.02, torce=0., queixo=-.20, vira=0., maoD=(.36, -.22, 1.04), maoE=(-.27, -.06, .84), lugar=(-1.02, 10.78, 0)).em(1.9, queixo=-.24, cabeca=.05).em(2.10, queixo=-.10, olhar=.22).em(2.34, maoE=(-.02, -.30, 1.40), dedosE=.45, palmaE=.4, inclina=.05).em(2.52, maoE=(.14, -.28, 1.42)).em(2.78, maoE=(-.24, -.16, .98), palmaE=0., olhar=.0, cabeca=-.04, quadril=(0, 0, .845)).em(3.05, queixo=.02, cabeca=.08).em(3.6, cabeca=.10)
    a.passo('E', .70, .95, (-1.17, 10.74), .15, .06).passo('D', .85, 1.12, (-.86, 10.80), -.2, .06); a.pisca(1.72, 2.36, 3.02); a.cara(-1, boca='dentes', sobr=.3, olho=1.).cara(.5, boca='o', sobr=-.3, sobry=.5, olho=1.12).cara(1.3, boca='o', sobr=-.35, sobry=.5, olho=1.15, py=.3).cara(2.15, boca='traco', sobr=-.25, sobry=.3, olho=.95).cara(2.62, boca='traco', sobr=-.1, sobry=.1, olho=.85).cara(3.32, boca='sorriso', sobr=.1, sobry=.15, olho=.80); return a.roda(3.9)
def _pose_fim(): # a fera parada no último instante da varrida
    f = uma('rf', _varre_fera); return f
def _p_corpo(n=5200): # de onde sai cada fagulha: pontos da pele do bicho, em ordem do focinho ao rabo
    _pose_fim().pose(2.24); dg = bpy.context.evaluated_depsgraph_get(); O = []
    for o in DG.m:
        if len(o.data.vertices) < 5000: continue
        ev = o.evaluated_get(dg); me = ev.to_mesh(); a = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', a); M = np.array(ev.matrix_world); O.append(a.reshape(-1, 3)@M[:3, :3].T+M[:3, 3]); ev.to_mesh_clear()
    P = np.concatenate(O); g = np.random.default_rng(33); P = P[g.integers(0, len(P), n)]+g.normal(0, .03, (n, 3)); return P
Y9 = (10.6, -1.6); T9 = (.10, 1.95)   # a frente de luz anda do focinho ao rabo
def frente9(t): return mix(Y9[0], Y9[1], A.lim((t-T9[0])/(T9[1]-T9[0])))
def p_luz(t):
    a = uma('la', _luz9); vol = A.e(t, 2.1, 3.5); breu(1.-.999*vol if vol > .5 else 1., lambda y: A.e(t, 2.2+abs(y-7.5)*.06, 2.9+abs(y-7.5)*.06)); _pose_fim().pose(2.24, olhos=1-A.e(t, .1, .35)); fy = frente9(t); [setattr(v, 'default_value', fy) for v in DG.val['frente']]; [setattr(v, 'default_value', 1.) for v in DG.val['gelo']]; DG.mostra(t < T9[1]+.25); DG.val['viva'].default_value = .05
    a.pose(t, dict(boca=bcv('e_limpo', t, 2.66, 'traco')) if 2.6 < t < 3.45 else None); base, d = lendaria_(NI, 'D', V((.35, .35, -.55)).lerp(V((-.02, -.02, -1.)), A.e(t, .55, 1.1)), .52); azul_(base, .34*(1-.5*vol), .12)
    z = uma('lz9', lambda: (lambda P, g: dict(p=P, n=T9[0]+(Y9[0]-P[:, 1])/(Y9[0]-Y9[1])*(T9[1]-T9[0])+g.uniform(0, .16, len(P)), v=np.stack([g.normal(0, .35, len(P)), g.uniform(.4, 2.6, len(P)), g.uniform(.3, 1.7, len(P))], 1), f=g.uniform(0, 6, (len(P), 2)), vida=g.uniform(1.1, 2.6, len(P)), tam=.0035+.0085*g.random(len(P))**3))(_p_corpo(), np.random.default_rng(34)))
    def on9(t): d_ = np.maximum(t-z['n'], 0)[:, None]; q = z['p']+z['v']*d_+np.stack([.22*np.sin(d_[:, 0]*2.3+z['f'][:, 0]), .0*d_[:, 0], .16*np.sin(d_[:, 0]*3.1+z['f'][:, 1])], 1)*np.minimum(d_, 1); return q
    P = on9(t); Ve = (P-on9(t-1/60))*60; u = np.clip((t-z['n'])/z['vida'], 0, 1); k_ = np.where((u > 0) & (u < 1), np.sin(PI*u**.6)**.7, 0.)*(1-.35*A.e(t, 3., 3.6)); C = AZUL(np.clip(k_, 0, 1)); ou = np.arange(len(k_)) % 3 == 0; C[ou] = QUENTE(np.clip(k_[ou], 0, 1)); uma('Bl9', lambda: Brasas('brasa_l9', len(k_), 3.4)).poe(P, Ve, z['tam']*k_, C)
    g9 = A.e(t, .1, .5)*(1-A.e(t, 1.9, 2.8)); lz('dl', '#8fd4ff', 620*g9, (-.2, min(9.4, fy+.4), 1.9), .7); lz('dl2', '#ffd890', 160*g9, (.6, min(9.0, fy-.4), .9), .5); seco('dl', 'dl2'); lz('frio', '#9cc4f4', mix(360, 60, vol), (.8, 13.6, 3.4), .9); lz('quente', '#ffc890', 210*vol, (1.6, 6.8, 2.8), .5)
    if t < VIRA: lz('rosto', '#a8dcff', 40, (-1.8, 13.0, 1.8), .4); so('rosto', 'nina'); cam_(t, (0, (-1.80, 14.10, 1.02), (-.62, 9.0, 1.58), 19, .0), (1.0, (-1.74, 13.85, 1.14), (-.60, 8.6, 1.70), 19, .0), (VIRA+.1, (-1.70, 13.70, 1.20), (-.58, 8.4, 1.78), 19.5, .0), mao_=.8, treme=.004)
    else: lz('rosto', '#ffe2c0', 60, (.2, 8.6, 1.9), .4); so('rosto', 'nina'); lz('lado', '#8fd4ff', 70*(1-vol), (-2.4, 9.0, 1.5), .4); so('lado', 'NI'); cam_(t, (VIRA, (-.72, 8.30, 1.30), (-.98, 10.8, 1.36), 29, .01), (3.7, (-.78, 8.62, 1.36), (-.98, 10.8, 1.38), 33, .0), mao_=.7)
    return dict(foco=NI)
DUR_['luz'] = 3.7
# ---------- 19: o bicho deixa um poder ----------
"""REGRA DA SÉRIE: todo bicho que a Nina limpa deixa DOIS poderes que têm a ver com ele; ela só fica com um. Aqui: a cabeça de brasa (fogo) e as asas de luz (voar), recortadas do próprio dragão em miniatura."""
FOGO_P, ASAS_P = V((-1.54, 10.42, 1.36)), V((-.53, 10.42, 1.40))   # na tela: fogo à esquerda, asas à direita
def m_poder(nome, c):
    """bicho feito de luz: borda acesa, miolo quase transparente, veios que sobem"""
    s_ = No(nome); fa = s_.n('ShaderNodeLayerWeight', {'Blend': .42}).outputs['Facing']; tc = s_.n('ShaderNodeTexCoord').outputs['Object']; tp = s_.n('ShaderNodeValue', name='tempo'); tp.outputs[0].default_value = 0.; ma = s_.n('ShaderNodeMapping', {'Vector': tc}); cb = s_.n('ShaderNodeCombineXYZ', {2: tp.outputs[0]}); ma.id_data.links.new(cb.outputs[0], ma.inputs['Location']); vo = s_.n('ShaderNodeTexVoronoi', {'Vector': ma.outputs[0], 'Scale': 26.}, feature='DISTANCE_TO_EDGE').outputs[0]; ve = s_.n('ShaderNodeMapRange', {0: vo, 1: .0, 2: .06, 3: 1., 4: 0.}).outputs[0]; nz = s_.n('ShaderNodeSeparateXYZ', {0: s_.n('ShaderNodeNewGeometry').outputs['Normal']}); fo_ = s_.conta('ADD', .30, s_.conta('ADD', s_.conta('MULTIPLY', nz.outputs[2], .26), s_.conta('MULTIPLY', nz.outputs[0], .10))); k = s_.conta('ADD', fo_, s_.conta('ADD', s_.conta('MULTIPLY', s_.conta('POWER', fa, 2.2), .60), s_.conta('MULTIPLY', ve, .16))); cor = s_.rampa(k, [(0., srgb(c[0])), (.45, srgb(c[1])), (.80, srgb(c[2])), (1., srgb(c[3]))]); m = s_.fim(s_.n('ShaderNodeMixShader', {0: s_.conta('ADD', .72, s_.conta('MULTIPLY', k, .28)), 1: s_.n('ShaderNodeBsdfTransparent').outputs[0], 2: s_.n('ShaderNodeEmission', {0: cor, 1: 1.30}).outputs[0]}).outputs[0]); m.cycles.emission_sampling = 'NONE'; return m
class Mini:
    """pedaço do dragão em miniatura: ossos = parte do corpo; a cada quadro copia a forma do bicho posado"""
    def __init__(s, nome, ossos, mat, limite=.5):
        s.p = []; ve, F, n0 = [], [], 0
        for o in DG.m:
            gi = {g.index for g in o.vertex_groups if any(k in g.name for k in ossos)}; w = np.array([sum(g.weight for g in v.groups if g.group in gi) for v in o.data.vertices]); ok = w > limite
            if not ok.any(): continue
            idx = np.nonzero(ok)[0]; mp = -np.ones(len(ok), int); mp[idx] = np.arange(len(idx))+n0; f = [tuple(int(mp[i]) for i in p.vertices) for p in o.data.polygons if all(ok[i] for i in p.vertices)]; s.p.append((o, idx)); F += f; n0 += len(idx)
        me = bpy.data.meshes.new('gota_'+nome); me.from_pydata([(0, 0, 0)]*n0, [], F); me.materials.append(mat); [setattr(p, 'use_smooth', True) for p in me.polygons]; s.me = me; s.o = bpy.data.objects.new('gota_'+nome, me); bpy.context.scene.collection.objects.link(s.o); s.o.visible_shadow = False
    def pontos(s): # no mundo, com o dragão já posado
        dg = bpy.context.evaluated_depsgraph_get(); O = []
        for o, idx in s.p: ev = o.evaluated_get(dg); me = ev.to_mesh(); a = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', a); M = np.array(ev.matrix_world); O.append(a.reshape(-1, 3)[idx]@M[:3, :3].T+M[:3, 3]); ev.to_mesh_clear()
        return np.concatenate(O)
    def poe(s, X, centro, esc, giro, tomba, em):
        R_ = np.array((gesto.Rz(giro)@Matrix.Rotation(tomba, 3, 'X'))); Y = (X-np.array(centro))*esc@R_.T+np.array(em); s.me.vertices.foreach_set('co', Y.astype(np.float32).ravel()); s.me.update(); s.o.hide_render = bool(esc < 1e-3); return Y
def MIN():
    def f():
        fo = Mini('cabeca', ('neck.003', 'neck.004', 'Teeth', 'Bone', 'eye', 'lid', 'jaw', 'Jaw', 'horn'), m_poder('gota_mf', ('#4a0a02', '#d83206', '#ff8a1e', '#ffe08a')), .5); az = Mini('asas', ('Wing',), m_poder('gota_ma', ('#0c3a78', '#2f94ff', '#86dcff', '#f2fdff')), .5); return fo, az
    return uma('mini', f)
def poderes(t, k, abre=.35, bate=0., puxa=0., foco_=None):
    """os dois poderes no ar. k = 0..1 nascimento; abre = boca da cabeça de fogo; bate = força da batida das asas; foco_ = 'fogo'/'asas' cresce o escolhido"""
    fo, az = MIN(); DG.mostra(False); f_ = (t*24*(.8+bate)) % 79; DG.pose((0, 0, 0), 0., acao='Idle Stand', quadro=(t*20) % 158, asas=('Fly', f_), osso=dict(queixo=(abre, 0, 0), cab=(-.15, 0, 0), p3=(-.2, 0, 0))); kk = k*(1+.35*math.sin(min(1, k)*PI)) if k < 1 else 1.; a_ = 1.+.16*(foco_ == 'fogo')-.14*(foco_ == 'asas'); b_ = 1.+.16*(foco_ == 'asas')-.14*(foco_ == 'fogo'); X = fo.pontos(); c = X.mean(0); pf = FOGO_P+V((.02*math.sin(t*1.3), 0, .035*math.sin(t*2.1))); pa = ASAS_P+V((.02*math.sin(t*1.1+1), 0, .035*math.sin(t*1.9+2))); ta = X.max(0)-X.min(0); Y = fo.poe(X, c, kk*a_*.56/max(ta[1], .01), .78+.10*math.sin(t*.9), .04, pf); X2 = az.pontos(); c2 = X2.mean(0); t2 = X2.max(0)-X2.min(0); az.poe(X2, c2, kk*b_*.60/max(t2[0], .01), -.25+.08*math.sin(t*.8), .25, pa)
    for n in ('gota_mf', 'gota_ma'): bpy.data.materials[n].node_tree.nodes['tempo'].outputs[0].default_value = -t*.35
    lz('pf', '#ff7a2a', 26*k*a_*(.92+.08*math.sin(t*23)), tuple(pf+V((.0, -.10, .0))), .16); lz('pa', '#4cb4ff', 26*k*b_, tuple(pa+V((.0, -.10, .0))), .16); q = Y[Y[:, 1].argmin()]; return pf, pa, V(tuple(q))
def lendaria_chao(h, d=(.10, -.06, 1.)): # vassoura em pé, pelo no chão, apoiada na mão direita
    g_ = h.maos[1][0].matrix_world@V((0, 0, .062)); d = V(d).normalized(); p = g_-d*((g_.z-.27)/d.z); bota(LE, p, p+d); return p
NASCE = 1.78
def _poder():
    pa = dict(palmaE=1.35, palmaD=1.35, dedosE=.22, dedosD=.22, cotE=(-1, .5, -.8), cotD=(1, .5, -.8)); a = Ator(NI, (-1.02, 10.80, 0), 0., quadril=(.0, 0, .86), inclina=.0, queixo=-.06, maoE=(-.30, -.05, .88), maoD=(.30, -.06, .88), dedosE=.35, dedosD=.35, peE=(-.15, .03, 0), peD=(.15, -.03, 0)); a.folego = 1.2
    a.em(.10, queixo=-.10).em(.42, olhar=-.42, cabeca=.08, queixo=-.22).em(.78, olhar=.45, cabeca=-.08, queixo=-.20, torce=.10).em(1.15, olhar=.10, torce=-.05, inclina=.06, maoE=(-.36, -.20, .98), maoD=(.36, -.20, .98)).em(1.62, inclina=.10, queixo=.02, quadril=(0, .03, .82), maoE=(-.22, -.34, 1.34), maoD=(.22, -.34, 1.34), palmaE=.6, palmaD=.6, dedosE=.2, dedosD=.2).em(NASCE+.10, inclina=-.14, queixo=-.12, olhar=0., quadril=(0, .05, .855), maoE=(-.30, -.36, 1.40), maoD=(.30, -.36, 1.40))
    a.em(2.25, inclina=-.02, olhar=-.40, cabeca=.08, queixo=.02, maoE=(-.50, -.34, .96), maoD=(.50, -.34, .96), **pa).em(2.70, olhar=-.44, inclina=.05, maoE=(-.52, -.36, .99)).em(2.88, inclina=-.10, olhar=-.32, quadril=(.06, .03, .85), torce=.10, maoE=(-.44, -.28, .92), cabeca=-.02).em(3.22, inclina=.0, olhar=-.36, cabeca=.06, maoE=(-.51, -.35, .98), torce=0.).em(3.62, olhar=.40, cabeca=-.09, quadril=(-.01, 0, .86), maoD=(.52, -.36, 1.0)).em(4.25, olhar=.42, cabeca=-.10).em(4.62, olhar=.0, cabeca=.05, queixo=-.03, inclina=.02).em(5.6, queixo=-.02)
    a.pisca(.60, NASCE+.02, 2.12, 3.42, 4.44); a.cara(-1, boca='traco', sobr=-.1, sobry=.2, olho=.95).cara(.40, boca='o', sobr=-.25, sobry=.35, olho=1.08, py=.3).cara(1.6, boca='dentes', sobr=-.2, sobry=.2, olho=.8).cara(NASCE+.15, boca='o', sobr=-.4, sobry=.55, olho=1.2, px=0.).cara(2.2, px=-.35).cara(2.86, boca='dentes', sobr=-.2, sobry=.4, olho=1.12, px=-.3).cara(3.55, boca='o', sobr=-.35, sobry=.5, olho=1.1, px=.35).cara(4.6, boca='sorriso', sobr=-.1, sobry=.35, olho=1.05, px=0.); return a.roda(5.7)
def p_poder(t):
    a = uma('po', _poder); breu(1., lambda y: .55); k = A.e(t, NASCE, NASCE+.45); im = math.exp(-max(0, t-NASCE)/.16)*(t > NASCE); so_ = A.e(t, 2.72, 2.84)*(1-A.e(t, 2.95, 3.12)); pf, pa, bo = poderes(t, k, .12+.60*so_, .9*A.e(t, 3.10, 3.3)*(1-A.e(t, 3.7, 4.2)))
    a.pose(t, dict(boca=bcv('e_poder', t, 2.20, 'sorriso')) if 2.2 < t < 5.3 else None); p_ = V((-1.62, 11.35, .24)); bota(LE, p_, p_+V((.05, .02, 1.)))
    n = 1900; z = uma('pz1', lambda: (lambda g: dict(p=np.stack([g.uniform(-3.4, 1.4, n), g.uniform(8.6, 13.5, n), g.uniform(.15, 3.2, n)], 1), d=g.uniform(0, .55, n), an=g.uniform(0, 2*PI, n), al=g.uniform(.2, 1.9, n), f=g.uniform(0, 6, n), tam=.003+.007*g.random(n)**2.5, lado=g.random(n) < .5))(np.random.default_rng(51)))
    def on(t):
        u = np.clip((t-.70-z['d']*.6)/(NASCE-.70-z['d']*.35), 0, 1); e = u*u*(3-2*u); fl = z['p']+np.stack([.05*np.sin(t*1.1+z['f']), .05*np.cos(t*.9+z['f']), .06*np.sin(t*1.4+z['f']*2)], 1); an = z['an']+7.5*e**1.5; r_ = 1.9*(1-e)+.30; vo = np.stack([-1.02+np.cos(an)*r_*.95, 10.6+np.sin(an)*r_*.8, z['al']*(1-e)+(.5+z['al']*.45)*e], 1); al = np.where(z['lado'][:, None], np.array(FOGO_P)[None], np.array(ASAS_P)[None]); e2 = np.clip((e-.62)/.38, 0, 1)[:, None]**2; q = fl*(1-np.minimum(1, e*2.2))[:, None]+vo*np.minimum(1, e*2.2)[:, None]; return q*(1-e2)+al*e2, e
    P, e = on(t); P0, _ = on(t-1/60); sob = np.where(np.arange(n) % 9 == 0, 1., 1-A.e(t, NASCE-.02, NASCE+.10)); C = np.where(z['lado'][:, None], QUENTE(np.full(n, .55)), AZUL(np.full(n, .75))); uma('Bp1', lambda: Brasas('brasa_p1', n, 2.2)).poe(P, (P-P0)*60, z['tam']*sob*(.62+.2*e), C, .0045, .05)
    m_ = 420; o1, o2 = uma('po1', lambda: jorro(m_, tuple(FOGO_P), 3.0, 1.6, NASCE, .05, .007, .8, 52)), uma('po2', lambda: jorro(m_, tuple(ASAS_P), 3.0, 1.6, NASCE, .05, .007, .8, 53)); P1, V1, T1, C1 = faisca(t, o1); uma('Bo1', lambda: Brasas('brasa_o1', m_, 3.2)).poe(P1, V1, T1, QUENTE(np.clip(T1/.007, 0, 1))); P2, V2, T2, C2_ = faisca(t, o2); uma('Bo2', lambda: Brasas('brasa_o2', m_, 3.2)).poe(P2, V2, T2, AZUL(np.clip(T2/.007, 0, 1)))
    if so_ > .02: # a cabecinha cospe um foguinho
        w = V((.10, -.55, .05)); jato(tuple(bo+V((0, .02, -.01))), tuple(bo+w), .42, .11, t*1.6, so_); [lz('jato%d' % i, '#ff8a3a', 9*so_, tuple(bo+w*(.2+.3*i)), .08) for i in range(3)]
    g9 = uma('gz9', lambda: (lambda g: dict(n=np.sort(g.uniform(2.70, 3.10, 260)), a=g.normal(0, .35, (260, 3)), v=g.uniform(1.2, 3.0, 260)))(np.random.default_rng(54))); d_ = np.maximum(t-g9['n'], 0); b0 = np.array(FOGO_P)+np.array((.10, -.32, -.02)); di = np.array((.12, -1., .15))+g9['a']; Pg = b0+di*(g9['v']*d_)[:, None]+np.array((0, 0, .5))*(d_**2)[:, None]; Tg = .006*np.clip(1-d_/.55, 0, 1)*(d_ > 0); uma('Bg9', lambda: Brasas('brasa_g9', 260, 3.4)).poe(Pg, di*g9['v'][:, None], Tg, QUENTE(np.clip(Tg/.006, 0, 1)))
    lz('frio', '#9cc4f4', 170, (.9, 14.6, 3.4), .9); lz('rosto', '#ffe2c0', 34, (-1.0, 8.2, 2.3), .5); so('rosto', 'nina'); lz('giro', '#c8e4ff', 90*A.e(t, .8, NASCE)*(1-k)+260*im, (-1.0, 9.9, 1.1), .5); seco('giro')
    cam_(t, (0, (-1.00, 7.10, 1.26), (-1.02, 10.8, 1.26), 29, .0), (NASCE, (-1.00, 6.95, 1.24), (-1.02, 10.8, 1.25), 28, .0), (NASCE+.5, (-1.00, 6.90, 1.26), (-1.02, 10.6, 1.28), 30, .0), (5.5, (-1.00, 7.00, 1.32), (-1.02, 10.6, 1.36), 30.5, .0), mao_=.8, treme=.003+.03*im); return dict(foco=NI)
DUR_['poder'] = 5.5
def espera9(t, foco_=None, so_=0., bate=0.): # os dois poderes já no ar, a vassoura em pé sozinha, fagulhas subindo
    pf, pa, bo = poderes(t+5.5, 1., .12+.50*so_, bate, foco_=foco_); p_ = V((-1.62, 11.35, .24)); bota(LE, p_, p_+V((.05, .02, 1.))); n = 160; g = uma('ez9', lambda: (lambda g: dict(f=g.random(n), v=g.uniform(.25, .55, n), x=g.normal(0, .13, (n, 2)), tam=.002+.004*g.random(n)**2))(np.random.default_rng(61))); u = (t*g['v']+g['f']) % 1
    for i, (c, nm, co) in enumerate(((pf, 'brasa_e1', QUENTE), (pa, 'brasa_e2', AZUL))): P = np.stack([c.x+g['x'][:, 0]+.05*np.sin(u*9+g['f']*20), c.y+g['x'][:, 1], c.z-.22+u*.95], 1); uma(nm, lambda nm=nm: Brasas(nm, n, 2.6)).poe(P, np.tile((0, 0, .5), (n, 1)), g['tam']*np.sin(PI*u), co(np.sin(PI*u)), .004, .03)
    return pf, pa, bo
# ---------- 20: ele leva o crédito ----------
def _credito():
    a = Ator(VL, (.36, 23.55, 0), PI, quadril=(0, .06, .70), inclina=.38, queixo=.30, torce=.15, maoE=(-.18, -.10, 1.62), maoD=(.20, -.08, 1.60), dedosE=.15, dedosD=.15, abreE=.6, abreD=.6, cotE=(-1, -.2, .3), cotD=(1, -.2, .3), peE=(-.20, .06, 0), peD=(.18, -.10, 0)); a.folego = 1.7
    a.em(.30, quadril=(0, .07, .68), cabeca=.06).em(.46, olhar=.30, queixo=.06, maoE=(-.24, -.18, 1.42)).em(.64, olhar=-.22, queixo=.02, quadril=(0, .04, .76), inclina=.22).em(.92, quadril=(0, -.02, .90), inclina=-.12, queixo=-.16, olhar=0., cabeca=.0, torce=0., maoE=(-.66, -.16, 1.44), maoD=(.68, -.14, 1.50), palmaE=.9, palmaD=.9, dedosE=.1, dedosD=.1, abreE=.8, abreD=.8).em(1.30, maoE=(-.70, -.18, 1.38), maoD=(.72, -.16, 1.44), torce=.10).em(1.75, torce=-.10, cabeca=.06)
    a.em(2.36, maoE=(-.62, -.10, 1.32), maoD=(.60, -.16, 1.36)).em(2.62, maoD=(.05, -.21, 1.20), punhoD=.0, dedosD=.8, palmaD=-.6, inclina=-.16, queixo=-.22, cabeca=-.06).em(2.80, maoD=(.05, -.18, 1.19)).em(3.15, maoE=(-.42, -.02, 1.02), dedosE=.95, quadril=(.02, -.02, .885)).em(4.2, queixo=-.18, cabeca=.05); a.empurra(.92, quadril=(0, 0, .9))
    a.passo('E', .70, .92, (.56, 23.62), PI+.35, .05).passo('D', .78, 1.0, (.16, 23.50), PI-.35, .05); a.pisca(.14, .56, 2.2, 3.4)
    a.cara(-1, boca='dentes', sobr=-.4, sobry=.5, olho=.25).cara(.40, boca='dentes', sobr=-.4, sobry=.5, olho=1.15, px=.3).cara(.60, px=-.35).cara(.86, boca='riso', sobr=.25, sobry=.2, olho=.95, px=0.).cara(3.5, boca='riso', sobr=.3, olho=.85); return a.roda(4.3)
def _de_costas(): # a Nina lá dentro, com os dois poderes nas mãos
    a = Ator(NI, (-1.02, 10.80, 0), 0., quadril=(0, 0, .86), maoE=(-.51, -.35, .98), maoD=(.52, -.36, 1.0), palmaE=1.35, palmaD=1.35, dedosE=.22, dedosD=.22, cotE=(-1, .5, -.8), cotD=(1, .5, -.8), peE=(-.15, .03, 0), peD=(.15, -.03, 0)); a.em(2.3, olhar=.0).em(2.7, olhar=.50, cabeca=.05); return a.roda(4.3)
def p_credito(t):
    breu(1., lambda y: .8); rua_(); portao_(0.); dia(1.); fas(t); im = math.exp(-t/.30); v, n_ = uma('cv', _credito), uma('cn', _de_costas); v.pose(t, dict(boca=bcv('e_luz', t, .95, 'riso', 'grito')) if .95 < t < 3.4 else None); n_.pose(t); espera9(t)
    lz('clar', '#cfe8ff', 900*im+60, (-.6, 17.5, 1.6), .7); lz('kv', '#ffe2b8', 230, (-2.0, 26.4, 2.8), .5); so('kv', 'VL'); lz('pf', '#ff7a2a', 170, tuple(FOGO_P), .2); lz('pa', '#4cb4ff', 170, tuple(ASAS_P), .2)
    cam_(t, (0, (-.22, 26.6, 1.24), (.12, 23.4, 1.22), 25, -.03), (.80, (-.24, 26.4, 1.20), (.12, 23.4, 1.26), 24, .0), (4.1, (-.26, 26.05, 1.16), (.12, 23.4, 1.29), 25, .02), mao_=1.2, treme=.02*im); return dict(foco=VL)
DUR_['credito'] = 4.0
# ---------- 21: a escolha ----------
def _escolha():
    pa = dict(palmaE=1.35, palmaD=1.35, dedosE=.22, dedosD=.22, cotE=(-1, .5, -.8), cotD=(1, .5, -.8)); a = Ator(NI, (-1.02, 10.80, 0), 0., quadril=(0, 0, .86), queixo=.0, maoE=(-.51, -.35, .98), maoD=(.52, -.36, 1.0), peE=(-.15, .03, 0), peD=(.15, -.03, 0), **pa); a.folego = 1.
    a.em(.12, olhar=.0).em(.48, olhar=.95, torce=.32, cabeca=.06, queixo=-.04).em(.92, olhar=.98, torce=.34).em(1.28, olhar=.0, torce=.0, queixo=.10, cabeca=-.03).em(1.62, queixo=.08).em(1.95, olhar=-.36, cabeca=.08, queixo=.02, maoE=(-.52, -.38, 1.08), maoD=(.51, -.34, .94)).em(2.45, olhar=.36, cabeca=-.08, maoE=(-.50, -.34, .94), maoD=(.53, -.38, 1.08)).em(3.02, olhar=.0, cabeca=.07, queixo=-.02, inclina=.05, maoE=(-.51, -.36, 1.0), maoD=(.52, -.36, 1.0)).em(4.6, cabeca=.09, queixo=-.03).em(5.2, olhar=-.12, cabeca=.05, maoE=(-.52, -.39, 1.07)).em(5.9, olhar=.12, cabeca=-.05, maoE=(-.51, -.35, .98), maoD=(.53, -.39, 1.07)).em(6.7, olhar=0., cabeca=.05, maoD=(.52, -.36, 1.0)).em(7.7, cabeca=.05)
    a.pisca(.22, 1.14, 2.20, 4.9, 6.4); a.cara(-1, boca='traco', sobr=.0, sobry=.1, olho=1.0).cara(.42, boca='traco', sobr=.2, sobry=.0, olho=.9, px=.35).cara(1.24, boca='traco', sobr=.5, olho=.62, px=0.).cara(1.60, boca='sorriso', sobr=.42, olho=.70).cara(3.0, sobr=.25, sobry=.2, olho=.85).cara(4.6, boca='riso', sobr=.28, sobry=.2, olho=.88).cara(5.1, boca='sorriso', px=-.2).cara(5.9, px=.2).cara(6.6, px=0.); return a.roda(7.8)
def p_escolha(t):
    breu(1., lambda y: .55); a = uma('es', _escolha); fg, ag = A.e(t, 5.0, 5.25)*(1-A.e(t, 5.65, 5.9)), A.e(t, 5.8, 6.05)*(1-A.e(t, 6.5, 6.8)); a.pose(t, dict(boca=bcv('e_quer', t, 1.30, 'sorriso')) if 1.3 < t < 4.6 else None); espera9(t, 'fogo' if fg > .4 else 'asas' if ag > .4 else None, fg, ag)
    lz('pf', '#ff7a2a', 26+40*fg, tuple(FOGO_P+V((0, -.1, 0))), .16); lz('pa', '#4cb4ff', 26+40*ag, tuple(ASAS_P+V((0, -.1, 0))), .16); lz('frio', '#9cc4f4', 170, (.9, 14.6, 3.4), .9); lz('rosto', '#ffe2c0', 34, (-1.0, 8.2, 2.3), .5); so('rosto', 'nina')
    cam_(t, (0, (-1.00, 7.00, 1.32), (-1.02, 10.6, 1.36), 30.5, .0), (4.6, (-1.01, 7.05, 1.32), (-1.02, 10.6, 1.33), 29.5, .0), (7.6, (-1.02, 6.95, 1.30), (-1.02, 10.6, 1.28), 29, .0), mao_=.6); return dict(foco=NI)
DUR_['escolha'] = 7.6
