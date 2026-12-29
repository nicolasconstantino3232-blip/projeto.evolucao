"""OBJETOS no visual do desenho: cor chapada em dois tons e contorno escuro."""
from boneco import *; from modelo import chapado
TR = lambda: bpy.data.materials.get('traco_peca') or tinta('traco_peca', '#2a1420')
def tinta2(nome, cor, sombra='#a88a9c', **k): return bpy.data.materials.get(nome) or chapado(nome, cor, sombra=sombra, **k)
def tubo_(nome, P, raios, mat, lados=12, seg=8, esp=.006, pai=None, achata=1.):
    c = spline(P, seg) if len(P) > 2 else [V(P[0]).lerp(V(P[1]), i/seg) for i in range(seg+1)]; vs, fs = [], []
    for i, p in enumerate(c):
        t = (c[min(i+1, seg)]-c[max(i-1, 0)]).normalized(); b = t.cross(V((0, 1, 0))); b = b.normalized() if b.length > .01 else V((1, 0, 0)); a = b.cross(t); u = i/seg*(len(raios)-1); k = min(int(u), len(raios)-2); r = mix(raios[k], raios[k+1], u-k); vs += [p+b*math.cos(q)*r+a*math.sin(q)*r*achata for q in np.linspace(0, 2*math.pi, lados, endpoint=False)]
    for i in range(seg): fs += [(i*lados+j, i*lados+(j+1) % lados, (i+1)*lados+(j+1) % lados, (i+1)*lados+j) for j in range(lados)]
    fs += [tuple(range(lados))[::-1], tuple(seg*lados+j for j in range(lados))]; o = malha(nome, vs, fs, mat, pai=pai); esp and tracar(o, TR(), esp); return o
class Vassoura:
    """base das cerdas em z = 0, ponta do cabo em COMP. poe(base, ponta, verga) · verga = quanto as cerdas arrastam para trás (x, y no mundo)"""
    COMP = 1.20
    def __init__(s):
        s.raiz = bpy.data.objects.new('vassoura', None); bpy.context.scene.collection.objects.link(s.raiz); cabo, aro, pa, pe = tinta2('v_cabo', '#d9a05a'), tinta2('v_aro', '#e2483a'), tinta2('v_palha', '#f0c652'), tinta2('v_palha2', '#d59a34')
        tubo_('v_cabo', [(0, 0, .30), (0, 0, s.COMP)], [.0165, .0165], cabo, 12, 4, .006, s.raiz); tubo_('v_ponta', [(0, 0, s.COMP-.07), (0, 0, s.COMP+.002)], [.0195, .0195], aro, 12, 2, .005, s.raiz); tubo_('v_aro', [(0, 0, .285), (0, 0, .33), (0, 0, .385)], [.050, .046, .024], aro, 16, 6, .006, s.raiz, .72)
        g = np.random.default_rng(3); s.C = []; vs, fs, co = [], [], []; n = 15 # cerdas em mechas chatas: três camadas
        for cam, (y, m, sob) in enumerate(((.030, pe, 0), (.0, pa, 0), (-.030, pa, 1))):
            for i in range(n):
                x = (i+.5)/n*2-1; w = .0125; x0, x1 = x*.036, x*(.150-.012*cam)+g.normal(0, .004); z1 = .004+abs(g.normal(0, .012))+.014*(1-abs(x))*0; P = [(x0, y*.45, .305), (x*.082, y*.8, .19), (x1*.93, y, .07), (x1, y*1.05, z1)]; W = [.007, w*.95, w*1.05, w*.30]; b = len(vs)
                for (a, c, z), l in zip(P, W): vs += [(a-l, c+.004, z), (a+l, c+.004, z), (a+l, c-.006, z), (a-l, c-.006, z)]
                for k in range(3): fs += [(b+k*4+j, b+k*4+4+j, b+k*4+4+(j+1) % 4, b+k*4+(j+1) % 4) for j in range(4)]
                fs += [(b, b+1, b+2, b+3), (b+15, b+14, b+13, b+12)]
        s.v0 = np.array(vs, float); s.pal = malha('v_palha', vs, fs, pa, liso=False, pai=s.raiz); s.pal.data.materials.append(pe); mi = np.zeros(len(fs), int); mi[::1] = [1 if (f//14) % 3 == 1 else 0 for f in range(len(fs))]; s.pal.data.polygons.foreach_set('material_index', mi); tracar(s.pal, TR(), .0045)
        for z in (.225, .180): tubo_('v_fio%d' % (z*1000), [(math.cos(a)*(.060 if z > .2 else .080), math.sin(a)*(.026 if z > .2 else .032), z) for a in np.linspace(0, 6.283, 25)], [.0052, .0052], aro, 6, 24, .003, s.raiz)
    def poe(s, base, ponta, verga=(0, 0), giro=0.):
        z = (V(ponta)-V(base)).normalized(); x = Rz_(giro)@V((1, 0, 0)); x = (x-z*x.dot(z)).normalized(); M = Matrix((x, z.cross(x), z)).transposed(); s.raiz.matrix_world = Matrix.Translation(V(base))@M.to_4x4(); q = M.transposed()@V((verga[0], verga[1], 0)); v = s.v0.copy(); k = np.clip(1-v[:, 2]/.30, 0, 1)**1.7; v[:, 0] += q.x*k; v[:, 1] += q.y*k; v[:, 2] += .32*(q.x**2+q.y**2)**.5*k; s.pal.data.vertices.foreach_set('co', v.astype(np.float32).ravel()); s.pal.data.update()
def Rz_(a): return Matrix.Rotation(a, 3, 'Z')
