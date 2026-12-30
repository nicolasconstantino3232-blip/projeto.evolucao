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
- **H23 [M]** Em 5 dos 11 impactos achados pelo programa há um ataque forte a menos de 1 quadro (V5:147 e 1548, V1:2462, V4:244 e 3860). Nos demais o detector não achou; pode estar coberto pela voz.
- **H24 [H]** Cada efeito visual tem som de material: folha, madeira, corrente, vidro, fogo, e um toque curto para painel. Coloque o som no quadro do contato, não no início do movimento.
- **H25 [H]** Um instante de silêncio antes do golpe grande aumenta o peso.

## Achados da segunda passada (todos os quadros olhados)
- **H26 [O]** Relógio na placa do inimigo mostra o tempo até o golpe; ao zerar, ele ataca (V5:1867–1894).
- **H27 [O]** O HUD pode sair do lugar: o coração cai da barra girando e o herói olha para ela (V5:1735–1751).
- **H28 [O]** Regra de escolha se demonstra no objeto: o cartão recusado encolhe em retângulo, fica cinza ou quebra em cacos (V5:2253–2281, V1:267–272).
- **H29 [O]** Cartão tem vida: imagem que pulsa, reflexo diagonal, verso com símbolo, e palavra que acende quando é dita (V5:2320–2405, V1:1513–1532).
- **H30 [O]** Subir ponto é um caminho: o ponto desce pela lista até a linha, a linha acende, o rosto ganha luz dourada (V1:3248–3300).
- **H31 [O]** Poder riscado da lista some do corpo no mesmo instante (V4:2711–2830).
- **H32 [O]** Balão branco de letra a letra é só para personagem de jogo antigo; o mundo vivo usa placa escura (V3:1201–1361).
- **H33 [O]** Traço amarelo feito à mão circula o ponto fraco em ~10 quadros (V1:2656–2669).
- **H34 [O]** A placa do inimigo fecha quando o assunto muda (V1:1612–1617). Texto para ler pede ~60 quadros de câmera parada (V3:2683–2767).
- **H35 [O]** Narração de abertura respira: grave frase por frase com pausa de verdade entre elas (0,3 a 1,2 s), guarde o tempo de cada frase e acenda a palavra da legenda por ele (`historias/doca9/voz/gera_voz.py` grava, `roteiro_apresenta.py` marca). A voz fica pelo menos 6 dB acima da cama de som.
- **H36 [O]** Narração de estúdio (ElevenLabs): gere a história inteira em uma tomada só, para a voz não mudar de humor entre as frases, e corte depois (`historias/doca9/voz/corta_voz.py`). Transcreva o áudio pronto: serve para conferir se a voz disse o roteiro palavra por palavra e dá o tempo real de cada palavra para a legenda.
- **H37 [M do nosso render]** Meça a voz sobre o fundo frase por frase, não pela média: a média da cena dava 12 dB e "até virar parede" estava com 0,1 dB, engolida pelo estrondo. Abaixo de 8 dB, o fundo desce só naquela frase, com subida e descida suaves (`apresenta_som.py`).
- **H38 [O]** Som que conta a história também aparece escrito, porque muita gente assiste sem áudio: "toc" pequeno e claro na mão do herói, "TOC" grande e âmbar na parede. Tamanho e cor dizem quem bateu.
- **H42 [O]** Virar jogo no meio da história: a tela engasga (2 picos de falha, 5 e 3 quadros), linhas de TV somem em 40 quadros e só então nível, corações e carga aparecem. O personagem **olha para o painel** quando ele abre; sem isso o HUD parece colado no vídeo.
- **H43 [O]** Painel que muda de valor conta história: "AR LÁ FORA: VENENO" riscado e trocado por "LIMPO" na hora em que a voz diz a palavra.
- **H44 [O]** Ficha de bicho: nível, nome e uma linha com humor ou aviso, ligada à cabeça dele por um fio. A ficha fica parada e o fio acompanha; ela fecha antes de o bicho sair da tela.
- **H45 [O]** Final com escolha: a imagem congela e perde a cor, a pergunta aparece, as cartas A e B giram e entram uma por vez, cada uma brilha quando a voz fala dela, barra de 5 segundos e "comente A ou B". As duas opções têm que custar alguma coisa. Código: `historias/doca9/jogo_hud.py` e `jogo_som.py`.
- **H46 [M do nosso render]** Texto de jogo: nunca menos de 17 px de altura em 720 de largura (rótulo) e 21 px (frase). O quadro que congela merece render em 1080, porque fica 8 segundos na tela.
- **H47 [do usuário, Doca 9]** O lugar que a voz cita é o lugar da imagem. "Buraco no teto" se filma no teto: a pessoa deitada embaixo dele, o chão longe lá embaixo e a luz caindo do furo.
- **H48 [aprendido em Doca 9]** Para deitar uma cena que já existe em pé, não refaça a pose: prenda personagem, objetos e buraco a um eixo e gire o eixo 90 graus (`EIXO`, `RT` e `P()` em `historias/doca9/solda_teto.py`). Só a gravidade muda: o que cai, o pano e a luz são refeitos à mão.
- **H49 [aprendido em Doca 9]** Bicho com olho na lateral da cabeça (capivara, cavalo, coelho) se apresenta de lado ou em três quartos, com sol no rosto. De frente, o olho some e o bicho fica sem expressão.
- **H50 [aprendido em Doca 9]** Pelo feito de lâminas transparentes soma a velocidade de cada lâmina no passe de movimento: o corpo borra e a perna vira fantasma. Tire esse bicho do borrão (`PELO_ALFA` em `historias/doca9/acaba.py`) e confira ampliado, com os quadros vizinhos, porque em quadro solto o defeito não aparece.
- **H51 [aprendido em Doca 9]** Objeto que está na mão tem destino: guardar no bolso, largar, entregar ou levar para o plano seguinte. Escondê-lo quando a mão sai para outra tarefa é erro grave. Guardar leva uns 12 quadros: a mão vai ao bolso, empurra e sai vazia.
- **H52 [aprendido em Doca 9]** Palavra de som escrita na tela (TOC) fica do lado de onde o som vem e nunca em cima da mão que está agindo.

## Dublagem [pedido do usuário, 2026-12-30: "coloque uma voz masculina pra contar a história, e cada personagem com a sua própria voz"]
- **H40** Narrador é homem de voz grave e só conta. Quem está na cena fala por si: a fala do personagem sai da boca do narrador e vai para a dele. Legenda de personagem tem cor própria.
- **H41** Grave todas as falas de uma voz numa tomada só, com pausas, e recorte por palavra (`lixo_cel/dublagem.py`). O tom fica igual e gasta menos crédito.
- **H42 [erro achado]** O tempo das palavras que a transcrição devolve pode adiantar ou atrasar até 0,3 s. Confira o corte pela onda do som (`DB.onda`) antes de prender a boca nele.
- **H43** A boca segue a força do som, quadro a quadro, com poucas formas (`DB.bocas`), e fecha entre as palavras.
- **H44** Meça a folga da voz na faixa da fala, frase por frase. Abaixo de 6 dB, o efeito está cobrindo: abaixe o efeito, não suba a voz.
