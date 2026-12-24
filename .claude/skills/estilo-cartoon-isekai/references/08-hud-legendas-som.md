# 8. HUD, cartões, legendas e som

## HUD de jogo
- **H1 [O]** Canto superior esquerdo: círculo com o nível, barra vermelha de vida, barra azul de energia. Ocupa ~25% da largura, a ~16% da altura (fora da área coberta pelos botões do aplicativo).
- **H2 [O]** Missão no alto à direita, com cadeados e contagem. Só aparece quando interessa.
- **H3 [O]** Placa do inimigo flutua acima dele: etiqueta amarela de nível, nome, barra. Às vezes uma linha fina a liga ao corpo.
- **H4 [O]** Todo painel **abre como luz**: linha horizontal (5 quadros) → caixa (5) → texto (4–5). Fecha ao contrário (V1:181–209).
- **H5 [O]** O HUD do herói abre em ordem: círculo, linha, barras, valores, ~15 quadros (V1:209–224).
- **H6 [O]** Dano: barra pisca branco, o pedaço perdido desce, um coração salta. ~20–25 quadros.
- **H7 [O]** O HUD nunca mente. Vida baixa muda decisão, mana zero apaga a magia, ponto guardado volta como solução.
- **H8 [O]** Vidro azul-escuro translúcido, borda clara fina, cantos redondos, texto sem serifa pequeno e legível.

## Cartões de magia
- **H9 [O]** Entram de lado como linha branca, giram e abrem em ~8 quadros; imagem primeiro, texto 2 quadros depois (V1:191–201).
- **H10 [O]** Conteúdo: desenho animado do bicho, cor própria, etiqueta de rank, nome, efeito em **uma linha**.
- **H11 [O]** Cores de rank: F cinza, E verde, D azul, C roxo.
- **H12 [O]** O cartão é ruim ou limitado à primeira vista. A graça está no uso inesperado.
- **H13 [O]** Fora do isekai o "HUD" vira objeto do mundo: plaquinha escrita (V2), pílula de voz da assistente e contorno tracejado de comparação (V4), caderno com palavras riscadas.

## Legenda
- **H14 [O]** Sem serifa, condensada, negrito, **caixa alta**. Branca; palavra-chave âmbar (perto de `#F5B82E`). Contorno escuro e sombra curta.
- **H15 [O]** De 1 a 4 palavras, uma linha, centralizada, largura até ~85%.
- **H16 [O]** Altura entre 64 e 82%. Fica estável dentro da cena e muda para não cobrir a ação.
- **H17 [O]** Entra em 1–2 quadros por transparência. Sem quique, sem letra pulando.
- **H18 [O]** A palavra âmbar é a que carrega a ideia: poder, preço, número, surpresa. No máximo uma por legenda, em geral.
- **H19** A referência confirma que ler é prioridade: a legenda não recebe tremor, borrão nem inversão.

## Som
O áudio foi **medido, não ouvido**. Voz, música e tipos de efeito não foram julgados.
- **H20 [M]** Volume final: −14,1 a −14,2 LUFS nos cinco. Faixa dinâmica (LRA) 2,5–3,8 em quatro; 7,7 em V4, que tem cenas quietas.
- **H21 [M]** Pico entre −0,6 e +0,3 dBFS. No seu, limite a −1 dBTP.
- **H22 [M]** ~1,7–1,9 ataque sonoro forte por segundo, contando sílabas.
- **H23 [M]** Em 5 dos 11 quadros de impacto há um ataque forte a menos de 1 quadro (V5:147 e 1548, V1:2462, V4:244 e 3860). Nos demais o detector não achou; pode estar coberto pela voz.
- **H24 [H]** Cada efeito visual tem som de material: folha, madeira, corrente, vidro, fogo, e um toque curto para painel. Coloque o som no quadro do contato, não no início do movimento.
- **H25 [H]** Um instante de silêncio antes do golpe grande aumenta o peso.
