"""Onde fica o alto da cabeça de cada bicho na tela (720x1280), para o fio da ficha do jogo. python jogo_alvos.py   -> jogo_alvos.json {quadro do filme: {'a': [x, y]}}"""
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.argv = ['cidade_verde.py', '/tmp', '0', '1', '1', '270', '1']
X = open(os.path.join(AQ, 'cidade_verde.py')).read(); __file__ = os.path.join(AQ, 'cidade_verde.py'); exec(compile(X[:X.index('# ==== fim da parte relida ====')], 'verde', 'exec'), globals()); from bpy_extras.object_utils import world_to_camera_view as W2C; import json, scipy.ndimage as nd
HI = open(os.path.join(AQ, 'jogo_hud.py')).read(); L_ = {}; exec(HI[HI.index('LINHA = ['):HI.index("; FIM = ")], L_); QUEM = dict(manada=None, galope=None, cervos=CER[0], capivaras=CAP[0]); R = {}
for nome, a, b in CENAS:
    if nome not in QUEM: continue
    P = []; quem = QUEM[nome]
    for q in range(a, b+5, 6):
        EF.clear(); EXTRA.clear(); sc.frame_set(q); FN[nome]((q-a)/30, b-a, q, q == a); bpy.context.view_layer.update()
        def ponto(B_): X = B_.Pm if B_ in CER+CAP else B_.Pm; k = max(8, len(X)//150); t = np.asarray(X)[np.argsort(-np.asarray(X)[:, 2])[:k]].mean(0); u = W2C(sc, cam, V(t)); return u.x*720, (1-u.y)*1280, u.z
        if quem is None: # o que ocupa mais a tela no meio da ficha: o mais perto que ainda aparece
            sc.frame_set(a+90); FN[nome](3., b-a, a+90, True); bpy.context.view_layer.update(); C_ = [(p[2], i) for i, B_ in enumerate(CAV) if B_.o.hide_render is False for p in [ponto(B_)] if 40 < p[0] < 680 and 0 < p[2]]; quem = CAV[min(C_)[1]]; print(nome, 'escolhido', min(C_)); FN[nome]((q-a)/30, b-a, q, True); bpy.context.view_layer.update()
        P.append(ponto(quem)[:2])
    from scipy.interpolate import CubicSpline; P = nd.gaussian_filter1d(CubicSpline(np.arange(len(P))*6, np.array(P))(np.arange(b-a)), 2, axis=0, mode='nearest'); i0 = L_['INI'][nome]; [R.__setitem__(str(i0+i), {'a': [round(float(x), 1), round(float(y), 1)]}) for i, (x, y) in enumerate(P)]; print(nome, P[::20].round().tolist(), flush=True)
json.dump(R, open(os.path.join(AQ, 'jogo_alvos.json'), 'w'))
