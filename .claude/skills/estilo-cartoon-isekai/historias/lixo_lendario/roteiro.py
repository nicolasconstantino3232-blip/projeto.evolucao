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
 ('escolha', 7.0, 'A imagem congela. A: VENDER. B: GUARDAR.')]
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
# PLANOS: (de, até, passo). passo 2 = cena calma, renderiza um quadro sim e um não (o do meio sai da rede quadro_do_meio); passo 1 = golpe, corrida, coisa voando. Cada corte de câmera começa um plano novo; "junta" = mesmo plano contínuo do anterior
PLANOS = dict(cidade=[(0, 5.2, 2), (5.2, 6.7, 1), (6.7, 8, 1)], dragao=[(0, 1.3, 2), (1.3, 3.6, 1, 'junta')], pose=[(0, 4.3, 2)], porta=[(0, .2, 2), (.2, .93, 1, 'junta'), (.93, 1.95, 2, 'junta'), (1.95, 4.7, 2)], relogio=[(0, 3.1, 2), (3.1, 6.1, 2)], espada=[(0, 4.1, 2), (4.1, 4.6, 1, 'junta')], celular=[(0, 2.6, 2), (2.6, 8, 2)], saco=[(0, 1.95, 2), (1.95, 2.3, 1, 'junta'), (2.3, 2.9, 2, 'junta'), (2.9, 3.9, 1, 'junta')], portao=[(0, 2.6, 2), (2.6, 4.1, 1), (4.1, 7.1, 2)], zero=[(0, 5.7, 2)], fogo=[(0, 3.4, 1)], encaixe=[(0, 2.3, 2), (2.3, 3.3, 1, 'junta'), (3.3, 5, 2, 'junta')], varrida=[(0, 1.4, 2), (1.4, 2.4, 1, 'junta'), (2.4, 4.2, 2, 'junta')], apagada=[(0, 3.9, 2), (3.9, 6.3, 2)], terno=[(0, 2.3, 2), (2.3, 6.2, 2), (6.2, 9.35, 2), (9.35, 10.5, 2)], susto=[(0, 2.6, 2)], escolha=[(0, 2.4, 2)])
def lista(cena):
    """[(quadro do filme, tempo na cena, renderiza?, número do plano)]: o primeiro e o último quadro de cada plano são sempre renderizados"""
    import math; a = CENAS[cena][0]; L = []; n = 0
    for k, (x, y, p, *j) in enumerate(PLANOS[cena]):
        n += (not j) and k > 0; i0, i1 = math.ceil((a+x)*30-1e-6), math.ceil((a+y)*30-1e-6); L += [[i, round(i/30-a, 6), (i-i0) % p == 0, n] for i in range(i0, i1)]
    for k, l in enumerate(L):
        if k == 0 or k == len(L)-1 or L[k-1][3] != l[3] or L[k+1][3] != l[3]: l[2] = True
    return [tuple(l) for l in L]
if __name__ == '__main__': t = {c: (sum(l[2] for l in lista(c)), len(lista(c))) for c in CENAS}; print(t, sum(a for a, b in t.values()), 'de', sum(b for a, b in t.values()))
# câmera lenta: (do quadro, até o quadro, desenhos por quadro). Os quadros a mais são criados na montagem; som e corte acompanham por estica()
LENTO = [(322, 326, 2), (326, 332, 3), (332, 334, 2)]
def estica(t):
    """segundo do roteiro → segundo no vídeo pronto"""
    q = t*30; return (q+sum((n-1)*max(0., min(q, b)-a) for a, b, n in LENTO))/30
def extras(i):
    """frações entre o quadro i e o i+1 que entram no vídeo"""
    for a, b, n in LENTO:
        if a <= i < b: return [k/n for k in range(1, n)]
    return []
