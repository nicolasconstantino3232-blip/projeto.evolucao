"""CAVALO DE ARTISTA, em tamanho real: malha, textura pintada e galope de Amitesh Nandan ("Horse Run Cycle On Place", CC BY 4.0). Daqui: casco cravado, pelagens, crina e rabo fio a fio com vento, contorno de tinta.
b = Cavalo3D('baio', sem, esc); b.vive(dict(pos, giro, fi), dict(pos, giro, fi)); fi em voltas. Tropa(L, caminho, v, zc, zw) = Manada com estes cavalos
prova: python cavalo_real.py <saida.png> <vistas|galope|perto> [largura]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import manada as MN; from manada import *; from manada import _palco, _mira, _mexe; import floresta as fl; AQ_ = os.path.dirname(os.path.abspath(__file__)); _Z = {}
def dados():
    if not _Z:
        z = np.load(os.path.join(AQ_, '..', 'assets', 'bichos', 'cavalo.npz')); _Z.update({k: z[k] for k in z.files}); V_ = _Z['V']; S = CubicSpline(np.arange(13)/12, np.concatenate([V_, V_[:1]]), bc_type='periodic'); v = S(np.arange(48)/48).astype(np.float32)
        _Z['perna'] = np.minimum(_Z['perna'], 9.); t = _Z['t'].astype(int); i0 = np.r_[0, np.cumsum(t)[:-1]]; f = _Z['f']; T3 = [np.stack([f[i0], f[i0+1], f[i0+2]], 1), np.stack([f[i0[t == 4]], f[i0[t == 4]+2], f[i0[t == 4]+3]], 1)]; _Z['tri'] = np.concatenate(T3); _Z['F'] = [tuple(int(x) for x in f[a:a+k]) for a, k in zip(i0, t)]
        a, b, o = _Z['pes'][:, 0], _Z['pes'][:, 1], 0
        for q, (t0, t1, *_r) in enumerate(_Z['pes']): # entre as poses do animador o casco também não afunda nem flutua no apoio
            m = (_Z['qual'] == q)&(_Z['perna'] < .92)&~_Z['olho']; so = m&(_Z['perna'] < .02); w = np.where(m, MN.passo(.92-_Z['perna'], 0, .72), 0)
            for j in range(48): fi = j/48; ap = any(t0+.03 <= fi+k <= t1-.03 for k in (0, 1)); h = v[j, so, 2].min(); v[j, :, 2] += w*(-h if ap or h < 0 else 0)
        _Z['V48'] = v; N = []
        for p in v: a, b, c = (p[_Z['tri'][:, k]] for k in range(3)); fn = np.cross(b-a, c-a); n = np.zeros_like(p); [np.add.at(n, _Z['tri'][:, k], fn) for k in range(3)]; N.append(uni(n))
        _Z['N48'] = np.array(N, np.float32)
    return _Z
def mat_pelo():
    """a pintura do artista (sombra, músculo, pincelada) em cima da cor da pelagem; olho, boca e dente ficam como ele pintou"""
    if bpy.data.materials.get('pelo_cavalo'): return bpy.data.materials['pelo_cavalo']
    s = No('pelo_cavalo'); im = s.t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(AQ_, '..', 'assets', 'bichos', 'cavalo.png')); s.t.links.new(s.n('ShaderNodeUVMap', uv_map='uv').outputs[0], im.inputs[0]); at = s.n('ShaderNodeAttribute', attribute_name='cor'); c = at.outputs[0]; cru = at.outputs[3]; me = s.n('ShaderNodeAttribute', attribute_name='me').outputs[2]
    lu = s.n('ShaderNodeRGBToBW', {0: im.outputs[0]}).outputs[0]; r = s.n('ShaderNodeMath', {0: lu, 1: me}, operation='DIVIDE').outputs[0]; r = s.n('ShaderNodeMath', {0: r, 1: 1.4}, operation='POWER').outputs[0]; r = s.n('ShaderNodeMapRange', {0: r, 1: .35, 2: 1.45, 3: .35, 4: 1.45}).outputs[0]; k = s.t.nodes.new('ShaderNodeCombineColor'); [s.t.links.new(r, k.inputs[i]) for i in range(3)]; c = s.mistura(1., c, k.outputs[0], 'MULTIPLY')
    p = s.n('ShaderNodeAttribute', attribute_name='rep').outputs[1]; pi_ = s.n('ShaderNodeTexNoise', {'Vector': s.n('ShaderNodeVectorMath', {0: p, 1: (90., 11., 60.)}, operation='MULTIPLY').outputs[0], 'Scale': 1., 'Detail': 3., 'Roughness': .6}).outputs[0]; c = s.mistura(1., c, s.rampa(pi_, [(.34, (.84, .82, .87, 1)), (.48, (.98, .98, .98, 1)), (.60, (1, 1, 1, 1)), (.72, (1.12, 1.09, 1.03, 1))]), 'MULTIPLY'); c = s.mistura(cru, im.outputs[0], c)
    d = s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]; g = s.n('ShaderNodeBsdfGlossy', {0: (1, .94, .85, 1), 'Roughness': .48}).outputs[0]; f = s.n('ShaderNodeMapRange', {0: s.n('ShaderNodeLayerWeight', {0: .35}).outputs[1], 1: .05, 2: .9, 3: .016, 4: .085}).outputs[0]; sh = s.n('ShaderNodeMixShader', {0: f, 1: d, 2: g}).outputs[0]
    sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeEmission', {0: s.mistura(1., c, (.80, .84, 1., 1), 'MULTIPLY'), 1: .15}).outputs[0]}).outputs[0]; _mexe(s); return s.fim(fl.com_nevoa(s, sh))
def mat_olho():
    if bpy.data.materials.get('olho_cavalo'): return bpy.data.materials['olho_cavalo']
    s = No('olho_cavalo'); c = s.n('ShaderNodeAttribute', attribute_name='cor').outputs[0]; d = s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]; g = s.n('ShaderNodeBsdfGlossy', {0: (1, 1, 1, 1), 'Roughness': .06}).outputs[0]; sh = s.n('ShaderNodeMixShader', {0: .10, 1: d, 2: g}).outputs[0]; sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeEmission', {0: c, 1: .35}).outputs[0]}).outputs[0]; _mexe(s); return s.fim(fl.com_nevoa(s, sh))
def mat_fio():
    if bpy.data.materials.get('fio_crina'): return bpy.data.materials['fio_crina']
    s = No('fio_crina'); c = s.n('ShaderNodeAttribute', attribute_name='cor').outputs[0]; d = s.n('ShaderNodeBsdfDiffuse', {0: c}).outputs[0]; g = s.n('ShaderNodeBsdfGlossy', {0: (1, .94, .85, 1), 'Roughness': .38}).outputs[0]; sh = s.n('ShaderNodeMixShader', {0: .10, 1: d, 2: g}).outputs[0]; sh = s.n('ShaderNodeAddShader', {0: sh, 1: s.n('ShaderNodeEmission', {0: c, 1: .16}).outputs[0]}).outputs[0]; _mexe(s); return s.fim(fl.com_nevoa(s, sh))
def liso(o): m = o.modifiers.new('liso', 'SUBSURF'); m.levels = m.render_levels = 1; return o
#            corpo      sombra     crina      crina 2    pontas(perna/focinho) quanto  meia-branca lista
PELAGEM = dict(baio=('#b8702f', '#6e3a1c', '#1c1512', '#3a2a22', '#241a18', 1., 0, .8), alazao=('#c4622e', '#7c3018', '#9c4c22', '#d08a48', '#7a3a20', .55, 2, 1.), tordilho=('#c4c6cc', '#8a8e9a', '#e8e8ea', '#a4a6b0', '#5c5e68', .85, 0, 0.), pampa=('#9c542a', '#5c2c18', '#2a1c18', '#e8dcc8', '#34221c', .7, 4, 1.2), preto=('#3a3236', '#181416', '#120e10', '#3a3236', '#141012', .8, 1, .5), palomino=('#e2b262', '#ac7838', '#f0e2c0', '#c8a878', '#b08040', .55, 1, .9))
class Fios:
    """crina e rabo: milhares de fios em mechas, entre os fios-guia da simulação"""
    def __init__(s, nome, cor1, cor2, sem, n=(2600, 1500), grosso=.0021):
        z = dados(); g = np.random.default_rng(100+sem); NG, nc = int(z['ng']), int(z['ncrina']); s.K = z['fios'].shape[2]; nm, nt = n; M = 150; cm = np.sort(g.uniform(0, 1, M)); q = g.integers(0, M, nm); u = np.clip(cm[q]+g.normal(0, .010, nm), 0, .9999)*(NG-1); lc = g.uniform(-1, 1, M); l = np.clip(lc[q]+g.normal(0, .10, nm), -1, .9999)+1
        i0 = u.astype(int); fu = u-i0; j0 = l.astype(int); fl_ = l-j0; ix = np.stack([i0*3+j0, np.minimum(i0+1, NG-1)*3+j0, i0*3+np.minimum(j0+1, 2), np.minimum(i0+1, NG-1)*3+np.minimum(j0+1, 2)], 1); w = np.stack([(1-fu)*(1-fl_), fu*(1-fl_), (1-fu)*fl_, fu*fl_], 1)
        NT = z['fios'].shape[1]-nc; a = g.integers(0, NT, nt); b = g.integers(0, NT, nt); f = g.beta(1.2, 3.5, nt)*.55; ix = np.concatenate([ix, np.stack([nc+a, nc+b, nc+a, nc+b], 1)]); w = np.concatenate([w, np.stack([1-f, f, f*0, f*0], 1)]); s.ix, s.w = ix, w.astype(np.float32); N = nm+nt; t = np.linspace(0, 1, s.K); eh = np.arange(N) >= nm
        me = np.concatenate([q, 100000+a*7+(f*9).astype(int)*991]); gm = lambda k: np.random.default_rng(int(k)+sem*7919); tab = {k: gm(k) for k in np.unique(me)}; mo = {k: (r.normal(0, 1, 3), r.normal(0, 1, 3), r.uniform(.72, 1.06), r.random()) for k, r in tab.items()}
        A = np.array([mo[k][0] for k in me]); B_ = np.array([mo[k][1] for k in me]); s.enc = (np.array([mo[k][2] for k in me])*g.uniform(.86, 1.02, N)).astype(np.float32); tom = np.array([mo[k][3] for k in me]); e1, e2 = g.normal(0, 1, (N, 3)), g.normal(0, 1, (N, 3)); fase = g.uniform(0, 6.28, N); tt = t[None, :, None]
        s.of = (e1[:, None]*(.0050*(1-tt)+.0035*tt+.004*np.sin(np.pi*tt))+A[:, None]*(.020*tt**1.2)+B_[:, None]*(.010*np.sin(np.pi*2*tt+fase[:, None, None]*.15)*tt)+e2[:, None]*(.0045*np.sin(5.5*tt+fase[:, None, None])*tt)).astype(np.float32); s.of[eh] *= np.array([1.5, 1.5, 1.5]); s.eh = eh
        r = grosso*g.uniform(.75, 1.35, N)[:, None]*np.interp(t, [0, .15, .6, 1], [1.05, 1.15, .85, .12])[None]; h = bpy.data.hair_curves.new(nome); h.add_curves([s.K]*N); s.d = h; s.o = bpy.data.objects.new(nome, h); bpy.context.scene.collection.objects.link(s.o); h.materials.append(mat_fio()); h.attributes.new('radius', 'FLOAT', 'POINT') if 'radius' not in h.attributes else 0; h.attributes['radius'].data.foreach_set('value', r.astype(np.float32).ravel())
        c1, c2 = hxl(cor1), hxl(cor2); m = np.clip(tom*1.15-.1+g.normal(0, .12, N), 0, 1)[:, None, None]; c = (c1[None, None]*(1-m)+c2[None, None]*m)*(.62+.52*tt)*g.uniform(.82, 1.18, N)[:, None, None]; a_ = h.attributes.new('cor', 'FLOAT_COLOR', 'POINT'); a_.data.foreach_set('color', np.concatenate([c, np.ones((N, s.K, 1))], 2).astype(np.float32).ravel()); h.attributes.new('vel', 'FLOAT_VECTOR', 'POINT'); s.Q = None; s.tt = t.astype(np.float32)
    def lugar(s, fi):
        z = dados(); G = z['fios']; x = (fi % 1.)*48; j = int(x) % 48; f = x-int(x); g = G[j]*(1-f)+G[(j+1) % 48]*f; P = (g[s.ix]*s.w[..., None, None]).sum(1); P = P[:, :1]+(P-P[:, :1])*1.
        e = s.enc[:, None]*s.tt*(s.K-1); a = np.minimum(e.astype(int), s.K-2); fr = np.clip(e-a, 0, 1)[..., None]; r = np.arange(len(P))[:, None]; return P[r, a]*(1-fr)+P[r, a+1]*fr+s.of
class Cavalo3D:
    nome = 'cavalo3d'
    def __init__(s, pelo='baio', sem=0, esc=1., fios=(2600, 1500), grosso=.0021):
        z = dados(); s.esc = esc; s.sem = sem; s.passada = float(z['PASSO'])*esc; co, so, c1, c2, po, qp, meia, lista = PELAGEM[pelo]; g = np.random.default_rng(sem+5); rep = z['rep']; X, Z, lx = rep[:, 1], rep[:, 2], rep[:, 0]; N = z['N2']; pe = z['perna']; n = len(X); co, so, po = hxl(co), hxl(so), hxl(po); ne = z['olho']|(z['boca']&(rep[:, 1] > 13.2))
        ru = sum(np.sin(rep@v*k+f)*a for v, k, f, a in ((np.array([3., .5, .2]), 1.7, sem, .5), (np.array([.4, 1.1, -.7]), 1.3, sem*2.1, .5), (np.array([6., .3, 1.4]), 1.1, sem*3.3, .3)))
        ba = MN.passo(-N[:, 2], .25, .9)*(pe > .55); c = co*(1-.45*ba[:, None])+so*.45*ba[:, None]; do = MN.passo(N[:, 2], .3, .9)*(pe > .8); c = c*(1+.10*do[:, None]); perna = 1-MN.passo(pe, .34, .72); cab = MN.passo(X, 14.6, 16.8)*(Z > 13); pt = np.clip(np.maximum(perna, cab*.9), 0, 1)*qp; c = c*(1-pt[:, None])+po*pt[:, None]
        if pelo == 'tordilho': pin = np.sin(X*3.1+ru*2)*np.sin(Z*3.3+ru)*np.sin(lx*22+X); c = c*(1+.10*np.clip(pin, -1, 1)*(pe > .6))[:, None]
        br = hxl('#efe8dc')
        if pelo == 'pampa': m = MN.passo(ru+.35*np.sin(X*.55+1.)+.1, .16, .24)*(X < 13); m = np.maximum(m, (pe < .42)*1.); c = c*(1-m[:, None])+br*m[:, None]
        for q in range(min(4, meia)): m = MN.passo(-(pe-(.24+.10*g.random())), -.015, .015)*(z['qual'] == (q*3+sem) % 4); c = c*(1-m[:, None])+br*m[:, None]
        if lista: tz = (X-13.1)/4.2; l = (.022+.016*np.sin(tz*5+sem))*lista*np.clip(1.25-np.abs(tz-.45)*1.1, .2, 1); m = MN.passo(l-np.abs(lx), -.006, .004)*(X > 13.2)*(X < 17.0)*(N@np.array([0, -.35, .94]) > .25); c = c*(1-m[:, None])+br*m[:, None]
        ca = MN.passo(.062-pe, -.012, .012)*0+(pe < .055); c = np.where(ca[:, None], hxl('#3a322e')*(1.+.25*np.sin(pe*160))[:, None], c)
        for sd in (-1, 1): # olho de cavalo: quase todo escuro, íris castanha, brilho do céu em cima
            m = z['olho']&(np.sign(lx) == sd); p = np.stack([lx*sd, -X*.0988, Z*.0988], 1)[m]; p = uni(p-(p.max(0)+p.min(0))/2); e = uni(np.array([.93, -.30, .10])); k = p@e; h = p@uni(np.array([.72, -.42, .62])); c[m] = hxl('#0c0605')+(hxl('#4a2814')-hxl('#0c0605'))*(MN.passo(k, .55, .70)*(1-MN.passo(k, .86, .93)))[:, None]; c[np.where(m)[0][h > .955]] = (1.25, 1.25, 1.2)
        c4 = np.concatenate([np.clip(c, 0, 1.3), np.where(ne, 0., 1.)[:, None]], 1); s.o = malha('cavalo3d', np.zeros((n, 3)), z['F'], mat_pelo(), cor=c4); m = s.o.data; u = m.uv_layers.new(name='uv'); u.data.foreach_set('uv', z['uv'].astype(np.float32).ravel()); a = m.attributes.new('me', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.maximum(z['me'], .06).astype(np.float32)); a = m.attributes.new('rep', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', (np.stack([lx, X*.0988, Z*.0988], 1)).astype(np.float32).ravel()); m.attributes.new('vel', 'FLOAT_VECTOR', 'POINT'); m.materials.append(mat_olho()); m.polygons.foreach_set('material_index', np.array([int(z['olho'][f[0]]) for f in z['F']], np.int32)); liso(s.o)
        s.h = malha('cavalo3d_tinta', np.zeros((n, 3)), z['F'], mat_tinta()); s.h.data.attributes.new('vel', 'FLOAT_VECTOR', 'POINT'); s.h.visible_shadow = False; s.h.visible_glossy = False; liso(s.h); s.esp = np.where(ne, -.004, .0052)[:, None]*np.where(X > 12.6, .55, 1.)[:, None]; s.fi_ = Fios('crina', c1, c2, sem, fios, grosso); s.P = [('pele', s, None)]; s.visto = None
    def corpo(s, fi): z = dados(); x = (fi % 1.)*48; j = int(x) % 48; f = x-int(x); k = (j+1) % 48; return z['V48'][j]*(1-f)+z['V48'][k]*f, z['N48'][j]*(1-f)+z['N48'][k]*f
    def vive(s, antes, agora):
        def poe(q): p, n = s.corpo(q['fi']); R = RZ(q['giro'])*s.esc; t = np.array(q['pos'], float); k = s.fi_.lugar(q['fi']+q.get('atraso', 0.)); return p@R.T+t, n@RZ(q['giro']).T, k@R.T+t
        a, b = poe(antes), poe(agora); v = (b[0]-a[0]).astype(np.float32).ravel(); s.Pm = b[0]
        for o, X in ((s.o, b[0]), (s.h, b[0]+b[1]*s.esp*s.esc)): m = o.data; m.vertices.foreach_set('co', X.astype(np.float32).ravel()); m.attributes['vel'].data.foreach_set('vector', v); m.update()
        h = s.fi_.d; h.attributes['position'].data.foreach_set('vector', b[2].astype(np.float32).ravel()); h.attributes['vel'].data.foreach_set('vector', (b[2]-a[2]).astype(np.float32).ravel()); h.update_tag(); s.fi_.o.update_tag()
    def objetos(s): return [s.o, s.h, s.fi_.o]
    def mostra(s, sim):
        if s.visto != sim: s.visto = sim; [setattr(o, 'hide_render', not sim) for o in s.objetos()]
class Tropa(Manada):
    """manada de Cavalo3D: a passada de cada um sai do tamanho dele"""
    def fase(s, i, d): b, la, at, fa = s.L[i][:4]; return (d-at)/b.passada+fa
    def quadro(s, d, dd, k=1.):
        for i, x in enumerate(s.L):
            def P(d): p, fr = s.onde(i, d); return dict(pos=(p[0], p[1], s.zc), giro=np.arctan2(fr[0], -fr[1]), fi=s.fase(i, d), atraso=.02*np.sin(i*2.1))
            x[0].vive(P(d-dd), P(d)); x[0].mostra(True)
    def pisadas(s, d, ate=1.9):
        E = []; z = dados()
        for i, x in enumerate(s.L):
            b = x[0]; A = b.passada
            for k, (t0, t1, lx, y0, y1) in enumerate(z['pes']):
                for sai in (0, 1):
                    f0 = s.fase(i, d)-(t1 if sai else t0)
                    for n in range(int(np.floor(f0)), int(np.floor(f0-ate*s.v/A))-1, -1):
                        dh = d-(f0-n)*A; h = (f0-n)*A/s.v
                        if not 0 <= h <= ate: continue
                        p, fr = s.onde(i, dh); no = np.array([-fr[1], fr[0]]); u = -(y1 if sai else y0)*b.esc; E.append((h, tuple(p+fr*u+no*lx*b.esc), tuple(fr if not sai else -fr*.2), (.95 if not sai else .55)*b.esc, i*7919+n*97+(31, 53, 3, 17)[k]+sai*13+500000))
        return E
if __name__ == '__main__':
    import time; t = time.time(); sai, modo = sys.argv[1:3]; LG = int(sys.argv[3]) if len(sys.argv) > 3 else 1400
    if modo == 'vistas':
        sc, o = _palco(LG, int(LG*.44), 62); L = [Cavalo3D(p, i) for i, p in enumerate(sys.argv[4].split(',') if len(sys.argv) > 4 else ('baio', 'palomino', 'pampa'))]
        for b, x, a, f in zip(L, (-2.7, .2, 2.6), (math.pi/2, .75, 0.12), (.12, .60, .85)): q = dict(pos=(x, 0, 0), giro=a, fi=f); b.vive(q, q); b.mostra(True)
        _mira(o, (0, -13.5, 1.7), (0, 0, 1.0)); bpy.data.objects['sol'].rotation_euler = V((.35, -.75, .62)).to_track_quat('Z', 'Y').to_euler()
    elif modo == 'perto':
        sc, o = _palco(LG, LG, 70); b = Cavalo3D(sys.argv[4] if len(sys.argv) > 4 else 'baio', 1); q = dict(pos=(0, 0, 0), giro=.9, fi=.62); b.vive(q, q); b.mostra(True); c = V((1.0, -.9, 1.55)); _mira(o, c+V((.6, -4.6, .25)), c)
    else:
        sc, o = _palco(LG, int(LG*.52), 60); L = []
        for i in range(12): b = Cavalo3D('alazao', 1, 1., (500, 300), .004); q = dict(pos=((i % 4-1.5)*3.9, 0, -(i//4)*2.7), giro=math.pi/2, fi=i/12); b.vive(q, q); b.mostra(True)
        bpy.data.objects['chao'].hide_render = True; _mira(o, (0, -30, -1.7), (0, 0, -1.7))
    print('monta', round(time.time()-t, 1)); sc.render.filepath = os.path.abspath(sai); bpy.ops.render.render(write_still=True); print('total', round(time.time()-t, 1))
