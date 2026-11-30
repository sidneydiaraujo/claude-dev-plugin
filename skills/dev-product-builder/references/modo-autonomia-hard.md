# Modo autonomia hard

Quando o usuário disser "modo autonomia hard" e apontar um plano já aprovado (lista de itens + arquivo de
andamento), o fluxo do SKILL.md roda item a item **sem parar entre itens**. O que muda:

1. **Retomada.** Leia primeiro o arquivo de andamento: ele é a fonte única (tabela de itens, decisões,
   premissas e "Próximo passo exato"). Depois de cada compactação, retome por ele, nunca pela memória.
2. **Ordem.** Siga a ordem da tabela. Para o detalhe de cada item, leia as seções do documento de
   desenho citadas na lista. Premissas aprovadas no início valem como decisão do usuário.
3. **Por item.** Leia o código que o item toca antes de codar; escreva os testes junto e rode a suíte
   inteira. Tela nova ou mudada: print no navegador headless, com perfil separado, antes do commit.
4. **1 commit local por item** (sem push). No mesmo commit: a linha da tabela (situação, commit, total de
   testes), as decisões tomadas e o "Próximo passo exato". Leve o commit para as outras cópias que o
   projeto pedir (ex.: `git pull` fast-forward na pasta de origem).
5. **Checkpoint no meio** dos itens grandes: escreva no "Próximo passo exato" o que já está pronto e o que
   falta, antes de seguir.
6. **Fronteiras.** Não grave nada nem envie mensagem em sistema externo (só leitura, se permitida).
   Dados reais e segredos nunca entram em commit nem em saída. Arquivo no teto de linhas não cresce:
   código novo em arquivo novo, a chamada nova numa linha que já existe.
7. **Parar só** por risco do protocolo ou por decisão que só o usuário pode tomar e que as premissas não
   resolvem. Aí: card do kanban em "Bloqueado" com o motivo e siga para o próximo item independente.
8. **Kanban.** Mova o card a cada item (o que foi feito, último commit, total de testes).
9. **No fim:** resumo de tudo ao usuário (itens, commits, testes, decisões, hipóteses a validar e o que
   muda no uso), em português simples.

## Lições que viraram regra neste modo

- **Saída de build em pipe engana.** `dotnet test | grep ...` em cadeia com `&&` segue mesmo com o build
  quebrado. Antes do commit, confira o resultado do comando de teste (ou use `set -o pipefail`); se o
  commit já saiu, rode a suíte sobre ele e diga ao usuário.
- **Servidor de teste prende o binário.** Pare o servidor que você subiu antes de compilar; nunca pare um
  processo que você não subiu (confira a porta).
- **Simule a conta nova numa cópia dos dados reais** antes de fechar o item. Uma regra estatística pode
  passar em todos os testes e ficar calada no mundo real (0 resultados): a simulação mostra isso.
- **Sem acesso ao dado real** (token de outra conta, sistema que não se pode chamar daqui), registre como
  hipótese a validar no andamento e no resumo, e siga.
- **Arquivo estático novo** pode precisar entrar numa lista fixa do servidor: confira com uma requisição
  ao arquivo antes do print.
- **Edição em lote** por script com conferência de ocorrência única de cada trecho (falha em vez de editar
  o lugar errado). Heredoc de shell com aspas aninhadas quebra: grave o script num arquivo.
