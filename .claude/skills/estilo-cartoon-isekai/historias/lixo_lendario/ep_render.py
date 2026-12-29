"""Renderiza o episódio 1 inteiro. python ep_render.py <pasta> <largura> <amostras> [cena1,cena2] [passo] [fase]  → <pasta>/<cena>_NNN.exr, 30 por segundo. Pula quadro pronto.
MATERIA_CACHE=<pasta> guarda as texturas assadas entre uma execução e outra."""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); B_ = sys.argv[:]; AQ_ = os.path.dirname(os.path.abspath(__file__)); D_, W_, AM_ = B_[1], int(B_[2]), int(B_[3]); QUE = (B_[4] if len(B_) > 4 and B_[4] else ','.join(n for n, _ in __import__('roteiro2').ORDEM)).split(','); PA, FA = int(B_[5]) if len(B_) > 5 else 1, int(B_[6]) if len(B_) > 6 else 0
os.makedirs(D_, exist_ok=True); sys.argv = [AQ_+'/filme.py', D_, 'nada', str(W_), str(AM_)]; sys.path.insert(0, AQ_); __file__ = AQ_+'/filme.py'; T0 = time.time(); exec(open(__file__).read().split("if __name__ == '__main__':")[0])
import figurino; figurino.corpos(NI, VL, TE)
for h in (NI, VL, TE): em(h, (0, 3, 0), 0., maoE=(-.30, -.10, .80), maoD=(.26, -.24, 1.02))
figurino.veste(('nina', 'valente', 'terno')); figurino.cenario(); exec(open(AQ_+'/prova.py').read()); import pecas; pc.escova = pecas.escova; pecas.MT.update(pc.MT) if pc is not pecas else None; exec(open(AQ_+'/ep.py').read()); DUR.update(DUR_)
import roteiro2; NQ = dict(roteiro2.ORDEM); assert all(abs(NQ[n]-DUR[n]*30) < 1.01 for n in NQ), [(n, NQ[n], DUR[n]*30) for n in NQ]
c_ = sc.cycles; c_.samples = AM_; c_.max_bounces = 3; c_.diffuse_bounces = 1; c_.glossy_bounces = 2; c_.transmission_bounces = 2; c_.transparent_max_bounces = 64; c_.use_denoising = True; c_.use_adaptive_sampling = False; r.use_persistent_data = True; r.resolution_x, r.resolution_y = W_, round(W_*16/9); r.use_border = False; f_ = r.image_settings; f_.media_type = 'IMAGE'; f_.file_format = 'OPEN_EXR'; f_.color_depth = '16'; f_.color_mode = 'RGB'; print('montado', round(time.time()-T0), flush=True)
MEUS = ('brasa_', 'po_', 'entulho', 'jato_o', 'gota', 'bd_')
def quadro(n, i, saida):
    [pc.some(o) for o in PROP.values()]; [setattr(h.raiz, 'location', (0, 0, -300)) for h in GENTE.values()]; [setattr(o.data, 'energy', 0.) for k, o in ms._L.items() if k.startswith('x_')]; DG.mostra(False); [setattr(o, 'hide_render', True) for o in bpy.data.objects if o.name.startswith(MEUS)]
    globals()['p_'+n](i/30); c_.seed = i % 7; r.filepath = saida; bpy.ops.render.render(write_still=True)
for n, i in [(n, i) for f in ((0, 2, 1, 3) if PA == 1 else (0,)) for n in QUE for i in range(FA+f, NQ[n], 4 if PA == 1 else PA)]:   # primeiro 1 em cada 4 quadros do filme todo: erro de cena aparece cedo
    f = f'{D_}/{n}_{i:03d}.exr'
    if os.path.exists(f): continue
    t = time.time(); quadro(n, i, f+'.tmp.exr'); os.replace(f+'.tmp.exr', f); print(n, i, round(time.time()-t, 1), flush=True)
print('FEITO', flush=True)
