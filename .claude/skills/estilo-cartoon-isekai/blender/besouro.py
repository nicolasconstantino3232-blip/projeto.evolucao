"""BESOURO-BIGORNA: monstro original. Regra M2/M3: mais detalhe que o herói, corpo escuro e áspero que recebe a luz da cena, e só a brasa acende.
Olha para -Y, ~2,6 m. b = Besouro(); b.pose(f, pos, giro, vira, anda, raiva=0..1)"""
from modelo import *; import floresta as fl
def _tex(nome, base, claro, ferrugem, s, W=1024, H=1024, racha=.075, sulcos=0):
    k = lambda h: np.array(srgb8(h), float); r = lambda a, b, q: fl.ruido(W, H, a, b, s+q); n = r(70, 70, 1); m = r(22, 22, 2); g = r(3, 3, 3); fio = r(26, 1.3, 4)
    im = k(base)*(1+.16*n+.11*m+.05*g+.05*fio)[..., None]; fe = np.clip((r(55, 40, 5)+.45*m-.85)/.25, 0, 1)[..., None]; im = im+(k(ferrugem)*(1+.12*m)[..., None]-im)*fe*.75
    a = r(16, 16, 6); relevo = np.roll(a, 5, 0)-np.roll(a, -5, 0); im = im*(1-.20*np.clip(relevo, -1.2, 1.2))[..., None]     # amassados de martelo
    if sulcos: v = np.abs(np.sin(np.arange(H)/H*np.pi*sulcos))[:, None]; im = im*(1-.60*np.clip((.20-v)/.20, 0, 1)+.22*np.clip((v-.90)/.10, 0, 1))[..., None]
    risc = np.clip((r(34, 1.0, 7)-2.3)/.3, 0, 1)[..., None]; im = im+(k(claro)-im)*risc*.8
    c = np.minimum(np.abs(r(46, 60, 8)), np.abs(r(60, 38, 9))*1.15)+.05*np.abs(r(6, 6, 10)); zona = np.clip((r(120, 120, 11)-.80)/.4, 0, 1); d = c/(racha*zona+1e-3); borda = np.clip(2.1-d, 0, 1)[..., None]; nuc = np.clip(1-d, 0, 1)[..., None]
    im = im*(1-.82*borda); br = np.clip(nuc*1.6, 0, 1)*k('#ff7a1c')+np.clip(nuc*2-1, 0, 1)*(k('#ffe08a')-k('#ff7a1c'))+np.clip(3.4-d, 0, 1)[..., None]*zona[..., None]*k('#4a1206')*.5
    f = lambda x: Image.fromarray(x.clip(0, 255).astype('uint8')); alt = (150+34*a[..., None]-120*borda-10*g[..., None])*np.ones(3); return pil_img(nome+'_c', f(im)), pil_img(nome+'_b', f(br)), pil_img(nome+'_a', f(alt))
def srgb8(h): h = h.lstrip('#'); return [int(h[i:i+2], 16) for i in (0, 2, 4)]
def ferro(nome, base, claro='#a9a2cc', ferrugem='#6a3a30', s=1, brilho=5., lustro=.22, esc=(1, 1), sulcos=0, racha=.075):
    c, b, a = _tex(nome, base, claro, ferrugem, s, sulcos=sulcos, racha=racha); a.colorspace_settings.name = 'Non-Color'; q = No(nome); uv = q.n('ShaderNodeVectorMath', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0], 1: (*esc, 1)}, operation='MULTIPLY').outputs[0]; T = lambda i: q.n('ShaderNodeTexImage', {0: uv}, image=i).outputs[0]
    n = q.n('ShaderNodeBump', {'Height': T(a), 'Strength': .75, 'Distance': .03}).outputs[0]; cor = T(c); fr = q.conta('POWER', q.n('ShaderNodeLayerWeight', {0: .35, 1: n}).outputs[1], 2.2); d = q.n('ShaderNodeBsdfDiffuse', {0: cor, 'Normal': n}).outputs[0]; g = q.n('ShaderNodeBsdfGlossy', {0: (.80, .82, 1, 1), 'Roughness': .34, 'Normal': n}).outputs[0]
    sh = q.n('ShaderNodeMixShader', {0: q.conta('MULTIPLY', q.conta('ADD', fr, .25), lustro), 1: d, 2: g}).outputs[0]; forca = q.n('ShaderNodeValue', label='brasa'); forca.outputs[0].default_value = brilho; sh = q.n('ShaderNodeAddShader', {0: sh, 1: q.n('ShaderNodeEmission', {0: T(b), 1: forca.outputs[0]}).outputs[0]}).outputs[0]; m = q.fim(fl.com_nevoa(q, sh)); BRASA.append((forca.outputs[0], brilho)); return m
BRASA = []
def traco_leve(cor='#1d1428'):
    """contorno que só a câmera enxerga: em peça com luz de verdade, o traço comum faria sombra nela mesma"""
    q = No('traco_leve'); g = q.n('ShaderNodeNewGeometry').outputs['Backfacing']; c = q.n('ShaderNodeLightPath').outputs['Is Camera Ray']; ve = q.conta('MULTIPLY', c, q.conta('SUBTRACT', 1., g)); return q.fim(q.n('ShaderNodeMixShader', {0: ve, 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: srgb(cor)}).outputs[0]}).outputs[0])
class Besouro:
    def __init__(s):
        col = bpy.context.scene.collection; E = s.raiz = bpy.data.objects.new('besouro', None); col.objects.link(E); mt = traco_leve(); BRASA.clear(); R = s.rng = np.random.default_rng(5)
        me = ferro('b_elitro', '#4c4574', s=11, esc=(1.1, 1), sulcos=6, racha=.085); mp = ferro('b_peito', '#463e68', s=31, esc=(1.4, 1), racha=.075); mc = ferro('b_corpo', '#3d3656', s=51, esc=(1, 1), racha=.05); ml = ferro('b_pata', '#3a334e', s=71, esc=(1, 1), racha=.035, lustro=.30); mh = ferro('b_chifre', '#332c3e', claro='#c9bfa8', s=91, brilho=6., lustro=.45, esc=(1, 1), racha=.06)
        q = No('b_brasa'); u = q.n('ShaderNodeTexNoise', {'Vector': q.n('ShaderNodeTexCoord').outputs['Object'], 'Scale': 7., 'Detail': 3.}).outputs[0]; f = q.n('ShaderNodeValue', label='brasa'); f.outputs[0].default_value = 2.6; BRASA.append((f.outputs[0], 2.6)); mb = q.fim(q.n('ShaderNodeEmission', {0: q.rampa(u, [(.35, srgb('#5a1206')), (.52, srgb('#ff6a14')), (.68, srgb('#ffd36a'))]), 1: f.outputs[0]}).outputs[0]); s.mb = mb
        def placa(nome, fun, A, B, mat, desl=None, esp=.045, fecha=False, traco=.010, fora=(0, .3, .5)):
            U, W = np.meshgrid(np.linspace(0, 1, A+1), np.linspace(0, 1, B+1), indexing='ij'); P = np.stack(np.broadcast_arrays(*fun(U, W)), -1).astype(float); N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); N /= np.linalg.norm(N, axis=-1, keepdims=True)+1e-9; sg = np.sign(((P-np.array(fora))*N).sum(-1).mean()) or 1; N *= sg
            if desl is not None: P = P+N*desl(U, W)[..., None]
            C = B+1; F = [(i*C+j, (i+1)*C+j, (i+1)*C+j+1, i*C+j+1)[::int(sg)] for i in range(A) for j in range(B)]; o = malha(nome, P.reshape(-1, 3), F, mat, np.stack([U, W], -1).reshape(-1, 2), pai=E)
            if esp: x = o.modifiers.new('esp', 'SOLIDIFY'); x.thickness = esp; x.offset = -1
            tracar(o, mt, traco); return o
        nz = lambda a, b, k: .5*np.sin(a*13+b*7+k)+.3*np.sin(a*29-b*17+2*k)+.2*np.sin(a*51+b*43+k)
        # élitros: duas metades com fresta de brasa no meio; borda lascada
        for l in (-1, 1):
            def el(u, v, l=l):
                w = .84*np.clip(1-np.abs((u-.36)/.70)**2.5, 0, 1)**.55; h = .80*np.clip(1-np.abs((u-.30)/.74)**2.3, 0, 1)**.55; a = v*1.92; dent = .035*np.abs(np.sin(u*24+l))*(v > .97); return l*(.022+.05*np.clip(u-.72, 0, 1)*1.6+w*np.sin(a)*(1+.07*v**6)), -.50+1.86*u-.10*np.cos(a)*(u > .5)*(u-.5), .50+h*np.cos(a)*np.where(a > 1.57, .55, 1)+dent
            placa('elitro', el, 80, 72, me, lambda u, v: .030*np.abs(np.sin(v*np.pi*6))**.55+.012*nz(u*2, v*2, 1)-.02+.05*np.exp(-((v-.93)/.05)**2))
        g = placa('miolo', lambda u, v: ((.06+.40*np.sin(u*3.1))*np.sin(v*6.283), -.34+1.45*u, .72+(.04+.34*np.sin(np.clip(u*3.1+.25, 0, 3.1)))*np.cos(v*6.283)), 24, 28, mb, esp=0, traco=0)
        placa('ventre', lambda u, v: ((.12+.62*np.sin(.25+u*2.6)**.7)*np.cos(v*6.283), -.62+1.78*u, .47+.26*np.sin(v*6.283)*(.4+.6*np.sin(.25+u*2.6))), 60, 44, mc, lambda u, v: .040*np.abs(np.sin(u*np.pi*6))**.5, esp=0)
        # escudo do peito: aba larga, lascada, com calombos
        def pe(u, v): a = (v-.5)*3.7; w = (.60+.18*np.sin(u*2.7))*(1+.10*np.abs(np.sin(a))**8); return w*np.sin(a), -1.06+.74*u-.16*np.cos(a)*(1-u), .47+(.34+.40*np.sin(.35+u*1.9)**1.2)*np.cos(a)*np.where(np.abs(a) > 1.57, .5, 1)
        placa('peito', pe, 56, 90, mp, lambda u, v: .020*nz(u, v*2.6, 3)+.075*np.exp(-((u-.45)/.16)**2)*(np.exp(-((v-.36)/.045)**2)+np.exp(-((v-.64)/.045)**2))+.045*np.exp(-((u-.93)/.06)**2)*(1+.5*np.sin(v*60))+.04*np.exp(-((u-.05)/.05)**2), esp=.06, fora=(0, -.7, .4))
        # cabeça em cunha, com testa pesada
        def ca(u, v): a = v*6.283; r = np.sin(u*np.pi)**.62; return .37*r*np.sign(np.cos(a))*np.abs(np.cos(a))**.8*(1.05-.35*u), -.92-.66*u, .47-.07*u+.25*r*np.sign(np.sin(a))*np.abs(np.sin(a))**.75*(1-.25*u)
        placa('cabeca', ca, 44, 60, mc, lambda u, v: .016*nz(u*1.6, v*2.2, 5)+.06*np.exp(-((u-.52)/.10)**2)*np.exp(-((v-.25)/.17)**2), esp=0, fora=(0, -1.25, .45))
        def esfera(n, m, c, r, tr=0, gira=(0, 0, 0)): o = malha(n, [(math.sin(a)*math.cos(b), math.sin(a)*math.sin(b), math.cos(a)) for a in np.linspace(0, math.pi, 13) for b in np.linspace(0, 6.283, 25)[:-1]], [(i*24+j, (i+1)*24+j, (i+1)*24+(j+1) % 24, i*24+(j+1) % 24) for i in range(12) for j in range(24)], m, pai=E); o.location = c; o.scale = r; o.rotation_euler = gira; tr and tracar(o, mt, tr); return o
        q = No('b_olho'); p = q.n('ShaderNodeSeparateXYZ', {0: q.n('ShaderNodeTexCoord').outputs['Object']}); x, z = p.outputs[0], p.outputs[2]; d = q.conta('SQRT', q.conta('ADD', q.conta('MULTIPLY', x, x), q.conta('MULTIPLY', z, z))); c = q.rampa(d, [(.0, srgb('#fff0a0')), (.45, srgb('#ffc23a')), (.78, srgb('#e8600f')), (.95, srgb('#3a0f0a'))]); fenda = q.conta('GREATER_THAN', q.conta('ADD', q.conta('ABSOLUTE', x), q.conta('MULTIPLY', q.conta('MULTIPLY', z, z), .22)), .17); mo = q.fim(q.n('ShaderNodeEmission', {0: q.mistura(fenda, srgb('#160a10'), c), 1: 1.25}).outputs[0])
        P = lambda nome, m, pts, rs, up=(0, 0, 1), A=18, B=12, tr=.008: Peca(nome, m, mt, A, B, 2.2, tr, E).mover([V(x) for x in pts], rs, up)
        for l in (-1, 1):
            esfera('olho', mo, (l*.225, -1.36, .545), (.092, .060, .085), .008, (.10, 0, l*.42)); esfera('orbita', mc, (l*.230, -1.315, .548), (.125, .06, .115), .008, (.1, 0, l*.42))
            P('testa', mp, [(l*.05, -1.46, .60), (l*.20, -1.47, .645), (l*.33, -1.38, .73), (l*.40, -1.22, .82)], [(.05, .045), (.058, .045), (.045, .04), (.006, .006)])   # sobrancelha de placa que vira espinho
            P('mand', mh, [(l*.17, -1.46, .36), (l*.36, -1.66, .32), (l*.36, -1.92, .33), (l*.13, -2.06, .37)], [(.095, .075), (.085, .06), (.06, .045), (.008, .008)], A=26, B=14, tr=.010)
            for k, (a, b, c) in enumerate(((.335, -1.74, .325), (.35, -1.86, .33), (.29, -1.97, .345))): P('dente', mh, [(l*a, b, c), (l*(a-.10), b-.015, c+.005), (l*(a-.16), b-.05, c+.01)], [(.036, .03), (.022, .02), (.003, .003)], A=8, B=8, tr=.006)
            P('antena', ml, [(l*.27, -1.42, .47), (l*.52, -1.60, .60), (l*.66, -1.78, .54)], [(.022, .022), (.016, .016), (.02, .02)], A=16, B=8, tr=.006)
            for k in range(3): P('leque', ml, [(l*(.64+.02*k), -1.76-.02*k, .55), (l*(.70+.05*k), -1.86, .59-.05*k), (l*(.72+.07*k), -1.93+.03*k, .60-.08*k)], [(.014, .03), (.016, .04), (.008, .012)], A=8, B=8, tr=.005)
            P('palpo', ml, [(l*.08, -1.52, .32), (l*.12, -1.64, .25), (l*.08, -1.72, .20)], [(.028, .028), (.022, .022), (.012, .012)], A=8, B=8, tr=.005)
            for y, z, c in ((-.86, .50, .17), (-.62, .46, .20)): P('esporao', mh, [(l*.70, y, z), (l*(.70+c*.6), y-.05, z+.03), (l*(.70+c), y-.16, z+.10)], [(.065, .055), (.04, .035), (.004, .004)], A=10, B=10, tr=.007)
        # chifre-bigorna: anelado, farpa atrás, ponta lascada em forquilha
        an = lambda n, a, b: [(a+(b-a)*(i/(n-1))+.012*(i % 2), a*.92+(b-a)*(i/(n-1))+.012*(i % 2)) for i in range(n)]
        P('chifre', mh, [(0, -1.22, .62), (0, -1.55, .84), (0, -1.76, 1.14), (0, -1.80, 1.46)], an(19, .165, .070), (1, 0, 0), 60, 22, .012)
        for l in (-1, 1): P('ponta', mh, [(l*.01, -1.79, 1.40), (l*.09, -1.79, 1.56), (l*.20, -1.72, 1.70)], [(.066, .06), (.045, .04), (.004, .004)], (0, 1, 0), 14, 12, .009)
        P('farpa', mh, [(0, -1.58, 1.02), (0, -1.46, 1.16), (0, -1.40, 1.32)], [(.06, .05), (.035, .03), (.003, .003)], (1, 0, 0), 12, 10, .008); P('crista', mh, [(0, -.78, 1.10), (0, -.92, 1.28), (0, -1.10, 1.36)], [(.10, .08), (.055, .05), (.004, .004)], (1, 0, 0), 14, 12, .009)
        # sujeira viva: musgo e folhas presas nas costas; pelos duros na borda
        cs = [srgb(c) for c in ('#3f5a26', '#587a2c', '#86a03a', '#2f4722')]; L = []
        for _ in range(620):
            c = [(.34, .52, 1.10), (-.46, .10, 1.02), (.10, .98, .92)][R.integers(3)]; x, y = c[0]+R.normal(0, .11), c[1]+R.normal(0, .15); u = np.clip((y+.50)/1.86, .02, .98); w = .84*(1-abs((u-.36)/.70)**2.5)**.55 if abs((u-.36)/.70) < 1 else 0; h = .80*max(0, 1-abs((u-.30)/.74)**2.3)**.55
            if abs(x) > w*.9: continue
            z = .50+h*math.sqrt(max(0, 1-(x/w)**2))+.012; t = tuple(np.append(np.array(cs[R.integers(4)][:3])*R.uniform(.7, 1.3), 1)); L.append(((x, y, z), fl.rot(R.normal(0, .5)-(y-.2)*.5, x*1.1+R.normal(0, .4), R.uniform(0, 6.28)), R.uniform(.016, .034), t, 1))
        for x, y, z, c in ((.30, .30, 1.27, '#c9702c'), (-.38, .55, 1.17, '#e0a03a'), (.05, -.62, 1.22, '#a4552a')): L.append(((x, y, z), fl.rot(.15-(y*.4), x*.9, x*9), .10, srgb(c), 0))
        o = fl.folhas('musgo', L, fl.mat_folha('musgo', .1)); o.parent = E
        vs, fs = [], []
        for _ in range(260):
            l = R.choice([-1, 1]); a = R.uniform(-1.02, -.3); p = np.array([l*(.62+.10*math.sin((a+1.06)*3.4)), a, .37+R.uniform(-.02, .06)]); d = np.array([l*R.uniform(.3, 1), R.normal(-.2, .3), R.uniform(-1.2, -.3)]); d = d/np.linalg.norm(d)*R.uniform(.05, .13); b = len(vs); vs += [tuple(p+(0, .005, 0)), tuple(p-(0, .005, 0)), tuple(p+d)]; fs.append((b, b+1, b+2))
        q = No('pelo'); malha('pelos', vs, fs, q.fim(q.n('ShaderNodeBsdfDiffuse', {0: srgb('#1c1420')}).outputs[0]), pai=E)
        # patas: quadril, coxa grossa, canela serrilhada, pé em gomos e duas garras
        s.pe = [(i, l, dict(coxa=Peca('coxa', ml, mt, 22, 16, 2.2, .010, E), canela=Peca('canela', ml, mt, 26, 16, 2.2, .010, E), junta=Peca('junta', mb, mt, 8, 12, 2.2, .008, E), tarso=Peca('tarso', ml, mt, 26, 10, 2.2, .007, E), esp=[Peca('esp', mh, mt, 8, 8, 2.2, .006, E) for _ in range(5)], garra=[Peca('garra', mh, mt, 10, 8, 2.2, .006, E) for _ in range(2)])) for i in range(3) for l in (-1, 1)]
        d = bpy.data.lights.new('forja', 'POINT'); d.energy = 10; d.color = srgb('#ff7a28')[:3]; d.shadow_soft_size = .25; s.luz = bpy.data.objects.new('forja', d); s.luz.location = (0, -.2, .20); s.luz.parent = E; col.objects.link(s.luz); s.pose()
    def pose(s, f=0., pos=(0, 0, 0), giro=0., vira=0., anda=1., raiva=.6):
        s.raiz.location = pos; s.raiz.rotation_euler = Euler((0, vira, giro)); pulso = (.55+.75*raiva)*(1+.14*math.sin(f*.35))
        for n, b in BRASA: n.default_value = b*pulso
        s.luz.data.energy = 14*pulso; lz = lambda a, b, k: V(a).lerp(V(b), k)
        for i, l, p in s.pe:
            ph = f*.7+(i+(l > 0))*math.pi; dy = .16*math.cos(ph)*anda; up = max(0, math.sin(ph))*.14*anda; y = -.66+.56*i; ab = (-.30, .02, .42)[i]; q = V((l*.46, y, .40)); j = V((l*(.98+.05*i), y+ab*.55+dy*.4, .80+up*.5)); t = V((l*(1.22+.04*i), y+ab+dy, .13+up)); pe = V((l*(1.40+.04*i), y+ab*1.25+dy-.10, .035+up)); fora = V((0, -1, .2))
            p['coxa'].mover([q, lz(q, j, .5)+V((0, 0, .05)), j], [(.085, .08), (.125, .105), (.115, .095), (.07, .065)], fora); p['canela'].mover([j+V((-l*.02, 0, .03)), lz(j, t, .45)+V((l*.05, 0, 0)), t], [(.078, .07), (.062, .055), (.070, .06), (.090, .075)], fora); p['junta'].mover([lz(q, j, .93), lz(j, t, .06)], [(.076, .072), (.074, .070)], fora)
            p['tarso'].mover([t, lz(t, pe, .5)+V((0, 0, .015)), pe], [(.050, .045), (.030, .028), (.046, .04), (.026, .024), (.040, .034), (.022, .02)], fora); e = V((l, 0, 0)); ax = (t-j).normalized()
            for k, h in enumerate(p['esp']): b = lz(j, t, .28+.17*k)+e*.045; h.mover([b, b+e*.055+ax*.03, b+e*(.085+.02*k)+ax*.09], [(.030, .026), (.018, .016), (.002, .002)], fora)
            for k, h in enumerate(p['garra']): z = (-1, 1)[k]*.05; h.mover([pe, pe+V((l*.06, z-.03, .02)), pe+V((l*.10, z*1.5-.05, -.03))], [(.022, .02), (.016, .014), (.002, .002)], fora)
        return s
