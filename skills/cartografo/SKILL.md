---
name: cartografo
description: >
  Mapeia um repositório e escreve docs/CODEBASE_MAP.md em português (arquitetura, o que cada pasta e
  arquivo faz, dependências, fluxos e "para mexer em X, abra Y"). O Opus planeja e junta; a leitura dos
  arquivos fica com subagentes Sonnet. Use quando o usuário pedir "mapeie o código", "cartógrafo",
  "crie o CODEBASE_MAP", "documente a arquitetura", "entenda este repositório", ao começar num projeto
  sem mapa, ou para atualizar um mapa velho.
---

# Cartógrafo

Faz o mapa do código para que as próximas conversas leiam **um** arquivo em vez de explorar o
repositório inteiro, e não confundam este projeto com outro.

Adaptado do `cartographer` de kingbootoshi (licença MIT). O que muda: tudo em pt-BR, sem `npx` (não
instala nada em pasta compartilhada), não reescreve o `CLAUDE.md`, não pede estrela, conta tokens sem
dependência e nunca abre arquivo de segredo.

## Regra de ouro: o Opus orquestra, o Sonnet lê

O modelo principal não abre os arquivos do código para mapear. Ele roda o scanner, divide em lotes,
manda cada lote para um subagente Sonnet e junta os relatórios. Assim o contexto principal fica limpo
(menos compactação), e a leitura custa a metade.

## Passo a passo

1. **Fronteira.** Confirme a pasta do projeto (o diretório de trabalho ou a linha dele no
   `MAPA-PROJETOS.md`, se houver). Mapeie só ela. Diga numa linha: "Vou mapear <caminho>".
2. **Já existe mapa?** Se `docs/CODEBASE_MAP.md` existe, leia o `ultimo_commit` do cabeçalho e rode o
   scanner com `--desde <commit>`. Nada mudou: diga que o mapa está em dia e pare. Mudou: vá ao
   "Modo atualização".
3. **Varrer.** `python -I "<pasta desta skill>/scripts/varrer.py" <repo>` (texto) ou `--json` (lista
   completa). Ele dá total de tokens, os lotes por pasta (até 300 mil tokens cada), os maiores arquivos e
   o que pulou (binário, código de terceiros, segredo). Arquivo marcado "segredo ou banco" nunca é lido
   por ninguém.
4. **Despachar leitores.** Um subagente por lote, todos na mesma mensagem, com `model: "sonnet"`. Repo
   pequeno (um lote só) também vai para um subagente. Siga a regra do ambiente para subagentes (por
   exemplo, no Mãozinha, `criar_colegas` antes, que pergunta ao usuário se quer ver em quadros). Avise o
   custo numa linha antes (protocolo compartilhado, "Consciência de custo").
5. **Juntar.** Mescle os relatórios, tire repetição, ache o que atravessa módulos (padrões, armadilhas
   comuns) e monte o mapa no formato abaixo.
6. **Gravar** `docs/CODEBASE_MAP.md`. Pegue a data e o commit de verdade (`date +%Y-%m-%d` e
   `git rev-parse --short HEAD`), nunca estime.
7. **Ponteiro no CLAUDE.md**, só acrescentando (nunca reescrevendo) 3 linhas:
   `## Mapa do código` / `Leia docs/CODEBASE_MAP.md antes de explorar o repositório.` /
   `Atualize com a skill cartografo depois de mudança grande de estrutura.`
   Se o `CLAUDE.md` estiver fora do git ou não existir, pergunte antes de criar.
8. **Fechar** com: arquivos mapeados, tokens, lotes, custo aproximado e o que ficou de fora.

## Prompt de cada leitor (adapte a lista)

```
Você está mapeando parte de um repositório. Leia SÓ estes caminhos: <lista do lote>.
Não abra .env, chaves, bancos nem nada fora da lista. Não copie dado real (nomes de pessoas, e-mails,
chaves ou textos de tickets, tokens) para o relatório: descreva o que o arquivo faz, não o conteúdo.
Para cada arquivo ou módulo, em português:
1. Para que serve (uma linha)
2. O que expõe (funções, classes, endpoints, telas)
3. Do que depende (imports notáveis, config, variáveis de ambiente pelo nome)
4. Padrões e convenções
5. Armadilhas (comportamento não óbvio)
No fim: como os arquivos se ligam, os pontos de entrada e o fluxo dos dados.
Responda em markdown, um título por módulo.
```

## Formato do mapa

```markdown
---
mapeado_em: AAAA-MM-DD
ultimo_commit: <hash curto>
arquivos: N
tokens: N
---
# Mapa do código: <projeto>

> Gerado pela skill cartografo. Não substitui o CLAUDE.md: ele diz as regras, o mapa diz onde fica cada coisa.

## Visão geral          (3 linhas + diagrama mermaid dos blocos)
## Pastas               (árvore com o propósito de cada uma)
## Módulos              (por módulo: propósito, entrada, arquivos-chave em tabela, depende de, usado por)
## Fluxos principais    (1 a 3 diagramas de sequência: o pedido do usuário até o dado)
## Convenções
## Armadilhas
## Para mexer em…       ("adicionar endpoint: A, B, C"; "mudar uma regra: …"; "mudar uma tela: …")
## Fora do mapa         (o que o scanner pulou e por quê)
```

Regras do mapa: até ~400 linhas (é índice, não cópia do código); caminhos relativos; nenhum dado real;
se o repositório tiver dado real versionado, escreva só "há dados reais em <pasta>, não publicar".

## Modo atualização

1. `varrer.py <repo> --desde <ultimo_commit>` lista só o que mudou.
2. Leitores só para os módulos tocados.
3. Troque só as seções desses módulos; mantenha o resto.
4. Atualize `mapeado_em` e `ultimo_commit`.

## Orçamento por leitor

Sonnet 5.5 tem 1 milhão de tokens de contexto. O lote padrão de 300 mil deixa folga para o raciocínio e o
relatório; ajuste com `--orcamento`. Mais lotes menores (100 a 200 mil) dão relatórios mais detalhados.
Repo acima de ~2 milhões de tokens: mapeie primeiro só `src/` (ou o equivalente) e diga o que ficou de fora.
