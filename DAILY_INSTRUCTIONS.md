# Instruções da tarefa diária — Daily Brief

Lido pela tarefa agendada antes de cada edição. Mudou uma preferência? Atualize este arquivo
(e registre em `memory/feedback.jsonl`), não o prompt da tarefa.

## Entrega
- Até **07h30 (America/Sao_Paulo)**, todos os dias.
- Terça a domingo: Daily (formato abaixo). Sábado e domingo: mesmos 14 blocos, mas Aprenda, Ideia e
  Ideias & Perspectivas mais abertos e exploratórios (história, ciência, cultura, viagens, natureza).
- Segunda-feira: Weekly Brief (14 blocos + últimos 7 dias, próximos 7 dias com agenda, evolução
  semanal dos indicadores e do clima, síntese para a Fazenda, **Relatórios do agro** (desde 16/11/2026,
  ver abaixo), 5 leituras em Ideias & Perspectivas).
- Formato: **documento no Claude** (conector Claude Docs), título `Daily Brief — DD/MM/AAAA`
  (`Weekly Brief — DD/MM/AAAA` na segunda). Português do Brasil. Leitura de 15–20 min.
- **E-mail com PDF (desde 15/11/2026):** depois de publicar e auditar, gerar o PDF (A4) **em tema escuro**
  (desde 17/11/2026: fundo #191919, texto #efefef, como o Claude em modo escuro): exportar o documento pelo
  Claude Docs em **HTML** (`export`, format html; vem em `data.bytes_b64`), decodificar e rodar
  `python scripts/dark_pdf.py <export.html> <saida.pdf> "<título>"` (Playwright/Chromium; não usar o export pdf
  do Docs, que sai claro). Conferir 1–2 páginas renderizadas. Gravar o PDF na pasta scratchpad da
  sessão e enviar pelo conector Gmail (`send_message`) para rjg.guimaraes@gmail.com, com assunto igual ao título
  (`Daily Brief — DD/MM/AAAA` ou `Weekly Brief — DD/MM/AAAA`), o PDF anexado por referência
  (`sha256:<hash>:<caminho absoluto>`; caminho fora do scratchpad/diretório de trabalho é recusado), o link do
  documento no corpo e uma linha sobre o que faltou. Se o envio falhar, avisar na notificação final e seguir.
- Modelo de referência (estrutura, tom, nível de verificação): a edição de teste de 10/10/2026,
  link em `editions/index.jsonl`.

## Reciclagem de conteúdo não lido (desde 15/12/2026, pedido do leitor em 14/12)
O leitor não leu os Aprendas, as Ideias de Negócio, o Español e as Ideias & Perspectivas desde 26/11. Enquanto houver
item pendente em `memory/reciclagem.json`, essas seções **não geram conteúdo novo**: reapresentam o que já saiu, em ordem
cronológica, um item por edição em cada fila (textos: 2 por dia, 5 na segunda). Conhecimento Rápido, Radar e o resto
seguem normais.
- **Como:** pegar o primeiro item da fila com `usado_em` nulo, copiar a seção de `editions/<origem>.md` (do cabeçalho
  `##` até o próximo `##`; nos textos, o bloco `###` do artigo) e abrir com a linha em itálico
  "*Reciclado da edição de DD/MM, que ficou sem leitura.*". Sem reescrever: só ajuste mínimo para as regras atuais
  (tirar "repetição de…", datas relativas como "hoje"/"amanhã" que ficaram falsas, qualquer menção a locação de touros;
  em Aprendas anteriores a 06/12, exemplos de fazenda no corpo vão para "Paralelo com a fazenda"; no Español, palavra
  de agro troca por uma geral nova, registrada em `espanhol.jsonl`).
- **Español:** recicla Consejo, Tres palabras nuevas, Miniejercicio e Respuestas; a **Noticia de Paraguay continua nova
  todo dia** (é notícia, perde valor reciclada). O repaso pode citar palavras da fila reciclada.
- **I&P:** a frase de abertura que liga os textos é nova, escrita para a dupla (ou os 5) do dia.
- Marcar `usado_em` com a data da edição em `memory/reciclagem.json` e não registrar o item reciclado como novo nos
  `*.jsonl` (no `editions/index.jsonl`, citar "reciclados: …"). Status da edição diz o que foi reciclado e quantos faltam.
- Fila acabou numa seção → ela volta a gerar conteúdo novo pelas regras normais. Estoicismo (29/11) ficou fora: foi
  lido e comentado em 06/12.

## Recuperação de 15–16/12 (pedido do leitor em 16/12/2026)
O leitor não conseguiu ler as edições de 15 e 16/12: "repetir os temas, para as notícias só as mais importantes".
- **Temas:** os itens reciclados em 15 e 16/12 voltaram para a fila de `memory/reciclagem.json` (`usado_em` nulo). Então 17/12
  reapresenta Aprenda, Ideia, Español e os 2 textos de 26/11, e 18/12 os de 27/11; depois a fila segue normalmente. A linha em
  itálico continua "*Reciclado da edição de DD/MM, que ficou sem leitura.*" (DD/MM = a edição de origem, 26/11 ou 27/11).
- **Conhecimento Rápido:** fila própria `conhecimento_rapido` em `reciclagem.json`: 17/12 repete o de 15/12 (acurácia da DEP) e
  18/12 o de 16/12 (Skills, trilha módulo 12), copiados de `editions/2026-12-15.md` e `editions/2026-12-16.md` com a mesma linha
  em itálico. Esses dias não contam no rodízio IA/não-IA; a trilha volta no módulo 13 no primeiro dia de IA depois da fila
  (alternância retomada a partir da última edição nova, a de 16/12, que foi de IA: o primeiro CR novo depois da fila é não-IA).
  Fila vazia → CR volta às regras normais.
- **Notícias de 15–16/12:** só a edição de 17/12 abre o Radar com o bloco "## O que você perdeu em 15 e 16/12" (logo depois da
  Abertura, sem número): **no máximo 5 notícias, só as mais importantes** daqueles dois dias (critério: grandes fatos das capas
  e o que muda decisão para a fazenda, os investimentos ou o projeto Paraguai), 1–2 frases cada, com o link já citado na edição
  de origem e, se houver, o desdobramento até hoje numa frase. Tirar de `memory/radar.jsonl` e das edições; não repetir o
  resto. Candidatas de referência: 5x2 em vigor e o custo no agro; STF valida a Lei da Dosimetria; G20 termina com a
  Declaração de Doral sem o Brasil e jantar Trump–Xi sem trégua escrita (vence 10/01); Wall Street/PPI e o Fed falando em alta;
  janela de carne dos EUA para Brasil e Paraguai usou só 37%. Notícia que tiver fato novo em 17/12 vai para o Radar do dia,
  não para o bloco.
- Registrar no status da edição e no `editions/index.jsonl` o que foi repetido.

## Ordem de trabalho
1. `git pull`. Ler: `memory/perfil.md`, `memory/criterios_conteudo.md`, os `memory/*.jsonl`
   (últimos 30 dias), `config/indicators.yaml`.
2. **Painel primeiro.** (Desde 18/11/2026, os preços do agro — CEPEA, Scot, Datagro — chegam pelo notebook do leitor: o Notícias Agrícolas bloqueia o Actions com 403. Ver `scripts/windows/LEIA-ME.md`. No Brief, esses indicadores trazem a data da última coleta do notebook; não é falha a reportar como nova, só dizer a data. **Brent (25/11/2026):** o spot da EIA sai uma vez por semana (chega com 7–12 dias de atraso); o painel ganhou a linha "Brent futuro (1º vencimento)", também baixada pelo notebook (Yahoo, BZ=F), com o fechamento da véspera. No texto do Brief, usar o futuro como preço do Brent e citar o spot só como referência semanal.)
   Ler `output/panel.json`, `output/quality.json`, `output/weather.json`.
   - **Terça a sábado:** se `quality.json` não for de hoje, disparar o workflow `panel.yml`
     (`gh api .../dispatches`), esperar terminar e dar `git pull`.
   - **Domingo e segunda:** mercados fechados desde sexta; não gastar esforço atualizando o painel.
     Só atualizar o Bitcoin: disparar `panel.yml` com o input `only=btc` (ou rodar
     `python scripts/run_panel.py --only btc`), dar `git pull` e usar o painel resultante. Os demais
     indicadores aparecem com o fechamento de sexta, com a data visível. Leitura curta, sem análise
     indicador por indicador. Nunca digitar, estimar ou completar número do painel: copiar
   do JSON. Célula ausente = "—" com o motivo do JSON. Escrever só a coluna Leitura.
3. Clima: a partir de `output/weather.json`. Rotular sempre: recente = estimativa de modelo;
   normal = ERA5 1995–2024; previsão = modelo. Apresentar só os números (histórico e projeção),
   sem análise ou implicação operacional (ajuste de 07/11/2026).
4. **Varredura das manchetes do dia (obrigatória, ANTES de qualquer seção do Radar; desde 24/11/2026).** Em 24/11
   a principal manchete global (Jensen Huang reconduzido à Nvidia por pressão de Trump) ficou fora da edição: o agente
   não conseguiu abrir Reuters/AP/BBC, apoiou-se em resumos secundários e aplicou o teste de relevância a ela.
   Regras:
   - Fazer a varredura como uma etapa separada (um subagente só para isso, antes dos de Radar), cujo produto é a
     **lista das 10 maiores notícias do dia**, em ordem, com veículo e link. Os agentes de Radar recebem essa lista.
   - Fontes: as capas de pelo menos 6 veículos globais e 3 brasileiros. Muitos sites bloqueiam leitura automatizada
     (CNN, NBC, Reuters, NYT): por isso, além de tentar abrir as capas (AP News, BBC, Guardian, Al Jazeera, PBS
     NewsHour, Washington Post, Bloomberg, FT, G1, Folha, Estadão), rodar WebSearch em modo extended com consultas
     do tipo "top news today <data>", "biggest stories <data>", "breaking news <data>", "principais notícias <data>",
     "markets today <data>" (o que moveu as bolsas é quase sempre manchete) e em espanhol. Um link que não abre não
     desqualifica a notícia: procurar a mesma história em outro veículo que abra (ex.: AP republicada pela PBS).
   - **Regra das capas:** notícia que aparece como manchete ou destaque em 2+ desses veículos é "grande fato do dia"
     e **entra obrigatoriamente** (Mundo, Brasil ou Política). O teste de relevância de 23/11 NÃO se aplica a ela: ele
     vale para notícias "diferentes"/curiosidades, não para o fato mais importante do dia. Ela só fica de fora se já
     saiu no Brief sem fato novo, e então o status diz isso.
   - **Nota "Também nas capas" (26/11/2026, o leitor gostou):** ao fim do Radar Mundo (ou da seção que couber), em itálico,
     "*Também nas capas, fora do Radar por falta de espaço (máximo de 3 por seção):*" e 1 bullet curto por grande manchete
     que não coube (o fato em 1–2 frases, com link ou "não aberto; via ..."). **Tragédia sem efeito para o leitor
     (acidente, incêndio, desastre local, crime) não entra nem na nota nem no Radar**: só entra se mudar algo para ele
     (preço, logística, segurança, mercado, política). Ela pode ser citada no status como "fora por não ter efeito".
   - No status da edição, listar as capas efetivamente checadas e as 3 maiores manchetes do dia, dizendo onde cada
     uma entrou. Nunca escrever "nenhum outro fato passou no teste" sem essa lista.
5. Radar: pesquisar notícias das últimas 24–48 h (WebSearch). Até 3 por categoria (Mundo, Brasil,
   Política, Agro, Pecuária); uma excelente vale mais que três medianas — dizer quando uma categoria
   tiver menos. Não repetir evento central de `memory/radar.jsonl` sem fato novo. O Radar não é
   extensão do painel. Nenhum veículo com mais de 1/3 das notícias.
   **Relevância (23/11/2026, ver "Ajuste de 23/11/2026" em `criterios_conteudo.md`):** notícia diferente, curiosidade ou
   inovação só entra se passar no teste de relevância (muda regra/preço/risco para ele, tem grande escala ou é tecnologia
   que ele usa ou que muda o setor dele); diferente não basta. Vale sobretudo para Radar Brasil e para as cotas.
   **Diversidade (15/11/2026, ver "Ajuste de 15/11/2026" em `criterios_conteudo.md`):** começar pela varredura
   das manchetes gerais do dia (não perder evento grande fora da agenda); famílias de tema repetidas na semana
   (petróleo/Hormuz, juros EUA, 6x1, fiscal, dívida rural, safra) só com virada de fato e no máximo 1 por
   família; cotas mínimas por edição: 1 tecnologia/ciência, 1 caso de sucesso com lição transferível, 1 agro ou
   pecuária internacional ("pode acontecer no Brasil?"); Brasil + Política com no máximo metade de economia.
6. Descoberta: Aprenda, Conhecimento Rápido, Espanhol, Ideia de Negócio, 2 artigos — seguindo
   `memory/criterios_conteudo.md` (padrão ousado e prático) e sem repetir os últimos 30 dias.
   Diversidade (21/10/2026): rodízio de áreas do perfil; M&A/avaliação no máximo 1 vez a cada 14 dias
   (o leitor não trabalha com M&A); ver "Ajuste de 21/10/2026" em `criterios_conteudo.md`.
7. Escrever o documento: criar o esqueleto (título, byline, um bloco pendente por seção) e preencher
   uma seção por chamada.
8. Auditoria (checklist abaixo). Corrigir antes de publicar.
9. Persistir: acrescentar registros do dia em cada `memory/*.jsonl` e uma linha em
   `editions/index.jsonl` (data, URL do documento, data de referência do painel, qualidade);
   exportar o documento em Markdown para `editions/AAAA-MM-DD.md`; commit e push.
10. Enviar o PDF por e-mail (ver "E-mail com PDF" em Entrega) e registrar o envio em `editions/index.jsonl`
   (campo `email`).

## Formato de cada bloco (como na edição de 10/10)
São 14 blocos desde 12/11/2026 (entrou o Espanhol, antes da Ideia de Negócio). Se o prompt da tarefa
falar em 13 blocos, vale este arquivo.
1. **Abertura** — 2 parágrafos: a leitura central do dia, ligando os fatos.
2. **Painel** — tabela: Indicador | Atual (data) | vs. dia anterior | vs. ~1 mês | YTD | vs. ~1 ano | Leitura.
   Séries mensais (IPCA, fertilizantes do Banco Mundial) mostram o mês de referência; nelas "vs. dia
   anterior" é vs. mês anterior. Fertilizantes: o índice é preço internacional em dólar; na Leitura, dar o
   contexto Brasil (ureia/KCl/MAP CFR e formulados, quando houver notícia datada). Bezerro TO (Datagro) e
   ágio TO entraram em 12/11/2026; o bezerro MS e a relação CEPEA ficam até o leitor decidir retirá-los.
3. **Fazenda — clima** — tabela por propriedade: recente | próximos 7 dias | distribuição, com a nota
   de rótulos (estimativa de modelo / ERA5 / previsão). **Só os dados, sem análise nem implicação
   operacional** (07/11/2026: os dados são de grade de modelo próxima às fazendas, não medição na
   propriedade, então interpretá-los não agrega valor). Na Weekly, idem: evolução semanal em números,
   sem leitura.
4–8. **Radar** — por notícia: manchete em negrito; O que aconteceu; Por que importa (marcar
   "leitura minha" quando for interpretação); Fonte com link direto da matéria.
9. **Hoje em 3 pontos** — Fazenda Laçada, Investimentos, Tema a monitorar. Interpretação, não manchete.
10. **Aprenda** (formato revisto em 24/11/2026: mais curto e direto; substitui o de 10/11). Título "## 10. Aprenda — <tema>".
    **Temas preferidos (28/11/2026):** cerca de 3 Aprendas por semana (de preferência incluindo o sábado e o domingo) saem da
    lista de temas do leitor em "Ajuste de 28/11/2026 — Temas do Aprenda" em `criterios_conteudo.md` (psicologia e estados
    de consciência, filosofia sem cara de escola, espiritualidade e religiões do mundo, como o mundo chegou até aqui).
    **Tamanho: 450 a 650 palavras** (leitura de 3–4 min). Referência do que ficou grande demais: a seção de 24/11
    (~1.550 palavras, 3 estudos detalhados mais 3 citados). Estrutura, nesta ordem, com estes subtítulos em negrito:
    - **O que é:** a ideia em 2–3 frases simples, com um exemplo concreto do dia a dia.
    - **Como funciona:** o mecanismo em 3 a 5 passos curtos, com uma analogia. Termo técnico sempre traduzido.
    - **Quando acontece:** em que situações o efeito aparece (e com que força), em 2–3 frases.
    - **Principais aplicações:** 2 a 3 bullets práticos (fazenda, gestão, investimentos, saúde, família, decisões),
      cada um em 1–2 frases. Sem exemplo trabalhado longo.
    - **Exceções:** quando não vale, onde a ideia é exagerada ou ainda discutida, em 2–3 bullets.
    - **Paralelo com a fazenda** (desde 06/12/2026): 1–2 frases ligando o tema à fazenda ou ao trabalho; omitir se forçado.
    - **Para ir além:** 1 a 3 temas derivados que seria legal aprender a partir deste, cada um com uma linha dizendo
      por que é interessante. Só para curiosidade: **não** viram o Aprenda do dia seguinte.
    - *Fontes:* numa linha só, no fim (1 a 3 fontes boas e abertas).
    Evidência: no máximo 1 estudo ou número central, citado em uma frase com a leitura em linguagem comum; nada de
    catálogo de estudos, amostras, p-valores ou "o que a evidência mostra" em bloco próprio. A comprovação existe para
    dar confiança, não para ser o conteúdo. Ver "Ajuste de 24/11/2026 — Aprenda mais curto" em `criterios_conteudo.md`.
    **Fazenda só no fim (06/12/2026, ver "Ajuste de 06/12/2026" em `criterios_conteudo.md`):** o corpo do Aprenda explica o
    tema como ele é, com exemplos gerais e da vida pessoal, sem exemplos de fazenda, leilão, boi ou touro. Nos temas das quatro
    famílias de 28/11 (psicologia, filosofia, espiritualidade e religiões, história), **O que é** dá contexto: origem, quem
    pensou, época e o problema que o tema queria resolver; **Principais aplicações** priorizam a vida pessoal (emoções,
    relações, família, saúde, sentido), com no máximo 1 bullet profissional. A ligação com a fazenda vai num subtítulo
    próprio, **Paralelo com a fazenda**, depois de Exceções: 1 a 2 frases. Se não houver paralelo natural, omitir.
    Tamanho: 450 a 700 palavras.
11. **Conhecimento Rápido** — O QUE É | COMO USAR/FAZER (exemplo executável com números) | QUANDO É ÚTIL.
    **Desde 17/11/2026, dias alternados são de IA** (metade das edições; ver `memory/conhecimento_rapido.jsonl`,
    campo `categoria`: se a edição anterior não foi de IA, hoje é). Objetivo do leitor: aprofundar o conhecimento e
    tirar mais proveito da IA no dia a dia. Temas em rodízio: técnicas de prompt e de trabalho com IA (dar contexto,
    exemplos, papéis, revisão adversarial, dividir tarefas); funcionalidades do Claude que ele talvez nunca usou
    (Projetos, memória, skills, tarefas agendadas, docs/artifacts, pesquisa, modo Cowork, Claude in Chrome, Excel,
    Claude Code); conectores, integrações e plugins (Gmail, Drive, Calendar, GitHub, MCP, planilhas, WhatsApp/automação);
    usos na realidade dele (fazenda: controle de rebanho, planilhas de custo, laudos e contratos, leilões, CPR;
    estudo do projeto Paraguai; investimentos; e-mail e agenda; espanhol); rotinas para otimizar o dia; limites e
    riscos (alucinação, privacidade, conferir números). O COMO USAR vira um **passo a passo executável**: um prompt
    pronto para copiar, ou o caminho exato de cliques/configuração, com um exemplo do mundo dele e o resultado
    esperado. Funcionalidades e preços mudam: conferir na documentação oficial (docs.claude.com,
    support.claude.com ou a do fornecedor) e citar o link; não prometer recurso que não foi verificado. Pode
    comparar com outras ferramentas quando útil, sem virar propaganda. Registrar `categoria` "IA" e `subtema`.
    **Trilha de IA (desde 23/11/2026):** nos dias de IA, seguir `memory/trilha_ia.md` — diagnóstico do nível do leitor
    e 17 módulos em 5 níveis (mapa do possível → entender a máquina → técnicas → conectar → construir), formato misto
    (conceito + prática de 10–20 min), um módulo por dia de IA, em ordem; registrar `trilha_modulo` (número) em
    `memory/conhecimento_rapido.jsonl`. A trilha prevalece sobre o rodízio livre de temas de IA descrito acima.
12. **Espanhol** (desde 12/11/2026; nível do leitor: iniciante/intermediário, gosta de desafio; título da seção
    "## 12. Español"). **Desde 17/11/2026, imersão gradual:** subtítulos em espanhol e, quando possível, as
    explicações também, em espanhol simples (B1). Português só onde a explicação ficaria confusa, para a
    tradução das frases-exemplo e para apontar o contraste com o português. Aumentar a proporção de espanhol
    aos poucos. **Tamanho (18/11/2026): a seção inteira se lê e se anota em 5 a 10 minutos** — cerca de
    500 a 650 palavras no total, das quais a Noticia de Paraguay fica como está (o tamanho dela agradou).
    Consejo + palavras + respostas: até ~350 palavras. Fontes de conferência numa linha curta no fim, não
    em parágrafo. Três partes, nesta ordem:
    - **Consejo del día** (até ~150 palavras): uma regra só, explicada em 2 a 3 frases, 3 exemplos curtos
      com tradução, no máximo 1 armadilha de brasileiro. Uma regra gramatical ou outro ponto importante (pronúncia, falso cognato, expressão,
      diferença Espanha × América Latina — com atenção ao espanhol do Paraguai/Rio da Prata —, armadilha comum de
      brasileiro), curta, com 3 a 4 exemplos em espanhol e tradução; quando for regra, **Miniejercicio** de 2
      frases com **Respuestas** no fim da seção. **Desde 18/11/2026, mais 2 frases de repaso**: exercícios
      curtos (completar a lacuna ou traduzir) que fazem lembrar palavras já ensinadas, tiradas do campo `palavras`
      de `memory/espanhol.jsonl`, de preferência de 3, 7 e 14+ dias atrás (repetição espaçada), sem repetir a
      mesma palavra de revisão em 7 dias. Total: 4 frases (2 da regra + 2 de repaso), todas com resposta.
    - **Tres palabras nuevas** (até ~50 palavras cada, 3 a 4 linhas). **Vocabulário geral primeiro (06/12/2026, substitui a mistura
      de 18/11):** as 3 palavras são vocabulário geral e frequente do dia a dia (casa, família, comida, viagem, emoções,
      conversas, cidade, trabalho em geral, saúde, tempo, verbos e expressões comuns). **Nenhuma palavra de agro, pecuária
      ou fazenda** até o leitor pedir de volta; as frases-exemplo também em situações do cotidiano, não de campo. Palavra (classe, gênero), pronúncia aproximada quando diferir do português,
      significado (em espanhol simples + tradução), uma frase-exemplo útil do cotidiano e,
      se houver, o falso amigo em português. Subir a dificuldade aos poucos (padrão: B1, uma palavra B2/C1 como
      desafio). Não repetir dica nem palavra de `memory/espanhol.jsonl`; seguir uma progressão
      (ex.: ser/estar → pretéritos → subjuntivo → pronomes oblíquos → por/para → conectores → imperfeito do
      subjuntivo → voseo). Conferir regra e exemplos com fonte confiável (RAE/DLE, Instituto Cervantes); citar
      o link do DLE das 3 palavras.
    - **Noticia de Paraguay** (desde 17/11/2026): todos os dias, uma notícia paraguaia das últimas 24–72 h com
      relação direta ou indireta com o projeto da família de comprar terra no Paraguai (ver `memory/perfil.md`,
      "Projeto Paraguai"): preço e mercado de terras, pecuária e exportação de carne (Senacsa, ARP, frigoríficos,
      mercados abertos), Chaco e Corredor Bioceánico, leis de terra e de estrangeiros (franja de seguridad
      fronteriza, Indert, títulos, invasões/"carperos"), impostos e regime de investimento (IRAGRO, Ley 60/90),
      licenciamento ambiental (MADES, desmatamento no Chaco), clima e água, câmbio, segurança jurídica e
      política econômica. Formato: **manchete original em espanhol** (negrito), **Resumen** em espanhol simples
      (3–4 frases, com números e datas), **Para el proyecto** (1–2 frases, marcar "lectura mía" quando for
      interpretação) e *Fuente* com link direto da matéria aberta (preferir ABC Color, La Nación, Última Hora,
      5días, MarketData, Valor Agro, Agencia IP; fontes oficiais quando houver). Palavras difíceis da notícia
      podem ganhar tradução entre parênteses. Não repetir o evento central dos registros anteriores sem fato
      novo; registrar em `memory/espanhol.jsonl` (campo `paraguay`: manchete, tema, url). Sem notícia boa nas
      72 h (ajuste de 17/11/2026): trocar por **Dato curioso / Aprendizaje sobre Paraguay**: uma curiosidade ou
      aprendizado prático sobre investir em terra ou trabalhar com fazenda no Paraguai (ex.: como funciona a
      escritura e o registro de imóveis, o que é a franja de seguridad fronteriza, IRAGRO na prática, custo de
      abrir área no Chaco, raças e sistemas usados lá, sazonalidade do gado, mão de obra e legislação trabalhista,
      contratos de arrendamento/aparcería, logística até frigoríficos e portos). Mesmo formato: título em espanhol,
      explicação em espanhol simples com um número ou caso concreto, **Para el proyecto** e *Fuente* aberta
      (lei, órgão oficial, estudo ou matéria). Não repetir tema de `memory/espanhol.jsonl` (campo `paraguay`,
      com `tipo`: "noticia" ou "aprendizaje").
    **Tempos verbais e conjugação no Consejo (06/12/2026, pedido do leitor, que gosta do Consejo como está):** cerca de 1 a 2
    vezes por semana, o Consejo explica um tempo verbal ou um modelo de conjugação: para que serve, como se forma (tabela
    curta das 6 pessoas, com *vos* quando houver), 2 a 3 irregulares importantes e o contraste com o português. Ordem
    sugerida: presente (regulares e irregulares de mudança de vogal) → pretérito indefinido → pretérito imperfecto →
    indefinido × imperfecto → pretérito perfecto compuesto (e por que a América usa menos) → futuro simple → condicional →
    presente de subjuntivo → imperativo (tú/vos/usted) → imperfecto de subjuntivo. Registrar `tipo`
    "gramática (tempos verbais)" em `memory/espanhol.jsonl`. Nos outros dias, a progressão abaixo.
    **Progressão (atualizada em 06/12/2026, fim das repetições a pedido):** perífrasis verbais em curso; 06/12 foi ir a +
    infinitivo; próximo: acabar por / terminar de + infinitivo, depois pronomes oblíquos e por/para.
13. **Ideia de Negócio** — antes de escolher, ler `memory/ideias_feedback.jsonl` e o "Ajuste de 17/11/2026 — Revisão das
    45 ideias" e o "Ajuste de 18/11/2026 — Ideia em formato pitch" em `criterios_conteudo.md` (risco Brasil, o que
    agradou/não agradou). **Desde 18/11/2026, só um pitch de no máximo 1,5 página (≈450–550 palavras)**; a versão
    completa (economia detalhada, rampa de 3 anos, tamanho com cálculo, desafios, MVP dia a dia) só quando o leitor
    pedir para aprofundar. Estrutura do pitch, nesta ordem:
    - **Em uma frase:** quem paga, por quê e quanto (arquétipo entre parênteses).
    - **Por que agora:** 2 bullets, cada um com fonte aberta.
    - **Os números:** 4 a 5 linhas (ticket, margem, capital inicial, prazo de retorno, ordem de grandeza do mercado),
      cada número marcado "fonte" ou "hipótese"; contas conferidas em código.
    - **Por que nós:** 2 a 3 frases, incluindo como se protege do risco Brasil (ou admitir que não se protege).
    - **O que mata a ideia:** 1 frase. **Primeiro passo (7 dias, custo baixo):** 1 a 2 frases.
    - **Nota 1–5:** 1 frase de justificativa.
14. **Ideias & Perspectivas** (formato revisto em 15/10/2026) — por artigo, em prosa, não em ficha técnica:
    título exato com link direto, autor, veículo, data, tempo de leitura (estimativa);
    **A pergunta por trás do texto** (uma frase); 2 parágrafos curtos contando o argumento como história,
    com o caso ou número mais marcante; **Onde o texto incomoda** (a ideia que desafia o leitor);
    **Onde eu discordo** (curto, separado do autor); **Por que ler** (e o que procurar na leitura).
    Uma frase de abertura ligando os dois textos. Veículos diferentes. Só indicar artigo cujo texto foi
    aberto e lido. Sem listas de argumentos nem jargão técnico sem explicação.

### Weekly: Relatórios do agro (desde 16/11/2026)
Seção só da segunda-feira, depois da "Síntese da semana para a Fazenda". Pedido do leitor: monitorar relatórios
setoriais relevantes, sobretudo do Brasil, para saber se vale aprofundar a leitura (gatilho: o Global Beef
Quarterly do Rabobank citado na edição de 16/11).
- **Janela:** relatórios publicados nos últimos 7 dias (segunda a domingo anteriores). Fontes e periodicidade
  em `config/relatorios_agro.yaml`; varrer as prioritárias toda semana e as demais quando houver notícia.
- **Seleção:** de 2 a 5 relatórios, priorizando pecuária de corte, genética/reprodução, mercado de bezerro e
  reposição, crédito e insumos do Centro-Oeste/Tocantins. Brasil primeiro; internacional só se mexer com preço,
  demanda ou tecnologia que chega aqui. Semana sem relatório bom: dizer, não preencher.
- **Por relatório (triagem + veredito):** título exato com link direto (PDF ou página), instituição, data,
  número de páginas quando houver; **Tese central** (1 frase); **2–3 números** que sustentam a tese (com a
  página ou seção); **O que muda para a Laçada** (marcar "leitura minha"); **Relevância 1–5**; **Veredito**:
  *ler inteiro*, *ler só a seção/página X* ou *pular*, com o motivo em uma frase.
- **Regras:** abrir o relatório ou a página oficial; se só houver cobertura de imprensa (relatório fechado ou PDF
  que não abriu), dizer "via imprensa" e limitar a nota a 3. Não repetir relatório de `memory/relatorios.jsonl`
  sem edição nova. Registrar cada um em `memory/relatorios.jsonl` (data, título, instituição, url, relevância,
  veredito). O leitor pode responder com o que leu; usar isso para calibrar as notas.

## Fórmulas
- Nunca usar bloco ```latex nem notação TeX: na exportação para PDF aparece o código cru.
  Escrever fórmulas em texto simples (ex.: "NNT = 1 ÷ redução absoluta de risco"), com × e ÷,
  ou como um passo a passo numerado com números.

## Regras inegociáveis
- Nunca inventar dado, link, título, autor, data ou citação. Abrir toda página citada.
- Distinguir fato, declaração, previsão e interpretação.
- Não recomendar compra ou venda de ativos.
- Contexto patrimonial (carteira, seção 1.2 da especificação) só para explicar implicações.
- Se algo falhar (fonte, painel, conector), publicar mesmo assim com o que houver e dizer no topo
  o que faltou e por quê.

## Checklist antes de publicar
- Painel: números idênticos ao `panel.json`; datas visíveis; taxas em pb; ausências com motivo.
- Clima: locais corretos; histórico, normal e previsão separados e rotulados; nenhuma análise.
- Radar: links abertos; nada repetido sem novidade; diversidade de temas e veículos.
- Manchetes do dia: as 3 maiores notícias da varredura (capas de 2+ veículos) estão no Brief ou têm justificativa no status;
  status lista as capas checadas.
- Aprenda/Conhecimento/Ideia: fontes conferidas; contas refeitas em código; hipóteses marcadas.
- Artigos: título, autor, data e link conferidos na página; contrapontos próprios separados.
- Espanhol: subtítulos em espanhol; regra e exemplos conferidos; 3 palavras novas, sem repetir `memory/espanhol.jsonl`;
  Noticia de Paraguay com link aberto e relação com o projeto explicada.
- Os 14 blocos presentes (Weekly: também Relatórios do agro).
