"""ELENCO DE DOCA 9: Magna (magnetismo), o Conferente (rouba a Carga), ferrugem na pele, estátuas de ferro e gente ao fundo."""
from base import *; import modelo as M, modelo2 as M2; from modelo import *; from modelo2 import mul, Heroi, _dir, manga, cargo, jaqueta, jeans; from PIL import Image, ImageDraw
def rabo(semente=2):
    """MAGNA: mechas penteadas para trás e um rabo longo preso no alto"""
    g = np.random.default_rng(semente); T = []; k = _dir(180, 52)
    for i in range(26):
        az = -180+360*i/26; el = 46-(66 if abs(az) > 60 else 34)*abs(az)/180; a = _dir(az, el); T.append(([a.lerp(k, u).normalized()*R*(1.03+.10*math.sin(math.pi*u)) for u in np.linspace(0, .96, 7)], .034, .015, i % 3, 0.))
    for i in range(15): a = i/15*6.283; q = V((math.cos(a)*.030, 0, math.sin(a)*.030)); c = k*R*1.12; T.append(([c+q*.6, c+V((0, .08, .05))+q, c+V((math.cos(a)*.03, .17, -.06))+q*1.5, c+V((math.cos(a)*.04, .20, -.24))+q*1.6, c+V((math.cos(a)*.05, .17, -.44-.06*g.random()))+q]*1, .030, .018, i % 3, .9))
    return T
def peitoral(d, X, B, Y, c):
    """colete de chapa: placas rebitadas na frente e nas costas"""
    es, cl, me = mul(c, .55), '#a4a9b8', '#7d8294'
    for F in (X, B):
        for (a, b, e, f, k) in ((-.66, .52, -.06, .88, me), (.06, .52, .66, .88, cl), (-.60, .22, -.04, .48, cl), (.04, .20, .62, .48, me)):
            x0, x1 = sorted((F(a), F(e))); d.rounded_rectangle((x0, Y(f), x1, Y(b)), 26, fill=k, outline='#2a2438', width=11); [d.ellipse((x-9, y-9, x+9, y+9), fill='#e4e6ee', outline='#2a2438', width=4) for x in (x0+30, x1-30) for y in (Y(f)+30, Y(b)-30)]
            d.line((x0+40, Y(b)-50, x0+120, Y(b)-130), fill='#a8562a', width=16)
    linha(d, [(X(-.7), Y(.94)), (X(0), Y(.90)), (X(.7), Y(.94))], es, 16)
def magna(): return Heroi('magna', pele='#7a4a30', sombra='#cbbfc4', cabelo='#a9adc0', iris='#8a5ae0', risco='#7a7e96', cab=dict(semente=9, alto=(.0, .0), ondas=(8, .03), franja=.50, bico=0), penteado=rabo, rosto_=dict(cilios=1, labio='#9a4038'), roupa=dict(tronco='#5b4391', manga='#46346f', calca='#34364a', pe='#8a8f9c', punho='#a9adba', detalhe='#c9ccd8', friso='#8a5ae0', barra='#565a70', luva='#2c2a3a'), arte=dict(tronco=peitoral, manga=manga('#c9ccd8'), calca=cargo('#8a5ae0')))
def enferruja(h, nivel=.5, cores=('#d8763a', '#74381c')):
    """ferrugem que sobe pela mão: mancha marrom com beira laranja"""
    g = np.random.default_rng(4); feitos = set()
    for _, D, P in h.maos:
        for t in D+[P]:
            m = t.o.data.materials[0]
            if m.name in feitos: continue
            feitos.add(m.name); no = [n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE'][0]; im = no.image; w, a = im.size; px = np.empty(w*a*4, np.float32); im.pixels.foreach_get(px); px = px.reshape(a, w, 4); z = np.zeros((a, w), np.float32)
            for k, e in ((8, .55), (20, .3), (48, .15)): z += np.asarray(Image.fromarray(g.random((k, k)).astype(np.float32)).resize((w, a), Image.BICUBIC))*e
            c = 1-nivel; n1 = np.clip((z-c*.62-.18)/.012, 0, 1)[..., None]; n2 = np.clip((z-c*.62-.225)/.012, 0, 1)[..., None]; cor = lambda x: np.array([int(x[i:i+2], 16)/255 for i in (1, 3, 5)], np.float32); px[..., :3] = px[..., :3]*(1-n1)+cor(cores[0])*n1; px[..., :3] = px[..., :3]*(1-n2)+(cor(cores[1])*(.8+.5*z[..., None]))*n2; b = bpy.data.images.new(im.name+'_f', w, a, alpha=True); b.pixels.foreach_set(px.ravel()); b.pack(); no.image = b
def congela(h, mat=None, nome='gente'):
    """cópia parada da pose atual. mat = um material só (estátua de ferro, vulto na multidão)"""
    bpy.context.view_layer.update(); L = []
    def junta_(o):
        for c in o.children: L.append(c); junta_(c)
    junta_(h.raiz); R_ = []
    for o in L:
        if o.type != 'MESH' or o.hide_render: continue
        d = o.data.copy(); d.transform(o.matrix_world); n = bpy.data.objects.new(nome, d); bpy.context.scene.collection.objects.link(n); R_.append(n)
        if mat: d.materials.clear(); d.materials.append(mat); d.polygons.foreach_set('material_index', [0]*len(d.polygons)); d.update(); at = d.attributes.get('cor') or d.attributes.new('cor', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', [1.]*(4*len(d.vertices)))
        else:
            for m in o.modifiers:
                if m.type == 'SOLIDIFY': q = n.modifiers.new('traco', 'SOLIDIFY'); q.thickness = m.thickness; q.offset = 1; q.use_flip_normals = True; q.use_rim = False; q.material_offset = m.material_offset
    return R_
class Conferente:
    """3,3 m de altura, sobretudo de lona, máscara lisa com código de barras onde seria o rosto; mão esquerda comprida, direita é um leitor"""
    def __init__(s):
        s.raiz = bpy.data.objects.new('conf', None); bpy.context.scene.collection.objects.link(s.raiz); E = s.raiz; mt = bpy.data.materials.get('traco') or tinta(cor=TRACO); f = '#8f8aa8'; c = '#4a4656'
        def lona(d, w, h):
            Y = lambda v: (1-v)*h; es = '#2f2c3a'; cl = '#625d70'
            for x in np.linspace(.02, .98, 15): linha(d, [(x*w, Y(0)), ((x+.012)*w, Y(.22)), ((x-.004)*w, Y(.46))], es, 16)
            for x in np.linspace(.06, .94, 9): linha(d, [(x*w, Y(.02)), ((x-.01)*w, Y(.25))], cl, 10)
            for v in (.70, .30): d.rectangle((0, Y(v)-22, w, Y(v)+22), fill='#d98a2c'); d.rectangle((0, Y(v)-9, w, Y(v)+9), fill='#e9e2cc'); d.line((0, Y(v)+22, w, Y(v)+22), fill=es, width=7)
            d.line((w*.25, Y(0), w*.25, Y(.97)), fill=es, width=12); [d.ellipse((w*.272-9, Y(v)-9, w*.272+9, Y(v)+9), fill='#c9b27a', outline=es, width=3) for v in np.linspace(.2, .9, 7)]
            import roupas_doca9 as RO; RO.estencil(d, w*.135, Y(.165), 'CARGA', 66, '#d9d2c4', .30); RO.estencil(d, w*.135, Y(.130), 'VIVA', 66, '#d9d2c4', .30, 2); RO.estencil(d, w*.375, Y(.15), '9', 170, '#d98a2c', .28, 3); RO.estencil(d, w*.75, Y(.52), 'DOCA 9', 86, '#d9d2c4', .28, 4); RO.estencil(d, w*.75, Y(.475), 'DEVOLUÇÃO', 50, '#d9d2c4', .28, 5)   # ele se veste como carga: lona, molde de tinta e lacre
            for x in (w*.69, w*.81): d.polygon([(x, Y(.60)), (x-34, Y(.575)), (x-14, Y(.575)), (x-14, Y(.552)), (x+14, Y(.552)), (x+14, Y(.575)), (x+34, Y(.575))], fill='#d98a2c')
            RO.remendo(d, w*.33, Y(.44), w*.43, Y(.37), '#5a5468'); RO.remendo(d, w*.60, Y(.24), w*.72, Y(.15), '#6a4632')
            for a, b in ((.10, .80), (.40, .82), (.33, .55), (.14, .52)): linha(d, [(w*a, Y(b)), (w*(a+.05), Y(b-.05)), (w*(a+.02), Y(b-.12))], es, 15)
        def cara(d, w, h):
            d.rectangle((0, 0, w, h), fill='#d9d2c4'); g = np.random.default_rng(3); x = w*.115
            while x < w*.385: e = g.choice([5, 9, 15, 22]); d.rectangle((x, h*.30, x+e, h*.66), fill='#17131c'); x += e+g.choice([6, 9, 14])
            [d.rectangle((w*(.13+.03*i), h*.685, w*(.13+.03*i)+13, h*.715), fill='#17131c') for i in range(8)]; linha(d, [(w*.36, h*.05), (w*.33, h*.18), (w*.37, h*.27)], '#8a8276', 8); d.rectangle((0, h*.90, w, h), fill='#8f8778'); linha(d, [(w*.08, h*.8), (w*.25, h*.83), (w*.42, h*.8)], '#a79f90', 9)
        mk = lambda n, c, fn=None, w=1024, h=2048: chapado('conf'+n, c, pil_img('conf'+n, folha(c, w, h, fn)) if fn else None, f, macio=.03); L_ = mk('lona', c, lona); s.m = mk('manga', '#413d4c'); pl = mk('pele', '#b9b0a4'); fe = mk('fer', '#2b2933'); P = lambda n, m, *a, **k: Peca('conf'+n, m, mt, *a, pai=E, **k)
        s.corpo = P('corpo', L_, 44, 64, 2.4, .013); s.gola = P('gola', s.m, 14, 40, 2.4, .010); s.pesc = P('pesc', mk('pesc', '#6a6258'), 16, 20, 2.2, .008); s.len = P('len', chapado('conflen', '#b5382f', None, '#c9aab8'), 8, 30, 2.4, .006); s.cab = P('cab', mk('cara', '#d9d2c4', cara, 1024, 1024), 22, 40, 2.7, .011); s.chap = P('capuz', s.m, 24, 40, 2.4, .010); s.br = [P('br%d' % i, s.m, 46, 26, 2.6, .010) for i in (0, 1)]; s.pal = P('pal', pl, 10, 22, 2.6, .007); s.ded = [P('d%d' % i, pl, 22, 14, 2.3, .006) for i in range(5)]; s.gar = [P('u%d' % i, fe, 6, 10, 2.2, .003) for i in range(5)]; s.leitor = [P('l%d' % i, fe, 14, 26, 3.6, .008) for i in (0, 1, 2)]; s.vis = P('vis', M2.bpy.data.materials.get('laser') or _laser(), 6, 20, 4., .001); s.pe = [P('p%d' % i, fe, 14, 24, 2.6, .008) for i in (0, 1)]
        def etq(d, w, h): d.rectangle((0, 0, w, h), fill='#e6d3a4'); d.rectangle((0, 0, w, h*.14), fill='#c8452e'); g = np.random.default_rng(8); [d.rectangle((x, h*.22, x+e, h*.52), fill='#1d1923') for x, e in zip(np.arange(w*.04, w*.46, 15), g.choice([4, 7, 10], 60))]; [d.line((w*.05, h*v, w*.42, h*v), fill='#6a5a44', width=9) for v in (.62, .72, .82)]; d.ellipse((w*.25-15, h*.93-15, w*.25+15, h*.93+15), fill='#3a2a22')
        me = mk('etq', '#e6d3a4', etq, 512, 512); ml = mk('lacre', '#c8452e'); s.tag = [(P('tg%d' % i, me, 14, 14, 5., .005), P('tf%d' % i, ml, 8, 8, 2., .003)) for i in range(6)]; ma = mk('canto', '#8a4a2c'); s.canto = [P('cn%d' % i, ma, 6, 20, 7., .010) for i in (0, 1)]; s.furo = [P('cf%d' % i, fe, 4, 16, 3., .004) for i in (0, 1)]
    def pose(s, pos=(0, 0, 0), giro=0., alto=3.3, curva=.25, lado=0., maoE=(-.75, -.6, 1.2), maoD=(.6, -.9, 1.6), alvo=(0, -1, 0), cabeca=(0, -.35, 0), abre=.35, agarra=.5, escala=1.):
        """tudo no espaço dele, frente em -y. curva = quanto ele se dobra para a frente"""
        s.raiz.location = pos; s.raiz.rotation_euler = (0, 0, giro); s.raiz.scale = (escala,)*3; h = alto; q = lambda u: V((lado*u*u, -curva*u*u*h*.42, h*u-curva*u*u*h*.12)); fr = (0, -1, .15); s.corpo.mover([q(u) for u in (0.015, .12, .28, .45, .60, .72, .80)], [(.56, .46), (.47, .39), (.37, .29), (.31, .23), (.36, .23), (.42, .24), (.30, .20)], fr, .9)
        om = q(.785); pe = q(.80); ca = q(.80)+V(cabeca)*.6+V((0, 0, h*.050)); s.pesc.mover([q(.80), q(.80)+(ca-q(.80))*.5+V((0, .03, 0)), ca+V((0, .02, .06))], [(.075, .07), (.055, .055), (.07, .07)], (0, -1, .15), .95); s.gola.mover([q(.76), q(.80), q(.80)+V((0, -.05, .11))], [(.27, .22), (.22, .19), (.23, .20)], fr, .9); s.len.mover([q(.80)+V((0, -.03, .03)), q(.80)+V((0, -.06, .10))], [(.18, .16), (.17, .15)], fr, .9)
        d = (ca-pe).normalized(); fc = V((cabeca[0]*.6, -1, -.25)); s.cab.mover([ca-d*.04, ca+d*.20, ca+d*.44, ca+d*.60], [(.105, .11), (.165, .15), (.170, .155), (.120, .11)], fc, .55); s.chap.mover([ca+d*.0+V((0, .07, 0)), ca+d*.30+V((0, .075, 0)), ca+d*.56+V((0, .06, 0)), ca+d*.69+V((0, .02, 0))], [(.15, .10), (.21, .15), (.20, .17), (.10, .11)], fc, .6)
        s.rosto = s.raiz.matrix_basis@(ca+d*.3+V((0, -.16, 0)))
        for i, m in enumerate((maoE, maoD)):
            l = -1 if i == 0 else 1; o = om+V((l*.34, 0, 0)); j, w = junta(o, V(m), .86, .86, V((l*.9, .5, .25))); s.br[i].mover(dobra(o+(o-j).normalized()*.05, j, w, .12), [(.125, .115), (.115, .105), (.10, .095), (.098, .09), (.09, .085), (.10, .09)], fr, .5); s.br[i].w = w
        w = s.br[0].w; j, _ = junta(om+V((-.34, 0, 0)), V(maoE), .86, .86, V((-.9, .5, .25))); d = (w-j).normalized(); n = V((0, 0, 1)); n = (n-d*n.dot(d)).normalized(); t = d.cross(n); s.pal.mover([w-d*.03, w+d*.08, w+d*.17], [(.055, .035), (.085, .035), (.095, .032)], n, .7)
        for k in range(5):
            a = (k-1.7)*.045 if k < 4 else -.10; b = w+d*(.17 if k < 4 else .06)+t*a*(1 if k < 4 else 1.); f1 = (d+t*(a*abre*9)-n*agarra*.35).normalized(); f2 = (d*(1-agarra)+t*(a*abre*5)-n*agarra*1.3).normalized(); L = .19 if k < 4 else .13; p1 = b+f1*L; p2 = p1+f2*L*.9; p3 = p2+(f2*(1-agarra*.4)-n*agarra*.6).normalized()*L*.8; s.ded[k].mover([b, p1, p2, p3], [(.026, .022), (.028, .024), (.024, .021), (.013, .012)], n, .7); s.gar[k].mover([p3-(p3-p2)*.12, p3+(p3-p2)*.35], [(.013, .012), (.002, .002)], n, .8)
        w = s.br[1].w; d = V(alvo).normalized(); n = V((0, 0, 1)); n = (n-d*n.dot(d)).normalized(); s.leitor[0].mover([w-d*.04, w+d*.10], [(.12, .11), (.13, .12)], n, .9); s.leitor[1].mover([w+d*.08, w+d*.34], [(.085, .075), (.075, .065)], n, .9); s.leitor[2].mover([w+d*.32, w+d*.46], [(.12, .075), (.16, .085)], n, .95); s.vis.mover([w+d*.455, w+d*.475], [(.135, .045), (.135, .045)], n, .95); s.boca = s.raiz.matrix_basis@(w+d*.48); s.mira = s.raiz.matrix_basis.to_3x3()@d
        for i, (t, fi) in enumerate(s.tag): # etiquetas de carga penduradas nas cintas do casaco: balançam atrasadas
            u = .56 if i < 3 else .285; x = (-.17, .02, .19)[i%3]*(1 if i < 3 else 1.25); o = q(u)+V((x, -(.235 if i < 3 else .315)+abs(x)*.35, 0)); v = V((lado*.05+.02*math.sin(i*2.1), -.02-.10*curva*(i%2), 0)); k = o+V((0, -.012, -.055))+v*.4; fi.mover([o, k], [(.008, .008)]*2, fr, .9); t.mover([k+V((0, 0, .012)), k+V((0, 0, -.10))+v*.7, k+V((0, 0, -.205))+v*1.6], [(.060, .005)]*2, (.25*(i%3-1), -1, .05), .95)
        for i in (0, 1): l = -1 if i == 0 else 1; c_ = om+V((l*.36, 0, .075)); s.canto[i].mover([c_-V((l*.095, 0, 0)), c_+V((l*.095, 0, 0))], [(.115, .085)]*2, (0, 0, 1), .98); s.furo[i].mover([c_+V((l*.090, 0, 0)), c_+V((l*.106, 0, 0))], [(.045, .030)]*2, (0, 0, 1), .95)
        for i in (0, 1): l = -1 if i == 0 else 1; s.pe[i].mover([(l*.17, .10, .05), (l*.18, -.20, .05), (l*.19, -.46, .035)], [(.09, .06), (.10, .06), (.07, .035)], (0, 0, 1), .7)
        return s
def _laser():
    s = No('laser'); return s.fim(s.n('ShaderNodeEmission', {0: srgb('#ff2414'), 1: 9.}).outputs[0])
def luz_unica():
    """um só grupo de nós guarda direção, cor e brilho da luz do desenho para TODAS as peças: mudar a luz custa 3 valores em vez de centenas. Chame depois de criar todo o elenco e de liga_na_luz()"""
    if 'luz_gente' in bpy.data.node_groups: return
    g = bpy.data.node_groups.new('luz_gente', 'ShaderNodeTree'); [g.interface.new_socket(n, in_out='OUTPUT', socket_type=k) for n, k in (('dir', 'NodeSocketVector'), ('cor', 'NodeSocketColor'), ('brilho', 'NodeSocketFloat'))]; sa = g.nodes.new('NodeGroupOutput'); c, r, v = g.nodes.new('ShaderNodeCombineXYZ'), g.nodes.new('ShaderNodeRGB'), g.nodes.new('ShaderNodeValue'); c.name, r.name, v.name = 'dir', 'cor', 'brilho'; r.outputs[0].default_value = (1, 1, 1, 1); v.outputs[0].default_value = .6; [setattr(c.inputs[i], 'default_value', q) for i, q in enumerate(V((-.72, -.62, .30)).normalized())]; [g.links.new(x.outputs[0], sa.inputs[i]) for i, x in enumerate((c, r, v))]
    for n in M.LZ:
        m = bpy.data.materials.get(n)
        if not m: continue
        t = m.node_tree; q = t.nodes.new('ShaderNodeGroup'); q.node_tree = g
        for x in list(t.nodes):
            if x.type == 'COMBXYZ': [t.links.new(q.outputs[0], l.to_socket) for l in list(x.outputs[0].links)]
            elif x.type == 'RGB' and x.label == 'ambiente': [t.links.new(q.outputs[1], l.to_socket) for l in list(x.outputs[0].links)]
            elif x.type == 'EMISSION' and x.label == 'emite': t.links.new(q.outputs[2], x.inputs[1])
def luz_desenho(d, cor=None):
    """vira a sombra desenhada: d = de onde vem a luz, no mundo"""
    if 'luz_gente' in bpy.data.node_groups:
        N_ = bpy.data.node_groups['luz_gente'].nodes; [setattr(N_['dir'].inputs[i], 'default_value', q) for i, q in enumerate(V(d).normalized())]
        if cor: N_['cor'].outputs[0].default_value = srgb(cor)
        return
    for n in M.LZ:
        m = bpy.data.materials.get(n)
        if not m: continue
        for x in m.node_tree.nodes:
            if x.type == 'COMBXYZ':
                for i, v in enumerate(V(d).normalized()): x.inputs[i].default_value = v
        if cor: M.LZ[n].default_value = srgb(cor)
def liga_na_luz(emite=.6, recebe=.2):
    for nome in M.LZ:
        t = bpy.data.materials[nome].node_tree if nome in bpy.data.materials else None
        if not t: continue
        e = next(n for n in t.nodes if n.type == 'EMISSION'); so = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); c = e.inputs[0].links[0].from_socket; e.inputs[1].default_value = emite; e.label = 'emite'; m = t.nodes.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = 'MULTIPLY'; m.inputs[0].default_value = 1; m.inputs[7].default_value = (recebe,)*3+(1,); t.links.new(c, m.inputs[6]); b = t.nodes.new('ShaderNodeBsdfDiffuse'); t.links.new(m.outputs[2], b.inputs[0]); a = t.nodes.new('ShaderNodeAddShader'); t.links.new(e.outputs[0], a.inputs[0]); t.links.new(b.outputs[0], a.inputs[1]); t.links.new(a.outputs[0], so.inputs[0])
def brilho_gente(v):
    if 'luz_gente' in bpy.data.node_groups: bpy.data.node_groups['luz_gente'].nodes['brilho'].outputs[0].default_value = v; return
    for n in M.LZ:
        m = bpy.data.materials.get(n)
        if m: [setattr(x.inputs[1], 'default_value', v) for x in m.node_tree.nodes if x.type == 'EMISSION' and x.label == 'emite']

class Bigorna:
    """cachorro feito de peças: corpo de tanque de gasolina, cara de farol, orelhas de chapa, rabo de antena. Fica em 4 patas ou sentado; segue um ponto com a cabeça e ilumina o que olha"""
    def __init__(s):
        import doca9 as d9; B = d9.Bloco; sc = bpy.context.scene; s.raiz = bpy.data.objects.new('bigorna', None); sc.collection.objects.link(s.raiz); lar, cre = (1.5, .95, .55), (1.25, 1.2, 1.05)
        def pc(b, nome, pai=None): o = b.obj(nome); o.parent = pai or s.raiz; return o
        b = B(); b.rolo('lata', (0, -.24, 0), (0, .24, 0), .150, 18, lar); d9.bola(b, 'lata', (0, -.24, 0), .150, lar, 18); d9.bola(b, 'lata', (0, .24, 0), .150, lar, 18); [b.rolo('ferro', (0, y-.012, 0), (0, y+.012, 0), .158, 18, 1.2) for y in (-.15, .15)]; b.rolo('zinco', (0, .02, .14), (0, .02, .19), .045, 10, 1.3); [b.rolo('breu', (x, -.06+.05*k, .02), (x*1.02, -.06+.05*k, .02), .014, 6) for x in (-.152, .152) for k in range(4)]; s.corpo = pc(b, 'big_corpo')
        b = B(); b.rolo('pano', (0, -.02, -.045), (0, .02, .02), .120, 14, (.80, .10, .06)); b.rolo('faixa', (0, -.12, -.10), (0, -.14, -.10), .035, 10); s.col = pc(b, 'big_coleira', s.corpo); s.col.location = (0, -.30, .10)
        b = B(); b.rolo('lata', (0, .10, .02), (0, -.12, .02), .150, 20, lar, .165); d9.bola(b, 'lata', (0, .10, .02), .150, lar, 18); b.rolo('ferro', (0, -.115, .02), (0, -.150, .02), .172, 20, 1.5); b.rolo('zinco', (0, -.10, -.06), (0, -.27, -.075), .072, 14, cre, .060); d9.bola(b, 'breu', (0, -.285, -.045), .034, 1., 9); [(b.poe('zinco', [(sx*.055, .03, .14), (sx*.165, .05, .06), (sx*.19, .05, .37), (sx*.055, .065, .14), (sx*.165, .085, .06), (sx*.19, .075, .37)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], cre)) for sx in (-1, 1)]; [d9.bola(b, 'pano', (sx*.066, -.150, .070), .046, (.95, .95, .92), 10) for sx in (-1,)]; [d9.bola(b, 'breu', (sx*.066, -.190, .070), .022, 1., 8) for sx in (-1,)]; s.cab = pc(b, 'big_cabeca', s.corpo)
        b = B(); b.rolo('farol', (.066, -.150, .070), (.066, -.172, .070), .058, 14); s.olho = pc(b, 'big_farol', s.cab); b = B(); b.rolo('zinco', (0, 0, 0), (0, -.15, -.012), .052, 12, cre, .044); b.caixa('pano', (-.022, -.17, .012), (.022, -.04, .022), (.85, .22, .22)); s.queixo = pc(b, 'big_queixo', s.cab); s.queixo.location = (0, -.10, -.125)
        s.pernas = []
        for x, y in ((-.10, -.19), (.10, -.19), (-.10, .20), (.10, .20)): b = B(); b.rolo('ferro', (0, 0, .02), (0, 0, -.13), .036, 9, 1.4); b.rolo('zinco', (0, 0, -.12), (0, -.01, -.25), .024, 8, 1.4); b.rolo('lata', (0, -.02, -.235), (0, -.02, -.27), .048, 10, lar); o = pc(b, 'big_perna', s.corpo); o.location = (x, y, -.08); s.pernas.append(o)
        b = B(); b.rolo('ferro', (0, 0, 0), (0, .06, .24), .010, 6, 1.6); d9.bola(b, 'verm', (0, .06, .25), .030, 1., 8); s.rabo = pc(b, 'big_rabo', s.corpo); s.rabo.location = (0, .36, .06); l = bpy.data.lights.new('big_luz', 'SPOT'); l.energy = 26; l.color = (1., .86, .62); l.spot_size = 1.1; l.spot_blend = .8; l.shadow_soft_size = .04; s.luz = bpy.data.objects.new('big_luz', l); sc.collection.objects.link(s.luz); s.luz.parent = s.cab; s.luz.location = (.066, -.22, .070); s.luz.rotation_euler = (math.radians(90), 0, math.pi)
    def pose(s, pos, giro, alvo=None, t=0., senta=0., late=0., abana=1., pata=0.):
        """alvo = ponto do mundo para onde olha; senta 0..1; late 0..1 abre a boca; pata 0..1 levanta a da frente"""
        s.raiz.location = pos; s.raiz.rotation_euler = (0, 0, giro); s.corpo.location = (0, 0, .35-.06*senta+.006*math.sin(t*5)); s.corpo.rotation_euler = (-.62*senta, 0, 0); s.cab.location = (0, -.40, .22)
        for i, o in enumerate(s.pernas): o.rotation_euler = ((.62*senta-(1.1*pata if i == 0 else 0)) if i < 2 else (-.95*senta), 0, 0)
        W = (s.raiz.matrix_basis@s.corpo.matrix_basis@Matrix.Translation((0, -.40, .22))); q = (0, 0, 0)
        if alvo is not None: d = (s.raiz.matrix_basis@s.corpo.matrix_basis).to_3x3().inverted()@(V(alvo)-W.translation); d.normalize(); q = (max(-.7, min(.9, math.asin(max(-1, min(1, d.z))))), 0, max(-1.25, min(1.25, math.atan2(d.x, -d.y))))
        s.cab.rotation_euler = Euler((-q[0] if False else -q[0]*1., .10*math.sin(t*1.3), q[2])); s.queixo.rotation_euler = (.10+.45*late, 0, 0); s.rabo.rotation_euler = (-.2, abana*.65*math.sin(t*15), 0); return s
