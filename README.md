# PROJETO EVOLUÇÃO

Aplicativo pessoal (PWA) para organizar treinos de musculação, cardio na esteira, alimentação, lista de compras e progresso. Feito em HTML, CSS e JavaScript puro, sem servidor e sem dependências pagas. Os dados ficam salvos no próprio aparelho (LocalStorage).

## O que tem no app

- **Início**: treino do dia, resumo da semana, hidratação, próxima refeição e dica do dia.
- **Treinos**: rotina de segunda a sexta já cadastrada, aquecimento, foto real de cada exercício (início e final do movimento), músculos, séries, execução passo a passo, marcação de séries e exercícios, timer de descanso (60–90 s, ajustável), registro de carga e observações, substituição de exercícios e progresso do treino.
- **Cardio**: cronômetro de intervalos (iniciar, pausar, continuar, finalizar), caminhada × trote leve, configuração dos intervalos, opção de trocar trote por caminhada, histórico e estimativa aproximada de calorias.
- **Alimentação**: 6 refeições com porções flexíveis, trocas por alternativas, marcação de refeições feitas, edição, novos alimentos, foto própria da sua comida e controle de água.
- **Lista de compras**: por categorias, marcar comprado, adicionar, remover e editar quantidades.
- **Progresso**: treinos da semana, frequência, cardios, refeições, gráficos tocáveis, calendário, histórico por dia, evolução de cargas e registro opcional de peso e medidas.
- **Perfil**: dados editáveis, descanso padrão, lembretes, notificações, calendário (.ics), backup (exportar/importar) e zerar registros.

## Arquivos

```
projeto-evolucao/
├── index.html            Página do app
├── css/app.css           Visual (tema escuro grafite + verde-limão)
├── js/data.js            Rotina, exercícios, refeições, compras e créditos
├── js/app.js             Toda a lógica do app
├── sw.js                 Service worker (funciona offline)
├── manifest.webmanifest  Instalação como app (PWA)
├── icons/                Ícones do app
├── img/ex/               Fotos dos exercícios (início e final do movimento)
├── img/food/             Fotos de alimentos
└── .nojekyll             Necessário para o GitHub Pages
```

## 1. Abrir e testar no computador

O service worker e a instalação só funcionam via `http://localhost` ou `https://`, então use um servidor local simples:

1. Descompacte a pasta `projeto-evolucao`.
2. Abra um terminal dentro dela e rode **um** destes comandos:
   - Python: `python3 -m http.server 8000`
   - Node: `npx serve .`
3. Abra `http://localhost:8000` no navegador.
4. Para simular o celular: Chrome → F12 → ícone de celular (modo dispositivo) → escolha "iPhone".

Abrir o `index.html` com dois cliques também funciona para olhar as telas, mas o modo offline e a instalação não.

## 2. Publicar de graça na internet

### Opção A — Netlify Drop (mais fácil, 2 minutos)
1. Acesse **app.netlify.com/drop** e crie uma conta grátis.
2. Arraste a pasta `projeto-evolucao` inteira para a página.
3. Pronto: o Netlify gera um endereço `https://algum-nome.netlify.app`. Você pode trocar o nome em *Site configuration → Change site name*.

### Opção B — GitHub Pages
1. Crie uma conta em github.com e um repositório novo (ex.: `projeto-evolucao`), público.
2. Clique em *Add file → Upload files* e envie **o conteúdo** da pasta (index.html, css, js, img, icons, sw.js, manifest.webmanifest, .nojekyll).
3. Vá em *Settings → Pages*, em *Branch* escolha `main` e pasta `/ (root)` e salve.
4. Em 1–2 minutos o app estará em `https://SEU-USUARIO.github.io/projeto-evolucao/`.

Ao atualizar arquivos depois, aumente o número em `const CACHE = 'projeto-evolucao-v1'` no `sw.js` (ex.: `v2`) para os aparelhos baixarem a versão nova.

## 3. Adicionar à tela inicial do iPhone

1. Abra o endereço publicado no **Safari** (precisa ser o Safari).
2. Toque no botão **Compartilhar** (quadrado com seta para cima).
3. Role e toque em **Adicionar à Tela de Início**.
4. Confirme o nome "Evolução" e toque em **Adicionar**.

O app abre em tela cheia, sem barra do navegador, e funciona offline depois da primeira abertura. Importante: os dados do app instalado ficam separados dos dados do Safari. Use sempre o ícone da tela inicial.

## 4. Backup dos seus dados

Os dados ficam só no aparelho e no navegador onde você usa o app. Se apagar os dados do Safari, trocar de celular ou desinstalar o app, eles se perdem. Por isso:

- **Exportar**: Perfil → *Exportar backup*. No iPhone, escolha *Salvar em Arquivos* (iCloud Drive). O arquivo se chama `projeto-evolucao-backup-AAAA-MM-DD.json`.
- **Alternativa**: Perfil → *Copiar backup como texto* e cole em Notas ou num e-mail para você mesmo.
- **Restaurar**: Perfil → *Importar arquivo* (ou cole o texto em *Copiar backup como texto / colar backup* → *Restaurar do texto*) e confirme.
- **Sugestão**: faça um backup por semana, por exemplo na sexta depois do treino.

## Lembretes e notificações (limitações reais)

- **Água**: lembrete no intervalo escolhido enquanto o app estiver aberto (aviso na tela e, se permitido, notificação do sistema).
- **Treino pendente**: aviso na tela Início a partir do horário do treino.
- **Com o app fechado**: navegadores não permitem que um app sem servidor agende notificações. A alternativa que funciona de verdade no iPhone é **Perfil → Adicionar treinos ao calendário (.ics)**: cria eventos de segunda a sexta no seu horário, com alarme 15 minutos antes.
- Notificações do sistema no iPhone exigem iOS 16.4 ou mais novo e o app instalado na tela inicial.

## Fotos e créditos

- Fotos dos exercícios: **Free Exercise DB** (github.com/yuhonas/free-exercise-db), domínio público (Unlicense).
- Fotos de frutas e hortaliças: **Fruits-360**, de Mihai Oltean (github.com/fruits-360), licença **CC BY-SA 4.0**. Imagens recortadas e redimensionadas.
- Foto do café: amostra do **scikit-image**, por Rachel Michetti, domínio público (CC0).
- Em cada refeição você pode usar **uma foto sua** (Editar → Usar minha foto). Ela fica salva no aparelho.
- Se alguma foto não carregar, o app mostra uma imagem alternativa local.

## Avisos

As orientações de treino e alimentação são gerais. Elas não substituem acompanhamento de profissional de educação física, nutricionista ou médico. Não treine com dor, respeite o descanso e procure orientação se tiver alguma condição de saúde.
