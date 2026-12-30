"""PROVA DE MOVIMENTO: a Nina entra andando com a vassoura no ombro, varre as folhas, o dragão espirra atrás dela e desfaz tudo. Cada parte do corpo tem os próprios desenhos."""
from pecas_cel import *; from desenho import *
P0 = V((-.42, 1.6, 0)); G0 = 38.; COMP = Vassoura.COMP
def loc(x, y, z=0.): return P0+Rz(G0*G)@V((x, y, 0))+V((0, 0, z))
def vas(bx, by, bz, tx, ty, tz): b = loc(bx, by, bz); d = (loc(tx, ty, tz)-b).normalized(); return b, b+d*COMP
def nina_mov(h):
    F = Folha(h, lugar=(-1.95, 1.6, 0), giro=90.); T = 15; C0 = 3; L_ = .40; n = 4
    # --- pernas: calcanhar encosta no quadro C; a ponta de trás solta 3 quadros depois
    cont = [C0+T*i for i in range(n)]; x0 = -1.95; pe = {'E': [((x0-.20+.0, 1.6-.078), 78.)], 'D': [((x0+.20, 1.6+.078), 102.)]}; x = x0+.20
    for i, c_ in enumerate(cont): c = 'ED'[i % 2]; x += L_; pe[c].append((c_-T-1.5, c_+3.5, (x, 1.6+(-.078 if c == 'E' else .078)), 78. if c == 'E' else 102., .075))
    f = cont[-1]; ex, dx = pe['E'][-1][2][0], pe['D'][-1][2][0]   # último passo: junta e vira para a câmera
    a = loc(-.19, -.07); b = loc(.18, .09); pe['E'].append((f+2, f+17, (a.x, a.y), G0-16, .07)); pe['D'].append((f+13, f+27, (b.x, b.y), G0+24, .06)); F.pes('E', *pe['E']); F.pes('D', *pe['D'])
    F.col('lugar', (C0-T, (x0, 1.6, 0)), *[(c_, (x0+L_*(i+1), 1.6, 0), 'l' if i else 'c') for i, c_ in enumerate(cont[:-1])], (cont[-1], (x0+L_*(n-.25), 1.6, 0), 'c'), (f+20, tuple(P0), 'd')); F.col('giro', (f-2, 90.), (f+10, 66.), (f+22, G0, 's'))
    q, t, cb, bE = [], [], [], []
    for i, c_ in enumerate([C0-T]+cont): # 5 desenhos por passo: encosta, afunda, passa, sobe, encosta
        s = 1 if (i-1) % 2 == 0 else -1   # 1 = pé esquerdo na frente
        lat = -s*.016; q += [(c_, (0, 0, -.018)), (c_+3, (lat*.8, 0, -.034)), (c_+7.5, (lat, 0, -.004)), (c_+11, (lat*.6, 0, .004))]
        t += [(c_, (4, 0, -9*s)), (c_+3, (6.5, 2.2*s, -7*s)), (c_+7.5, (4.5, 1.6*s, 0)), (c_+11, (3.5, 0, 6*s))]; cb += [(c_+1, (2, 0, 0)), (c_+5, (6, 1.5*s, 0)), (c_+10, (1, 1*s, 0))]
        bE += [(c_, (-26*s, 9, 6, 20-10*s)), (c_+2, (-29*s, 9, 6, 16-6*s)), (c_+8, (0, 10, 8, 22)), (c_+13, (23*s, 9, 8, 26+10*s))]
    keep = lambda K, lim_: [k for k in K if k[0] < lim_]
    # parada: o corpo passa um pouco do pé, volta e assenta
    q = keep(q, f+4)+[(f+7, (.010, 0, -.030)), (f+14, (-.012, 0, -.006)), (f+20, (.006, 0, -.022)), (f+27, (0, 0, -.012))]; t = keep(t, f+4)+[(f+8, (7, 0, 4)), (f+16, (1, 0, -4)), (f+25, (3, 0, 0))]; cb = keep(cb, f+2)+[(f+6, (4, 0, -14)), (f+16, (1, 0, -8)), (f+24, (5, 0, 0))]
    S = f+22   # a vassoura sai do ombro
    q += [(S+9, (0, 0, .004)), (S+17, (0, 0, -.040), 'ca'), (S+22, (0, 0, -.026))]; t += [(S+8, (-5, 0, 10)), (S+16, (17, 0, -9)), (S+22, (18, 0, -14))]; cb += [(S+9, (-3, 0, 6)), (S+18, (15, 0, -8)), (S+24, (12, 0, -12))]
    bE = keep(bE, f+3)+[(f+9, (18, 10, 8, 26)), (f+17, (-6, 10, 8, 16)), (f+25, (6, 10, 8, 20)), (S+5, (2, 13, 8, 24)), (S+11, (-9, 17, 8, 20), 's'), (S+16, (26, 12, 26, 44), 'c')]   # a mão livre abre para trás enquanto a vassoura sobe e só então vem buscar o cabo
    # três varridas: carrega, encosta, arrasta, passa do ponto, volta pelo ar
    W = [('corpo', (.205, .480, .730), (.125, -.310, .098))]; va = [(-20, 'corpo', *W[0][1:]), (S, 'corpo', *W[0][1:], 'c'), (S+4, 'corpo', (.215, .450, .790), (.13, -.325, .115), 's')]
    m = lambda q, b, t, md: (q, 'mundo', *vas(*b, *t), md)   # t = por onde o cabo passa, perto da mão de cima
    va += [m(S+10, (.10, -.36, 1.90), (.14, -.30, .70), 'c'), m(S+14, (.02, -1.30, 1.34), (.12, -.40, .96), 'c'), m(S+19.8, (-.16, -.74, .0), (.08, -.34, 1.03), 'ca')]; V0 = S+24; va += [m(V0-3, (-.17, -.73, .0), (.08, -.34, 1.03), 's')]
    d = 28; fim = V0+2*d
    for i in range(2): # cada varrida é um pouco diferente da outra
        b = V0+i*d; e = 1.+.10*i; va += [m(b+6, (-.47*e, -.40, .09), (.07, -.29, 1.02), 's'), m(b+9, (-.49*e, -.43, .0), (.07, -.29, 1.02), 'a'), m(b+13, (-.06, -.76, .0), (.08, -.36, 1.05), 'c'), m(b+17, (.50*e, -.68, .0), (.02, -.40, 1.05), 'c'), m(b+21, (.68*e, -.54, .17), (-.02, -.37, 1.05), 'd'), m(b+28, (-.02, -.70, .20), (.10, -.36, 1.05), 's')]
        q += [(b+7, (-.075, .010, -.065)), (b+13, (-.005, -.020, -.085)), (b+19, (.075, .0, -.055)), (b+27, (.0, 0, -.040))]; t += [(b+6, (21, -5, -24)), (b+12, (25, -1, -3)), (b+18, (21, 7, 32)), (b+27, (15, 0, 0))]; cb += [(b+8, (19, 3, -26)), (b+14, (24, 0, 2)), (b+21, (19, -3, 27)), (b+29, (17, 0, 0))]
    F.V0, F.fim, F.S = V0, fim, S; E_ = fim+24   # E_ = o espirro
    va += [m(fim+7, (-.43, -.42, .06), (.07, -.29, 1.02), 's'), m(fim+20, (-.42, -.43, .03), (.07, -.29, 1.02), 's'), m(E_+5, (-.22, -.80, .0), (.06, -.44, 1.0), 'c'), m(E_+12, (-.20, -.80, .0), (.06, -.44, 1.0), 'd'), m(E_+26, (-.12, -.72, .0), (.10, -.32, 1.05), 's')]
    q += [(fim+8, (-.066, 0, -.055)), (E_-1, (-.060, 0, -.050)), (E_+4, (.0, -.060, -.095), 'sc'), (E_+9, (0, -.066, -.105), 'd'), (E_+16, (0, -.050, -.085), 's'), (E_+30, (0, 0, -.018), 's')]; t += [(fim+7, (18, -4, -21)), (E_-1, (14, -3, -18)), (E_+4, (30, 0, -6), 'sc'), (E_+8, (34, 0, -3), 'd'), (E_+16, (28, 0, 0), 's'), (E_+31, (3, 0, 0), 's')]
    cb += [(fim+8, (15, 2, -18)), (E_-10, (10, 0, -12)), (E_-1, (7, 4, -9)), (E_+5, (27, 0, -4), 'sc'), (E_+10, (30, 0, 0), 'd'), (E_+18, (24, 0, 0), 's'), (E_+33, (2, 0, 0), 's'), (E_+40, (2, 0, 0)), (E_+51, (3, 0, -G0+2), 's')]
    F.col('quad', *q).col('tronco', *t).col('cab', *cb).col('brE', *bE).vara(*va, pela_mao=[(S, S+19, 1.02)]); F.prende('D', -40, 9999, [(S+2, 1.00), (S+16, 1.04)]); F.prende('E', S+21, 9999, .74, folga=6)
    F.col('brD', (0, (34, 6, 20, 96)), (S+4, (40, 8, 20, 98)), (S+10, (84, 10, 24, 60)), (S+17, (38, 8, 55, 82), 'c')); F.col('brE', (S+21, (40, 4, 34, 46)), (V0+6, (36, 14, 20, 34)), (V0+16, (52, -14, 40, 40)), (V0+27, (44, 0, 40, 40)), (V0+33, (36, 14, 20, 34)), (V0+43, (52, -14, 40, 40)), (fim+6, (36, 12, 24, 36)))
    F.col('deE', (0, 'solta'), (C0+6, .42), (C0+14, .22), (C0+22, .42), (C0+30, .22), (f+10, .5), (S+4, .32), (S+11, .22), (S+16, 'aberta'), (S+19, .25), (S+22, 'cabo')); F.col('deD', (0, 'cabo')); F.col('vento', (E_+1, (0, 0, 0)), (E_+4, (-.045, -.15, .035), 'a'), (E_+7, (-.05, -.165, .045), 'd'), (E_+13, (-.04, -.13, .03)), (E_+28, (0, 0, 0), 's')); F.pisca(24, S+13, fim+2, E_+53)
    F.E = E_; F.N = E_+70; b_ = dict(boca='traco', sono=.45); F.rosto((-99, b_), (S+6, dict(boca='traco', sono=.25, sobr=.25)), (V0, dict(boca='traco', sono=.40, py=-.6)), (fim+9, dict(boca='traco', sono=.05, px=.9, sobry=.5)), (E_-4, dict(boca='o', sono=0., px=1., sobry=.8, olho=1.12)), (E_+1, dict(boca='dentes', modo='pisca', sobr=.7)), (E_+16, dict(boca='traco', sono=.35, py=-.5)), (E_+44, dict(boca='traco', sono=.50, sobr=.15)))
    return F
