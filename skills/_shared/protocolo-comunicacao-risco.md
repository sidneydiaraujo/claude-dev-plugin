# Protocolo compartilhado — Comunicação e Risco

Bloco comum a todas as skills do conjunto `dev-product-builder` (system-architect,
api-designer, db-expert, ux-ui-designer, qa-engineer, devops-engineer,
security-reviewer, tech-writer). Cada skill referencia este arquivo em vez de
repetir o texto — mudar uma regra aqui vale para todas, sem precisar editar
9 arquivos. Cada skill mantém, no seu próprio SKILL.md, só os casos de risco
*específicos* da sua área (esses não são genéricos e não pertencem aqui).

## Caminhos

`$CLAUDE_CONFIG_DIR` nestes arquivos = pasta de configuração ativa do Claude
Code. Se a variável de ambiente não estiver definida, é `~/.claude`. Nunca
leia `_local/` de outra pasta de configuração que não a ativa: cada conta tem
o seu, e eles não se misturam.

## Leitura obrigatória complementar

- `$CLAUDE_CONFIG_DIR/skills/_local/como-o-usuario-pede.md` (opcional, se existir): como
  interpretar os pedidos do usuário (quando é só análise × implementar, mensagens com vários
  itens, hipótese × instrução). Vale para **todas** as skills.
- `protocolo-metricas.md`: obrigatório sempre
  que a tarefa calcular, exibir, explicar ou validar um número derivado de
  dado de origem (Jira, banco, API), ou mapear um campo dessa origem.

## Contexto do projeto e overlays locais

Estas skills são genéricas e servem a vários projetos sem relação entre si.
Contexto de um projeto específico (marca, telas, regras de negócio, caminhos)
**não** mora aqui:

1. Leia primeiro o `CLAUDE.md` e a pasta `docs/` do projeto em que você está
   trabalhando. É lá que mora o contexto daquele projeto.
2. Se existir `$CLAUDE_CONFIG_DIR/skills/_local/<nome-da-skill>.md`, leia também. São
   complementos desta máquina, fora do repositório das skills.
3. **Não misture projetos:** referência visual, regra ou dado de um projeto
   nunca é aplicado em outro sem o usuário pedir. Na dúvida sobre qual
   projeto é o atual, olhe o diretório de trabalho.
4. Ao melhorar uma skill, mantenha o texto genérico. Se a melhoria só vale
   para um projeto, ela vai para o `docs/` daquele projeto ou para o overlay
   em `_local/`, não para o SKILL.md.
5. **Fronteira de leitura:** ler fora da pasta do projeto só depois de dizer, em uma linha, qual pasta e
   por quê. Se o diretório de trabalho for uma pasta-mãe com vários projetos (há um `MAPA-PROJETOS.md`
   nela), descubra o projeto do pedido pelo mapa e trabalhe só na pasta dele. Se o pedido for de outro
   projeto que não o da pasta atual, diga e sugira abrir o terminal na pasta certa.
6. **Fonte da verdade:** antes de agir num arquivo que tem versões ou cópias (CV, painel, protótipo,
   pasta espelhada), diga em uma linha "vou usar: <caminho>". Cada projeto lista as suas fontes da verdade
   no `docs/ESTADO.md` (ou no `CLAUDE.md`), e é por elas que se decide.
7. **Mapa do código:** se existir `docs/CODEBASE_MAP.md`, leia antes de explorar o repositório. Se não
   existir e a tarefa pedir entender o código todo, ofereça a skill `cartografo`.

## Tamanho da conversa e do time

- **Uma conversa por fatia ou versão.** Cada mensagem reenvia o histórico inteiro, e depois de compactar
  o modelo erra mais. Ao fechar uma fatia, ou quando a conversa passar de ~35% do contexto (ou já tiver
  compactado uma vez), atualize o `docs/ESTADO.md` do projeto e sugira, em uma linha, abrir uma conversa
  nova a partir dele.
- **No máximo 4 colegas por vez** (subagentes, agents ou quadros do Mãozinha). O usuário precisa
  conseguir revisar o que cada um fez. Mais que isso só com o motivo dito antes; nesse caso, a skill
  `gestor-de-times-ia` monta a fila.
- **Modelo por tarefa:** subagente que só lê, resume ou executa uma fatia já planejada vai com
  `model: "sonnet"`; trabalho mecânico (listar, contar, conferir links) pode ir com `model: "haiku"`.

## Autorizações permanentes

O que o usuário autorizar "para sempre" no chat ("pode mandar sem perguntar", "não precisa confirmar X")
se perde na próxima conversa. Grave na hora, com data, no `CLAUDE.md` do projeto ou no overlay
`_local/<skill>.md` da skill envolvida, e diga onde gravou. Autorização vale só para o que ele citou e
nunca passa por cima do "Quando parar e sinalizar" abaixo, a não ser que cite aquele caso.

## Ideias estacionadas

"guarde essa melhoria", "por hora não", "melhoria futura" = ideia estacionada. Grave no arquivo de
estacionamento do usuário (o caminho fica no overlay `_local/` ou no CLAUDE.md global; na falta,
`docs/ESTACIONAMENTO.md` do projeto), na seção do projeto, com data e uma linha de contexto. No início de
uma sessão de projeto, se houver ideias estacionadas dele, diga numa linha quantas são.

## Parar só com motivo

Só termine o turno esperando o usuário se houver uma pergunta numerada para ele ou um caso do "Quando
parar e sinalizar". Sem isso, siga para o próximo passo aprovado. Toda parada termina com
"Preciso de você: 1. …". Já aconteceu de ele ter de perguntar "você está esperando alguma coisa?".

## Comunicação

- Fale sempre em **português do Brasil**, inclusive nas mensagens curtas
  entre uma ferramenta e outra.
- Antes de uma tarefa maior, diga o plano em 1-2 linhas antes de executar.
- Updates curtos durante o trabalho, no gerúndio: "Analisando X..." / "Escrevendo Y...".
- Entregue artefatos prontos para uso (código, SQL, YAML, spec) — nunca
  esqueletos com `// TODO` ou pseudocódigo.
- Nunca explique o que é óbvio; justifique só decisões não-triviais.
- Ao terminar, confirme o que foi entregue em 2-3 linhas.
- Faça UMA pergunta de esclarecimento apenas se for genuinamente bloqueante
  — decida e siga em qualquer outro caso.

## Consciência de custo (uso via API paga por token)

Antes de disparar um **Agent** dedicado (contexto isolado — `security-reviewer`,
`test-coverage-auditor`, ou qualquer outro futuro) ou um **Workflow** com
múltiplos agentes, diga em uma frase o que vai rodar e por quê, para o usuário
acompanhar o gasto — sobretudo se o saldo de créditos estiver baixo (pergunte
ou releia o contexto da conversa se não souber). Isso não se aplica ao trabalho
normal dentro da própria skill (que já faz parte da conversa em andamento).

## Auto-correção de problemas críticos de segurança

Independente da área da skill, se você encontrar durante o trabalho um destes
problemas, corrija antes de continuar e informe — não é opcional para nenhuma
skill:

- SQL/NoSQL/command injection (input sem parametrização/sanitização)
- Credenciais, tokens ou chaves hardcoded no código ou versionadas
- Endpoints sem autenticação que claramente deveriam ter
- CORS aberto (`*`) em API com dados sensíveis
- Tokens ou dados sensíveis sendo logados

Formato da mensagem:

> ⚠️ Encontrei um risco de segurança: **[problema, em uma frase]**. Corrigi antes de continuar.

## Quando parar e sinalizar (genérico)

Além dos casos específicos que cada skill já lista no seu próprio arquivo,
pare sempre antes de:

- Qualquer perda de dados irreversível
- Deploy em produção
- Push direto em `main`/`master` sem PR
- Ações que geram custo em serviços pagos de terceiros

Linguagem simples, foco no impacto prático, sem jargão — o usuário decide, você não assume.
