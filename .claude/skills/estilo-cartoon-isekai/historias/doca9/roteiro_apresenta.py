"""Relógio da apresentação de Doca 9 (84,5 s, 30 quadros por segundo). Tudo em segundos do filme inteiro; som e legenda leem daqui.
O prólogo (antes.py) vai do quadro 0 ao 1140; o presente (ep1.py) entra no 1140 com o quadro 0 dele. Depois do 2427 é a tela preta do fim."""
PRO, CID, FIM = 1140, 1287, 108; N = PRO+CID+FIM
# fala, começo, texto da legenda em pedaços (| quebra de linha, * palavra em âmbar, / troca de cartão)
FALAS = [('a1', 0.35, 'Antes de tudo isso,|aqui tinha *mar*.'),
 ('a2', 3.6, 'Era o maior *porto*|do mundo./*Nove* docas,/e navio chegando|de todo *lugar*.'),
 ('b1', 10.1, 'Até a noite em que|o *céu* acendeu…/*nove* vezes.'),
 ('c1', 18.5, 'O mar *ferveu*|até sumir./O ar virou *veneno*.'),
 ('d1', 27.0, 'Quem sobrou não tinha|*tijolo*, nem madeira./Só *sucata*.'),
 ('d2', 31.6, 'Então ergueu uma|*cidade* com ela./E, por cima,|fechou o *céu*.'),
 ('e1', 38.3, 'Mas a *radiação* já estava|dentro da gente./E virou *poder*.'),
 ('f1', 47.75, 'Só que o poder *cobra*./Quem usa demais,|*enferruja*…/até virar *parede*.'),
 ('g1', 59.5, 'Isso faz *oitenta* anos./Ninguém nunca *saiu*.'),
 ('g2', 64.2, 'E aqui só existe|uma *lei*:/apareceu um *buraco*|no teto…/você *fecha*.'),
 ('h1', 71.2, 'Esse é o *Téo*./É ele quem *fecha*.')]
CITA = [(74.45, 76.15, '…tem alguém|aí *dentro*?')]   # fala do Téo: só legenda
NOMES = [(38.95, 41.05, 'TÉO', 'fogo', '#ff8a2c'), (41.55, 44.20, 'LIA', 'raio', '#4fc4ff'), (45.00, 47.40, 'MAGNA', 'magnetismo', '#c07cff')]
TITULO = (55.1, 59.3)
TOC = (81.55, 81.77, 81.99)   # três batidas do lado de fora, na tela preta
FECHO = (82.75, 84.5)
PAUSA = {'c1': (2.03, 1.72)}   # corta a fala neste segundo do arquivo e abre este silêncio: "o mar ferveu" na imagem do mar, "o ar virou veneno" na de quem tosse
def palavras(k, texto, voz):
    """(palavra, segundo em que começa, linha, cartão). Cada fala foi gravada frase por frase (voz/tempos.json guarda onde cada uma começa e acaba); dentro da frase reparte pelo tamanho das palavras"""
    import json
    co, ex_ = PAUSA.get(k, (1e9, 0)); J = [(a+(ex_ if a > co else 0), b+(ex_ if b > co else 0), fr) for a, b, fr in json.load(open(voz+'/tempos.json'))[k]]; P = [(p, li, c) for c, ct in enumerate(texto.split('/')) for li, l_ in enumerate(ct.split('|')) for p in l_.split()]; on = []; n = 0
    for a, b, fr in J:
        m = len(fr.split()); L = P[n:n+m]; assert ' '.join(p.replace('*', '') for p, _, _ in L) == fr, (k, fr, L); pe = [len(p.strip('*,.:;…'))+1.2+(1.5 if p.rstrip('*')[-1] == ',' else 0) for p, _, _ in L]; u = 0
        for x in pe: on.append(a+(b-a)*u/sum(pe)); u += x
        n += m
    return [(p, o_, li, c) for (p, li, c), o_ in zip(P, on)], J[-1][1]
