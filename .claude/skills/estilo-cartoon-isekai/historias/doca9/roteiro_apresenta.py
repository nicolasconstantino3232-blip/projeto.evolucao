"""Relógio da apresentação de Doca 9 (94 s, 30 quadros por segundo). Tudo em segundos do filme inteiro; som e legenda leem daqui.
O prólogo (antes.py) vai do quadro 0 ao 1140; o presente (ep1.py) entra no 1140 com o quadro 0 dele. Depois do 2679 é a tela preta do fim."""
PRO, CID, FIM = 1140, 1539, 141; N = PRO+CID+FIM
# fala, começo, texto da legenda em pedaços (| quebra de linha, * palavra em âmbar, / troca de cartão)
FALAS = [('a1', 0.25, 'Antes de tudo isso,|aqui tinha *mar*.'),
 ('a2', 3.84, 'Era o maior *porto*|do mundo./*Nove* docas,/e navio chegando|de todo *lugar*.'),
 ('b1', 10.1, 'Até a noite em que|o *céu* acendeu…/*nove* vezes.'),
 ('c1', 18.5, 'O mar *ferveu*|até sumir./O ar virou *veneno*.'),
 ('d1', 27.0, 'Quem sobrou não tinha|*tijolo*, nem madeira./Só *sucata*.'),
 ('d2', 31.6, 'Então ergueu uma|*cidade* com ela./E, por cima,|fechou o *céu*.'),
 ('e1', 38.3, 'Mas a *radiação* já estava|dentro da gente./E virou *poder*.'),
 ('f1', 47.75, 'Só que o poder *cobra*./Quem usa demais,|*enferruja*…/até virar *parede*.'),
 ('g1', 59.5, 'Isso faz *oitenta* anos./Ninguém nunca *saiu*.'),
 ('g2', 64.2, 'E aqui só existe|uma *lei*:/apareceu um *buraco*|no teto…/você *fecha*.'),
 ('h1', 71.2, 'Esse é o *Téo*./É ele quem *fecha*.')]
CITA = []   # falas só de legenda. A cena do Téo não tem nenhuma: quem fala é o ritmo
NOMES = [(39.05, 41.05, 'TÉO', 'fogo', '#ff8a2c'), (42.10, 44.22, 'LIA', 'raio', '#4fc4ff'), (44.95, 47.40, 'MAGNA', 'magnetismo', '#c07cff')]
TITULO = (55.1, 59.3)
TEO = 70.9; RITMO = (0., .42, .63)   # a cena do parafuso começa aqui; toc… toc-toc
T_BATUCA, T_ESCAPA, T_VOLTA, T_CHAPA, T_PAREDE, T_SELA = (.95, 3.72, 5.02), 5.44, 8.62, 13.62, 14.62, 17.05   # iguais aos de ep1.py
TOC = tuple(90.2+x for x in RITMO)   # na tela preta, o ritmo dele, do outro lado
FECHO = (91.75, 93.9)
# batidas escritas na tela, para quem assiste sem som: (segundo, texto, x, y, tamanho, cor). minúsculo = ele; maiúsculo e âmbar = a parede
BATIDAS = [(TEO+b+x, 'toc', X+(k*62), Y-(k*20), 40, '#fff4dc') for b, X, Y in ((.95, 210, 760), (3.72, 150, 770)) for k, x in enumerate(RITMO)]+[(TEO+5.02, 'toc', 150, 770, 40, '#fff4dc')]+[(TEO+14.62+x, 'TOC', 150+k*40, 560+k*105, 84, '#ffbe3c') for k, x in enumerate(RITMO)]
PAUSA = {'c1': (2.35, 1.39)}   # corta a fala neste segundo do arquivo e abre este silêncio: "o mar ferveu" na imagem do mar, "o ar virou veneno" na de quem tosse
def palavras(k, texto, voz):
    """(palavra, segundo em que começa, linha, cartão). voz/tempos.json guarda onde cada frase e cada palavra começa; sem o tempo das palavras, reparte a frase pelo tamanho delas"""
    import json
    co, ex_ = PAUSA.get(k, (1e9, 0)); J = [(a+(ex_ if a > co else 0), b+(ex_ if b > co else 0), fr, [q+(ex_ if q > co else 0) for q in (r_ or [[]])[0]]) for a, b, fr, *r_ in json.load(open(voz+'/tempos.json'))[k]]; P = [(p, li, c) for c, ct in enumerate(texto.split('/')) for li, l_ in enumerate(ct.split('|')) for p in l_.split()]; on = []; n = 0
    for a, b, fr, real in J:
        m = len(fr.split()); L = P[n:n+m]; assert ' '.join(p.replace('*', '') for p, _, _ in L) == fr, (k, fr, L); pe = [len(p.strip('*,.:;…'))+1.2+(1.5 if p.rstrip('*')[-1] == ',' else 0) for p, _, _ in L]; u = 0
        for x in pe: on.append(a+(b-a)*u/sum(pe)); u += x
        if real: on[-m:] = real   # tempo de verdade de cada palavra, quando a gravação tem
        n += m
    return [(p, o_, li, c) for (p, li, c), o_ in zip(P, on)], J[-1][1]
