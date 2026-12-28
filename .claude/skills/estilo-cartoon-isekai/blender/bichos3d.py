"""CERVO E CAPIVARA DE ARTISTA, em tamanho real. Cervo: malha e caminhada de Eseyeyo ("Walk Deer"), pintura nossa (pinta_cervo.py). Capivara: malha, pelo, textura e esqueleto de artoire ("Capybara"), caminhada nossa. Os dois CC BY 4.0 (Sketchfab).
b = Cervo3D('macho'|'femea'|'filhote', sem, esc); c = Capivara3D(sem, esc); b.vive(antes, agora) com dict(pos, giro, fi, vira, pesc, chao={'fe': dz...}); b.passada = metros por volta
prova: python bichos3d.py <saida.png> <cervo|capivara> <vistas|anda|perto> [largura]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cavalo_real import *; from manada import _palco, _mira, _mexe; AB = os.path.join(AQ_, '..', 'assets', 'bichos'); QT = ('fe', 'fd', 'te', 'td'); _D = {}
def normais_de(P, T3): a, b, c = (P[T3[:, k]] for k in range(3)); fn = np.cross(b-a, c-a); n = np.zeros_like(P); [np.add.at(n, T3[:, k], fn) for k in range(3)]; return uni(n)
def mat_foto(nome, img, alfa=False, viva=.15, brilho=.05, esc=1.):
    """a pintura do bicho direto na luz da cena, com um pouco de luz própria (sombra colorida, nunca preta)"""
    if bpy.data.materials.get(nome): return bpy.data.materials[nome]
    s = No(nome); im = s.t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(AB, img), check_existing=True); s.t.links.new(s.n('ShaderNodeUVMap', uv_map='uv').outputs[0], im.inputs[0]); c = s.mistura(1., im.outputs[0], s.n('ShaderNodeAttribute', attribute_name='cor').outputs[0], 'MULTIPLY')
    d = s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]; g = s.n('ShaderNodeBsdfGlossy', {0: (1, .94, .85, 1), 'Roughness': .5}).outputs[0]; f = s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeLayerWeight', {0: .35}).outputs[1], 1: .05, 2: .9, 3: brilho*.4, 4: brilho*2}).outputs[0]; sh = s.n('ShaderNodeMixShader', {0: f, 1: d, 2: g}).outputs[0]; sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeEmission', {0: s.mistura(1., c, (.80, .84, 1., 1), 'MULTIPLY'), 1: viva}).outputs[0]}).outputs[0]; _mexe(s); sh = fl.com_nevoa(s, sh)
    if alfa: sh = s.n('ShaderNodeMixShader', {0: im.outputs[1], 1: s.n('ShaderNodeBsdfTransparent').outputs[0], 2: sh}).outputs[0]
    return s.fim(sh)
def _pele(nome, n, F, mats, uv, cor, idx=None):
    o = malha(nome, np.zeros((n, 3)), F, mats[0], cor=np.concatenate([cor, np.ones((n, 1))], 1)); m = o.data; [m.materials.append(x) for x in mats[1:]]; m.attributes.new('vel', 'FLOAT_VECTOR', 'POINT')
    if uv is not None: u = m.uv_layers.new(name='uv'); u.data.foreach_set('uv', np.asarray(uv, np.float32).ravel())
    if idx is not None: m.polygons.foreach_set('material_index', np.asarray(idx, np.int32))
    return o
class _Bicho:
    visto = None; P = property(lambda s: [('pele', s, None)])
    def mostra(s, sim):
        if s.visto != sim: s.visto = sim; [setattr(o, 'hide_render', not sim) for o in s.objetos()]
    def _poe(s, o, X, v): m = o.data; m.vertices.foreach_set('co', X.astype(np.float32).ravel()); m.attributes['vel'].data.foreach_set('vector', v); m.update()
def cor_olho(p, sd, frente=.30): # olho de presa: todo escuro, íris castanha funda, brilho do céu em cima
    p = uni(p-(p.max(0)+p.min(0))/2); k = p@uni(np.array([.93*sd, -frente, .10])); h = p@uni(np.array([.70*sd, -.42, .64])); c = np.repeat(hxl('#0c0605')[None], len(p), 0); c = c+(hxl('#4a2814')-c)*(MN.passo(k, .55, .72)*(1-MN.passo(k, .84, .93)))[:, None]; c[h > .945] = (1.25, 1.25, 1.2); return c
class Cervo3D(_Bicho):
    nome = 'cervo3d'
    def __init__(s, tipo='macho', sem=0, esc=None):
        if 'c' not in _D:
            z = dict(np.load(AB+'/cervo.npz')); V_ = z['V'].astype(float); k = len(V_); S = CubicSpline(np.arange(k+1)/k, np.concatenate([V_, V_[:1]]), bc_type='periodic'); z['V48'] = S(np.arange(48)/48); t = z['t'].astype(int); i0 = np.r_[0, np.cumsum(t)[:-1]]; f = z['f']; z['F'] = [tuple(int(x) for x in f[a:a+q]) for a, q in zip(i0, t)]; z['tri'] = np.concatenate([np.stack([f[i0], f[i0+1], f[i0+2]], 1), np.stack([f[i0[t == 4]], f[i0[t == 4]+2], f[i0[t == 4]+3]], 1)]); _D['c'] = z
        z = s.z = _D['c']; s.tipo = tipo; s.esc = esc or dict(macho=1.06, femea=.94, filhote=.60)[tipo]; s.passada = float(z['PASSO'])*s.esc; V0 = z['V'][0].astype(float); n = len(V0); g = np.random.default_rng(sem); cor = np.repeat((np.array([1., 1., 1.])*g.uniform(.93, 1.06)*np.array([1.03, 1., .95])**g.uniform(-1, 1))[None], n, 0)
        for sd in (-1, 1): m = z['olho']&((V0[:, 0]-.05)*sd > 0); cor[m] = cor_olho(V0[m], sd)
        s.o = _pele('cervo3d', n, z['F'], [mat_foto('cervo_pelo', 'cervo.jpg'), mat_olho()], z['uv'], cor, [int(z['olho'][f[0]]) for f in z['F']]); s.h = _pele('cervo3d_tinta', n, z['F'], [mat_tinta()], None, np.ones((n, 3))); s.h.visible_shadow = s.h.visible_glossy = False; [liso(o) for o in (s.o, s.h)]
        u = 1/.0088; Y, Z = V0[:, 1]*u+10, V0[:, 2]*u; e = np.array([-37., 30.]); e /= np.linalg.norm(e); t = (Y+25)*e[0]+(Z-108)*e[1]; s.w1 = MN.passo(t, -4, 34)*(Z > 62)*(Y < 6); s.w2 = MN.passo(t, 34, 50)*(Y < -45)*(Z > 110); s.w1[z['olho']] = s.w2[z['olho']] = 1.; c = z['chifre']; s.w1[c] = s.w2[c] = 1.; s.B1 = np.array([0., (-22-10)/u, 104/u]); s.B2 = np.array([4.5/u, (-59-10)/u, 137/u])
        ore = (np.abs(V0[:, 0]*u-5.9) > 10.5)&(Z > 137)&(Y < -48)&(Y > -64)&~c&~z['olho']; s.ore = [(ore&((V0[:, 0]*u-5.9)*sd > 0), np.array([(5.9+10*sd)/u, (-57-10)/u, 140/u]), sd) for sd in (-1, 1)]; s.wo = MN.passo(np.abs(V0[:, 0]*u-5.9), 10.5, 17)
        s.enc = None
        if tipo != 'macho': s.enc = [(c&((V0[:, 0]*u-5.9)*sd > 0)) for sd in (-1, 1)]; s.enc = [(m, np.where(m&(Z < 152.5))[0]) for m in s.enc]
        s.cabeca = 1.22 if tipo == 'filhote' else 1.; s.pe = MN.passo(.62-z['perna'], 0, .50)*~z['olho']; s.esp = np.where(z['olho'], -.004, np.where(s.w2 > .5, .0030, .0048))[:, None]
    def corpo(s, q):
        z = s.z; x = (q['fi'] % 1.)*48; j = int(x) % 48; f = x-int(x); P = z['V48'][j]*(1-f)+z['V48'][(j+1) % 48]*f; vi, pe, ca = q.get('vira', 0.), q.get('pesc', 0.), q.get('cab', 0.)
        for m, B, sd in s.ore: a = sd*(.35*q.get('orelha', 0.)+.10*np.sin(q.get('f', q['fi'])*7+sd)); P[m] += ((P[m]-B)@RZ(a).T+B-P[m])*s.wo[m][:, None]
        if s.enc: [P.__setitem__(m, P[b].mean(0)-np.array([0, 0, .016])+(P[m]-P[b].mean(0))*.03) for m, b in s.enc]
        if s.cabeca != 1.: P = P+(P-s.B2)*(s.cabeca-1)*s.w2[:, None]
        for w, B, a, b in ((s.w2, s.B2, .58*vi, ca-.45*pe), (s.w1, s.B1, .42*vi, pe)): # cabeça e depois pescoço, com a torção repartida
            for lo in np.unique(np.round(w[w > 0]*24)): m = np.round(w*24) == lo; k = lo/24; P[m] = (P[m]-B)@(RZ(a*k)@RX(b*k)).T+B
        for c_, dz in q.get('chao', {}).items(): i = QT.index(c_); m = z['qual'] == i; P[m, 2] += s.pe[m]*dz/s.esc
        return P
    def pes(s, q): P = s.corpo({k: v for k, v in q.items() if k != 'chao'}); z = s.z; return {k: tuple(P[(z['qual'] == i)&(z['perna'] < .03), :2].mean(0)*s.esc) for i, k in enumerate(QT)}   # onde cada pata está (de lado, atrás)
    def vive(s, antes, agora):
        X = []
        for q in (antes, agora): P = s.corpo(q); R = RZ(q['giro']); X.append((P@R.T*s.esc+np.array(q['pos'], float), P, R))
        v = (X[1][0]-X[0][0]).astype(np.float32).ravel(); n = normais_de(X[1][1], s.z['tri'])@X[1][2].T; n = -n if s.z.setdefault('sinal', np.sign((n[:, 2]*(X[1][1][:, 2]-.75))[np.abs(X[1][1][:, 1]) < .25].sum())) < 0 else n; s.Pm = X[1][0]; s._poe(s.o, X[1][0], v); s._poe(s.h, X[1][0]+n*s.esp*(.6+.4*s.esc), v)
    def objetos(s): return [s.o, s.h]
class Capivara3D(_Bicho):
    nome = 'capivara3d'; U = .00245; DUR = .66
    def __init__(s, sem=0, esc=1.):
        if 'k' not in _D:
            z = dict(np.load(AB+'/capivara.npz')); z['no'] = [str(x) for x in z['no']]; z['ix'] = {x: i for i, x in enumerate(z['no'])}; z['inv'] = np.linalg.inv(z['Mr']); pp = z['pp']; z['loc'] = np.array([np.linalg.inv(pp[p])@pp[i] if p >= 0 else pp[i] for i, p in enumerate(z['pai'])]); _D['k'] = z
        z = s.z = _D['k']; s.esc = esc; s.sem = sem; n = len(z['P']); g = np.random.default_rng(sem); cor = np.repeat((np.array([1.95, 1.72, 1.42])*g.uniform(.90, 1.08)*(1.12 if esc < .7 else 1.))[None], n, 0)
        s.o = _pele('capivara3d', n, [tuple(int(x) for x in f) for f in z['F']], [mat_foto('capivara_corpo', 'capivara_Image_0.png', False, .12), mat_foto('capivara_pelo', 'capivara_Image_3.png', True, .12)], z['U'], cor, np.minimum(z['MA'], 1)); o = z['ov'].astype(float); c = np.zeros((len(o), 3))
        for sd in (-1, 1): m = (o[:, 0]+3)*sd > 0; c[m] = cor_olho(o[m], sd, .1)
        s.e = _pele('capivara3d_olho', len(o), [tuple(int(x) for x in f) for f in z['of']], [mat_olho()], None, c); J = lambda x: z['ix'][next(k for k in z['no'] if k.startswith(x))]; pp = z['pp']; pos = lambda i: pp[i][:3, 3]
        s.pern = dict(te=[J('PantherLLeg1_02'), J('PantherLLeg2_00'), J('PantherLLegPalm_03')], td=[J('PantherRLeg1_010'), J('PantherRLeg2_011'), J('PantherRLegPalm_012')], fe=[J('PantherLLeg1_023'), J('PantherLLeg2_024'), J('PantherLLegPalm_025')], fd=[J('PantherRLeg1_035'), J('PantherRLeg2_036'), J('PantherRLegPalm_037')]); s.J = {k: J(v) for k, v in dict(bacia='PantherPelvis', esp1='PantherSpine1', esp2='PantherSpine2', torax='PantherRibcage', pesc1='PantherNeck1', pesc2='PantherNeck2', cab='PantherHead_', orE='PantherHeadBone002', orD='PantherHeadBone001', rabo='PantherTail1').items()}
        pt = lambda v: np.mean([pos(j) for i, p in enumerate(z['pai']) if p == v[2] for j, p2 in enumerate(z['pai']) if p2 == i], 0); s.dedo = {k: np.array([pt(v)[0], pt(v)[1]+3, 3.]) for k, v in s.pern.items()}; s.meio = np.array([0., 135., 0.]); s.passada = .42*esc; s.fase = dict(te=0., fe=.25, td=.5, fd=.75)
    def pes(s, q):
        N = s.ossos({k: v for k, v in q.items() if k != 'chao'}); f = lambda k: ((N[s.pern[k][2]]@np.linalg.inv(s.z['pp'][s.pern[k][2]])@np.append(s.dedo[k], 1))[:3]-s.meio)*s.U*s.esc; return {k: tuple(f(k)[:2]) for k in QT}
    def ossos(s, q):
        z, J, pp = s.z, s.J, s.z['pp']; fi = q['fi']; M = np.eye(4); N = np.zeros_like(pp); c = lambda a, k=1: np.cos(2*np.pi*k*(fi-a)); vi, pe = q.get('vira', 0.), q.get('pesc', 0.)
        gira = {J['bacia']: RY(.035*c(.10))@RZ(.05*c(.05)), J['esp1']: RZ(-.05*c(.05)), J['torax']: RY(-.045*c(.35))@RZ(.03*c(.3)), J['pesc1']: RZ(vi*.35)@RX(pe+.035*c(.2, 2)), J['pesc2']: RZ(vi*.30), J['cab']: RZ(vi*.35)@RX(-.03*c(.35, 2)+pe*.40), J['orE']: RX(.25*max(0, np.sin(fi*5+s.sem))**6), J['orD']: RX(.25*max(0, np.sin(fi*4.3+s.sem*2+1))**6)}; sob = np.array([0, 0, 3.0*c(.12, 2)])
        dq = {}; A = s.passada/s.esc/s.U
        for k, (a, b, p) in s.pern.items(): # pata: apoio em linha reta, rola na ponta do dedo, voo em arco
            u = (fi-s.fase[k]) % 1.; du = s.DUR
            if u < du: x = u/du; y = (x-.5)*du*A; h = 0.; ro = .50*MN.passo(x, .66, 1.)
            else: x = (u-du)/(1-du); y = (.5-x*x*(3-2*x))*du*A+np.sin(np.pi*2*x)*du*A*.03; h = 21*np.sin(np.pi*x)**1.2; ro = .50*(1-x)**1.5-.10*np.sin(np.pi*x)*x
            T = s.dedo[k]*np.array([1, 1, 1.]); R = RX(-ro); base = pp[p][:3, 3]; dz = q.get('chao', {}).get(k, 0.)/s.esc/s.U; dq[k] = (T+R@(base-T)+np.array([0, y, h+dz]), R@pp[p][:3, :3])
        cad = {}; [cad.update({a: (k, 0), b: (k, 1), p: (k, 2)}) for k, (a, b, p) in s.pern.items()]; tm = {}
        for i, pa in enumerate(z['pai']):
            m = (N[pa] if pa >= 0 else np.eye(4))@z['loc'][i]
            if i == J['bacia']: m = m.copy(); m[:3, 3] += sob
            if i in gira: m = m.copy(); m[:3, :3] = gira[i]@m[:3, :3]
            if i in cad:
                k, f = cad[i]; a, b, p = s.pern[k]
                if f == 0:
                    o0, o1, o2 = (pp[t][:3, 3] for t in (a, b, p)); l1, l2 = np.linalg.norm(o1-o0), np.linalg.norm(o2-o1); A0 = m[:3, 3]; al = dq[k][0]; v = al-A0; d = np.linalg.norm(v); d2 = min(d, (l1+l2)*.997); e = v/d; co_ = (l1*l1+d2*d2-l2*l2)/(2*l1*d2); po = (o1-o0)-((o1-o0)@uni(o2-o0))*uni(o2-o0); po = uni(po-(po@e)*e); j = A0+e*l1*co_+po*l1*np.sqrt(max(0, 1-co_*co_)); fim = A0+e*d2; ba = lambda x, w: np.stack([uni(x), uni(w), np.cross(uni(x), uni(w))], 1); nn0 = uni(np.cross(o1-o0, o2-o1)); nn1 = uni(np.cross(j-A0, fim-j)); tm[k] = (j, fim, ba(o2-o1, nn0), ba(fim-j, nn1)); m = np.eye(4); m[:3, :3] = ba(j-A0, nn1)@ba(o1-o0, nn0).T@pp[a][:3, :3]; m[:3, 3] = A0
                elif f == 1: j, fim, b0, b1 = tm[k]; m = np.eye(4); m[:3, :3] = b1@b0.T@pp[b][:3, :3]; m[:3, 3] = j
                else: m = np.eye(4); m[:3, :3] = dq[k][1]; m[:3, 3] = tm[k][1]; s.falta = max(getattr(s, 'falta', 0), float(np.linalg.norm(tm[k][1]-dq[k][0])))
            N[i] = m
        return N
    def corpo(s, q):
        z = s.z; N = s.ossos(q); K = N@z['inv']; P = z['P']; B, W = z['B'].astype(int), z['W']; X = np.zeros((len(P), 3))
        for k in range(4): m = K[B[:, k]]; X += W[:, k:k+1]*(np.einsum('nij,nj->ni', m[:, :3, :3], P)+m[:, :3, 3])
        C = N[s.J['cab']]@np.linalg.inv(z['pp'][s.J['cab']]); O = z['ov']@C[:3, :3].T+C[:3, 3]; f = lambda x: (x-s.meio)*s.U; return f(X), f(O)
    def vive(s, antes, agora):
        X = []
        for q in (antes, agora): P, O = s.corpo(q); R = RZ(q['giro']); t = np.array(q['pos'], float)+np.array([0, 0, .006*s.esc]); X.append([x@R.T*s.esc+t for x in (P, O)])
        s.Pm = X[1][0]; [s._poe(o, b, (b-a).astype(np.float32).ravel()) for o, a, b in zip((s.o, s.e), *X)]
    def objetos(s): return [s.o, s.e]
if __name__ == '__main__':
    import time; t = time.time(); sai, quem, modo = sys.argv[1:4]; LG = int(sys.argv[4]) if len(sys.argv) > 4 else 1200; F_ = (lambda i: Cervo3D(('macho', 'femea', 'filhote')[i % 3], i)) if quem == 'cervo' else (lambda i: Capivara3D(i, (1., .95, .5)[i % 3])); al = 1.2 if quem == 'cervo' else .62; sol = lambda: setattr(bpy.data.objects['sol'], 'rotation_euler', V((.35, -.75, .62)).to_track_quat('Z', 'Y').to_euler())
    if modo == 'vistas':
        sc, o = _palco(LG, int(LG*.42), 62)
        for i, (x, a) in enumerate(((-1.7, math.pi/2), (0, .8), (1.5, .15))): b = F_(i); q = dict(pos=(x*al/1., 0, 0), giro=a, fi=.12+.3*i, vira=(0, .3, -.3)[i]); b.vive(q, q); b.mostra(True)
        _mira(o, (0, -8.2*al/1.2, 1.1*al), (0, 0, al*.62))
    elif modo == 'perto': sc, o = _palco(LG, LG, 70); b = F_(0); q = dict(pos=(0, 0, 0), giro=.7, fi=.3, vira=.25); b.vive(q, q); b.mostra(True); c = V((.45, -.55, 1.12)) if quem == 'cervo' else V((.24, -.35, .55)); _mira(o, c+V((.5, -2.6, .15))*(1. if quem == 'cervo' else .8), c)
    else:
        sc, o = _palco(LG, int(LG*.5), 60)
        for i in range(8): b = F_(0); q = dict(pos=((i % 4-1.5)*2.05*al/1.2, 0, -(i//4)*1.75*al/1.2), giro=math.pi/2, fi=i/8); b.vive(q, q); b.mostra(True)
        bpy.data.objects['chao'].hide_render = True; _mira(o, (0, -15.5*al/1.2, -.2*al), (0, 0, -.2*al)); quem != 'cervo' and print('perna que não alcança (cm)', round(b.falta*b.U*100, 2))
    sol(); print('monta', round(time.time()-t, 1)); sc.render.filepath = os.path.abspath(sai); bpy.ops.render.render(write_still=True); print('total', round(time.time()-t, 1))
