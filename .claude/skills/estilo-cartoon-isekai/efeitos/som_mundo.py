"""SOM DO FILME 'dentro do mundo': o ambiente de cada lugar e um passo em cada toque do pé, no piso certo.
python som_mundo.py saida.wav lugar1:quadros:inicio ...   (os toques saem da mesma conta que move os pés em cena_mundo.py)"""
import os, sys, math; A = os.path.dirname(os.path.abspath(__file__)); src = open(A+'/som_luta.py').read(); exec(src[:src.index('poe(0, ru(13')]); am = open(A+'/som_ambientes.py').read(); L = [(a, int(b), int(c)) for a, b, c in (x.split(':') for x in sys.argv[2:])]
tot = sum(n for _, n, _ in L); o = np.zeros((int(R*tot/30)+R, 2)); final = o; corpo = am[am.index('L = sys.argv[2:]'):am.index('for d, v in ((3300')]
VEL, PASSO = .037, .51; PISO = dict(pantano='madeira', cidade='molhado', deserto='areia', neve='neve', vulcao='pedra', gruta='pedra', abandonada='asfalto', reino='pedra')
def passo(p):
    t = T(.22)
    if p == 'madeira': return som(125-40*t/.22)*np.exp(-t*26)*.9+ru(.22, 300, 1600)*np.exp(-t*60)*.6+som(340+0*t)*np.exp(-t*45)*.3
    if p == 'molhado': return ru(.22, 700, 6000)*np.exp(-t*20)*.7+ru(.22, 90, 400)*np.exp(-t*40)*.8
    if p == 'areia': return ru(.22, 500, 3500)*np.sin(np.pi*np.minimum(1, t/.16))**2*.55
    if p == 'neve': return ru(.22, 900, 5000)*(g.random(len(t)) > .55)*np.sin(np.pi*np.minimum(1, t/.18))*.9
    if p == 'pedra': return ru(.22, 200, 2600)*np.exp(-t*48)+som(180+0*t)*np.exp(-t*50)*.5
    return ru(.22, 150, 1800)*np.exp(-t*42)+ru(.22, 2500, 7000)*np.exp(-t*30)*.18
def andado(f, para): # igual a cena_mundo.andado
    if not para: return VEL*f
    r = PASSO*2*(max(1, round(((para-13)*VEL)/(2*PASSO)-.30))+.30); fr = 26*VEL/2; s = VEL*f; return s if r-s > fr else r-fr*max(0, 1-(s-(r-fr))/(2*fr))**2
q0 = 0; av = sys.argv
for lugar, dura, _ in L:
    k = math.ceil(dura/90); sys.argv = ['x', 'x']+[lugar]*k; exec(corpo.replace('[poe(q+8+j*3', 'i or [poe(q+8+j*3').replace('i and poe(q-7', '0 and poe(q-7'), globals()); cama_ = o; n, q = lugar, dura; o = np.zeros((int(R*q/30)+R, 2))   # o trecho acima usa n e q para outra coisa
    para = dict(abandonada=218, reino=96).get(n, 0); ant = None
    for f2 in range(q*4):
        f = f2/4; c = math.floor(andado(f, para)/PASSO)
        if ant is not None and c != ant: poe(f, passo(PISO[n]), .42, .18*(-1)**c)
        ant = c
    if n == 'abandonada': [poe(120+j*3+g.uniform(0, 2), ru(.07, 500, 2500)*np.sin(np.pi*T(.07)/.07), .22, -.3+j*.05) for j in range(14)]
    m = int(R*q/30); x = cama_[:m]*.8; x = np.pad(x, ((0, m-len(x)), (0, 0)))+o[:m]; r = int(.03*R); x[:r] *= np.linspace(0, 1, r)[:, None]; x[-r:] *= np.linspace(1, 0, r)[:, None]; s0 = int(R*q0/30); final[s0:s0+m] += x; q0 += q
o = final[:int(R*tot/30)]
for d, v in ((3300, .12), (6200, .07)): e = np.zeros_like(o); e[d:] = o[:-d]; o = o+e*v
o = np.tanh(o*1.25)*.88; o[-int(.5*R):] *= np.linspace(1, 0, int(.5*R))[:, None]
w = wave.open(av[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((o*32767).astype('<i2').tobytes()); w.close(); print('som', tot/30, 's')
