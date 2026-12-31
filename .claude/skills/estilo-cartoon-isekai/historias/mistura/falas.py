"""DUBLAGEM da cena do refeitório. Vozes (ElevenLabs, eleven_v4): narrador Miguel CnEjAO8AoeKlqOCv9Ink · Maya Shaiane h8kzD6SXQDNXVWapDkfs · Gael Pedro nttpiX4gdPfWKzBEKOzX · Ravi Caio Vo3lgHqRkD6mBfAYzAGm"""
import os, sys; _d = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_d, '..', 'lixo_cel')); import dublagem as DB
DB.AQ = _d; DB.COR.update(maya='#ffb48a', gael='#f6e08a', ravi='#a6d8ff')
CORTES = [('cadeira', 153), ('suco', 80), ('pao', 64), ('briga', 96), ('regra', 134)]; INI = {}; _t = 0
for c, n in CORTES: INI[c] = _t; _t += n
TOTAL = _t; s = lambda c, t: INI[c]/30+t
FALAS = [('nar', 'nar', .20, 1.98, .15, 'Só .24 sobrou .48 UMA* 1.12 cadeira. 1.44'), ('nar', 'nar', 2.62, 4.06, 1.95, 'Bem 2.80 no 3.04 meio 3.28 / da 3.52 BRIGA.* 3.68'),
 ('ravi', 'ravi', 3.80, 5.06, 3.62, 'Esse 3.84 lugar 4.12 / tá 4.48 LIVRE?* 4.64'),
 ('maya', 'maya', .08, 1.86, s('suco', .72), 'Tem .10 AREIA* .322 / no .80 meu .92 suco! 1.30'), ('gael', 'gael', .08, 1.70, s('pao', .32), 'Tem .10 CARVÃO* .40 / no .84 meu .96 pão. 1.28'),
 ('maya', 'maya', 4.08, 4.94, s('briga', .10), 'Foi 4.12 VOCÊ!* 4.40'), ('gael', 'gael', 3.52, 4.46, s('briga', 1.10), 'Foi 3.56 sem 3.72 QUERER.* 4.0'), ('ravi', 'ravi', 6.30, 6.74, s('briga', 2.35), 'Ih… 6.36'),
 ('nar', 'nar', 4.94, 6.18, s('regra', .12), 'A 5.02 regra 5.12 / tá 5.44 na 5.60 PAREDE:* 5.80'), ('nar', 'nar', 6.58, 8.52, s('regra', 1.50), 'elementos 6.66 / NÃO* 7.60 se 7.84 misturam. 8.08')]
def bocas(quem, corte, **k): return DB.bocas(quem, FALAS, INI[corte]/30, dict(CORTES)[corte], **k)
