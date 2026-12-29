"""A CIDADE: avenida comercial ao pôr do sol com a masmorra brotada no meio do asfalto. Metros; o portão da masmorra fica em y = 22..26 e a avenida corre para +y (o sol se põe no fim dela).
import cidade as ci; ci.cidade()  ·  ci.hora('rua'|'fogo'|'escuro'|'sol')  ·  ci.vive(t)  ·  prova: CAM='((x,y,z),(x,y,z),lente)' python cidade.py saida.png largura"""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, '..', '..', 'blender'))
from base import *; import floresta as fl, cenarios as ce, doca9 as d9, cinema as cin, pintura; from doca9 import Bloco, MT, por, bola, RND, _img; from texturas import lista; from modelo import pil_img; from PIL import Image, ImageDraw
PI = math.pi; NEV, BAI, SOLTO, GENTE_, LUZ_, LOJA_ = [], [], {}, [], {}, []; COR_LOJA = ('#ffb868', '#ff9a50', '#a87aff', '#ffd89a', '#ff9a58', '#ffb468', '#ffe4b0', '#ffd08a'); H = lambda h, k=1.: tuple(np.array(srgb(h)[:3])*k); esc_ = lambda g, *L: L[int(g.integers(len(L)))]
# ---------- materiais ----------
def parede(nome, im, esc, claro=1., relevo=.4, brilho=0., al=None, mapa=None):
    s = No(nome); p = s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeNewGeometry').outputs['Position'], 1: (1/esc,)*3}, operation='MULTIPLY').outputs[0]; tx = lambda i: s.n('ShaderNodeTexImage', {0: p}, image=i, projection='BOX', projection_blend=.12).outputs[0]
    t = tx(im); P = s.n('ShaderNodeNewGeometry').outputs['Position']; es = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: P, 1: (1.3, 1.3, .11)}, operation='MULTIPLY').outputs[0], 'Scale': 1., 'Detail': 4.}).outputs[0]; ma = s.n('ShaderNodeTexNoise', {'Vector': P, 'Scale': .16, 'Detail': 3.}).outputs[0]
    c = s.mistura(1., t, s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY'); c = s.mistura(1., c, (claro, claro, claro, 1), 'MULTIPLY'); c = s.mistura(1., c, s.rampa(es, [(.34, (.55, .48, .52)), (.50, (1, 1, 1))]), 'MULTIPLY'); c = s.mistura(1., c, s.rampa(ma, [(.34, (.78, .74, .84)), (.62, (1.1, 1.06, 1.0))]), 'MULTIPLY')
    c = s.mistura(1., c, s.rampa(s.n('ShaderNodeAmbientOcclusion', {'Distance': .8}, samples=2).outputs[1], [(.15, (.34, .26, .38)), (.8, (1, 1, 1))]), 'MULTIPLY'); n0 = {'Normal': cin.normais(s, mapa, p, relevo*1.5)} if mapa else {}; n = s.n('ShaderNodeBump', {'Height': s.n('ShaderNodeRGBToBW', {0: tx(al) if al else t}).outputs[0], 'Strength': relevo*(.5 if mapa else 1.), 'Distance': .03, **n0}).outputs[0]; ru = cin.rugoso(s, mapa, p, .30, .90) if mapa else .6; sh = s.n('ShaderNodeBsdfDiffuse', {0: c, 'Normal': n}).outputs[0]
    if brilho: sh = s.n('ShaderNodeMixShader', {0: s.rampa(ma, [(.44, (brilho*.35,)*3), (.56, (brilho,)*3)]), 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {0: (.95, .9, .95, 1), 'Roughness': s.rampa(ma, [(.44, (.42,)*3), (.56, (.10,)*3)]), 'Normal': n}).outputs[0]}).outputs[0]
    else: sh = s.n('ShaderNodeMixShader', {0: s.conta('ADD', .03, s.conta('MULTIPLY', s.n('ShaderNodeLayerWeight', {0: .12, 'Normal': n}).outputs[0], .5)), 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, .97, .94, 1), 'Roughness': ru, 'Normal': n}).outputs[0]}).outputs[0]
    return s.fim(fl.com_nevoa(s, sh))
def tinta(nome, brilho=0., rug=.3): # cor chapada da malha, com sombra de contato e um leve desgaste
    s = No(nome); c = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; c = s.mistura(1., c, s.rampa(s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeNewGeometry').outputs['Position'], 'Scale': 1.9, 'Detail': 4.}).outputs[0], [(.34, (.80, .76, .84)), (.56, (1.04, 1.02, 1.))]), 'MULTIPLY'); c = s.mistura(1., c, s.rampa(s.n('ShaderNodeAmbientOcclusion', {'Distance': .35}, samples=2).outputs[1], [(.2, (.42, .32, .46)), (.8, (1, 1, 1))]), 'MULTIPLY'); sh = s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]
    if brilho: sh = s.n('ShaderNodeMixShader', {0: s.conta('ADD', brilho*.5, s.conta('MULTIPLY', s.n('ShaderNodeLayerWeight', {0: .25}).outputs[1], brilho*1.6)), 1: sh, 2: s.n('ShaderNodeBsdfGlossy', {0: (1, .96, .92, 1), 'Roughness': rug}).outputs[0]}).outputs[0]
    return s.fim(fl.com_nevoa(s, sh))
def vidro_mat(): # vidro apagado: espelha o céu, com o azul da sala no fundo
    s = No('vid'); c = s.mistura(1., srgb('#3a4a78'), s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0], 'MULTIPLY'); f = s.n('ShaderNodeLayerWeight', {0: .5}).outputs[1]; return s.fim(fl.com_nevoa(s, s.n('ShaderNodeMixShader', {0: s.conta('ADD', .34, s.conta('MULTIPLY', f, .5)), 1: s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0], 2: s.n('ShaderNodeBsdfGlossy', {0: (.86, .88, 1, 1), 'Roughness': .06}).outputs[0]}).outputs[0]))
def acesa(nome, f, nev=.45): return d9.aceso(nome, '#ffffff', f, nev)   # a cor vem da malha
def comodo(nome, arq, nx, ny, dim, f=1.6, d0=2.6, joga=3.):
    """vidro com um cômodo de verdade atrás (fotos de comodos.py). A cor do vértice guarda onde o vidro fica no cômodo: R = largura, G = altura, B = qual cômodo. O raio de visão entra, acha parede, chão, teto ou fundo, e lê a foto nesse ponto: a vista muda conforme a câmera passa. Por cima, o reflexo do vidro"""
    s = No(nome); K = s.conta; W, A_, D = dim; at = s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]; r, g, b = s.n('ShaderNodeSeparateColor', {0: at}).outputs[:3]; X = K('MULTIPLY', K('SUBTRACT', r, .5), W); Z = K('MULTIPLY', g, A_)
    d = s.n('ShaderNodeVectorTransform', {0: s.n('ShaderNodeVectorMath', {0: s.n('ShaderNodeNewGeometry').outputs['Incoming'], 3: -1.}, operation='SCALE').outputs[0]}, vector_type='VECTOR', convert_from='WORLD', convert_to='OBJECT').outputs[0]; dx, dy, dz = s.n('ShaderNodeSeparateXYZ', {0: d}).outputs; sg = lambda v: K('SUBTRACT', K('MULTIPLY', K('GREATER_THAN', v, 0.), 2.), 1.); nz = lambda v: K('MULTIPLY', sg(v), K('MAXIMUM', K('ABSOLUTE', v), 1e-4)); dx, dy, dz = nz(dx), K('MAXIMUM', dy, 1e-3), nz(dz)
    tx = K('DIVIDE', K('SUBTRACT', K('MULTIPLY', sg(dx), W/2), X), dx); tz = K('DIVIDE', K('SUBTRACT', K('MULTIPLY', K('GREATER_THAN', dz, 0.), A_), Z), dz); t = K('MINIMUM', K('MINIMUM', tx, tz), K('DIVIDE', D, dy)); px, py, pz = K('ADD', X, K('MULTIPLY', dx, t)), K('MULTIPLY', dy, t), K('ADD', Z, K('MULTIPLY', dz, t))
    e = K('DIVIDE', d0, K('ADD', d0, py)); u = K('ADD', K('MULTIPLY', K('DIVIDE', px, W), e), .5); v = K('ADD', K('MULTIPLY', K('DIVIDE', K('SUBTRACT', pz, A_/2), A_), e), .5); u, v = (K('MINIMUM', K('MAXIMUM', q, .004), .996) for q in (u, v)); i = K('FLOOR', K('ADD', K('MULTIPLY', b, nx*ny), .001)); co = K('FLOORED_MODULO', i, nx); li = K('FLOOR', K('DIVIDE', i, nx)); uv = s.n('ShaderNodeCombineXYZ', {0: K('DIVIDE', K('ADD', co, u), nx), 1: K('DIVIDE', K('ADD', K('SUBTRACT', ny-1., li), v), ny)}).outputs[0]
    c = s.n('ShaderNodeTexImage', {0: uv}, image=bpy.data.images.load(f'{AQ}/arte/{arq}.jpg', check_existing=True), extension='EXTEND').outputs[0]; lp = s.n('ShaderNodeLightPath'); fo = s.n('ShaderNodeMix', {0: lp.outputs['Is Diffuse Ray'], 2: f, 3: f*joga}).outputs[0]; em = s.n('ShaderNodeEmission', {0: c, 1: fo}).outputs[0]; fr = s.n('ShaderNodeLayerWeight', {0: .42}).outputs[1]
    m = s.fim(fl.com_nevoa(s, s.n('ShaderNodeMixShader', {0: K('MINIMUM', K('ADD', .05, K('MULTIPLY', fr, .55)), .5), 1: em, 2: s.n('ShaderNodeBsdfGlossy', {0: (.95, .95, 1, 1), 'Roughness': .05}).outputs[0]}).outputs[0], .5)); return m
def quarto(b, x0, x1, z0, z1, y, i, alto, m='jan', dim=(2.4, 2.6), n=12):
    """vidro aceso: i = qual cômodo, alto = altura do peitoril dentro do cômodo"""
    k = min(1., dim[0]/(x1-x0), (dim[1]-.02)/(alto+z1-z0)); w = (x1-x0)*k/2; s = len(b.c); b.poe(m, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(0, 1, 2, 3)]); B = (i % n+.5)/n; b.c[s:s+4] = [((l*w)/dim[0]+.5, (alto+h)*k/dim[1], B, 1) for l, h in ((-1, 0), (1, 0), (1, z1-z0), (-1, z1-z0))]
def figura(nome, im, f=1.): s = No(nome); return s.fim(fl.com_nevoa(s, s.n('ShaderNodeEmission', {0: s.n('ShaderNodeTexImage', {0: s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=pil_img(nome, im)).outputs[0], 1: f}).outputs[0], .5))
def materiais():
    d9.SUJEIRA[0] = False; d9.materiais(); T = lambda gr, q: bpy.data.images.load(next(x for x in lista(gr) if q in x), check_existing=True); K = lambda n: (_img(n+'_cor'), _img(n+'_alt', False))
    ccor, calt = K('concrete042c'); acor, aalt = K('asphalt025c')
    MT['tapete'] = tinta('tapete')
    MT.update(tij=parede('tij', T('casa_tijolo', 'brick_wall_006'), 3.0, 2.0, .7, mapa='brick_wall_006'), tij2=parede('tij2', T('casa_tijolo', 'red_brick_03'), 2.8, 1.7, .7, mapa='red_brick_03'), reb=parede('reb', T('casa_parede', 'plaster_grey_04'), 4.2, 1.9, .35, mapa='plaster_grey_04'), con=parede('con', ccor, 4.0, 1.8, .4, al=calt, mapa='concrete042c'), asf=parede('asf', acor, 3.4, 1.55, .5, .30, aalt, 'asphalt025c'), cal=parede('cal', T('calcada', 'PavingStones128'), 2.6, 1.7, .6, mapa='pavingstones128'), ped=ce.pinta('ped', ('#3a2c50', '#5e4a72', '#846e8e', '#a894a4'), .7, aresta='#d8c0b8', relevo=.7), cor=tinta('cor_'), lat=tinta('lat_', .30, .16), met=tinta('met_', .22, .35), vid=vidro_mat(), loja=acesa('loja_', 2.3), jan=comodo('jan_', 'salas', 4, 3, (2.4, 2.6, 3.0), 1.7), vit=comodo('vit_', 'lojas', 4, 2, (4.4, 2.9, 3.4), 1.9), neon=acesa('neon_', 4.5), brasa=acesa('brasa_', 6.), magia=acesa('magia_', 5.))
# ---------- fachadas (frente para -y, base em z = 0, centro em x = 0) ----------
DET = [1]; CREME, FER = H('#f0e0c4'), H('#3a3448'); PLANTA = (H('#4a8a3c'), H('#78b04a'), H('#2f6a3a'))
def planta(b, g, p, r=.16, n=5, flor=True): # touceira com flor
    for _ in range(n): q = V(p)+V((g.normal(0, r*.8), g.normal(0, r*.35), g.uniform(0, r*1.1))); bola(b, 'cor', q, r*g.uniform(.5, .9), tuple(k*g.uniform(.8, 1.25) for k in esc_(g, *PLANTA)), 6)
    if flor: c = esc_(g, H('#ff6a7a'), H('#ffd04a'), H('#ff9ad0'), H('#ffffff')); [bola(b, 'cor', V(p)+V((g.normal(0, r), -r*.7, g.uniform(.0, r*1.5))), r*.20, c, 5) for _ in range(5)]
def ar(b, g, x, z, y=0.): b.caixa('cor', (x, y-.42, z), (x+.80, y, z+.55), H('#d8dce8', .9)); b.rolo('cor', (x+.30, y-.44, z+.27), (x+.30, y-.41, z+.27), .20, 12, H('#5a6078')); [b.caixa('cor', (x+.10, y-.455, z+.27+k*.10-.012), (x+.50, y-.44, z+.27+k*.10+.012), H('#aab0c4')) for k in (-1, 0, 1)]; [b.caixa('met', (x+k, y-.40, z-.10), (x+k+.04, y, z), FER) for k in (.06, .68)]
def janela_(b, g, u0, u1, z0, z1, y, lit, tipo=0, mold=CREME):
    """caixilho, vidro (aceso = cômodo de verdade atrás), travessas, peitoril e cortina"""
    quarto(b, u0, u1, z0, z1, y, int(g.integers(12)), .72 if tipo != 2 else .02) if lit else b.poe('vid', [(u0, y, z0), (u1, y, z0), (u1, y, z1), (u0, y, z1)], [(0, 1, 2, 3)], g.uniform(.7, 1.2)); t = .055
    if not DET[0]: b.caixa('cor', ((u0+u1)/2-.03, y-.05, z0), ((u0+u1)/2+.03, y, z1), mold); return
    F = lambda a, c, e, f: b.caixa('cor', (a, y-.07, e), (c, y+.01, f), mold); F(u0, u0+t, z0, z1); F(u1-t, u1, z0, z1); F(u0, u1, z0, z0+t); F(u0, u1, z1-t, z1); m = (u0+u1)/2
    if tipo == 0: F(m-.025, m+.025, z0, z1); F(u0, u1, z0+(z1-z0)*.62, z0+(z1-z0)*.62+.05)
    elif tipo == 1: F(u0, u1, (z0+z1)/2-.03, (z0+z1)/2+.03)
    else: [F(u0+(u1-u0)*k/3-.02, u0+(u1-u0)*k/3+.02, z0, z1) for k in (1, 2)]
    if g.random() < .34: c = esc_(g, H('#c85a4a'), H('#e8c890'), H('#6a8ab0'), H('#e8e0d8')); w = (u1-u0)*g.uniform(.16, .38); [b.caixa('cor', (a, y-.012, z0+t), (a+w, y-.004, z1-t), c) for a in ((u0+t, u1-t-w) if g.random() < .6 else (u0+t,))]
def fachada(g, w, n, est, piso=3.3, ter=4.6, acesas=.45, frente=True):
    b = Bloco(); nb = max(2, round(w/(2.75 if est != 'vid' else 1.55))); bw = w/nb; X = -w/2; tom = g.uniform(.86, 1.12); alt = ter+n*piso; esc_inc = int(g.integers(nb)) if est in ('tij', 'tij2') and g.random() < .75 else -1
    m, cw = dict(tij=('tij', (1., .82, .74)), tij2=('tij2', (1.05, .92, .82)), reb=('reb', esc_(g, (1.05, .72, .52), (.98, .84, .60), (.62, .78, .86), (.92, .62, .64), (.72, .84, .68))), con=('con', (.92, .88, .92)), vid=('cor', H('#4a5478')), deco=('con', (1.12, .98, .80)))[est]; cw = tuple(k*tom for k in cw); q = lambda *a, **k: b.caixa(*a, **k)
    for k in range(n):
        z = ter+k*piso
        if est == 'con': q('con', (X, -1.25, z-.16), (X+w, .1, z), tuple(c*1.12 for c in cw)); q('met', (X, -1.24, z+.98), (X+w, -1.18, z+1.04), FER); ([q('met', (X+i*.24, -1.225, z), (X+i*.24+.03, -1.195, z+.99), FER) for i in range(int(w/.24)+1)] if DET[0] else q('met', (X, -1.22, z), (X+w, -1.20, z+.9), H('#8a90a8')))
        if est == 'vid': q('cor', (X, -.05, z-.55), (X+w, .1, z+.12), tuple(c*g.uniform(.9, 1.1) for c in cw)); q('met', (X, -.09, z+.10), (X+w, 0, z+.16), H('#c8ccdc', .7))
        for i in range(nb):
            u = X+i*bw; lit = g.random() < acesas
            if est == 'vid': quarto(b, u, u+bw, z+.12, z+piso-.55, 0, int(g.integers(12)), .0) if lit else b.poe('vid', [(u, 0, z+.12), (u+bw, 0, z+.12), (u+bw, 0, z+piso-.55), (u, 0, z+piso-.55)], [(0, 1, 2, 3)], g.uniform(.6, 1.25)); q('met', (u-.03, -.10, z), (u+.03, .02, z+piso), H('#aab0c8', .7)); continue
            if est == 'con': q(m, (u, 0, z), (u+.35, .3, z+piso), cw); q(m, (u, 0, z+2.5), (u+bw, .3, z+piso), cw); janela_(b, g, u+.35, u+bw, z+.05, z+2.5, .16, lit, 2, H('#58607a')); r = g.random() if DET[0] else 1.; r < .30 and [q('cor', (u+.5+j*.42, -1.05, z), (u+.76+j*.42, -.78, z+.26), H('#b8583c')) or planta(b, g, (u+.63+j*.42, -.92, z+.36), .20, 4) for j in range(int(g.integers(1, 4)))]; .30 < r < .45 and [q('cor', (u+.3+j*.40, -1.12, z+1.05-g.uniform(.4, .75)), (u+.62+j*.40, -1.09, z+1.12), esc_(g, H('#e85a4a'), H('#f0e8d8'), H('#4a90c0'), H('#f0c04a'))) for j in range(5)]; .45 < r < .6 and ar(b, g, u+.6, z+.05, -.30); continue
            pw = bw*(.21 if est != 'deco' else .24); z0, z1 = z+.92, z+2.72; prof = .30
            q(m, (u, 0, z), (u+pw, prof, z+piso), cw); q(m, (u+bw-pw, 0, z), (u+bw, prof, z+piso), cw); q(m, (u+pw, 0, z), (u+bw-pw, prof, z0), cw); q(m, (u+pw, 0, z1), (u+bw-pw, prof, z+piso), cw); janela_(b, g, u+pw, u+bw-pw, z0, z1, .17, lit, int(g.integers(2)), CREME if est != 'reb' else H('#f8f0e0'))
            q('con', (u+pw-.12, -.13, z0-.12), (u+bw-pw+.12, .18, z0), (1.15, 1.05, .92)); DET[0] and q('con', (u+pw-.10, -.05, z1), (u+bw-pw+.10, .1, z1+.22), (1.12, 1.02, .90))
            if est == 'reb': [q('cor', (a, -.05, z0), (a+pw*.62, .0, z1), H(('#2f6a6a', '#7a3a3a', '#3a5a8a')[int(tom*50) % 3])) for a in (u+pw*.30, u+bw-pw*.92)]
            if est == 'deco' and DET[0]: q('con', (u-.22, -.24, z), (u+.22, .05, z+piso), (1.18, 1.04, .86)); [q('cor', (u+bw*.30+j*bw*.10, -.03, z+.22+.18*(j % 2)), (u+bw*.36+j*bw*.10, .02, z+.52+.18*(j % 2)), H('#e8b04a')) for j in range(5)]
            r = g.random()
            if i == esc_inc or not DET[0]: continue
            if r < .16: ar(b, g, u+bw*.5-.4, z0-.72)
            elif r < .34: q('cor', (u+pw, -.42, z0-.02), (u+bw-pw, -.10, z0+.20), H('#a85438')); [planta(b, g, (u+pw+.2+j*.36, -.26, z0+.26), .17, 4) for j in range(int((bw-2*pw)/.36))]
            elif r < .40 and k: q('cor', (u+pw+.05, -.60, z0+.66), (u+bw-pw-.05, -.02, z0+.70), H('#d8584a'), (.6, 0, 0), (u+bw/2, 0, z1)); 
        if 0 <= esc_inc and DET[0]: # escada de incêndio
            u = X+esc_inc*bw; a, c = u+.05, u+bw-.05; q('grade', (a, -1.15, z+.62), (c, 0, z+.68), (.6, .5, .6)); [q('met', (a, y_, z+.68+h_), (c, y_+.035, z+.72+h_), FER) for y_, h_ in ((-1.15, .9), (-1.15, .45))]; [q('met', (a+j*(c-a)/9, -1.15, z+.68), (a+j*(c-a)/9+.025, -1.12, z+1.6), FER) for j in range(10)]; [q('met', (x_, -1.15, z+1.55), (x_+.03, 0, z+1.60), FER) for x_ in (a, c-.03)]
            if k < n-1: L = math.hypot(piso, bw*.62); an = math.atan2(piso, bw*.62)*(1 if k % 2 else -1); [q('met', (u+bw/2-L/2, y_, z+.68+piso/2-.05), (u+bw/2+L/2, y_+.05, z+.68+piso/2+.05), FER, (0, -an, 0)) for y_ in (-1.0, -.45)]; [q('met', (u+bw/2-bw*.31*(1 if an > 0 else -1)+(bw*.62*j/9)*(1 if an > 0 else -1)-.09, -1.0, z+.68+piso*j/9), (u+bw/2-bw*.31*(1 if an > 0 else -1)+(bw*.62*j/9)*(1 if an > 0 else -1)+.09, -.42, z+.71+piso*j/9), FER) for j in range(1, 9)]
    # coroa: cornija com dentilhões, platibanda
    z = alt; q('con' if est != 'vid' else 'cor', (X-.12, -.42, z), (X+w+.12, .3, z+.28), tuple(c*1.1 for c in cw) if est in ('con', 'vid') else (1.15, 1.05, .90)); q(m, (X, -.08, z+.28), (X+w, .22, z+1.15), cw); q('con', (X-.08, -.20, z+1.15), (X+w+.08, .30, z+1.30), (1.1, 1., .9))
    if est not in ('vid', 'con') and DET[0]: [q('con', (X+.1+j*.62, -.34, z-.26), (X+.36+j*.62, 0, z), (1.12, 1.02, .88)) for j in range(int(w/.62))]
    # térreo
    if frente:
        q('con', (X, -.16, ter-.62), (X+w, .3, ter), (1.1, 1., .92)); q(m, (X, 0, 0), (X+w, .5, .5), cw); nl = max(1, round(w/5.6)); lw = w/nl; CL = [H(h) for h in ('#ffd49a', '#ffc070', '#bfeaff', '#ffe6b0', '#ffb0a0')]
        for i in range(nl):
            u = X+i*lw; cl = esc_(g, *CL); [q('con', (a, -.12, 0), (a+.42, .4, ter-.6), (1.05, .95, .88)) for a in (u, u+lw-.42)]; a, c = u+.42, u+lw-.42; po = g.random() < .5; dx = 1.25; d0 = a if po else c-dx; v0, v1 = (a+dx, c) if po else (a, c-dx)
            if g.random() < .12: q('chapa', (a, .05, 0), (c, .12, ter-.6), (.9, .8, .9)); [q('met', (a, .02, .1+j*.16), (c, .06, .16+j*.16), H('#8a90a4')) for j in range(int((ter-.8)/.16))]; continue   # porta de enrolar
            lj = int(g.integers(8)); s_v = v1-v0; T_ = s_v+dx; f_ = lambda x: ((x-(a+c)/2)/max(T_, 4.4)+.5); vz = lambda x0, x1, z0, z1, y: (b.poe('vit', [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(0, 1, 2, 3)]), b.c.__setitem__(slice(len(b.c)-4, len(b.c)), [(f_(x), min(.985, z/3.35), (lj+.5)/8, 1) for x, z in ((x0, z0), (x1, z0), (x1, z1), (x0, z1))]))
            vz(v0, v1, .55, 3.3, .20); co_ = esc_(g, H('#7a2f38'), H('#2f5a5a'), H('#3a3a5a'), H('#6a4a30')); q('cor', (v0, -.02, .0), (v1, .30, .55), co_); [q('cor', (v0+.10+k*(v1-v0)/3, -.045, .12), (v0-.10+(k+1)*(v1-v0)/3, -.015, .44), tuple(k_*1.25 for k_ in co_)) for k in range(3)]; q('cor', (v0-.03, -.10, .55), (v1+.03, .22, .61), CREME); [q('cor', (x_-.03, .06, .55), (x_+.03, .21, 3.3), co_) for x_ in np.linspace(v0+.03, v1-.03, 3)]; q('cor', (v0, .05, 2.62), (v1, .21, 2.68), co_); q('cor', (v0, .02, 3.24), (v1, .22, 3.34), co_)
            q('cor', (d0, .06, 0), (d0+.12, .22, 3.3), co_); q('cor', (d0+dx-.12, .06, 0), (d0+dx, .22, 3.3), co_); q('cor', (d0+.12, .10, .02), (d0+dx-.12, .19, .62), tuple(k_*1.15 for k_ in co_)); q('cor', (d0+.12, .10, 2.34), (d0+dx-.12, .19, 2.46), co_); vz(d0+.20, d0+dx-.20, .62, 2.34, .15); [q('cor', (x_, .09, .62), (x_+.09, .19, 2.34), tuple(k_*1.15 for k_ in co_)) for x_ in (d0+.12, d0+dx-.21)]; vz(d0+.12, d0+dx-.12, 2.46, 3.3, .17); b.rolo('met', (d0+.18, .03, .95), (d0+.18, .03, 1.45), .018, 8, H('#ffd890')); q('con', (d0-.1, -.42, 0), (d0+dx+.1, .1, .10), (1.05, 1., .95)); LOJA_.append((round((a+c)/2, 2), lj, w))
            if g.random() < .8: # toldo listrado com babado
                c1 = esc_(g, H('#d8403a'), H('#2f8a8a'), H('#e8902c'), H('#4a68b8'), H('#4a9a50')); nn = max(4, int((c-a)/.42)); s_ = (c-a)/nn
                for j in range(nn): x_ = a+j*s_; co = c1 if j % 2 else H('#fff4e0'); b.poe('cor', [(x_, -.10, 3.70), (x_+s_, -.10, 3.70), (x_+s_, -1.45, 3.05), (x_, -1.45, 3.05), (x_+s_, -1.47, 2.78), (x_+s_/2, -1.47, 2.70), (x_, -1.47, 2.78)], [(0, 1, 2, 3), (3, 2, 4, 5, 6), (3, 2, 1, 0), (6, 5, 4, 2, 3)], co)
    else: q(m, (X, 0, 0), (X+w, .3, ter), cw)
    return b.me('fach_'+est)
def telhado(g, w, d, alt):
    b = Bloco(); b.caixa('con', (-w/2+.05, .2, 0), (w/2-.05, d-.2, alt+.30), (.62, .56, .66)); q = lambda *a, **k: b.caixa(*a, **k); z = alt+.30
    for _ in range(int(g.integers(3, 6))): x, y = g.uniform(-w/2+1.4, w/2-1.4), g.uniform(1.5, d-1.8); q('cor', (x-.7, y-.6, z), (x+.7, y+.6, z+1.1), H('#c8ccd8', g.uniform(.7, 1.))); b.rolo('cor', (x, y, z+1.1), (x, y, z+1.2), .42, 12, H('#4a5068'))
    if g.random() < .6: # caixa d'água de madeira
        x, y = g.uniform(-w/4, w/4), g.uniform(3, d-3); [b.rolo('met', (x+a*.9, y+c*.9, z), (x+a*.75, y+c*.75, z+2.3), .08, 6, FER) for a in (-1, 1) for c in (-1, 1)]; b.rolo('cor', (x, y, z+2.2), (x, y, z+4.9), 1.35, 16, H('#9a6238')); [b.rolo('met', (x, y, z+k), (x, y, z+k+.08), 1.40, 16, FER) for k in (2.6, 3.5, 4.4)]; b.rolo('cor', (x, y, z+4.9), (x, y, z+6.1), 1.55, 16, H('#6a4038'), .05)
    x, y = g.uniform(-w/3, w/3), g.uniform(2, d-2); q('con', (x-1.6, y-1.4, z), (x+1.6, y+1.4, z+2.7), (.8, .72, .76)); q('cor', (x-.5, y-1.44, z), (x+.5, y-1.38, z+2.1), H('#a8483a')); h = g.uniform(3, 7); b.rolo('met', (x, y, z+2.7), (x, y, z+2.7+h), .06, 6, FER); [b.rolo('met', (x-k, y, z+2.7+h*q_), (x+k, y, z+2.7+h*q_), .03, 5, FER) for k, q_ in ((.9, .7), (.6, .85))]; b.rolo('brasa', (x, y, z+2.7+h), (x, y, z+2.9+h), .12, 7, H('#ff3a2a'))
    if g.random() < .5: x = g.uniform(-w/3, w/3); b.rolo('cor', (x, 1.2, z+1.2), (x, .95, z+1.35), .75, 14, H('#e8ecf4'), .70); b.rolo('met', (x, 1.2, z), (x, 1.2, z+1.2), .06, 6, FER)
    [planta(b, g, (g.uniform(-w/2+.6, w/2-.6), .75, z+.35), .32, 6, False) for _ in range(int(g.integers(0, 5)))]
    return b.me('telhado')
CAC = {}
VITR = {}
def predio(g, x, y, ang, w, d, n, est, lados='ED', frente=True, acesas=.45, var=2, det=1):
    """bloco completo: fachada com lojas, laterais e telhado. ang = para onde a frente olha (0 = -y)"""
    R_ = Matrix.Rotation(ang, 3, 'Z'); ter = 4.6; alt = ter+n*3.3; p = lambda a, c: tuple(V((x, y, 0))+R_@V((a, c, 0)))
    def me(w_, fr):
        DET[0] = det and (fr or n < 13); k = (w_, n, est, fr, int(g.integers(var)), DET[0])
        if k not in CAC: LOJA_.clear(); CAC[k] = fachada(g, w_, n, est, acesas=acesas, frente=fr); VITR[CAC[k].name] = list(LOJA_)
        return CAC[k]
    m0 = me(w, frente); por(m0, p(0, 0), ang)
    if frente and det and 40 < y < 92: [cin.pratica(V(p(xc, -1.0))+V((0, 0, 1.9)), COR_LOJA[lj], 34, .45) for xc, lj, _ in VITR.get(m0.name, ())]   # a loja acesa pinta a calçada com a cor dela
    'D' in lados and por(me(d, False), p(w/2, d/2), ang+PI/2); 'E' in lados and por(me(d, False), p(-w/2, d/2), ang-PI/2); 'T' in lados and por(me(w, False), p(0, d), ang+PI); por(telhado(g, w, d, alt), p(0, 0), ang); return alt
# ---------- a masmorra por fora ----------
def masmorra_fora(g):
    b = Bloco(); L_, A_ = 15., 25.; ped = lambda a, c, k=1., gi=None: b.caixa('ped', a, c, tuple(k*g.uniform(.62, 1.20)*np.array((1., g.uniform(.95, 1.02), g.uniform(.96, 1.06)))), gi)
    vao = lambda z: 2.05 if z < 3.2 else 2.05*math.sqrt(max(0, 1-((z-3.2)/2.05)**2)) if z < 5.25 else 0.
    z = 0.
    while z < A_:
        h = g.uniform(.8, 1.35); x = -L_-g.uniform(0, 1.); rec = 24.9+.028*z
        while x < L_:
            w = g.uniform(1.2, 2.7); v_ = max(vao(z+.05), vao(z+h*.6)); y1 = rec+g.normal(0, .10); topo = A_-1.5-2.2*abs(math.sin(x*.7))
            for a, c in ([(x, x+w)] if not v_ or x > v_ or x+w < -v_ else [(x, -v_), (v_, x+w)]):
                if c-a > .12 and z < topo+3*(abs(x) < 5): ped((a+.02, 23.0, z+.02), (c-.02, y1, z+h-.02), 1.)
            x += w
        z += h
    for i in range(-9, 10): ped((i*1.62-.52, 23.6, A_-1+g.uniform(-.3, .4)), (i*1.62+.52, 25.7, A_+1.3+g.uniform(-.5, .5)), 1.1)   # ameias
    [b.caixa('ped', a, c, (.7, .66, .76)) for a, c in (((-17, -12, 0), (-7.6, 22.9, 24)), ((7.6, -12, 0), (17, 22.9, 24)), ((-7.6, -12, 10.6), (7.6, 22.9, 24)))]   # o salão fica oco no meio
    for sx in (-1, 1): # contrafortes, estandartes rasgados e janelas da muralha
        for x in (6.6, 11.2): z = 0.; [ped((sx*x-.75, 24.7, q_*1.15), (sx*x+.75, 27.2-.12*q_, q_*1.15+1.12), 1.08) for q_ in range(12 if x < 7 else 16)]; b.caixa('ped', (sx*x-.95, 24.5, (12 if x < 7 else 16)*1.15), (sx*x+.95, 26.2, (12 if x < 7 else 16)*1.15+.5), (1.25, 1.14, 1.12))
        x = sx*8.9; n_ = 9; P = [(x+(j/(n_-1)-.5)*2.5, 25.35+.10*math.sin(j*1.9)+.03*k, 20.5-k*1.25-(.9*abs(math.sin(j*2.3+sx)) if k == 7 else 0)) for k in range(8) for j in range(n_)]; F_ = [(k*n_+j, k*n_+j+1, (k+1)*n_+j+1, (k+1)*n_+j) for k in range(7) for j in range(n_-1)]; b.poe('cor', P, F_+[f[::-1] for f in F_], H('#b8202c')); b.rolo('met', (x-1.5, 25.4, 20.6), (x+1.5, 25.4, 20.6), .09, 7, H('#e8b04a')); D_ = [(0, 1.5), (.75, .5), (.42, -.2), (.75, -1.0), (0, -1.9), (-.75, -1.0), (-.42, -.2), (-.75, .5)]; b.poe('cor', [(x+a*.95, 25.62, 16.2+c) for a, c in D_], [tuple(range(8)), tuple(range(7, -1, -1))], H('#f0b83a')); [b.poe('cor', [(x+s_*.12, 25.66, 16.5), (x+s_*.42, 25.66, 16.75), (x+s_*.36, 25.66, 16.45)], [(0, 1, 2), (2, 1, 0)], H('#3a0a14')) for s_ in (-1, 1)]
        for x, z in ((3.9, 15.5), (13.3, 13.), (13.3, 19.5)): x *= sx; [b.poe('brasa', [(x-.34, 25.75, z), (x+.34, 25.75, z), (x+.34, 25.75, z+1.3), (x, 25.75, z+1.9), (x-.34, 25.75, z+1.3)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], H('#ffa23a'))]; b.caixa('ped', (x-.6, 25.3, z-.35), (x+.6, 26.05, z-.05), (1.2, 1.1, 1.1)); [b.caixa('ped', (x+s_*.52-.16, 25.3, z-.05), (x+s_*.52+.16, 25.95, z+1.5), (1.2, 1.1, 1.1)) for s_ in (-1, 1)]
    # cara de dragão em volta do portão: arco de pedra, dentes, narinas, sobrancelha, olhos e chifres
    for a in np.linspace(-.12, PI+.12, 17): c, s_ = math.cos(a), math.sin(a); b.caixa('ped', (c*2.75-.52, 24.9, 3.2+s_*2.75-.40), (c*2.75+.52, 26.5, 3.2+s_*2.75+.40), tuple(1.18*g.uniform(.86, 1.1) for _ in '123'), (0, -a+PI/2 if False else -(a-PI/2)*1., 0))
    for sx in (-1, 1): [ped((sx*2.75-.62, 24.9, z_), (sx*2.75+.62, 26.4, z_+.78), 1.15) for z_ in (0, .8, 1.6, 2.4)]
    for i, a in enumerate(np.linspace(.28, PI-.28, 9)): c, s_ = math.cos(a), math.sin(a); k = 1.25 if i in (1, 7) else .72; b.rolo('cor', (c*2.12, 26.0, 3.2+s_*2.12), (c*1.75, 26.0, 3.2+s_*2.0-k), .21, 8, H('#f4e6c8'), .02)
    for sx in (-1, 1):
        [b.caixa('ped', (sx*(1.3+k*.95)-.72, 25.0, 8.35+k*.62-.55), (sx*(1.3+k*.95)+.72, 27.1-.25*k, 8.35+k*.62+.55), (1.22, 1.12, 1.12), (0, -sx*.50, 0)) for k in range(4)]   # sobrancelha
        b.poe('brasa', [(sx*1.15, 25.9, 7.35), (sx*2.5, 26.1, 7.25), (sx*3.35, 25.8, 8.35), (sx*2.0, 26.0, 8.1)], [(0, 1, 2, 3), (3, 2, 1, 0)], H('#ff9a20')); b.poe('cor', [(sx*2.15, 26.12, 7.20), (sx*2.36, 26.12, 7.20), (sx*2.36, 26.12, 8.3), (sx*2.15, 26.12, 8.3)], [(0, 1, 2, 3), (3, 2, 1, 0)], H('#2a0a10')); b.rolo('cor', (sx*.55, 26.9, 6.55), (sx*.55, 27.1, 6.65), .20, 10, H('#1c1020'))
        P = [V((sx*(3.2+3.9*math.sin(t*1.5)), 25.4+.8*math.sin(t*2), 10.4+7.2*t-1.2*t*t)) for t in np.linspace(0, 1, 9)]; [b.rolo('ped', P[k], P[k+1]+(P[k+1]-P[k])*.08, 1.05*(1-k/8.6), 10, (1.25, 1.12, 1.0), 1.05*(1-(k+1)/8.6)) for k in range(8)]
    ped((-1.3, 25.0, 5.75), (1.3, 27.0, 7.1), 1.2)
    # torres redondas
    for tx, ty, r, h, q_ in ((-15.5, 22, 4.4, 34, 1), (15.5, 22, 4.4, 30, 2), (0, 8, 6.2, 52, 3), (-11, 2, 3.4, 40, 4), (11.5, -2, 3.8, 44, 5)):
        z = 0. if q_ < 3 else 22.
        while z < h:
            dz = g.uniform(1., 1.5); n = int(r*3.1); f0 = g.uniform(0, 1); rr = r*(1+.12*max(0, z-h+4)/4)
            for i in range(n):
                a = (i+f0)/n*2*PI; w = PI*rr/n
                if math.sin(a) < -.55: continue
                c, s_ = math.cos(a), math.sin(a); b.caixa('ped', (tx+c*rr-w*.97, ty+s_*rr-.45, z+.02), (tx+c*rr+w*.97, ty+s_*rr+.45, z+dz-.02), tuple(g.uniform(.80, 1.16)*k for k in (1, .98, 1.02)), (0, 0, a-PI/2))
            z += dz
        [b.caixa('ped', (tx+math.cos(a)*r*1.18-.5, ty+math.sin(a)*r*1.18-.4, h), (tx+math.cos(a)*r*1.18+.5, ty+math.sin(a)*r*1.18+.4, h+1.4), (1.1, 1.02, 1.02), (0, 0, a-PI/2)) for a in np.arange(int(r*2.6))/int(r*2.6)*2*PI]; b.rolo('cor', (tx, ty, h+.4), (tx, ty, h+r*2.3), r*1.02, 18, H('#6a2f4a'), .08); b.rolo('met', (tx, ty, h+r*2.3), (tx, ty, h+r*2.3+2.4), .08, 6, FER); b.poe('cor', [(tx, ty, h+r*2.3+2.3), (tx+2.6, ty+.3, h+r*2.3+1.9), (tx+2.1, ty+.1, h+r*2.3+1.5), (tx+2.6, ty+.3, h+r*2.3+1.1), (tx, ty, h+r*2.3+.9)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], H('#d83a34'))
        for zj in np.arange(10 if q_ < 3 else 30, h-2, 6.5): a = PI/2+(.5 if zj % 2 > 1 else -.35); c, s_ = math.cos(a), math.sin(a); o = V((tx+c*(r+.50), ty+s_*(r+.50), zj)); u = V((-s_, c, 0)); b.poe('brasa', [o-u*.32, o+u*.32, o+u*.32+V((0, 0, 1.3)), o+V((0, 0, 1.8)), o-u*.32+V((0, 0, 1.3))], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], H('#ffa23a'))
    # hera, tochas da entrada, raízes que rasgam o asfalto, placas de rua tortas e rachadura acesa
    L = []; pal = [np.array(srgb(c)) for c in ('#24523a', '#3f7a3c', '#6fa644', '#b8c858')]
    for _ in range(34):
        x, z0, co = g.uniform(-14.5, 14.5), g.uniform(7, 24.5), g.uniform(3, 11)
        if abs(x) < 5.4 and z0 < 15: continue
        for _ in range(int(co*34)): v = g.random(); c = pal[min(3, int(g.random()*2.5+1.0*(1-v)))]*g.uniform(.75, 1.25); c[3] = 1; z_ = max(.3, z0-co*v); L.append(((x+g.normal(0, .62*(1-.55*v))+.3*math.sin(z_), 25.12+.028*z_+g.uniform(0, .30), z_), np.array(Matrix.Rotation(PI+g.normal(0, .5), 3, 'Z')@Matrix.Rotation(1.25+g.normal(0, .35), 3, 'X')@Matrix.Rotation(g.uniform(0, 6.28), 3, 'Z')), g.uniform(.17, .32), tuple(c), int(g.choice([0, 1, 2]))))
    fl.folhas('hera_m', L, fl.mat_folha('folha_hera', .4, .06))
    for sx in (-1, 1): b.rolo('met', (sx*4.3, 25.2, 3.2), (sx*4.3, 25.9, 3.7), .10, 7, FER); b.rolo('met', (sx*4.3, 25.95, 3.6), (sx*4.3, 25.95, 4.15), .16, 9, FER, .30); [b.rolo('brasa', (sx*4.3, 25.95, 4.1), (sx*4.3+.06, 25.95, 5.15*k+4.1*(1-k)), .24*k, 9, H(c), .02) for k, c in ((1., '#ff9a30'), (.7, '#ffe08a'))]
    for i in range(16): # raízes de pedra
        a = PI*(.03+.94*i/15); 
        if abs(a-PI/2) < .30: continue
        L = g.uniform(7, 15); P = [V((math.cos(a)*(5.+L*t)*1.25+math.sin(t*5+i)*.7, 25.+math.sin(a)*(1.5+L*t)*.85, .9*(1-t)**1.3-.25+.22*math.sin(t*9+i))) for t in np.linspace(0, 1, 9)]; [b.rolo('ped', P[k], P[k+1], .95*(1-k/8.8), 8, (1.05, .96, 1.), .95*(1-(k+1)/8.8)) for k in range(8)]
    for _ in range(58): a = g.uniform(.05, PI-.05); d = g.uniform(3, 13)**1.; x, y = math.cos(a)*(5+d)*1.15, 26.+math.sin(a)*d; t = g.uniform(.6, 1.7); abs(x) > 3.2 and b.caixa(('asf', 'asf', 'ped', 'con')[int(g.integers(4))], (x-t, y-t*.7, -.18), (x+t, y+t*.7, .14), 1., (g.normal(0, .22), g.normal(0, .22), g.uniform(0, 3)))
    for i in range(11): # rachaduras com brasa
        a = PI*(.08+.84*i/10); p = V((math.cos(a)*4.4, 26.6+math.sin(a)*1.2, .016)); 
        for k in range(9): q_ = p+V((math.cos(a+g.normal(0, .55))*1.5, math.sin(a+g.normal(0, .55))*1.4, 0)); d = (q_-p).normalized(); n_ = V((-d.y, d.x, 0))*.13*(1-k/9.5); abs(p.x) > 2.9 and b.poe('brasa', [p-n_, p+n_, q_+n_*.8, q_-n_*.8], [(0, 1, 2, 3), (3, 2, 1, 0)], H('#ff7a28')); p = q_
    b.obj('masmorra_fora'); [ce.luz(p, c, e, .3) for p, c, e in (((-4.3, 26.6, 4.6), '#ff9a40', 420), ((4.3, 26.6, 4.6), '#ff9a40', 420), ((0, 28.4, 8.6), '#ffa040', 500), ((0, 24.4, 3.2), '#ff8a30', 160))]
# ---------- rua ----------
def carros(g):
    """cinco carros de desenho, prontos para carimbar"""
    L = []
    for i, (cor, tx) in enumerate((('#d8403a', 0), ('#3a78b8', 0), ('#f0ece4', 0), ('#f0b82c', 1), ('#4a9a7a', 0), ('#3a3448', 0))):
        a = set(bpy.data.objects); ce.carro((0, 0, 0), 0., ce.liso_('lataria%d' % i, cor, brilho=.30), e=1.32); O = [o for o in bpy.data.objects if o not in a]; tx and L.append(None) or None; tx and L.pop(); L.append(junta(O, 'carro%d' % i))
    return L
def junta(objs, nome):
    ct = bpy.context; [o.select_set(False) for o in ct.scene.objects]; [o.select_set(True) for o in objs]; ct.view_layer.objects.active = objs[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); o = ct.view_layer.objects.active; m = o.data; m.transform(o.matrix_world); m.name = nome; bpy.data.objects.remove(o); return m
def rua(g):
    b = Bloco(); q = lambda *a, **k: b.caixa(*a, **k); Q = lambda m, x0, x1, y0, y1, z, c=1.: b.poe(m, [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], c); BR = H('#f4ecdc'); AM = H('#f0b83a')
    for x0, x1, y0, y1 in ((-260, 260, 23., 420), (-260, -8., -190, 23), (8., 260, -190, 23), (-8., 8., -190, -12)): Q('asf', x0, x1, y0, y1, 0.)   # o salão tem o próprio piso
    q('con', (-9.6, -12, -.6), (8, 23, -.32), (.4, .4, .5))
    for sx in (-1, 1): # calçadas com meio-fio; a praça da masmorra alarga
        for y0, y1 in ((46, 90), (102, 150), (162, 212), (224, 300)): a, c = sorted((sx*7., sx*10.6)); q('cal', (a, y0, -.1), (c, y1, .16)); a, c = sorted((sx*6.8, sx*7.02)); q('con', (a, y0-.1, -.1), (c, y1+.1, .18), (1.2, 1.15, 1.1))
        a, c = sorted((sx*15., sx*21.)); q('cal', (a, 27, -.1), (c, 46, .15)); a, c = sorted((sx*10.6, sx*21)); q('cal', (a, 44, -.1), (c, 46, .15))
        for y in np.arange(47, 300, 5.4): (y % 60 > 9) and Q('cor', sx*3.45-.06, sx*3.45+.06, y, y+2.6, .012, BR)
    for y in np.arange(47, 300, 1.): Q('cor', -.16, -.06, y, y+.98, .012, AM); Q('cor', .06, .16, y, y+.98, .012, AM)
    for y in (88, 104, 148, 164, 210, 226, 47.5): [Q('cor', x-.27, x+.27, y-1.5, y+1.5, .013, BR) for x in np.arange(-6.2, 6.4, 1.1)]
    q('tapete', (-1.7, 25.6, .0), (1.7, 66, .035), H('#c8242c')); [q('cor', (x-.06, 25.6, .0), (x+.06, 66, .040), H('#f0c04a')) for x in (-1.62, 1.62)]   # tapete vermelho do herói
    for sx in (-1, 1): # grades de contenção
        for y in np.arange(33, 66, 2.3): x = sx*2.6; [q('met', (x-.02, y, z), (x+.02, y+2.15, z+.04), H('#c8ccd8')) for z in (.12, 1.02)]; [q('met', (x-.012, y+k*.215, .14), (x+.012, y+k*.215+.02, 1.04), H('#a8acc0')) for k in range(11)]; q('cor', (x-sx*.03-.01, y+.3, .42), (x-sx*.03+.01, y+1.85, .86), H('#d8302c') if int(y*10) % 2 else H('#e8b83a'))
    for i, y in enumerate(np.arange(48, 290, 13.)): # postes, lixeiras, bancos, canteiros
        for sx in (-1, 1):
            if any(abs(y-c) < 7 for c in (96, 156, 218)): continue
            x = sx*7.5; b.rolo('met', (x, y, .1), (x, y, 1.0), .13, 10, FER, .09); b.rolo('met', (x, y, 1.), (x, y, 6.6), .075, 8, FER, .055); b.rolo('met', (x, y, 6.5), (x-sx*1.6, y, 7.1), .05, 7, FER); q('met', (x-sx*1.6-.45, y-.14, 7.02), (x-sx*1.6+.45, y+.14, 7.16), FER); q('neon', (x-sx*1.6-.38, y-.10, 6.98), (x-sx*1.6+.38, y+.10, 7.03), H('#ffe0a8', .9)); q('cor', (x-sx*.12-.55*(sx > 0), y-.03, 3.6), (x-sx*.12+.55*(sx < 0), y+.01, 5.6), H('#d8302c')); q('cor', (x-sx*.12-.45*(sx > 0), y-.045, 4.4), (x-sx*.12+.45*(sx < 0), y-.03, 4.9), H('#ffd04a'))
            x2 = sx*8.1; y2 = y+5; q('con', (x2-.7, y2-.7, .1), (x2+.7, y2+.7, .62), (1.1, 1., .95)); y3 = y+8.5; b.rolo('cor', (sx*9.6, y3, .15), (sx*9.6, y3, 1.05), .28, 12, H('#2f6a4a'), .32); x4 = sx*9.8; [q('cor', (x4-.25, y+2+k*.0, .52+k*.0), (x4+.25, y+3.7, .58), H('#a8683a')) for k in (0,)]; [q('met', (x4-.22, y_, .15), (x4+.22, y_+.06, .54), FER) for y_ in (y+2.15, y+3.5)]
    for y in (90.5, 101.5, 150.5, 161.5): # semáforos
        for sx in (-1, 1): x = sx*7.3; b.rolo('met', (x, y, .1), (x, y, 5.6), .10, 8, FER); b.rolo('met', (x, y, 5.5), (x-sx*3.4, y, 5.7), .07, 7, FER); x2 = x-sx*3.3; q('cor', (x2-.18, y-.18, 4.7), (x2+.18, y+.18, 5.75), H('#f0b82c')); [b.rolo('neon', (x2, y+s_*.19, z), (x2, y+s_*.23, z), .11, 10, H(c, k)) for z, c, k in ((5.52, '#ff3a2a', .9), (5.23, '#ffc02a', .12), (4.94, '#3aff6a', .12)) for s_ in (-1, 1)]
    for _ in range(26): x, y = g.uniform(-6, 6), g.uniform(48, 200); b.rolo('met', (x, y, .0), (x, y, .018), .42, 16, H('#6a6880'))
    P = [((-10.4, y, z), (10.4, y+g.uniform(-3, 3), z+g.uniform(-1, 1)), g.uniform(.8, 1.6)) for y, z in ((52, 9.4), (61, 10.2), (72, 9.), (83, 11.), (108, 10), (121, 9.4), (135, 10.6), (170, 10), (190, 11))]   # varais de lâmpadas e bandeirinhas
    for i, (a, c, f) in enumerate(P):
        a, c = V(a), V(c); L = [a.lerp(c, t)-V((0, 0, 4*f*t*(1-t))) for t in np.linspace(0, 1, 27)]; [b.rolo('met', L[k], L[k+1], .022, 5, FER) for k in range(26)]
        for k, p in enumerate(L[1:-1]):
            if i % 2: b.rolo('neon', p-V((0, 0, .22)), p, .075, 7, H('#ffd890', .8))
            else: w = .26; co = (H('#d8302c'), H('#ffd04a'), H('#f4ecdc'), H('#3a88b8'))[k % 4]; b.poe('cor', [p+V((-w, 0, 0)), p+V((w, 0, 0)), p+V((0, .05, -.58))], [(0, 1, 2), (2, 1, 0)], co)
    # barraca de pipoca e lanche, van da TV, torres de luz
    for x, y, c1 in ((11.6, 34, '#d8302c'), (-11.8, 39, '#2f8a8a'), (12.4, 41, '#e8902c')):
        q('cor', (x-1.2, y-.8, .2), (x+1.2, y+.8, 1.1), H(c1)); [b.rolo('met', (x+a*1.15, y+c*.75, 1.1), (x+a*1.15, y+c*.75, 2.5), .04, 6, FER) for a in (-1, 1) for c in (-1, 1)]; q('loja', (x-1.0, y-.6, 1.15), (x+1.0, y+.6, 1.7), H('#ffd070')); [b.poe('cor', [(x-1.5+k*.375, y-1.1, 2.45), (x-1.125+k*.375, y-1.1, 2.45), (x, y, 3.3)], [(0, 1, 2), (2, 1, 0)], H(c1) if k % 2 else H('#fff4e0')) for k in range(8)]; [b.poe('cor', [(x-1.5+k*.375, y+1.1, 2.45), (x-1.125+k*.375, y+1.1, 2.45), (x, y, 3.3)], [(0, 1, 2), (2, 1, 0)], H(c1) if k % 2 else H('#fff4e0')) for k in range(8)]; [b.poe('cor', [(x+s_*1.5, y-1.1+k*.55, 2.45), (x+s_*1.5, y-.55+k*.55, 2.45), (x, y, 3.3)], [(0, 1, 2), (2, 1, 0)], H(c1) if k % 2 else H('#fff4e0')) for k in range(4) for s_ in (-1, 1)]
    q('lat', (-12.6, 52-4, .5), (-10.4, 52+.6, 2.9), H('#f0ece4')) if False else None
    for x, y in ((-6.6, 31.5), (6.6, 31.5)): [b.rolo('met', (x+a*.4, y+c*.4, 0), (x+a*.25, y+c*.25, 7.), .05, 6, FER) for a in (-1, 1) for c in (-1, 1)]; [b.rolo('met', (x-.35, y, z), (x+.35, y, z+.5), .03, 5, FER) for z in np.arange(.5, 6.6, .7)]; [(b.rolo('met', (x+k*.62, y, 7.2), (x+k*.62, y-.4, 7.0), .26, 12, FER), b.rolo('neon', (x+k*.62, y-.40, 7.0), (x+k*.62, y-.43, 6.985), .22, 12, H('#fff0d0', 1.1))) for k in (-1, 0, 1)]
    b.obj('rua'); [cin.pratica((sx*3.3, y, 3.7), '#ffd088', 95, .5) for y in (46.5, 53.5, 60.5) for sx in (-1, 1)]; g2 = RND(77); cin.agua(); [cin.poca(g2, x, y, r, .015, ax=a) for x, y, r, a in ((2.15, 50.5, .42, .7), (-2.12, 47.6, .40, .7), (2.2, 45.2, .34, .8), (-2.2, 53.4, .36, .7), (4.6, 68.5, 1.2, .8), (-4.2, 72, 1.5, .7), (3.2, 77.5, 1.3, .9), (-5.6, 66.8, .8, .8), (5.4, 84, 1.1, .8), (-3.4, 86, 1.3, .9), (5.6, 44.8, .9, 1.2), (-6.4, 45.4, 1.1, 1.1), (4.4, 30, .9, 1.), (-4.8, 31, 1.1, .9), (0, 69.5, .9, 1.3))]
def painel(nome, im, p, ang, larg, alt, f=1.15, moldura=True):
    R_ = Matrix.Rotation(ang, 3, 'Z'); a, c = larg/2, alt/2; W_ = lambda x, y, z: V(p)+R_@V((x, y, z)); o = ce.malha(nome, [W_(-a, -.16, -c), W_(a, -.16, -c), W_(a, -.16, c), W_(-a, -.16, c)], [(0, 1, 2, 3)], figura(nome, im, f), [(0, 0), (1, 0), (1, 1), (0, 1)])
    if moldura: b = Bloco(); [b.caixa('met', m0, m1, FER) for m0, m1 in (((-a-.25, -.14, -c-.25), (a+.25, .25, c+.25)), ((-a-.25, -.26, -c-.25), (a+.25, -.10, -c)), ((-a-.25, -.26, c), (a+.25, -.10, c+.25)), ((-a-.25, -.26, -c), (-a, -.10, c)), ((a, -.26, -c), (a+.25, -.10, c)))]; o2 = b.obj(nome+'_m', p, (0, 0, ang))
    return o
def arte():
    """telas e outdoors da rua. O rosto do Valente vem de assets da própria série (arte/valente.png, tirada do personagem)"""
    F = ce.fonte; A = {}; f_ = AQ+'/arte/valente.png'; ro = Image.open(f_).convert('RGBA') if os.path.exists(f_) else None
    im = Image.new('RGB', (1200, 1600), '#c8202c'); d = ImageDraw.Draw(im); [d.polygon([(600, 900)]+[(600+1800*math.cos(a+k), 900+1800*math.sin(a+k)) for k in (0, .13)], fill='#e8483a') for a in np.arange(0, 6.28, .26)]
    if ro: q = ro.resize((1180, int(1180*ro.height/ro.width))); im.paste(q, (10, 1330-q.height), q)
    d.rectangle((0, 1290, 1200, 1600), fill='#1c1430'); d.text((600, 1390), 'VALENTE', font=F(210), fill='#ffd04a', anchor='mm'); d.text((600, 1530), 'O MAIOR DE TODOS', font=F(84), fill='#ffffff', anchor='mm'); A['valente'] = im
    im = Image.new('RGB', (1600, 900), '#12203c'); d = ImageDraw.Draw(im); [d.line((0, y, 1600, y), fill='#1a2c50', width=3) for y in range(0, 900, 14)]
    if ro: q = ro.resize((760, int(760*ro.height/ro.width))); im.paste(q, (820, 900-q.height+40), q)
    d.rounded_rectangle((60, 60, 380, 160), 18, fill='#e8303a'); d.text((220, 110), '● AO VIVO', font=F(54), fill='#fff', anchor='mm'); d.text((60, 330), 'HOJE', font=F(120), fill='#ffd04a', anchor='lm'); d.text((60, 480), 'VALENTE', font=F(150), fill='#ffffff', anchor='lm'); d.text((60, 620), 'x DRAGÃO', font=F(130), fill='#ff8a4a', anchor='lm'); d.rectangle((0, 770, 1600, 900), fill='#e8303a'); d.text((40, 835), 'RECORDE: 312 MASMORRAS', font=F(70), fill='#fff', anchor='lm'); A['vivo'] = im
    im = Image.new('RGB', (1600, 760), '#0f1426'); d = ImageDraw.Draw(im); d.ellipse((90, 130, 590, 630), outline='#d8dcec', width=46); d.rectangle((300, 60, 380, 700), fill='#d8dcec'); d.text((680, 300), 'COLOSSO', font=F(190), fill='#ffffff', anchor='lm'); d.text((684, 470), 'toda masmorra tem dono', font=F(68), fill='#9ab0e0', anchor='lm'); A['colosso'] = im
    im = Image.new('RGB', (1500, 520), '#180c14'); d = ImageDraw.Draw(im); d.rounded_rectangle((12, 12, 1488, 508), 40, outline='#ff9a30', width=14); d.text((750, 120), 'MASMORRA 12', font=F(130), fill='#ffb040', anchor='mm'); d.text((750, 270), 'DRAGÃO · NÍVEL 40', font=F(96), fill='#ffffff', anchor='mm'); d.text((750, 410), 'RENASCE EM 10:00', font=F(96), fill='#ff5a3a', anchor='mm'); A['placa'] = im
    return A
def ceu(): return cin.ceu_hdri('ceu_em_brasa', .02, .10, luz=1.5, vista=.80)
def cidade(sem=11):
    """monta tudo e funde o que não se mexe em uma malha só"""
    g = RND(sem); sc = bpy.context.scene; ce.sc = sc; d9.ANIMA.clear() if hasattr(d9, 'ANIMA') else None; fl.altura = lambda x, y: 0.; materiais(); w = ceu(); ES = ('tij', 'reb', 'deco', 'vid', 'con', 'tij2')
    rua(g); masmorra_fora(g); S_ = [] # letreiros: (texto, p, larg, alt, cor, vira, vertical)
    for sx in (-1, 1):
        ang = -sx*PI/2; k = 0 if sx < 0 else 2
        for y0, y1 in ((46, 90), (102, 150), (162, 212), (224, 296)): # avenida
            y = y0
            while y < y1-7: w_ = float(min(esc_(g, 11, 14, 17), y1-y)); w_ = w_ if w_ in (11., 14., 17.) else round(w_); n = int(esc_(g, 4, 5, 7, 9) if y < 70 else esc_(g, 6, 9, 12, 16)); predio(g, sx*10.6, y+w_/2, ang, w_, 13, n, ES[k % 6]); S_.append((sx, y+w_/2, w_, n)); y += w_; k += 1
        predio(g, sx*21, 36.5, ang, 17, 14, 7 if sx < 0 else 6, 'tij2' if sx < 0 else 'reb'); predio(g, sx*21, 18, ang, 17, 14, 11 if sx < 0 else 9, 'deco' if sx < 0 else 'tij')
    ca = [] # segunda linha, torres e o resto da cidade
    for sx in (-1, 1):
        for i, y in enumerate((-6, 22, 52, 84, 120, 158, 196, 236)): predio(g, sx*(36+6*(i % 2)), y, -sx*PI/2, 17, 17, int(esc_(g, 13, 17, 21, 26)), ES[(i*2+(sx > 0)) % 6], 'EDT', False, .42, 1, 0)
        for i, y in enumerate((-30, 14, 64, 110, 170, 230)): predio(g, sx*(72+8*(i % 2)), y, -sx*PI/2, 17, 17, int(esc_(g, 21, 26, 32)), ES[(i+3*(sx > 0)) % 6], 'EDT', False, .42, 1, 0)
    for j, (y, xs) in enumerate(((-34, (-52, -26, 0, 26, 52)), (-66, (-88, -60, -34, -10, 16, 42, 70, 96)), (-112, (-120, -86, -54, -22, 12, 46, 80, 114)))): [predio(g, x+g.uniform(-3, 3), y, PI, 17, 17, int(esc_(g, 9, 13, 17) if j == 0 else esc_(g, 17, 21, 26, 32)), ES[(i+j) % 6], 'ED', False, .42, 1, 0) for i, x in enumerate(xs)]
    for x, y in ((-34, 330), (40, 345), (-60, 320), (62, 335), (-95, 350), (98, 360), (-17, 300), (-19, 372), (30, 306)): predio(g, x, y, 0, 17, 17, 26 if x == -34 else int(esc_(g, 13, 21, 26, 32)), ES[int(g.integers(6))], 'ED', False, .5, 1, 0)
    W_ = ('PADARIA', 'CHAVEIRO', 'LANCHES', 'POÇÕES', 'ARMAS', 'HOTEL', 'BAZAR', 'SEBO', 'CAFÉ', 'ESPADAS 24H', 'BARBEARIA', 'FLORES', 'CONSERTA-SE', 'PASTEL', 'CINE', 'ELMOS'); C_ = ('#ff4a6a', '#3cd8ff', '#ffb03c', '#6aff9a', '#c86aff', '#ff7a2a')
    for i, (sx, y, w_, n) in enumerate(S_[:40]):
        t = W_[i % 16]; vz = -sx*PI/2; ce.letreiro(t, (sx*10.28, y-w_*.22, 4.12), 3.6, .74, C_[i % 6], vira=vz, f=2.6, luzes=60 if y < 80 else 0.)
        if i % 2: t2 = W_[(i*5+3) % 16].split()[0]; ce.letreiro(t2, (sx*9.6, y+w_*.32, 9.4), .95, min(6.4, .82*len(t2)), C_[(i*3+1) % 6], vertical=True, f=2.8)
    A = arte(); painel('tela_vivo', A['vivo'], (-20.8, 36.5, 15.5), PI/2, 13., 7.3, 1.25); painel('out_valente', A['valente'], (10.35, 57.5, 13.5), -PI/2, 7.2, 9.6, 1.05); painel('out_colosso', A['colosso'], (-34, 327, 78), 0, 30, 14.2, 1.2); painel('out_colosso2', A['colosso'], (20.8, 36.5, 14), -PI/2, 12, 5.7, 1.1); SOLTO['placa'] = painel('placa_m', A['placa'], (0, 27.9, 13.2), PI, 7.4, 2.56, 1.35, False); SOLTO['placa'].visible_shadow = False
    d9.funde('cidade_fixa', [o for o in sc.objects if not o.name.startswith('fach_')])
    CR = carros(g); L = [] # carros parados e andando
    for y in np.arange(50, 205, 8.4): [L.append(por(CR[int(g.integers(6))], (sx*5.75, y+g.uniform(-1, 1), 0), PI if sx > 0 else 0)) for sx in (-1, 1) if not any(abs(y-c) < 9 for c in (96, 156)) and g.random() < .74]
    SOLTO['anda'] = [(por(CR[int(g.integers(6))], (0, 0, 0), PI/2 if v > 0 else -PI/2), y, v, x0) for y, v, x0 in ((93.6, 7., -30), (93.6, 7., -12), (98.6, -8., 26), (98.6, -8., 8), (153.6, 7., -20), (158.6, -8., 14))]+[(por(CR[int(g.integers(6))], (0, 0, 0), PI if v > 0 else 0), None, v, (x, y0)) for x, v, y0 in ((-2.0, -6., 142), (-2.0, -6., 186), (2.0, 6., 112), (2.0, 6., 128))]
    import povo; povo.carrega(); PV = lambda p: povo.me(esc_(g, *povo.quem(p)), p)
    for sx in (-1, 1): # multidão colada na grade, olhando para o tapete
        for fila in range(4):
            for y in np.arange(33.4, 65, .74):
                if g.random() < (.93, .85, .7, .4)[fila]: p = (1, 1, 1, 7, 2, 2, 0, 3 if fila in (1, 2) else 7)[int(g.integers(8))]; GENTE_.append((por(PV(p), (sx*(3.15+fila*.72)+g.normal(0, .07), y+g.normal(0, .1), 0), -sx*PI/2+g.normal(0, .25)+(.35*sx)), g.uniform(0, 6.28), g.uniform(5, 9), p in (1, 3, 7)))
    for _ in range(70): sx = esc_(g, -1, 1); GENTE_.append((por(PV(esc_(g, 0, 8, 4, 4, 2)), (sx*g.uniform(8.3, 9.4), g.uniform(49, 200), .16), esc_(g, 0, PI)+g.normal(0, .3)), 0., 0., False))
    L = []; ms_ = fl.mat_folha('folha_rua', .4, .06); pal = [np.array(srgb(c)) for c in ('#2f6a3a', '#4f9440', '#8abc4a', '#d8d060')]
    for y in np.arange(53, 210, 13.): # árvores dos canteiros
        for sx in (-1, 1):
            if any(abs(y-c) < 8 for c in (96, 156)): continue
            x, a = sx*8.1, g.uniform(0, 6); ce.tubo('tronco', [V((x, y, .3)), V((x+.05*math.cos(a), y, 1.8)), V((x+.2*math.cos(a), y+.1, 3.4))], [.17, .12, .07], bpy.data.materials.get('tronco_r') or ce.pinta('tronco_r', ('#4a3034', '#7a5444', '#a87a5a'), 3.), 9, 8)
            for _ in range(330): v = V(g.normal(0, 1, 3)).normalized()*(g.random()**.4); c = pal[min(3, max(0, int(1.6+1.6*v.z+g.normal(0, .6))))]*g.uniform(.8, 1.2); c[3] = 1; L.append(((x+.2*math.cos(a)+v.x*1.35, y+v.y*1.35, 4.2+v.z*1.15), np.array(Euler(tuple(g.uniform(0, 6.28, 3))).to_matrix()), g.uniform(.20, .34), tuple(c), int(g.choice([0, 1, 2]))))
    fl.folhas('copas', L, ms_)
    # dirigível da Colosso
    b = Bloco(); P = [V((x, 0, 0)) for x in np.linspace(-9, 9, 15)]; R_ = [2.9*math.sqrt(max(.002, 1-(x/9.05)**2))**.85 for x in np.linspace(-9, 9, 15)]; [b.rolo('lat', P[k], P[k+1], R_[k], 20, H('#e8ecf4') if k not in (4, 10) else H('#d8302c'), R_[k+1]) for k in range(14)]; b.caixa('lat', (-1.8, -.6, -3.6), (1.8, .6, -2.6), H('#3a4468')); b.caixa('loja', (-1.6, -.63, -3.2), (1.6, .63, -2.85), H('#ffe0a0')); [b.poe('lat', [(6, 0, 0), (9.6, 0, 0), (9.9, a*3.2, c*3.2), (8, a*3., c*3.)], [(0, 1, 2, 3), (3, 2, 1, 0)], H('#d8302c')) for a, c in ((0, 1), (0, -1), (1, 0), (-1, 0))]; SOLTO['balao'] = b.obj('balao', (-26, 60, 58), (0, 0, .5)); q = painel('nome_balao', A['colosso'].crop((640, 180, 1600, 420)), (0, 0, 0), 0, 9.5, 2.35, 1., False); q.parent = SOLTO['balao']; q.location = (0, 3.1 if False else -2.74, .2); 
    for n_, tp, cor, en in (('sol', 'SUN', '#ffb070', 5.), ('ceu_l', 'SUN', '#a890e0', 1.1)): l = bpy.data.lights.new(n_, tp); l.color = srgb(cor)[:3]; l.energy = en; l.angle = .012 if n_ == 'sol' else .8; o = bpy.data.objects.new(n_, l); sc.collection.objects.link(o); LUZ_[n_] = o
    vem = lambda az, el: (-V((math.sin(az)*math.cos(el), math.cos(az)*math.cos(el), math.sin(el)))).to_track_quat('-Z', 'Y').to_euler(); LUZ_['sol'].rotation_euler = vem(.02, .135); LUZ_['ceu_l'].rotation_euler = vem(PI*.9, 1.0)
    NEV[:] = fl.NEVOA[:]; BAI[:] = d9.BAIXO[:]; fl.NEVOA.clear(); d9.BAIXO.clear(); neblina(); return w
def neblina(cor='#d88a98', baixa='#ffc088', ini=60., fim=430., topo=70.):
    for c, a, z in NEV: c.default_value = srgb(cor); a.default_value = ini; z.default_value = fim
    for b_, h_ in BAI: b_.default_value = srgb(baixa); h_.default_value = topo
def hora(m='rua', amb=None): # luz de fora; a masmorra por dentro usa masmorra.luz()
    N = bpy.context.scene.world.node_tree.nodes; am, fa = amb or ('#8a78c8', .22); N['hdri'].inputs[1].default_value = 1.5; N['Background'].inputs[0].default_value = srgb(am); N['Background'].inputs[1].default_value = fa; N['vista'].inputs[1].default_value = .80; LUZ_['sol'].data.energy = 5.; LUZ_['ceu_l'].data.energy = .35
def multidao(sim=True): [setattr(o, 'hide_render', not sim) for o, *_ in GENTE_]
def vive(t):
    for o, f, v, pula in GENTE_:
        if v: o.location.z = (.13 if pula else .02)*abs(math.sin(t*v*.62+f))
    for o, y, v, p in SOLTO['anda']: o.location = (((p+v*t+60) % 120-60), y, 0) if y is not None else (p[0], p[1]+v*t, 0)
    SOLTO['balao'].location = (-26+.9*t, 60-.5*t, 58+.4*math.sin(t*.5)); SOLTO['placa'].location.z = .12*math.sin(t*1.3)
if __name__ == '__main__':
    import time; t = time.time(); limpar(); o = d9.camera(int(sys.argv[2]), int(os.environ.get('AM', 8))); cidade(); print('monta', round(time.time()-t, 1), 'objetos', len(bpy.data.objects), 'vértices', sum(len(m.vertices) for m in bpy.data.meshes)); hora(); vive(1.)
    for i, V_ in enumerate(eval(os.environ.get('CAM', '[((7, 150, 44), (0, 26, 15), 20)]'))): d9.mira(o, *V_); t = time.time(); bpy.context.scene.render.filepath = sys.argv[1].replace('.png', f'_{i}.png'); bpy.ops.render.render(write_still=True); print('render', i, round(time.time()-t, 1), flush=True)
