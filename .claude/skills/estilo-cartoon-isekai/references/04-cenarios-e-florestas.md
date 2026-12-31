# 4. Cenários, árvores e florestas

Princípio **C0 [O]**: mundo cheio de detalhe pintado, com **um** caminho claro para o olho. O detalhe mora na textura e na profundidade, não em contrastes espalhados.

## Modelo de árvore 1: conífera da floresta azul (V5, V1, V3)
- **C1 [O]** Tronco muito alto e quase cilíndrico, que **sai pelo topo do quadro**. A copa não aparece; por isso a floresta parece enorme.
- **C2 [O]** Casca em placas verticais longas, separadas por sulcos escuros ondulados. Sobre cada placa, riscos marrom-rosados mais claros. Lado da luz quente, lado oposto violeta.
- **C3 [O]** Base abre em raízes grossas, com musgo nas dobras e folhas acumuladas.
- **C4 [O]** Troncos têm tocos de galho quebrado. Alguns galhos finos levam ramos de folhas pequenas verde-limão, só no meio da altura.
- **C5 [O]** De 3 a 5 fileiras: (1) tronco nítido perto, (2) troncos médios, (3) troncos finos sem textura, (4) névoa. Cada fileira perde contraste e puxa para azul-acinzentado.
- **C6 [O]** Fachos de luz inclinados e poucos. Samambaias e folhas largas escondem o encontro do tronco com o chão.

## Chão de folhas
- **C7 [O]** Folhas **individuais**, com ponta, nervura e sombra: ferrugem, laranja, mostarda, castanho. Perto da câmera são enormes; longe viram manchas.
- **C8 [O]** O terço de baixo da tela é quase só chão. É ali que a legenda e os anéis de choque aparecem.
- **C9 [O]** Pedras com musgo, algumas pedras azuladas, cogumelos, galhos caídos. Nada repetido em grade.
- **C10 [O]** Versão dia: névoa verde-oliva quente e arbusto verde-limão muito claro na frente (V5:979–1128). Versão noite: base azul-violeta com o fogo como luz principal.

## Modelo de árvore 2: Pântano Carmesim (V1:2118 em diante, V3 início)
- **C11 [O]** Troncos escuros, torcidos, com raízes em forma de garra; folhagem vermelha recortada em cachos.
- **C12 [O]** Névoa roxa em **faixas horizontais**. Chão de placas de lama ou pedra rachada com musgo escuro.
- **C13 [O]** Acentos ciano pequenos (cogumelo, inseto, planta) para quebrar o vermelho e o roxo.
- **C14 [O]** Coisas que contam história: placa torta, corvo que voa quando o herói chega, lápides, pétalas passando perto da lente.
- **C15 [O]** Árvore com rosto: casca forma sobrancelha e boca; só os olhos acendem.

## Modelo de árvore 3: árvore-cidade (V5:1176–1260)
- **C16 [O]** Tronco trançado de muitos cipós, copa em nuvens de folhas, plataformas com casas e torres, cachoeiras caindo dos galhos, barcos voadores minúsculos para dar escala.
- **C17 [O]** Em volta, tapete de árvores redondas e cônicas verdes, com algumas amarelas e laranja, rio fino, montanhas nevadas, céu com nuvens riscadas.

## Outros lugares
| Lugar | O que o define |
|---|---|
| Quarto gamer | Roxo e vermelho, luz só do monitor, latas, pôster, teclado |
| Vazio branco | Mármore, colunas azuladas, piso em arcos, correntes coloridas como único peso |
| Cidade de magos | Lanternas quentes, casas de madeira aparente, varais de bandeiras, chão de tábuas |
| Taverna-guilda | Tudo dentro de um tronco: piso com anéis de crescimento, lustre redondo, mural de papéis |
| Escola | Corredor xadrez azul e creme, tijolo, arcos, sol entrando em manchas |
| Ginásio de pedra | Blocos roxos, arquibancada de madeira, faixas de cor, refletores |
| Doca | Contêineres coloridos, corrente enferrujada, faixas amarelas e pretas, placas |
| Arena | Milhares de figurantes simples, chão creme muito limpo para a luta aparecer |
| Mina e penhasco | Pedra violeta com luz âmbar; azul de tempestade com raio |

- **C18 [O]** Todo lugar tem objetos vivos: bandeira, lanterna, gancho que balança, plateia, fumaça, pássaro.
- **C19 [O]** Texto no mundo é curto e útil à história ou à piada.
- **C20 [O]** Dano fica: vidro quebrado, areia, rachadura e papel no chão continuam nas cenas seguintes.
- **C21 [O]** O chão ao redor do herói é mais simples que o fundo. Silhueta primeiro.

## Achados da segunda passada (todos os quadros olhados)
- **C22 [O]** Galhos e folhas grandes cruzam a lente a cada ~25 quadros numa corrida e dão velocidade (V3:587–691).
- **C23 [O]** Folha enorme desfocada cai rente à lente em ~20 quadros para dar respiro a uma pausa (V1:1829–1846).
- **C24 [O]** Fila de lugares numa subida: cada andar tem uma cor e muda a luz do rosto (V4:3395–3519).
- **C25 [O]** Hipótese ou passado ganha outro mundo gráfico: pergaminho bege de traço marrom; dissolve por blocos para voltar (V3:2033–2113, 2533–2620).
- **C26 [O]** Tamanho se compara colocando um volume translúcido do lugar antigo dentro do novo (V4:3601–3669).
- **C27 [O]** O herói minúsculo num geral frio logo depois do triunfo mede a queda (V1:1226–1276).

## Ordem de montagem de uma floresta
1. Céu ou névoa em degradê. 2. Fileiras distantes sem textura. 3. Névoa. 4. Fileira média. 5. Fachos. 6. Ramos verdes. 7. Samambaias na linha do chão. 8. Chão escuro e folhas de trás para frente, crescendo. 9. Tronco principal com placas e musgo. 10. Personagens com sombra. 11. Luz quente local. 12. Folhas desfocadas perto da lente. 13. Vinheta leve.

A função `cenario()` de `assets/cena-exemplo.html` faz quase toda essa ordem em Canvas 2D (faltam as folhas desfocadas perto da lente). Em 3D, `kit3d/floresta.js` traz a floresta pronta: troncos com placas e raízes, 15 mil folhas soltas, ramos, samambaias, névoa e fachos, em trechos de 24 m que se emendam para a corrida.

## Ambientes prontos (pedido do usuário)
`blender/cenarios.py` monta oito: `pantano`, `cidade`, `abandonada`, `deserto`, `neve`, `vulcao`, `gruta`, `reino`. Prova rápida: `python cenarios.py <nome> saida.png 360`. Vídeo: `python cenarios.py <nome> camadas <pasta> 720 90` e depois `python efeitos/acaba.py <pasta> <nome> <saida>`. Som: `efeitos/som_ambientes.py`.

- **C28 [regra do projeto]** Cada ambiente tem três profundidades: detalhe rente à lente, palco do personagem e um marco grande ao fundo (vulcão, castelo, mesa de pedra, fila de letreiros).
- **C29 [regra do projeto]** Uma cor manda no lugar: pântano verde, cidade roxa, abandonada dourada, deserto laranja, neve azul, vulcão vermelho, gruta violeta, reino azul-céu. Céu, névoa, luz e pele saem dessa cor.
- **C30 [regra do projeto]** Uma luz de cor oposta chama o olho: lampião no pântano, janela da cabana na neve, vitrine na rua.
- **C31 [regra do projeto]** O ar nunca fica vazio: chuva, neve, brasa, pólen, areia, pétala ou vaga-lume, sempre com lugar no espaço para sumir atrás das coisas.
- **C32 [regra do projeto]** O personagem veste o lugar: agasalho na neve, casaco na cidade.
- **C33 [regra do projeto]** Lugar novo abre com a placa "ÁREA DESCOBERTA" por cerca de 2 segundos.
- **C34 [pedido do usuário]** Personagem mexe no lugar e o lugar responde: o teto do carro afunda quando ele cai, o bonde balança quando ele corre em cima, a bandeira vira quando ele passa, a poça abre anéis, o lampião oscila com a pancada, o cachorro sai da frente. Cada cena precisa de pelo menos três dessas respostas.
- **C35 [O]** Cidade vista do alto se desenha com luz: postes em fila, becos acesos, toldos listrados e faixas no chão. Chão vazio com manchas grandes vira estampa camuflada; encha com contêiner, carreta, barraca e pintura legível.
- **C36 [O]** Textura de foto pede escala pela peça: 2 m para parede, 17 m para casco de navio. Repetida pequena em peça grande vira xadrez.
- **C37 [pedido do usuário]** O outro lado do teto de Doca 9 é uma cidade grande, vazia e tomada pelo mato, de dia (`historias/doca9/cidade_verde.py`). O choque vem do contraste: dentro é noite, ferrugem e laranja; fora é azul, verde e silêncio.
- **C38 [O]** Cidade abandonada pede três coisas em cada prédio: janela funda com vidro inteiro, quebrado e sumido misturados; topo comido, com laje e pilar à mostra; hera em cortina que cai do alto e outra que sobe do chão. Um prédio tombado sobre o vizinho dá a silhueta que se lembra depois.
- **C39 [O]** Mato em teto ou rua nasce em manchas e nas frestas. Espalhado por igual, vira gramado e esconde o lugar: deixe chapa e letreiro à mostra. Planta repetida milhares de vezes é um molde só, copiado em triângulos minúsculos (`semeia()`): 230 mil moitas montam em 1 segundo.
- **C40 [M do nosso render]** Cenário de volta completa não tem lado de trás: chão, galhos, folha seca e moita em todas as direções (`floresta.VOLTA`), céu preso no mundo (`mata.ceu_volta`), névoa em anel (`bruma_volta`) e uma roda livre por onde a câmera passa (`roda`). Fotografe de 8 ângulos antes de animar. As copas novas não fazem sombra, senão o palco escurece.
- **C41 [M do nosso render; ver C46]** Com a câmera girando, desenhe o cenário em todos os quadros. Montar entre quadros-chave quebra os galhos e estica a borda. O grão sai juntando os quadros vizinhos pela distância de cada ponto (`fundo_vivo.junta_vizinhos`); sem isso, a pincelada ferve.
- **C42 [M do nosso render]** Sombra e luz de efeito só existem onde há chão. O horizonte vem da câmera de verdade (`horizonte.py`). Horizonte fixo desenha uma linha escura atravessando os troncos quando a câmera sobe ou inclina.
- **C43 [M do nosso render]** Câmera baixa vê o topo: tronco de 13 m termina no ar e vira "pau de pé". Com `floresta.ALTO = 32`, o tronco e a copa continuam até sair da tela, sem fazer sombra no palco. Confira os quadros em que a câmera está perto do chão.
- **C44 [M do nosso render; ver C46]** Câmera lenta (menos de 0,8° e 4 cm por quadro) aceita cenário desenhado de 4 em 4 quadros (`chaves = 4`), medido em 0,1% a 0,4% de diferença. Câmera que gira rápido pede todos os quadros (`chaves = 1`).
- **C45 [pedido do usuário, 2026-12-30: "deixe muito bom como se fosse de um filme"]** Masmorra de cinema tem escala, história e três distâncias. `lixo_cel/ruina.py` põe em volta do pátio um anel de colunas gigantes com arcos partidos, rosácea por onde a luz entra em feixes, guardiões de pedra de olho aceso, braseiros, estandartes rasgados, correntes com lanterna, ossada e espadas de quem perdeu, e um medalhão no chão. Perto: quente e nítido. Meio: roxo. Longe: azul na névoa.
- **C46 [M do nosso render]** Quantos quadros do cenário desenhar depende de quanto a câmera anda, não do tempo: até 4 quadros de distância se ela andou no máximo 10 cm entre eles, 2 se andou até 16 cm, senão todos (`palco.chaves_calmas`, ligado por padrão). Diferença medida contra o desenho de verdade: 1% da área com 9 cm, 3% com 26 cm. Substitui C41 e C44 no método atual.
- **C47 [erro achado, 2026-12-30]** Barra de portão e galho fino viravam fantasma no quadro reconstruído, porque a conta não acha o que é mais fino do que o deslocamento. `fundo_vivo.leva` tenta também a distância mais perto e a mais longe da vizinhança e fica com a que fecha.
- **C48** O que se mexe sozinho no cenário (chama do braseiro) não pode ser reconstruído: fica fora do desenho e entra na montagem com desenho novo a 30 por segundo, tapado pela coluna que estiver na frente (`chamas2d.py`).
- **C49** A luz conta a virada: a mata é azul e fria durante o perigo e clareia para dourado quando o chefão não volta (`parte4.ceu4` e `raios_sol`).
- **C50 [pedido do usuário, 2026-12-31: "quero um cenário todo trabalhado e detalhado"]** Nenhuma parede lisa, nenhuma janela igual à vizinha. Vista o prédio em camadas (`historias/mistura/patio_rico.py`): fundo (torres e morros na névoa), telhado telha a telha com mansarda, fachada (tijolo aparente, hera, jardineira, veneziana, estandarte, vitral), vão com algo dentro (porta, armário, mural, lanterna acesa), canto com assunto próprio (um jardim por elemento) e chão vivo (mato na junta, folha, mochila, livro). O miolo da ação fica livre. Tudo que se vê tem dono ou função na história.
