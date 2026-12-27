"""Relógio da apresentação de Doca 9 (80 s, 30 quadros por segundo). Tudo em segundos do filme inteiro; som e legenda leem daqui.
O prólogo (antes.py) vai do quadro 0 ao 1005; o presente (ep1.py) entra no 1005 com o quadro 0 dele. Depois do 2292 é a tela preta do fim."""
PRO, CID, FIM = 1005, 1287, 108; N = PRO+CID+FIM
# fala, começo, texto da legenda em pedaços (| quebra de linha, * palavra em âmbar, / troca de cartão)
FALAS = [('a1', 0.35, 'Antes de tudo isso,|aqui tinha *mar*.'),
 ('a2', 3.5, 'Era o maior *porto*|do mundo./*Nove* docas,/e navio chegando|de todo *lugar*.'),
 ('b1', 9.35, 'Até a noite em que|o *céu* acendeu…/*nove* vezes.'),
 ('c1', 17.5, 'O mar *ferveu*|até sumir./O ar virou *veneno*.'),
 ('d1', 23.6, 'Quem sobrou não tinha|*tijolo*, nem madeira./Só *sucata*.'),
 ('d2', 28.1, 'Então ergueu uma|*cidade* com ela./E, por cima,|fechou o *céu*.'),
 ('e1', 33.8, 'Mas a *radiação* já estava|dentro da gente./E virou *poder*.'),
 ('f1', 43.25, 'Só que o poder *cobra*./Quem usa demais,|*enferruja*…/até virar *parede*.'),
 ('g1', 55.0, 'Isso faz *oitenta* anos./Ninguém nunca *saiu*.'),
 ('g2', 59.7, 'E aqui só existe|uma *lei*:/apareceu um *buraco*|no teto…/você *fecha*.'),
 ('h1', 66.7, 'Esse é o *Téo*./É ele quem *fecha*.')]
CITA = [(69.95, 71.65, '…tem alguém|aí *dentro*?')]   # fala do Téo: só legenda
NOMES = [(34.45, 36.55, 'TÉO', 'fogo', '#ff8a2c'), (37.05, 39.70, 'LIA', 'raio', '#4fc4ff'), (40.50, 42.90, 'MAGNA', 'magnetismo', '#c07cff')]
TITULO = (50.6, 54.8)
TOC = (77.05, 77.27, 77.49)   # três batidas do lado de fora, na tela preta
FECHO = (78.25, 80.0)
def palavras(k, texto, voz):
    """(palavra, segundo em que começa, linha, cartão). Cada fala foi gravada frase por frase (voz/tempos.json guarda onde cada uma começa e acaba); dentro da frase reparte pelo tamanho das palavras"""
    import json
    J = json.load(open(voz+'/tempos.json'))[k]; P = [(p, li, c) for c, ct in enumerate(texto.split('/')) for li, l_ in enumerate(ct.split('|')) for p in l_.split()]; on = []; n = 0
    for a, b, fr in J:
        m = len(fr.split()); L = P[n:n+m]; assert ' '.join(p.replace('*', '') for p, _, _ in L) == fr, (k, fr, L); pe = [len(p.strip('*,.:;…'))+1.2+(1.5 if p.rstrip('*')[-1] == ',' else 0) for p, _, _ in L]; u = 0
        for x in pe: on.append(a+(b-a)*u/sum(pe)); u += x
        n += m
    return [(p, o_, li, c) for (p, li, c), o_ in zip(P, on)], J[-1][1]
