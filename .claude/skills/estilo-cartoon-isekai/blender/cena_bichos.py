"""TRANSFORMAÇÃO EM ANIMAIS na cena. python cena_bichos.py <pasta> <ini> <fim> [passo] [largura]
Lobo (25-96) corre em volta e passa rente à câmera; águia (96-157) dá a volta lá atrás e plana até a câmera; leão (157-216) pousa e ruge.
Sai bNNN.png (bicho), sNNN.png (sombra no chão) e bichos_NNN.json (onde está cada ponto na tela e a distância)."""
import sys, os, json, bichos as B; from cenarios import *; from bpy_extras.object_utils import world_to_camera_view as wcv
D, I0, I1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); PS = int(sys.argv[4]) if len(sys.argv) > 4 else 1; L = int(sys.argv[5]) if len(sys.argv) > 5 else 720; os.makedirs(D, exist_ok=True); t = time.time()
class Trilho:
    """caminho suave com velocidade constante: ponto e direção a cada distância"""
    def __init__(s, P): Q = np.array([tuple(q) for q in spline([V(p) for p in P], 600)]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; s.Q, s.d, s.T = Q, d, d[-1]
    def em(s, x): return np.array([np.interp(x, s.d, s.Q[:, i]) for i in range(3)])
    def giro(s, x): a, b = s.em(min(x+.25, s.T)), s.em(max(0, x-.25)); v = a-b; return math.atan2(v[0], -v[1]), math.atan2(v[2], math.hypot(v[0], v[1]))
    def curva(s, x): a = s.giro(min(x+.5, s.T))[0]-s.giro(max(0, x-.5))[0]; return math.atan2(math.sin(a), math.cos(a))
LOBO = Trilho([(.10, -.15, 0), (.62, -.18, 0), (1.0, -.75, 0), (.72, -1.65, 0), (-.10, -2.05, 0), (-.95, -1.60, 0), (-1.15, -.60, 0), (-.80, .45, 0), (-.05, .95, 0)])
AGUIA = Trilho([(.25, .95, 1.55), (1.7, 2.6, 2.3), (2.9, 6.0, 3.3), (1.6, 8.6, 3.9), (.1, 7.6, 3.6), (-.75, 4.2, 2.85), (-.35, .8, 2.05), (.10, -2.0, 1.50)])
chao = lambda x, y: fl.altura(x, y)
def lobo(f):
    if f < 42:   # cai em pé, se sacode, rosna para a câmera
        q = f-25; a = math.exp(-q/3.)*math.cos(q*.75); ro = suave((q-3)/4)*(1-suave((q-12)/4)); z = dict(u=0., z=0.); ag = suave((q-11)/5); return dict(pos=(.10, -.15, chao(.10, -.15)-.02), giro=mix(.62, 1.35, suave((q-9)/7)), pes=dict(fe=dict(u=.03, z=0, dobra=-.05), fd=dict(u=-.06, z=0), te=dict(u=-.08, z=0), td=dict(u=.05, z=0)), solta=(0, -.09*a-.05*ro-.10*ag), bacia=.02+.06*a-.10*ag, torax=-.05-.08*a-.10*ro-.12*ag, pesc=-.10-.30*ro-.25*ag, cab=-.10*ro+.12*a, vira=-.25*ro+.05*math.sin(q*1.6)*ro, boca=.10+.36*ro+.05*math.sin(q*2.1)*ro, orelha=.75*ro+.2, rabo=[.10*a, .1, .1+.1*math.sin(q*.5), .1], abana=[.12*math.sin(q*.5+i*-.7) for i in range(4)])
    TS = 88; u = (f-42)/(TS-42)
    if f < TS: x = LOBO.T*(u*.82+.18*u*u*1.0)/1.0; p = LOBO.em(x); g, _ = LOBO.giro(x); c = LOBO.curva(x); G = B.galope(x/2.1*12+4, 12., .40); G['vira'] = np.clip(c*.45, -.5, .5); G['curva'] = np.clip(c*.5, -.45, .45); return dict(pos=(p[0], p[1], chao(p[0], p[1])-.02), giro=g, rola=np.clip(c*-.22, -.25, .25), **G)
    q = (f-TS)/(98-TS); p = LOBO.em(LOBO.T); w = max(0, q-.12)/.88; return dict(pos=(p[0]+.62*w, p[1]+.0, chao(p[0], p[1])+1.45*math.sin(w*1.75)), giro=LOBO.giro(LOBO.T)[0]*(1-.0)+.0, incl=.62*(1-w)*min(1, q*4)-.05, **B.salto(min(1, q*1.05)))
def aguia(f):
    u = (f-96)/(158-96); x = AGUIA.T*(u-.10*math.sin(2*math.pi*u)/(2*math.pi)*1.); p = AGUIA.em(x); g, i = AGUIA.giro(x); c = AGUIA.curva(x); pl = suave((f-132)/7)*(1-suave((f-146)/4)); fr = suave((f-147)/7); return dict(pos=(p[0], p[1], p[2]-.40*fr*suave((f-151)/7)), giro=g, incl=i*.7-.42*pl+.75*fr, rola=(np.clip(-c*1.5, -.95, .95)*(1-pl)+.62*math.cos((f-133)/14*math.pi)*pl)*(1-fr), bate=((f-96)/14.)+.0, plana=pl*.72, garra=fr*1.12-.12, cauda=.45+.35*fr, vira=np.clip(c*.5, -.5, .5), cab=-.10*pl*(1-fr)-.35*fr)
def leao(f):   # pousa, dá dois passos pesados até a câmera, enche o peito e ruge
    q = f-157; a = math.exp(-q/3.2)*math.cos(q*.62); r_ = suave((q-26)/5)*(1-suave((q-49)/6)); pu = suave((q-20)/6)*(1-r_); tr = r_*(.05*math.sin(q*2.6)); re = math.sin(q*.16); g = .46; ESC_ = 1.10
    PA = .34; d = PA*suave((q-7)/17); se = lambda k: math.sin(math.pi*np.clip((q-k)/7, 0, 1)); pata = lambda b, k: dict(u=b+PA*suave((q-k)/7)-d, z=.11*se(k), dobra=-.55*se(k), dedo=-.5*se(k)); w = (q-7)/17; an = se(7)-se(14) if q < 24 else 0
    return dict(pos=(-.02+math.sin(g)*d*ESC_, .02-math.cos(g)*d*ESC_, chao(.1, -.2)-.02), giro=g, rola=.035*an, f=f+r_*q*1.5, pes=dict(fe=pata(.12, 7), td=pata(.08, 10), fd=pata(-.10, 14), te=pata(-.12, 17)), solta=(0, -.22*a*(q > 0)-.04*pu-.03*r_+.006*re-.02*abs(an)), bacia=.05+.05*a-.06*r_+.03*an, torax=-.02-.12*a+.10*pu-.06*r_-.03*an, pesc=-.10-.20*a-.10*np.clip(math.sin(math.pi*np.clip(w, 0, 1)), 0, 1)+.32*pu-.12*r_+tr*.4, cab=-.06+.28*pu-.02*r_+tr+.02*re, vira=-.28+.08*math.sin(q*.1), tomba=.12*r_*math.sin(q*.5), boca=.06+.98*r_+tr*1.4, orelha=.10+.55*r_, rabo=[-.25, -.35-.15*math.sin(q*.17), -.45, -.5], abana=[.30*math.sin(q*.17+i*-.8) for i in range(4)])
if __name__ == '__main__':
    sc, o, _, _ = prepara('reino', L, gente=False, folga=1.14); r = sc.render; W, H = r.resolution_x, r.resolution_y; import modelo as M; C_ = C['reino']; pisa = [x for x in sc.objects if x.type == 'MESH' and x.name.startswith(('terra', 'laje', 'pedra'))]; [bpy.data.objects.remove(x) for x in list(sc.objects) if x.type == 'MESH' and x not in pisa]; [setattr(x, 'is_shadow_catcher', True) for x in pisa]
    T = dict(lobo=(25, 98, lobo, B.Lobo), aguia=(96, 158, aguia, B.Aguia), leao=(157, 217, leao, B.Leao)); bs = {k: v[3]() for k, v in T.items() if v[0] < I1 and v[1] > I0}; [setattr(t_, 'default_value', srgb(C_['pele'])) for k, t_ in M.LZ.items() if k.startswith('bicho')]; r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.use_persistent_data = False; k = sc.cycles; k.use_denoising = False; k.max_bounces = 0; k.diffuse_bounces = 0; r.use_border = True; r.use_crop_to_border = False; print('monta', round(time.time()-t), flush=True)
    bpy.context.view_layer.update(); tela = lambda v: (lambda q: [q.x*W*720/L, (1-q.y)*H*720/L])(wcv(sc, o, V(v))); inv = o.matrix_world.inverted()
    for f in range(I0, I1, PS):
        for n, (a, b, fun, _) in T.items():
            if not a <= f < b or n not in bs: continue
            arq = f'{D}/{n}_{f:03d}'; b_ = bs[n]
            if os.path.exists(arq+'.json'): continue
            [x.mostra(x is b_) for x in bs.values()]; p = fun(f); b_.pose(**{'f': f, **p}); bpy.context.view_layer.update(); P = []
            for ob in b_.objetos(): q = np.empty(len(ob.data.vertices)*3, np.float32); ob.data.vertices.foreach_get('co', q); P.append(q.reshape(-1, 3)[::7])
            P = np.concatenate(P); ce = P.mean(0); ok = [wcv(sc, o, V(v)) for v in P[::max(1, len(P)//1500)]]; ok = [q for q in ok if q.z > .05]
            if not ok: json.dump(dict(fora=True), open(arq+'.json', 'w')); continue
            lim_ = lambda v: min(1, max(0, v)); bx = [lim_(min(q.x for q in ok)-.02), lim_(max(q.x for q in ok)+.02), lim_(min(q.y for q in ok)-.02), lim_(max(q.y for q in ok)+.02)]; g = p['giro']; frente = V((math.sin(g), -math.cos(g), 0)); pos = V([float(v) for v in p['pos']]); json_ = dict(esc=L/720, tipo=n, centro=tela(ce), pe=tela((pos.x, pos.y, chao(pos.x, pos.y))), boca=tela(pos+frente*(.95 if n != 'aguia' else .4)+V((0, 0, 1.25 if n == 'leao' else 1.05 if n == 'lobo' else .1))), prof=-(inv@pos).z, alto=pos.z)
            if bx[1]-bx[0] < .01 or bx[3]-bx[2] < .01: json.dump(dict(json_, fora=True), open(arq+'.json', 'w')); continue
            for x in pisa: x.hide_render = True
            r.resolution_percentage = 100; k.samples = 14; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = bx; r.filepath = arq+'.png'; bpy.ops.render.render(write_still=True)
            if n != 'aguia' or f > 148:
                for x in pisa: x.hide_render = False
                for x in b_.objetos(): x.visible_camera = False
                r.resolution_percentage = 50; k.samples = 6; r.border_min_x, r.border_max_x = max(0, bx[0]-.60), min(1, bx[1]+.30); r.border_min_y, r.border_max_y = 0, min(1, bx[3]); r.filepath = arq+'_s.png'; bpy.ops.render.render(write_still=True); [setattr(x, 'visible_camera', True) for x in b_.objetos()]
            json.dump(json_, open(arq+'.json', 'w'))
    print('PRONTO', round(time.time()-t), flush=True)
