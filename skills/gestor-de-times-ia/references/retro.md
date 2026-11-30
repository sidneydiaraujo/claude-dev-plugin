# Retro mensal do time de IA

## Quando
Todo dia 29 (ou quando o usuário pedir "faça a retro"). Cobre o mês desde a última retro em
`docs/retro/` do repositório das skills.

## Passos
1. **Dados.** `python -I scripts/retro-conversas.py`, no repositório das skills (lê os históricos da conta
   e pula as pastas de projeto que o usuário marcou como de fora). Ele dá: mensagens, interrupções, permissões negadas, erros de
   ferramenta, compactações, skills acionadas, colegas criados e custo por projeto.
2. **Comparar** com a tabela "Plano de melhoria" da última retro: para cada item feito, o número
   melhorou? Exemplos de régua:
   - skills especialistas acionadas (meta: cada uma > 0 quando houve trabalho da área);
   - "file has not been read" (meta: 0);
   - pedidos de "sucinto/não entendi" (meta: metade do mês anterior);
   - compactações por conversa e pedidos de "retomar o contexto";
   - colegas por pedido (meta: até 4).
3. **Achar a causa** de cada número que piorou ou não mudou, com uma evidência (data e frase).
4. **Propor**: tabela `# | Problema | Solução | Onde mexer | Quando (P1/P2/P3)`. Regra escrita que
   falhou duas vezes vira hook ou script.
5. **Linguagem do usuário**: há sinal novo na escrita dele? Atualize `$CLAUDE_CONFIG_DIR/skills/_local/como-o-usuario-pede.md` (se existir).
6. **Ideias estacionadas**: revise o arquivo de estacionamento e pergunte, numerado, quais ainda valem.
7. **Gravar** `docs/retro/AAAA-MM-DD-retrospectiva.md` no repositório das skills e entregar em 5 linhas no chat
   (o que melhorou, o que piorou, as 3 primeiras ações). Commit e push só com o OK.

## Cuidados
- Dados de outras pessoas não entram (nome, e-mail, telefone, documento). Projeto da ex-empresa: só a
  contagem, nunca o conteúdo.
- Número vem do script rodado agora, não de memória.
- Não culpe o usuário: "abandonou" quase sempre é "não havia onde guardar".
