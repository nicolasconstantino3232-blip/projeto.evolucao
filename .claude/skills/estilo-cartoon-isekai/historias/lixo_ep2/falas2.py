"""FALAS DO EPISÓDIO 2, "Gelo na praia". Vozes (ElevenLabs, eleven_v4): narrador Nikolas qFUlzR6oDn8rdvk5O5jr · Nina Bianca HReOQZPV9tH5iTEnSbGo · Valente Thiago Xe4F5v1n6BCIxcAlTJww · guarda Sergio RGbeQtiShYRDVCrd9b9w
Cada corte mostra o que se fala na hora em que se fala."""
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_d, '..', 'lixo_cel')); import dublagem as DB
DB.COR.update(nina='#8df2d2', valente='#a6d8ff', guarda='#ffc8a2', nar=0)
CORTES = [('ferias', 90), ('sal', 134), ('ontem', 86), ('praia', 58), ('castelo', 114), ('essa', 126), ('pe', 240), ('asas', 76), ('voo', 222), ('heroi', 236), ('perto', 130), ('maos', 136), ('sobe', 72), ('luta', 198), ('poca', 176), ('luva', 222), ('escolha', 152)]
INI = {}; _t = 0
for c, n in CORTES: INI[c] = _t; _t += n
TOTAL = _t; s = lambda c, t: INI[c]/30+t
FALAS = [('nar', 'nar1', .06, 2.92, s('ferias', .08), 'Essa .088 é .368 a .448 Nina, .528 / no 1.048 primeiro 1.408 dia 1.928 / de 2.168 FÉRIAS.* 2.328'),
 ('guarda', 'guarda', .02, 2.97, s('sal', .10), 'Põe .075 SAL* .32 no .56 gelo, .76 moça! 1.12 / Gela 1.84 mais 2.12 RÁPIDO!* 2.40'), ('nar', 'nar1', 3.44, 4.72, s('sal', 3.08), 'Durou 3.488 SEIS* 3.848 segundos. 4.088'),
 ('nar', 'nar3', .06, 2.68, s('ontem', .10), 'Ontem, .088 ela .648 FECHOU* .888 / a 1.248 masmorra 1.368 do 1.848 dragão… 2.088'), ('nar', 'nar3', 2.90, 4.66, s('praia', .06), '…e 2.936 foi 3.128 descansar 3.408 / na 3.848 PRAIA.* 4.048'),
 ('nar', 'nar3', 4.86, 8.52, s('castelo', .06), 'Só 4.888 que, 5.128 / quando 5.608 uma 5.848 masmorra 6.008 FECHA…* 6.648 / outra 7.448 ABRE.* 7.928'),
 ('nar', 'nar3', 8.54, 11.28, s('essa', .08), 'E, 8.568 sem 8.968 querer… 9.328 / ela 9.928 abriu 10.168 ESSA.* 10.728'), ('nina', 'nina', 2.42, 3.52, s('essa', 3.02), 'Ah, 2.48 NÃO.* 3.04'),
 ('guarda', 'guarda', 3.62, 5.22, s('pe', .22), 'Calma! 3.68 / Eu 4.48 AJUDO!* 4.64'), ('guarda', 'guarda', 6.04, 7.80, s('pe', 2.30), 'Ih… 6.08 / meu 6.88 PÉ.* 7.20'), ('nar', 'nar1', 14.44, 15.88, s('pe', 4.05), 'O 14.461 gelo 14.568 vai 14.848 SUBINDO.* 15.048'), ('nar', 'nar1', 15.90, 18.35, s('pe', 5.50), 'Quando 15.928 chegar 16.168 / na 16.488 CABEÇA…* 16.648 / acabou. 17.528'),
 ('nar', 'nar1', 18.38, 20.56, s('asas', .10), 'Só 18.408 que 18.568 vocês 18.688 / escolheram 19.208 as 19.768 ASAS!* 20.008'),
 ('nina', 'nina', 4.04, 4.96, s('voo', .14), 'Segura 4.08 em 4.48 MIM!* 4.667'), ('nar', 'nar1', 22.86, 26.25, s('voo', 1.20), 'Só 22.888 que 23.128 asa 23.288 molhada, 23.648 / no 24.488 frio… 24.608 / CONGELA.* 25.368'), ('nina', 'nina', 5.45, 7.56, s('voo', 4.62), 'Tá 5.493 pesando… 5.76 / tá 6.507 PESANDO!* 6.60'),
 ('valente', 'valente', .18, 1.52, s('heroi', .20), 'Deixa .24 com .64 o .76 HERÓI!* .92'), ('nar', 'nar2', 3.47, 5.40, s('heroi', 1.75), 'O 3.501 Valente 3.608 / LAMBEU* 4.088 o 4.568 monstro. 4.768'), ('valente', 'valente', 4.08, 6.72, s('heroi', 3.78), 'Focorro! 4.134 / Grudô 5.361 minha 5.721 LÍNGUA!* 5.921'), ('nina', 'nina', 7.95, 9.06, s('heroi', 6.58), 'Não 8.0 LAMBE.* 8.32'),
 ('guarda', 'guarda', 8.50, 10.42, s('perto', .30), 'Moça… 8.56 / vai 9.60 EMBORA.* 9.76'), ('nina', 'nina', 9.44, 10.24, s('perto', 3.20), '…SAL.* 9.493'),
 ('nar', 'nar2', 11.58, 15.88, s('maos', .10), 'Pra 11.608 virar 11.768 gelo, 12.088 / a 12.648 água 12.728 / tem 13.008 que 13.128 dar 13.248 as 13.368 MÃOS.* 13.568 / E 14.237 o 14.328 SAL* 14.488 / se 14.808 mete 14.968 no 15.208 MEIO. 15.368'),
 ('nina', 'nina', 10.50, 11.46, s('sobe', 1.30), 'FAXINA!* 10.562'), ('nar', 'nar2', 15.96, 21.96, s('luta', .10), 'Ela 15.982 subiu 16.249 com 16.529 / o 16.649 saco 16.769 INTEIRO.* 17.209 / E 18.306 choveu 18.449 SAL!* 18.969 / Ele 19.689 tentou 19.969 se 20.209 juntar. 20.329 / Não 21.321 DEU.* 21.409'),
 ('nar', 'nar2', 21.98, 24.24, s('poca', .10), 'E 22.009 o 22.089 chefão… 22.329 / virou 23.076 POÇA.* 23.449'), ('nina', 'nina', 11.72, 12.56, s('poca', 2.45), 'Limpei. 11.762'), ('guarda', 'guarda', 11.22, 12.72, s('poca', 3.38), 'Eu… 11.28 / AJUDEI?* 12.0'), ('nina', 'nina', 13.44, 14.28, s('poca', 4.92), '…Ajudou. 13.49'),
 ('nar', 'nar2', 24.35, 26.62, s('luva', .10), 'Só 24.382 que 24.489 tinha 24.729 / uma 24.889 coisa 25.289 DENTRO* 25.662 dele. 26.009'), ('nar', 'nar2', 26.63, 28.92, s('luva', 2.50), 'Uma 26.649 LUVA.* 26.889 / Igual 27.716 à 28.089 DELA.* 28.249'), ('nina', 'nina', 14.54, 16.84, s('luva', 4.98), 'Essa 14.562 luva… 14.882 / não 15.682 é 15.922 MINHA.* 16.082'),
 ('nina', 'nina', 16.86, 19.04, s('escolha', .12), 'E 16.882 aí? 16.962 / GELO…* 17.602 / ou 18.349 FORÇA?* 18.482'), ('nar', 'nar2', 32.06, 34.56, s('escolha', 2.44), 'COMENTA* 32.089 aí, 32.489 / que 32.782 a 32.849 parte 32.969 três 33.369 / é 33.769 TUA!* 34.009')]
def bocas(quem, corte, **k): DB.AQ = _d; return DB.bocas(quem, FALAS, INI[corte]/30, dict(CORTES)[corte], **k)
if __name__ == '__main__': print('total', TOTAL, round(TOTAL/30, 1), 's'); [print(c, INI[c], round(INI[c]/30, 2)) for c, _ in CORTES]
