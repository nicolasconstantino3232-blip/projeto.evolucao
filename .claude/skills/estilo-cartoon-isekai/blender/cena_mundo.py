"""PERSONAGEM DENTRO DO MUNDO: anda pelos oito cenários em tomadas de cinema, com a câmera em volta dele. Nada de recorte: corpo, carro, poste, poça e céu
estão na mesma cena, então o carro tapa as pernas, o poste passa na frente, a sombra cai no asfalto e a poça reflete.
python cena_mundo.py <lugar> <pasta> <ini> <fim> [passo] [largura] [amostras]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *; import modelo as M, floresta as fl, ambiente as amb, cenarios as ce; from movimento import *; from modelo import pil_img; from PIL import Image
malha = ce.malha   # a dos cenários já grava a cor que os materiais leem
def esferas(*a, **k): o = ce.esferas(*a, **k); q = o.data.color_attributes.new('cor', 'FLOAT_COLOR', 'POINT') if 'cor' not in o.data.color_attributes else o.data.color_attributes['cor']; q.data.foreach_set('color', np.ones(len(o.data.vertices)*4, np.float32)); return o
VEL, PASSO = .037, .51; CARRO = ((-1.02, 4.2, .02), .25); POCA = (-.16, 9.35, .62, .85); chao = lambda x, y: fl.altura(x, y)
# CADA LUGAR: quadros, caminho (x, y), câmera [(quadro, onde, para onde, lente)] com altura contada do chão, olhares, gestos e o que voa no ar. A câmera começa e termina em movimento: o corte cai no meio do gesto, como em filme
def cena(n, caminho, cam, olhar, rosto, gesto=(), ar=(), quem='teo_cidade', piso=None, marca=None, para=None, recebe=.20, emite=.70, s0=0.): return dict(n=n, caminho=caminho, cam=cam, olhar=olhar, rosto=rosto, gesto=gesto, ar=ar, quem=quem, piso=piso, marca=marca, para=para, recebe=recebe, emite=emite, s0=s0)
CENAS = dict(
 abandonada=cena(264, ((.10, .4), (.10, 2.2), (.12, 4.2), (-.16, 6.2), (-.30, 8.0), (-.20, 9.6), (-.05, 11.5)), None, None, None, ar=('cisco', 'folha'), para=218),
 pantano=cena(104, [(.10*math.sin(y*.5)-.02*y, y) for y in np.arange(-3.4, 3.6, .7)], [(0, (-1.45, -5.2, 0.7), (0, 0.35, 1.12), 23), (50, (-1.95, -1.55, 0.62), (0.05, 0.1, 1.12), 22), (104, (-1.7, -0.15, 0.98), (0.1, 0.25, 1.16), 23)], [(0, .1), (24, -.5), (50, -.3), (74, .65), (104, .6)], [(0, dict(boca='traco', olho=1.15, sobry=.7, px=.5)), (60, dict(boca='o', olho=1.2, sobry=.9, px=-.5))], [(0, 60, dict(maoE=(-.46, -.06, 1.02), maoD=(.46, -.06, 1.02), dedosE=.1, dedosD=.1, abreE=.8, abreD=.8)), (68, 200, dict(maoE=(-.24, -.34, 1.24), dedosE=.15, cotE=(-1, .3, -.4)))], piso=lambda x, y: .292),
 cidade=cena(104, ((-.30, .2), (-.28, 2), (-.20, 4), (-.25, 6)), [(0, (1.15, -2.3, 0.45), (0, 0.4, 1.02), 22), (50, (1.5, 1.25, 1.15), (0, 0.1, 1.05), 22), (104, (1.35, 4.95, 1.2), (0, 0.0, 1.12), 21)], [(0, 0), (20, .5), (38, .4), (58, -.6), (104, -.7)], [(0, dict(boca='riso', olho=1.15, sobry=.7, px=-.4)), (54, dict(boca='o', olho=1.2, sobry=.9, px=.4, py=.4))], [(58, 200, dict(maoD=(.32, -.34, 1.20), dedosD=MAO['aberta'], cotD=(.6, .6, -.8), abreD=.8))], ar=('chuva',), recebe=.05, emite=.80),
 deserto=cena(104, ((-.15, -1.4), (-.1, 0), (-.05, 1.6), (-.2, 3.2), (-.3, 5)), [(0, (1.45, -3.9, 0.42), (0, 0.4, 1.02), 23), (52, (2.75, 0.5, 0.95), (0, 0.1, 0.98), 23), (104, (2.0, 3.35, 1.05), (0, 0.0, 1.03), 23)], [(0, 0), (30, .55), (60, .4), (80, -.6), (104, -.7)], [(0, dict(boca='traco', olho=.6, sobr=.4)), (60, dict(boca='o', olho=1.1, sobry=.6, px=-.4))], [(20, 74, dict(maoD=(.12, -.175, 1.60), cotD=(1, .2, .1), punhoD=(1.1, 0), dedosD=.05))], ar=('areia',), marca=('#9a5a30', .004)),
 neve=cena(104, ((-.02, -.6), (0, 1), (.02, 2.6), (.05, 4.2), (.05, 6)), [(0, (-1.25, -3.2, 0.5), (0, 0.4, 1.02), 23), (44, (-1.80, 0.25, 1.1), (0, 0.1, 1.04), 23), (76, (-1.12, 2.45, 1.22), (0, .05, 1.22), 20), (104, (-1.10, 4.35, 1.25), (0, 0.0, 1.22), 20)], [(0, 0), (30, -.4), (60, -.35), (84, .4), (104, .5)], [(0, dict(boca='dentes', olho=.8, sobr=.5, sobry=.3)), (58, dict(boca='o', olho=1.15, sobry=.8, px=-.3))], [(0, 62, dict(maoE=(.02, -.19, 1.12), maoD=(-.02, -.21, 1.05), cotE=(-1, .1, -.6), cotD=(1, .1, -.6), dedosE=.7, dedosD=.7))], ar=('neve',), quem='teo_frio', marca=('#8fb4dc', .012), recebe=.10, emite=.75),
 vulcao=cena(104, ((-.42, -1.6), (-.40, 0), (-.35, 1.4), (-.30, 2.6), (-.35, 4.4)), [(0, (0.15, -4.4, 0.55), (0, 0.4, 1.02), 23), (52, (1.75, -0.25, 0.95), (0, 0.1, 1.02), 22), (104, (1.7, 2.95, 1.15), (0, 0.0, 1.05), 22)], [(0, 0), (26, .45), (52, .3), (74, -.6), (104, -.7)], [(0, dict(boca='dentes', olho=.7, sobr=.8)), (62, dict(boca='grito', olho=1.2, sobry=.8, px=-.4))], [(14, 66, dict(maoE=(.02, -.32, 1.40), cotE=(-1, .2, -.2), palmaE=1.2, dedosE=MAO['aberta'], abreE=.8))], ar=('brasa',), recebe=.05, emite=.80),
 gruta=cena(104, ((-.45, -1.0), (-.50, .4), (-.62, 1.8), (-.62, 3.0), (-.5, 4.6)), [(0, (0.55, -4.0, 0.6), (0, 0.4, 1.02), 23), (52, (1.25, 0.65, 0.95), (0, 0.1, 1.02), 22), (104, (1.05, 3.75, 1.05), (0, 0.0, 1.1), 22)], [(0, .1), (28, -.5), (58, -.4), (72, -.1), (104, -.6)], [(0, dict(boca='o', olho=1.2, sobry=.9, px=.5)), (56, dict(boca='riso', olho=1.2, sobry=.8, px=.4))], [(62, 200, dict(maoD=(.40, -.30, 1.30), cotD=(.8, .3, -.8), dedosD=MAO['um']))], recebe=.05, emite=.80),
 reino=cena(118, [(.18*math.sin(y*1.2), y) for y in np.arange(-3.8, 3., .6)], [(0, (-1.75, -2.1, 1.05), (0.05, 0, 1.02), 24), (52, (-1.55, -4.1, 0.7), (0.1, 0.2, 1.08), 22), (118, (0.75, -3.05, 0.42), (0.15, 1.0, 1.75), 21)], [(0, .2), (30, .45), (70, 0), (118, -.1)], [(0, dict(boca='riso', olho=1.15, sobry=.7, px=-.3)), (80, dict(boca='o', olho=1.2, sobry=.9))], [(72, 300, dict(maoE=(-.50, -.06, 1.36), maoD=(.50, -.06, 1.36), cotE=(-1, .3, -.6), cotD=(1, .3, -.6), dedosE=MAO['aberta'], dedosD=MAO['aberta'], abreE=.9, abreD=.9))], ar=('petala',), para=96))
NOME = 'abandonada'; Z = CENAS[NOME]; CURVA, _c, N = [], [], 0
def usa(nome):
    global NOME, Z, CURVA, _c, N, F_PARA, S_FIM, chao
    NOME, Z = nome, CENAS[nome]; N = Z['n']; CURVA = spline([V((x, y, 0)) for x, y in Z['caminho']], 600); _c = [0.]; chao = Z['piso'] or (lambda x, y: fl.altura(x, y)); F_PARA = Z['para'] or 10**6; S_FIM = PASSO*2*(max(1, round(((F_PARA-13)*VEL)/(2*PASSO)-.30))+.30)
    for a_, b_ in zip(CURVA, CURVA[1:]): _c.append(_c[-1]+(b_-a_).length)
def trilha(s): # ponto e direção depois de andar s metros
    i = int(np.clip(np.searchsorted(_c, s), 1, len(_c)-1)); t = (s-_c[i-1])/max(1e-6, _c[i]-_c[i-1]); p = CURVA[i-1].lerp(CURVA[i], t); j = min(len(CURVA)-1, i+22); k = max(0, i-22); return p, (CURVA[j]-CURVA[k]).normalized()
def andado(f): # anda em velocidade constante e desacelera em um passo e meio
    s = VEL*f; r = S_FIM; q = r-s; fr = 26*VEL/2; return s if q > fr else r-fr*max(0, 1-(s-(r-fr))/(2*fr))**2
def anda(f):
    """o pé de apoio é pregado no MUNDO; quem anda é o corpo. calcanhar toca, sola assenta, ponta empurra"""
    s = andado(f); c, d = trilha(s); te = math.atan2(d.x, -d.y); Rz = Matrix.Rotation(te, 3, 'Z'); Ri = Rz.transposed(); para = suave((f-F_PARA+18)/22); p = dict(PADRAO); u = s/(2*PASSO); base = chao(c.x, c.y); O = V((c.x, c.y, base)); osc = math.cos(4*math.pi*(u-.05)); p['pos'] = tuple(O); p['giro'] = te
    p['quadril'] = (.016*math.sin(2*math.pi*(u-.05))*(1-para), 0, mix(.884-.018*osc, .888, para)); gi = math.cos(2*math.pi*u)*(1-para)
    for cc, l, o in (('E', -1, 0.), ('D', 1, .5)):
        q = u+o; n = math.floor(q); ph = q-n
        def planta(k): a, da = trilha(max(0., (k-o+.30)*2*PASSO)); lado = Matrix.Rotation(math.atan2(da.x, -da.y), 3, 'Z'); w = a+lado@V((l*.068, 0, 0)); w.z = chao(w.x, w.y)+(.02 if NOME == 'abandonada' else 0); return w, math.atan2(da.x, -da.y)
        w0, t0 = planta(n); w1, t1 = planta(n+1); e = 0.
        if ph < .60: # apoio
            w, tt = w0, t0; e = -.34*(1-suave(ph/.10)) if ph < .10 else .72*suave((ph-.40)/.20); e *= (1-para); R1 = Matrix.Rotation(tt, 3, 'Z'); ponta = .125 if e > 0 else -.05; w = w+R1@V((0, -ponta, 0))-R1@Matrix.Rotation(e, 3, 'X')@V((0, -ponta, 0))
        else:
            x = (ph-.60)/.40; y = x*x*(3-2*x)*.55+x*.45; w = w0.lerp(w1, y); tt = mix(t0, t1, y); e = mix(.72, -.34, suave(x*1.25)) if x < .8 else -.34; e *= (1-para); w.z += (.085*math.sin(math.pi*min(1, x*1.04))**1.0+.055*(1-x)*(1-suave((x-.0)/.5)))*(1-para)
            if x < .5: R1 = Matrix.Rotation(tt, 3, 'Z'); ee = .72*(1-para); k = R1@V((0, -.125, 0))-R1@Matrix.Rotation(ee, 3, 'X')@V((0, -.125, 0)); w += k*(1-suave(x*2))
        p['pe'+cc] = tuple(Ri@(w-O)); p['bico'+cc] = e; p['virap'+cc] = tt-te+l*(.10+.12*para)
        b = -l*gi # braço contrário à perna
        A = V((l*(.196+.01*abs(b)), -.035-.21*b, .800+.05*abs(b)+.02*max(0, b))); B = V((l*.205, -.03, .800)); p['mao'+cc] = tuple(A.lerp(B, para)); p['cot'+cc] = (l*.45, 1., -.1); p['dedos'+cc] = MAO['solta']; p['palma'+cc] = -l*.9
    p['torce'] = .13*gi; p['tomba'] = .025*math.sin(2*math.pi*(u-.05))*(1-para); p['inclina'] = .045*(1-para); return p, s, O, Rz
def _k(f, K): # canal por chaves (quadro, valor) com passagem macia
    for (a, x), (b, y) in zip(K, K[1:]):
        if f <= b: return mix(x, y, suave((f-a)/(b-a)))
    return K[-1][1]
RC = Matrix.Translation(CARRO[0])@Matrix.Rotation(CARRO[1], 4, 'Z')
def atua(f):
    """a caminhada mais o que ele faz no lugar: olha as fachadas, passa a mão no carro, vê as aves, para na poça e olha para cima"""
    p, s, O, Rz = anda(f); Ri = Rz.transposed(); y = O.y
    if NOME != 'abandonada':
        q = Z['olhar']; p['olhar'] = _k(f, q); p['queixo'] = .05*math.sin(f*.06)-.16*suave((f-Z['n']*.55)/16); p['cabeca'] = .04*math.sin(f*.05)
        for a, b, g in Z['gesto']:
            k = suave((f-a+7)/14)*(1-suave((f-b+7)/14)) if a > 0 else 1-suave((f-b+7)/14)
            for c, v in g.items():
                if c.startswith('mao'): v = V(v)+V((0, 0, .012*math.sin(f*.45))); p[c] = tuple(V(p[c]).lerp(v, k))
                else: p[c] = mist(p[c], v, k)
        p['rosto'] = [b for a, b in Z['rosto'] if a <= f][-1]; return pisca(p, f, (18, 57, 90)), O
    k = suave((y-2.75)/.40)*(1-suave((y-4.35)/.40)) # mão direita dele no capô e na lateral do carro
    if k > 0: ly = lim(y+.10-CARRO[0][1], -1.30, .45); alvo = RC@V((.585, ly, .80 if ly > -.6 else mix(.70, .80, suave((ly+1.4)/.8)))); w = Ri@(alvo-O); p['maoD'] = tuple(V(p['maoD']).lerp(w, k)); p['punhoD'] = (-.95*k, 0); p['dedosD'] = mist(p['dedosD'], (.10, .06, .10, .16, .1), k); p['abreD'] = .5*k; p['palmaD'] = mix(p['palmaD'], 0, k); p['tomba'] += .05*k; p['cotD'] = (1, .5, .1)
    p['olhar'] = _k(f, [(0, .0), (16, -.45), (44, -.45), (62, .50), (104, .40), (122, -.55), (150, -.62), (172, .10), (204, .0), (264, -.12)]); p['queixo'] = _k(f, [(0, 0), (16, -.12), (44, -.16), (62, .16), (104, .12), (122, -.12), (150, -.34), (172, .16), (212, .20), (228, .14), (246, -.30), (264, -.32)]); p['cabeca'] = .04*math.sin(f*.05)
    if f > 214: m = suave((f-226)/18); p['maoE'] = tuple(V(p['maoE']).lerp(V((-.15, -.105, .90)), m)); p['cotE'] = (-1, .3, .1); p['dedosE'] = mist(MAO['solta'], .5, m)
    p['rosto'] = dict(boca='o', olho=1.1, sobry=.6, px=-.5) if f < 52 else dict(boca='traco', olho=1., px=.5, py=-.3) if f < 112 else dict(boca='riso', olho=1.15, sobry=.8, px=-.5, py=.4) if f < 160 else dict(boca='sorriso', py=-.4) if f < 236 else dict(boca='o', olho=1.2, sobry=.9, py=.5); return pisca(p, f, (20, 58, 118, 168, 232)), O
CAMA = [(0, (1.05, -2.35, .62), (.08, .75, .98), 23), (46, (.10, -.45, 1.02), (.08, 2.3, 1.04), 23), (84, (-1.72, 1.75, 1.22), (.02, 3.75, .98), 23), (112, (-2.18, 4.25, 1.26), (.10, 4.95, .98), 22), (150, (-2.12, 7.0, 1.16), (-.10, 6.45, 1.02), 21), (184, (-2.36, 8.75, 1.08), (-.30, 7.95, 1.00), 21), (222, (-1.62, 7.15, .62), (-.12, 9.3, 1.02), 21), (264, (-.72, 6.75, .34), (.02, 9.6, 1.45), 21)]
def cam(f):
    CAM = Z['cam'] or CAMA; sobe = lambda x, y: max(0, chao(x, y)) if Z['cam'] else 0.
    def ch(i): # curva contínua por todas as chaves (sem parar em nenhuma)
        q = [np.array(k[i], float) if hasattr(k[i], '__len__') else np.array([k[i]], float) for k in CAM]; t = [k[0] for k in CAM]; j = min(len(t)-2, max(0, int(np.searchsorted(t, f, 'right'))-1)); h = t[j+1]-t[j]; m = [(q[min(a+1, len(q)-1)]-q[max(a-1, 0)])/(t[min(a+1, len(q)-1)]-t[max(a-1, 0)]) for a in (j, j+1)]; u = (f-t[j])/h; return (2*u**3-3*u*u+1)*q[j]+(u**3-2*u*u+u)*h*m[0]+(-2*u**3+3*u*u)*q[j+1]+(u**3-u*u)*h*m[1]
    p, a, l = ch(1), ch(2), ch(3); tr = lambda s: np.array([math.sin(f*.061+s)+.5*math.sin(f*.143+2*s), math.sin(f*.053+1.7*s), math.sin(f*.077+.6*s)+.4*math.sin(f*.17+s)])*.008; p[2] += sobe(p[0], p[1]); 
    if Z['cam']: q = anda(f)[2]; a = np.array([q.x+a[0], q.y+a[1], q.z+a[2]])   # o olhar da câmera é medido a partir dele
    else: # tomada longa: a câmera tem trilho próprio, mas o olhar gruda nele e o trilho acompanha o passo
        q = anda(f)[2]; d = (.039-VEL)*min(f, 222); p[1] -= d; k = (.75+.20*suave((f-100)/40))*(1-suave((f-215)/40)); a[0] += (q.x-a[0])*k; a[1] += (q.y+.15-a[1])*k-d*(1-k)
    return V(p+tr(0)), V(a+tr(2)), float(l[0])   # leve mão humana
def ceu_do_mundo(modo):
    """céu em cilindro parado no mundo: quando a câmera vira, ele fica no lugar"""
    for x in list(bpy.context.scene.objects):
        if x.name.startswith(('ceu', 'nuvem', 'bruma')): bpy.data.objects.remove(x)
    amb.VENTO.clear(); T = 4096; c = np.asarray(amb.pinta_ceu(modo).convert('RGB').resize((1080, 1920)), float); cv = np.repeat(np.median(c[:, :60], 1, keepdims=True), T, 1); s = np.asarray(Image.fromarray(c.astype('uint8')).resize((587, 1920), Image.LANCZOS), float); d = amb.direcao(modo); d = d if d.z > 0 else -d; px = amb.CLIMAS[modo]['pos'][0]; at = math.atan2(d.y, d.x) % 6.2832; x0 = int((1-at/6.2832)*T-px*587) % T; w = np.clip(np.minimum(np.arange(587), np.arange(587)[::-1])/150, 0, 1); w = (w*w*(3-2*w))[None, :, None]; I = (np.arange(587)+x0) % T; cv[:, I] = cv[:, I]*(1-w)+s*w
    for i in amb.CLIMAS[modo].get('camadas', (0, 1, 2)): n = np.asarray(amb.pinta_nuvens(modo, i).convert('RGBA').resize((1024, 1920)), float); n = np.concatenate([n, n[:, ::-1]]*2, 1); al = n[..., 3:]/255; cv = cv*(1-al)+n[..., :3]*al
    q = No('cilindro'); m = q.fim(q.n('ShaderNodeEmission', {0: q.n('ShaderNodeTexImage', {0: q.n('ShaderNodeUVMap', uv_map='uv').outputs[0]}, image=pil_img('panorama', Image.fromarray(cv.clip(0, 255).astype('uint8')))).outputs[0], 1: 1.05}).outputs[0]); K = 72; Rr = 58.; vs = [(q*math.cos(t), q*math.sin(t)+6, z) for t in np.linspace(0, 6.2832, K+1) for q, z in ((Rr, -26), (Rr, 62), (.1, 105))]; uv = [(1-i/K, z) for i in range(K+1) for z in (0, .985, .999)]
    o = malha('ceumundo', vs, [(i*3+j, i*3+3+j, i*3+4+j, i*3+1+j) for i in range(K) for j in (0, 1)], m, uv); o.visible_shadow = False; o.visible_diffuse = False; return o
def liga_na_luz(emite=.60, recebe=.20, neb=None):
    """o personagem passa a receber o sol, a sombra das coisas e a névoa da cena, sem perder a cor de desenho"""
    for nome in M.LZ:
        t = bpy.data.materials[nome].node_tree if nome in bpy.data.materials else None
        if not t: continue
        e = next(n for n in t.nodes if n.type == 'EMISSION'); so = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); c = e.inputs[0].links[0].from_socket; e.inputs[1].default_value = emite; m = t.nodes.new('ShaderNodeMix'); m.data_type = 'RGBA'; m.blend_type = 'MULTIPLY'; m.inputs[0].default_value = 1; m.inputs[7].default_value = (recebe,)*3+(1,); t.links.new(c, m.inputs[6]); b = t.nodes.new('ShaderNodeBsdfDiffuse'); t.links.new(m.outputs[2], b.inputs[0]); a = t.nodes.new('ShaderNodeAddShader'); t.links.new(e.outputs[0], a.inputs[0]); t.links.new(b.outputs[0], a.inputs[1]); t.links.new(a.outputs[0], so.inputs[0])
class Aves:
    """pombas pousadas que levantam voo quando ele chega perto"""
    def __init__(s, g, n=9):
        c = [ce.liso_('pomba', '#8a90a8'), ce.liso_('pomba_asa', '#c4c8d6'), ce.liso_('pomba_pt', '#3a3c50')]; s.L = []; pt = [(1.05+g.uniform(-.35, .35), 7.8+g.uniform(-.2, .55), 1.20) for _ in range(4)]+[(g.uniform(-.2, .65), g.uniform(6.6, 9.0), .05) for _ in range(n-4)]
        for i, p in enumerate(pt):
            z = bpy.data.objects.new('ave%d' % i, None); bpy.context.scene.collection.objects.link(z); b = esferas([(V((0, 0, .075)), .055), (V((0, .05, .072)), .046), (V((0, .095, .070)), .030), (V((0, -.052, .125)), .030), (V((0, -.040, .10)), .034)], .008, 3, 'avecorpo', c[0]); b.parent = z; bi = malha('avebico', [(-.008, -.078, .125), (.008, -.078, .125), (0, -.078, .134), (0, -.104, .122)], [(0, 1, 3), (1, 2, 3), (2, 0, 3)], c[2]); bi.parent = z; ra = malha('averabo', [(-.018, .10, .072), (.018, .10, .072), (.040, .185, .066), (-.040, .185, .066)], [(0, 1, 2, 3)], c[2]); ra.parent = z; A = []
            for l in (-1, 1): a = malha('aveasa', [(0, -.045, 0), (l*.11, -.06, 0), (l*.23, -.01, 0), (l*.20, .035, 0), (l*.09, .05, 0), (0, .05, 0)], [(0, 1, 4, 5), (1, 2, 3, 4)], c[1]); a.parent = z; a.location = (l*.030, 0, .095); A.append((a, l))
            s.L.append((z, A, V(p), g.uniform(0, 6.28), 118+int(abs(p[1]-6.4)*7)+int(g.integers(0, 9)), V((g.uniform(-.018, .030), g.uniform(.030, .070), g.uniform(.030, .050))), i))
    def pose(s, f):
        for z, A, p, a, f0, v, i in s.L:
            w = f-f0
            if w < 0: z.location = p; z.rotation_euler = (max(0, math.sin(f*.21+i*2.2))**6*.9, 0, a+.3*math.sin(f*.03+i)); [(setattr(o, 'rotation_euler', (0, l*1.30, 0)), setattr(o, 'scale', (.55, 1, 1))) for o, l in A]; continue
            k = suave(w/14); z.location = p+V((v.x*w*k, v.y*w*k, v.z*w*(1+.004*w))); z.rotation_euler = (-.35*k, 0, math.atan2(v.x, -v.y)*k+a*(1-k)); b = math.sin(w*1.05+i)*.95; [(setattr(o, 'rotation_euler', (0, -l*(b+.15), 0)), setattr(o, 'scale', (1, 1, 1))) for o, l in A]
class Solto:
    """folhas secas ao vento, poeira que brilha no sol, pó e respingo do pé"""
    def __init__(s, g):
        fo = [ce.liso_('fseca%d' % i, c) for i, c in enumerate(('#c88a3a', '#a85a2c', '#d8b050'))]; br = ce.aceso_('cisco', '#fff0c0', 1.1); s.F = []; s.g = g
        for i in range(34): o = malha('fvoa', [(0, -.045, 0), (.022, 0, .006), (0, .05, 0), (-.022, 0, .006)], [(0, 1, 2, 3)], fo[i % 3]); s.F.append((o, V((g.uniform(-1.7, 1.7), g.uniform(-1, 14), 0)), g.uniform(0, 6.28), g.uniform(.6, 1.4)))
        s.C = []
        for i in range(70): r = g.uniform(.003, .007); o = malha('cisco', [(0, 0, r), (r, 0, 0), (0, 0, -r), (-r, 0, 0), (0, r, 0), (0, -r, 0)], [(0, 1, 2, 3), (0, 4, 2, 5)], br); o.visible_shadow = False; s.C.append((o, V((g.uniform(-2.3, 2.3), g.uniform(-1.5, 14), g.uniform(.2, 2.6))), g.uniform(0, 6.28)))
        agua = ce.liso_('gota', '#dfe9f0', brilho=.2); s.G = [(malha('gota', [(0, 0, .011), (.007, 0, 0), (0, 0, -.008), (-.007, 0, 0), (0, .007, 0), (0, -.007, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)], agua), i) for i in range(26)]; K = 40; s.A = [(malha('anel', [((1+.05*j)*math.cos(t), (1+.05*j)*math.sin(t), .004*(j == 0)) for j in (0, 1) for t in np.linspace(0, 6.2832, K+1)[:-1]], [(i, (i+1) % K, K+(i+1) % K, K+i) for i in range(K)], agua), i) for i in range(3)]; s.agua = POCA; s.bate = []
    def pose(s, f):
        for o, p, a, v in s.F:
            u = (f*.011*v+a) % 6.28; sobe = max(0, math.sin(u))**2; x = p.x+.35*math.sin(f*.017*v+a)+.004*f*v; x = (x+1.7) % 3.4-1.7; y = p.y+.003*f; o.location = (x, y, fl.altura(x, y)+.055+.55*sobe*v); o.rotation_euler = (f*.10*v*sobe+a, f*.07*v*sobe, a+f*.03*sobe)
        for o, p, a in s.C: o.location = p+V((.15*math.sin(f*.02+a), .1*math.sin(f*.013+2*a), .12*math.sin(f*.017+a)))
        z0 = fl.altura(POCA[0], POCA[1])+.045
        for o, i in s.G:
            o.location = (0, 0, -5)
            for fb, x, y in s.bate:
                if 0 <= f-fb < 15: g = np.random.default_rng(i+fb); a = g.uniform(0, 6.28); w = f-fb; h = g.uniform(.020, .045)*w-.0021*w*w; o.location = (x+math.cos(a)*(.05+.011*w*g.uniform(.4, 1.5)), y+math.sin(a)*(.05+.011*w*g.uniform(.4, 1.5)), z0+h) if h > 0 else (0, 0, -5)
        for o, i in s.A:
            o.location = (0, 0, -5)
            for fb, x, y in s.bate:
                w = f-fb-i*7
                if 0 <= w < 26: r = .05+.013*w; o.location = (x, y, z0-.012); o.scale = (r, r, 1-w/27)
AR = dict(chuva=('#b8d0ff', 1.3, 260, (0, .02, -.34), (.0022, .13), 0.), neve=('#ffffff', 1.0, 260, (.006, .002, -.017), (.010, .010), .10), areia=('#f0c890', .8, 150, (.045, .01, .001), (.006, .004), .05), brasa=('#ff9a3c', 5., 150, (.006, .004, .022), (.007, .007), .12), petala=('#ffb8d0', .9, 90, (.014, .004, -.008), (.018, .026), .15))
def na_frente(w, a, b, r=.26):
    """o ponto w está no caminho da lente até a cabeça?"""
    d = b-a; t = min(1, max(0, (w-a).dot(d)/d.length_squared)); return (a+d*t-w).length < r
class Ar:
    """chuva, neve, areia, brasa ou pétala: vive numa caixa em volta de quem anda e nunca acaba"""
    def __init__(s, tipo, g):
        cor, f, n, s.v, (a, b), s.bal = AR[tipo]; m = ce.aceso_('ar_'+tipo, cor, f); s.t = tipo; s.L = []
        for i in range(n): e = g.uniform(.6, 1.4); o = malha('ar', [(-a*e, 0, 0), (0, 0, -b*e), (a*e, 0, 0), (0, 0, b*e), (0, -a*e, 0), (0, a*e, 0)], [(0, 1, 2, 3), (4, 1, 5, 3)], m); o.visible_shadow = False; o.visible_diffuse = False; s.L.append((o, g.random(3)*(5.2, 8., 3.4), g.uniform(0, 6.28), g.uniform(.7, 1.3)))
    def pose(s, f, O):
        lente = cam(f)[0]
        for o, q, a, e in s.L:
            p = [q[k]+s.v[k]*f*e+s.bal*math.sin(f*.05*e+a+k) for k in range(3)]; o.location = ((p[0]-O.x) % 5.2+O.x-2.6, (p[1]-O.y) % 8.+O.y-2.8, O.z+p[2] % 3.4)
            w = o.location; o.hide_render = math.hypot(w.x-O.x, w.y-O.y) < .55 or (w-lente).length < .7 or (s.t == 'petala' and na_frente(w, lente, V((O.x, O.y, O.z+1.55))))   # nada gruda no rosto nem na lente
            if s.t in ('petala', 'neve', 'areia'): o.rotation_euler = (f*.06*e+a, f*.05*e, a)
class Marcas:
    """pegadas: aparecem quando o pé solta o chão"""
    def __init__(s, cor, dz):
        m = ce.liso_('pegada_', cor); s.L = []; [setattr(x, 'hide_render', True) for x in bpy.context.scene.objects if x.name.startswith('pegada')]
        for k in range(-4, 24):
            for l, o in ((-1, 0.), (1, .5)):
                q = (k-o+.30)*2*PASSO
                if q < -.0: continue
                a, d = trilha(q); t = math.atan2(d.x, -d.y); Rm = Matrix.Rotation(t+l*.1, 3, 'Z'); w = a+Rm@V((l*.068, 0, 0)); P = [w+Rm@V((x*(.046 if y < 0 else .038), y, 0)) for x, y in [(math.cos(b), -.045+.105*math.sin(b)) for b in np.linspace(0, 6.283, 19)[:-1]]]; z = malha('marca', [(v.x, v.y, chao(v.x, v.y)+dz) for v in P], [tuple(range(18))], m); z.visible_shadow = False; s.L.append((z, (k-o+.58)*2*PASSO))
    def pose(s, f): [setattr(z, 'hide_render', andado(f) < q) for z, q in s.L]
def fundo_do_lado(pref, ang, longe=0.):
    """copia o fundo girado em volta da cena, para a câmera ter o que ver quando vira de lado (só a referência: não gasta memória)"""
    Rm = Matrix.Rotation(math.radians(ang), 4, 'Z'); bpy.context.view_layer.update(); L = [x for x in bpy.context.scene.objects if x.type == 'MESH' and x.name.startswith(pref) and min(math.hypot(b[0], b[1]) for b in x.bound_box) >= longe]
    for x in L: y = x.copy(); y.matrix_world = Matrix.Translation((0, 0, -.12))@Rm@x.matrix_world; y.visible_shadow = False; bpy.context.scene.collection.objects.link(y)
    return len(L)
LADOS = dict(pantano=(('tronco', 'folha', 'monte_barba', 'copa_', 'ramos', 'galho', 'cipo', 'casca'), -90, 0.), deserto=(('mesa', 'arco'), 90, 8.), neve=(('monte_pinha', 'monte_neve_galho', 'montanha', 'tr'), -90, 0.), reino=(('ilha',), -125, 5.))
class Nada:
    bate = []
    def pose(s, *a): pass
def monta(L=720):
    s, o, _, _ = ce.prepara(NOME, L, gente=False); o.rotation_mode = 'QUATERNION'; o.data.clip_start = .03; g = np.random.default_rng(5); c = ce.C.get(NOME)
    if c: ceu_do_mundo(NOME)
    a = getattr(__import__(os.environ.get('ELENCO', 'modelo2')), os.environ.get('QUEM') or Z['quem'])();   # ELENCO=modelo volta ao desenho simples
    [setattr(t, 'default_value', srgb(c['pele'] if c else '#bcb4f4')) for t in M.LZ.values()]; liga_na_luz(Z['emite'], Z['recebe']); so = av = Nada()
    global EXTRA; EXTRA = [Ar(t, g) for t in Z['ar'] if t in AR]; mr = Marcas(*Z['marca']) if Z['marca'] else Nada()
    [setattr(x, 'hide_render', True) for x in s.objects if x.name.startswith('vergalhao')]   # ferros finos que cruzavam a lente
    if NOME == 'pantano': # taboa encostada na lente vira cilindro sem sentido
        P = [cam(f)[0] for f in range(0, N, 4)]; [setattr(x, 'hide_render', True) for x in s.objects if x.name.startswith(('taboa', 'haste')) and min((x.matrix_world@V(x.bound_box[0])-p).length for p in P) < 1.1]
    if NOME == 'abandonada': amb.poca(*POCA, s=2); [setattr(x, 'hide_render', True) for x in s.objects if x.name.startswith('ave')]; av = Aves(g); so = Solto(g)
    if NOME == 'deserto': [setattr(x.location, 'x', 1.6) for x in s.objects if x.name.startswith('cacto') and max(abs(b[0]-1.75) for b in x.bound_box) < 1.2 and min(b[1] for b in x.bound_box) < 3]   # tira o cacto do trilho da câmera
    if NOME == 'neve': # o lampião tampava a cabeça ao cruzar a lente: vai para o outro lado do caminho (inteiro, com a luz) e brilha atrás de quem passa
        d = V((.80+.95, 3.1-1.2, amb.fl.altura(.80, 3.1)-amb.fl.altura(-.95, 1.2))); [setattr(n.inputs['Strength'], 'default_value', 2.2) for n in bpy.data.materials['lamp_'].node_tree.nodes if n.type == 'EMISSION']
        for x in s.objects:
            P = [V(b) for b in x.bound_box] if x.type == 'MESH' else [x.location] if x.type == 'LIGHT' and x.data.type != 'SUN' else []
            if P and max(math.hypot(b[0]+.95, b[1]-1.2) for b in P) < .4: x.location += d; x.name = 'lampiao'
    if NOME in LADOS: print('lado', fundo_do_lado(*LADOS[NOME]), sorted({x.name.split('.')[0] for x in s.objects})[:60], flush=True)
    EXTRA.append(mr); return s, o, a, av, so
def quadros(s, o, a, av, so, B, faz):
    mo, pu, de = Mola(), Punhos(), Dedos(); an = None; r = s.render; pq = None
    for f in range(0, N if NOME == 'abandonada' else 0): # batidas de pé dentro da poça
        p, O = atua(f)
        for c in 'ED':
            z = p['pe'+c][2]; w = O+Matrix.Rotation(p['giro'], 3, 'Z')@V(p['pe'+c]); d = ((w.x-POCA[0])/POCA[2])**2+((w.y-POCA[1])/POCA[3])**2
            if d < .9 and z < .03 and (c, 'b') not in so.__dict__.setdefault('m', {}) : so.bate.append((f, w.x, w.y)); so.m[c, 'b'] = 1
            if z > .06: so.m = {k: v for k, v in so.__dict__.get('m', {}).items() if k[0] != c}
    ant = None
    for f in range(B):
        for q in ((f-.5, f, f+.5) if faz(f) else (f,)):
            P, A, l = cam(q); R = (A-P).to_track_quat('-Z', 'Y'); R = -R if ant and ant.dot(R) < 0 else R; ant = R; o.location = P; o.rotation_quaternion = R; o.data.lens = l
            if faz(f): o.keyframe_insert('location', frame=q); o.keyframe_insert('rotation_quaternion', frame=q)
        p, O = atua(f); v = (O-an) if an else V((0, 0, 0)); an = O; v = Matrix.Rotation(p['giro'], 3, 'Z').transposed()@v; p['pano'] = mo.passo(v*.9+V((0, 0, .010*math.sin(f*.45)))); p = pu.passo(p, f == 0) if p.get('punhoD', (0, 0))[0] == 0 else p; p = de.passo(p, f, f == 0)
        if not faz(f): continue
        a.pose(**p); av.pose(f); so.pose(f); [x.pose(f, O) if isinstance(x, Ar) else x.pose(f) for x in EXTRA]
        for q in (-.5, .5): _, _, O2, _ = anda(f+q); a.raiz.location = O2; a.raiz.keyframe_insert('location', frame=f+q)
        s.frame_set(f); yield f
if __name__ == '__main__':
    import time; usa(sys.argv[1]); D, A, B = sys.argv[2], int(sys.argv[3]), min(N, int(sys.argv[4])); PS = int(sys.argv[5]) if len(sys.argv) > 5 else 1; L = int(sys.argv[6]) if len(sys.argv) > 6 else 720; AM = int(sys.argv[7]) if len(sys.argv) > 7 else 20; os.makedirs(D, exist_ok=True); s, o, a, av, so = monta(L); r = s.render; r.use_persistent_data = True; r.use_motion_blur = os.environ.get('BORRA', '1') == '1'; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('NUCLEOS', 4)); r.motion_blur_shutter = .4; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96; s.cycles.samples = AM; s.cycles.max_bounces = 2; t = time.time()
    for f in quadros(s, o, a, av, so, B, lambda f: f >= A and (f-A) % PS == 0 and not os.path.exists(f'{D}/{f:05d}.jpg')): r.filepath = f'{D}/{f:05d}.jpg'; bpy.ops.render.render(write_still=True); print('QUADRO', f, round(time.time()-t, 1), flush=True); t = time.time()
