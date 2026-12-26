"""LUTA DE PODERES: raio (Lia) x fogo (Téo), na mesma floresta, com a câmera em volta. Continua cena_luta.py.
python cena_poder.py conta|pontos|rascunho|floresta <pasta> <ini> <fim> <passo> [largura] [amostras]
Os poderes moram no mundo: `poderes(l, t)` diz onde está cada um. O Blender usa isso para ACENDER luz da cor dele (chão, tronco, roupa e sombra);
o acabamento (efeitos/luta_poder_monta.py) desenha em cima, com a profundidade do render para passar atrás de árvore e de gente."""
import sys, os, time, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cena_luta as CL; from cena_luta import *
AZUL, LARANJA, BRANCO = '#4fb8ff', '#ff7a22', '#ffe2b8'; AB = MAO['aberta']; GA = MAO['garra']; FIM = 262
class Luta2(Luta):
    """acrescenta corrida no meio da luta: o corpo vira para onde corre e usa o ciclo aprovado"""
    def giro(s, l, f):
        g = super().giro(l, f)
        for a, b, fa in getattr(l, 'corridas', ()):
            if a-1 < f < b+7: w = suave((f-a+1)/5)*(1-suave((f-b)/6)); d = s.lugar(l, f+1)-s.lugar(l, f-1); g += (((math.atan2(d.x, -d.y)-g+math.pi) % (2*math.pi))-math.pi)*w if d.length > .02 else 0
        return g
    def _crua(s, l, f):
        p = super()._crua(l, f)
        for a, b, fa in getattr(l, 'corridas', ()):
            if a < f < b+1:
                q = corre(f+fa, rosto=p['rosto'], camera=0.); w = suave((f-a)/4)*(1-suave((f-b+3)/4))
                for k in q:
                    if k in p and k not in ('rosto', 'pos', 'giro', 'aponta', 'pano'): p[k] = mist(p[k], q[k], w)
        return p
ALVO_BOLA = [(40, (-.45, -1.55)), (47, (-1.75, -.55)), (54, (-2.35, .75))]   # onde cada bola de fogo estoura: sempre no lugar em que ela acabou de estar
def coreografa():
    A = Lutador('lia', (0, -1.7, 0), guarda()); B = Lutador('teo', (.15, 3.35, 0), guarda()); base(A); base(B); G = 'guarda'; A.cara(-30, **FORCA); B.cara(-30, **BRAVO)
    for q in (A, B): q.passo('D', -28, -27, -.27, .15)
    # 1. os dois carregam; ela solta o primeiro raio (17), ele escapa de lado e o raio acha a árvore
    A.em(-29, maoD=(.32, -.10, 1.00), dedosD=GA, cotD=(1, .4, -.4), torce=-.10, maoE=(-.14, -.34, 1.24)).em(8, maoD=(.34, .06, 1.12), torce=-.62, quadril=(0, .05, .73), inclina=.10).em(17, maoD=(-.02, -.80, 1.42), torce=.0, dedosD=AB, punhoD=(.9, 0), quadril=(0, -.08, .77), inclina=.28).em(17.01, torce=-.80).em(24, maoD=(.02, -.66, 1.34), torce=-.6).em(31, maoD=G, dedosD=PU, punhoD=(0, 0), torce=.4, cotD=G, quadril=G).passo('E', 11, 16, .34, -.10, .07).cara(10, **GRITO).cara(24, **SUSTO)
    A.K['torce'] = [k for k in A.K['torce'] if k[0] != 17]
    B.em(-29, maoE=(-.30, -.16, 1.04), dedosE=GA, cotE=(-1, .4, -.4)).em(12, quadril=(0, 0, .70), maoE=G, dedosE=PU, cotE=G).em(17, tomba=.42, inclina=.30).em(12.5, lugar=(.15, 3.35, 0)).em(17, lugar=(.75, 3.25, .12)).em(23, lugar=(1.75, 3.0, 0)).em(24, tomba=-.10, quadril=(0, 0, .60)).passo('D', 13, 21, -.10, .24, .16).passo('E', 15, 24, .10, -.26, .22).cara(12, **SUSTO).cara(24, **FORCA)
    # 2. três bolas de fogo atrás dela (saem em 30, 37, 44). Ela corre em arco e cada uma estoura onde ela acabou de passar
    for i, (f, c) in enumerate(((30, 'E'), (37, 'D'), (44, 'E'))):
        g = 1 if c == 'E' else -1; B.em(f-4, **{'mao'+c: (-g*.34, .08, 1.28), 'dedos'+c: GA, 'torce': -.55*g, 'cot'+c: (-g, .4, -.2)}).em(f, **{'mao'+c: (-g*.02, -.80, 1.38), 'dedos'+c: AB, 'punho'+c: (.9, 0), 'torce': .80*g, 'palma'+c: 0.}).em(f+6, **{'mao'+c: 'guarda', 'dedos'+c: PU, 'punho'+c: (0, 0), 'palma'+c: 'guarda', 'cot'+c: 'guarda'})
        B.passo('D' if c == 'E' else 'E', f-4, f, -.24 if c == 'E' else .28, .14 if c == 'E' else -.12, .05)
    B.em(27, tomba=0., quadril=(0, .03, .74), inclina=.18).em(30, quadril=(0, -.06, .78), inclina=.28).em(37, quadril=(0, -.03, .76)).em(44, quadril=(0, -.06, .78)).em(50, quadril=G, inclina=.17, torce=.5, lugar=(1.75, 3.0, 0)).cara(28, **GRITO)
    A.em(27, lugar=(0, -1.7, 0)).em(33, lugar=(-.70, -1.55, 0)).em(39, lugar=(-1.75, -1.0, 0)).em(45, lugar=(-2.55, -.05, 0)).em(51, lugar=(-2.85, 1.10, 0)).em(57, lugar=(-2.60, 2.20, 0)).em(63, lugar=(-2.30, 2.70, 0)); A.corridas = [(28, 58, 0)]
    A.passo('E', 56, 62, .26, -.12, .05).passo('D', 55, 63, -.34, .20, .04).em(55, quadril=G).em(62, quadril=(0, .06, .60), inclina=.42, tomba=.10, torce=.3).cara(30, **SUSTO).cara(41, **DOR).cara(55, **FORCA)
    # 3. ela salta e joga o raio de cima (72); ele cruza os braços e o fogo vira escudo
    A.em(65, quadril=(0, .04, .55), inclina=.50).em(66, lugar=(-2.30, 2.70, 0)).em(69, quadril=(0, 0, .82), inclina=.05, lugar=(-2.0, 2.45, .70), maoD=(.26, .10, 1.72), dedosD=GA, cotD=(1, .5, 0), torce=.1).em(72, lugar=(-1.85, 2.30, .98), torce=-.75, inclina=.40, maoD=(-.02, -.74, 1.26), dedosD=AB, punhoD=(.8, 0)).em(76, lugar=(-1.72, 2.15, .80)).em(82, lugar=(-1.55, 1.95, 0), quadril=(0, .02, .58), inclina=.42, torce=-.2, maoD=(.24, -.24, .96), punhoD=(0, 0), dedosD=PU, cotD=G).em(90, quadril=G, inclina=.17, tomba=0., torce=.5, maoD=G)
    A.passo('E', 65, 82, .20, -.16, .10).passo('D', 66, 83, -.26, .18, .22).cara(68, **GRITO).cara(84, **FORCA)
    B.em(66, torce=.4, maoE=G, maoD=G).em(71, maoE=(.10, -.34, 1.42), maoD=(-.10, -.38, 1.40), cotE=(-1, -.2, -.6), cotD=(1, -.2, -.6), torce=0., inclina=.30, quadril=(0, .04, .68), dedosE=AB, dedosD=AB, queixo=.2).em(72, lugar=(1.75, 3.0, 0)).em(80, lugar=(2.35, 3.15, 0), inclina=.44).leva(72, (.05, 0, 0), (-.10, 0, 0), (0, .02, 0)).passo('D', 74, 80, -.34, .15, .015).passo('E', 75, 81, .20, -.14, .015).cara(69, **SUSTO).cara(72, **DOR).cara(83, **GRITO)
    # 4. ele soca o chão (88): o fogo corre pela terra. Ela salta por cima e os dois se encontram no ar (107)
    B.em(84, maoD=(.16, .06, 1.78), maoE=(-.16, .06, 1.78), cotE=(-1, .3, .1), cotD=(1, .3, .1), dedosE=PU, dedosD=PU, inclina=-.10, quadril=(0, .04, .82), queixo=-.1).em(88, maoD=(.10, -.42, .10), maoE=(-.10, -.42, .10), inclina=1.05, quadril=(0, .06, .48), queixo=-.3).em(93, inclina=1.0).em(98, quadril=(0, .02, .54), inclina=.5, maoD=(.26, .06, .95), maoE=(-.12, -.34, 1.15), cotE=G, cotD=(1, .4, -.2), torce=.5).passo('E', 83, 87, .30, -.18, .06).passo('D', 83, 88, -.26, .20, .02)
    A.em(93, quadril=(0, .04, .56), inclina=.46, lugar=(-1.55, 1.95, 0)).em(98, quadril=(0, 0, .83), inclina=.12, lugar=(-1.05, 2.12, .80), maoD=(.30, .08, 1.34), torce=.65, cotD=(1, .4, 0)).cara(92, **GRITO)
    B.em(99, lugar=(2.35, 3.15, 0)).em(103, lugar=(1.55, 2.90, .70), quadril=(0, 0, .83))
    for q, p in ((A, (-.22, 2.38, 1.12)), (B, (.92, 2.72, 1.12))):
        q.em(107, lugar=p, torce=-.85, inclina=.34, maoD=(0, -.72, 1.42), palmaD=.2, quadril=(0, -.06, .83)).em(110, maoD=(0, -.60, 1.40)).alvo('maoD', 107, ('chao', (.35, 2.55, 2.60)), 3, 1, 3).leva(107, (-.10, 0, 0), (-.14, 0, .06), (0, .02, 0)).cara(103, **GRITO).cara(112, **DOR)
    A.em(112, lugar=(-.75, 1.75, .85)).em(121, lugar=(-1.35, .20, 0)); B.em(112, lugar=(1.15, 3.35, .85)).em(121, lugar=(1.35, 4.15, 0))
    for q in (A, B): q.em(113, inclina=-.22, maoD=(.34, -.24, 1.30), maoE=(-.34, -.22, 1.26), torce=.1, quadril=(0, .03, .82)).em(121, quadril=(0, .02, .52), inclina=.55, maoD=(.30, .0, .84), maoE=(-.20, -.34, .60), torce=.4, palmaD=-1.2).passo('E', 95 if q is A else 100, 121, .30, -.18, .10).passo('D', 96 if q is A else 101, 122, -.32, .20, .22).cara(121, **BRAVO)
    A.em(129, lugar=(-1.55, -.25, 0)); B.em(129, lugar=(1.45, 4.45, 0)); [q.passo('E', 121.5, 129, .30, -.18, .0).passo('D', 122.5, 130, -.32, .20, .0) for q in (A, B)]
    # 5. tudo de uma vez: base larga, mãos juntas atrás do quadril, energia crescendo
    for q in (A, B): q.em(136, quadril=(0, .05, .62), inclina=.30, torce=-.95, maoD=(.34, .14, .92), maoE=(.20, .04, .98), palmaE=.8, palmaD=-.8, dedosE=GA, dedosD=GA, cotD=(1, .5, -.2), cotE=(-.2, -.6, -1), cabeca=.55, queixo=.05).em(150, quadril=(0, .07, .58), torce=-1.12, inclina=.34).cara(133, **FORCA).cara(146, **GRITO)
    # 6. os dois raios se encontram (158) e brigam
    for q, k in ((A, 0), (B, 1.7)):
        q.em(156, quadril=(0, -.08, .68), torce=-.05, inclina=.36, maoD=(.055, -.72, 1.26), maoE=(-.055, -.72, 1.28), palmaE=1.5, palmaD=-1.5, punhoE=(1.0, 0), punhoD=(1.0, 0), dedosE=AB, dedosD=AB, cotE=(-1, 0, -.6), cotD=(1, 0, -.6), cabeca=0., queixo=-.05).passo('E', 151, 156, .36, -.14, .04)
        for f in range(162, 206, 6): u = (f-160)/46; q.em(f, inclina=.40+.05*math.sin(f+k)+.10*u, quadril=(.01*math.sin(f*1.3+k), -.06+.03*math.sin(f*.7+k), .66-.05*u), maoD=(.055+.012*math.sin(f*2+k), -.70+.02*math.sin(f*1.7+k), 1.26+.02*math.sin(f*2.3)), maoE=(-.055+.012*math.sin(f*2+k), -.70+.02*math.sin(f*1.7+k), 1.28+.02*math.sin(f*2.3)))
    A.em(160, lugar=(-1.55, -.25, 0)).em(182, lugar=(-1.68, -.55, 0)).em(196, lugar=(-1.66, -.50, 0)); B.em(160, lugar=(1.45, 4.45, 0)).em(178, lugar=(1.48, 4.52, 0)).em(206, lugar=(1.62, 4.86, 0))
    A.passo('D', 164, 182, -.40, .20, .0).passo('E', 164.5, 182, .36, -.16, .0).cara(170, **DOR).cara(184, **GRITO); B.passo('D', 184, 206, -.40, .20, .0).passo('E', 184.5, 206, .36, -.16, .0).cara(184, **SUSTO).cara(192, **GRITO)
    # 7. o meio não aguenta (208): explosão joga os dois para trás
    for q, a, b in ((A, (-1.95, -1.15, .60), (-2.25, -1.85, 0)), (B, (1.90, 5.50, .60), (2.10, 5.95, 0))):
        q.segura(206.5, 'inclina', 'quadril', 'torce', 'maoD', 'maoE', 'lugar').em(212, inclina=-.35, quadril=(0, .06, .80), maoD=(.40, -.36, 1.40), maoE=(-.42, -.34, 1.36), torce=.1, queixo=-.2, punhoD=(0, 0), punhoE=(0, 0), dedosD=.3, dedosE=.3).em(213, lugar=a).em(221, lugar=b, inclina=.40, quadril=(0, .02, .46), maoD=(.28, -.30, .30), maoE=(-.24, -.36, .60), palmaE=1.2, palmaD=-1.2, queixo=.1).em(228, inclina=.60, quadril=(0, .04, .43), maoD=(.24, -.36, .07), queixo=.25)
        q.passo('D', 208, 221, -.30, .18, .34).passo('E', 208.5, 220, .32, -.18, .30).leva(208, (-.20, 0, 0), (-.16, 0, 0), (0, .02, .01)).cara(208, modo='x', boca='grito').cara(221, **DOR)
        # 8. fumaça baixa: ofegantes, levantam a cabeça e riem
        q.em(236, inclina=.52, quadril=(0, .04, .45)).em(243, inclina=.60, quadril=(0, .04, .43)).em(251, inclina=.38, quadril=(0, .03, .47), queixo=-.30, maoD=(.24, -.36, .09)).em(262, inclina=.40, queixo=-.28).cara(246, **BRAVO).cara(253, boca='riso', olho=.72, sobr=.8)
    return Luta2(A, B, FIM+1)
TEMPO = [(17, 1.), (19, .5), (72, 1.), (74, .4), (102, 1.), (106.5, .45), (107.5, .15), (112, .6), (150, 1.), (156, .8), (207, 1.), (209, .25), (214, .5), (999, 1.)]
GOLPES = [(17, .8), (40, .7), (47, .8), (54, .7), (72, .9), (88, 1.), (107, 1.6), (157, 1.2), (208, 2.2)]
# câmera: laterais longas com volta contínua; quase sempre um dos dois grande na frente e o outro pequeno ao fundo
TOMADAS = [
 dict(ate=26, centro='lia', K=[(0, -107, 2.6, 1.05, 23, -.05), (10, -107, 2.4, 1.35, 22, -.02), (17, -106, 2.85, 1.50, 21, .05), (27, -97, 3.0, 1.75, 21, .06)]),
 dict(ate=63.5, centro='lia', K=[(25, -150, 3.4, .60, 21, .05), (34, -172, 3.0, .50, 21, .03), (44, -214, 3.0, .60, 21, -.05), (54, -252, 3.1, .75, 21, -.04), (64, -268, 3.0, .90, 22, .02)]),
 dict(ate=125, centro='meio', K=[(63, -192, 5.0, .55, 21, .05), (72, -168, 4.7, .60, 21, .08), (82, -150, 4.9, .85, 21, .02), (92, -146, 4.8, .60, 21, -.05), (100, -118, 4.4, .65, 21, -.05), (107, -80, 3.6, .95, 22, .05), (114, -92, 5.0, 1.0, 21, .03), (126, -110, 6.0, .95, 21, 0)]),
 dict(ate=141.5, centro='lia', K=[(124, 20, 2.3, .60, 22, .04), (142, -62, 1.95, .85, 23, -.03)]),
 dict(ate=155.5, centro='teo', K=[(141, -62, 2.6, 1.25, 22, -.04), (149, -60, 2.45, 1.05, 22, 0), (156, -40, 2.4, .85, 22, .04)]),
 dict(ate=216, centro='meio', K=[(155, -108, 6.0, 1.25, 21, .05), (166, -105, 5.7, 1.45, 21, .02), (172, -98, 5.4, 1.45, 21, -.03), (176, -58, 4.7, 1.2, 21, -.08), (180, 8, 4.9, 1.1, 21, -.05), (184, 39, 5.8, 1.35, 21, .02), (192, 43, 6.0, 1.4, 21, .04), (208, 47, 6.4, 1.2, 21, .02), (217, 55, 7.6, 1.2, 21, 0)]),
 dict(ate=239.5, centro='lia', K=[(215, 25, 2.7, .55, 23, .04), (240, -12, 2.4, .60, 24, 0)]),
 dict(ate=999, centro='teo', K=[(239, -108, 2.5, .60, 23, -.04), (263, -88, 2.1, .72, 25, 0)])]
def mundo(l, q, t, m, des=(0, 0, 0)):
    """ponto do corpo no mundo no tempo t"""
    p = l.pose(q, t); return V(p['pos'])+Rz(p['giro'])@(V(p[m])+V(des)) if m[:2] in ('ma', 'pe') and m != 'peito' else l.junta(q, p, m)
def poderes(l, t):
    """tudo que existe de poder no tempo t: (tipo, dono/cor, dados no mundo). Conta fechada"""
    A, B = l.L; E = []; m = lambda q, x: mundo(l, q, t, x, (0, -.09, .03)); jun = lambda q: (m(q, 'maoE')+m(q, 'maoD'))/2
    # carga na mão
    k = suave((t+4)/12)*(t < 17)+suave((t-64)/5)*(64 < t < 72)+suave((t-97)/6)*(97 < t < 107.4); k and E.append(('carga', 'raio', m(A, 'maoD'), .10+.05*k, k)); k = (t < 13)*1.
    k and E.append(('carga', 'fogo', m(B, 'maoE'), .13, k)); k = suave((t-98)/6)*(98 < t < 107.4); k and E.append(('carga', 'fogo', m(B, 'maoD'), .16, k))
    for f, c in ((30, 'E'), (37, 'D'), (44, 'E')):
        if f-6 < t < f: E.append(('carga', 'fogo', m(B, 'mao'+c), .15, suave((t-f+6)/4)))
    if 17 <= t < 23: E.append(('raio', 0, m(A, 'maoD'), V((ARVORE[0]-.12, ARVORE[1]-ARVORE[2], 1.75)), 1-suave((t-20)/3)))
    if 17 <= t < 40: E.append(('estouro', 'raio', V((ARVORE[0]-.12, ARVORE[1]-ARVORE[2]-.05, 1.75)), t-17, .75))
    for (f1, (x, y)), f0, c in zip(ALVO_BOLA, (30, 37, 44), 'EDE'):
        a = mundo(l, B, f0, 'mao'+c, (0, -.09, .03)); b = V((x, y, .22)); pos = lambda u: a.lerp(b, u)+V((0, 0, .55*u*(1-u)*2))
        if f0 <= t < f1: u = (t-f0)/(f1-f0); E.append(('bola', 'fogo', pos(u), pos(max(0, u-.16)), .20))
        if f1 <= t < f1+34: E.append(('estouro', 'fogo', b, t-f1, 1.15))
    if 72 <= t < 79: p = m(A, 'maoD'); q = m(B, 'peito')+(p-m(B, 'peito')).normalized()*.55; E.append(('raio', 1, p, q, 1-suave((t-76)/3)))
    if 69 <= t < 84: p = m(B, 'peito'); d = (m(A, 'peito')-p).normalized(); E.append(('escudo', 'fogo', p+d*.30, .95, min(suave((t-69)/3), 1-suave((t-79)/5)), t-72, p+d*.6))
    if 88 <= t < 112: # fogo que corre pelo chão, de onde ele socou até passar debaixo dela
        a, b = V((2.35, 3.15, 0)), V((-2.6, 1.72, 0)); [E.append(('labareda', i, a.lerp(b, .10+i*.10)+V((0, .10*math.sin(i*2.4), 0)), t-88-i*1.15, .75+.25*math.sin(i*1.9))) for i in range(9) if 0 <= t-88-i*1.15 < 13]
    if 88 <= t < 102: E.append(('onda', 'fogo', V((2.0, 3.0, .05)), t-88, 1.5))
    if 107 <= t < 124: E.append(('choque', '', V((.35, 2.55, 2.60)), t-107, 2.2))
    if 124 <= t < 156:
        k = suave((t-126)/26); [E.append(('carga', c, jun(q), .10+(.16 if c == 'raio' else .07)*k, .35+.65*k)) for q, c in ((A, 'raio'), (B, 'fogo'))]; [E.append(('aura', c, q.nome, k)) for q, c in ((A, 'raio'), (B, 'fogo'))]
    if 156 <= t < 208:
        a, b = jun(A), jun(B); u = .5+.10*math.sin((t-156)*.16)*suave((t-160)/10)-.0; c = a.lerp(b, u); av = suave((t-156)/2.5); g = 1+.9*suave((t-190)/18); E.append(('feixe', 'raio', a, a.lerp(c, av), .20*g)); E.append(('feixe', 'fogo', b, b.lerp(c, av), .20*g)); av >= 1 and E.append(('nucleo', '', c, .30*g+.35*suave((t-200)/8), t-158)); [E.append(('aura', k, q.nome, 1.)) for q, k in ((A, 'raio'), (B, 'fogo'))]
    if 208 <= t: a, b = mundo(l, A, 207.5, 'maoD'), mundo(l, B, 207.5, 'maoD'); E.append(('final', '', a.lerp(b, .5), t-208, 3.4))
    return E
def luzes(E, f):
    """cada poder vira luz de verdade: (posição, cor, watts, tamanho). Quem brilha tinge o que está em volta e faz sombra da mesma cor"""
    cor = dict(raio=AZUL, fogo=LARANJA); tr = 1+.22*math.sin(f*2.7)+.14*math.sin(f*4.9+1); L = []; ap = lambda w, v: math.exp(-max(0, w)/v)
    for e in E:
        k = e[0]
        if k == 'carga': L.append((e[2], cor[e[1]], 26*e[4]*tr*(e[3]/.13), .07))
        elif k == 'raio': [L.append((e[2].lerp(e[3], u), AZUL, 95*e[4]*tr, .10)) for u in (.12, .5, .92)]
        elif k == 'bola': L.append((e[2], LARANJA, 85*tr, .16))
        elif k == 'estouro': L.append((e[2]+V((0, 0, .5)), cor[e[1]], (330 if e[1] == 'fogo' else 210)*ap(e[3], 6)*tr, .3))
        elif k == 'escudo': L.append((e[2], LARANJA, 70*e[4]*tr, .25))
        elif k == 'labareda' and e[1] % 3 == 1: L.append((e[2]+V((0, 0, .45)), LARANJA, 120*math.sin(math.pi*min(1, e[3]/13))*tr, .2))
        elif k == 'choque': L += [(e[2]+V((-.25, -.1, 0)), AZUL, 420*ap(e[3], 4)*tr, .2), (e[2]+V((.25, .1, 0)), LARANJA, 420*ap(e[3], 4)*tr, .2)]
        elif k == 'feixe': [L.append((e[2].lerp(e[3], u), cor[e[1]], 130*(e[4]/.2)*tr, .15)) for u in (.12, .62)]
        elif k == 'nucleo': L.append((e[2], BRANCO, 260*(e[3]/.3)*tr, .25))
        elif k == 'final': L += [(e[2]+V((0, 0, .7)), BRANCO, 2400*ap(e[3], 2.4), .6), (e[2]+V((0, 0, .9)), LARANJA, 900*ap(e[3], 9)*tr, .6)]
    return L
class Folhas2(Folhas):
    def __init__(s, l, malha, cores):
        g = np.random.default_rng(8); s.L = []; E = []
        for q in l.L:
            for c in 'ED':
                for p in q.passos[c]:
                    if 0 < p[1] < FIM: w = l.pe(q, c, p[1])[0]; E.append((p[1], w, 2 if p[4] < .2 else 6, .045))
        E += [(f, l.lugar(l.L[0], f), 4, .055) for f in range(30, 58, 3)]+[(f, V((x, y, 0)), 42, .12) for f, (x, y) in ALVO_BOLA]+[(88, V((2.1, 3.0, 0)), 30, .10)]+[(88+i*1.15, V((2.35, 3.15, 0)).lerp(V((-2.6, 1.72, 0)), .1+i*.1), 9, .09) for i in range(9)]+[(107, V((.35, 2.55, 0)), 40, .10), (208, V((0, 2.1, 0)), 120, .20)]+[(f, V((.0+x, 2.1+3*x*.7, 0)), 3, .05) for f in range(158, 208, 4) for x in (-.8, -.3, .3, .8)]
        for f0, w, k, v in E:
            for _ in range(k): a = g.uniform(0, 6.283); r = g.uniform(.3, 1.); s.L.append((f0, V((w.x+math.cos(a)*.15, w.y+math.sin(a)*.15, .02)), V((math.cos(a)*v*.6*r, math.sin(a)*v*.6*r, v*g.uniform(.5, 1.15))), g.random(4)))
        for f0, x, y, n in ((17, ARVORE[0], ARVORE[1]-.3, 40), (208, 0, 2.1, 160)): 
            for _ in range(n): a = g.uniform(0, 6.283); r = (1.8 if n < 99 else 4.2)*math.sqrt(g.random()); s.L.append((f0+g.uniform(0, 14), V((x+r*math.cos(a), y+r*math.sin(a), g.uniform(2.6, 4.4))), V((0, 0, 0)), g.random(4)))
        n = len(s.L); s.base = np.array([(0, -.050, 0), (.024, -.008, .007), (.016, .030, .004), (0, .052, 0), (-.016, .030, .004), (-.024, -.008, .007)])*1.15; s.o = malha('voa', [(i*.01, 0, -9-j*.01) for i in range(n) for j in range(6)], [tuple(range(i*6, i*6+6)) for i in range(n)], cores[0]); [s.o.data.materials.append(c) for c in cores[1:]]; s.o.data.polygons.foreach_set('material_index', [i % len(cores) for i in range(n)])
        s.f0 = np.array([x[0] for x in s.L], float); s.p = np.array([tuple(x[1]) for x in s.L]); s.v = np.array([tuple(x[2]) for x in s.L]); s.q = np.array([x[3] for x in s.L]); s.sob = s.v[:, 2] > 0
def monta(o, cam, n):
    import floresta as fl, ambiente as amb, cenarios as ce, cena_mundo as CM
    h0 = fl.altura; fl.altura = lambda x, y: h0(x, y)*suave((math.hypot(x, y-1.8)-8)/4); P = [cam(f, cam.tomada(f))[0] for f in range(n)]
    livre = lambda x, y, r: all(math.hypot(x-c.x, y-c.y) > r+.6 for c in P) and (math.hypot(x, y-1.8) > 4.4+r or (abs(x) > 2.9+r and y > 3.6)) and not (-3.4-r < x < 3+r and -2.8 < y < 6.6)
    fl.montar_volta([ARVORE], livre, n=105, dentro=4.6, folhas_n=52000); amb.VENTO.clear(); amb.clima('tarde', o, 9.); CM.ceu_do_mundo('tarde')
    for x in list(bpy.context.scene.objects):
        if x.name.startswith('bruma'): bpy.data.objects.remove(x)
    CL.junta_estatico(); return CM, [ce.liso_('voa%d' % i, c) for i, c in enumerate(('#d98a34', '#c0642a', '#e0b046', '#a8482a', '#93a03c'))], ce.malha
if __name__ == '__main__':
    modo, D, a, b, ps = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6]); LG = int(sys.argv[6]) if len(sys.argv) > 6 else 360; AM = int(sys.argv[7]) if len(sys.argv) > 7 else 5; os.makedirs(D, exist_ok=True); t0 = time.time()
    CL.TEMPO, CL.FIM, CL.GOLPES, CL.TOMADAS = TEMPO, FIM, GOLPES, TOMADAS; T = CL.linha_do_tempo(); l = coreografa(); cam = Camera(l, T); b = min(b, len(T)); print('quadros', len(T), flush=True); TD = 1
    if modo == 'pontos':
        def tela(w, f): c, al, le, gi = cam(f, cam.tomada(f)); q = ((al-c).to_track_quat('-Z', 'Y')@Euler((0, 0, gi))) if 0 else ((al-c).to_track_quat('-Z', 'Y')@Euler((0, 0, gi)).to_quaternion()); v = q.inverted()@(V(w)-c); d = -v.z; e = le/24/max(d, .05); return [round(.5*9/16+v.x*e, 5), round(.5-v.y*e, 5), round(d, 4)]
        cv_ = lambda x, f: tela(x, f) if isinstance(x, V) else x
        json.dump([dict(t=T[f], tom=cam.tomada(f), lente=cam(f, cam.tomada(f))[2]/24, e=[[cv_(x, f) for x in e] for e in poderes(l, T[f])], corpo={q.nome: [tela(l.junta(q, l.pose(q, T[f]), j), f) for j in ('cabeca', 'peito', 'barriga')]+[tela(mundo(l, q, T[f], m), f) for m in ('peE', 'peD')] for q in l.L}) for f in range(len(T))], open(D+'/pontos.json', 'w')); sys.exit()
    import modelo2 as M2; from movimento import Mola, Dedos; limpar(); sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; cd = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cd); sc.collection.objects.link(o); sc.camera = o; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.clip_start = .03; cd.clip_end = 200; o.rotation_mode = 'QUATERNION'; r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = LG, LG*16//9; sc.view_settings.view_transform = 'Standard'; k = sc.cycles; k.samples = AM; k.transparent_max_bounces = 16; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('NUCLEOS', 1)); r.use_persistent_data = True; im = r.image_settings; fo = None; liso = modo == 'rascunho'
    if liso:
        im.file_format = 'JPEG'; w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#5a6684'); bpy.ops.mesh.primitive_plane_add(size=40); ch = No('chaot'); x = ch.n('ShaderNodeTexChecker', {'Scale': 80., 1: srgb('#7d86a0'), 2: srgb('#69728c')}).outputs[0]; bpy.context.object.data.materials.append(ch.fim(ch.n('ShaderNodeEmission', {0: x}).outputs[0])); k.use_denoising = False; k.max_bounces = 0; P = [M2.lia(), M2.teo_cidade()]
        bpy.ops.mesh.primitive_cylinder_add(radius=ARVORE[2], depth=6, location=(ARVORE[0], ARVORE[1], 3)); bpy.context.object.data.materials.append(ch.fim(ch.n('ShaderNodeEmission', {0: srgb('#4a3428')}).outputs[0]))
    else:
        im.media_type = 'MULTI_LAYER_IMAGE'; im.file_format = 'OPEN_EXR_MULTILAYER'; im.color_depth = '16'; im.exr_codec = 'DWAA'; sc.view_layers[0].use_pass_z = True; CM, cores, malha = monta(o, cam, len(T)); fo = Folhas2(l, malha, cores); P = [M2.lia(), M2.teo_cidade()]; [setattr(x, 'default_value', srgb('#f2d6bc')) for x in M.LZ.values()]; CM.liga_na_luz(.62, .24); k.use_denoising = True; k.max_bounces = 2; k.diffuse_bounces = 1; k.glossy_bounces = 1; k.sample_clamp_indirect = 3.; r.use_motion_blur = os.environ.get('BORRA', '1') == '1'; r.motion_blur_shutter = .30
    LZ = []
    for i in range(12): x = bpy.data.lights.new('poder', 'POINT'); x.energy = 0; q = bpy.data.objects.new('poder', x); sc.collection.objects.link(q); LZ.append(q)
    print('monta', round(time.time()-t0), flush=True); r.fps = 30; r.filepath = D+'/#####'; r.use_overwrite = False; r.use_placeholder = False; LEN = {}; ro = None
    mo = [Mola(), Mola()]; de = [Dedos(), Dedos()]; ant = [None, None]; TQ = []
    for f in range(len(T)):
        Q = [l.pose(q, T[f]) for q in l.L]
        for i, q in enumerate(Q): v = V(q['pos'])-ant[i] if ant[i] else V((0, 0, 0)); ant[i] = V(q['pos']); q['pano'] = mo[i].passo((Rz(q['giro']).transposed()@v)*.8); Q[i] = de[i].passo(q, f, f == 0)
        TQ.append(Q)
    for f in range(a, b):
        for q in (f-.2, f, f+.2):
            c, al, le, gi = cam(q, cam.tomada(f)); R = ((al-c).to_track_quat('-Z', 'Y')@Euler((0, 0, gi)).to_quaternion()); R = -R if ro and ro.dot(R) < 0 else R; ro = R; o.location = c; o.rotation_quaternion = R; o.keyframe_insert('location', frame=q); o.keyframe_insert('rotation_quaternion', frame=q); LEN[f] = le
            for i, p in enumerate(P): d = q-f; w = l.pose(l.L[i], lim(T[f]+d*(T[min(f+1, len(T)-1)]-T[max(0, f-1)])/2, 0, FIM)); p.raiz.location = w['pos']; p.raiz.rotation_euler = (0, 0, w['giro']); p.raiz.keyframe_insert('location', frame=q); p.raiz.keyframe_insert('rotation_euler', frame=q)
    feito = [None]
    def poe(sc_, *_):
        f = sc_.frame_current
        if sc_.frame_subframe > 1e-4 or feito[0] == f or not 0 <= f < len(T): return
        feito[0] = f; cd.lens = LEN.get(f, 24)
        for p, q in zip(P, TQ[f]): p.pose(**q)
        if fo:
            fo.pose(T[f]); L = sorted(luzes(poderes(l, T[f]), f), key=lambda x: -x[2])[:len(LZ)]; L = [(p, c, w*2.6, z) for p, c, w, z in L]
            for i, x in enumerate(LZ):
                if i < len(L): x.location = L[i][0]; x.data.color = srgb(L[i][1])[:3]; x.data.energy = L[i][2]; x.data.shadow_soft_size = L[i][3]
                else: x.data.energy = 0
    bpy.app.handlers.frame_change_pre.append(poe); bpy.app.handlers.render_write.append(lambda s_, *_: print('QUADRO', s_.frame_current, round(time.time()-t0), flush=True))
    sc.frame_start, sc.frame_end, sc.frame_step = a, b-1, ps; bpy.ops.render.render(animation=True)
