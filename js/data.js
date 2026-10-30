/* PROJETO EVOLUÇÃO — dados iniciais (rotina, catálogo de exercícios, refeições e compras) */
'use strict';

const IMG = (id, f) => `img/ex/${id.toLowerCase()}-${f || 0}.jpg`;

/* Catálogo de exercícios: nome, músculos, fotos (início/fim do movimento) e execução */
const CATALOGO = {
  chest_press: {
    nome: 'Chest press (supino máquina)', musculos: 'Peitoral, ombro anterior e tríceps',
    foto: 'Leverage_Chest_Press',
    passos: ['Ajuste o banco para as pegadas ficarem na altura do meio do peito.', 'Costas apoiadas, ombros para trás e peito aberto.', 'Empurre as pegadas à frente soltando o ar, sem travar os cotovelos.', 'Volte devagar, controlando o peso, sem bater as placas.'],
    subs: ['supino_halteres', 'flexao_bracos', 'cable_chest_press']
  },
  supino_inclinado_maq: {
    nome: 'Supino inclinado máquina', musculos: 'Peitoral superior, ombro anterior e tríceps',
    foto: 'Leverage_Incline_Chest_Press',
    passos: ['Ajuste o banco para as pegadas ficarem na linha da parte de cima do peito.', 'Mantenha as costas apoiadas e os pés firmes no chão.', 'Empurre para cima e à frente sem travar os cotovelos.', 'Desça controlando por cerca de 2 segundos.'],
    subs: ['supino_halteres', 'flexao_bracos']
  },
  peck_deck: {
    nome: 'Peck deck', musculos: 'Peitoral',
    foto: 'Butterfly',
    passos: ['Ajuste o banco para os braços ficarem na altura dos ombros.', 'Cotovelos levemente flexionados durante todo o movimento.', 'Feche os braços à frente do peito, contraindo o peitoral.', 'Abra devagar até sentir um alongamento confortável.'],
    subs: ['crucifixo_halteres', 'cable_chest_press']
  },
  triceps_polia: {
    nome: 'Tríceps na polia', musculos: 'Tríceps',
    foto: 'Triceps_Pushdown',
    passos: ['Fique de frente para a polia com a barra na altura do peito.', 'Cotovelos colados ao corpo, sem se mover para frente.', 'Estenda os braços até embaixo, sem travar.', 'Suba devagar até o antebraço ficar paralelo ao chão.'],
    subs: ['triceps_corda', 'triceps_banco']
  },
  puxada_frontal: {
    nome: 'Puxada frontal', musculos: 'Dorsais (costas) e bíceps',
    foto: 'Wide-Grip_Lat_Pulldown',
    passos: ['Ajuste o apoio das coxas e segure a barra um pouco mais aberta que os ombros.', 'Peito aberto e tronco levemente inclinado para trás.', 'Puxe a barra até a altura do queixo/peito, levando os cotovelos para baixo.', 'Suba devagar, estendendo os braços sem soltar o peso.'],
    subs: ['puxada_fechada', 'remada_unilateral']
  },
  remada_sentada: {
    nome: 'Remada sentada', musculos: 'Meio das costas, dorsais e bíceps',
    foto: 'Seated_Cable_Rows',
    passos: ['Sente com os joelhos levemente flexionados e a coluna reta.', 'Puxe a pegada em direção ao abdômen, juntando as escápulas.', 'Mantenha o tronco parado, sem jogar o corpo para trás.', 'Volte estendendo os braços com controle.'],
    subs: ['remada_unilateral', 'remada_curvada_halteres']
  },
  rosca_maquina: {
    nome: 'Rosca bíceps na máquina', musculos: 'Bíceps',
    foto: 'Machine_Bicep_Curl',
    passos: ['Ajuste o banco para os cotovelos ficarem alinhados ao eixo da máquina.', 'Braços apoiados e punhos firmes.', 'Flexione os cotovelos trazendo as pegadas em direção aos ombros.', 'Desça devagar até quase estender os braços.'],
    subs: ['rosca_halteres', 'rosca_martelo']
  },
  rosca_scott: {
    nome: 'Rosca Scott', musculos: 'Bíceps',
    foto: 'Machine_Preacher_Curls',
    passos: ['Apoie a parte de trás dos braços no banco Scott.', 'Segure a pegada com as palmas para cima.', 'Suba o peso flexionando os cotovelos, sem tirar os braços do apoio.', 'Desça devagar, sem estender totalmente de forma brusca.'],
    subs: ['rosca_halteres', 'rosca_martelo']
  },
  leg_press: {
    nome: 'Leg press 45°', musculos: 'Quadríceps, glúteos e posteriores',
    foto: 'Leg_Press',
    passos: ['Costas e quadril bem apoiados no encosto.', 'Pés na largura dos ombros, no meio da plataforma.', 'Destrave e desça até os joelhos formarem cerca de 90°, sem tirar o quadril do banco.', 'Empurre com o pé inteiro, sem travar os joelhos no final.'],
    subs: ['agachamento_goblet', 'agachamento_livre']
  },
  extensora: {
    nome: 'Cadeira extensora', musculos: 'Quadríceps',
    foto: 'Leg_Extensions',
    passos: ['Ajuste o encosto para o joelho ficar alinhado ao eixo da máquina.', 'O rolo deve ficar logo acima do tornozelo.', 'Estenda as pernas até em cima, sem dar tranco.', 'Desça devagar.'],
    subs: ['agachamento_livre', 'afundo']
  },
  mesa_flexora: {
    nome: 'Mesa flexora', musculos: 'Posteriores da coxa',
    foto: 'Lying_Leg_Curls',
    passos: ['Deite de bruços com o joelho logo após a borda do banco.', 'O rolo fica atrás do tornozelo, acima do calcanhar.', 'Flexione os joelhos levando os calcanhares em direção ao glúteo.', 'Volte devagar, sem tirar o quadril do banco.'],
    subs: ['flexora_sentada', 'ponte_unilateral']
  },
  abdutora: {
    nome: 'Abdutora', musculos: 'Glúteo médio e lateral do quadril',
    foto: 'Thigh_Abductor',
    passos: ['Sente com as costas apoiadas e as pernas encostadas nas almofadas.', 'Abra as pernas empurrando as almofadas para fora.', 'Segure um instante no final do movimento.', 'Feche devagar, sem deixar o peso bater.'],
    subs: ['ponte_gluteos']
  },
  panturrilha: {
    nome: 'Panturrilha', musculos: 'Panturrilhas',
    foto: 'Seated_Calf_Raise',
    passos: ['Apoie a ponta dos pés na plataforma, calcanhares livres.', 'Suba nas pontas dos pés o máximo confortável.', 'Segure um segundo em cima.', 'Desça devagar até alongar a panturrilha.'],
    subs: ['panturrilha_em_pe']
  },
  desenvolvimento_maq: {
    nome: 'Desenvolvimento de ombros na máquina', musculos: 'Ombros e tríceps',
    foto: 'Leverage_Shoulder_Press',
    passos: ['Ajuste o banco para as pegadas ficarem na altura dos ombros.', 'Costas apoiadas e abdômen firme.', 'Empurre para cima sem travar os cotovelos.', 'Desça devagar até a altura das orelhas.'],
    subs: ['desenvolvimento_halteres']
  },
  elevacao_lateral_maq: {
    nome: 'Elevação lateral na máquina', musculos: 'Ombro (deltoide lateral)',
    foto: 'Cable_Seated_Lateral_Raise',
    passos: ['Sente com o tronco reto e os braços ao lado do corpo.', 'Cotovelos levemente flexionados.', 'Eleve os braços para os lados até a altura dos ombros.', 'Desça devagar. Use carga leve: é um músculo pequeno.'],
    subs: ['elevacao_lateral_halteres']
  },
  abdominal_maq: {
    nome: 'Abdominal na máquina', musculos: 'Abdômen',
    foto: 'Ab_Crunch_Machine',
    passos: ['Ajuste o banco e segure as pegadas.', 'Enrole o tronco para frente, aproximando as costelas do quadril.', 'Solte o ar ao descer o tronco.', 'Volte devagar, sem puxar o pescoço.'],
    subs: ['abdominal_solo', 'abdominal_polia']
  },
  prancha: {
    nome: 'Prancha', musculos: 'Abdômen e estabilizadores do tronco',
    foto: 'Plank', fotoPrincipal: 1, repsLabel: 'tempo confortável',
    passos: ['Apoie antebraços e pontas dos pés no chão (ou os joelhos, para facilitar).', 'Corpo alinhado da cabeça aos pés, sem deixar o quadril cair.', 'Respire normalmente e contraia o abdômen.', 'Comece com 15 a 30 segundos e aumente aos poucos.'],
    subs: ['abdominal_solo']
  },
  agachamento_assistido: {
    nome: 'Agachamento assistido', musculos: 'Quadríceps e glúteos',
    foto: 'Chair_Squat',
    passos: ['Segure em um apoio firme (barra, máquina ou espaldar) à sua frente.', 'Pés na largura dos ombros.', 'Desça o quadril para trás como se fosse sentar, até onde for confortável.', 'Suba empurrando o chão, usando o apoio só para equilíbrio.'],
    subs: ['agachamento_livre', 'agachamento_goblet', 'leg_press']
  },
  ponte_gluteos: {
    nome: 'Ponte de glúteos / elevação pélvica', musculos: 'Glúteos e posteriores',
    foto: 'Butt_Lift_Bridge',
    passos: ['Deite de costas com os joelhos flexionados e os pés apoiados.', 'Contraia o glúteo e eleve o quadril até alinhar com joelhos e ombros.', 'Segure um segundo em cima.', 'Desça devagar.'],
    subs: ['elevacao_pelvica_barra', 'ponte_unilateral']
  },

  /* ---------- Substitutos ---------- */
  supino_halteres: { nome: 'Supino com halteres', musculos: 'Peitoral, ombros e tríceps', foto: 'Dumbbell_Bench_Press',
    passos: ['Deite no banco com um halter em cada mão, na altura do peito.', 'Empurre para cima até quase estender os braços.', 'Desça devagar, cotovelos a cerca de 45° do corpo.'] },
  flexao_bracos: { nome: 'Flexão de braços (pode apoiar os joelhos)', musculos: 'Peitoral, ombros e tríceps', foto: 'Pushups',
    passos: ['Mãos um pouco mais abertas que os ombros.', 'Corpo alinhado; apoie os joelhos se precisar.', 'Desça o peito em direção ao chão e empurre de volta.'] },
  cable_chest_press: { nome: 'Supino na polia (em pé)', musculos: 'Peitoral e tríceps', foto: 'Cable_Chest_Press',
    passos: ['Fique entre as polias, um pé à frente.', 'Empurre as pegadas à frente do peito.', 'Volte controlando.'] },
  crucifixo_halteres: { nome: 'Crucifixo com halteres', musculos: 'Peitoral', foto: 'Dumbbell_Flyes',
    passos: ['Deitado, braços acima do peito com cotovelos levemente dobrados.', 'Abra os braços até sentir alongamento confortável.', 'Feche como se abraçasse uma árvore.'] },
  triceps_corda: { nome: 'Tríceps na polia com corda', musculos: 'Tríceps', foto: 'Triceps_Pushdown_-_Rope_Attachment',
    passos: ['Cotovelos colados ao corpo.', 'Estenda os braços abrindo a corda no final.', 'Suba devagar.'] },
  triceps_banco: { nome: 'Tríceps no banco', musculos: 'Tríceps', foto: 'Bench_Dips',
    passos: ['Mãos apoiadas na borda do banco, joelhos dobrados.', 'Desça flexionando os cotovelos até onde for confortável.', 'Suba estendendo os braços.'] },
  puxada_fechada: { nome: 'Puxada com pegada fechada', musculos: 'Dorsais e bíceps', foto: 'Close-Grip_Front_Lat_Pulldown',
    passos: ['Pegada na largura dos ombros.', 'Puxe a barra até o peito.', 'Suba devagar.'] },
  remada_unilateral: { nome: 'Remada unilateral com halter', musculos: 'Costas e bíceps', foto: 'One-Arm_Dumbbell_Row',
    passos: ['Apoie joelho e mão no banco, coluna reta.', 'Puxe o halter em direção ao quadril.', 'Desça devagar.'] },
  remada_curvada_halteres: { nome: 'Remada curvada com halteres', musculos: 'Costas e bíceps', foto: 'Bent_Over_Two-Dumbbell_Row',
    passos: ['Incline o tronco à frente com a coluna reta e joelhos flexionados.', 'Puxe os halteres em direção ao abdômen.', 'Desça com controle.'] },
  rosca_halteres: { nome: 'Rosca direta com halteres', musculos: 'Bíceps', foto: 'Dumbbell_Bicep_Curl',
    passos: ['Em pé, cotovelos ao lado do corpo.', 'Suba os halteres girando as palmas para cima.', 'Desça devagar.'] },
  rosca_martelo: { nome: 'Rosca martelo', musculos: 'Bíceps e antebraço', foto: 'Hammer_Curls',
    passos: ['Palmas viradas uma para a outra.', 'Suba os halteres sem balançar o corpo.', 'Desça devagar.'] },
  agachamento_goblet: { nome: 'Agachamento goblet (halter no peito)', musculos: 'Quadríceps e glúteos', foto: 'Goblet_Squat',
    passos: ['Segure um halter junto ao peito.', 'Desça o quadril para trás e para baixo, peito aberto.', 'Suba empurrando o chão.'] },
  agachamento_livre: { nome: 'Agachamento com peso corporal', musculos: 'Quadríceps e glúteos', foto: 'Bodyweight_Squat',
    passos: ['Pés na largura dos ombros.', 'Desça como se fosse sentar numa cadeira.', 'Suba sem deixar os joelhos caírem para dentro.'] },
  afundo: { nome: 'Afundo com halteres', musculos: 'Quadríceps e glúteos', foto: 'Dumbbell_Lunges',
    passos: ['Dê um passo à frente.', 'Desça até os dois joelhos formarem cerca de 90°.', 'Volte e alterne as pernas.'] },
  flexora_sentada: { nome: 'Cadeira flexora (sentada)', musculos: 'Posteriores da coxa', foto: 'Seated_Leg_Curl',
    passos: ['Joelho alinhado ao eixo da máquina.', 'Flexione puxando o rolo para baixo.', 'Volte devagar.'] },
  ponte_unilateral: { nome: 'Ponte de glúteos unilateral', musculos: 'Glúteos e posteriores', foto: 'Single_Leg_Glute_Bridge',
    passos: ['Deitado, um pé apoiado e a outra perna estendida.', 'Eleve o quadril contraindo o glúteo.', 'Desça devagar e troque de lado.'] },
  panturrilha_em_pe: { nome: 'Panturrilha em pé', musculos: 'Panturrilhas', foto: 'Standing_Calf_Raises',
    passos: ['Ponta dos pés em um degrau.', 'Suba nas pontas dos pés.', 'Desça devagar.'] },
  desenvolvimento_halteres: { nome: 'Desenvolvimento com halteres', musculos: 'Ombros e tríceps', foto: 'Dumbbell_Shoulder_Press',
    passos: ['Sentado, halteres na altura dos ombros.', 'Empurre para cima sem travar os cotovelos.', 'Desça devagar.'] },
  elevacao_lateral_halteres: { nome: 'Elevação lateral com halteres', musculos: 'Ombro (deltoide lateral)', foto: 'Side_Lateral_Raise',
    passos: ['Em pé, halteres ao lado do corpo.', 'Eleve os braços para os lados até a altura dos ombros.', 'Desça devagar.'] },
  abdominal_solo: { nome: 'Abdominal no solo', musculos: 'Abdômen', foto: 'Crunches',
    passos: ['Deitado, joelhos dobrados.', 'Tire os ombros do chão contraindo o abdômen.', 'Volte devagar, sem puxar o pescoço.'] },
  abdominal_polia: { nome: 'Abdominal na polia', musculos: 'Abdômen', foto: 'Cable_Crunch',
    passos: ['Ajoelhado em frente à polia, corda junto à cabeça.', 'Enrole o tronco para baixo.', 'Suba devagar.'] },
  elevacao_pelvica_barra: { nome: 'Elevação pélvica com barra', musculos: 'Glúteos', foto: 'Barbell_Hip_Thrust',
    passos: ['Costas apoiadas no banco, barra sobre o quadril (use proteção).', 'Eleve o quadril até alinhar o tronco.', 'Desça devagar. Comece com pouca carga.'] }
};

/* Rotina semanal — cadastrada exatamente como pedida */
const ROTINA = {
  seg: { dia: 'Segunda-feira', curto: 'Seg', foco: 'Peito e tríceps',
    exercicios: ['chest_press', 'supino_inclinado_maq', 'peck_deck', 'triceps_polia'],
    cardio: { texto: '15 minutos de caminhada e trote leve, se confortável.', min: 15 } },
  ter: { dia: 'Terça-feira', curto: 'Ter', foco: 'Costas e bíceps',
    exercicios: ['puxada_frontal', 'remada_sentada', 'rosca_maquina', 'rosca_scott'],
    cardio: { texto: '15 a 20 minutos de caminhada ou caminhada intercalada com corrida leve.', min: 18 } },
  qua: { dia: 'Quarta-feira', curto: 'Qua', foco: 'Pernas',
    exercicios: ['leg_press', 'extensora', 'mesa_flexora', 'abdutora', 'panturrilha'],
    cardio: { texto: 'Cardio leve: caminhada de 10 a 15 minutos.', min: 12 } },
  qui: { dia: 'Quinta-feira', curto: 'Qui', foco: 'Ombros e abdômen',
    exercicios: ['desenvolvimento_maq', 'elevacao_lateral_maq', 'abdominal_maq', 'prancha'],
    cardio: { texto: '15 a 20 minutos de caminhada intercalada com trote leve.', min: 18 } },
  sex: { dia: 'Sexta-feira', curto: 'Sex', foco: 'Corpo todo',
    exercicios: ['agachamento_assistido', 'chest_press', 'puxada_frontal', 'ponte_gluteos'],
    cardio: { texto: '15 a 20 minutos em ritmo confortável.', min: 18 } }
};
const DIAS_TREINO = ['seg', 'ter', 'qua', 'qui', 'sex'];

const AQUECIMENTO = [
  '2–3 min de caminhada leve na esteira ou bicicleta',
  'Círculos de ombros e braços (10 para cada lado)',
  'Rotação de quadril e tornozelos',
  '1 série leve do primeiro exercício (carga bem baixa)'
];

/* Refeições — orientação geral, flexível */
const REFEICOES = [
  { id: 'cafe', nome: 'Café da manhã', hora: '07:00', foto: 'img/food/cafe.jpg',
    itens: [
      { t: '2 ovos', porcao: 'mexidos, cozidos ou na frigideira', alts: ['1 ovo + 1 fatia de queijo', 'Omelete com tomate'] },
      { t: '2 fatias de pão integral', porcao: 'ou 2 torradas integrais', alts: ['2 torradas integrais', '1 pão francês', 'Tapioca média'] },
      { t: 'Requeijão', porcao: 'quantidade moderada, se desejar', alts: ['Queijo branco', 'Manteiga (pouca)'] },
      { t: 'Café com leite', porcao: '1 xícara', alts: ['Café preto', 'Leite com achocolatado (às vezes)'] }
    ],
    alternativa: 'Alternativa: fruta com aveia ou iogurte.' },
  { id: 'lanche1', nome: 'Lanche da manhã', hora: '10:00', foto: 'img/food/banana.jpg',
    itens: [
      { t: 'Banana', porcao: '1 unidade', alts: ['Maçã', 'Mamão (1 fatia)', 'Laranja', 'Outra fruta da época'] },
      { t: 'Iogurte natural', porcao: '1 pote, se desejar', alts: ['Copo de leite', 'Punhado de amendoim'] }
    ] },
  { id: 'almoco', nome: 'Almoço', hora: '12:30', foto: 'img/food/tomate.jpg',
    itens: [
      { t: 'Arroz', porcao: '4–6 colheres de sopa (ajuste à fome)', alts: ['Macarrão', 'Batata cozida', 'Batata-doce'] },
      { t: 'Feijão', porcao: '1 concha', alts: ['Lentilha', 'Grão-de-bico'] },
      { t: 'Frango grelhado', porcao: '1 filé do tamanho da palma da mão', alts: ['Carne moída', 'Ovos', 'Peixe', 'Carne de panela'] },
      { t: 'Salada', porcao: 'pepino, tomate, alface ou cenoura à vontade', alts: ['Legumes cozidos', 'Repolho com cenoura'] },
      { t: 'Batata-doce (opcional)', porcao: 'no forno ou air fryer', alts: ['Mandioca', 'Abóbora'] }
    ] },
  { id: 'pretreino', nome: 'Lanche / pré-treino', hora: '16:00', foto: 'img/food/maca.jpg',
    itens: [
      { t: 'Pão com ovo', porcao: '1 pão', alts: ['Pão com queijo', 'Tapioca com ovo', 'Cuscuz com ovo'] },
      { t: 'Uma fruta', porcao: '1 unidade', alts: ['Banana', 'Maçã', 'Laranja'] },
      { t: 'Água', porcao: '1–2 copos', alts: [] }
    ] },
  { id: 'jantar', nome: 'Jantar', hora: '20:00', foto: 'img/food/pepino.jpg',
    itens: [
      { t: 'Frango, ovos ou carne', porcao: '1 porção do tamanho da palma da mão', alts: ['Omelete', 'Carne moída', 'Peixe'] },
      { t: 'Arroz, feijão ou batata', porcao: 'ajuste à fome do dia', alts: ['Macarrão', 'Batata-doce', 'Cuscuz'] },
      { t: 'Salada e legumes', porcao: 'metade do prato, se possível', alts: ['Legumes refogados', 'Sopa de legumes'] }
    ],
    alternativa: 'Varie as opções sem eliminar grupos alimentares.' },
  { id: 'ceia', nome: 'Ceia (opcional)', hora: '22:00', foto: 'img/food/maca.jpg', opcional: true,
    itens: [
      { t: 'Iogurte ou fruta', porcao: 'só se tiver fome', alts: ['Copo de leite', 'Fruta', 'Chá com torrada'] }
    ] }
];

const CATEGORIAS = ['Proteínas', 'Grãos e cereais', 'Padaria', 'Frutas', 'Verduras e legumes', 'Laticínios', 'Outros'];

const COMPRAS = [
  ['Ovos', '2 dúzias', 'Proteínas'], ['Frango', '1,5 kg', 'Proteínas'], ['Carne moída', '1 kg', 'Proteínas'],
  ['Arroz', '5 kg', 'Grãos e cereais'], ['Feijão', '1 kg', 'Grãos e cereais'], ['Aveia', '1 pacote', 'Grãos e cereais'],
  ['Batata-doce', '1 kg', 'Verduras e legumes'], ['Banana', '1 penca', 'Frutas'], ['Maçã', '6 unidades', 'Frutas'],
  ['Pão integral', '1 pacote', 'Padaria'], ['Iogurte', '6 potes', 'Laticínios'], ['Pepino', '3 unidades', 'Verduras e legumes'],
  ['Tomate', '6 unidades', 'Verduras e legumes'], ['Cenoura', '4 unidades', 'Verduras e legumes'], ['Alface', '1 pé', 'Verduras e legumes']
];

const DICAS = [
  'Respeite o descanso: o músculo cresce na recuperação, não só no treino.',
  'Sentiu dor (diferente de cansaço muscular)? Pare o exercício e reduza a carga.',
  'Durma bem: 7 a 9 horas ajudam na força e na disposição.',
  'Progrida aos poucos: quando 12 repetições ficarem fáceis, aumente um pouco a carga.',
  'Constância vale mais que intensidade. Treinar bem 5 dias é melhor que exagerar em 1.',
  'Beba água ao longo do dia, não só durante o treino.',
  'Fins de semana são para recuperação: uma caminhada leve já é ótima.'
];

const CREDITOS = [
  { item: 'Fotos dos exercícios e aparelhos', fonte: 'Free Exercise DB (github.com/yuhonas/free-exercise-db)', licenca: 'Domínio público (Unlicense)' },
  { item: 'Fotos de frutas e hortaliças', fonte: 'Fruits-360, de Mihai Oltean (github.com/fruits-360)', licenca: 'CC BY-SA 4.0 — imagens recortadas e redimensionadas' },
  { item: 'Foto do café', fonte: 'scikit-image sample data, por Rachel Michetti', licenca: 'Domínio público (CC0)' }
];
