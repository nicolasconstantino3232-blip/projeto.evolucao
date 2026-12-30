"""ESPADA DO VALENTE em desenho: lâmina larga de dois tons com fio claro, guarda dourada com asas, pedra azul. poe(cabo, ponta, face)"""
from pecas_cel import *
class Espada:
    COMP = 1.18
    def __init__(s):
        s.raiz = bpy.data.objects.new('espada', None); bpy.context.scene.collection.objects.link(s.raiz); g, z0, z1 = .20, .235, s.COMP; aco, fio, ouro, couro, gema = tinta2('esp_aco', '#c9d8f0', '#7f8fc4'), tinta2('esp_fio', '#ffffff', '#c4d2f2'), tinta2('esp_ouro', '#ffc63a', '#c8762a'), tinta2('esp_couro', '#7a3a34', '#4a2038'), tinta2('esp_gema', '#4ad0ff', '#2a6ad0')
        def lam(nome, la, es, m, zf):
            P = [(z0, la*.86), (z0+.10, la), (z1-.30, la*1.06), (z1-.16, la*.98), (zf, .001)]; vs = [v for z, w in P for v in ((-w, 0, z), (0, -es, z), (w, 0, z), (0, es, z))]; fs = [(i*4+j, i*4+(j+1) % 4, i*4+4+(j+1) % 4, i*4+4+j) for i in range(len(P)-1) for j in range(4)]+[(3, 2, 1, 0)]; o = malha(nome, vs, fs, m, liso=False, pai=s.raiz); return o
        a = lam('esp_fio', .058, .010, fio, z1); tracar(a, TR(), .0048); lam('esp_miolo', .040, .0135, aco, z1-.075)
        tubo_('esp_cabo', [(0, 0, .02), (0, 0, .10), (0, 0, .20)], [.017, .021, .018], couro, 12, 12, .0045, s.raiz); tubo_('esp_pomo', [(0, 0, -.030), (0, 0, -.018), (0, 0, .005), (0, 0, .022)], [.010, .030, .030, .012], ouro, 14, 10, .0045, s.raiz)
        for l in (-1, 1): tubo_('esp_guarda', [(0, 0, .215), (l*.06, 0, .218), (l*.125, 0, .236), (l*.165, 0, .285)], [.026, .024, .020, .005], ouro, 12, 16, .0048, s.raiz, .8)
        tubo_('esp_gema', [(0, -.030, .215), (0, -.020, .215), (0, .020, .215), (0, .030, .215)], [.008, .024, .024, .008], gema, 14, 8, .004, s.raiz)
    def poe(s, cabo, ponta, face=(0, -1, 0)):
        """face = para onde a chapa da lâmina olha"""
        z = (V(ponta)-V(cabo)).normalized(); y = -V(face); y = (y-z*y.dot(z)).normalized(); s.raiz.matrix_world = Matrix.Translation(V(cabo))@Matrix((y.cross(z), y, z)).transposed().to_4x4()
