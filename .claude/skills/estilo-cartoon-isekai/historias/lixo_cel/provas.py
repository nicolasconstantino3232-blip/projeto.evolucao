import sys, time; t0 = time.time(); from mata import *; import json
limpar(); W = int(sys.argv[2]); AM = int(sys.argv[3]); cam = camera(W); A = monta(cam); print('mata', round(time.time()-t0, 1), flush=True)
sc = bpy.context.scene; sc.cycles.samples = AM
for i, (de, para, l) in enumerate((((.3, -2.4, 1.45), (0, 8, 1.75), 26), ((-1.6, 3.2, .9), (.6, 12, 1.9), 28))):
    if str(i) not in (sys.argv[4] if len(sys.argv) > 4 else '01'): continue
    mira(cam, de, para, l); sc.render.filepath = f'{sys.argv[1]}{i}.png'; t = time.time(); bpy.ops.render.render(write_still=True); print('r', i, round(time.time()-t, 1), flush=True)
