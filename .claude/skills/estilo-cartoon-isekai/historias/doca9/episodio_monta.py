"""Junta o começo do episódio 1 inteiro: passado + poderes + voo + Téo no teto + a parte de jogo (que já vem com a tela de jogo desenhada).
python episodio_monta.py <jpg do prólogo> <jpg do presente até o quadro 671> <jpg do teto 672…1448> <jpg do jogo 0000…> <som.wav> <saida.mp4> [quadros,de,teste → jpg]"""
import sys, os; AQ_ = os.path.dirname(os.path.abspath(__file__)); JA_, JC_, JT_, JJ_, SOM_, SAI_ = sys.argv[1:7]; SO_ = [int(x) for x in sys.argv[7].split(',')] if len(sys.argv) > 7 else None
X = open(os.path.join(AQ_, 'apresenta_monta.py')).read(); sys.argv = ['x', JA_, JC_, SOM_, SAI_]; G = globals(); exec(compile(X[:X.index("def um(f):")], os.path.join(AQ_, 'apresenta_monta.py'), 'exec'), G)
TROCA, ABERTO, NJ = PRO+672, PRO+1449, len([a for a in os.listdir(JJ_) if a.endswith('.jpg') and len(a) == 8]); NT = ABERTO+NJ
PRETO = {0: (14, 0), PRO: (5, 5), PRO+285: (4, 4), PRO+492: (7, 4)}; R3 = (0., .42, .63); T0, T1, T2, T_TOC = .95, 3.42, 4.72, 12.15
BATIDAS = [(TEO+T0+x, 'toc', 470+k*84, 300-k*16, 44, '#fff4dc') for k, x in enumerate(R3)]+[(TEO+T1+x, 'toc', 128+k*70, 800+k*52, 44, '#fff4dc') for k, x in enumerate(R3)]+[(TEO+T2, 'toc', 128, 800, 44, '#fff4dc')]+[(TEO+T_TOC+x, 'TOC', 205+k*165, 150+k*62, 92, '#ffbe3c') for k, x in enumerate(R3)]   # minúsculo = ele; grande e âmbar = o buraco
def um(f):
    t = f/30
    if f >= ABERTO: im = cv2.imread(f'{JJ_}/{f-ABERTO:04d}.jpg'); assert im is not None, f; im = im[..., ::-1]; k = .80*max(0, 1-(f-ABERTO)/7)**1.5; return (im*(1-k)+np.array((255, 252, 244))*k+.5).astype(np.uint8) if k > 0 else im   # sai do branco com o olho se acostumando
    im = cv2.imread(f'{JA}/{f:03d}.jpg' if f < PRO else f'{JC}/{f-PRO:03d}.jpg' if f < TROCA else f'{JT_}/{f-PRO:03d}.jpg'); assert im is not None, f; im = im[..., ::-1].astype(np.float32)/255
    if f >= ABERTO-13: k = .97*((f-ABERTO+14)/13)**1.6; im = np.clip(im*(1+.6*k), 0, 1)*(1-k)+np.array((1., .99, .955), np.float32)*k   # a luz de fora engole a tela: branco, não cinza
    for q, (en, sa) in PRETO.items():
        if en and q <= f < q+en: im = im*suave((f-q+1)/en)
        if sa and q-sa <= f < q: im = im*suave((q-f)/(sa+1))
    return (np.clip(legenda(batidas(nomes(titulo(im, f), t), t), t), 0, 1)*255+.5).astype(np.uint8)
if __name__ == '__main__':
    if SO_: [cv2.imwrite(f'{SAI_}_{f:04d}.jpg', um(f)[..., ::-1], [1, 92]) for f in SO_]; sys.exit()
    from multiprocessing import Pool; cv2.setNumThreads(1); de = int(os.environ.get('DE', 0)); N = NT
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', str(de/30), '-i', SOM_, '-c:v', 'libx264', '-crf', '22', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-t', str((N-de)/30), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '224k', '-movflags', '+faststart', '-shortest', SAI_], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get('NUCLEOS', 4))) as P_: [p.stdin.write(x.tobytes()) for x in P_.imap(um, range(de, N), 4)]
    p.stdin.close(); p.wait(); print('vídeo', SAI_, N-de, 'quadros', os.path.getsize(SAI_)//1024, 'KB')
