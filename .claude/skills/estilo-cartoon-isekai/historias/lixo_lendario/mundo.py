"""Cidade e masmorra no mesmo mundo. mundo.monta(); mundo.modo('rua'|'fogo'|'escuro'|'sol'). Prova: python mundo.py saida.png largura "[(modo, de, para, lente), ...]" """
import sys, os; AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import cidade as ci, masmorra as ms; from cidade import *
def monta():
    import pintura, cinema
    ci.cidade(); pintura.mundo((2.2, 2.2, .95), .36, .10, .5, pula=('Lim_', 'Lpv_', 'tapete')); pintura.mundo((9., 9., 4.), .10, .07, .4, so=('tapete',), verniz=.02, rug=(.6, .9), mapa=dict(tapete=('fabric030', .55, 1.4))); pintura.mundo((26., 26., 12.), .36, .09, .4, so=('Lim_', 'Lpv_')); ms.monta(); pintura.mundo((4.6, 4.6, 2.2), .42, .12, .55, mapa=dict(pedra_m=('rock030', 1.7, 1.1), pedra_c=('concrete042c', 1.5, 1.2), laje=('rock030', 1.4, 1.2), madeira=('wood051', 1.1, .8))); cinema.suaves(); cinema.qualidade()
SOL = dict(rua=(5., '#ffb070'), fogo=(2.6, '#ff9a5c'), escuro=(.9, '#ff5a40'), sol=(9., '#ffc27a'))
def modo(m):
    """rua = câmera na avenida; as outras = câmera no salão (tochas, breu ou o sol entrando pelo portão)"""
    ms.luz('fogo' if m == 'rua' else m)
    bpy.context.scene.world.node_tree.nodes['hdri'].inputs[1].default_value = dict(rua=1.5, sol=1.2).get(m, .5); [setattr(o, 'hide_render', m not in ('fogo', 'sol')) for o in ms.O.get('feixes', ())]
    if m == 'rua': ci.hora()
    else: LUZ_['ceu_l'].data.energy = .5
    LUZ_['sol'].data.energy = SOL[m][0]; LUZ_['sol'].data.color = srgb(SOL[m][1])[:3]
if __name__ == '__main__':
    import time; t = time.time(); limpar(); o = d9.camera(int(sys.argv[2]), int(os.environ.get('AM', 8))); monta(); ci.vive(1.); print('monta', round(time.time()-t, 1), flush=True)
    for i, (m, *V_) in enumerate(eval(sys.argv[3])): modo(m); ms.portao(1.25 if m in ('rua', 'sol') else 0); ms.porta(1.85); d9.mira(o, *V_); t = time.time(); bpy.context.scene.render.filepath = sys.argv[1].replace('.png', f'_{i}.png'); bpy.ops.render.render(write_still=True); print('render', i, round(time.time()-t, 1), flush=True)
