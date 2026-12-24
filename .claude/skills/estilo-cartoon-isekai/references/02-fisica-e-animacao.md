# 2. Física e animação (contagem em quadros a 30 fps)

Regra-mãe **F0 [O]**: *carga longa, golpe curtíssimo, consequência longa*. O olho lê a carga e a consequência; o golpe quase não é visto.

## Golpes
| Ação | Carga | Golpe | Impacto | Depois | Fonte |
|---|---|---|---|---|---|
| Chutão | 25–30, perna atrás com microtremor e poeira no pé | até 8 | 3 | perna sobe mais ~10; alvo voa 8–10 até a árvore e gera 2º impacto | V5:1938–1990 |
| Pedrada | 7–8 de recuo + ~5 segurando | 3–4 | 1 borrado | câmera já está no alvo; estrela e anéis | V1:1360–1400 |
| Galhada de monstro | ~12 subindo | 5 | 2 | corpo voa ~25 com braços atrasados | V1:2452–2491 |
| Soco no chão | 2 com braço no alto | 4 | sem quadro especial | anel 6, placas de pedra em 2–3, recolhe em 8 | V4:180–199 |
| Braço elástico (chicote) | ~18 girando para trás | 4 | 3 | alvo recua 2, senta no ar e cai de costas em ~10 | V4:3836–3875 |
| Arrancar a corrente | travelling borrado de 8 | 3 | corta para macro de 12, elo abrindo | clarão, fagulhas 6, ponta da corrente chicoteia | V4:1466–1495 |

- **F1 [O]** Golpes leves em série vêm a cada 7–8 quadros, cada um com faísca própria de 3–4 quadros. Guarde o quadro de impacto para o último (V1:118–133, V4:210–246).
- **F2 [O]** O alvo sai no quadro seguinte ao impacto, já com velocidade máxima, e desacelera. Nunca acelere aos poucos.
- **F3 [O]** Em voo, tronco vai primeiro; braços, pernas e cabelo ficam atrás.
- **F4 [O]** Aterrissagem: achata 2–4 quadros, solta poeira, assenta com um quique pequeno.
- **F5 [O]** Quem bate também paga: o pé queima, a mão dói. A reação vem em plano próprio.

## Locomoção
- **F6 [O]** Corrida: ciclo de 10 quadros, 5 por passo (V5:1524–1534). Tronco inclinado, braços dobrados opostos às pernas, borrão só nos membros. A câmera acompanha e o corpo fica no mesmo ponto da tela; quem corre é a floresta.
- **F7 [O]** Antes de bater no tronco, os braços esticam 3 quadros (V5:1544–1547).
- **F8 [E]** Andar mancando: ciclo de uns 16–19 quadros, um braço aberto para equilibrar e o outro solto, cabeça inclinada (V3:431–492).
- **F9 [O]** Caminhada de conversa é lenta e lateral, com o cenário trocando atrás. Ela substitui vários cortes (V3:1389–1469).
- **F10 [O]** Subir ou espiar por cima de algo: aparece com excesso, some, volta. No arbusto: vazio 7 quadros, cabeça surge, cai, espia, some, salta de vez (V5:979–998).

## Queda, escorregão, salto
- **F11 [O]** Escorregão: 4 quadros de perda, 12 caindo até a diagonal, **congela ~12 na pose extrema com microtremor**, então chega a solução (V3:492–531).
- **F12 [O]** Salto com cambalhota: arco vindo para a câmera, mergulho com borrão forte (4), giro (9), pose de vitória (4), colapso cômico (3) (V3:744–783).
- **F13 [O]** Bicho salta por cima em ~14 quadros enquanto o herói rola por baixo no mesmo tempo. Dois arcos cruzados contam a esquiva (V5:1842–1860).
- **F14 [O]** Queda do céu: corpo aberto, nuvens passam **para cima**, roupa e cabelo voam para cima.

## Física de coisas
- **F15 [O]** Vidro em ressonância: a borda alarga e estreita com período de 4–5 quadros; trincas crescem ~19 quadros; estoura em 1; cacos caem e a poça assenta em 5–6 (V2:574–603). O copo vizinho não quebra: é a prova da ideia.
- **F16 [O]** Parede de blocos: fileiras surgem de baixo para cima, cada bloco passa do ponto e assenta em ~6; a parede inteira leva ~30 quadros (V2:1218–1248).
- **F17 [O]** Cúpula vira areia de **cima para baixo** em ~15 quadros. Quem está sentado nela desce junto; a areia sobra e fica no cenário (V2:2296–2315).
- **F18 [O]** Carga pesada: olhar para cima, corrente solta, chicote de câmera, sombra cresce, contato com 1 quadro borrado, parede de poeira toma a tela em ~14 (V4:1506–1582).
- **F19 [O]** Ímã: os objetos perto começam antes, os de longe depois; aceleram, giram, cada um com sombra dura no chão; ~50 quadros até cobrir o braço (V4:1002–1050).
- **F20 [O]** Fio, corda e corrente: curva frouxa por gravidade → reta quando puxam → vibra. O elo deforma antes de abrir.
- **F21 [O]** Rabo usado como contrapeso: aparece enrolado, passa do ponto em 3 quadros, estabiliza em S. Um eixo branco mostra a linha de equilíbrio (V3:515–680).
- **F22 [O]** Raízes agarram em duas etapas: laço frouxo, depois aperto com tranco do corpo.
- **F23 [O]** Objeto largado com alça gira até ficar no sentido da queda e a câmera desce com ele (V2:1264–1285).

## Curvas para usar
| Momento | Curva | Em `efeitos.js` |
|---|---|---|
| Golpe | começa devagar, termina no máximo | `entra` |
| Poeira, anel, perna que segue | começa no máximo e freia | `sai` |
| Coisa que brota, painel, bloco | passa do ponto e volta | `passa` |
| Câmera de conversa | suave nas duas pontas | `suave` |

- **F24 [O]** Erro visto na referência: em V1:3388 a pose e a luz saltam por um único quadro. Procure isso no seu render com `eventos.py`.
