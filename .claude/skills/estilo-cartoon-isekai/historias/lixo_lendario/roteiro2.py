"""Ordem e duração (quadros, 30 por segundo) das cenas do episódio 1, "Sessenta segundos". Fonte única para render, som e montagem."""
ORDEM = (('boca', 186), ('bicho', 138), ('balde', 72), ('espada', 123), ('cel', 99), ('portao', 93), ('olha', 45), ('ninguem', 123), ('clang', 66), ('viu', 75), ('grade', 135), ('saco', 99), ('conserto', 165), ('zero', 114), ('patada', 72), ('sabao', 76), ('saida', 70), ('patina', 90), ('junta', 96), ('bote', 60), ('varrida', 72), ('luz', 111), ('poder', 165), ('credito', 120), ('escolha', 228))
INI = {}; _k = 0
for _n, _q in ORDEM: INI[_n] = _k/30; _k += _q
FIM = _k/30
# falas: chave, cena, segundo dentro da cena, volume
FALAS = (('e_nove', 'boca', .45, 1.), ('e_ganho', 'bicho', .40, 1.), ('e_lixo', 'espada', 1.12, 1.), ('e_faltam', 'cel', .20, 1.), ('e_guarda', 'portao', 1.42, .85), ('e_ninguem', 'ninguem', 2.40, 1.), ('e_viu', 'viu', .42, .9), ('e_sem', 'grade', 1.10, 1.), ('e_disso', 'saco', 1.02, 1.), ('e_nao', 'conserto', 4.18, 1.), ('p_susto', 'zero', 2.65, .55), ('p_oi', 'zero', 3.02, 1.05), ('p_ha', 'saida', 1.13, .85), ('p_sabao', 'saida', 1.49, 1.), ('e_sopro', 'junta', .06, .6), ('e_ha', 'varrida', .30, 1.), ('e_limpo', 'luz', 2.66, 1.), ('e_poder', 'poder', 2.20, 1.), ('e_luz', 'credito', .95, 1.), ('e_quer', 'escolha', 1.30, 1.))
if __name__ == '__main__': print(_k, 'quadros', round(FIM, 1), 's'); [print(n, round(t, 2)) for n, t in INI.items()]
