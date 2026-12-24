# 3. Efeitos, fogo, faíscas e partículas

## Quadro de impacto (a assinatura do estilo)
Há **11** nos 16.698 quadros; no máximo 6 por vídeo **[M]**. V2 e V3 não usam nenhum. É caro para o olho: reserve para a virada da luta ou para uma surpresa cômica.

| Vídeo | Quadros iniciais | Variante |
|---|---|---|
| V5 | 147, 1370, 1548, 1683, 1970, 1987 | vinho; 1370 é só susto, sem golpe |
| V1 | 132, 2462 | vinho |
| V4 | 244 | ferrugem |
| V4 | 517, 3860 | noite: fundo quase preto, sem raios |

- **E1 [O]** Receita: contato → **1 ou 2** quadros de fundo vinho com figura creme → **1** quadro invertido, fundo creme-amarelo com figura laranja → **1** quadro meio a meio com a imagem normal. Total 3, às vezes 4.
- **E2 [O]** Duas ou três cores, contorno preservado, raios saindo do ponto de contato e parando antes dele.
- **E3 [O]** Legenda e HUD ficam **por cima, sem o efeito**. A leitura não pisca.
- **E4 [O]** Na variante noite a segunda etapa mantém o fundo escuro e só a figura vira laranja (V4:3860–3862).
- **E5** Segurança: muitos clarões seguidos podem fazer mal a pessoas fotossensíveis. Não passe de 3 clarões por segundo.

## Depois do contato, em camadas
| Camada | Duração | Desenho |
|---|---|---|
| Estrela | 3–6 | 8–16 espinhos longos e desiguais, creme; escurece para pardo e afina |
| Anel no chão | 5–6 | elipse creme irregular, abre rápido e afina |
| Tranco | 1 borrado + ~6 de tremor | a cena inteira |
| Poeira | 20–30 | tufos com contorno macio, abre dos lados, freia |
| Folhas e lascas | 20–30 | pedaços do próprio lugar |
| Barra de vida | 20–25 | branca no golpe, pedaço claro desce, coração salta |
| Fagulhas de XP | ~10 | riscos dourados voam até a barra (V5:2004–2010, V1:1392) |

- **E6 [O]** Golpe leve = 1 quadro de brilho branco local + estrela. Sem inverter cores.
- **E7 [O]** Fagulha de metal: riscos retos, 4–6 quadros, caem com gravidade. Fagulha de brasa: losango que **sobe** balançando. Não misture.

## Fogo
- **E8 [O]** Chama é desenho, não fumaça borrada: línguas pontudas em camadas creme → amarelo → laranja → vermelho-escuro, redesenhadas a cada quadro.
- **E9 [O]** Em corrida a chama deita para trás; parada, sobe com 3–6 línguas.
- **E10 [O]** Fogo ilumina: tronco, folhas do chão, pele e rosto ganham laranja, com tremor leve. Quando ele apaga, a cena volta ao azul no mesmo instante.
- **E11 [O]** Brasas: muitas pequenas e nítidas, poucas grandes e desfocadas perto da lente.
- **E12 [O]** Pelo em chamas: brota da ponta dos dedos ao antebraço em ~18 quadros, com frente amarelo-clara; o fogo só acende depois (V1:327–347). Ao acabar a energia: pisca, escurece para marrom, cai como brasa.
- **E13 [O]** Madeira queimando por dentro: rachaduras amarelas primeiro, depois olhos acesos, depois chama no topo (V1:3066–3108).

## Magia
- **E14 [O]** Absorção: mão encosta → raízes de luz sobem o braço → peito acende → corpo do bicho racha em placas e some de cima para baixo → luz volta ao normal → aviso na tela (V1:151–195, ~45 quadros).
- **E15 [O]** Círculo mágico nasce em anéis e runas no chão, na cor do poder. Selo = corrente grossa saindo do círculo, com espinhos e brilho duro (V1:3570).
- **E16 [O]** Chão que vira janela: mancha circular abre em 7 quadros com borda clara (V5:677–684).
- **E17 [O]** Raio: desce em 1–2 quadros, o céu clareia e decai em ~20, o objeto acende aos poucos (V3:2641–2664).

## Som visível (V2)
- **E18 [O]** Onda sonora é um anel creme fino e irregular que **entorta o que está atrás dele** (refração). Dois ou três anéis por voz.
- **E19 [O]** O corpo atingido inclina, cabelo e roupa dobram e voltam passando do ponto. O vidro quebra com atraso.
- **E20 [O]** Causa e resposta têm cores diferentes: anel azul que vai, anel laranja que volta.
- **E21 [O]** Desenhos na areia e no sal mostram a vibração antes da quebra.

## Ar e clima
- **E22 [O]** Sempre há algo leve no ar: poeira em facho de luz, folha, pétala vermelha, brasa, faísca azul. Poucas unidades, tamanhos variados, velocidades diferentes.
- **E23 [O]** Poeira grande também é transição: cobre a tela toda e revela outro plano (V4:1568–1592).
- **E24 [O]** Brilho e desfoque de luz são locais, em volta da fonte; não lave a tela inteira, salvo em transição branca.

Código pronto: `scripts/efeitos.js` (`impacto`, `estrela`, `anel`, `poeira`, `brasas`, `chama`, `luz`, `tremor`). Cena de teste: `assets/cena-exemplo.html`.
