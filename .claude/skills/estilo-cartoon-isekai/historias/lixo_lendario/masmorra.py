"""A MASMORRA: salão de pedra no meio da cidade. Medidas em metros: x de -6 a 6, y de -8 a 24, teto em arco a 9,5. Portão de grade em y = 22 (rua do outro lado), portinha de serviço na parede da esquerda em y = 5.
import masmorra as ms; L = ms.monta(); ms.luz('fogo'|'escuro'|'sol')  ·  prova: python masmorra.py <saida.png> <fogo|escuro|sol> [largura]"""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, '..', '..', 'blender'))
from base import *; import floresta as fl, cenarios as ce, doca9 as d9; from texturas import textura; PI = math.pi
COL = [(x, y) for y in (-4.5, 1.5, 7.5, 13.5, 19.5) for x in (-4.1, 4.1)]; TOCHAS = [(x*.86, y-.62, 3.05) for x, y in COL if y > -3]; O = {}
def bloco(K, m, a, b, g, c=1., t=.03): # pedra lavrada: caixa com tom próprio, um pouco torta
    q = c*g.uniform(.80, 1.16); K.caixa(m, a, b, (q*g.uniform(.96, 1.04), q, q*g.uniform(.96, 1.05), 1)) if hasattr(K, 'caixa') else None
def caixa(K, m, a, b, q):
    x0, y0, z0 = a; x1, y1, z1 = b; P = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; K.poe(m, P, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], (q, q, q, 1))
def monta(semente=3):
    g = np.random.default_rng(semente); K = ce.Monte(); fl.altura = lambda x, y: 0.
    pe = ce.pinta('pedra_m', ('#3a3350', '#574c70', '#776a8c', '#9a8ca6'), 1.6, aresta='#c8bcd0', relevo=.45); pc = ce.pinta('pedra_c', ('#443a56', '#665a78', '#8a7c96', '#ac9eb2'), 1.5, aresta='#d8ccd8', relevo=.45); ch = ce.pinta('laje', ('#322c44', '#4c4460', '#6a5f7c', '#887c96'), 1.3, aresta='#aea2ba', relevo=.40); fe = ce.pinta('ferro_m', ('#17151f', '#2b2836', '#454152', '#6a6478'), 5., aresta='#9a94aa', relevo=.3); ma = textura('madeira', 0, 1.2, '#c89468', nevoa=True); O['fe'], O['pe'], O['pc'], O['ma'] = fe, pe, pc, ma
    # chão de lajes
    y = -9.
    while y < 24:
        h = g.uniform(.95, 1.35); x = -6.4+g.uniform(-.6, 0)
        while x < 6.4: w = g.uniform(.9, 1.7); z = g.normal(0, .010); q = g.uniform(.78, 1.15); caixa(K, ch, (x+.02, y+.02, -.3), (x+w-.02, y+h-.02, z), q); x += w
        y += h
    # paredes: fiadas de bloco
    for sx in (-1, 1):
        z = 0
        while z < 8.6:
            h = g.uniform(.52, .72); y = -9+g.uniform(-1, 0)
            while y < 23:
                w = g.uniform(.9, 1.9); f = g.normal(0, .035)
                if not (sx < 0 and y+w > 4.25 and y < 5.75 and z < 2.15): xs = sorted((sx*(5.9+f), sx*6.9)); caixa(K, pe, (xs[0], y+.015, z+.015), (xs[1], y+w-.015, z+h-.015), g.uniform(.74, 1.14))
                y += w
            z += h
    # fundo com vão do portão (3,6 m de largura, 5 de altura, em arco)
    z = 0
    while z < 9.6:
        h = g.uniform(.52, .72); x = -6.5+g.uniform(-.8, 0)
        while x < 6.5:
            w = g.uniform(.8, 1.7); xm = x+w/2; va = 2.0 if z < 3.2 else 2.0*math.sqrt(max(0, 1-((z+h*.3-3.2)/2.0)**2)); a, b = x, x+w
            if va > .2 and a < va and b > -va:
                if a < -va: caixa(K, pe, (a+.015, 22+g.normal(0, .03), z+.015), (-va, 23, z+h-.015), g.uniform(.74, 1.1))
                if b > va: caixa(K, pe, (va, 22+g.normal(0, .03), z+.015), (b-.015, 23, z+h-.015), g.uniform(.74, 1.1))
            else: caixa(K, pe, (a+.015, 22+g.normal(0, .03), z+.015), (b-.015, 23, z+h-.015), g.uniform(.74, 1.1))
            x += w
        z += h
    for a in np.linspace(0, PI, 13): c, s_ = math.cos(a), math.sin(a); ce.pedra((c*2.22, 21.95, 3.2+s_*2.22), (.32, .34, .30), pc, int(a*100), 9, a)
    # colunas: base, tambores, capitel
    for i, (x, y) in enumerate(COL):
        ce.torno('base', x, y, [(0, .92), (.22, .92), (.24, .80), (.42, .78), (.46, .66)], pc, i, 24, .02, .0, False); z = .46; k = 0
        while z < 5.2: h = g.uniform(.62, .84); r = .56*g.uniform(.97, 1.03); ce.torno('tambor', x+g.normal(0, .012), y+g.normal(0, .012), [(z+.0, r*.95), (z+.03, r), (z+h-.04, r), (z+h-.01, r*.95)], pc, i*20+k, 26, .016, .0, True); z += h; k += 1
        ce.torno('capitel', x, y, [(z, .60), (z+.20, .70), (z+.40, .92), (z+.62, .94), (z+.66, .90)], pc, i+50, 24, .02, .0, False)
    # arcos cruzando o salão e abóbada
    for y in sorted({y for _, y in COL}):
        for a in np.linspace(0, PI, 25): c, s_ = math.cos(a), math.sin(a); ce.pedra((c*4.1, y, 5.9+s_*3.1), (.42, .46, .30), pc, int(a*70+y*9), 8, 0)
    vs, fs = [], []; n, m = 40, 60; no = __import__('mathutils').noise
    for i in range(n):
        for j in range(m): y = -9+33*i/(n-1); a = PI*j/(m-1); vs.append((math.cos(a)*6.6, y, 6.2+math.sin(a)*3.5+.10*no.noise(V((y, a*3, 0)))))
    malha('abobada', vs, [(i*m+j, i*m+j+1, (i+1)*m+j+1, (i+1)*m+j) for i in range(n-1) for j in range(m-1)], textura('calcada', 'PavingStones128', 3.2, '#8a7c9c', nevoa=True), liso=True)
    # portão de grade: folhas separadas para abrir e fechar
    for l in (-1, 1):
        G = ce.Monte(); 
        for i in range(8): x = l*(.10+i*.25); top = 3.2+1.96*math.sqrt(max(0, 1-(x/2.0)**2)); caixa(G, fe, (x-.035, -.035, .05), (x+.035, .035, top), 1.); 
        for z in (.35, 1.75, 3.1): a, b = sorted((l*.04, l*1.96)); caixa(G, fe, (a, -.055, z-.06), (b, .055, z+.06), 1.1)
        o = G.fim(); p = bpy.data.objects.new('folha%d' % l, None); bpy.context.scene.collection.objects.link(p); p.location = (l*1.98, 21.7, 0)
        for q in o: q.parent = p; q.location = (-l*1.98, 0, 0)
        O['folha%d' % l] = p
    # portinha de serviço
    P = ce.Monte(); 
    for i in range(6): caixa(P, ma, (-.03, .02+i*.205, .03), (.04, .21+i*.205, 2.06), g.uniform(.8, 1.15))
    for z in (.4, 1.7): caixa(P, fe, (.03, .02, z-.05), (.065, 1.24, z+.05), 1.)
    p = bpy.data.objects.new('portinha', None); bpy.context.scene.collection.objects.link(p); p.location = (-5.95, 4.38, 0); O['portinha'] = p
    for q in P.fim(): q.parent = p
    for a, b in (((-6.05, 4.10, 0), (-5.80, 4.36, 2.35)), ((-6.05, 5.64, 0), (-5.80, 5.90, 2.35)), ((-6.05, 4.02, 2.12), (-5.76, 5.98, 2.46))): caixa(K, pc, a, b, 1.12)
    malha('placa_s', [(-5.74, 4.62, 2.52), (-5.74, 5.38, 2.52), (-5.74, 5.38, 2.80), (-5.74, 4.62, 2.80)], [(0, 1, 2, 3)], letreiro('ENTRADA DE SERVIÇO', '#ffc928', '#2a2230'), [(0, 0), (1, 0), (1, 1), (0, 1)])
    for o in K.fim(.022): o.name = 'pedras'
    # tochas
    ch_ = ce.aceso('chama_', '#ffb040', 5.5); ch2 = ce.aceso('chama2_', '#fff0b0', 8.); O['chamas'] = []; O['luzes'] = []
    for i, (x, y, z) in enumerate(TOCHAS):
        sx = 1 if x > 0 else -1; b = V((x, y+.02, z-.75)); ce.tubo('cabo', [b+V((sx*.18, .30, -.05)), b+V((0, 0, .12)), b+V((0, -.02, .55))], [.03, .04, .055], fe, 10, 10); ce.torno('copa', x, y, [(z-.24, .06), (z-.16, .14), (z-.02, .17), (z-.02, .12)], fe, i, 14, .0, .0, False)
        for m_, k in ((ch_, 1.), (ch2, .55)): q = ce.tubo('chama', [V((x, y-.02*(k < 1), z-.05)), V((x+.03, y-.02*(k < 1), z+.14*k)), V((x-.03, y, z+.36*k)), V((x+.05, y, z+.62*k))], [.09*k, .15*k, .09*k, .004], m_, 12, 14); O['chamas'].append(q)
        l = bpy.data.lights.new('tocha', 'POINT'); l.color = srgb('#ff9a3c')[:3]; l.shadow_soft_size = .12; l.energy = 260; o = bpy.data.objects.new('tocha', l); bpy.context.scene.collection.objects.link(o); o.location = (x*.90, y-.22, z+.30); O['luzes'].append(o)
    # fundo do salão: parede, vitral redondo e o monte de tesouro
    T_ = ce.Monte(); z = 0.
    while z < 10.:
        h = g.uniform(.52, .72); x = -7.-g.uniform(0, .8)
        while x < 7.: w = g.uniform(.9, 1.8); (math.hypot(x+w/2, z+h/2-6.2) > 1.9) and caixa(T_, pe, (x+.015, -9.3, z+.015), (x+w-.015, -8.45+g.normal(0, .03), z+h-.015), g.uniform(.74, 1.14)); x += w
        z += h
    T_.fim(.022); vi = ce.aceso('vitral', '#ffffff', 1.5, .3); VP, VF, VC = [], [], []; CV = [srgb(c)[:3] for c in ('#ff5a3a', '#ffb03a', '#4a8ae0', '#d83a6a', '#ffd86a', '#5ac0a0')]
    for r0, r1, n in ((0, .42, 6), (.47, 1.12, 12), (1.17, 1.92, 18)):
        for i in range(n): a0, a1 = (i+.05)/n*2*PI, (i+.95)/n*2*PI; b = len(VP); VP += [(math.cos(a)*q, -8.62, 6.2+math.sin(a)*q) for q, a in ((r0, a0), (r1, a0), (r1, (a0+a1)/2), (r1, a1), (r0, a1))]; VF.append((b, b+1, b+2, b+3, b+4)); VC += [(*(np.array(CV[(i*5+n) % 6])*g.uniform(.7, 1.2)), 1)]*5
    ce.malha('vitral', VP, VF, vi, cor=VC); O['luz_vitral'] = _luz('vitral', 'POINT', '#ff9a60', 90, .8, (0, -7.6, 6.2)); [ce.pedra((math.cos(a)*2.14, -8.42, 6.2+math.sin(a)*2.14), (.30, .22, .30), pc, int(a*90), 9, a) for a in np.linspace(0, 2*PI, 21)[:-1]]
    ou = ce.pinta('ouro_t', ('#9a5a1c', '#d8922c', '#f8c848', '#fff0a0'), 5., aresta='#fff8d0', relevo=.2, brilho=.25); alt = lambda x, y: max(0, 1.55*(1-((x/4.6)**2+((y+7.9)/3.1)**2)))+.10*math.sin(x*3.1)*math.sin(y*2.7); vs, fs, cs = [], [], []; pl = [(math.cos(a)*.072, math.sin(a)*.072) for a in np.arange(8)/8*2*PI]
    for _ in range(5200):
        x, y = g.uniform(-4.6, 4.6), g.uniform(-8.4, -4.7); z = alt(x, y)
        if z <= .02 and g.random() > .12: continue
        R_ = Euler((g.normal(0, .5), g.normal(0, .5), g.uniform(0, 6))).to_matrix(); b = len(vs); q = g.uniform(.7, 1.2); p = V((x, y, max(0, z)+g.uniform(0, .06)+.02)); vs += [tuple(p+R_@V((a, c, k))) for k in (-.011, .011) for a, c in pl]; cs += [(q, q, q, 1)]*16; fs += [tuple(range(b+8, b+16)), tuple(range(b+7, b-1, -1))]+[(b+i, b+(i+1) % 8, b+8+(i+1) % 8, b+8+i) for i in range(8)]
    ce.malha('moedas_t', vs, fs, ou, cor=cs); n = 40; ce.malha('monte_t', [(x, y, alt(x, y)-.05) for y in np.linspace(-8.5, -4.6, n) for x in np.linspace(-4.7, 4.7, n)], [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(n-1) for i in range(n-1)], ou)
    B_ = ce.Monte()
    for x, y, gi in ((-2.9, -5.6, .4), (2.6, -5.3, -.5), (.4, -6.2, .1)): q = V((x, y, alt(x, y)-.12)); R_ = Matrix.Rotation(gi, 3, 'Z'); f_ = lambda m_, a, b, k: B_.poe(m_, [q+R_@V((u, v, w)) for w in (a[2], b[2]) for v in (a[1], b[1]) for u in (a[0], b[0])], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], (k, k, k, 1)); f_(ma, (-.5, -.32, 0), (.5, .32, .48), 1.); [f_(fe, (a-.04, -.34, 0), (a+.04, .34, .50), 1.) for a in (-.42, 0, .42)]; f_(ma, (-.5, .30, .48), (.5, .42, 1.0), 1.1); f_(ou, (-.45, -.28, .42), (.45, .28, .56), 1.1)
    B_.fim(.012); O['luz_ouro'] = _luz('ouro', 'POINT', '#ffc050', 60, .6, (0, -5.2, 2.6))
    # remendo da parede em volta da portinha
    R_ = ce.Monte()
    for y0, y1 in ((2.3, 4.30), (5.70, 7.7)):
        z = 0.
        while z < 2.75: h = g.uniform(.52, .72); ym = mix(y0, y1, g.uniform(.35, .65)); [bloco(R_, pe, (-6.9, a+.015, z+.015), (-5.96+g.normal(0, .02), b-.015, z+h-.015), g) if False else caixa(R_, pe, (-6.9, a+.015, z+.015), (-5.955+g.normal(0, .015), b-.015, z+h-.015), g.uniform(.74, 1.14)) for a, b in ((y0, ym), (ym, y1))]; z += h
    [caixa(R_, pe, (-6.9, a+.015, 2.46), (-5.95, b-.015, 3.0), g.uniform(.8, 1.1)) for a, b in ((4.0, 5.1), (5.1, 6.0))]; R_.fim(.022)
    # corredor de serviço atrás da portinha
    C_ = ce.Monte(); pa = ce.pinta('corredor', ('#6a4a3a', '#8a6248', '#a87c58', '#c09468'), 1.4, relevo=.3)
    for a, b in (((-9.4, 4.0, -.1), (-6.0, 6.0, .0)), ((-9.4, 4.0, 2.3), (-5.98, 6.0, 2.5)), ((-9.5, 4.0, 0), (-9.3, 6.0, 2.4)), ((-9.4, 4.0, 0), (-5.98, 4.34, 2.4)), ((-9.4, 5.66, 0), (-5.98, 6.0, 2.4))): caixa(C_, pa, a, b, 1.)
    for i in range(4): caixa(C_, ma, (-9.28, 4.5, .75+i*.38), (-8.9, 5.5, .79+i*.38), 1.); [caixa(C_, (ma, fe, pc)[int(g.integers(3))], (-9.25, 4.55+k*.16, .79+i*.38), (-9.0, 4.55+k*.16+g.uniform(.06, .13), .79+i*.38+g.uniform(.08, .28)), g.uniform(.8, 1.6)) for k in range(6)]
    for i in range(3): caixa(C_, ma, (-7.6-i*.16, 5.60, .0), (-7.5-i*.16, 5.66, 1.5), 1.2)
    C_.fim(.01); ce.torno('lampada_s', -7.6, 5., [(2.02, .02), (2.06, .08), (2.14, .10), (2.22, .05), (2.3, .015)], ce.aceso('lamp_s', '#ffe2a8', 7.), 1, 16, .0, .0)
    ta = ce.liso_('tampa_m', '#1c1826'); [ce.malha('tampa', [(x, y0, 0), (x, y1, 0), (x, y1, 10), (x, y0, 10)] if x is not None else [(-7, y0, 0), (7, y0, 0), (7, y0, 10), (-7, y0, 10)], [(0, 1, 2, 3)], ta) for x, y0, y1 in ((-9.6, -9.4, 23), (6.92, -9.4, 23), (None, -9.42, 0))]   # nada de céu passando pela fresta dos blocos
    [ce.malha('tampa', [(a, 22.6, z0), (b, 22.6, z0), (b, 22.6, 10), (a, 22.6, 10)], [(0, 1, 2, 3)], ta) for a, b, z0 in ((-7, -2.12, 0), (2.12, 7, 0), (-2.12, 2.12, 5.45))]
    [ce.malha('tampa', [(-6.92, a, z0), (-6.92, b, z0), (-6.92, b, 10), (-6.92, a, 10)], [(0, 1, 2, 3)], ta) for a, b, z0 in ((-9.4, 4.0, 0), (4.0, 6.0, 2.5), (6.0, 23, 0))]
    import cinema as cin; g2 = np.random.default_rng(5); cin.agua()   # goteira: poças que refletem a tocha e entortam a moeda no fundo
    for x, y, r, a in ((-3.3, 2.6, 1.0, .8), (3.1, 6.6, .9, .9), (-2.7, 10.8, 1.1, .8), (2.4, 14.6, .8, 1.), (.9, -1.5, .75, 1.3), (-2.1, -.4, .6, 1.1), (2.6, 2.2, .7, .9), (-1.9, 17.2, .8, 1.)): cin.poca(g2, x, y, r, .036, ax=a); [ce.torno('moeda_p', x+g2.normal(0, r*.35)*a, y+g2.normal(0, r*.35), [(.018, .0), (.018, .062), (.030, .062), (.030, .0)], ou, k, 14, .0, .0, False) for k in range(5)]
    O['feixes'] = [cin.feixe((0, -8.4, 6.2), (.6, 4.5, .4), 1.5, 2.9, '#ffb070', .13, nome='feixe_v')]; [setattr(o, 'visible_glossy', False) for o in O['feixes']]; return O
def letreiro(tx, cor, fundo, tam=(900, 330), fo=92):
    from PIL import Image, ImageDraw; from modelo import pil_img
    im = Image.new('RGB', tam, fundo); d = ImageDraw.Draw(im); d.rounded_rectangle((14, 14, tam[0]-14, tam[1]-14), 30, outline=cor, width=12); d.multiline_text((tam[0]/2, tam[1]/2), tx.replace(' DE ', '\nDE ') if len(tx) > 12 else tx, font=ce.fonte(fo), fill=cor, anchor='mm', align='center'); s = No('let_'+tx[:8]); t = s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=pil_img('let_'+tx[:8], im)); return s.fim(fl.com_nevoa(s, s.n('ShaderNodeEmission', {0: t.outputs[0], 1: .8}).outputs[0]))
_L = {}
def _luz(nome, tipo, cor, forca, tam, de, para=None):
    if nome not in _L: l = bpy.data.lights.new(nome, tipo); o = bpy.data.objects.new(nome, l); bpy.context.scene.collection.objects.link(o); _L[nome] = o
    o = _L[nome]; l = o.data; l.color = srgb(cor)[:3]; l.energy = forca; o.location = de
    if tipo == 'AREA': l.size = tam
    elif tipo == 'SUN': l.angle = tam
    else: l.shadow_soft_size = tam
    if para is not None: o.rotation_euler = (V(para)-V(de)).to_track_quat('-Z', 'Y').to_euler()
    return o
MODO = ['fogo']
def luz(modo):
    """fogo = tochas acesas; escuro = só a brasa do dragão e um azul frio; sol = o teto da masmorra perdeu a força e a tarde entra pelo portão"""
    MODO[0] = modo; w = bpy.context.scene.world or bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; am, fa = dict(fogo=('#4c6478', .26), escuro=('#28405c', .16), sol=('#8a98a8', .42))[modo]; b.inputs[0].default_value = srgb(am); b.inputs[1].default_value = fa
    for o in O['luzes']: o.data.energy = dict(fogo=420, escuro=0, sol=0)[modo]; o.data.color = srgb('#ffa858')[:3]
    for o in O['chamas']: o.hide_render = modo != 'fogo'
    d9.nevoa(dict(fogo='#26323c', escuro='#0b141e', sol='#b8a890')[modo], dict(fogo='#38404a', escuro='#101c28', sol='#d8c4a0')[modo], *dict(fogo=(9, 70), escuro=(8, 55), sol=(12, 110))[modo], 10.)
    _luz('lua', 'AREA', dict(fogo='#bcd2f0', escuro='#7aa0d8', sol='#ffe6c4')[modo], dict(fogo=520, escuro=170, sol=320)[modo], 3.2, (1.2, -2., 9.2), (-.4, 6, 0))   # luz do dia que desce pelo buraco do teto
def porta(abre): O['portinha'].rotation_euler = (0, 0, -abre)
def portao(abre):
    for l in (-1, 1): O['folha%d' % l].rotation_euler = (0, 0, -l*abre)
if __name__ == '__main__':
    import time; t = time.time(); limpar(); W = int(sys.argv[3]) if len(sys.argv) > 3 else 360; o = d9.camera(W, int(os.environ.get('AM', 12))); monta(); luz(sys.argv[2]); porta(1.9); portao(1.2 if sys.argv[2] == 'sol' else 0); d9.mira(o, *eval(os.environ.get('CAM', '((.9, -5.6, 1.5), (-.2, 9, 2.9), 19)'))); print('monta', round(time.time()-t, 1), len(bpy.data.objects), flush=True); t = time.time(); bpy.context.scene.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True); print('render', round(time.time()-t, 1))
