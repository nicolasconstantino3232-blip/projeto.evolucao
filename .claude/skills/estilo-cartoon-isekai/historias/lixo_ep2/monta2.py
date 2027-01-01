"""MONTA O EPISÓDIO 2: python monta2.py <pasta dos quadros> <som.wav|-> <saida.mp4> [cortes]   |   python monta2.py foto <pasta> <saida.jpg> cena:q,q ...
Em cima de cada quadro 3D: neve, clarões, letreiros, medidor de gelo, votação e legenda. Os pontos vêm do pNNNN.json da câmera."""
import sys, os, json, math, subprocess; _d = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [_d, os.path.join(_d, '..', 'lixo_cel')]
import numpy as np, cv2; import tela as TL, falas2 as FL, dublagem as DB; from tela import Tela, W, H, lim, sua, larg, hx; from prova_monta import grito; from abre_monta import pop, etiqueta; import parte4 as P4; cv2.setNumThreads(1)
_fo = TL.fonte; TL.fonte = lambda t, *g, **k: _fo(max(1, t), *g, **k) # letra que ainda está nascendo tem tamanho 0
N_ = dict(FL.CORTES); _, FALA, FIM_ = DB.monta(FL.FALAS); _fc = lambda t: next((FL.INI[c]+n)/30 for c, n in FL.CORTES if t*30 < FL.INI[c]+n); LEG = [(p[0][1]-.05, min(b, _fc(p[0][1])), p) for p, b in zip(FALA, FIM_)]; MEM = os.environ.get('MEM', '/tmp/claude-0/s/638701535923/scratchpad/e2/mem'); AZ, LA = '#7fd4ff', '#ff9a3c'
class Cam:
    """ponto do mundo → tela 1440x2560 (x, y, pixels por metro)"""
    def __init__(s, pa, c): s.pa, s.c, s.C = pa, c, {}
    def q(s, f):
        if f not in s.C: s.C[f] = json.load(open(f'{s.pa}/{s.c}/p{f:04d}.json'))
        return s.C[f]
    def v(s, f, n): return s.q(f)['p'][n]
    def p(s, f, n):
        d = s.q(f); w = d['p'][n] if isinstance(n, str) else n; m = np.array(d['m'])@np.array([*w, 1.]); z = max(.05, -m[2]); k = d['k']*H/z; return W/2+m[0]*k, H/2-m[1]*k, k
def neve(T, f, n=46, forca=1., dx=-300, sem=1):
    g = np.random.default_rng(sem)
    for i in range(n): r = g.uniform(3, 10)*(1+.8*(i % 9 == 0)); v = 180+r*44*forca; x = (g.uniform(0, W)+dx*forca*f/30*(r/8)) % (W+80)-40; y = (g.uniform(0, H)+v*f/30) % (H+60)-30; T.bola(x+14*math.sin(f*.1+i), y, r, '#ffffff', .85)
def clarao(im, k, cor='#ffffff'): return im*(1-k)+hx(cor)*k
def medidor(T, f, v, a=1., y=330):
    """quanto do guarda já virou gelo: é o relógio da história"""
    if a <= .02: return
    x, w, h = 720, 430, 46; al = v > .8; tr = 7*math.sin(f*2.1) if al else 0; T.caixa(x-w-18+tr, y-h-18, x+w+18+tr, y+h+18, 42, '#12142a', .90*a, '#ff5a5a' if al else AZ, 6); q = max(.04, lim(v)); T.caixa(x-w+tr, y-h, x-w+2*w*q+tr, y+h, 30, '#ff6a7a' if al else '#58c4ff', a); T.caixa(x-w+14+tr, y-h+8, x-w+2*w*q-14+tr, y-h+24, 8, '#ffd0d4' if al else '#dff6ff', .8*a) if 2*w*q > 60 else None; T.texto(x+tr, y-4, f'GUARDA {int(v*100)}% GELO', 66, '#ffffff', a, cont=8)
def raios(T, f, x, y, cor, n=14, a=.35, r=2400, r0=150):
    for i in range(n): b = f*.014+i*6.283/n; c = .09+.05*math.sin(i*2.3+f*.1); T.poli([(x+math.cos(b)*r0, y+math.sin(b)*r0), (x+math.cos(b-c)*r, y+math.sin(b-c)*r), (x+math.cos(b+c)*r, y+math.sin(b+c)*r)], cor, a)
def brilho4(T, x, y, r, a=1.): [T.risco((x-dx*r, y-dy*r), (x+dx*r, y+dy*r), r*.24, '#ffffff', a) for dx, dy in ((1, 0), (-1, 0), (0, 1.4), (0, -1.4))]
def ferias_hud(T, seg, a=1., fim=False, pulo=0.):
    t = f'00:0{int(seg)}'; x, y = 360, 300; e = 1+.25*pulo; T.caixa(x-300*e, y-92*e, x+300*e, y+92*e, 46, '#a01c34' if fim else '#12142a', .90*a, '#ffd257', 7); T.texto(x-250*e, y-4, 'FÉRIAS', 84*e, '#ffdc62', a, 'lm', cont=6); T.texto(x+150*e, y-4, t, 110*e, '#ffffff', a, cont=6)
# ---------- desenho por cena: fx(T, f, C) antes do texto; devolve (clarão, cor) se houver
def fx_ferias(T, f, C):
    ferias_hud(T, min(6, (f+4)/30), sua((f-4)/6)); g = np.random.default_rng(5)
    for i in range(7): t = (f+i*13) % 46; x, y = g.uniform(80, 1360), g.uniform(330, 1000); t < 14 and brilho4(T, x, y, 62*math.sin(math.pi*t/14))
def fx_sal(T, f, C):
    F = 90+f; fim = F >= 182; ferias_hud(T, min(6, (F+4)/30), min(1, (134-f)/5), fim, math.exp(-max(0, F-182)/5) if fim else 0)
    if 14 <= f < 80: grito(T, 'TSSS', 1040+5*math.sin(f*2.3), 1060, 120*pop(f-14), 6, min(1, (80-f)/8), ('#ffffff', '#a8dcff'))
def fx_ontem(T, f, C): etiqueta(T, 720, 300, 'ONTEM', 110*pop(f-2), '#ffdc62', a=sua((f-2)/4)); t = f-26; 0 <= t and grito(T, 'LIMPO!', 1010, 620, 170*pop(t), 8, min(1, (62-t)/8), ('#ffffff', '#ffd257'))
def fx_praia(T, f, C):
    t = f-26
    if 0 <= t < 20: grito(T, 'PLOFT', 1010, 1180, 170*pop(t), 7, min(1, (20-t)/6), ('#ffffff', '#ffe08a')); T.poeira(*C.p(f, (0, -.3, .05))[:2], t/30, 10, 90, 2, ('#c89a5a', '#e4c084', '#fbe6b8'), .7)
def fx_castelo(T, f, C):
    if f < 62: etiqueta(T, 720, 300, 'ONTEM', 110, '#ffdc62'); t = f-34; t >= 0 and grito(T, 'FECHADA', 720, 1560, 190*pop(t), -7, 1, ('#ffffff', '#ff8a7a')); return
    t = f-76
    if 0 <= t < 30: grito(T, 'CRAAAC!', 720+16*math.sin(t*2.1)*math.exp(-t/9), 480, 250*pop(t), -6, min(1, (30-t)/7), ('#ffffff', '#8adcff')); 2 < t < 12 and T.velocidade(f, *C.p(f, 'cast')[:2], n=26, a=.6, livre=760)
    return (.85*math.exp(-t/2.2), '#e8f8ff') if 0 <= t < 9 else None
def fx_essa(T, f, C): t = f-60; t >= 0 and T.bicho(720, 300, 41, 'Gigante de Gelo', 1., sua(t/6)*min(1, (126-f)/5))
def fx_pe(T, f, C):
    neve(T, f); t = f-60; x, y, k = C.p(f, 'soco'); v = C.v(f, 'nivel')[0]/1.5
    if 0 <= t < 24: grito(T, 'TUUM!', 800+16*math.sin(t*2.3)*math.exp(-t/7), 520, 290*pop(t), -5, min(1, (24-t)/6), ('#ffffff', '#8adcff')); t < 3 and T.estrela(x, y, 300-60*t, f, cor='#ffffff', fora='#8adcff'); T.faiscas(x, y, t/30, 22, 1.2, 3, ('#ffffff', '#bfeaff', '#6ab8f4')); t < 10 and T.velocidade(f, x, y, n=22, a=.55, livre=560)
    t = f-78; 0 <= t < 22 and grito(T, 'CREC!', 1060, 1500, 190*pop(t), 8, min(1, (22-t)/6), ('#ffffff', '#8adcff')); medidor(T, f, v, sua((f-92)/8))
    return (.8 if f < 62 else .3, '#ffffff') if 60 <= f < 63 else None
def fx_asas(T, f, C):
    neve(T, f, sem=2); x, y, k = C.p(f, 'peito'); t = f-46
    if t >= 0: T.claro(x, y, 900, '#5ab4ff', .55*math.exp(-t/16)+.12); t < 14 and T.velocidade(f, x, y, n=30, a=.7*(1-t/14), livre=640); t < 2 and T.estrela(x, y, 560, f, 12, '#ffffff', '#8adcff'); T.faiscas(x, y, t/30, 26, 1.5, 5, ('#ffffff', '#bfeaff', '#5ab0ff'), .2)
    t = f-18
    if t >= 0: e = pop(t)*sua(t/3); T.caixa(720-560*e, 285-130*e, 720+560*e, 285+130*e, 50, '#12142a', .92, '#ffd257', 8); T.texto(720, 236, 'VOCÊS ESCOLHERAM', 88*e, '#ffffff', cont=5); w = 120*e*(1+.25*math.exp(-max(0, f-58)/5)*(f >= 58)); T.texto(720, 336, 'ASAS' if f >= 50 else '. . .', w, '#8adcff', cont=6)
    return (.75*math.exp(-(f-46)/1.8), '#eaf8ff') if 46 <= f < 54 else None
def fx_voo(T, f, C):
    neve(T, f, 60, 1.3, sem=3); x, y, k = C.p(f, 'nina'); 30 < f < 62 and T.velocidade(f, 720, 1200, n=14, a=.35, livre=900)
    for i, (q, dx, dy) in enumerate(((72, -430, 150), (88, 440, 60), (104, -400, 330), (118, 420, 300))): t = f-q; 0 <= t < 18 and grito(T, 'crec', lim(x+dx, 200, 1240), y+dy, 120*pop(t), (-9, 8)[i % 2], min(1, (18-t)/5), ('#ffffff', '#8adcff'))
    t = f-210
    if t >= 0: X, Y, K = C.p(f, 'chao'); grito(T, 'TUM!', 800+14*math.sin(t*2.3), 560, 300*pop(t), -6, 1, ('#ffffff', '#8adcff')); t < 3 and T.estrela(X, Y, 340-60*t, f, cor='#ffffff', fora='#8adcff')
    198 <= f < 210 and T.velocidade(f, 720, 1400, n=30, a=.7, livre=620); medidor(T, f, C.v(f, 'nivel')[0]/1.5, 1., 2150)
    return (.7, '#ffffff') if f == 210 else None
def fx_heroi(T, f, C):
    neve(T, f, sem=4); x, y, k = C.p(f, 'valente'); t = f-12
    if 0 <= t < 32: [brilho4(T, x+a, y+b, 90*math.sin(math.pi*lim((t-c)/16))) for a, b, c in ((-250, -160, 0), (270, -60, 6), (-180, 330, 12)) if 0 < t-c < 16]
    t = f-46; 0 <= t < 24 and grito(T, 'ÊÊÊÊ!', 560, 560, 180*pop(t), 7, min(1, (24-t)/6), ('#ffffff', '#ffd257')); t = f-73
    if 0 <= t < 26: grito(T, 'SLAP!', 760+14*math.sin(t*2.3)*math.exp(-t/7), 520, 300*pop(t), -6, min(1, (26-t)/6), ('#ffffff', '#ff9ab0')); X, Y, K = C.p(f, 'cola'); t < 11 and T.faiscas(X, Y, t/30, 18, 1., 6, ('#ffffff', '#bfeaff', '#ff9ab0'))
    return (.7, '#ffffff') if f in (73, 74) else None
def fx_perto(T, f, C): neve(T, f, 30, 1., sem=5); medidor(T, f, C.v(f, 'nivel')[0]/1.5 if f < 78 else .92, 1. if f < 78 else 0.)
def fx_maos(T, f, C):
    k = lim((f-56)/8)*(1-lim((f-92)/5)); x, y, e = C.p(f, 'meio'); k > 0 and T.claro(x, y, 800, '#bfeaff', .35*k); t = f-58; 0 <= t < 30 and grito(T, 'GELO', 720, 420, 210*pop(t), 0, min(1, (30-t)/6), ('#ffffff', '#8adcff')); t = f-93
    if t >= 0: grito(T, 'POF!', 720, 420, 250*pop(t), -5, min(1, (30-t)/6) if t < 30 else 0, ('#ffffff', '#ffd257')); t < 3 and T.estrela(x, y, 480-90*t, f, 12, '#ffffff', '#bfeaff'); T.faiscas(x, y, t/30, 24, 1.3, 8, ('#ffffff', '#bfeaff', '#5ab0ff'), .2)
    return (.75, '#ffffff') if f == 93 else None
def fx_sobe(T, f, C):
    neve(T, f, sem=6); x, y, k = C.p(f, 'peito'); t = f-22
    if 0 <= t < 16: [T.faiscas(x+d*k, y-.1*k, t/30, 20, 1.2, 9+i, ('#ffffff', '#bfeaff', '#5ab0ff')) for i, d in enumerate((-.8, .8))]
    12 <= f < 30 and grito(T, 'TSSSS', 1060+6*math.sin(f*2.1), 900, 150, 7, min(1, (30-f)/6), ('#ffffff', '#a8dcff'))
    if f >= 36: T.claro(x, y, 800, '#5ab4ff', .30); raios(T, f, x, y, '#ffffff', 12, .10*lim((f-36)/4)); f >= 62 and T.velocidade(f, x, y+500, n=30, a=.6, livre=760)
    return (.6, '#eaf8ff') if f in (21, 62) else None
def fx_luta(T, f, C):
    neve(T, f, 40, 1.2, sem=7); vi = np.interp(f, (0, 88, 132, 150, 170), (1, 1, .42, .36, 0)); T.bicho(720, 2160, 41, 'Gigante de Gelo', vi, min(1, (192-f)/6)); x, y, k = C.p(f, 'nina')
    for a, tx, X, Y in ((25, 'VUUM', 400, 900), (51, 'VUUM', 1040, 820)): t = f-a; 0 <= t < 16 and (grito(T, tx, X+t*6, Y, 190*pop(t), (-8, 8)[a > 40], min(1, (16-t)/5), ('#ffffff', '#8adcff')), 3 < t < 11 and T.velocidade(f, x, y, n=22, a=.5, livre=620))
    88 <= f < 126 and grito(T, 'TSSSSS', 1040+6*math.sin(f*2.1), 1050, 160*pop(f-88), 6, min(1, (126-f)/8), ('#ffffff', '#a8dcff')); t = f-168
    if t >= 0: X, Y, K = C.p(f, 'chao'); grito(T, 'SPLASH!', 720+14*math.sin(t*2.3)*math.exp(-t/8), 1180, 290*pop(t), -5, min(1, (30-t)/6), ('#ffffff', '#6ac8ff')); t < 3 and T.estrela(X, Y-200, 480, f, 12, '#ffffff', '#8adcff'); T.faiscas(X, Y-100, t/30, 30, 1.6, 12, ('#ffffff', '#bfeaff', '#5ab0ff'))
    return (.8*math.exp(-t/2.), '#eaf8ff') if 0 <= t < 8 else None
def fx_poca(T, f, C):
    if f < 56: t = f-38; 0 <= t < 18 and grito(T, 'glub', 760, 900-t*3, 150*pop(t), 5, min(1, (18-t)/6), ('#ffffff', '#a8dcff'))
    t = f-64; 0 <= t < 26 and [brilho4(T, C.p(f, 'nina')[0]+a, C.p(f, 'nina')[1]+b, 80*math.sin(math.pi*lim((t-c)/14))) for a, b, c in ((330, -200, 0), (-340, 120, 7)) if 0 < t-c < 14]
def fx_luva(T, f, C):
    if f < 54: # borbulha antes de a luva subir: a voz diz que tem uma coisa ali
        x, y, k = C.p(f, [*C.v(f, 'luva')[:2], .0]); u = lim(f/46); g = np.random.default_rng(3)
        for i in range(26):
            t0 = g.uniform(-8, 44); a = (f-t0)/14; dx, dy, R = g.normal(0, .8), g.normal(0, .35), g.uniform(16, 46)
            if 0 < a < 1 and g.random() < .35+.65*t0/44: r = R*(.35+.65*a)*(.7+.6*u); X, Y = x+dx*150, y+dy*110-a*26; T.bola(X, Y, r, '#1f4f9a', .9); T.bola(X, Y, r-5, '#a8e4ff', .95); T.bola(X-r*.3, Y-r*.32, r*.22, '#ffffff', .95)
        [T.aro(x, y, 90+420*((f/20+i*.5) % 1), 6, '#ffffff', .45*u*(1-((f/20+i*.5) % 1)), .42) for i in range(2)]
    if 46 <= f < 108: x, y, k = C.p(f, 'luva'); q = (f-46)/22; [T.aro(x, y, 120+520*((q+i*.5) % 1.5), 7, '#ffffff', .5*(1-((q+i*.5) % 1.5)/1.5), .42) for i in range(3)]; 50 <= f < 66 and brilho4(T, x-60, y-130, 120*math.sin(math.pi*(f-50)/16))
def floco(T, x, y, r, f):
    for i in range(6):
        a = i*math.pi/3+f*.02; u = np.array([math.cos(a), math.sin(a)]); n = np.array([-u[1], u[0]]); c = np.array([x, y])
        for w, cor in ((.20, '#1f4f9a'), (.11, '#ffffff')): P = lambda p, q: T.poli([p+(q-p)*0-np.array([-(q-p)[1], (q-p)[0]])/max(1, np.hypot(*(q-p)))*r*w/2, q-np.array([-(q-p)[1], (q-p)[0]])/max(1, np.hypot(*(q-p)))*r*w/2, q+np.array([-(q-p)[1], (q-p)[0]])/max(1, np.hypot(*(q-p)))*r*w/2, p+np.array([-(q-p)[1], (q-p)[0]])/max(1, np.hypot(*(q-p)))*r*w/2], cor); P(c, c+u*r); [P(c+u*r*.52, c+u*r*.80+s*n*r*.30) for s in (-1, 1)]
def punho(T, x, y, r, f):
    """punho fechado de frente: quatro dedos, polegar e pulso"""
    for c, e in (('#6a1c10', r*.09), ('#ff9a3c', 0)):
        [T.poli([(x+a*r-w*r-e, y+b*r-e), (x+a*r+w*r+e, y+b*r-e), (x+a*r+w*r+e, y+d*r+e), (x+a*r-w*r-e, y+d*r+e)], c) for a, w, b, d in ((0, .66, -.35, .62), (0, .40, .55, 1.05))]; [T.bola(x+(i-1.5)*.35*r, y-.42*r, r*.27+e, c) for i in range(4)]
    [T.bola(x+(i-1.5)*.35*r-r*.05, y-.50*r, r*.13, '#ffe0a0') for i in range(4)]; [T.poli([(x+(i-1)*.35*r-r*.025, y-.45*r), (x+(i-1)*.35*r+r*.025, y-.45*r), (x+(i-1)*.35*r+r*.025, y+.02*r), (x+(i-1)*.35*r-r*.025, y+.02*r)], '#6a1c10') for i in range(3)]; T.bola(x+.05*r, y+.22*r, r*.23, '#6a1c10', 1, r*.60, -.15); T.bola(x+.05*r, y+.20*r, r*.16, '#ffc070', 1, r*.52, -.15)
def poder(T, f, x, y, r, qual):
    cor, c2 = ((AZ, '#1a66c8') if qual == 'gelo' else ('#ffb050', '#c83a1a')); T.claro(x, y, r*3.4, cor, .55); T.aro(x, y, r*(1.34+.05*math.sin(f*.3)), 8, '#ffffff', .8); T.bola(x, y, r*1.18, c2, .92); T.bola(x-r*.1, y-r*.12, r*1.0, cor, .35); (floco if qual == 'gelo' else punho)(T, x, y, r*(.92 if qual == 'gelo' else .72), f); [T.bola(x+math.cos(f*.13+i*1.047)*r*1.52, y+math.sin(f*.13+i*1.047)*r*1.52, 6, '#ffffff', .8) for i in range(6)]
def fx_escolha(T, f, C):
    for m, q, a in (('maoE', 'gelo', 2), ('maoD', 'forca', 6)): x, y, k = C.p(f, m); e = pop(f-a)*sua((f-a)/4); d = {'gelo': 24, 'forca': 50}[q]; ac = math.exp(-max(0, f-d)/10)*(f >= d); r = k*.140*e*(1+.18*ac); x = min(max(x, k*.14*1.5+24), W-k*.14*1.5-24); e > .05 and poder(T, f, x, y-.47*k, r*.92, q)
def tx_escolha(T, f, C): P4.cartao(T, 372, 2010, 'A', 'GELO', '#4ab0ff', sua((f-22)/4)*pop(f-22), f, 'asas', 1.06, lim(1-abs(f-32)/14)+(.5+.5*math.sin(f*.35))*(80 < f)*.5); P4.cartao(T, 1068, 2010, 'B', 'FORÇA', '#ff8a3c', sua((f-48)/4)*pop(f-48), f, 'fogo', 1.06, lim(1-abs(f-58)/14)+(.5-.5*math.sin(f*.35))*(80 < f)*.5)
def quadro(pa, c, f):
    T = Tela(); C = Cam(pa, c); mem = {'ontem': ('limpei', f+4)}.get(c) or (('ladob', f) if c == 'castelo' and f < 62 else None)
    im = cv2.imread(f'{MEM}/{mem[0]}_c{mem[1]:04d}.jpg' if mem else f'{pa}/{c}/r{f:04d}.jpg'); im = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)[..., ::-1]/255
    if not mem: im += (im-cv2.GaussianBlur(im, (0, 0), 2.))*.55
    else: d2 = ((TL.XX/W-.5)**2*1.1+(TL.YY/H-.5)**2)*1.5; v = cv2.resize(np.clip(d2, 0, 1), (W, H))[..., None]; im = im*(1-v*.55)+hx('#ffe6b0')*v*.30; (k_ := lim((f-34)/10)*.45 if c == 'castelo' else 0) and (im := im*(1-k_)+hx('#1a1030')*k_) is None
    r = globals()['fx_'+c](T, f, C); im = T.junta(im); r and (im := clarao(im, r[0], r[1])) is None
    c == 'escolha' and tx_escolha(T, f, C); t = (FL.INI[c]+f)/30; T.legenda([(a, b, P) for a, b, P in LEG], t, 1950 if c != 'escolha' else 1730, 122); im = T.texto_por_cima(im)
    return cv2.resize(im.clip(0, 1), (1080, 1920), interpolation=cv2.INTER_AREA)
def _q(a): return (quadro(*a)[..., ::-1]*255).astype('uint8')
def main():
    from multiprocessing import Pool
    if sys.argv[1] == 'foto':
        L = [(sys.argv[2], a.split(':')[0], int(q)) for a in sys.argv[4:] for q in a.split(':')[1].split(',')]
        with Pool(int(os.environ.get('NUC', 2))) as p: I = p.map(_q, L)
        k = float(os.environ.get('K', .33)); I = [cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) for i in I]; n = min(len(I), int(os.environ.get('COL', 7))); I += [I[0]*0]*(-len(I) % n); cv2.imwrite(sys.argv[3], np.vstack([np.hstack(I[j:j+n]) for j in range(0, len(I), n)])); return
    pa, wav, sai = sys.argv[1:4]; so = sys.argv[4].split(',') if len(sys.argv) > 4 else [c for c, _ in FL.CORTES]; L = [(pa, c, f) for c, n in FL.CORTES if c in so for f in range(n)]
    a = ['-i', wav, '-c:a', 'aac', '-b:a', '192k', '-shortest'] if wav != '-' else []; p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', *a, '-c:v', 'libx264', '-preset', 'medium', '-crf', os.environ.get('CRF', '18'), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sai], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get('NUC', 3))) as P: [p.stdin.write(i.tobytes()) for i in P.imap(_q, L, 4)]
    p.stdin.close(); p.wait(); print('VIDEO', sai, len(L))
if __name__ == '__main__': main()
