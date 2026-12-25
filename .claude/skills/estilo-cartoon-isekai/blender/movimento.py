"""MOVIMENTO FLUIDO: cada parte chega em um tempo diferente. Quadril puxa, tronco segue, cabeça e mão chegam depois, pano atrasa por mola.
Uso: chaves [(quadro, pose, curva)] -> anima(chaves, f). Ciclos: corre(f), anda(f)."""
from base import *
from modelo import PADRAO
ATRASO = dict(quadril=0, pos=0, giro=0, peE=0, peD=0, bicoE=0, bicoD=0, inclina=1, torce=1, tomba=1, cotE=2, cotD=2, maoE=2, maoD=2, queixo=3, cabeca=3, olhar=-2, palmaE=3, palmaD=3, punhoE=3, punhoD=3, dedosE=1, dedosD=1, abreE=2, abreD=2)
def curva(nome, t):
    if nome == 'bate': return t**3                                   # acelera até o contato
    if nome == 'passa': c = 1.9; return 1+(c+1)*(t-1)**3+c*(t-1)**2  # passa do ponto e volta
    if nome == 'solta': return 1-(1-t)**3
    return t*t*(3-2*t)
def mist(a, b, t):
    if hasattr(a, '__len__') or hasattr(b, '__len__'): n = len(a) if hasattr(a, '__len__') else len(b); a, b = [x if hasattr(x, '__len__') else (x,)*n for x in (a, b)]; return tuple(mix(x, y, t) for x, y in zip(a, b))
    return mix(a, b, t)
# GESTOS: (indicador, médio, anelar, mínimo, polegar), 0 esticado, 1 fechado. abre = dedos afastados
MAO = dict(aberta=(0, 0, 0, 0, 0), solta=(.16, .24, .32, .38, .25), punho=(1, 1, 1, 1, 1), aponta=(0, 1, 1, 1, .9), joinha=(1, 1, 1, 1, -.25), um=(0, 1, 1, 1, 1), dois=(0, 0, 1, 1, 1), tres=(0, 0, 0, 1, 1), quatro=(0, 0, 0, 0, 1), cinco=(0, 0, 0, 0, 0), pinca=(.52, .12, .2, .3, .62), garra=(.45, .45, .45, .45, .3))
class Dedos:
    """cada dedo tem o próprio tempo: o mínimo puxa e o indicador fecha a onda; passam um pouco do ponto e nunca congelam"""
    def __init__(s): s.a = {c: None for c in 'ED'}
    def passo(s, p, f, corta=False):
        p = dict(p)
        for c in 'ED':
            t = p['dedos'+c]; t = t if hasattr(t, '__len__') else (t+.03, t, t+.03, t+.07, t); q = s.a[c]
            if q is None or corta: q = s.a[c] = [list(t), [0.]*5, [t]*6]
            q[2] = [t]+q[2][:5]
            for k in range(5): alvo = q[2][(3, 2, 1, 0, 2)[k]][k]; alvo += .045*math.sin(f*.115+k*.9+(c == 'D')*2)*(1-min(1, abs(alvo-.35)*1.3)); q[1][k] = (q[1][k]+(alvo-q[0][k])*.34)*.62; q[0][k] = max(-.3, min(1.06, q[0][k]+q[1][k]))
            p['dedos'+c] = tuple(q[0])
        return p
def anima(K, f):
    """interpola cada canal com o próprio atraso; o rosto troca no quadro da chave (desenho não derrete)"""
    out = {}; cheias = []; ac = {}
    for q, p, c in K: ac = {**ac, **p}; cheias.append((q, {**PADRAO, **ac}, c))
    for k, at in ATRASO.items():
        g = f-at; i = max([j for j, x in enumerate(cheias) if x[0] <= g], default=0)
        if i == len(cheias)-1: out[k] = cheias[i][1][k]; continue
        a, b = cheias[i], cheias[i+1]; t = lim((g-a[0])/(b[0]-a[0])); rap = b[2] == 'bate'
        out[k] = mist(a[1][k], b[1][k], curva(b[2], t))
        if k.startswith('pe') and (V(a[1][k])-V(b[1][k])).length > .05 and not rap: x = out[k]; out[k] = (x[0], x[1], x[2]+.07*math.sin(math.pi*curva(b[2], t))) # o pé levanta para trocar de lugar
        if k.startswith('mao') and not rap: # mão viaja em arco, nunca em linha reta
            d = V(b[1][k])-V(a[1][k]); x = V(out[k])+V((0, -.22, .10))*d.length*math.sin(math.pi*t)*.7; out[k] = tuple(x)
    i = max([j for j, x in enumerate(cheias) if x[0] <= f+1], default=0); out['rosto'] = cheias[i][1]['rosto']; return out
def respira(p, f, forca=1.):
    """ninguém fica parado: peito sobe, peso troca de perna, cabeça compensa"""
    s = math.sin(f*2*math.pi/52)*forca; w = math.sin(f*2*math.pi/97)*forca; q = dict(p); h = q['quadril']; q['quadril'] = (h[0]+.012*w, h[1], h[2]+.004*s-.004); q['tomba'] = q['tomba']-.018*w; q['cabeca'] = q['cabeca']+.022*w; q['inclina'] = q['inclina']+.008*s
    for m in ('maoE', 'maoD'): x = q[m]; q[m] = (x[0]+.006*w, x[1], x[2]+.006*s)
    return q
def pisca(p, f, em):
    r = dict(p['rosto'])
    if any(0 <= f-e < 4 for e in em) and r.get('modo') is None: r['olho'] = .1
    return {**p, 'rosto': r}
def fala(f, seq='afoaefasofa'):
    """boca troca a cada 3 quadros"""
    return {'a': 'fala', 'f': 'traco', 'o': 'o', 'e': 'riso', 's': 'dentes'}[seq[(f//3) % len(seq)]]
# CORRIDA medida em V5:1526-1536. Graus a partir da vertical para baixo, positivo = para a frente. Um valor por quadro, ciclo de 10.
COXA =  (64, 43, 33, 13, -10, -27, -25, 10, 62, 85)
CANELA = (13, 3, -17, -39, -45, -64, -84, -92, -68, -27)
BRACO = (15, 15, 3, -15, -50, -68, -68, -55, -25, 6)       # braço do lado oposto à perna da frente
ANTEB = (114, 113, 90, 72, 27, 8, 5, 27, 54, 90)
PE =    (-.20, .0, .0, .35, .85, 1.25, 1.55, 1.45, 1.0, .35)
ALTURA = (.795, .785, .750, .735, .775)                    # quadril: mais baixo no apoio, mais alto no voo (repete a cada passo)
INCL =  (.13, .14, .17, .20, .16)
def ciclo(T, u):
    n = len(T); u = u % n; i = int(u); t = u-i; a, b, c, d = [T[(i+k) % n] for k in (-1, 0, 1, 2)]; return .5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
def corre(f, rosto=None, vel=1., camera=.62):
    """f em quadros (aceita fração, para o borrão). O pé de apoio fica no chão e anda para trás na velocidade do mundo: VEL_CORRIDA por quadro."""
    f = f*vel; r = math.radians; p = dict(PADRAO); h = ciclo(ALTURA, f); p['quadril'] = (0, 0, h); p['inclina'] = ciclo(INCL, f); bE, bD = ciclo(BRACO, f), ciclo(BRACO, f+5); p['torce'] = .36*(bE-bD)/83; p['tomba'] = .03*(bE-bD)/83
    Q = Matrix.Rotation(p['torce'], 3, 'Z')@Matrix.Rotation(p['tomba'], 3, 'Y')@Matrix.Rotation(p['inclina'], 3, 'X'); osso = lambda g, c: V((0, -math.sin(r(g))*c, -math.cos(r(g))*c))
    for c, l, u in (('E', -1, f+5), ('D', 1, f)):
        a, b = ciclo(COXA, u), ciclo(CANELA, u); e = ciclo(PE, u); k = V((l*.055, 0, h-.055))+osso(a, .39); t = k+osso(b, .40); q = u % 10
        chao = {1: .078, 2: .078, 3: .092, 4: .150}; peso = lim(1-max(0, 1-q, q-4.0)/1.); z = mix(chao[max(1, min(4, int(q)))], chao[max(1, min(4, int(q)+1))], q % 1 if 1 <= q < 4 else 0); t.z = mix(max(t.z, .10), z, suave(peso))
        t.y = mix(t.y, .185*(q-2.55), suave(peso)); Rp = Matrix.Rotation(e, 3, 'X'); p['pe'+c] = tuple(t-Rp@V((0, .012, .075))); p['bico'+c] = e; p['virap'+c] = 0.
        a, b = (bE, ciclo(ANTEB, f)) if c == 'E' else (bD, ciclo(ANTEB, f+5)); om = V((0, 0, h))+Q@V((l*.142, -.006, .398)); co = om+osso(a, .276)+V((l*.03, 0, 0)); m = co+osso(b, .258)+V((-l*(.05+.05*lim(b/110)), 0, 0)); p['mao'+c] = tuple(m); p['cot'+c] = tuple(Q.transposed()@(co-om.lerp(m, .5))); p['dedos'+c] = (.92, .97, 1., 1., .85); p['palma'+c] = -l*1.2
    p['queixo'] = -p['inclina']*.75; p['olhar'] = camera; p['rosto'] = rosto or dict(boca='o', olho=1.1, sobr=-.5, sobry=.5); return p
VEL_CORRIDA = .185
class Punhos:
    """o punho é um eixo solto: a mão fica para trás do antebraço, passa do ponto e assenta"""
    def __init__(s): s.a = {c: [0., 0., 0., 0.] for c in 'ED'}; s.m = {}
    def passo(s, p, corta=False):
        p = dict(p)
        for c in 'ED':
            x = V(p['mao'+c])-V((0, 0, p['quadril'][2]-.885)); v = x-s.m[c] if c in s.m and not corta else V((0, 0, 0)); s.m[c] = x; q = s.a[c]
            for i, alvo in ((0, lim((v.y+v.z)*7, -.9, .9)), (1, lim(-v.x*7, -.7, .7))): q[i+2] = (q[i+2]+(alvo-q[i])*.28)*.70; q[i] += q[i+2]
            b = p['punho'+c]; p['punho'+c] = (b[0]+q[0], b[1]+q[1])
        return p
class Mola:
    """pano, lenço e cabelo: seguem o corpo com atraso e balançam até parar"""
    def __init__(s, k=.16, a=.80): s.x = V((0, 0, 0)); s.v = V((0, 0, 0)); s.k, s.a = k, a
    def passo(s, vel): alvo = V(vel)*-1.5; s.v = (s.v+(alvo-s.x)*s.k)*s.a; s.x += s.v; s.x.x = lim(s.x.x, -.13, .13); s.x.y = lim(s.x.y, -.13, .13); s.x.z = lim(s.x.z, -.05, .12); return tuple(s.x)
