"""CAPA DO EPISÓDIO 2: python capa2.py <quadro da cena capa> saida.png. Rosto e título no miolo 3:4, que é o que a grade do perfil mostra."""
import sys; from monta2 import *
def capa(a, sai):
    im = cv2.resize(cv2.imread(a), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)[..., ::-1]/255; im += (im-cv2.GaussianBlur(im, (0, 0), 2.))*.6; g = im.mean(2, keepdims=True); im = (g+(im-g)*1.10).clip(0, 1); yy = np.linspace(0, 1, H)[:, None, None]; im = im*(1-.55*np.clip((yy-.68)/.24, 0, 1)); im = im*(1-.25*np.clip((.20-yy)/.2, 0, 1))
    T = Tela(); grito(T, 'LIXO', 300, 420, 180, 0, 1, ('#ffffff', '#ffe08a')); grito(T, 'LENDÁRIO', 925, 420, 180, 0, 1, ('#fff2b8', '#ffb02e')); grito(T, 'FÉRIAS?', 720, 1830, 330, -4, 1, ('#ffffff', '#58c8ff')); grito(T, 'Durou 6 segundos', 720, 2050, 128, 0, 1, ('#ffffff', '#ffe08a')); etiqueta(T, 720, 2200, 'EPISÓDIO 2', 84, '#ffdc62')
    im = T.texto_por_cima(T.junta(im)); cv2.imwrite(sai, cv2.resize((im.clip(0, 1)[..., ::-1]*255).round().astype('uint8'), (1080, 1920), interpolation=cv2.INTER_AREA))
capa(*sys.argv[1:3])
