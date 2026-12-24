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

## Ordem de montagem de uma floresta
1. Céu ou névoa em degradê. 2. Fileiras distantes sem textura. 3. Névoa. 4. Fileira média. 5. Fachos. 6. Ramos verdes. 7. Samambaias na linha do chão. 8. Chão escuro e folhas de trás para frente, crescendo. 9. Tronco principal com placas e musgo. 10. Personagens com sombra. 11. Luz quente local. 12. Folhas desfocadas perto da lente. 13. Vinheta leve.

A função `cenario()` de `assets/cena-exemplo.html` faz quase toda essa ordem em Canvas 2D (faltam as folhas desfocadas perto da lente). Em 3D, use as mesmas fileiras como planos com paralaxe.
