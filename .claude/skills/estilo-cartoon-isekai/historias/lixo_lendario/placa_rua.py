"""CIDADE=1 python placa_rua.py <pasta> <lado> <amostras>: fotografa a avenida vista da soleira do portão (EXR com profundidade + JSON da câmera).
monta.py projeta essa foto onde o salão mostra céu pelo portão: a rua aparece em toda cena da masmorra sem carregar a cidade"""
import sys, os; _s = sys.argv[:]; sys.argv = [_s[0], _s[1], 'x', '360', _s[3]]; exec(open(os.path.dirname(os.path.abspath(_s[0]))+'/filme.py').read().split("if __name__ == '__main__':\n    r.use")[0])
[pc.some(o) for o in PROP.values()]; [setattr(h.raiz, 'location', (0, 0, -300)) for h in GENTE.values()]; DG.mostra(False); modo('sol'); ms.portao(1.35); ci.vive(72.); r.resolution_x = r.resolution_y = int(_s[2]); cam.data.dof.use_dof = False
d9.mira(cam, (0, 24.6, 1.75), (0, 60, 5.2), 17/FO, 0.); bpy.context.view_layer.update(); r.filepath = f'{_s[1]}/rua.exr'; T1 = time.time(); bpy.ops.render.render(write_still=True)
json.dump(dict(M=[list(l) for l in cam.matrix_world], mm=cam.data.lens, W=r.resolution_x, H=r.resolution_y), open(f'{_s[1]}/rua.json', 'w')); print('PLACA', round(time.time()-T1), flush=True)
