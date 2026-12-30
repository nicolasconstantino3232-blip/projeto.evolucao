---
name: estilo-cartoon-isekai
description: Cria, roteiriza, anima e revisa vídeos verticais no estilo cartoon isekai/RPG, com personagens 2D de traço escuro dentro de mundos pintados em profundidade, floresta detalhada, monstros, fogo e faíscas, quadros de impacto de anime, HUD de jogo, cartões de magia e legenda com palavra âmbar. Traz um livro de regras medido em 5 vídeos (16.698 quadros) e código pronto dos efeitos, da floresta, de personagem e de monstro em 3D. Use sempre que o usuário pedir vídeo "nesse estilo", isekai, "acordou dentro do jogo", RPG animado, luta cartoon, chute ou soco com impacto, monstro na floresta, escola de poderes, arena, efeito de faísca, fogo, poeira ou onda de choque para cartoon, prompt de cena desse tipo, ou quando quiser comparar ou analisar um vídeo com esse padrão, mesmo sem citar o nome da skill.
---

# Estilo cartoon isekai

O estilo em uma linha: **gente simples e plana, mundo rico e profundo, golpe curtíssimo com consequência longa, ciência real vencendo a luta.**

Esta skill diz *como deve parecer e se mover*. Para o motor 3D com esqueleto, voz e som, use também `cartoon-shorts-kit`, se estiver disponível. Quando as duas discordarem, vale esta: aqui há HUD, quadro de impacto, vinheta leve, cenas roxas e pergunta final.

## Padrão aprovado pelo usuário
A corrida de `assets/padrao-corrida-tarde.mp4` e `assets/padrao-corrida-noite.mp4` foi aprovada como padrão. Toda corrida nova parte de `blender/cena_corrida.py` com `corre()` de `movimento.py`, sem mudar o ciclo. Personagem, árvores, luz, poças e folhas dessas cenas são a referência de acabamento.

## Leia só o que a etapa pede
| Vou… | Leia em `references/` |
|---|---|
| escrever a história | `09-narrativa.md` |
| desenhar ou atuar personagem | `01-personagens-e-atuacao.md` |
| animar golpe, corrida, queda, objeto | `02-fisica-e-animacao.md` |
| fazer fogo, faísca, impacto, magia, onda | `03-efeitos-e-particulas.md` |
| montar floresta ou outro lugar (8 ambientes prontos em `blender/cenarios.py`; personagem andando dentro deles: `blender/cena_mundo.py`, acabamento e som em `efeitos/acaba_mundo.py` e `som_mundo.py`) | `04-cenarios-e-florestas.md` |
| dar um superpoder ao personagem (17 prontos em `efeitos/poderes_extra.py`) | `03-efeitos-e-particulas.md` |
| criar monstro | `05-monstros-e-criaturas.md` |
| planejar câmera e transição | `06-camera-cortes-transicoes.md` |
| escolher luz e paleta | `07-luz-cor-textura.md` |
| fazer HUD, cartão, legenda, som | `08-hud-legendas-som.md` |
| achar um exemplo na referência | `10-mapa-dos-videos.md` |
| saber quão certa é uma regra | `11-cobertura-e-limites.md` |
| achar o tempo exato de um movimento | `13-diario-quadro-a-quadro.md` |
| revisar ou escrever prompt para gerador | `12-checklists-e-prompts.md` |

Os 13 capítulos são o **livro de regras**, com 347 regras numeradas. Cada regra tem número (F6, E1, C5…) e marca: **[M]** medido, **[O]** visto, **[E]** estimativa, **[H]** hipótese. Cite o número ao justificar uma escolha. Regra sem marca é cuidado de produção, não achado.

## As 12 regras que fazem o estilo
1. Cabeça-bola grande, rosto pequeno, corpo-tábua, contorno escuro (P1–P4).
2. Personagem plano recebe luz, sombra e filete do cenário (P7, L4).
3. Carga 25–30 quadros, golpe até 8, consequência 20–30 (F0).
4. Golpe principal: quadro vinho com figura creme → invertido claro com figura laranja → meio a meio. 3 quadros (E1). Em close de punho, silhueta sobre preto (E25).
5. Depois: estrela 3–6, anel 5–6, tremor ~7, poeira 20–30, barra 20–25.
6. Corrida em ciclo de 10 quadros; o mundo corre, o corpo fica no lugar da tela (F6).
7. Floresta em 3–5 fileiras com névoa; troncos saem pelo topo; chão de folhas individuais (C1–C8).
8. Base fria + uma luz quente de origem visível (L2).
9. Câmera quase sempre andando devagar; reenquadrar antes de cortar (K1, K3).
10. Transição feita de algo da cena: fogo, nuvem, roupa, poeira (K10).
11. Painel abre como linha → caixa → texto; HUD conta a verdade da história (H4, H7).
12. Legenda de 1–4 palavras, branca, uma palavra âmbar, sem quique e sem efeito por cima (H14–H19).

## Fluxo
1. **Combine o essencial.** Tema, duração, série ou avulso, como será feito (código, gerador de imagem/vídeo ou só roteiro). Se o pedido já responde, siga.
2. **Roteiro** pelo esqueleto do capítulo 9. Confira os fatos científicos. Mostre antes de produzir quando o vídeo for longo.
3. **Ficha por frase:** ação completa, expressão, câmera, luz, efeito com quadro, HUD, som, transição.
4. **Uma imagem parada** do cenário com personagem. Compare com P1–P7, C1–C10 e L1–L6. Só então anime.
5. **Animação** com função do quadro: mesmo quadro, mesma imagem. Contatos e efeitos usam a mesma constante de tempo; não digite o momento duas vezes.
6. **Teste os trechos difíceis primeiro** em baixa resolução: golpe principal, corrida, transição.
7. **Revise medindo** (abaixo) e olhando folhas de quadros. Corrija, renderize, meça de novo. Se a skill `critico-de-video` estiver disponível, passe o vídeo inteiro por ela: um erro grave reprova, e só vai para o usuário depois de corrigido.
8. **Entregue** o vídeo e diga o que passou, o que não passou e o que não foi verificado.

## Código incluído
- `scripts/efeitos.js`: `impacto`, `estrela`, `anel`, `poeira`, `brasas`, `chama`, `luz`, `tremor`, `painel`, `barra`, `legenda`. Canvas 2D sem dependências; `k` é o número de quadros desde o evento. Em Remotion, desenhe num `<canvas>` com `useCurrentFrame()`; em three.js, use como camada por cima. Só `impacto` precisa de cenário e figuras em camadas separadas.
- `blender/`: **personagem 2D com volume e floresta. Comece por ele** (`pip install bpy numpy pillow`; roda sem abrir o Blender).
  - `modelo.py`: `Personagem(...)`, `.pose(**q)`, rosto por parâmetros, `saia_pontas()`, e dois exemplos originais, `teo()` e `lia()`. Crie outros mudando pele, cabelo, `cab` e `roupa`; não mude as proporções (P35–P40).
  - `movimento.py`: `anima(chaves, f)` com atraso por junta, `corre(f)`, `respira`, `pisca`, `fala`, `Punhos`, `Dedos` (com os gestos de `MAO`: contar, apontar, joinha, punho, pinça) e `Mola` para pano.
  - `floresta.py`: `montar()`, `nevoa()`, `coracao()`.
  - `coreografia.py` + `cena_luta.py`: **luta corpo a corpo** na floresta (F38 a F40, K27); acabamento em `efeitos/luta_corpo_monta.py`, som em `som_corpo.py`.
  - `cena_poder.py`: **luta de poderes** no mesmo mundo (E51 a E53, K28). Ordem: `cena_poder.py pontos`, `efeitos/luta_poder_sim.py` (4 filmes de fogo), `cena_poder.py floresta` (EXR com profundidade), `luta_poder_monta.py`, `som_poder.py`.
  - `modelo2.py`: **personagens com mais detalhe, use por padrão em cena nova e em close** (P43–P46): `Heroi(...)`, mesmas poses de `modelo.py`; exemplos `teo_cidade()`, `teo_frio()`, `lia()`. `modelo.py` continua para as cenas já aprovadas e figurante. `teste_ficha.py modelo2:lia saida.jpg` desenha frente, 3/4, perfil, costas e closes. Em `cena_mundo.py`, `QUEM=lia` troca quem anda e `ELENCO=modelo` volta ao desenho simples.
  - `teste_modelo.py` (4 vistas), `teste_movimento.py` (fala, corrida, chute, pulo, dedos), `teste_cena.py` (os dois na floresta), `teste_corrida.py` (ciclo de lado).
  - `cena_corrida.py`: corrida na floresta em duas camadas, `fundo` e `gente`, juntadas com `junta`. Renderize em segundo plano: o fundo leva perto de 15 s por quadro em 4 núcleos.
- `blender/ambiente.py`: céu pintado com sol ou lua, sombra, névoa, poças que refletem, folhas voando e pó. `blender/cena_corrida.py` mostra tudo junto.
- `blender/besouro.py`: monstro detalhado com brasa; `blender/teste_besouro.py` gera 3 ângulos.
- `historias/alavanca/`: storyboard completo de exemplo (`roteiro.json`, `quadros.py` desenha, `prancha.cjs` monta PNG e PDF).
- `blender/roupas_doca9.py`: figurino temático de Doca 9 (P47 a P51). `teo_doca()`, `lia_doca()`, `magna_doca()` e `morador(0..3)`; monte outros com `Morador(..., kit=[ombreira(), oculos(), cinto_ferramentas(), arnes(), bateria(), casaco_longo(), corrente(), capacete(), poncho()...])`. Confira com `teste_ficha.py roupas_doca9:teo_doca saida.jpg ABCD`; `historias/doca9/prancha_figurino.py` junta todos numa prancha.
- `historias/doca9/`: storyboard da série Doca 9, episódio 1 "Não Fecha" (16 quadros). `ep1.py` anima a abertura (drone, solda, mergulho, mercado) numa cidade só, `acaba.py` põe poderes, oclusão, borrão e foco, `ep1_som.py` faz o som e `ep1_monta.py` o título soldado e as legendas. `quadros.py` monta a cidade de sucata (`blender/doca9.py`) e o elenco (`blender/elenco_doca9.py`: Magna, Conferente, ferrugem, gente de ferro); `fora.py` faz o outro lado do buraco; `acaba.py` desenha os poderes por cima; `prancha.cjs` monta as páginas. O modo `servidor` do `quadros.py` mantém a cidade montada e relê as cenas do disco, para testar enquadramento sem esperar.
- `historias/doca9/` também tem a apresentação da série (80 s, narrada): `antes.py` faz o prólogo (porto, bombas, mar seco, a cidade subindo), `ep1.py` o presente, `roteiro_apresenta.py` guarda falas e tempos, `apresenta_som.py` a trilha e `apresenta_monta.py` título, nomes, legendas e final. Cuidado com ritmo e colisão: K30, F41 e N23. `cidade_verde.py` é o que existe do outro lado do teto: cidade abandonada de dia, com hera, rio, viaduto partido e cachoeira. Nela correm os animais de `blender/manada.py` (cavalos a galope, cervos, capivaras): regras M30 a M37, som em `animais_som.py`.
- O Téo no teto (`historias/doca9/solda_teto.py`): fim do voo e a cena do parafuso que cai para cima, filmada também de dentro do buraco. `episodio_som.py` e `episodio_monta.py` juntam o começo do episódio inteiro (passado, poderes, voo, teto e a parte de jogo).
- Animais de verdade: `blender/cavalo_real.py` (cavalo) e `blender/bichos3d.py` (cervo e capivara) usam modelos de artista em `assets/bichos/` (cite os autores de `CREDITOS.md`). A série virando jogo, com fichas e escolha A/B: `historias/doca9/jogo_hud.py`, `jogo_alvos.py` e `jogo_som.py`; cenas em `cidade_verde.py`.
- `historias/lixo_lendario/`: a série mais nova (pintura realista, 18 técnicas). `roteiro.py` tem falas, tempos e planos; `filme.py` as 17 cenas como funções do tempo; `ensaio.py` miniaturas com colisão de câmera; `regua.py` mede onde cada um cai na tela sem renderizar (use antes de gastar render); `monta.py` faz efeito, 2K, placas e legenda; `som.py` o som. Leia L21 a L29 em `references/07-luz-cor-textura.md`.
- **Estilo e movimento atuais (use estes em cena nova):** `historias/lixo_cel/`, no visual dos vídeos de referência: cor chapada, sombra recortada, contorno escuro e cenário pintado, tudo em 1440x2560. `prova_cena.py` é a cena-modelo (Nina varre, o dragão espirra); o movimento é desenhado com `blender/desenho.py` (`Folha` para gente, `FolhaBicho` para bicho) e medido com `mede()` antes do render. `mata.py` faz a floresta com ruína, `boneco.py` a gente, `dragao_cel.py` o dragão, `fundo_vivo.py` leva a câmera dentro do cenário, `folhas_soltas.py` as folhas, `tela.py` os efeitos e textos, `prova_monta.py` a montagem e `prova_som.py` o som. O episódio 1 inteiro segue o mesmo caminho: `parte2_planos.py` a `parte4_planos.py` (cenas), `parte2.py` a `parte4.py` (montagem e efeitos), `parte*_som.py` (som), `dublagem.py` (vozes e bocas), `ruina.py` (masmorra grandiosa), `sabao2d.py` e `oleo2d.py` (desenhos explicativos). Leia F52 a F58, L37 a L42, M41 a M43, C45 a C49 e H40 a H44.
- **Visual anterior (reprovado para esta série, guardado como referência):** `blender/materia.py` (tecido, couro, borracha, metal, pedra de foto livre, pintados na cor do figurino), `blender/gesto.py` (ator e bicho com mola, atraso, pé preso no chão, cambalhota) e a cena-modelo `historias/lixo_lendario/prova.py`, com `prova_render.py` (render em 900x1600 que pula quadro pronto), `prova_fim.py` (cor, desfoque de movimento e 2K sem rede) e `prova_som.py`. Leia P57, F48 a F51, E58 a E61 e L31 a L36. O caminho antigo (render pequeno ampliado por rede) foi reprovado.
- `texturas/pintadas/`: 252 texturas em 39 grupos (mato, grama, casca, chão, tijolo, telhado, parede, piso, porta, fachada, carro, pneu, rua, pedra, castelo, metal, lava, gelo, neve, tecido…), já com cara de pintura e licença CC0. Veja `texturas/catalogo.jpg` antes de escolher; origem em `texturas/creditos.csv`.
  - No Blender: `from texturas import textura; mat = textura('casa_tijolo', 1, escala=1.2)`.
  - Mais texturas: `texturas/baixar.py` (Poly Haven), `texturas/baixar_ambientcg.py`, depois `texturas/pintar.py`. Foto crua não entra em cena: passe sempre pelo `pintar.py`. No personagem não use textura: a pele é lisa (P42).
- `kit3d/`: versão antiga em three.js, com som. O visual do personagem foi reprovado (boneco liso); aproveite só `som.py`, HUD, legenda e linha do tempo.
  - `floresta.js`: `criarFloresta(cena, {semente, troncos})`; `mover(metros, quadro)` faz a mata correr.
  - `boneco.js`: `new Boneco({pele, roupa, faixa, calca, bota, cabelo})`, `.pose({...})` e `correr(f)`. Mão de cinco dedos, rosto por parâmetros (olho, pupila, sobrancelha, boca), saia e trança com atraso.
  - `javali.js`: monstro com rachaduras de brasa, chama no lombo, galope, tombo e olhos `X X`.
  - `cena.js`: linha do tempo, câmera, borrão por subquadros, impacto, HUD e legenda. Troque aqui história e tempos.
  - `som.py`: efeitos sintetizados nos mesmos quadros. Não há voz; ponha a narração antes de publicar.
- `assets/cena-exemplo.html`: versão simples só em Canvas 2D, sem dependências, para testar um efeito rápido. Renderize com `node scripts/render_exemplo.cjs saida/`.

```bash
npm i three                                   # e playwright com Chromium, ffmpeg, numpy
node kit3d/render.cjs t/ --quadros 60,95,254 --w 540    # teste rápido, olhe antes de seguir
node kit3d/render.cjs q/ --de 0 --ate 195 &   # vídeo inteiro: divida em partes paralelas
node kit3d/render.cjs q/ --de 195 --ate 390 & wait
python3 kit3d/som.py som.wav
ffmpeg -framerate 30 -i q/%05d.jpg -i som.wav -vf eq=gamma=1.07:saturation=1.03 -c:v libx264 -crf 17 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -shortest video.mp4
```
Os personagens do kit são um exemplo original. Para outra história, mude cores, cabelo e bicho; não repita Nina e o javali em todo vídeo.

## Medir uma referência ou o próprio vídeo
```bash
pip install opencv-python-headless numpy librosa     # e ffmpeg
python3 scripts/medir.py dados/ v1.mp4 v2.mp4        # todos os quadros; cria dados/v1.csv e dados/frames/v1/
python3 scripts/stats.py dados/ v1 v2                # resumo
ffmpeg -i v1.mp4 -ac 1 -ar 22050 dados/v1.wav        # opcional, para sincronia
python3 scripts/eventos.py dados/ v1 v2              # impactos, cortes, paletas
python3 scripts/folha.py dados/ v1 6 13 5 120 folhas/          # 1 em cada 6
python3 scripts/folha.py dados/ v1 1 10 4 156 folhas/ 800 840  # trecho seguido
```
Compare com as faixas do capítulo 12.

## Cuidados
- **Estilo sim, cópia não.** Não reproduza personagens, nomes, roteiros, cenas ou marcas dos vídeos analisados. As citações de quadro servem para estudar o princípio.
- **Diga a cobertura real.** Medir todos os quadros não é o mesmo que olhar todos. Informe os dois números.
- **Clarões:** no máximo 3 por segundo.
- **Não prometa resultado idêntico** ao da referência com a cena de exemplo; diga o que ainda falta de desenho, cenário ou voz.
