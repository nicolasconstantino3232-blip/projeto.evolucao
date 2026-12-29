"""ensaio barato: python ensaio.py pasta cenas quadros_por_segundo largura  → miniaturas em PNG + colisões (câmera dentro de parede, gente atravessando cenário)"""
import sys; _s = sys.argv[:]; sys.argv = [_s[0], _s[1], _s[2], _s[4], '2']; exec(open(__import__('os').path.dirname(__import__('os').path.abspath(_s[0]))+'/filme.py').read().split("if __name__ == '__main__':\n    r.use")[0]); fps = float(_s[3]); f_.media_type = 'IMAGE'; f_.file_format = 'PNG'; f_.color_depth = '8'; sc.cycles.max_bounces = 2; sc.cycles.diffuse_bounces = 1; r.film_transparent = False
from mathutils.bvhtree import BVHTree
def perto(p, d_max, ign=()): # distância do ponto até a coisa mais próxima, por raios em 26 direções
    m = (9., None); dg = bpy.context.evaluated_depsgraph_get()
    for x in (-1, 0, 1):
        for y in (-1, 0, 1):
            for z in (-1, 0, 1):
                if (x, y, z) != (0, 0, 0):
                    ok, h, _, _, o, _ = sc.ray_cast(dg, p, V((x, y, z)).normalized(), distance=d_max)
                    if ok and not o.hide_render and (h-p).length < m[0] and not o.name.startswith(('feixe', 'moedas')): m = ((h-p).length, o.name)
    return m
for n in _s[2].split(','):
    d = RO.CENAS[n][1] if n != 'escolha' else PARA; N = max(2, int(round(d*fps)))
    for k in range(N):
        t = (k+.5)/N*d; T1 = time.time(); monta_quadro(n, t); T2 = time.time(); c = perto(cam.matrix_world.translation, .30); r.filepath = f'{D}/{n}_{k:02d}.png'; bpy.ops.render.render(write_still=True); print('e', n, round(t, 2), 'pose', round(T2-T1, 2), 'render', round(time.time()-T2, 1), 'CAMERA ENCOSTA %s %.2f' % (c[1], c[0]) if c[1] else '', flush=True)
print('FEITO', flush=True)
