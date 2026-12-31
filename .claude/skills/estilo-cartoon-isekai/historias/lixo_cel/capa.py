"""MONTA A CAPA: python capa.py <pasta com arte/> saida.png [largura]. Junta cenário, dragão, Nina, os dois poderes, o nome da série e a pergunta. Texto e rosto ficam no miolo 3:4, que é o que aparece na grade do perfil."""
from parte4 import *
def ef_capa(T, f, C):
    raios_sol(T, f, .5); x, y, m = C.p(f, 'boca'); T.claro(x, y, m*.45, '#ff8a2a', .45); T.claro(1006, 808, 70, '#ffd24a', .75)
    for n, l in (('fogo', -1), ('asas', 1)):
        X, Y, M = C.p(f, n); X = 720+l*478; Y -= 10; orbe(T, 12, X, Y, M, n, 1.32); T.faiscas(X, Y, .22, 14, .6, 7)
A.ef_capa = ef_capa; P = A.P
def capa(pa, sai, larg_=1080):
    A._f, A._PA, A._CO = 1, pa, 'capa'; A._C = A.Ctx(pa, 'arte'); A.compoe((pa, 'capa', 'arte', 1)); im = P.lin(cv2.imread(f'{pa}/x_capa/c0001.jpg')[..., ::-1].astype(np.float32)/255).astype(np.float32); im = P.final(P.srg(im).astype(np.float32), 0)
    g = im.mean(2, keepdims=True); im = (g+(im-g)*1.10).clip(0, 1); im = im+(im*im*(3-2*im)-im)*.45; yy = np.linspace(0, 1, H)[:, None, None]; im = im*(1-.45*np.clip((yy-.62)/.30, 0, 1)-.30*np.clip((.24-yy)/.24, 0, 1)); T = Tela()
    grito(T, 'LIXO', 296, 440, 186, 0, 1, ('#ffffff', '#ffe08a')); grito(T, 'LENDÁRIO', 925, 440, 186, 0, 1, ('#fff2b8', '#ffb02e'))
    grito(T, 'FOGO', 345, 1915, 262, 3, 1, ('#ffe2a0', '#ff5a1a')); grito(T, 'ASAS', 1095, 1915, 262, -3, 1, ('#ffffff', '#58b8ff')); grito(T, 'OU', 720, 1930, 120, 0, 1, ('#ffffff', '#ffffff')); etiqueta(T, 720, 2135, 'EPISÓDIO 1  ·  VOCÊ ESCOLHE', 84, '#ffdc62')
    im = T.texto_por_cima(T.junta(im)); cv2.imwrite(sai, cv2.resize((im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), (larg_, larg_*16//9), interpolation=cv2.INTER_AREA))
if __name__ == '__main__': capa(sys.argv[1], sys.argv[2], int((sys.argv[3:] or [1080])[0]))
