# 12. Conferência e modelos de prompt

## Antes de animar
- [ ] Premissa cabe em uma frase e a primeira imagem já mostra o absurdo.
- [ ] Cada fato científico foi conferido.
- [ ] Personagens, nomes, monstros e lugares são originais.
- [ ] Um lugar = uma família de cor; a luz quente tem origem visível.
- [ ] Imagem parada do cenário aprovada antes do movimento.

## Cada golpe
- [ ] Carga de 8 quadros ou mais (25+ no golpe principal). Golpe de até 8.
- [ ] Contato visível. Alvo sai no quadro seguinte.
- [ ] Estrela, anel, poeira, tremor e barra na ordem do capítulo 3.
- [ ] Quadro de impacto só no golpe principal; legenda e HUD legíveis nele.
- [ ] Quem bate e quem assiste reagem.

## Vídeo pronto (meça com `scripts/`)
| Item | Faixa da referência | Como medir |
|---|---|---|
| Brilho médio | 83–108 | `stats.py` |
| Saturação média | 98–135 | `stats.py` |
| Quadros parados | até 0,6% | `stats.py` |
| Câmera parada | 10–18% | `stats.py` |
| Chicote | 2–8% | `stats.py` |
| Plano mediano | 1,8–4,6 s | `stats.py` |
| Quadros de impacto | 0–6 | `eventos.py` |
| Clarão de 1 quadro não planejado | 0 | `eventos.py` + `folha.py` |
| Volume | −14 LUFS, pico −1 dBTP | `ffmpeg -i v.mp4 -af ebur128=peak=true -f null -` |

Faixa é orientação. Uma cena triste pode sair dela com motivo. Se sair sem motivo, corrija e meça de novo.

Olho humano: silhueta lida em 0,3 s? mãos encostam no que seguram? pés escorregam? legenda cobre rosto ou contato? ferida, sujeira e roupa continuam iguais? a floresta tem fileiras ou virou papel de parede?

## Erros comuns
| Sintoma | Causa | Correção |
|---|---|---|
| Golpe fraco | Pouca carga | Alongue a carga, encurte o golpe |
| Personagem parece adesivo | Falta luz da cena, sombra e filete | P7, L4, L6 |
| Floresta chapada | Mesma nitidez em tudo | C5, L10 |
| Fogo parece fumaça | Partícula borrada | E8 |
| Tela confusa | Tudo brilha ao mesmo tempo | Uma fonte quente, uma ação |
| Impacto cansa | Uso demais | Máximo ~1 a cada 15 s, em grupos justificados |
| Fantasma no corte | Borrão somou quadros de dois planos | Limite os subquadros ao início do plano (`cena.js` já faz) |
| Olhos duplos na virada | Poucos subquadros de borrão | 5 ou 6 subquadros, só nos quadros rápidos |
| Não se vê em que bateu | Herói na frente do contato | Leve o herói para o lado; alvo e batida livres na tela |
| Movimento duro | Membros param juntos | Tronco, cabeça, braço, roupa em sequência |

## Prompt de imagem (quando o usuário usar gerador)
> Vertical 9:16. Personagem **plano, cartoon 2D de traço escuro**, cabeça redonda grande, rosto pequeno, corpo simples em dois tons: [descrição original, 3 formas de cor]. Dentro de um cenário **pintado e detalhado em profundidade**: [lugar], [5 fileiras ou planos], [textura principal]. Base de cor [fria/quente], única luz [oposta] vinda de [fonte visível], que ilumina a pele e o chão. Névoa separando os planos, primeiro plano desfocado, sombra violeta no chão. Espaço livre entre 64% e 82% da altura para legenda. Sem texto, sem logotipo.

## Prompt de movimento (um plano, uma ação)
> [Quem] [prepara: verbo, ~1 s], [age: verbo, muito rápido], [consequência em objeto e lugar, ~1 s]. Câmera [aproxima devagar / acompanha de lado / chicoteia até…]. [Elemento leve] no ar. Traço e rosto constantes, sem mudar roupa ou marcas. Terminar em pose clara.

Faça quadro de impacto, HUD, cartões e legendas **na edição**, com `efeitos.js`. Geradores erram texto e contagem de quadros.
