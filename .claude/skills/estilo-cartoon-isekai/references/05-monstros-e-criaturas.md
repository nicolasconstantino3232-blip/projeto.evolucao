# 5. Monstros e criaturas

- **M1 [O]** Fórmula: **bicho ou coisa comum + um poder que se vê no corpo**. Lebre + fogo nas orelhas e costas. Toupeira + placas de pedra. Falcão + penas com linhas de metal. Broto de árvore + olhos e boca.
- **M2 [O]** O monstro recebe **mais textura e detalhe** que o herói. A diferença mostra perigo.
- **M3 [O]** Corpo escuro e pouco saturado; o poder é a única parte luminosa. Olhos claros sem pupila ou com fenda.
- **M4 [O]** A fraqueza pode ser vista antes de ser explicada: rachadura, vão, boca oca, pausa depois do pulo.

## Fichas
| Criatura | Corpo | Movimento | Fraqueza mostrada |
|---|---|---|---|
| Lebre de fogo | Violeta-escuro, incisivos grandes, olhos brancos, chama atrás | Corre reto, salta em arco de ~14 quadros, queima ao encostar | Trava um instante depois do salto |
| Rato do mato | Marrom, redondo, rabo rosa, placa de nome | Foge para galho fino; o rabo equilibra | Fraco: serve de tutorial |
| Broto Carmesim | Tronco com placas, braços e pernas de raiz, musgo, cogumelos, dentes de pedra, olhos de gato âmbar | Lento para acordar, golpe de galho rápido, raiz agarra e pendura | Madeira úmida não queima por fora; por dentro é oco |
| Árvore Carmesim | Gigante, rosto na casca, luz vermelha de baixo | Só abre os olhos | Não é para lutar: é para fugir |
| Toupeira de pedra | Blocos cinza com frestas acesas, garras de cristal | Rompe a parede | Pesada e cega de luz **[H]** |
| Falcão de raio | Azul-claro, penas com contorno metálico | Parado no alto; o raio o acende | Metal atrai raio **[H]** |
| Titã e arquimago do jogo | Escala absurda, HUD completo | Golpes de milhões de dano | Só existem na lembrança do jogo |

## Revelação
- **M5 [O]** Ordem: pista (luz, som, sombra) → parte (olho, boca) → corpo inteiro com ângulo baixo → **placa com nome e nível**.
- **M6 [O]** Olho que abre: pálpebra sobe devagar, a fenda contrai, o herói aparece refletido na pupila (V1:2406–2432).
- **M7 [O]** Horda: um par de olhos, outro par, vários, todos. Cada par acende em momento e altura diferentes (V1:3780–3822).
- **M8 [O]** Bicho rápido vem de frente para a câmera e chega à boca aberta em poucos quadros. O chão borra, o rosto não (V5:138).
- **M9 [O]** Corte cômico: depois do susto, o tamanho real decepciona, ou o herói comenta como jogador.
- **M10 [O]** Nível indica o que o herói deve fazer: 1–3 enfrenta, ~9–11 é missão, 24+ foge, 1000 é lenda.
- **M11 [O]** Derrota deixa recompensa e preço: a magia entra, o corpo do bicho some, a ferida fica.
- **M12 [O]** Bicho pequeno também sofre com graça, sem sangue explícito. Dano aparece como fumaça, fuligem, `X X`.

## Achados da segunda passada (todos os quadros olhados)
- **M13 [O]** **A luz anuncia o monstro.** Chão ou tronco fica laranja antes de ele aparecer (V5:1411–1422, 1575–1579, 1753).
- **M14 [O]** Escondido, ele é só luz e ponta de chama atrás do tronco, enquanto o rosto do herói segue frio (V5:1753–1820).
- **M15 [O]** Ameaça crescendo no fundo, atrás do ombro, sem o herói notar: suspense e piada no mesmo plano (V5:1339–1366).
- **M16 [O]** Monstro disfarçado de cenário: a placa abre, ~60 quadros sem ação, uma fresta já brilha (V1:2233–2434).
- **M17 [O]** Olho grande abre em etapas: pálpebra treme 7 quadros, abre em 5, pupila contrai, o reflexo do herói aparece nela (V1:2401–2434).
- **M18 [O]** Horda se revela em ondas: um par, muitos, e por fim o gigante que era parte do cenário (V1:3703–3835).
- **M19 [O]** Entre o ataque e o próximo, dê ~20 quadros de quietude (V5:1580–1604).

## Construção em 3D (vista de perto: V5:1500, V1:2440, V1:3790)
- **M20 [O]** O monstro **recebe a luz da cena**; o herói é cor chapada. Por isso o bicho parece pesado e perigoso ao lado dele.
- **M21** Nada de bola lisa. Cada parte leva: silhueta quebrada (espinho, borda lascada, placa), relevo (sulco, amassado), mancha de outra cor (ferrugem, musgo) e detalhe pequeno (pelo, dente, garra). Modelo: `blender/besouro.py`.
- **M22** Só ~5% do corpo acende: rachadura, junta e olho com fenda. Uma luz quente fraca embaixo dele pinta o chão da mesma cor.
- **M23** Traço comum em peça com luz de verdade escurece o próprio bicho. Use `traco_leve()`.

## Bestiário de RPG da floresta (pedido do usuário: "monstro de jogo de RPG", da floresta, "que dá medo")
Código: `blender/classicos.py` (goblin, troll, cavaleiro, dragão), `blender/terrores.py` (os outros oito), motor em `blender/monstros.py`. Teste: `teste_monstro.py <Classe> saida.png 25`. Na mata: `cena_terror.py <Classe> pasta ini fim`. Placa: `efeitos/ficha_rpg.py`.
- **M24** Medo vem de medida errada em corpo quase humano: braço até o chão, dente demais, olho onde não devia, cabeça tombada.
- **M25** O bicho é feito do lugar onde vive: casca, raiz, musgo, cogumelo, osso, folha. Assim ele se esconde no cenário e a revelação funciona.
- **M26** Pupila pequena assusta; pupila grande fica fofa.
- **M27** Pele sem brilho. Brilho forte em corpo inteiro vira plástico; reserve para olho, língua e metal.
- **M28** Pouca luz na frente, contorno frio atrás, e a luz do próprio monstro no rosto e no chão, na cor dele.
- **M29** Placa de chefe: nome, nível, barra de vida e poder em uma frase que já é ameaça.

## Animais de verdade, soltos no cenário (pedido do usuário: "animais andando, cavalos correndo galopando")
Código: `blender/manada.py` (`Cavalo`, `Cervo`, `Capivara`, `Manada`, `Respingos`). Prova: `manada.py saida.png cavalo vistas|galope|andar`. Cena pronta: `historias/doca9/cidade_verde.py`, som em `animais_som.py`.
- **M30** Osso antes de pelo. O que o olho cobra no cavalo: cernelha marcada, garupa que cai para o rabo, perna fina e seca abaixo do joelho, boleto, casco. Barriga redonda e perna grossa viram brinquedo.
- **M31** Galope tem quatro batidas e um voo: traseira, traseira com dianteira quase juntas, dianteira, e as quatro patas no ar **recolhidas** embaixo do corpo. As quatro esticadas ao mesmo tempo é erro clássico.
- **M32** Pescoço e cabeça descem quando a dianteira apoia e sobem no voo; crina e rabo chegam atrasados. Sem isso o corpo parece um carrinho.
- **M33** Casco no chão fica parado no mundo e o corpo passa por cima dele (F42). Meça: o casco de apoio não pode escorregar nem afundar em nenhuma pose do ciclo.
- **M34** Manada não é cópia: cada animal tem pelagem, tamanho, fase e passada próprias. Dois cavalos no mesmo passo entregam o truque. Confira por programa a folga entre corpos vizinhos durante a cena inteira.
- **M35** Casco na água levanta **jatos** inclinados para trás e um anel de espuma, no quadro exato da batida, e a batida é ouvida nesse mesmo quadro. Gota solta espalhada parece confete.
- **M36** Borrão de movimento por ponto do corpo: a pata que vai para a frente borra, a que está no chão fica nítida.
- **M37** Bicho manso tem vida própria: o cervo anda, para, levanta a cabeça e olha para a câmera; o filhote corre atrás; a capivara anda em fila.

- **M38 [O]** Bicho de verdade (cavalo, cervo, capivara) sai de **modelo 3D de artista**, não esculpido por código: o usuário reprovou três versões esculpidas. Procure licença que permita uso e mudança (CC0 ou CC BY), confira se não é peça tirada de jogo comercial nem repostada por várias contas, e guarde autor e endereço em `assets/bichos/CREDITOS.md`.
- **M39 [M do nosso render]** Modelo baixado quase nunca pisa firme. Meça cada pata: no apoio ela escorrega no máximo 1,5 cm e nunca passa do chão. `cavalo_prepara.py` e `bichos_prepara.py` corrigem e guardam a hora exata em que cada pata pousa; o som e a água usam essa mesma hora.
- **M40** O bicho baixado entra no traço da série: pintura própria ou textura do autor com cor puxada, contorno escuro fino, olho grande com brilho. Código: `cavalo_real.py`, `bichos3d.py` (cervo e capivara), `pinta_cervo.py`.
- **M41** Pintura de bicho segue o corpo, nunca mancha sorteada. Primeiro o mapa (`lixo_cel/pele_dragao.py`: ao longo da espinha, do dorso à barriga, do ombro à garra, distância do olho e do osso da asa); depois a tinta (`dragao_cel.py`). Rachadura e pinta sorteadas pelo corpo parecem pedra quebrada: o usuário achou "muito feio".
- **M42** Escama no corpo todo, em fileiras que descem, com três tamanhos: grande no tronco, média na perna, pequena na cabeça. Cada escama leva risco escuro embaixo, luz na beira e um tom próprio. Na barriga, placas largas cor de osso; na pata, escurece até a garra.
- **M43** Rosto que dá medo: máscara escura em volta do olho feita escama por escama (não borrão), olho âmbar aceso dos dois lados, boca aberta. Peito alisado (`alisa`) para o contorno não virar risco quebrado.

## Criar um monstro novo
Preencha: animal ou objeto base · poder visível · material (3 palavras) · única cor acesa · som · golpe (carga/golpe/pausa em quadros) · fraqueza que a ciência explica · o que o herói ganha · o que isso custa.
