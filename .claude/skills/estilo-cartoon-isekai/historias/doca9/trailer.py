"""python trailer.py <pasta> <a> <b> [passo] [largura] [amostras]: TRAILER de 20 s (600 quadros) do episódio 1. Mesma cidade e mesmo elenco dos quadros.py, agora com câmera e corpos em movimento.
Saída: <pasta>/NNN.exr (cor, profundidade, quem é personagem) e pontos_*.json (poderes, câmera de cada quadro). acaba.py desenha os poderes e o borrão; trailer_monta.py põe os textos e o som."""
import sys, os, time, json, math; PA, QA, QB = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); PASSO = int(sys.argv[4]) if len(sys.argv) > 4 else 1; LG = int(sys.argv[5]) if len(sys.argv) > 5 else 432; AMO = int(sys.argv[6]) if len(sys.argv) > 6 else 6
sys.argv = ['quadros.py', PA, '1', 'rapido']; T_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quadros.py')).read(); exec(compile(T_[:T_.index("print('mundo'")], 'quadros', 'exec'), globals())
CENAS = [('abertura', 0, 102), ('fecha', 102, 156), ('cabo', 156, 210), ('mercado', 210, 258), ('sirene', 258, 306), ('etiqueta', 306, 351), ('conferente', 351, 390), ('onibus', 390, 426), ('corre', 426, 465), ('maos', 465, 501), ('rasga', 501, 540), ('chapa', 540, 563)]   # 563 a 600: título, só no trailer_monta.py
r.use_persistent_data = True; r.resolution_x, r.resolution_y = LG, LG*16//9; sc.cycles.samples = AMO; sc.view_layers[0].use_pass_object_index = True; sc.cycles.max_bounces = 2; sc.cycles.diffuse_bounces = 1; sc.cycles.glossy_bounces = 1
for i, h in enumerate((teo, lia, mag, con), 1): [setattr(o, 'pass_index', i) for o in h.raiz.children_recursive]
e = lambda t, a, b: suave(lim((t-a)/(b-a))); v3 = lambda a, b, u: V(a).lerp(V(b), u); sen = lambda t, w, k=1., fase=0.: k*math.sin(t*w+fase)
def treme(f, k): return V((math.sin(f*2.13)+.6*math.sin(f*3.71+1), math.sin(f*2.57+2)*.5, math.sin(f*2.91+4)+.6*math.sin(f*4.3)))*k
def pisca(f, base=1.): return .12 if f % 71 in (30, 31, 32) else base
def fogo_(f, k=1.): return k*(.86+.14*math.sin(f*1.7)+.10*math.sin(f*2.9+1))
G_ = {}; VEL = {}; EXTRA = {}
def abertura(t, f, novo):
    if novo: q1(); G_['l'] = list(LUZQ)
    u = e(t, .15, 3.5); a = e(t, .45, .85); fg = a*fogo_(f)
    mira(v3((-.66, -28.1, 64.86), (.12, -33.3, 66.0), u), v3((-1.80, -25.75, 64.42), (-.42, -22.5, 62.65), u), mix(21, 19, u), mix(-.02, .03, u), '#c4d4e8', (-.9, -.1, .2), .62)
    em(teo, (-1.02, -25.9, 63.), -PI/2-.25, maoDw=tuple(v3((-1.30, -25.62, 63.95), (-1.50, -25.58, 64.32), a)), maoEw=(-1.32, -26.35, 63.9), dedosD=MA['aberta'] if a > .5 else MA['solta'], peE=(-.12, .05, 0), peD=(.12, -.08, 0), cabeca=-.05+sen(t, 1.6, .03), quadril=(0, 0, .885+sen(t, 2.4, .004)), pano=(.12+sen(t, 3.1, .03), .05, .03+sen(t, 4.3, .015)))
    G_['l'][1].data.energy = 34*fg; ef('buraco', (PX, HY, HZ), .6, V((1, .28, -.42))); h = tuple(mao(teo, 'D')); G_['l'][1].location = V(h)+V((0, 0, .12)); a > .05 and ef('fogo', h, .13*fg)
def fecha(t, f, novo):
    if novo: q2(); G_['l'] = list(LUZQ)
    u = e(t, 0, 1.9); a = e(t, .45, .95); fg = e(t, .60, .95)*fogo_(f)*(1+.5*e(t, 1.1, 1.7))
    mira(v3((-.30, -28.45, 64.95), (-.75, -27.55, 64.72), u), v3((-1.97, -25.86, 64.46), (-2.0, -25.78, 64.48), u), 16.6, mix(-.05, .02, u), '#b4c8e0', (-.8, .1, .3), .52)
    em(teo, (-1.42, -25.05, 62.98), -PI/2+.42, maoDw=tuple(v3((-1.55, -25.55, 63.92), (-1.98, -25.42, 64.50), a)), dedosD=MA['solta'] if a < .4 else MA['cinco'], cotD=(.7, .6, -1), maoEw=(-1.30, -25.40, 63.95), queixo=.02, cabeca=mix(.20, -.02, e(t, .25, .7)), olhar=.10, rosto=dict(boca='traco', sobr=.3, sobry=mix(.8, .2, a), px=-.5, olho=.12 if .36 < t < .46 else 1.), quadril=(0, 0, .885+sen(t, 2.4, .004)), pano=(sen(t, 3., .03), .03, 0))
    h = tuple(mao(teo, 'D')); G_['l'][1].data.energy = 13*fg; G_['l'][1].location = V(h)+V((0, 0, .12)); ef('brilho_buraco', (PX, HY, HZ), .55); fg > .04 and ef('fogo', h, .10*fg)
def cabo(t, f, novo):
    if novo:
        q3(); h = mao(teo, 'D'); o = [x for x in LUZQ if x.name.startswith('cabo_teo')][0]; LUZQ.remove(o); bpy.data.objects.remove(o); v = V((6., 38, -24)).normalized(); b = B(); d9.cabo(b, h-v*60+V((0, 0, .10)), h+v*60+V((0, 0, .10)), 0, .028, 3, 'ferro', 2.); LUZQ.append(b.obj('cabo_teo')); b = B(); b.rolo('chapa', V((-.05, 0, .11)), V((.05, 0, .11)), .10, 14, 1.4); b.caixa('ferro', V((-.02, -.02, -.02)), V((.02, .02, .10)), 1.6); o = b.obj('roldana'); LUZQ.append(o); G_.update(v=v, rol=o, l=list(LUZQ), h=h-V((10.6, -1.6, 14.6)))
    v = G_['v']; w = lambda q: V((10.6, -1.6, 14.6))+v*(-10+13.5*q); P = w(t); u = e(t, 0, 1.8); de = P+v3((-1.5, -4.9, 2.9), (-.62, -3.3, 1.5), u)+treme(f, .012); mira(de, P+v3((1.6, 9.6, -3.2), (1.9, 9.6, -4.4), u), 18, mix(-.24, .04, u), '#ffe0c0', (.3, .3, .8), .74); b_ = sen(t, 5.2, .10); c_ = sen(t, 3.7, .08, 1)
    em(teo, tuple(P), PI-1.05, maoD=(.10, .02, 1.80), cotD=(1, .2, .2), dedosD=MA['punho'], maoE=(-.52+b_*.4, .10, 1.12+c_), dedosE=MA['aberta'], inclina=-.18+b_*.5, quadril=(0, 0, .885), peE=(-.14, .30+b_, .20), peD=(.16, .10-b_, .34+c_*.4), bicoE=.7, bicoD=.7, olhar=-.85, queixo=-.05, rosto=dict(boca='riso', sobry=.5, olho=1.1, px=-.6), pano=(sen(t, 13., .03), .34+sen(t, 17., .05), .16+sen(t, 11., .04)))
    h = mao(teo, 'D'); G_['rol'].location = h; k = [x for x in LUZQ if x.type == 'LIGHT']; k[0].location = h+V((0, -.3, .4)); k[1].location = P+V((2.9, 4.6, .4)); ef('faisca', tuple(h+V((0, 0, .2))), 1.); ef('riscos', .9); VEL[1] = tuple(w(t+1/30)-P)
def mercado(t, f, novo):
    if novo: q4(); G_['l'] = [x for x in LUZQ if x.type == 'LIGHT']; G_['ima'] = [x for x in LUZQ if x.name.startswith('ima')][0]
    u = e(t, -.3, 1.8); a = e(t, .10, .38); on = 0. if t < .36 else fogo_(f, 1.)*(1.8 if t < .46 else 1.); an = mix(-.62, .30, u); R_ = mix(5.0, 4.3, u); mira((X0+.35+R_*math.sin(an), Y0-.6-R_*math.cos(an), mix(1.1, 1.5, u)), (X0+.28, Y0-.4, 1.62), 21, .02, '#f4d2ae', (-.6, .5, .5))
    em(lia, (X0+.55, Y0-.95, 0), -.25, maoDw=tuple(v3((X0+.80, Y0-1.30, 1.10), (X0+1.05, Y0-.98, 1.52), a)), cotD=(.8, .5, -.6), dedosD=MA['aberta'], abreD=.8, maoE=(-.155, -.105, .895), dedosE=.45, cotE=(-1, .15, .1), olhar=mix(-.55, .15, e(t, .6, .9)), cabeca=.08+sen(t, 2., .03), rosto=dict(boca='sorriso', sobr=-.5, sobry=.1, px=mix(-1., .3, e(t, .6, .85))), quadril=(0, 0, .885+sen(t, 3., .004)))
    em(teo, (X0-.55, Y0-.75, 0), .35, maoE=(-.34+sen(t, 7., .03), -.30, 1.40+sen(t, 5., .04)), dedosE=MA['aberta'], maoD=(.16, .05, 1.62), cotD=(1, .2, .3), dedosD=.5, peE=(-.16, .05, 0), peD=(.14, -.10, 0), cabeca=-.10+sen(t, 2.6, .05), olhar=.45, rosto=dict(boca='riso' if t > .4 else 'o', sobry=.6, px=.9), quadril=(0, 0, .885+sen(t, 3.4, .005, 1)))
    k = e(t, .15, 1.1); em(mag, (X0-.42, Y0+3.2, 0), .15, maoE=(-.40, -.20, mix(1.1, 1.66, k)), maoD=(.40, -.25, mix(1.1, 1.64, k)), dedosE=MA['aberta'], dedosD=MA['aberta'], rosto=dict(boca='traco')); G_['ima'].location.z = mix(-.95, .10, k)+sen(t, 4., .03)
    a_ = mao(lia, 'D'); G_['l'][0].data.energy = 30*on; G_['l'][0].location = a_+V((0, -.15, 0))
    if on: ef('raio', tuple(a_), (X0+1.20, Y0-.62, 1.72), 9.); ef('raio', tuple(a_), (X0+1.45, Y0-.62, 1.92), 6.)
    ef('vapor', (X0-2.6, Y0+4.5, 1.2), 1.1); ef('vapor', (X0+3., Y0+1.4, 1.2), .9); z = G_['ima'].location.z; k > .1 and (ef('ima', (X0-.80, Y0+3.1, mix(1.15, 1.7, k)), (X0-.1, Y0+3.1, 2.7+z)), ef('ima', (X0-.02, Y0+3.1, mix(1.15, 1.68, k)), (X0-.9, Y0+3.1, 2.5+z)))
def sirene(t, f, novo):
    if novo: q6(); G_['m'] = [o for o in GR['desce'] if o.type == 'MESH']; G_['r'] = [(o, o.data.energy) for o in GR['desce'] if o.type == 'LIGHT']
    u = e(t, 0, 1.5); mira(V((-1.5, -15.2, .85))+V((0, .9*u, 0))+treme(f, .006), v3((-.2, 3.6, 4.6), (.15, 3.6, 12.4), e(t, .05, 1.0)), 17, -.03, '#e08a78', (.2, -.2, .9), .5); fa = t*7.5; [setattr(o, 'location', (0, 0, mix(3.2, -2.6, t/1.6))) for o in G_['m']]
    for i, (o, en) in enumerate(G_['r']): o.data.energy = en*(.35+.95*max(0., math.sin(fa+i*1.3))**2)
    em(teo, (-.62, -9.4, 0), PI-.12, queixo=mix(-.1, -.45, u), maoE=(-.26, -.02, .84), maoD=(.25, -.02, .84), pano=(.05+sen(t, 4, .02), .08, .02)); em(lia, (.42, -9.0, 0), PI+.18, queixo=mix(-.15, -.45, u), maoD=tuple(v3((.27, -.05, .84), (.34, -.32, 1.70), e(t, .35, .75))), cotD=(1, .1, -.3), dedosD=MA['aponta'], maoE=(-.25, -.02, .84)); mag.raiz.location = LONGE
    [ef('sirene', p, RO, fa+i) for i, p in enumerate(((0, -6, 29.5), (8, 28.4, 28.2), (-8, 28.4, 28.2)))]
def etiqueta_(t, f, novo):
    if novo: q7()
    u = e(t, -.2, 1.45); mira(v3((.55, -5.1, 1.30), (.17, -.35, 1.98), u), v3((.10, 3., 1.75), (.18, 2.75, 1.96), u), 23, mix(.04, 0, u), '#f0cba4', (.3, .3, .7)); an = 5.2*math.exp(-t*3.4)*math.cos(t*3.1); Mx = Matrix.Translation((.18, 2.75, 0))@Matrix.Rotation(an, 4, 'Z')@Matrix.Translation((-.18, -2.75, 0)); [setattr(o, 'matrix_world', Mx) for o in GR['etiq']]
    em(teo, (-.60, .30, 0), PI-.42, queixo=-.10, maoE=(-.26, -.04, .86), maoD=tuple(v3((.27, -.10, .90), (.27, -.30, 1.20), u)), dedosD=MA['solta'], pano=(.02, .04+sen(t, 3, .02), 0), rosto=SUSTO); em(lia, (.98, .10, 0), PI+.62, queixo=-.08, maoE=tuple(v3((-.24, -.06, .90), (-.12, -.22, 1.40), e(t, .3, .7))), dedosE=MA['aberta'], olhar=.3, rosto=SUSTO)
def conferente(t, f, novo):
    if novo: q8(); G_['l'] = list(LUZQ)
    u = e(t, -.1, .95); mira(V((.0, -3.95, .95))+V((0, .35*e(t, 0, 1.3), 0))+treme(f, .006*u), v3((.10, 2., 1.45), (.10, 2., 2.02), u), 20, mix(.03, -.06, u), '#e4b49c', (-.6, .4, .3), .5)
    con.pose((.12, mix(4.4, 3.05, u), .14), .04, mix(1.55, 3.45, u), mix(1.25, .62, u), .12+sen(t, 6., .03), maoE=tuple(v3((-1.30, -1.3, 1.5), (-1.18, -.62, 2.86), e(t, 0, .7))), maoD=tuple(v3((.55, -.8, .9), (.66, -1.05, 2.36), e(t, .3, .95))), alvo=(mix(.2, -.62, e(t, .6, 1.)), -1, -.42), cabeca=(-.10, mix(-.75, -.45, u), 0), abre=.5, agarra=mix(.95, .55, u))
    s_ = e(t, .30, .55); em(teo, (-.62, -.35, 0), mix(-.1, .22, s_), maoE=tuple(v3((-.27, -.05, .86), (-.34, -.26, 1.25), s_)), maoD=tuple(v3((.27, -.05, .86), (.26, -.32, 1.30), s_)), dedosE=MA['aberta'], dedosD=MA['aberta'], inclina=-.08*s_, rosto=dict(MEDO, px=1.) if t > .36 else dict(SUSTO, px=mix(0, 1, e(t, .1, .3))), olhar=.35*s_, peE=(-.18, -.10, 0), peD=(.14, .12, 0)); em(lia, (.72, -.75, 0), mix(-.3, -.75, s_), maoE=tuple(v3((-.27, -.05, .88), (-.42, -.22, 1.12), s_)), dedosE=MA['aberta'], maoD=(.24, -.10, 1.0), dedosD=MA['punho'], rosto=dict(BRAVO, px=-.8), olhar=-.35, inclina=-.04)
    bpy.context.view_layer.update(); on = e(t, .55, .68); G_['l'][0].location = con.boca+V((0, -.4, 0)); G_['l'][0].data.energy = 130*on; on > .3 and ef('laser', tuple(con.boca), tuple(con.mira), 2.6)
def onibus(t, f, novo):
    if novo: q9(); G_['l'] = list(LUZQ)
    s_ = e(t, 0, .55); j = lim((t-.62)/.50); j = j*j; tr = e(t, .58, .80); mira(V((-.95, -10.6, .72))+V((.5*t, .5*t, .1*t))+treme(f, .006+.03*j), v3((-.10, 2.2, 3.1), (.25, 2.2, 3.5), s_)-V((0, 0, 1.0*j)), 19, .07-.09*j, '#e0c4d0', (.5, .1, .6), .58)
    up = lambda a, b, c: tuple(v3(v3(a, b, s_), c, tr)); em(mag, (-1.45, -5.6, 0), PI-.35, maoE=up((-.34, -.36, .95), (-.46, -.18, 1.72), (-.20, -.52, 1.22)), maoD=up((.34, -.36, .95), (.42, -.26, 1.74), (.20, -.55, 1.20)), cotE=(-1, .2, -.2), cotD=(1, .2, -.2), dedosE=MA['garra'], dedosD=MA['garra'] if tr < .5 else MA['aberta'], peE=(-.26, .16, 0), peD=(.24, -.20, 0), quadril=(0, mix(.04, -.05, tr), mix(.80, .86, s_)-.05*tr), inclina=mix(-.05, .24, tr), torce=.12, queixo=-.25, pano=(0, .1+.1*tr, 0))
    con.pose((1.15, 1.9, 0), -.25, 3.4, .2+.25*j, .0, maoE=tuple(v3((-1.0, -.7, 2.0), (-1.0, -.9, 3.1), tr)), maoD=(.7, -1.0, 1.9), alvo=(-.35, -1, mix(-.1, .45, tr)))
    bus.location = v3(v3((-.6, 3.4, 2.2), (.35, 1.6, 5.25), s_), (1.1, .2, 1.9), j); bus.rotation_euler = (mix(.02, .30, s_)-.5*j, mix(-.05, -.42, s_)+.7*j, mix(.55, .85, s_)+.5*j); pecas.location = V((.4, 1.6, mix(-2.2, 1.2, s_)))+V((.5, -1.2, -1.4))*j; pecas.rotation_euler = (0, 0, .5*t); a, c = mao(mag, 'E'), mao(mag, 'D'); bpy.context.view_layer.update(); w = bus.matrix_world; [ef('arco', tuple(o), tuple(w@V(p)), 5.) for o, p in ((c, (-1.2, 0, .1)), (a, (-3.9, .4, .6)), (c, (2.6, 0, .1)))]; G_['l'][0].location = a.lerp(c, .5)+V((0, .3, .2)); G_['l'][1].location = w@V((0, -1.6, -.4)); G_['l'][0].data.energy = 40*fogo_(f); G_['l'][1].data.energy = 620*fogo_(f)*(1+j); ef('laser', tuple(con.boca), tuple(con.mira), 2.2); EXTRA.update(impacto=int(f-32)) if f >= 32 else None
def corre_(t, f, novo):
    if novo: q11(); G_['l'] = list(LUZQ)
    Z = 27.42; y = lambda i: 4.6-.185*(f+i); yl = y(0); ct = lambda i: yl-3.75-.15*sen(t, 3.)
    mira(V((.30+sen(t, 2.4, .25), ct(0), 28.95+sen(t, 5., .05)))+treme(f, .022), (-.02, yl+5.4, 28.2), 18, .09+sen(t, 3.1, .05), '#e6bfa6', (-.5, .5, .5), .55); p = corre(f+6.4, dict(BRAVO, boca='grito'), camera=.05); em(lia, (-.50, yl, Z), .06, **{**{k: v for k, v in p.items() if k not in ('pos', 'giro')}, 'pano': (0, .16+sen(t, 14, .04), .06)}); p = corre(f+2.2, MEDO, camera=-.55 if t < .75 else .1); em(teo, (.50, yl+1.0, Z), -.05, **{**{k: v for k, v in p.items() if k not in ('pos', 'giro')}, 'pano': (sen(t, 9, .05), .30+sen(t, 15, .05), .16+sen(t, 12, .03))})
    ps = sen(t, 9.); con.pose((-.10+.12*ps, yl+6.1-1.3*t, Z-.35+.10*abs(ps)), .02+.10*ps, 3.4, .85, .1*ps, maoE=(-1.55, -1.7-.5*ps, 2.05+.3*ps), maoD=(1.35, -1.6+.5*ps, 2.35-.3*ps), alvo=(-.2+.2*ps, -1, -.12), cabeca=(-.05, -.6, 0), abre=.5, agarra=.7); bpy.context.view_layer.update(); ef('laser', tuple(con.boca), tuple(con.mira), 3.); mt, ml = mao(teo, 'E'), mao(lia, 'D'); ef('fogo', tuple(mt), .08*fogo_(f)); ef('raio_mao', tuple(ml), .10); ef('riscos', .8)
    for o, w in zip(G_['l'], (con.boca+V((0, -.5, 0)), ml, mt, V((.2, yl-2.1, 30.4)))): o.location = w
    VEL[1] = VEL[2] = VEL[4] = (0, -.185, 0)
def maos(t, f, novo):
    if novo: q12(); G_['l'] = list(LUZQ)
    Z = 27.42; k = e(t, .0, .30); g_ = e(t, .28, 1.15); u = e(t, -.1, 1.25); m = V((0, -5.05, 29.02)); an = mix(-.85, .10, u); R_ = mix(4.3, 3.3, u); mira((R_*math.sin(an), -5.05-R_*math.cos(an), mix(28.2, 28.6, u)), (-.02, -4.9, mix(28.85, 29.05, u)), 25, mix(.08, -.05, u), '#f0cfae', (.1, .35, .8), .56); s_ = .30*(1-k); d = .02*g_*math.sin(f*2.4)
    em(lia, (-.46, -5.0, Z), .42, maoDw=(m[0]-.045-s_, m[1]-.05*s_, m[2]-.10-s_*.8+d), cotD=(.4, .5, -1), dedosD=(.5, .7, .8, .8, .3) if k > .8 else MA['aberta'], palmaD=1.2, maoE=(-.40, -.10, .98), dedosE=MA['punho'], rosto=dict(BRAVO, px=.7), olhar=.25, peE=(-.14, .10, 0), peD=(.12, -.06, 0), queixo=-.05, pano=(0, .05+.10*g_, .03)); em(teo, (.46, -5.0, Z), -.42, maoEw=(m[0]+.045+s_, m[1]-.05*s_, m[2]-.10-s_*.8+d), cotE=(-.4, .5, -1), dedosE=(.5, .7, .8, .8, .3) if k > .8 else MA['aberta'], palmaE=-1.2, maoD=(.40, -.10, .98), dedosD=MA['punho'], rosto=dict(BRAVO, px=-.7), olhar=-.25, peE=(-.12, -.06, 0), peD=(.14, .10, 0), queixo=-.05, pano=(.10+sen(t, 13, .04)*g_, .12+.14*g_, .10+.06*g_))
    con.pose((.0, mix(2.6, .3, u), Z), .0, 3.5, .30, .0, maoE=(-1.25, -1.0, 2.95), maoD=(1.15, -1.0, 2.75), alvo=(-.45, -1, -.5), cabeca=(0, -.30, 0), abre=.55, agarra=.55); fk = fogo_(f)
    if k > .9: ef('uniao', tuple(m), .05+.26*g_)
    else: ef('fogo', tuple(mao(teo, 'E')), .07); ef('raio_mao', tuple(mao(lia, 'D')), .08)
    for o, en in zip(G_['l'], (26, 90, 34, 40, 40)): o.data.energy = en*(1 if en == 90 else (.35+1.5*g_)*fk)
def rasga(t, f, novo):
    if novo: q13(); G_['l'] = list(LUZQ)
    Z = 27.42; b = e(t, .0, .16); h = max(0., t-.17); ab = e(h, 0, .95); sh = (.03 if t < .17 else .07*math.exp(-h*2.4)+.012)
    mira(V((.30, -1.55, 28.9))+V((0, -.7*e(t, .2, 1.3), .1*t))+treme(f, sh), v3((-.9, -13., 33.4), (-.9, -13., 34.6), e(t, 0, .5)), 14, .04+sen(f, 1.9, .02*sh*14), '#e8d8d0', (-.1, -.5, .6), .5); re = .10*math.exp(-t*5)
    em(lia, (.42, -5.35+re, Z), -.30, maoEw=(.05, -5.85+re*.6, 28.98+sen(f, 2.7, .01)), maoD=(.42, .10, 1.05), queixo=-.45, dedosD=MA['aberta'], peE=(-.20, .16, 0), peD=(.16, -.14, 0), quadril=(0, .04, .84), inclina=.12, pano=(0, .10, .04)); em(teo, (-.42, -5.30+re, Z), .30, maoDw=(-.05, -5.85+re*.6, 28.98+sen(f, 2.7, .01)), maoE=(-.42, .10, 1.05), queixo=-.45, dedosE=MA['aberta'], peE=(-.16, -.14, 0), peD=(.20, .16, 0), quadril=(0, .04, .84), inclina=.12, pano=(sen(t, 15, .05), .30+sen(t, 18, .05), .16))
    a0, b0 = V((0, -5.95, 29.05)), V((PX, HY-1.5, HZ)); ef('feixe', tuple(a0), tuple(a0.lerp(b0, max(.06, b))), 30*fogo_(f, 1.)*(1-.55*e(t, .9, 1.3))); G_['l'][0].data.energy = 42000*(.15+1.3*ab)*(t > .15); G_['l'][1].data.energy = 260*fogo_(f); G_['l'][2].data.energy = 9000*(t > .15)
    if t > .165: ef('rasgo', tuple(b0), 1.2+7.5*ab+9.*e(h, .55, 1.15)**2, h*30)
    q = f-5; EXTRA.update(impacto=q) if 0 <= q < 3 else None; EXTRA.update(clarao=e(t, .95, 1.27)) if t > .95 else None
def chapa(t, f, novo):
    if novo: q16(); [setattr(o, 'hide_render', True) for o in GR['parede'] if o.name.startswith('luz_buraco')]; G_['l'] = list(LUZQ)
    k = lim(t/.62); mira((PX-.90, HY-.02, HZ+.06), (PX+1, HY+.0, HZ+.02), 11.5, .0, '#f0c4a0', (.2, .2, -.6), .62); em(teo, (PX+.80, HY-.12, 62.98), -PI/2, maoDw=(PX+.34, HY-.46, HZ+.02+sen(t, 5, .02)), dedosD=MA['cinco'], cotD=(1, .5, -.6), maoEw=(PX+.25, HY+.36, HZ-.24), dedosE=.5, queixo=.04, rosto=dict(boca='traco', sobr=.4, sobry=.3, olho=1.)); ef('fogo', (PX+.32, HY-.46, HZ+.10), .08*fogo_(f)); G_['l'][0].data.energy = 9*fogo_(f); EXTRA.update(chapa=mix(-.05, 1.06, k**1.5), clarao=1-e(t, 0, .16))
FN = dict(abertura=abertura, fecha=fecha, cabo=cabo, mercado=mercado, sirene=sirene, etiqueta=etiqueta_, conferente=conferente, onibus=onibus, corre=corre_, maos=maos, rasga=rasga, chapa=chapa)
def converte():
    s_ = []
    for x in EF:
        q = [x[0]]
        for i, y in enumerate(x[1:]):
            if isinstance(y, V): q.append(ponto(y) if not (x[0] in ('buraco', 'laser') and i in (1, 2)) else ponto(x[1]+y.normalized()*(x[3] if x[0] == 'laser' else 6.)))
            else: q.append(y)
        s_.append(q)
    return s_
print('mundo', round(time.time()-t0), flush=True); J = {}; atual = None; arq = f'{PA}/pontos_{QA}_{os.getpid()}.json'; so = [x for x in os.environ.get('CENAS', '').split(',') if x]
for c, a, b in CENAS:
    if so and c not in so: continue
    for f in range(a, b):
        if not QA <= f < QB or (f-QA) % PASSO or os.path.exists(f'{PA}/{f:03d}.exr'): continue
        t1 = time.time(); EF.clear(); VEL.clear(); EXTRA.clear(); novo = atual != c; atual = c; sc.frame_set(f); FN[c]((f-a)/30, f-a, novo); EF_ = list(EF)
        if novo: EF.clear(); VEL.clear(); EXTRA.clear(); FN[c]((f-a)/30, f-a, False)
        bpy.context.view_layer.update(); W_ = cam.matrix_world.inverted(); J[f] = dict(lente=cam.data.lens/24, e=converte(), hora=time.time(), f=f, sem=a+1, cena=c, cam=[list(x) for x in W_][:3], vel={str(k): v for k, v in VEL.items()}, **EXTRA); r.filepath = f'{PA}/{f:03d}.exr'; bpy.ops.render.render(write_still=True); json.dump(J, open(arq+'.t', 'w')); os.replace(arq+'.t', arq); print('quadro', f, c, round(time.time()-t1, 1), flush=True)
