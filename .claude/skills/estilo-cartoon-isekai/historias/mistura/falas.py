"""DUBLAGEM da cena do refeitório. Vozes (ElevenLabs, eleven_v4): narrador Nikolas qFUlzR6oDn8rdvk5O5jr ([confident, lively storyteller, natural male pitch, amused]: 172 Hz, sobe e desce de 115 a 268) · Maya Shaiane h8kzD6SXQDNXVWapDkfs · Gael Pedro nttpiX4gdPfWKzBEKOzX ([annoyed, firm, sarcastic teenager, wide awake]) · Ravi Zel O4zHchxaTYyyLhoM3tNt ([friendly teenager, a bit nervous, clear voice])
O usuário reprovou o narrador grave e seco (91 Hz, quase sem variar): "muito baixa e com sono". Pedir "excited, high energy, loud" passa do ponto: 239 Hz, gritado."""
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_d, '..', 'lixo_cel')); import dublagem as DB
DB.AQ = _d; DB.COR.update(maya='#ffb48a', gael='#f6e08a', ravi='#a6d8ff')
CORTES = [('cadeira', 153), ('suco', 80), ('pao', 64), ('briga', 96), ('regra', 134)]; INI = {}; _t = 0
for c, n in CORTES: INI[c] = _t; _t += n
TOTAL = _t; s = lambda c, t: INI[c]/30+t
FALAS = [('nar', 'nar', .14, 1.90, .15, 'Só .18 sobrou .42 UMA* .97 cadeira. 1.29'), ('nar', 'nar', 2.44, 3.98, 1.98, 'Bem 2.48 no 2.73 meio 3.05 / da 3.37 BRIGA.* 3.53'),
 ('ravi', 'ravi', .02, 1.24, 3.62, 'Esse .06 lugar .34 / tá .65 LIVRE?* .77'),
 ('maya', 'maya', .08, 1.86, s('suco', .72), 'Tem .10 AREIA* .322 / no .80 meu .92 suco! 1.30'), ('gael', 'gael', .03, 1.76, s('pao', .32), 'Tem .06 CARVÃO* .32 / no .92 meu 1.04 pão. 1.36'),
 ('maya', 'maya', 4.08, 4.94, s('briga', .10), 'Foi 4.12 VOCÊ!* 4.40'), ('gael', 'gael', 2.52, 3.68, s('briga', 1.12), 'Foi 2.56 sem 2.80 QUERER.* 3.04'), ('ravi', 'ravi', 1.98, 2.62, s('briga', 2.45), 'Ih… 2.04'),
 ('nar', 'nar', 4.32, 5.94, s('regra', .10), 'A 4.36 regra 4.49 / tá 4.89 na 5.05 PAREDE:* 5.17'), ('nar', 'nar', 5.95, 8.23, s('regra', 1.80), 'elementos 5.98 / NÃO* 6.97 se 7.29 misturam. 7.40')]
def bocas(quem, corte, **k): return DB.bocas(quem, FALAS, INI[corte]/30, dict(CORTES)[corte], **k)
