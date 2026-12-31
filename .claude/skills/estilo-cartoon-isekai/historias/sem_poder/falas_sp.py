"""FALAS DE SEM PODER, episódio 1, cena da luta. Vozes (ElevenLabs, eleven_v4): narrador Nikolas qFUlzR6oDn8rdvk5O5jr · Gael Pedro nttpiX4gdPfWKzBEKOzX · Ravi Zel O4zHchxaTYyyLhoM3tNt · diretora (e a Dora, quando imita) Karine JGtej6zmb7gr7TwbIdRU
Cada corte mostra o que o narrador fala na hora em que ele fala (regra K47)."""
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_d, '..', 'lixo_cel')); import dublagem as DB
DB.COR.update(gael='#f6e08a', ravi='#a6d8ff', dora='#e6d6ff')
CORTES = [('desafio', 136), ('fuga', 250), ('tres', 92), ('cola', 78), ('dora', 50), ('cai', 105), ('gigante', 125), ('otto', 116), ('desmonta', 120), ('fama', 80)]
INI = {}; _t = 0
for c, n in CORTES: INI[c] = _t; _t += n
TOTAL = _t; s = lambda c, t: INI[c]/30+t
FALAS = [('gael', 'gael', .04, 1.44, s('desafio', .12), 'Mexe .16 em .48 MIM,* .60 então! 1.01'), ('nar', 'nar', .02, 3.0, s('desafio', 1.55), 'Mentira .088 GRANDE* .648 / sempre 1.208 chama 1.768 / briga 2.168 GRANDE.* 2.488'),
 ('ravi', 'ravi', .08, 1.92, s('fuga', .10), 'Dá .12 pra… .60 CONVERSAR?* 1.12'), ('nar', 'nar', 3.20, 6.50, s('fuga', 2.15), 'E 3.27 o 3.328 Ravi 3.408 / só 3.848 sabia 4.008 fazer 4.328 / UMA* 4.728 coisa: 5.128 / FUGIR!* 5.768'), ('gael', 'gael', 2.0, 2.94, s('fuga', 5.75), 'Para 2.04 de 2.28 FUGIR!* 2.40'), ('ravi', 'ravi', 2.44, 3.52, s('fuga', 7.0), 'Ai, 2.50 ai, 2.88 AI!* 3.25'),
 ('nar', 'nar', 6.60, 9.50, s('tres', .08), 'Só 6.729 que 6.889 TRÊS* 7.209 pessoas 7.529 / não 8.169 iam 8.409 deixar 8.609 / ele 8.889 APANHAR.* 9.089'),
 ('nar', 'nar', 9.74, 11.10, s('cola', .06), 'O 9.833 Bento… 9.929 / GRUDA.* 10.60'), ('nar', 'nar', 11.36, 12.12, s('dora', .04), 'A 11.449 Dora… 11.609'), ('dora', 'dora', .04, .84, s('dora', .84), 'GAEL!* .08'),
 ('gael', 'gael', 3.62, 4.46, s('cai', .14), 'DIRETORA?!* 3.70'), ('ravi', 'ravi', 4.22, 4.98, s('cai', 2.62), '…FUNCIONOU?* 4.28'),
 ('nar', 'nar', 12.28, 14.60, s('gigante', .08), 'E 12.409 o 12.492 Gael… 12.572 / PERDEU* 13.292 a 13.772 paciência. 13.892'), ('gael', 'gael', 4.92, 5.70, s('gigante', 2.45), 'CHEGA!* 4.98'),
 ('nar', 'nar', 14.92, 15.70, s('otto', .06), 'Faltava 14.972 UM.* 15.452'), ('nar', 'nar', 15.88, 16.50, s('otto', .98), 'O 15.985 OTTO.* 16.10'), ('nar', 'nar', 16.72, 18.52, s('otto', 1.82), 'O 16.785 poder 16.892 dele… 17.212 / é 17.852 CHEIRO.* 18.0'),
 ('nar', 'nar', 18.80, 20.90, s('fama', .12), 'E 18.895 todo 19.215 mundo 19.455 / achou 19.775 que 20.095 / foi 20.255 o 20.388 RAVI.* 20.495')]
def bocas(quem, corte, **k): DB.AQ = _d; return DB.bocas(quem, FALAS, INI[corte]/30, dict(CORTES)[corte], **k)
