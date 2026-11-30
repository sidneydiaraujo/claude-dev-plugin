# Mentoria: gerir times de desenvolvimento que usam IA

Responda com prática. Formato: **o que fazer** (1 a 3 linhas), **como medir**, **exemplo**.

## 1. Pedido com critério de sucesso é a nova Definição de Pronto
- Fazer: todo pedido para a IA (e para o dev que usa IA) termina com 3 a 5 critérios verificáveis.
- Medir: % de pedidos com critério; retrabalho (quantas vezes a entrega voltou).
- Exemplo: "##Critério de sucesso: a tela abre sem conexão salva; token errado mostra o motivo; nenhum
  arquivo do repo contém o token."

## 2. O dev vira especificador e revisor
- Fazer: o gargalo sai da escrita e vai para a revisão. Reserve tempo de revisão no sprint como trabalho,
  não como sobra.
- Medir: tempo do PR aberto até a revisão; tamanho do PR (PR gigante feito por IA não é revisado de verdade).
- Exemplo: limite de ~400 linhas alteradas por PR; acima disso, fatiar.

## 3. Limite de agentes por pessoa (WIP)
- Fazer: 2 a 4 agentes em paralelo por dev. Mais que isso, ninguém revisa.
- Medir: agentes por tarefa × defeitos que escaparam.
- Exemplo: o Kanban do time mostra uma coluna "IA trabalhando" com limite de WIP.

## 4. Fatias pequenas, uma por conversa
- Fazer: cada fatia entrega algo visível e cabe numa conversa. Estado do projeto em arquivo
  (`docs/ESTADO.md`), não na memória da conversa.
- Medir: compactações por tarefa; pedidos de "retomar o contexto".

## 5. Lógica de negócio com teste-ouro feito por humano
- Fazer: quem conhece o negócio escreve o exemplo real que precisa dar certo; a IA escreve o resto dos testes.
- Medir: % de regras de cálculo com teste-ouro; bugs de regra em produção.

## 6. Skills e regras do time versionadas
- Fazer: as instruções da IA moram num repositório, com dono, revisão por PR e retro mensal.
- Medir: regras que falharam duas vezes e viraram automação (hook, lint, script).

## 7. Meça o que importa (DORA + IA)
- Frequência de deploy, tempo de entrega, taxa de falha de mudança, tempo de recuperação.
- Somar: retrabalho, defeitos que escaparam, tempo de revisão, % de entregas com IA.
- Os relatórios DORA mostram que adotar IA sem esses cuidados pode deixar as entregas menos estáveis:
  velocidade sem revisão vira retrabalho.

## 8. Fronteira de dados escrita
- Fazer: um arquivo diz o que pode e o que não pode entrar na IA (dado de cliente, dado pessoal,
  segredo, código de terceiros). Dado real para teste só anonimizado.
- Medir: incidentes de vazamento; % de repositórios com o arquivo de fronteira.

## 9. Cerimônias com IA
- Daily: além do "o que fiz", o "o que a IA fez e quem revisou".
- Refinamento: a IA rascunha critérios e casos de borda; o time corta.
- Retro: um item fixo, "qual instrução da IA falhou e virou regra?".

## 10. Papel do gestor
- Proteger o tempo de revisão, cobrar critério de sucesso, decidir a fronteira de dados e medir.
  Não medir linhas escritas pela IA: isso premia volume, não valor.
