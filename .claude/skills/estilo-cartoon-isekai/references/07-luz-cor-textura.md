# 7. Luz, cor e textura

## Números **[M]**
| | V1 | V2 | V3 | V4 | V5 |
|---|---|---|---|---|---|
| Brilho médio (0–255) | 83 | 103 | 96 | 108 | 92 |
| Preto, percentil 1 | 19 | 30 | 22 | 30 | 15 |
| Branco, percentil 99 | 198 | 232 | 203 | 215 | 205 |
| Contraste (desvio) | 48 | 49 | 45 | 47 | 45 |
| Saturação média (0–255) | 115 | 100 | 135 | 105 | 98 |

- **L1 [M]** Meio-escuro, saturado, sem preto nem branco puros por longos períodos.
- **L2 [O]** Uma base fria (azul, violeta) + **uma** luz quente com origem visível. Ou o contrário em interiores: base âmbar com sombra vinho.
- **L3 [O]** Uma família de cor por lugar. Trocar de família avisa que começou outro capítulo.
- **L4 [O]** Personagem recebe a luz do lugar: pele laranja perto do fogo, rosada no pântano, fria no escuro. Dois tons com limite visível, mais um filete claro na borda.
- **L5 [O]** Sombra projetada é usada como atuação: a sombra do guindaste sai do corpo de baixo para cima enquanto eles andam, em ~35 quadros (V4:684–723).
- **L6 [O]** Sombra no chão sempre presente, violeta ou marrom, nunca cinza.
- **L7 [O]** Desfoque só no que está muito perto ou muito longe. O personagem é nítido, exceto em golpe.
- **L8 [O]** Textura de pincel no cenário, casca, pedra, madeira. Pele e roupa ficam quase lisas.
- **L9 [O]** Vinheta leve. Escurece cantos, não o rosto.
- **L10 [O]** Bruma separa as fileiras de profundidade melhor que contorno.

## Achados da segunda passada (todos os quadros olhados)
- **L11 [O]** Tempo passa trocando só a luz do quarto a cada ~10 quadros, com a mesma pose (V5:355–391).
- **L12 [O]** A morte ou a virada pode ser contada pela luz: a cor muda em 3 quadros **depois** da pose (V5:46–49).
- **L13 [O]** Na aproximação do fogo, a pele vai de fria a rosada e a laranja; quando ele sai, volta ao azul (V5:1486–1517, 1699–1719).
- **L14 [O]** Luz forte atrás da mão passa vermelha entre os dedos (V4:1208–1247).
- **L15 [O]** Diante de farol, as pessoas viram silhueta com sombra comprida na direção da câmera (V4:1249–1305).
- **L16 [O]** Faísca no escuro ilumina a sala por ~25 quadros e deixa marcas acesas (V3:2543–2590).

## Paletas medidas (5 cores dominantes, da maior para a menor área) **[M]**
| Ambiente | Cores | Trecho |
|---|---|---|
| Floresta de dia | `#5F4E34 #88755D #37341E #C59E75 #9AA827` | V5:979–1132 |
| Floresta à noite com fogo | `#241E22 #38353E #7A584A #B48C6F #46667F` | V5:1523–2625 |
| Herói em chamas | `#29232E #F0AF8A #524341 #AE7D69 #BD5A24` | V1:192–762 |
| Pântano roxo | `#36182C #59324A #9078C0 #6C5391 #B26A4E` | V1:2435–2621 |
| Selo e horda | `#4F2A45 #341627 #963E4A #654575 #C38C94` | V1:3513–4010 |
| Carmesim em fuga | `#34182B #483157 #712836 #9E5F5C #D19483` | V3:102–786 |
| Vazio branco | `#C4B9C0 #998FA2 #E3DDDC #863340 #32333C` | V5:611–949 |
| Quarto gamer | `#1E1025 #56182A #493363 #983E49 #7A5A92` | V5:27–62 |
| Guilda | `#703522 #964F2D #BC7744 #411E1C #E5AB74` | V3:1668–1991 |
| Tempestade | `#33326F #52569A #191639 #C4A97F #7F88D4` | V3:2608–2677 |
| Cidade ao entardecer | `#9C566D #74366C #AF80AF #EDC3B2 #C5796F` | V4:0–144 |
| Doca | `#514340 #956C41 #73707C #DEB588 #C2C5C8` | V4:1658–2317 |
| Ginásio de pedra | `#6D5E6A #513A3F #8C7D8D #BB8557 #E5C39C` | V2:1209–1412 |
| Quarto à noite | `#1B1427 #332D49 #414F89 #906454 #D2BA8C` | V2:664–921 |

As cores incluem a pele do personagem e a legenda. Use como direção, não como código fixo.

## Ambiente pronto (`blender/ambiente.py`)
- **L-A1** Sol ou lua ficam **atrás** do personagem: tronco vira silhueta, sobra luz de borda no cabelo e nos ombros, e a sombra vem para a câmera.
- **L-A2** Uma cor só para tudo: céu, névoa, pele e borda saem do mesmo clima (`tarde`, `noite`, `dia`).
- **L-A3** O céu precisa de janela: menos tronco no fundo (`denso=.6`), senão ninguém vê sol, lua nem nuvem.
- **L-A4** Poça: só o espelho d'água aparece. A borda fica escondida por folhas caídas por cima (ideia do dono do projeto).
- **L-A5** Correndo, cada pisada levanta ~14 folhas que sobem no vácuo do corpo, ficam para trás e caem girando; mais folhas soltas no vento e um sopro de pó.
- **L-A6** Profundidade no céu: nuvens fofas em três camadas, cada uma com sua velocidade (`amb.vento(quadro, x_da_câmera)` a cada quadro). No chão, bancos de névoa entre as filas de árvores.
- **L-A7** Tronco nunca é poste. Toda árvore, até a do fundo, tem galho torto e copa em tufos: seco perto do chão, cheio para cima (`fl.veste`). Abra clareiras (`clareira=9`) para o céu respirar.
- **L17 [pedido do usuário]** Oclusão de ambiente em três tamanhos calculada da profundidade (`oclusao` em `historias/doca9/acaba.py`): fresta, encontro de parede e vão entre prédios. Escureça para azul-violeta, nunca para preto, e devolva cerca de 10% de brilho no geral.
- **L19** Luz que muda durante a cena precisa voltar ao valor original antes da próxima. No render em passadas (1 de cada 12 quadros por vez), uma luz que ficou baixa em uma passada escurece todas as seguintes e o vídeo pisca, embora cada imagem parada pareça certa. Antes de montar, meça o brilho médio quadro a quadro: um desvio que se repete a cada 2 ou 3 quadros é defeito, não efeito.
- **L18 [O]** Desfoque de fundo separa personagem de cidade cheia: foco na distância dele, luz distante vira bolinha. Na vista aérea, sem desfoque.
- **L20 [M do nosso render]** Cidade grande no processador: junte as peças paradas em poucas malhas e tire a emissão da névoa da lista de luzes (`funde()` e `leve()` em `blender/doca9.py`). Com 540 px de largura, 4 amostras ficam iguais a 6 a olho nu (diferença média de 0,8 em 255) e saem 30% mais rápido.

## Acabamento obrigatório: pintura realista com alma de desenho e as 18 técnicas

O usuário pediu "sempre com textura de desenho realista", "um realismo meio que de desenho", e mandou uma lista de 18 técnicas para "aplicar em tudo". Vale para toda cena nova.

| Técnica | Onde está pronta |
|---|---|
| modelos 3D | `blender/modelo2.py`, `povo.py`, `assets/bichos/` (bicho é sempre modelo de artista) |
| ruído procedural | `pintura.pele()`, `cenarios.pinta()` |
| mapa de normais | `cinema.normais()` (funciona sem UV) + `texturas/pbr/*_nor.jpg` |
| bump mapping | `cenarios.pinta(relevo=)`, `pintura.altura_rosto()` |
| rugosidade | `cinema.rugoso()` e o verniz irregular de `pintura.mundo()` |
| céu HDRI | `cinema.ceu_hdri()` + `texturas/hdri/` |
| luzes práticas | `cinema.pratica()`: toda lâmpada que aparece ilumina de verdade |
| sombras suaves | `cinema.suaves()` |
| oclusão de ambiente | dentro de `pintura.pele()`, `cidade.tinta()` e `cidade.parede()` |
| reflexo planar | `cinema.poca()`, asfalto molhado |
| refração da água | `cinema.agua()` (índice 1,33) |
| dispersão da luz | pele em `pintura.gente()`; arco-íris em `cinema.cristal()` |
| partículas | `quadro_cinema.particulas()` (poeira, brasa, pétala) |
| luz volumétrica | `quadro_cinema.ar_iluminado()` e `raios()`, `cinema.feixe()` |
| instâncias | `doca9.por()`, `floresta.folhas()`, multidão do `povo.py` |
| profundidade de campo | `cinema.foco()` |
| desfoque de movimento | `quadro_cinema.movimento()` |
| bloom + cor | `quadro_cinema.revela()` |

- **L21 [pedido do usuário]** Ordem de montagem: cria personagem, cenário e objetos → `pintura.realista()` antes do rosto, `pintura.mundo()` no cenário (posição do mundo), `pintura.mundo(solto=True)` no objeto que se move (senão a pincelada escorrega), `pintura.gente()` nos personagens → `cinema.suaves()` e `cinema.qualidade()`. No quadro: ar iluminado → partículas → movimento → `revela()` → `quadro_pintado.pinta()`.
- **L22 [aprendido em Lixo Lendário]** O casco invertido do contorno bloqueia a luz da cena: por meses os personagens pareceram chapados por causa disso. O contorno só pode existir para o raio da câmera (`pintura.traco_vaza()`); para sombra e luz difusa ele é transparente.
- **L23 [aprendido em Lixo Lendário]** Pincelada de pele nunca pega cor de olho, boca ou traço: some com esses pixels antes de pintar, senão o rosto fica encardido.
- **L24 [aprendido em Lixo Lendário]** Clarear multiplicando o amarelo dá limão esverdeado. Luz se clareia misturando creme (`#fff0d0`); sombra se escurece puxando para azul-violeta.
- **L25 [aprendido em Lixo Lendário]** Janela acesa com cor chapada parece falsa. Atrás do vidro há um cômodo modelado, com móvel, lâmpada, sombra e gente, fotografado uma vez e projetado com paralaxe (`comodos.py` e `cidade.comodo()`); a loja acesa pinta a calçada com a cor dela.
- **L26 [aprendido em Lixo Lendário]** Figurante usa o mesmo molde dos protagonistas (cabeça redonda, mechas, dedos), congelado em malha leve (`povo.py`). Gente de caixa é erro grave, mesmo no fundo.
- **L27 [pedido do usuário]** Nada de serrilhado, saída sempre em 2K (1440x2560). A ordem é que resolve: o quadro sai do 3D pequeno, a rede redesenha a linha, a redução alisa a borda e só depois entram pincelada, franja e grão, já no tamanho final (`efeitos/quadro_2k.py`, função `em_2k`). Pintar pequeno e ampliar depois é o que cria degrau. `dureza()` mede: acima de 0,5 ainda tem degrau.
- **L28 [aprendido em Lixo Lendário]** Poucas amostras tremem na parede. `quadro_cinema.firme()` traz o quadro anterior para a câmera de agora e mistura onde a cor cabe: 4 amostras com ele tremem menos (7) que 8 sem ele (11). Zera no começo de cada plano.
- **L29 [aprendido em Lixo Lendário]** Cena calma pode ser renderizada de 2 em 2 quadros, com o do meio criado por `efeitos/quadro_do_meio.py`; continuam 30 desenhos diferentes por segundo. Golpe, corrida e coisa voando: todos os quadros renderizados. O primeiro e o último quadro de cada plano são sempre renderizados (`roteiro.lista()`), para a rede nunca misturar dois planos.
- **L30 [aprendido em Lixo Lendário]** Céu de foto traz prédio e árvore borrados no horizonte: use a foto só para iluminar e pinte o céu que aparece (`monta.ceu_limpo()`). Janela distante espelhando o sol estoura e vira um sol na frente do prédio: limite o brilho do que está longe antes do bloom. Fachada em luz de fim de tarde precisa de contraste local, senão a pedra some.
- **L31 [reprovado em Lixo Lendário, 2026-12-29]** Rede que amplia 4 vezes inventa borda e apaga matéria: tecido, metal e pedra ficam iguais, com cara de plástico. Renderize perto do tamanho final (900x1600 com 3 amostras e limpeza de ruído custa uns 28 s) e amplie só 1,6 vez, sem rede.
- **L32 [reprovado em Lixo Lendário, 2026-12-29]** "Luz estranha" era cor demais: chave laranja + sombra roxa + tela salmão em tudo. Comece em luz neutra, dê uma cor só para cada fonte que se vê (tocha, brasa, céu do teto) e deixe a sombra puxar um fio para o azul.
- **L33 [M do nosso render]** Mancha de luz redonda no chão molhado é a lâmpada refletida: tire a lâmpada do reflexo (`seco('nome')`) e deixe refletir só o que existe na cena.
- **L34 [M do nosso render]** Metal precisa de alguma coisa para refletir. No escuro ele vira mancha: ponha uma faixa clara atrás da câmera (`retrato()`) e use rugosidade perto de .3, sem ruído por cima.
- **L35 [M do nosso render]** Luz que só ajuda uma pessoa se liga só a ela (`so('rosto', 'nina')`): o rosto aparece e o breu em volta continua breu.
- **L36 [M do nosso render]** Desfoque de movimento sem camada de velocidade: `borra()` em `historias/lixo_lendario/prova_fim.py` mede o caminho de cada ponto indo e voltando e só borra onde os dois batem. Nunca misture o quadro do plano vizinho.

## Cenário pintado em 2K (método atual, `historias/lixo_cel/`)
- **L37 [M do nosso render]** Não redesenhe o cenário a cada quadro. Faça um quadro-chave a cada 4 a 8 quadros (cor, luz do sol separada e distância) e leve a câmera **dentro** deles (`fundo_vivo.py`): a paralaxe é de verdade, a diferença para o render real foi de 0,6%, e o quadro cai de 40 s para menos de 1 s. A chave é pintada antes de ser levada, então a pincelada fica grudada na pedra e não ferve.
- **L38 [M do nosso render]** Sombra de quem se mexe: passe pequeno com chão branco e só o sol. A cor final perde apenas a parte que o sol pôs, então sombra em cima de sombra não escurece duas vezes.
- **L39 [erro achado, 2026-12-29]** O contorno é uma casca em volta da peça e tapa o sol dela: o cenário inteiro ficava no escuro sem motivo. Contorno não faz sombra (`mata.traco_sem_sombra()`).
- **L40 [M do nosso render]** Chuvisco em cenário chapado vem do sorteio entre muitas luzes. Deixe só o sol como luz sorteada (`emission_sampling = 'NONE'`, lâmpadas desligadas) e desenhe fogo e brilho no acabamento: 4 amostras saem limpas, e o quadro de 1440x2560 leva uns 13 s.
- **L41** Chama desenhada atrás da cabeça parece cabelo pegando fogo. Confira o que fica atrás do rosto em cada enquadramento.
- **L42** O chão onde a ação acontece precisa ser liso e claro o bastante para se ler pé, sombra e o que cai nele (`monta(patio=True)`). Tapete de folha só nas beiradas.
