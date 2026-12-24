# 11. Cobertura e limites da análise

| Vídeo | Quadros | Medidos por programa | Olhados | Maior salto entre quadros olhados |
|---|---|---|---|---|
| V1 | 4.015 | 4.015 | 1.181 | 6 |
| V2 | 2.795 | 2.795 | 883 | 6 |
| V3 | 3.093 | 3.093 | 925 | 6 |
| V4 | 4.170 | 4.170 | 1.170 | 6 |
| V5 | 2.625 | 2.625 | 933 | 6 |
| **Total** | **16.698** | **16.698 (100%)** | **5.092 (30%)** | 6 = 0,2 s |

- **Medido em todos os quadros:** brilho, contraste, saturação, cor, nitidez, diferença para o anterior, movimento e zoom de câmera, área de fogo, índice de fagulhas, clarões e trocas de imagem.
- **Olhado:** 1 em cada 6 quadros do começo ao fim, mais ~2792 quadros em trechos seguidos, sem salto. Os trechos foram os de luta, corrida, queda, fogo, magia e transição, escolhidos onde o programa mediu mais movimento.
- **Não olhado:** os quadros entre as amostras, fora desses trechos. Um detalhe que dure menos de 0,2 s ali pode ter escapado, embora as medições passem por ele.

## Limites
- O áudio foi medido, não ouvido. Regras de som com [H] são hipótese.
- O índice de fagulhas também conta objetos amarelos do cenário; serve só para comparar trechos.
- O número de cortes é um teto: clarões e passagens de tela cheia entram na conta.
- Não se sabe em qual programa os vídeos foram feitos. As receitas reproduzem o resultado visível, não o processo do autor.
- Contagens [O] têm erro de ±1 quadro nos trechos seguidos e de até ±6 fora deles.

Trechos seguidos: V5 138–177, 322–351, 480–569, 630–719, 930–1019, 1140–1229, 1367–1396, 1518–1557, 1680–1709, 1842–1865, 1958–1997 · V1 30–239, 316–355, 912–935, 1092–1131, 1364–1403, 2452–2491, 2820–2999, 3376–3415 · V3 34–73, 420–531, 744–783, 1110–1199, 1380–1469, 1770–1859, 2636–2665 · V2 154–193, 574–603, 1200–1409, 1920–2009, 2276–2315, 2610–2699 · V4 90–219, 226–255, 514–543, 684–723, 960–1049, 1466–1495, 1500–1589, 3420–3509, 3836–3875.

Para analisar mais vídeos: `medir.py` → `eventos.py` → `folha.py` com passo 6 → `folha.py` com passo 1 nos picos. Some o achado ao capítulo certo, com vídeo, quadro e marca.
