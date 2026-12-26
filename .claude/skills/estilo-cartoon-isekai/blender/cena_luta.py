"""LUTA CORPO A CORPO: Lia x Téo na cidade de neon, com chuva. Os dois, a rua e a câmera na mesma cena.
python cena_luta.py rascunho <pasta> <ini> <fim> <passo>   (chão liso, para julgar só o movimento)
python cena_luta.py cidade <pasta> <ini> <fim> <passo> [largura] [amostras]"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from coreografia import *; import modelo as M
PU = .97; MA = (.0, .0, .06, .12, .2)
def guarda(): return dict(quadril=(0, 0, .800), torce=.50, inclina=.17, tomba=0., queixo=.06, cabeca=0., olhar=0., maoE=(-.085, -.37, 1.27), maoD=(.085, -.235, 1.25), cotE=(-.55, .1, -1), cotD=(.6, .15, -1), punhoE=(0, 0), punhoD=(0, 0), palmaE=1.2, palmaD=-1.2, dedosE=PU, dedosD=PU)
BRAVO = dict(boca='traco', olho=.72, sobr=.8, sobry=-.1); FORCA = dict(boca='dentes', olho=.66, sobr=1., sobry=-.2); GRITO = dict(boca='grito', olho=.9, sobr=1., sobry=.1); DOR = dict(boca='dentes', olho=.1, sobr=-.6, sobry=.1); SUSTO = dict(boca='o', olho=1.2, sobr=-.2, sobry=.9)
def base(l):
    l.passo('E', -30, -29, .21, -.10).passo('D', -30, -29, -.25, .12)
ARVORE = (.30, 4.62, .36)
def coreografa(chao=None):
    if chao: Luta.chao = staticmethod(chao)
    A = Lutador('lia', (-4.75, 0, 0), guarda()); B = Lutador('teo', (4.75, 0, 0), guarda()); base(A); base(B); A.cara(-30, **FORCA); B.cara(-30, **GRITO); G = 'guarda'; A.corrida = (23, 0); B.corrida = (23, 5)
    # 1. os dois vêm correndo e se chocam no ar (27)
    for q, l in ((A, -1), (B, 1)):
        q.em(0, lugar=(l*4.75, 0, 0)).em(20, lugar=(l*1.05, 0, .0)).em(24, lugar=(l*.68, 0, .20)).em(27, lugar=(l*.56, 0, .24)).em(33, lugar=(l*.80, 0, 0)).em(39, lugar=(l*.86, 0, 0))
        q.passo('E', 18, 33, .24, -.10, .30).passo('D', 17, 32, -.26, .13, .42).em(22, torce=.75, maoD=(.24, .04, 1.36), cotD=(1, .4, -.1), inclina=.05, maoE=(-.12, -.38, 1.30), quadril=(0, 0, .82)).em(27, torce=-.85, maoD=(.0, -.72, 1.44), inclina=.34, quadril=(0, -.08, .83), palmaD=.2).em(34, torce=.1, inclina=.40, quadril=(0, .04, .69), maoD=(.16, -.26, 1.14), maoE=(-.14, -.32, 1.16), palmaD=-1.2, cotD=G).em(40, torce=.5, inclina=.17, quadril=(0, 0, .79), maoD=G, maoE=G)
        q.alvo('maoD', 27, ('chao', (l*.045, 0, 1.62)), 3, 1, 3).leva(27, (-.06, 0, 0), (-.10, 0, .05), (0, .02, 0)).cara(22, **GRITO).cara(33, **FORCA)
    # 2. rajada da Lia: jab, direto, jab, direto. Téo apara recuando
    A.em(45, lugar=(-.34, 0, 0)).em(50, lugar=(-.24, 0, 0)).em(55, lugar=(-.12, .02, 0)).em(60, lugar=(-.02, .03, 0)).passo('E', 39, 45, .24, -.10, .05).passo('D', 44, 49, -.24, .13, .04, .7).passo('E', 48, 54, .24, -.10, .04).passo('D', 53, 58, -.24, .13, .04, .7).passo('E', 57, 63, .22, -.10, .03)
    A.soco('E', 46, alvo=('outro', 'anteE', (0, -.05, 0))).soco('D', 51, 0, alvo=('outro', 'anteE', (0, -.05, 0))).soco('E', 56, 0, alvo=('outro', 'anteD', (0, -.05, 0))).soco('D', 61, 0, alto=1.46).cara(44, **GRITO)
    B.em(44, lugar=(.62, 0, 0)).em(52, lugar=(.70, .02, 0)).em(60, lugar=(.86, .02, 0)).apara('E', 46).apara('E', 52).apara('D', 56, 1.2).passo('D', 46, 51, -.26, .13, .03).passo('E', 49, 54, .20, -.10, .03).passo('D', 54, 59, -.27, .13, .03).passo('E', 57, 62, .20, -.10, .03).cara(46, **DOR).cara(57, **SUSTO)
    # tira a cabeça do quarto golpe e já está carregado
    B.em(57, tomba=0.).em(61, tomba=.48, quadril=(.07, .02, .755), torce=.30, inclina=.20, cabeca=.10).cara(60, **FORCA)
    # 3. cruzado da Lia passa por cima; gancho do Téo no corpo (75) e outro no rosto, aparado (81)
    A.em(66, torce=1.05, maoE=(-.50, -.20, 1.40), cotE=(-1, .3, .1), quadril=(-.03, 0, .78)).em(70, torce=.10, maoE=(-.02, -.60, 1.52), palmaE=.2).em(74, torce=-.70, maoE=(.36, -.32, 1.42), inclina=.2).em(84, torce=.45, maoE=(-.13, -.26, 1.38), palmaE=1.2, cotE=G).cara(66, **GRITO)
    B.em(66, tomba=.12, quadril=(.02, .0, .66), inclina=.40).em(70, quadril=(.04, -.02, .57), inclina=.50, queixo=-.2, torce=.60, maoD=(.24, .0, .88), cotD=(1, .5, -.6), maoE=(-.12, -.30, 1.05), cabeca=0.).em(75, lugar=(.76, .02, 0), quadril=(0, -.08, .735), torce=-.72, inclina=.30, tomba=-.06, maoD=(0, -.62, 1.02), palmaD=0., queixo=0., maoE=(-.16, -.20, 1.28)).alvo('maoD', 75, ('outro', 'barriga', (0, -.03, 0)), 4, 2, 4).cara(71, **GRITO)
    B.em(81, lugar=(.62, .03, 0), torce=.80, maoE=(.06, -.62, 1.44), cotE=(-1, .2, -.1), palmaE=.2, maoD=G, palmaD=-1.2, cotD=G, quadril=(0, -.05, .78), tomba=0.).alvo('maoE', 81, ('outro', 'anteD', (0, -.05, .02)), 3, 1, 4).em(87, maoE=G, cotE=G, palmaE=1.2, torce=.5).passo('E', 71, 75, .26, -.10, .03).passo('D', 74, 79, -.22, .13, .03, .7).passo('E', 80, 85, .18, -.08, .05, -.9)
    A.leva(75, (.10, 0, 0), (.14, 0, .03), (0, .035, .012)).em(75, lugar=(-.02, .03, 0)).em(81, lugar=(-.22, .04, .03), inclina=.42, quadril=(0, .05, .76), maoD=(.10, -.24, 1.40), cotD=(.8, -.3, -1)).leva(81, (0, -.10, -.10), (0, -.08, -.08), (-.015, .012, 0)).em(88, lugar=(-.40, .04, 0), inclina=.18, quadril=(0, 0, .77), maoD=(.02, -.28, 1.26), cotD=G, maoE=(-.16, -.27, 1.20)).passo('D', 75, 82, -.26, .13, .06).passo('E', 77, 85, .22, -.11, .04).passo('D', 85, 90, -.26, .12, .02).cara(75, boca='grito', olho=1.2, sobr=-.5, sobry=.6).cara(82, **DOR).cara(89, **FORCA)
    # 4. chute circular (93): ela segura e é arrastada
    B.em(88, lugar=(.44, .02, 0), vira=0.).em(90, vira=-.45, tomba=-.10, maoE=(-.16, -.30, 1.24), maoD=(.20, -.12, 1.20), quadril=(0, 0, .81), inclina=.10).em(93, vira=-1.05, quadril=(.02, -.03, .835), tomba=-.52, inclina=-.06, torce=.15, maoE=(-.20, -.20, 1.10), maoD=(.42, .12, 1.02), cotD=(1, .4, 0), cabeca=.28, olhar=.55, lugar=(.36, .0, 0)).em(97, vira=-1.2, tomba=-.46).em(106, vira=0., tomba=0., inclina=.17, torce=.5, quadril=(0, 0, .79), maoE=G, maoD=G, cotD=G, cabeca=0., olhar=0.)
    B.passo('D', 86, 104, -.24, .13, .55).alvo('peD', 93, ('outro', 'anteE', (.02, -.04, -.07)), 5, 2, 6).passo('E', 101, 107, .21, -.10, .03).cara(87, **GRITO)
    A.leva(93, (0, .08, .08), (0, .10, -.07), (.025, .010, -.006)).em(93, lugar=(-.42, .04, 0), tomba=0., torce=.70).em(102, lugar=(-.50, .42, 0), torce=.5).passo('E', 94, 100, .20, -.10, .015).passo('D', 95, 103, -.25, .13, .03).cara(93, **DOR).cara(99, **FORCA)
    # 5. soco por cima (112, câmera lenta): ela passa por baixo e troca de lado
    B.em(104, lugar=(.36, .02, 0)).em(108, maoD=(.24, .03, 1.42), torce=.86, inclina=.08, cotD=(1, .4, -.1), quadril=(0, .03, .80)).em(112, lugar=(.20, .06, 0), maoD=(-.02, -.70, 1.40), torce=-.72, inclina=.40, quadril=(.02, -.10, .775), palmaD=.2, maoE=(-.14, -.18, 1.28)).em(118, torce=-.80, inclina=.42, maoD=(-.12, -.62, 1.15)).passo('E', 105, 111, .26, -.10, .05).passo('D', 110, 116, -.22, .13, .03, .8).cara(105, **GRITO).cara(116, **SUSTO)
    A.em(103, quadril=(0, 0, .77), inclina=.18, tomba=0.).em(108, quadril=(0, 0, .72), torce=.45).em(112, lugar=(-.28, -.34, 0), quadril=(-.03, -.02, .55), inclina=.50, tomba=-.24, queixo=-.25, torce=.40, maoE=(-.12, -.28, 1.02), maoD=(.14, -.20, 1.0)).em(119, lugar=(.02, -.72, 0), quadril=(0, .02, .64), tomba=.05, inclina=.34, torce=-.2, maoE=(-.24, .0, .90), cotE=(-1, .5, -.6)).passo('E', 104, 111, .16, -.14, .05).passo('D', 109, 115, -.18, .14, .06).passo('E', 113, 119, .22, -.11, .05).passo('D', 117, 122, -.20, .13, .04).cara(106, **SUSTO).cara(114, **FORCA)
    # 6. rajada no corpo: esquerda (123), direita (128), e gancho no queixo (134)
    A.em(123, lugar=(.12, -.52, 0), torce=.78, inclina=.30, quadril=(0, -.06, .72), maoE=(0, -.60, 1.06), palmaE=0.).alvo('maoE', 123, ('outro', 'barriga', (0, -.03, 0)), 3, 1, 3).em(128, torce=-.72, maoD=(0, -.60, 1.12), palmaD=0., cotD=(1, .4, -.6), maoE=(-.14, -.24, 1.24), palmaE=1.2, cotE=G).alvo('maoD', 128, ('outro', 'barriga', (0, -.03, .06)), 3, 1, 3).em(131, quadril=(.02, .02, .64), torce=.40, maoD=(.20, -.04, .86), inclina=.32).cara(121, **GRITO)
    A.em(134.5, lugar=(.10, -.42, 0), quadril=(.02, -.07, .850), torce=-.66, inclina=.02, tomba=-.08, queixo=-.12, maoD=(.02, -.46, 1.52), palmaD=2.9, cotD=(.5, -.2, -1), maoE=(-.15, -.20, 1.24)).alvo('maoD', 134, ('outro', 'queixo', (0, -.02, -.05)), 3, 2, 3).em(139, maoD=(-.03, -.40, 1.86), quadril=(.02, -.06, .872), torce=-.80).em(146, torce=.45, quadril=(0, 0, .79), inclina=.17, maoD=G, palmaD=-1.2, cotD=G, maoE=G, queixo=.06, tomba=0.).passo('E', 124, 130, .24, -.11, .03).passo('D', 131, 137, -.16, .13, .02, .7).passo('D', 140, 145, -.22, .13, .03)
    B.leva(123, (.07, 0, 0), (.09, 0, -.04), (0, .025, .008)).leva(128, (.08, 0, 0), (.11, 0, .04), (0, .03, .012)).em(121, lugar=(.20, .10, 0), torce=-.3, maoD=(.14, -.28, 1.15), palmaD=-1.2, cotD=G).em(130, lugar=(.20, .24, 0), inclina=.40, torce=.1, maoE=(-.16, -.24, 1.05), maoD=(.16, -.24, 1.02), quadril=(0, .04, .76)).cara(123, **DOR).passo('D', 124, 129, -.24, .14, .03).passo('E', 127, 132, .20, -.12, .03)
    B.segura(133.5, 'inclina', 'quadril', 'torce', 'maoD', 'maoE', 'lugar', 'queixo').em(139, inclina=-.30, torce=-.10, quadril=(0, .05, .84), maoD=(.34, -.20, 1.12), maoE=(-.36, -.16, 1.16), cotD=(1, .4, -.2), cotE=(-1, .4, -.2), dedosD=.4, dedosE=.4, queixo=-.30).em(138, lugar=(.20, .42, .08)).em(146, lugar=(.22, .60, 0)).em(151, inclina=.08, quadril=(.03, .02, .77), queixo=.12, torce=.25, tomba=.16, maoE=(-.27, -.10, .92), maoD=(.25, -.20, .98), cabeca=.14).em(141, tomba=0.).em(146, tomba=-.15, cabeca=-.12).em(156, tomba=-.02, cabeca=0., maoE=(-.18, -.30, 1.16), maoD=(.16, -.28, 1.10), inclina=.02, torce=.45, queixo=-.05)
    B.leva(134, (-.26, .05, 0), (-.08, 0, 0), (0, .01, .01)).passo('D', 135, 144, -.26, .16, .10).passo('E', 136, 147, .12, -.13, .09).passo('D', 147, 152, -.24, .13, .03).cara(134, modo='x', boca='grito').cara(145, **DOR)
    # 7. giro completo e chute de costas (159)
    A.em(145, lugar=(.10, -.42, 0), vira=0.).em(149, vira=.22, torce=.75, quadril=(0, 0, .76), olhar=-.1).em(154.5, vira=-1.9, lugar=(.14, -.18, 0), quadril=(0, 0, .82), inclina=.22, torce=-.30, maoE=(-.10, -.26, 1.18), maoD=(.10, -.24, 1.16), olhar=-.9)
    A.em(159, vira=-3.35, lugar=(.16, -.08, 0), quadril=(-.02, -.03, .855), inclina=.72, torce=-.15, queixo=-.45, olhar=-1.2, maoE=(-.22, -.30, 1.05), maoD=(.30, -.05, 1.0)).em(164, vira=-3.85, inclina=.60, olhar=-1.0).em(174, vira=-6.2832, inclina=.17, torce=.5, quadril=(0, 0, .775), queixo=.06, olhar=0., maoE=G, maoD=G, lugar=(.16, .0, 0)).em(182, quadril=(0, 0, .80))
    A.passo('E', 146, 151, .18, -.05, .04, -1.2).passo('E', 153, 159, .02, -.06, .012, -.2).passo('E', 165, 172, .21, -.10, .012).passo('D', 152, 173, -.25, .13, .50).alvo('peD', 159, ('outro', 'peito', (0, -.02, -.06)), 6, 3, 8).cara(147, **FORCA).cara(156, **GRITO).cara(176, **BRAVO)
    # 8. Téo voa e bate de costas na árvore (172), escorrega até o joelho
    y = ARVORE[1]-ARVORE[2]-.13
    B.segura(158.5, 'lugar', 'inclina', 'quadril', 'torce').em(164, inclina=.62, quadril=(0, .10, .74), torce=.10, maoE=(-.24, -.62, 1.10), maoD=(.24, -.64, 1.06), dedosE=.2, dedosD=.2, queixo=.10).em(172, lugar=(ARVORE[0], y, .42), inclina=-.02, quadril=(0, .02, .74), queixo=-.25, maoE=(-.46, .02, 1.16), maoD=(.46, .02, 1.12), torce=0.).em(175, lugar=(ARVORE[0], y, .42)).em(183, lugar=(ARVORE[0], y-.10, 0)).leva(172, (.30, .05, 0), (.05, 0, 0), (0, 0, 0))
    B.leva(159, (.14, 0, 0), (.12, 0, 0), (0, .02, 0)).passo('D', 160, 174, .10, .16, .30).passo('E', 160.5, 175, .30, -.16, .34).passo('D', 175.5, 183, -.18, .16, .01).passo('E', 176.5, 184, .30, -.18, .02).em(184, inclina=.45, quadril=(0, .02, .50), queixo=.15, maoD=(.26, -.22, .30), maoE=(-.24, -.34, .62), dedosD=.05).em(190, inclina=.58, quadril=(0, .04, .45), maoD=(.24, -.34, .08), queixo=.22).cara(159, modo='x', boca='grito').cara(182, **DOR).cara(198, **BRAVO)
    # 9. levanta, limpa a boca e sorri. Os dois abrem a mão: agora é com poder
    B.segura(198, 'inclina', 'quadril', 'torce', 'maoD', 'maoE', 'queixo').em(203, queixo=-.30).em(214, inclina=.12, quadril=(0, 0, .81), torce=.30, maoD=(.22, -.14, .96), cotD=G, dedosD=.3, queixo=0., maoE=(-.10, -.24, 1.26)).em(219, maoE=(-.03, -.205, 1.36), cotE=(-1, .2, -.4), dedosE=.8, cabeca=.05).em(225, maoE=(-.16, -.24, 1.38), cabeca=-.10).em(234, maoE=(-.20, -.34, 1.06), cotE=(-1, .3, -.7), dedosE=MAO['garra'], palmaE=1.6, punhoE=(.5, 0), maoD=(.24, -.20, .92)).passo('D', 202, 209, -.24, .13, .06).cara(208, **BRAVO).cara(222, boca='riso', olho=.72, sobr=.8)
    A.segura(212, 'torce', 'maoD', 'maoE').em(228, maoD=(.30, -.18, 1.02), dedosD=MAO['garra'], cotD=(1, .3, -.6), torce=.30, maoE=(-.12, -.34, 1.22)).cara(224, **FORCA)
    return Luta(A, B, 246)
# TEMPO: (até o quadro da coreografia, velocidade). Congela no contato, estica na esquiva e no giro
TEMPO = [(27, 1.), (28, .34), (75, 1.), (76, .4), (93, 1.), (94, .5), (107, 1.), (115, .36), (134, 1.), (135, .25), (155, 1.), (158.5, .50), (159.5, .17), (172, 1.), (173, .4), (246, 1.)]
FIM = 245
def linha_do_tempo():
    T = [0.]; f = 0.
    while f < FIM: v = next(b for a, b in TEMPO if f < a); f += v; T.append(min(f, FIM))
    return T
def contatos(l): # confere a distância entre quem bate e o ponto do alvo
    A, B = l.L; R = []
    for q, mb, f, o, on in ((A, 'maoE', 46, B, 'anteE'), (A, 'maoD', 51, B, 'anteE'), (A, 'maoE', 56, B, 'anteD'), (B, 'maoD', 75, A, 'barriga'), (B, 'maoE', 81, A, 'anteD'), (B, 'peD', 93, A, 'anteE'), (A, 'maoE', 123, B, 'barriga'), (A, 'maoD', 128, B, 'barriga'), (A, 'maoD', 134, B, 'queixo'), (A, 'peD', 159, B, 'peito')):
        p, r = l.P[q.nome][f], l.P[o.nome][f]; w = V(p['pos'])+Rz(p['giro'])@V(p[mb]); R.append((f, mb, round((w-l.junta(o, r, on)).length, 3)))
    return R
GOLPES = [(27, 1.), (46, .3), (51, .35), (56, .35), (75, .8), (81, .45), (93, .8), (123, .5), (128, .6), (134, 1.), (159, 1.5), (172, 1.7)]   # contato e força: tremor da lente, estrela, folhas
# CÂMERA: (quadro da coreografia, ângulo em volta, distância, altura, lente, inclinação). Tomada longa que dá mais de uma volta; corta só na chegada e no voo
TOMADAS = [
 dict(ate=13.5, centro='lia', K=[(0, -62, 2.5, .55, 23, .05), (7, -84, 2.3, .60, 23, .03), (14, -108, 2.2, .75, 23, -.03)]),
 dict(ate=160.5, centro='meio', K=[(13, -132, 9.2, .95, 25, -.06), (21, -108, 4.7, .60, 24, 0.), (27, -92, 3.05, .55, 24, .05), (35, -78, 3.7, .80, 24, .03), (41, -92, 3.3, 1.0, 24, .0), (47, -130, 2.75, 1.15, 24, -.04), (54, -176, 2.55, 1.30, 24, -.07), (62, -226, 2.55, 1.0, 24, -.03), (71, -262, 2.4, .62, 24, .04), (78, -282, 2.35, .58, 24, .06), (86, -326, 2.6, .95, 24, .0), (92, -396, 2.65, .80, 24, -.06), (99, -436, 2.75, .80, 24, -.02), (106, -462, 2.5, .70, 24, .05), (115, -522, 2.35, .72, 24, .08), (124, -536, 2.4, .85, 24, .02), (133, -524, 2.35, .60, 24, -.05), (142, -548, 3.15, .70, 24, -.03), (151, -560, 3.15, .75, 24, .03), (161, -528, 3.1, .70, 24, .08)]),
 dict(ate=197, centro='teo', K=[(159, -205, 2.9, .75, 22, -.06), (172, -168, 2.55, .55, 22, .06), (182, -140, 2.7, .50, 23, .03), (198, -118, 2.4, .55, 25, 0.)]),
 dict(ate=999, centro='meio', K=[(196, -44, 5.9, 1.75, 22, .05), (212, -58, 5.5, 1.30, 22, .02), (230, -70, 5.1, .95, 23, -.01), (247, -78, 4.8, .80, 24, -.03)])]
def liso_t(K, x):
    """curva que não freia nas chaves nem nas pontas"""
    t = [k[0] for k in K]; q = np.array([k[1:] for k in K], float); j = min(len(t)-2, max(0, int(np.searchsorted(t, x, 'right'))-1)); h = t[j+1]-t[j]
    m = [(q[min(a+1, len(q)-1)]-q[max(a-1, 0)])/(t[min(a+1, len(q)-1)]-t[max(a-1, 0)]) for a in (j, j+1)]; u = lim((x-t[j])/h, -.3, 1.3); return (2*u**3-3*u*u+1)*q[j]+(u**3-2*u*u+u)*h*m[0]+(3*u*u-2*u**3)*q[j+1]+(u**3-u*u)*h*m[1]
class Camera:
    def __init__(s, l, T):
        """a câmera anda no tempo do filme (não congela com o golpe): o relógio dela é o da luta alisado"""
        s.l, s.T = l, T; n = len(T); g = np.exp(-.5*(np.arange(-12, 13)/5.)**2); g /= g.sum(); s.t = np.convolve(np.pad(np.array(T), 12, mode='reflect', reflect_type='odd'), g, 'valid')
        c = {q.nome: np.array([[*l.P[q.nome][int(min(t, FIM))]['pos'][:2], l.P[q.nome][int(min(t, FIM))]['pos'][2]*.45] for t in T]) for q in l.L}; c['meio'] = (c['lia']+c['teo'])/2; w = np.exp(-.5*(np.arange(-6, 7)/2.6)**2); w /= w.sum()
        s.c = {k: np.stack([np.convolve(np.pad(v[:, i], 6, mode='edge'), w, 'valid') for i in range(3)], 1) for k, v in c.items()}; s.g = [(next(i for i, t in enumerate(T) if t >= a-.01), b) for a, b in GOLPES if a <= FIM]
    def tomada(s, f): return next(i for i, k in enumerate(TOMADAS) if s.T[int(lim(f, 0, len(s.T)-1))] < k['ate'])
    def __call__(s, f, tom=None):
        i = s.tomada(f) if tom is None else tom; k = TOMADAS[i]; x = lim(f, 0, len(s.T)-1.001); a = int(x); u = x-a; t = mix(s.t[a], s.t[a+1], u); an, R, z, le, ro = liso_t(k['K'], t); C = s.c[k['centro']]; C = C[a]*(1-u)+C[a+1]*u; an = math.radians(an)
        tr = np.array([math.sin(f*.33)+.6*math.sin(f*.81+1), math.sin(f*.29+2)+.6*math.sin(f*.93), math.sin(f*.41+.5)+.6*math.sin(f*1.07)])*.010
        for g, b in s.g:
            if f >= g: d = f-g; tr = tr+np.array([math.sin(d*2.7+g), math.cos(d*2.2+g*2), math.sin(d*3.1+1)])*.034*b*math.exp(-d/3.6)
        p = V((C[0]+R*math.cos(an), C[1]+R*math.sin(an), z)); al = V((C[0], C[1], .93+C[2])); return p+V(tr*.6), al+V(tr), float(le), float(ro)
class Folhas:
    """folhas do chão arrancadas por pisada, escorregão e pancada; as da árvore despencam na batida. Conta fechada: qualquer quadro sai igual"""
    def __init__(s, l, malha, cores, n=330):
        g = np.random.default_rng(4); s.L = []; E = []
        for q in l.L: # cada pé que pousa
            for c in 'ED':
                for p in l.L[l.L.index(q)].passos[c]:
                    if 0 < p[1] < FIM: w = l.pe(q, c, p[1])[0]; d = l.lugar(q, p[1])-l.lugar(q, max(0, p[1]-4)); E.append((p[1], w, 2 if p[4] < .2 else 6, .045, d*.10))
        for f in range(3, 21, 3): E += [(f, l.lugar(q, f), 4, .055, V((-(1 if q is l.L[0] else -1)*.04, 0, 0))) for q in l.L]
        E += [(27, V((0, 0, 0)), 34, .085, V((0, 0, 0))), (134, l.lugar(l.L[1], 134), 14, .07, V((0, .02, 0))), (159, l.lugar(l.L[1], 159), 30, .09, V((0, .05, 0))), (184, V((ARVORE[0], ARVORE[1]-.6, 0)), 22, .07, V((0, -.01, 0)))]
        for f0, w, k, v, d in E:
            for _ in range(k): a = g.uniform(0, 6.283); r = g.uniform(.3, 1.); s.L.append((f0, V((w.x+math.cos(a)*.10, w.y+math.sin(a)*.10, .02)), V((math.cos(a)*v*.55*r, math.sin(a)*v*.55*r, v*g.uniform(.5, 1.15)))+V((d.x, d.y, 0)), g.random(4)))
        for _ in range(90): a = g.uniform(0, 6.283); r = 1.9*math.sqrt(g.random()); s.L.append((172+g.uniform(0, 16), V((ARVORE[0]+r*math.cos(a), ARVORE[1]-.3+r*math.sin(a), g.uniform(2.6, 4.2))), V((0, 0, 0)), g.random(4)))
        n = len(s.L); s.base = np.array([(0, -.050, 0), (.024, -.008, .007), (.016, .030, .004), (0, .052, 0), (-.016, .030, .004), (-.024, -.008, .007)])*1.15; s.o = malha('voa', [(i*.01, 0, -9-j*.01) for i in range(n) for j in range(6)], [tuple(range(i*6, i*6+6)) for i in range(n)], cores[0]); [s.o.data.materials.append(c) for c in cores[1:]]; s.o.data.polygons.foreach_set('material_index', [i % len(cores) for i in range(n)])
        s.f0 = np.array([x[0] for x in s.L], float); s.p = np.array([tuple(x[1]) for x in s.L]); s.v = np.array([tuple(x[2]) for x in s.L]); s.q = np.array([x[3] for x in s.L]); s.sob = s.v[:, 2] > 0
    def pose(s, t):
        d = t-s.f0; ok = (d >= 0) & (d <= 95); d = np.maximum(d, 0); k = (1-.93**d)/.07; q = s.q; z = s.p[:, 2]+s.v[:, 2]*k*1.25-(.021+.012*q[:, 0])*np.where(s.sob, np.maximum(0, d-5), d*1.1); bal = np.minimum(1, d/10)*.10
        x = s.p[:, 0]+s.v[:, 0]*k+bal*np.sin(d*.23+q[:, 1]*6); y = s.p[:, 1]+s.v[:, 1]*k+bal*np.sin(d*.19+q[:, 2]*6); ch = np.array([Luta.chao(a, b) for a, b in zip(x, y)])+.035; no = z > .01
        a = np.where(no, d*.21*(1+q[:, 1])+q[:, 0]*6, .1*q[:, 0]); b = np.where(no, d*.17*(1+q[:, 2]), .1*q[:, 1]); c = np.where(no, d*.11, 0)+q[:, 3]*6; B = s.base[None].repeat(len(d), 0)
        def gira(B, w, i, j): C, S_ = np.cos(w)[:, None], np.sin(w)[:, None]; u, v = B[..., i].copy(), B[..., j].copy(); B[..., i] = u*C-v*S_; B[..., j] = u*S_+v*C
        gira(B, a, 1, 2); gira(B, b, 2, 0); gira(B, c, 0, 1); B += np.stack([x, y, ch+np.maximum(z, 0)], 1)[:, None]; B[~ok] = (0, 0, -9); s.o.data.vertices.foreach_set('co', B.astype(np.float32).ravel()); s.o.data.update()
def junta_estatico():
    """floresta parada em poucas malhas: o Blender administra dezenas de objetos, não milhares"""
    import collections; G = collections.defaultdict(list); vl = bpy.context.view_layer
    for x in bpy.context.scene.objects:
        if x.type == 'MESH' and not x.modifiers and not x.parent and not x.animation_data and x.data.users == 1 and x.name.startswith(('tronco', 'copa', 'ramos', 'cipo', 'galho', 'muda', 'samam', 'casca', 'monte')): G[x.name.split('.')[0], x.visible_shadow].append(x)
    for L in G.values():
        if len(L) < 2: continue
        with bpy.context.temp_override(active_object=L[0], object=L[0], selected_objects=L, selected_editable_objects=L): bpy.ops.object.join()
    print('objetos', len(bpy.context.scene.objects), flush=True)
def monta_floresta(o, cam, n):
    import floresta as fl, ambiente as amb, cenarios as ce, cena_mundo as CM
    h0 = fl.altura; fl.altura = lambda x, y: h0(x, y)*suave((math.hypot(x, y-1)-6)/4)   # clareira plana, chão ondula longe
    P = [cam(f)[0] for f in range(0, n, 2)]+[cam(f, i)[0] for i in range(4) for f in range(0, n, 3) if cam.tomada(f) == i]
    def livre(x, y, r): return all(math.hypot(x-c.x, y-c.y) > r+.55 for c in P) and not (abs(y) < .75+r and abs(x) < 6.2) and not (-.8-r < x < 1.3+r and -1.6 < y < ARVORE[1]+1.1)
    finos = [(R*math.cos(math.radians(a)), R*math.sin(math.radians(a)), r) for a, R, r in ((-152, 1.75, .045), (-116, 6.2, .13), (-126, 7.6, .16))]; finos = [q for q in finos if abs(q[1]) > .55]
    fora = [(x, y, r) for x, y, r in ((-3.4, -1.15, .13), (3.7, 1.7, .30), (-3.9, 2.4, .34), (3.9, -2.9, .32), (-4.3, -3.2, .30), (1.2, -4.6, .34), (-1.6, 5.4, .30), (2.6, 5.6, .34)) if livre(x, y, r-.25) or abs(y) == 1.15 or abs(y) == 1.35]
    fl.montar_volta([ARVORE]+finos+fora, livre, n=105, dentro=4.6, folhas_n=52000); amb.VENTO.clear(); amb.clima('tarde', o, 9.); CM.ceu_do_mundo('tarde'); 
    for x in list(bpy.context.scene.objects):
        if x.name.startswith('bruma'): bpy.data.objects.remove(x)
    import collections; c0 = collections.Counter((x.name.split('.')[0], bool(x.modifiers), bool(x.parent)) for x in bpy.context.scene.objects); print(c0.most_common(12)); junta_estatico()
    return CM, [ce.liso_('voa%d' % i, c) for i, c in enumerate(('#d98a34', '#c0642a', '#e0b046', '#a8482a', '#93a03c'))], ce.malha
if __name__ == '__main__':
    modo, D, a, b, ps = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6]); LG = int(sys.argv[6]) if len(sys.argv) > 6 else 360; AM = int(sys.argv[7]) if len(sys.argv) > 7 else 5; os.makedirs(D, exist_ok=True); T = linha_do_tempo(); t0 = time.time(); l = coreografa(); print('contatos', contatos(l), 'quadros', len(T), flush=True); cam = Camera(l, T); b = min(b, len(T))
    if modo == 'conta': sys.exit()
    if modo == 'pontos': # onde cada mão, pé e contato cai na tela, para o acabamento
        import json
        def tela(w, f): c, al, le, gi = cam(f, cam.tomada(int(f))); q = ((al-c).to_track_quat('-Z', 'Y'))@Euler((0, 0, gi)).to_quaternion(); v = q.inverted()@(V(w)-c); d = -v.z; e = le/24/max(d, .05); return [.5*9/16+v.x*e, .5-v.y*e, d]   # unidade = altura da tela
        def membro(q, t, m): p = l.pose(q, t); return V(p['pos'])+Rz(p['giro'])@(V(p[m])+(V((0, 0, .05)) if m[0] == 'p' else V((0, 0, 0))))
        PT = [dict(t=T[f], tom=cam.tomada(f), **{q.nome+'_'+m: [tela(membro(q, T[max(0, f-j)] if cam.tomada(max(0, f-j)) == cam.tomada(f) else T[f], m), f) for j in range(6)] for q in l.L for m in ('maoE', 'maoD', 'peE', 'peD')}, **{q.nome+'_cab': tela(l.junta(q, l.pose(q, T[f]), 'cabeca'), f) for q in l.L}) for f in range(len(T))]
        CT = []
        for (t, forca), (q, m) in zip(GOLPES, (('lia', 'maoD'), ('lia', 'maoE'), ('lia', 'maoD'), ('lia', 'maoE'), ('teo', 'maoD'), ('teo', 'maoE'), ('teo', 'peD'), ('lia', 'maoE'), ('lia', 'maoD'), ('lia', 'maoD'), ('lia', 'peD'), ('teo', 'costas'))):
            f = next(i for i, x in enumerate(T) if x >= t-.01); L_ = l.L[0 if q == 'lia' else 1]; w = V((ARVORE[0], ARVORE[1]-ARVORE[2], 1.25)) if m == 'costas' else membro(L_, t, m); CT.append(dict(f=f, forca=forca, m=m, p=[tela(w, k) for k in range(f, min(f+12, len(T)))]))
        json.dump(dict(quadros=PT, contatos=CT), open(D+'/pontos.json', 'w')); sys.exit()
    import modelo2 as M2, json; from movimento import Mola, Dedos; limpar(); sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; cd = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cd); sc.collection.objects.link(o); sc.camera = o; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24; cd.clip_start = .03; cd.clip_end = 200; o.rotation_mode = 'QUATERNION'; r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = LG, LG*16//9; sc.view_settings.view_transform = 'Standard'; k = sc.cycles; k.samples = AM; k.transparent_max_bounces = 16; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('NUCLEOS', 1)); r.use_persistent_data = True; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; fo = None
    if modo == 'rascunho':
        w.node_tree.nodes['Background'].inputs[0].default_value = srgb('#5a6684'); bpy.ops.mesh.primitive_plane_add(size=30); ch = No('chaot'); x = ch.n('ShaderNodeTexChecker', {'Scale': 60., 1: srgb('#7d86a0'), 2: srgb('#69728c')}).outputs[0]; bpy.context.object.data.materials.append(ch.fim(ch.n('ShaderNodeEmission', {0: x}).outputs[0])); k.use_denoising = False; k.max_bounces = 0; P = [M2.lia(), M2.teo_cidade()]
    else:
        CM, cores, malha = monta_floresta(o, cam, len(T)); fo = Folhas(l, malha, cores); P = [M2.lia(), M2.teo_cidade()]; [setattr(x, 'default_value', srgb('#f2d6bc')) for x in M.LZ.values()]; CM.liga_na_luz(.62, .24); k.use_denoising = True; k.max_bounces = 2; k.diffuse_bounces = 1; k.glossy_bounces = 1; k.sample_clamp_indirect = 3.; r.use_motion_blur = os.environ.get('BORRA', '1') == '1'; r.motion_blur_shutter = .30
    LZ = []; P = P
    for cor in ('#58c8ff', '#ff8a2c'): # a luz do poder que nasce na mão pinta chão, tronco e sombra
        x = bpy.data.lights.new('mao', 'POINT'); x.color = srgb(cor)[:3]; x.energy = 0; x.shadow_soft_size = .06; q = bpy.data.objects.new('mao', x); sc.collection.objects.link(q); LZ.append(q)
    print('monta', round(time.time()-t0), flush=True); r.fps = 30; r.filepath = D+'/#####'; r.use_overwrite = False; r.use_placeholder = False; LEN = {}; ro = None
    mo = [Mola(), Mola()]; de = [Dedos(), Dedos()]; ant = [None, None]; TQ = []
    for f in range(len(T)): # tudo que tem memória (pano, dedos) roda antes, desde o quadro 0
        Q = [l.pose(q, T[f]) for q in l.L]
        for i, q in enumerate(Q): v = V(q['pos'])-ant[i] if ant[i] else V((0, 0, 0)); ant[i] = V(q['pos']); q['pano'] = mo[i].passo((Rz(q['giro']).transposed()@v)*.8); Q[i] = de[i].passo(q, f, f == 0)
        TQ.append(Q)
    for f in range(a, b): # câmera e corpo com três pontos por quadro: borrão certo, sem borrar o corte
        for q in (f-.2, f, f+.2):
            c, al, le, gi = cam(q, cam.tomada(f)); R = ((al-c).to_track_quat('-Z', 'Y')@Euler((0, 0, gi)).to_quaternion()); R = -R if ro and ro.dot(R) < 0 else R; ro = R; o.location = c; o.rotation_quaternion = R; o.keyframe_insert('location', frame=q); o.keyframe_insert('rotation_quaternion', frame=q); LEN[f] = le
            for i, p in enumerate(P): d = q-f; w = l.pose(l.L[i], lim(T[f]+d*(T[min(f+1, len(T)-1)]-T[max(0, f-1)])/2, 0, FIM)); p.raiz.location = w['pos']; p.raiz.rotation_euler = (0, 0, w['giro']); p.raiz.keyframe_insert('location', frame=q); p.raiz.keyframe_insert('rotation_euler', frame=q)
    feito = [None]
    def poe(sc_, *_):
        f = sc_.frame_current
        if sc_.frame_subframe > 1e-4 or feito[0] == f or not 0 <= f < len(T): return
        feito[0] = f; Q = TQ[f]; cd.lens = LEN.get(f, 24)
        for p, q in zip(P, Q): p.pose(**q)
        if fo:
            fo.pose(T[f])
            for i, (x, m) in enumerate(zip(LZ, ('maoD', 'maoE'))): kk = suave((T[f]-226-i*3)/10); x.data.energy = (26, 34)[i]*kk*(.75+.25*math.sin(f*(2.9, 1.3)[i])+.2*math.sin(f*(5.1, 2.2)[i])); q = Q[i]; x.location = V(q['pos'])+Rz(q['giro'])@(V(q[m])+V((0, -.06, .10)))
    bpy.app.handlers.frame_change_pre.append(poe); bpy.app.handlers.render_write.append(lambda s_, *_: print('QUADRO', s_.frame_current, round(time.time()-t0), flush=True))
    sc.frame_start, sc.frame_end, sc.frame_step = a, b-1, ps; bpy.ops.render.render(animation=True)
