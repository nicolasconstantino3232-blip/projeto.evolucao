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
- **F6b [M]** Tabela da corrida lateral, lida em V5:1526–1536 (graus a partir da vertical para baixo; positivo = frente; a outra perna e o outro braço usam a mesma lista 5 quadros depois):

  | quadro | 0 voo | 1 contato | 2 | 3 mais baixo | 4 empurra | 5 voo | 6 | 7 | 8 | 9 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | coxa | 64 | 43 | 33 | 13 | −10 | −27 | −25 | 10 | 62 | 85 |
  | canela | 13 | 3 | −17 | −39 | −45 | −64 | −84 | −92 | −68 | −27 |
  | braço oposto | 15 | 15 | 3 | −15 | −50 | −68 | −68 | −55 | −25 | 6 |
  | antebraço | 114 | 113 | 90 | 72 | 27 | 8 | 5 | 27 | 54 | 90 |

  Tronco quase reto (7–12°). Quadril sobe e desce ~6 cm por passo. O rosto fica virado ~¾ para a câmera, nunca de perfil total, e a cabeça quase não balança. Mão, pé e fundo borram; rosto e tronco ficam nítidos. Leitura visual em grade: erro de alguns graus. Já pronta em `blender/movimento.py`, função `corre`.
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

## Achados da segunda passada (todos os quadros olhados)
- **F25 [O]** Bicho que ataca em série acelera e engrossa: golpes em 1653, 1669 e 1683, intervalos de 16 e 14 quadros (V5).
- **F26 [O]** Solavanco de esforço ou dano: o quadro inteiro borra numa direção por 1 quadro e volta (V3:134, 273; V1:3188).
- **F27 [O]** Levantar do chão tem etapas: mão no apoio, tronco à frente, estica; ~16 quadros (V5:611–629). Sentar: cotovelo, mão, tronco; ~12 (V5:1721–1735).
- **F28 [O]** Rabo ou braço de contrapeso responde ao corpo para o lado oposto com 6–8 quadros de atraso (V3:587–691).
- **F29 [O]** Pendurado, o corpo é um pêndulo que perde amplitude; cabelo e braços apontam para baixo (V1:2621–2645).
- **F30 [O]** Objeto entorta antes de quebrar, cada vez mais, por ~15 quadros (V2:556–573).
- **F31 [O]** Coisa quebrada cai e pode se juntar em outra coisa: lascas viram esfera em ~25 quadros (V1:590–617).
- **F32 [O]** Roer: a cabeça vibra a cada 3 quadros e solta lascas; mastigar é um ciclo de ~12 (V1:1637–1658, V3:989–1055).
- **F33 [O]** Golpe que não funciona **afunda e para**: contato preso por 60 quadros com só a câmera derivando (V4:3725–3787).
- **F34 [O]** Braço ferido balança mole, com atraso e dobras a mais (V4:3788–3835).
- **F35 [O]** Material pesado ganha peso no ar: primeiro a festa, depois o braço puxa o corpo para o chão em ~12 quadros (V4:266–302).
- **F36 [O]** Pisão que age longe: joelho 6 quadros, batida 3, anel, linha correndo no chão, espera, e só então a raiz irrompe (V3:895–969).
- **F37 [O]** Reação de multidão nunca é junta: cada um pula ou se abaixa em um tempo (V2:2451–2506).
- **F38 [pedido do usuário]** Luta frenética: um contato a cada 5 a 15 quadros, sem pose parada entre eles. A volta de um golpe já é a carga do outro (`Lutador.soco(carga=0)`), e as curvas atravessam as chaves com velocidade (`trilho`).
- **F39 [M do nosso render]** Todo golpe tem alvo no corpo do outro: a mão ou o pé chega a menos de 9 cm do ponto no quadro do contato. Confira com `cena_luta.py conta` antes de renderizar.
- **F40 [O]** Quem apanha responde em cadeia: cabeça, depois tronco, depois quadril, com mola que passa do ponto. O golpe forte congela 2 a 3 quadros; a esquiva e o giro ganham câmera lenta curta.
- **F41 [pedido do usuário]** Nada que se mexe atravessa parede: gente, bonde, elevador, bandeira, carro erguido ou mão. Olhar imagem parada não prova. Cruze os triângulos de cada peça móvel com o cenário ao longo do ciclo inteiro (`prova_vida()` em `blender/doca9.py`; pedido `varre QA QB PASSO` no servidor de `historias/doca9/ep1.py`), incluindo quem atua e a câmera, e tire ou desloque o que tocar. Só depois renderize.
- **F42 [crítica do usuário e do crítico, Doca 9]** Pé de apoio fica cravado no mundo: calcule a posição do pé no chão e mova o quadril por cima. O outro pé vai **para a frente** no ar. Pé de ciclo pronto somado a deslocamento diferente parece andar de costas (`passo()` em `historias/doca9/antes.py`).
- **F43 [crítica do usuário e do crítico, Doca 9]** Nada surge nem some com a cena no ar. Fio estica atrás de um grampo, lâmpada pega carona no fio e acende uma por vez, chapa de teto já está estacionada antes de deslizar, guindaste só troca no corte.
- **F44 [crítica do usuário e do crítico, Doca 9]** Construção tem mão e cabo: tripé com roldana, corda puxada com o peso do corpo, ônibus descendo no balancim. De baixo para cima, com baque, poeira e balanço curto no pouso.
- **F45 [crítica do usuário e do crítico, Doca 9]** Teste de colisão vale para **todas** as cenas, também as do passado: `historias/doca9/confere.py` procura objeto dentro de objeto, coisa que surge e pé que escorrega. Mão que encosta e abraço contam como contato, não como erro; confira na imagem.
- **F46** Cena renderizada em quadros salteados não pode depender do quadro anterior: posicione tudo de novo a cada quadro, senão um objeto "esquecido" fica parado na frente da câmera.
- **F47 [M do nosso render]** Chão raramente é zero. Estrado, calçada e chapa têm altura, e o pé afunda neles sem ninguém ver na imagem escura. Meça a altura do chão sob os dois pés de cada pessoa e ponha o corpo nela; depois passe a checagem de colisão também nos figurantes e nos bichos.
- **F48 [reprovado em Lixo Lendário, 2026-12-29; substituído por F52]** Boneco duro nasce de pose trocada por mistura: tudo chega junto e para junto. A primeira correção foi `blender/gesto.py`, com mola no corpo todo, que o usuário achou "bugado": cada parte tem mola própria (atraso, velocidade, freio), o quadril puxa, depois tronco, cabeça, braço, punho e por fim os dedos, um de cada vez. Pano e cabelo vêm atrás do corpo por inércia.
- **F49 [M do nosso render]** Pé é ponto preso no mundo (`Ator.passo`): só sai do chão no passo, e o corpo anda por cima. No ar e na cambalhota, `solto=1` prende o pé ao quadril; `encosta=(t0, t1)` garante que joelho, mão ou costas tocam o chão sem afundar.
- **F50 [M do nosso render]** Bicho grande tem atraso em corrente: a base do pescoço manda, cada vértebra chega alguns quadros depois, e a ponta do rabo por último (`Fera`, tabela `COR`). O golpe sai do ombro, e a cabeça passa do ponto e volta.
- **F51 [M do nosso render]** Luta com bicho lê melhor em quatro tempos: ele carrega (asas abrem, 0,4 s parado em cima), bate, o lugar vazio explode, quem fugiu termina de frente para a câmera olhando para ele.

## Movimento desenhado (método atual)
- **F52 [pedido do usuário, 2026-12-29: "movimentos desenhados separadamente", "sem ser aquele movimento bugado"]** Use `blender/desenho.py`. Cada parte do corpo é uma coluna da folha de animação, com os desenhos dela nos quadros dela: quadril, tronco, cabeça, braço, punho, dedos, pé, rosto. O valor é o **ângulo da junta**, como na corrida aprovada, nunca a posição da mão em linha reta. Mola só em pano e cabelo.
- **F53 [causa medida no código]** O "bugado" tinha três origens: a mão virava 180° quando o braço apontava para a câmera, o corpo inteiro balançava como gelatina por causa das molas, e a mão ia em linha reta de uma pose à outra. Para a mão não virar, o lado da dobra vem do plano do cotovelo (`eixoE/eixoD`), não da câmera.
- **F54** Quem segura um objeto comprido obedece ao objeto: desenhe o arco da vassoura (`vara`) e prenda as mãos nela (`prende`). Se o braço não alcança o ponto do cabo, a mão **sobe pelo cabo**; ela nunca fica no ar perto dele. Quando a mão é quem faz o arco (tirar do ombro), use `pela_mao`.
- **F55** `Folha.mede()` antes de gastar render. Ela acusa tranco, junta que vira, mão que gira de repente, pé que escorrega, parte dentro do corpo, punho dobrado demais, mão longe do cabo e solavanco no objeto. Só renderize com zero defeito. Imagem parada não mostra isso: a mão a 29 cm do cabo parecia estar segurando.
- **F56** Trocou o gesto, apague o antigo. Duas versões na mesma coluna somam chaves em quadros vizinhos e viram um pulo de 12 cm.
- **F57 [M do nosso render]** Bicho com peso: `FolhaBicho` desenha a onda osso por osso (a base do pescoço puxa, a cabeça chega por último) e `planta()` crava as patas no chão. Assim o peito enche, recua e se joga para a frente, e o braço dobra sozinho. Espirro: dorme, coça em 3 tremidas, puxa o ar em 2 vezes, e a cabeça desce em 2 ou 3 quadros.
- **F58** O que foi empurrado conta a história: folha solta (`lixo_cel/folhas_soltas.py`) vai com a cerda, sobe no sopro, rodopia e cai de volta na cena. O sopro precisa **levantar mais do que levar**; se levar para longe, limpa o chão e a piada some. Folha não passa na frente do rosto (`livre`).
- **F59 [pedido do usuário: "a luta tem q ser boa"]** Luta curta contra bicho grande tem cinco trocas, cada uma com consequência: ele morde e só pega pedra; a patada acerta e o herói voa; o pescoço varre e ele salta por cima; o fogo o empurra; ele devolve no focinho. O narrador diz a troca em uma palavra ("desvia… apanha… pula… quase vira churrasco"), e o golpe chega antes da palavra.
- **F60 [M do nosso render]** Pescoço de bicho mira de verdade: `blender/pescoco.py` acha os ângulos para a boca chegar a um ponto do mundo com o focinho na direção pedida (erro abaixo de 6 cm). Desenhe a luta por lugares da boca, não por ângulos.
- **F61 [M do nosso render]** Pouso e largada: ponha uma chave um quadro antes do chão, com o corpo a uns 15 cm. A queda chega rápida e o pé para sem o corpo inteiro dar um pulo. Cambalhota gira em volta do meio do corpo, por fora da folha de animação (`_vira`).
- **F62 [M do nosso render]** Quem aguenta uma força não fica imóvel: treme 1 cm, a espada recua a cada onda e o pé escorrega em três trancos.
- **F63 [erro achado pelo crítico, 2026-12-30]** Vento em pano usa onda lenta: `sin(f*.46)` e `sin(f*.81)`, uma volta a cada 8 a 14 quadros. Com `sin(f*3.1)` a onda dá meia volta por quadro, e a capa alterna entre curta e comprida a cada desenho. Confira em 8 quadros seguidos, nunca em quadros salteados.
- **F64 [M do nosso render, luta de Sem Poder]** Truque de ajudante escondido se mostra em três tempos: quem faz (mão no chão), o caminho (a cola corre pelo piso) e o alvo (a sola presa). Só depois o corte abre para a queda. Sem o caminho, o público não liga uma coisa à outra.
- **F65 [M do nosso render]** Rascunho em movimento de cena cheia: pátio parado numa camada (cena guardada na memória, 5 s por quadro em 540x960) e gente em outra, com plano que só recebe sombra. Figurante leva `leve()`: mechas juntas numa peça, sem traço e sem cadarço. O que pesa é o número de peças, não o de pixels: 17 figurantes caíram de 18 para 7 s por quadro. Rode no máximo três processos; com quatro, a memória acaba.
- **F66 [M do nosso render, 2027-01-01]** Dois lutando em tela vertical: a câmera acha sozinha a distância. Dê só o ângulo da volta; `trilho()` em `historias/sem_poder/cenas_sp.py` mira no meio do ângulo entre os dois e recua o mínimo para ambos caberem, depois alisa. Mira e raio postos à mão cortaram um deles em metade da volta.
- **F67 [erro achado pelo crítico, 2027-01-01]** Personagem de pálpebra caída (`sono`) perde a pálpebra quando o olho passa de 1: sem isso, o grito de susto sai com cara de tédio.
