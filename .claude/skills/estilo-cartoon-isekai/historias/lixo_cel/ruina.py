"""A MASMORRA GRANDIOSA em volta do pátio (pedido: "como se fosse de um filme"): anel de colunas gigantes com arcos partidos, parede do fundo com rosácea por onde a luz entra, guardiões de pedra, braseiros acesos,
estandartes, correntes com lanterna, ossada, espadas de quem não voltou, raios de luz e piso em roda com medalhão. Nada entra na roda da câmera (raio 8,6 em volta de CENTRO). Só pedra pintada, contorno e luz: mesmo desenho do resto."""
from base import *; import math, numpy as np, floresta as fl
CENTRO = (0., 3.); RAIO = 11.6; OURO = '#ffb14a'
polar = lambda r, a, z=0.: V((CENTRO[0]+r*math.sin(a*G_), CENTRO[1]+r*math.cos(a*G_), z)); G_ = math.pi/180   # 0 grau = fundo (atrás do dragão), 90 = direita
BRASEIROS = [polar(9.7, a) for a in (32, -32, 74, -74, 118, -118)]; FOGO_Z = 1.62
def brilho_fogo(s, cor, n):
    """luz dos braseiros em degraus de tinta, já dentro da cor da pedra: não chuvisca e some com a distância"""
    ge = s.n('ShaderNodeNewGeometry'); p, no = ge.outputs['Position'], ge.outputs['Normal']; tot = None; vm = lambda op, a, b=None: s.n('ShaderNodeVectorMath', {0: a, **({1: b} if b is not None else {})}, operation=op)
    for b in BRASEIROS:
        d = vm('SUBTRACT', (*b.xy, FOGO_Z+.25), p).outputs[0]; r = vm('LENGTH', d).outputs[1]; f = vm('DOT_PRODUCT', vm('NORMALIZE', d).outputs[0], no).outputs[1]; e = s.conta('MULTIPLY', s.conta('MAXIMUM', s.conta('ADD', f, .25), 0.), s.conta('DIVIDE', 9.0, s.conta('ADD', s.conta('POWER', r, 2.), 1.2))); tot = e if tot is None else s.conta('ADD', tot, e)
    q = s.rampa(s.conta('MULTIPLY', tot, s.conta('ADD', .70, s.conta('MULTIPLY', n, .6))), [(0., (0, 0, 0)), (.24, (.07, .07, .07)), (.36, (.18, .18, .18)), (.56, (.36, .36, .36)), (.86, (.62, .62, .62))], 'CONSTANT'); c = s.mistura(.34, s.mistura(1., cor, srgb('#ffa04a'), 'MULTIPLY'), srgb('#a8481c')); return s.n('ShaderNodeEmission', {0: c, 1: s.conta('MULTIPLY', s.n('ShaderNodeRGBToBW', {0: q}).outputs[0], 2.6)}).outputs[0]
def _anel(vs, fs, co, c, r0, r1, h, cor, lados=40, estria=0., giro=0., inclina=None, base=True):
    """tambor de coluna: canelado, quina chanfrada, topo e fundo fechados. inclina = (graus, direção) quebra o topo na diagonal"""
    b = len(vs); q = min(.05, h*.12); Z = ((0, r0-q), (q, r0), (h-q, r1), (h, r1-q)); g = np.random.default_rng(int(abs(c.x*37+c.y*91+c.z*13)))
    dente = g.normal(0, .16, lados)
    for i, (z, r) in enumerate(Z):
        for k in range(lados):
            a = k/lados*2*math.pi+giro; e = 1-estria*(k % 2); x, y = math.cos(a)*r*e, math.sin(a)*r*e; zz = z
            if inclina and i >= 2: zz += math.tan(inclina[0]*G_)*(x*math.cos(inclina[1])+y*math.sin(inclina[1]))+dente[k]
            vs.append((c.x+x, c.y+y, c.z+zz)); t = 1. if i in (1, 2) else .84; co.append((cor[0]*t*(1-.22*(k % 2)*(estria > 0)), cor[1]*t*(1-.22*(k % 2)*(estria > 0)), cor[2]*t*(1-.16*(k % 2)*(estria > 0)), 1))
    for i in range(3): fs += [(b+i*lados+k, b+i*lados+(k+1) % lados, b+(i+1)*lados+(k+1) % lados, b+(i+1)*lados+k) for k in range(lados)]
    fs += [tuple(b+k for k in range(lados))[::-1], tuple(b+3*lados+k for k in range(lados))]
def solido(nome, vs, fs, co, traco=.022, mat='pedra_mata', liso=False):
    import mata as MT; o = malha(nome, vs, fs, bpy.data.materials.get(mat) or MT.m_pedra(mat, None), liso=liso, cor=co); traco and tracar(o, MT.tinta_fundo(), traco); return o
def coluna(B, p, alt, g, cor, quebrada=False, r=.86):
    import mata as MT; vs, fs, co = B; k = lambda f=1.: tuple(np.append(np.array(cor[:3])*g.uniform(.86, 1.12)*f, 1))
    for w, h, z in ((2.7, .42, -.12), (2.3, .34, .30)): MT._bloco(vs, fs, co, p+V((0, 0, z+h/2)), (w, w, h), g, k(.92), math.atan2(p.x-CENTRO[0], p.y-CENTRO[1])*-1, .07)
    _anel(vs, fs, co, p+V((0, 0, .64)), r*1.26, r*1.12, .30, k(1.08)); z = .94; i = 0
    while z < alt-.9: h = g.uniform(1.0, 1.35); u = z/alt; h = min(h, alt-.75-z); fim = quebrada and z+h >= alt-.9; _anel(vs, fs, co, p+V((g.normal(0, .025), g.normal(0, .025), z)), r*(1.06-.20*u), r*(1.06-.20*(u+h/alt)), h-.03, k(), 40, .055, g.uniform(0, .15), (g.uniform(20, 34), g.uniform(0, 6.28)) if fim else None); z += h; i += 1
    if not quebrada: # capitel: colar, cesto que abre, ábaco
        _anel(vs, fs, co, p+V((0, 0, z)), r*.98, r*1.02, .16, k(1.12)); _anel(vs, fs, co, p+V((0, 0, z+.16)), r*.90, r*1.34, .52, k(1.04), 24, .13); MT._bloco(vs, fs, co, p+V((0, 0, z+.84)), (2.5, 2.5, .32), g, k(1.1), math.atan2(p.x-CENTRO[0], p.y-CENTRO[1])*-1, .06); return z+1.0
    return z
def arcada(B, a, b, z, g, cores, comeco=0., fim=1., esp=.95, flecha=1.18):
    """arco ogival de aduelas entre duas colunas; comeco/fim < 1 deixa pedaço caído. por cima, duas fiadas de muro com falhas"""
    import mata as MT; vs, fs, co = B; d = V((b.x-a.x, b.y-a.y, 0)); L = d.length; u = d.normalized(); az = math.atan2(u.y, u.x); vao = L/2-.80; m = V(((a.x+b.x)/2, (a.y+b.y)/2, z)); n = 15; pt = lambda t: (-math.cos(math.pi*t)*vao*(1.-.0*t), math.sin(math.pi*t)**.86*vao*flecha*(1+.16*math.exp(-((t-.5)/.12)**2)))
    k = lambda f=1.: tuple(np.append(np.array(cores[int(g.integers(len(cores)))][:3])*g.uniform(.84, 1.12)*f, 1)); alto = vao*flecha*1.16+.45
    for i in range(n):
        t = (i+.5)/n
        if not comeco <= t <= fim: continue
        x, h = pt(t); x0, h0 = pt(max(0, t-.03)); x1, h1 = pt(min(1, t+.03)); an = math.atan2(h1-h0, x1-x0); A, F, C = [], [], []; MT._bloco(A, F, C, (0, 0, 0), (math.hypot(pt((i+1)/n)[0]-pt(i/n)[0], pt((i+1)/n)[1]-pt(i/n)[1])*1.06+.05, esp*(1.12 if i == n//2 else 1), .74 if i != n//2 else 1.0), g, k(1.06), 0., .05); R = Matrix.Rotation(az, 3, 'Z')@Matrix.Rotation(-an, 3, 'Y'); q = len(vs); c = m+u*x+V((0, 0, h)); nrm = R@V((0, 0, 1)); vs += [tuple(c+nrm*.34+R@V(v)) for v in A]; fs += [tuple(q+j for j in f) for f in F]; co += C
    for r in range(int(alto/.52)+3): # enchimento e fiadas de cima
        x = -L/2+.25*(r % 2)
        while x < L/2:
            w = g.uniform(.6, 1.1); xc = x+w/2; t = (xc+L/2)/L; h = (r+.5)*.52; dentro = abs(xc) < vao+.75 and h < (max(0, 1-(abs(xc)/(vao+.72))**2)**.5)*(vao*flecha+.95)+.12
            falta = not comeco-.05 <= t <= fim+.05 or h > alto+.9+.7*math.sin(xc*1.9+a.x)*(1 if g.random() < .9 else 0); x += w
            if dentro or falta or abs(xc) > L/2-.1: continue
            MT._bloco(vs, fs, co, m+u*xc+V((0, 0, h)), (w-.03, esp*.86, .50), g, k(.94), az, .035)
def rosacea(g, cores, y=19.2, larg=13., alt=17.):
    """parede do fundo com janela redonda gigante e porta em arco: a claridade da mata entra por ela"""
    import mata as MT; vs, fs, co = [], [], []; c0 = V((0, y, 10.4)); R = 3.5; k = lambda f=1.: tuple(np.append(np.array(cores[int(g.integers(len(cores)))][:3])*g.uniform(.84, 1.12)*f, 1))
    for r in range(int(alt/.62)):
        x = -larg/2-.3*(r % 2); h = (r+.5)*.62
        while x < larg/2:
            w = g.uniform(.8, 1.5); xc = x+w/2; x += w; topo = alt-1.0*abs(xc)*.55-1.1*abs(math.sin(xc*1.3+.6))
            if math.hypot(xc, h-c0.z) < R+.55 or h > topo or (abs(xc) < 2.0 and h < 4.2+math.sqrt(max(0, 4-xc*xc))): continue
            MT._bloco(vs, fs, co, V((xc, y, h)), (w-.03, 1.0, .60), g, k(.95), 0., .04)
    for n, r_, tm, esp in ((30, R+.30, (.80, 1.35, .72), 0.), (12, 1.15, (.66, .7, .30), 0.)): # aros
        for i in range(n):
            a = 2*math.pi*(i+.5)/n
            if n == 30 and i in (3, 4): continue
            A, F, C = [], [], []; MT._bloco(A, F, C, (0, 0, 0), tm, g, k(1.12), 0., .05); R_ = Matrix.Rotation(-a+math.pi/2, 3, 'Y'); q = len(vs); vs += [tuple(c0+V((math.cos(a)*r_, -.1, math.sin(a)*r_))+Matrix.Rotation(math.pi/2-a, 3, 'Y')@V(v)) for v in A]; fs += [tuple(q+j for j in f) for f in F]; co += C
    for i in range(12): # raios de pedra, com dois partidos
        a = 2*math.pi*i/12; L = R-1.2 if i not in (4, 9) else .9; A, F, C = [], [], []; MT._bloco(A, F, C, (0, 0, 0), (.24, .5, L), g, k(1.08), 0., .04); q = len(vs); r_ = 1.25+L/2; vs += [tuple(c0+V((math.cos(a)*r_, 0, math.sin(a)*r_))+Matrix.Rotation(math.pi/2-a, 3, 'Y')@V(v)) for v in A]; fs += [tuple(q+j for j in f) for f in F]; co += C
    return solido('rosacea', vs, fs, co, .026)
def guardiao(p, olhar, alt, g, cor, sem_cabeca=False):
    """estátua de cavaleiro encapuzado com as duas mãos no cabo da espada fincada; olhos acesos lá no fundo do capuz"""
    import mata as MT; vs, fs, co = [], [], []; e = alt/8.; Rz = Matrix.Rotation(olhar, 3, 'Z'); k = lambda f: tuple(np.append(np.array(cor[:3])*f, 1)); P = lambda x, y, z: tuple(p+Rz@V((x*e, y*e, z*e)))
    def pele(aneis, lados=44, dobra=0., nd=9, f=1., tampa=True, abre=None):
        """superfície por anéis (cx, cy, z, rx, ry); dobra = pregas do manto"""
        b = len(vs)
        for i, (cx, cy, z, rx, ry) in enumerate(aneis):
            u = i/(len(aneis)-1)
            for j in range(lados): a = j/lados*2*math.pi; w = 1+dobra*(1-u)**.6*math.sin(a*nd+1.3*math.sin(a*2)); vs.append(P(cx+math.cos(a)*rx*w, cy+math.sin(a)*ry*w, z)); t = f*(.80 if math.sin(a*nd+1.3*math.sin(a*2)) < -.35 and dobra else 1.); co.append(k(t))
        for i in range(len(aneis)-1): fs.extend((b+i*lados+j, b+i*lados+(j+1) % lados, b+(i+1)*lados+(j+1) % lados, b+(i+1)*lados+j) for j in range(lados))
        if tampa: fs.append(tuple(b+j for j in range(lados))[::-1]); fs.append(tuple(b+(len(aneis)-1)*lados+j for j in range(lados)))
    for w, h, z in ((3.7, .5, 0), (3.2, .4, .5)): MT._bloco(vs, fs, co, p+V((0, 0, (z+h/2)*e-.1)), (w*e, w*e, h*e), g, k(.9), olhar, .08)
    pele([(0, 0, .9, 1.42, 1.18), (0, 0, 2.0, 1.20, 1.0), (0, 0, 3.4, 1.02, .84), (0, .02, 4.6, 1.0, .78), (0, .04, 5.4, 1.12, .78), (0, .05, 5.9, 1.05, .70), (0, .03, 6.2, .62, .55)], dobra=.085)
    pele([(0, .05, 4.9, 1.46, .98), (0, .05, 5.5, 1.34, .88), (0, .05, 5.95, 1.02, .74), (0, .02, 6.25, .55, .52)], dobra=.05, nd=7, f=1.10)   # murça
    for l in (-1, 1): # braços que descem até o cabo
        Q = [V(q) for q in ((l*1.12, -.05, 5.5), (l*1.30, -.42, 4.75), (l*.80, -.95, 4.15), (l*.22, -1.22, 4.25))]; b = len(vs); C = spline(Q, 12)
        for i, c in enumerate(C):
            t = (C[min(12, i+1)]-C[max(0, i-1)]).normalized(); x = t.cross(V((0, 0, 1))).normalized(); y = x.cross(t); r = .44-.22*(i/12)
            for j in range(16): a = j/16*2*math.pi; q = c+x*math.cos(a)*r+y*math.sin(a)*r; vs.append(P(*q)); co.append(k(1.05 if i < 10 else .9))
        for i in range(12): fs.extend((b+i*16+j, b+i*16+(j+1) % 16, b+(i+1)*16+(j+1) % 16, b+(i+1)*16+j) for j in range(16))
        fs.append(tuple(b+12*16+j for j in range(16)))
    if not sem_cabeca: # capuz aberto na frente
        pele([(0, .06, 6.0, .58, .56), (0, .06, 6.5, .72, .72), (0, .10, 7.05, .74, .76), (0, .18, 7.55, .56, .62), (0, .30, 7.95, .20, .26), (0, .36, 8.05, .04, .05)], f=1.08)
    o = solido('guardiao', vs, fs, co, .020*e, liso=True)
    if not sem_cabeca:
        t = [P(math.cos(a)*.47, -.60-.13*math.sin(a)**2-.03, 6.78+math.sin(a)*.62) for a in np.linspace(0, 2*math.pi, 28, endpoint=False)]; malha('guardiao_vazio', t, [tuple(range(28))], MT.liso('vazio', '#15122a'), liso=False).visible_shadow = False
        for l in (-1, 1): t = [P(l*.17+math.cos(a)*.085, -.80, 6.86+math.sin(a)*.036-l*.0) for a in np.linspace(0, 2*math.pi, 12, endpoint=False)]; malha('guardiao_olho', t, [tuple(range(12))], tinta('olho_guardiao', '#a9ecff'), liso=False).visible_shadow = False
    fe = MT.liso('ferro_velho', '#8b8fb0'); q = [P(x, y-1.42, z) for x, y, z in ((-.20, 0, 3.9), (.20, 0, 3.9), (.17, 0, 1.2), (0, 0, .92), (-.17, 0, 1.2), (0, -.09, 3.9), (0, -.08, 1.25), (0, .09, 3.9), (0, .08, 1.25))]; s_ = malha('guardiao_lamina', q, [(0, 5, 6, 4), (5, 1, 2, 6), (4, 6, 3), (6, 2, 3), (1, 7, 8, 2), (7, 0, 4, 8), (2, 8, 3), (8, 4, 3)], fe, liso=False); tracar(s_, MT.tinta_fundo(), .018*e); vs, fs, co = [], [], []
    MT._bloco(vs, fs, co, V(P(0, -1.42, 3.98)), (1.35*e, .24*e, .20*e), g, k(1.1), olhar, .04); MT._bloco(vs, fs, co, V(P(0, -1.42, 4.45)), (.16*e, .16*e, .80*e), g, k(.8), olhar, .03); MT._bloco(vs, fs, co, V(P(0, -1.42, 4.95)), (.30*e, .30*e, .30*e), g, k(1.15), olhar, .07); solido('guardiao_cabo', vs, fs, co, .016*e); return o
class Chama:
    """labareda recortada em três tintas, sempre de frente para a câmera, com desenho novo por quadro"""
    def __init__(s, p, alt, larg, sem): s.p, s.a, s.l, s.s = V(p), alt, larg, sem; s.o = [malha('chama_viva', [(0, 0, .01*j) for j in range(26)], [(25-j, 24-j, j+1, j) for j in range(12)], tinta('chama%d' % i, c), liso=False) for i, c in enumerate(('#ff6a1c', '#ffb02e', '#fff0a8'))]; [setattr(o, 'visible_shadow', False) for o in s.o]
    def em(s, f, cam):
        d = V((cam.x-s.p.x, cam.y-s.p.y, 0)).normalized(); r = V((-d.y, d.x, 0))
        if not hasattr(s, 'h'):
            q = No('clarao_fogo'); uv = q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]; r_ = q.n('ShaderNodeVectorMath', {0: uv}, operation='LENGTH').outputs[1]; a = q.conta('MULTIPLY', q.conta('POWER', q.conta('MAXIMUM', q.conta('SUBTRACT', 1., r_), 0.), 2.), .50); lp = q.n('ShaderNodeLightPath').outputs['Is Camera Ray']; m = bpy.data.materials.get('clarao_fogo_ok') or q.fim(q.n('ShaderNodeMixShader', {0: q.conta('MULTIPLY', a, lp), 1: q.n('ShaderNodeBsdfTransparent').outputs[0], 2: q.n('ShaderNodeEmission', {0: srgb('#ff9a3c')}).outputs[0]}).outputs[0]); s.h = malha('clarao', [(0, 0, 0)]*4, [(0, 1, 2, 3)], m, uv=[(-1, -1), (1, -1), (1, 1), (-1, 1)], liso=False); s.h.visible_shadow = s.h.visible_diffuse = False
        t = 2.7*(1+.05*math.sin(f*1.3+s.s)); c = s.p+V((0, 0, s.a*.40))+d*.25; s.h.data.vertices.foreach_set('co', np.array([c-r*t-V((0, 0, t)), c+r*t-V((0, 0, t)), c+r*t+V((0, 0, t)), c-r*t+V((0, 0, t))], np.float32).ravel()); s.h.data.update()
        for i, o in enumerate(s.o):
            k = (1., .70, .40)[i]; A, B = [], []; pu = 1+.10*math.sin(f*.9+s.s)+.06*math.sin(f*2.1+s.s*2)
            for j in range(13):
                v = j/12; w = s.l*k*(math.sin(math.pi*min(1, v*.86+.14))**.8)*(1-v)**.35*(1+.16*math.sin(v*9-f*.75+s.s+i)); x = s.l*.42*v**1.3*math.sin(v*4.2-f*.52+s.s)+s.l*.12*math.sin(f*.31+s.s)*v; z = v*s.a*k**.75*pu
                A.append(s.p+r*(x-w)+V((0, 0, z))+d*.02*i); B.append(s.p+r*(x+w)+V((0, 0, z))+d*.02*i)
            o.data.vertices.foreach_set('co', np.array(A+B[::-1], np.float32).ravel()); o.data.update()
def braseiro(p, g, cor, sem):
    import mata as MT; vs, fs, co = [], [], []; k = lambda f: tuple(np.append(np.array(cor[:3])*f, 1)); MT._bloco(vs, fs, co, p+V((0, 0, .10)), (1.05, 1.05, .34), g, k(.95), .3, .05); _anel(vs, fs, co, p+V((0, 0, .26)), .34, .24, .62, k(1.05), 20, .07); _anel(vs, fs, co, p+V((0, 0, .88)), .26, .40, .16, k(1.1), 20); solido('braseiro_pe', vs, fs, co, .016)
    vs, fs, co = [], [], []; fe = MT.liso('ferro_mata', '#4a4560'); L = 26
    for r, z in ((.22, 1.04), (.52, 1.20), (.66, 1.44), (.70, 1.56), (.60, 1.54), (.45, 1.46)): vs += [tuple(p+V((math.cos(a)*r, math.sin(a)*r, z))) for a in np.linspace(0, 2*math.pi, L, endpoint=False)]
    fs = [(i*L+j, i*L+(j+1) % L, (i+1)*L+(j+1) % L, (i+1)*L+j) for i in range(5) for j in range(L)]; tracar(malha('braseiro', vs, fs, fe), MT.tinta_fundo(), .016); malha('brasa_viva', [tuple(p+V((math.cos(a)*.60, math.sin(a)*.60, 1.52))) for a in np.linspace(0, 2*math.pi, L, endpoint=False)], [tuple(range(L))], tinta('brasa_viva', '#ff7a26'), liso=False)
    return Chama(p+V((0, 0, 1.46)), 1.9, .62, sem)
def pano(nome, topo, u, w, h, g, cor, ouro):
    """estandarte rasgado que cai do arco: pregas, barra dourada, emblema de chama e a ponta em farrapo"""
    import mata as MT; n, m = 16, 22; vs, fs, co = [], [], []; c0, c1 = np.array(srgb(cor)), np.array(srgb(ouro)); pt = [h*(1-.10*g.random()-.16*(j % 3 == 0)) for j in range(n+1)]; nr = V((-u.y, u.x, 0))
    for i in range(m+1):
        for j in range(n+1): x = j/n-.5; z = pt[j]*i/m; on = .11*math.sin(j*1.15+i*.10)*(.3+.7*i/m); vs.append(tuple(topo+u*(x*w)+nr*on+V((0, 0, -z)))); b = abs(x) > .41 or i < 2; X, Z = x*2.1, (i/m-.42)*3.4; em = abs(X) < .42*(1-abs(Z))**.6 and abs(Z) < 1 and not (abs(X) < .17*(1-abs(Z-.25)*1.6) and Z > -.35) if abs(Z) < 1 else False; q = c1 if b or em else c0*(1.18 if math.sin(j*1.15+i*.10) > .2 else .84); co.append((*q[:3], 1))
    for i in range(m):
        for j in range(n): (i > m-7 and g.random() < .16) or fs.append((i*(n+1)+j, i*(n+1)+j+1, (i+1)*(n+1)+j+1, (i+1)*(n+1)+j))
    mt = bpy.data.materials.get('pano_ruina')
    if not mt: s = No('pano_ruina'); mt = s.fim(fl.com_nevoa(s, s.n('ShaderNodeBsdfDiffuse', {0: s.n('ShaderNodeVertexColor', layer_name='cor').outputs[0]}).outputs[0]))
    return malha(nome, vs, fs, mt, liso=True, cor=co)
def corrente(topo, comp, lanterna=True):
    """corrente de elos com lanterna acesa na ponta"""
    import mata as MT; fe = MT.liso('ferro_mata', '#4a4560'); vs, fs = [], []; n = int(comp/.17)
    for i in range(n):
        b = len(vs); c = topo-V((0, 0, .17*i)); P = [(math.cos(a)*.055, math.sin(a)*.115) for a in np.linspace(0, 2*math.pi, 10, endpoint=False)]
        for x, z in P:
            for d in (-.017, .017): vs.append(tuple(c+(V((x, d, z)) if i % 2 else V((d, x, z)))))
        for j in range(10):
            k = (j+1) % 10; fs.append((b+2*j, b+2*k, b+2*k+1, b+2*j+1)); Q = len(vs); vs += [tuple(V(vs[b+2*j])*.0+c+(V((P[j][0]*.62, 0, P[j][1]*.78)) if i % 2 else V((0, P[j][0]*.62, P[j][1]*.78))))]; fs.append((b+2*j, Q, b+2*k)) if False else None
    malha('corrente', vs, fs, fe, liso=False)
    if lanterna: p = topo-V((0, 0, .17*n+.32)); tracar(malha(*(lambda r: ('lanterna', [tuple(p+V((math.cos(a)*q, math.sin(a)*q, z))) for q, z in r for a in np.linspace(0, 2*math.pi, 6, endpoint=False)], [(i*6+j, i*6+(j+1) % 6, (i+1)*6+(j+1) % 6, (i+1)*6+j) for i in range(len(r)-1) for j in range(6)]))(((.02, .34), (.20, .24), (.24, .20), (.19, .18))), fe, liso=False), MT.tinta_fundo(), .012); malha('lanterna_luz', [tuple(p+V((math.cos(a)*q, math.sin(a)*q, z))) for q, z in ((.17, .18), (.15, -.18)) for a in np.linspace(0, 2*math.pi, 6, endpoint=False)], [(j, (j+1) % 6, 6+(j+1) % 6, 6+j) for j in range(6)], tinta('lanterna_luz', '#ffd884'), liso=False); tracar(malha('lanterna_pe', [tuple(p+V((math.cos(a)*q, math.sin(a)*q, z))) for q, z in ((.19, -.18), (.21, -.24), (.05, -.30)) for a in np.linspace(0, 2*math.pi, 6, endpoint=False)], [(i*6+j, i*6+(j+1) % 6, (i+1)*6+(j+1) % 6, (i+1)*6+j) for i in range(2) for j in range(6)], fe, liso=False), MT.tinta_fundo(), .012)
def ossada(p, giro, g, e=1.):
    """costelas de um dragão antigo saindo do chão, com a espinha"""
    import mata as MT; os_ = MT.liso('osso_velho', '#d8cfc4'); mt = MT.tinta_fundo(); R = Matrix.Rotation(giro, 3, 'Z')
    def tubo(nome, Q, ra, sg=14):
        C = spline([V(p)+R@(V(q)*e) for q in Q], sg); vs = []; L = 10
        for i, c in enumerate(C): t = (C[min(sg, i+1)]-C[max(0, i-1)]).normalized(); x = t.cross(V((.3, .2, 1))).normalized(); y = x.cross(t); u = i/sg*(len(ra)-1); k = min(int(u), len(ra)-2); r = mix(ra[k], ra[k+1], u-k)*e; vs += [tuple(c+x*math.cos(a)*r+y*math.sin(a)*r) for a in np.linspace(0, 2*math.pi, L, endpoint=False)]
        tracar(malha(nome, vs, [(i*L+j, i*L+(j+1) % L, (i+1)*L+(j+1) % L, (i+1)*L+j) for i in range(sg) for j in range(L)]+[tuple(range(L))[::-1], tuple(sg*L+j for j in range(L))], os_), mt, .016)
    for i in range(6):
        for l in (-1, 1): h = (2.5, 3.0, 3.2, 3.0, 2.5, 1.9)[i]*(1. if g.random() < .8 else .55); x = -2.6+i*1.05; tubo('costela', [(x, l*.15, -.1), (x+.1, l*1.25, h*.34), (x+.2, l*1.42, h*.72), (x+.38, l*.75, h)], [.15, .15, .11, .03])
def espada_fincada(p, tomba, giro, g, alt=1.25):
    import mata as MT; R = Matrix.Rotation(giro, 3, 'Z')@Matrix.Rotation(tomba, 3, 'X'); P = lambda x, y, z: tuple(p+R@V((x, y, z))); la = MT.liso('ferro_velho', '#8b8fb0'); ca = MT.liso('cabo_velho', '#7a5236'); mt = MT.tinta_fundo(); w = .055
    tracar(malha('esp_lam', [P(-w, 0, -.2), (P(0, -.018, -.2)), P(w, 0, -.2), P(0, .018, -.2), P(-w, 0, alt*.72), P(0, -.018, alt*.72), P(w, 0, alt*.72), P(0, .018, alt*.72)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], la, liso=False), mt, .009)
    for (x, y, z), (a, b, c), m in (((0, 0, alt*.74), (.20, .035, .035), ca), ((0, 0, alt*.86), (.028, .028, alt*.12), ca), ((0, 0, alt), (.045, .045, .045), la)): q = [P(x+i*a, y+j*b, z+k*c) for k in (-1, 1) for j in (-1, 1) for i in (-1, 1)]; tracar(malha('esp_cabo', q, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], m, liso=False), mt, .009)
def raios_de_luz(g):
    """feixes da claridade entrando por cima, na direção do sol: folhas de luz quase transparentes, de borda macia"""
    s = No('raio_luz'); uv = s.n('ShaderNodeUVMap', uv_map='uv').outputs[0]; x = s.n('ShaderNodeSeparateXYZ', {0: uv}); u, v = x.outputs[0], x.outputs[1]; lado = s.conta('POWER', s.conta('SINE', s.conta('MULTIPLY', u, math.pi)), 1.6); alto = s.n('ShaderNodeMapRange', {0: v, 1: 0., 2: .45}).outputs[0]; topo = s.n('ShaderNodeMapRange', {0: v, 1: 1., 2: .8}).outputs[0]
    a = s.conta('MULTIPLY', s.conta('MULTIPLY', lado, alto), s.conta('MULTIPLY', topo, .20)); lp = s.n('ShaderNodeLightPath').outputs['Is Camera Ray']; m = s.fim(s.n('ShaderNodeMixShader', {0: s.conta('MULTIPLY', a, lp), 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: s.n('ShaderNodeEmission', {0: srgb('#e9f2ff')}).outputs[0]}).outputs[0]); import mata as MT; d = V(MT.LUZ_DIR).normalized()
    for i, (x_, y_, w) in enumerate(((-4.6, 10.8, 1.5), (-1.2, 13.4, 2.1), (3.4, 12.6, 1.2), (6.6, 9.0, 1.7), (-8.4, 5.0, 1.4), (8.4, 1.0, 1.9), (-7.6, -2.6, 1.6), (3.8, -7.4, 1.3), (-3.6, -8.2, 1.8))):
        b = V((x_, y_, -.1)); t = b-d*(15./abs(d.z)); 
        for k in range(2): n = V((math.cos(k*1.57+i), math.sin(k*1.57+i), 0)); n = (n-d*n.dot(d)).normalized(); o = malha('raio', [b-n*w*.75, b+n*w*.75, t+n*w*.5, t-n*w*.5], [(0, 1, 2, 3)], m, uv=[(0, 0), (1, 0), (1, 1), (0, 1)], liso=False); o.visible_shadow = o.visible_diffuse = False
def piso_roda(g, r1=9.3):
    """piso em anéis de pedra em volta do medalhão, com um friso claro; na beirada as pedras vão faltando"""
    import mata as MT; vs, fs, co = [], [], []; cx, cy = CENTRO; m = MT.m_pedra('pedra_patio', None, .86); r = 1.75; j = 0
    while r < r1:
        friso = j in (2, 6); d = .34 if friso else g.uniform(.80, 1.02); n = max(8, round(2*math.pi*(r+d/2)/(.62 if friso else g.uniform(.95, 1.25)))); fa = max(0, (r-6.6)/(r1-6.6))
        for i in range(n):
            a = 2*math.pi*(i+(j % 2)*.5+g.normal(0, .03))/n; x, y = cx+math.sin(a)*(r+d/2), cy+math.cos(a)*(r+d/2)
            if g.random() < .45*fa**1.5+.015*(r > 4): continue
            A, B_, C = [], [], []; rc = r+d/2; la = 2*math.pi*rc/n; cr = tuple(np.append(np.array(srgb(MT.PEDRA[int(g.integers(6))]))[:3]*g.uniform(.86, 1.12)*(np.array([1.40, 1.26, 1.02]) if friso else np.array([1.12, 1.09, 1.10])), 1)); MT._bloco(A, B_, C, (0, 0, 0), (la-.055, d-.055, .16), g, cr, 0., .03); q = len(vs); z = fl.altura(x, y)-.055+g.uniform(-.010, .010); ti = g.normal(0, .006, 2)
            vs += [(cx+math.sin(a+v[0]/rc)*(rc+v[1]), cy+math.cos(a+v[0]/rc)*(rc+v[1]), z+v[2]+v[0]*ti[0]+v[1]*ti[1]) for v in A]; fs += [tuple(q+k for k in f)[::-1] for f in B_]; co += C
        r += d; j += 1
    solido('laje', vs, fs, co, .012, 'pedra_patio'); vs, fs, co = [], [], []; R_ = np.arange(1.5, r1-.3, .30); n = 72   # rejunte: terra clara com musgo, para o vão entre as pedras não virar buraco preto
    for i, q in enumerate(R_):
        for k in range(n): a = 2*math.pi*k/n; x, y = cx+math.sin(a)*q, cy+math.cos(a)*q; vs.append((x, y, fl.altura(x, y)+.006)); mu = .5+.5*math.sin(x*1.7+math.sin(y*1.3)*2)*math.sin(y*1.9+1); co.append((*(np.array(srgb('#8a7470'))[:3]*(1-.6*mu)+np.array(srgb('#66804a'))[:3]*.6*mu), 1))
        if i: fs += [((i-1)*n+k, i*n+k, i*n+(k+1) % n, (i-1)*n+(k+1) % n) for k in range(n)]
    solido('rejunte', vs, fs, co, 0, 'pedra_patio'); vs, fs, co = [], [], []; c = np.array(srgb('#a3937f'))[:3]
    for r_, h, k in ((1.72, .030, 1.05), (1.38, .040, 1.38), (1.18, .046, .92)): _anel(vs, fs, co, V((cx, cy, -.046)), r_, r_, h+.012, (*c*k, 1), 48)
    for i in range(8): # estrela do medalhão
        a = i*math.pi/4; b = len(vs); q = .95 if i % 2 == 0 else .62
        for x, y in ((0, 0), (.16, .24), (0, q), (-.16, .24)): vs.append((cx+math.cos(a)*x+math.sin(a)*y, cy-math.sin(a)*x+math.cos(a)*y, .016)); co.append((*c*1.5*np.array([1.05, 1., .82]), 1))
        fs.append((b, b+1, b+2, b+3)[::-1])
    solido('medalhao', vs, fs, co, .010, 'pedra_patio')
def ergue(g, cores):
    """monta tudo; devolve vivo(quadro, câmera), que redesenha as labaredas"""
    import mata as MT; cs = [np.array(srgb(c)) for c in cores]; B = ([], [], []); P, Z = {}, {}
    for i, a in enumerate(range(15, 375, 30)): a_ = a if a < 180 else a-360; q = a in (105, 165, 225, 285); al = {105: 6.4, 165: 3.6, 225: 8.2, 285: 5.2}.get(a, 11.4); P[a] = polar(RAIO, a); Z[a] = coluna(B, P[a], al, g, cs[i % len(cs)], q)
    solido('coluna', *B, .024); B = ([], [], [])
    for a, b, c0, c1 in ((315, 345, 0, 1), (345, 15, 0, 1), (15, 45, 0, 1), (45, 75, 0, .62), (75, 105, 0, .30), (135, 105, 0, .36), (195, 225, 0, .30), (255, 285, 0, .40), (315, 285, 0, .44), (255, 225, 0, .28)): arcada(B, P[a], P[b], min(Z[a], 11.45)-.05, g, cs, c0, c1)
    solido('arcada', *B, .020); rosacea(g, cs); B = ([], [], []); lo = {}   # segunda ruína, mais alta e mais longe: a névoa come a cor e dá o tamanho do lugar
    for i, a in enumerate(range(50, 311, 20)):
        if 160 < a < 200: continue
        lo[a] = polar(19.5, a); q = a in (110, 150, 250); coluna(B, lo[a], 9.5 if q else 15.5, g, cs[i % len(cs)]*.92, q, 1.0)
    for a in lo: b = a+20; b in lo and not {a, b} & {110, 150, 250} and arcada(B, lo[a], lo[b], 16.4, g, cs, 0, 1)
    solido('coluna_longe', *B, .034).visible_shadow = False   # longe demais para fazer sombra no pátio: sem isto o chão da luta fica todo escuro
    for a, h, sc in ((30, 8.8, 0), (-30, 8.8, 0), (90, 7.6, 1), (-120, 8.2, 0), (150, 7.8, 0)): p = polar(12.4 if abs(a) == 30 else 11.8, a, -.1); d = V((CENTRO[0], CENTRO[1], 0))-p; guardiao(p, math.atan2(d.x, -d.y), h, g, cs[1]*1.04, bool(sc))
    F = [braseiro(p, g, cs[0], i*1.7) for i, p in enumerate(BRASEIROS)]
    for a, b, c, t in ((345, 15, '#25508c', .5), (315, 345, '#25508c', .5), (15, 45, '#25508c', .5), (45, 75, '#2f6a72', .30)): d = P[b]-P[a]; u = V((d.x, d.y, 0)).normalized(); cam = V((CENTRO[0], CENTRO[1], 0))-P[a]; pano('estandarte', P[a]+u*(d.length*(.17 if t != .30 else .16))+V((0, 0, 11.0))+V((cam.x, cam.y, 0)).normalized()*1.25, u, 1.35, 5.4+.8*math.sin(a), g, c, '#d9b45a')
    for a, z, c in ((0, 15.2, 5.2), (30, 14.6, 3.4), (-30, 14.6, 4.6), (62, 12.9, 3.6), (-58, 12.6, 5.0)): corrente(polar(RAIO*.985, a, z), c)
    ossada(polar(10.6, -92), .35, g, .92); R = [(polar(g.uniform(8.9, 10.6), a, .12), (g.uniform(.35, 1.1), g.uniform(.4, .9), g.uniform(.3, .75)), g.uniform(0, 3)) for a in list(g.uniform(20, 160, 26))+list(g.uniform(-160, -20, 26))]; MT.pedras('entulho', R, 21, .016)
    vs, fs, co = [], [], []; [(_anel(A, F2, C, V((0, 0, 0)), .84, .80, 1.15, (*cs[2][:3], 1), 40, .055), vs.extend(tuple(Q@V(v)+o) for v in A), fs.extend(tuple(b+j for j in f) for f in F2), co.extend(C)) for (A, F2, C), Q, o, b in (((([], [], []), Matrix.Rotation(r, 3, 'Z')@Matrix.Rotation(math.pi/2, 3, 'Y'), polar(d, a, .72), 164*0+i*160) for i, (a, d, r) in enumerate(((101, 9.6, .4), (108, 10.3, .55), (-146, 9.9, 2.1)))))]; solido('tambor_caido', vs, fs, co, .020)
    for i in range(20): a = g.choice([-1, 1])*g.uniform(24, 156); espada_fincada(polar(g.uniform(8.8, 9.9), a, 0.), g.normal(0, .22), g.uniform(0, 6.28), g, g.uniform(1.05, 1.5))
    raios_de_luz(g); return lambda f, cam: [c.em(f, cam) for c in F]
