"""LIXO LENDÁRIO, episódio 1: roteiro com os tempos (segundos). Imagem, som e legenda leem daqui.
CENAS = nome: (início, duração, o que se vê) · FALAS = (chave, quem, início) · TX = texto de cada fala, * marca a palavra em âmbar e | quebra a legenda"""
import json, os
AQ = os.path.dirname(os.path.abspath(__file__))
_C = [
 ('cidade', 8.0, 'Pôr do sol. O drone cruza a avenida e desce até o castelo em cara de dragão que rasgou o asfalto. Multidão, telão, tapete vermelho. Valente corre para o portão.'),
 ('dragao', 3.6, 'O dragão ergue o pescoço e ruge. Valente corre, salta e bate.'),
 ('pose', 4.3, 'Valente faz pose do lado do dragão caído. Chovem moedas.'),
 ('porta', 4.7, 'Silêncio. Uma portinha abre na parede. Entra a Nina, de avental, vassoura e saco de lixo.'),
 ('relogio', 6.1, 'O salão inteiro: ela varre, miúda, do lado do dragão morto. O relógio começa a cair de 10:00.'),
 ('espada', 4.6, 'Close: ela segura meia espada. A etiqueta do jogo diz LIXO, R$ 0,50.'),
 ('celular', 8.0, 'O celular rachado: LEILÃO EM 10 DIAS, FALTAM R$ 20.000. Ela faz a conta nos dedos.'),
 ('saco', 3.9, 'O saco de lixo treme sozinho. Dois cacos se puxam lá dentro, com faísca azul. 02:00.'),
 ('portao', 7.1, 'Valente, do lado de fora, fecha o portão. Nina corre e bate nas grades. Trancada.'),
 ('zero', 5.7, '00:03, 00:02, 00:01, 00:00. As tochas apagam. Atrás dela, dois olhos abrem.'),
 ('fogo', 3.4, 'O dragão ruge e cospe fogo. Ela corre e mergulha atrás de uma coluna.'),
 ('encaixe', 5.0, 'Os dois cacos voam e grudam na vassoura. ITEM LENDÁRIO: VASSOURA DO FIM.'),
 ('varrida', 4.2, 'O dragão dá o bote. Ela dá uma varrida só. Ele vira poeira de luz.'),
 ('apagada', 6.3, 'O portão se abre sozinho e o sol entra. MASMORRA APAGADA. PRIMEIRA VEZ NA HISTÓRIA.'),
 ('terno', 10.5, 'Palmas lentas. Um homem de terno na luz do portão, com uma maleta.'),
 ('susto', 2.6, 'Nina aperta a vassoura. Ele ofereceu exatamente o que ela deve.'),
 ('escolha', 5.8, 'A imagem congela. A: VENDER. B: GUARDAR.')]
CENAS, _t = {}, 0.
for n_, d_, x_ in _C: CENAS[n_] = (round(_t, 3), d_, x_); _t += d_
FIM = round(_t, 3)
TX = dict(n0='Toda semana, uma *masmorra*|brota no meio da cidade.|E os *heróis…*|entram pela frente.',
 h1='Mais um pro *Valente!*|Quem é o maior? Quem é?!', h2='Fecha logo, fecha logo!|Eu tenho *entrevista*|em cinco minutos!',
 n1='Eles matam o dragão…|eu *limpo.*', n2='Em *dez minutos,*|o dragão renasce.|Quem ainda estiver|aqui dentro…|vira *lixo* também.', n3='Espada quebrada.|*Cinquenta centavos.*|Que luxo.',
 n4='A minha oficina vai|a *leilão* em dez dias.|Faltam *vinte mil* reais.|Ou seja… quarenta mil|*espadas.*', n5='Ué… desde quando|*lixo* se mexe?', n6='Ei! EI!|Tem *gente* aqui dentro!', n7='Eu não ouvi isso…|eu *não ouvi* isso…',
 n8='Lixo… com *lixo…*', n9='Eu só… *varri.*', n10='Como você sabe|quanto eu *preciso?*', n11='E agora?|O que *eu* faço?', t1='Uma masmorra *apagada…*|Isso nunca aconteceu.', t2='*Vinte mil* reais.|Pela vassoura.|*Agora.*')
FALAS = [(k, q, round(CENAS[c][0]+a, 3)) for k, q, c, a in (('n0', 'nina', 'cidade', 1.3), ('h1', 'valente', 'pose', .3), ('n1', 'nina', 'porta', 1.2), ('n2', 'nina', 'relogio', .4), ('n3', 'nina', 'espada', .4), ('n4', 'nina', 'celular', .4), ('n5', 'nina', 'saco', .9), ('h2', 'valente', 'portao', .2), ('n6', 'nina', 'portao', 4.4), ('n7', 'nina', 'zero', 2.6), ('n8', 'nina', 'encaixe', .7), ('n9', 'nina', 'apagada', 4.2), ('t1', 'terno', 'terno', 2.4), ('t2', 'terno', 'terno', 6.5), ('n10', 'nina', 'susto', .3), ('n11', 'nina', 'escolha', .5))]
TEMPOS = json.load(open(AQ+'/voz/tempos.json')) if os.path.exists(AQ+'/voz/tempos.json') else {}
