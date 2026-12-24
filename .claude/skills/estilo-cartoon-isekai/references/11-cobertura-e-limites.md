# 11. Cobertura e limites da análise

| Vídeo | Quadros | Medidos por programa | Olhados |
|---|---|---|---|
| V1 | 4.015 | 4.015 | 4.015 |
| V2 | 2.795 | 2.795 | 2.795 |
| V3 | 3.093 | 3.093 | 3.093 |
| V4 | 4.170 | 4.170 | 4.170 |
| V5 | 2.625 | 2.625 | 2.625 |
| **Total** | **16.698** | **16.698 (100%)** | **16.698 (100%)** |

- **Medido em todos os quadros:** brilho, contraste, saturação, cor, nitidez, diferença para o anterior, movimento e zoom de câmera, área de fogo, índice de fagulhas, clarões e trocas de imagem.
- **Olhado em duas passadas:** na primeira, 5.092 quadros (1 em cada 6, mais os trechos seguidos listados abaixo); na segunda, os 11.606 restantes, em 132 folhas de miniaturas. O resultado da segunda está no capítulo 13.
- **Tamanho em que foram vistos:** na segunda passada cada quadro tinha cerca de 104×184 pixels. Pose, luz, câmera e efeito ficam claros; textura fina, texto pequeno e uma faísca isolada podem ter escapado.
- **O que a segunda passada mudou:** achou um impacto que o programa não detectou (V4:321–322, silhueta sobre quase preto). São 12 impactos nos 5 vídeos, 11 deles do tipo vinho e creme.

## Limites
- O áudio foi medido, não ouvido. Regras de som com [H] são hipótese.
- O índice de fagulhas também conta objetos amarelos do cenário; serve só para comparar trechos.
- O número de cortes é um teto: clarões e passagens de tela cheia entram na conta.
- Não se sabe em qual programa os vídeos foram feitos. As receitas reproduzem o resultado visível, não o processo do autor.
- Contagens [O] têm erro de ±1 quadro nos trechos seguidos e de ±1 a 2 no resto.

Trechos vistos em tamanho maior: V5 138–177, 322–351, 480–569, 630–719, 930–1019, 1140–1229, 1367–1396, 1518–1557, 1680–1709, 1842–1865, 1958–1997 · V1 30–239, 316–355, 912–935, 1092–1131, 1364–1403, 2452–2491, 2820–2999, 3376–3415 · V3 34–73, 420–531, 744–783, 1110–1199, 1380–1469, 1770–1859, 2636–2665 · V2 154–193, 574–603, 1200–1409, 1920–2009, 2276–2315, 2610–2699 · V4 90–219, 226–255, 514–543, 684–723, 960–1049, 1466–1495, 1500–1589, 3420–3509, 3836–3875.

Para analisar mais vídeos: `medir.py` → `eventos.py` → `folha.py` com passo 6 → `folha.py` com passo 1 nos picos. Some o achado ao capítulo certo, com vídeo, quadro e marca.
