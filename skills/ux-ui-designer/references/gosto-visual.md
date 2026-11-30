# Gosto visual do usuário

Leia antes de criar qualquer tela. Isto descreve o gosto (estrutura, ritmo, tratamento), não uma marca. A referência
explícita do pedido sempre vence este guia; use-o para decidir tudo o que a referência não cobre. Origem: três
telas que ele aprovou (um painel de gestão com tabela e gráficos, uma vitrine de novidades em página única e uma
página de regras em tema escuro).

## 1. Bibliotecas e stack de front preferidas

| Camada | Escolha (versão aprovada) | Por que funciona |
|---|---|---|
| Tabela | AG Grid Community 36 com `themeQuartz.withParams` | Ordenar, fixar coluna, redimensionar, rolagem virtual e linha de total prontos; o tema aceita os tokens do projeto |
| Gráficos | ECharts 6 (import enxuto de `echarts/core`), via wrapper do framework (ngx-echarts 22) | Tooltip, degradê, barras arredondadas e tema por tokens sem gambiarra |
| Framework de app | Angular 22 (componentes pequenos, `shared/` com badge, KPI, painel lateral, estado vazio, esqueleto) | Peças reutilizáveis evitam telas "parecidas, mas diferentes" |
| Estilo | CSS puro com custom properties (tokens) + SCSS por componente; `color-mix()` para derivar tons | Um lugar só para cor, raio e sombra; tema escuro vira troca de tokens |
| Vitrine/protótipo | Um HTML único (CSS + JS inline, sem framework) que lê JSON ao lado | Abre em qualquer lugar, publica fácil, dado separado do visual |
| Tipografia | Sans geométrica para títulos e números (DM Sans, Bricolage Grotesque) + sans legível para corpo (Atkinson Hyperlegible ou similar); mono só para chaves e código | Contraste de papel entre título e corpo; legibilidade alta em densidade alta |
| Ícones | SVG de traço único com `stroke: currentColor` (ou `mask-image`) | Herda a cor do estado; não some em fundo escuro |

Não trocar por UI kit pesado (Material, Bootstrap) sem pedido: o gosto depende de controle fino de raio e sombra.

## 2. Princípios visuais que se repetem

- **Densidade**: informação alta, mas respirada. Linha de tabela confortável (~56px) com opção compacta (~40px).
  Número grande só no indicador principal; o resto em 12 a 14px.
- **Hierarquia**: sobrelinha pequena + título grande no topo da página; depois abas/filtros; depois indicadores;
  depois a tabela. Um único elemento "herói" por tela (um card em degradê ou um número gigante).
- **Espaçamento**: gap constante entre blocos (16 a 18px); padding interno de card 16 a 22px; escala curta de
  4/8/12/16/24. Nunca margem avulsa "no olho".
- **Cor**: paleta sóbria com UMA cor de destaque (foco, item ativo, barra atual). Semântica fixa e curta:
  verde = ok/concluído, laranja = atenção/vence, vermelho = bloqueado/erro. Status = fundo claro + texto escuro
  do mesmo matiz + ponto; a cor nunca aparece sozinha.
- **Tipografia**: números com `tabular-nums`; títulos com letter-spacing levemente negativo; rótulos de coluna
  em 12px peso 600 cor secundária; no máximo 2 famílias mais mono.
- **Profundidade**: sombra em duas camadas, muito suave (contorno 1px quase invisível + sombra larga e difusa).
  Sombra forte só em popover e painel flutuante. Em tema escuro, a separação vem de camadas de superfície
  (chão, raia, alto) e borda fina, não de sombra.
- **Cantos**: raios generosos e consistentes. Cards grandes 20 a 28px; cartões internos 12 a 14px; botões e chips
  em pílula (999px); campos 8 a 10px. Não misturar quina reta com pílula na mesma tela.
- **Movimento**: sutil. Entrada dos cards com leve subida escalonada (~50ms entre itens), hover com transição
  de 0,2s. Respeitar `prefers-reduced-motion`.
- **Tema escuro**: aprovado quando é tema completo (tokens redefinidos), com tons quentes ou frios coerentes,
  nunca preto puro sobre branco invertido.

## 3. Padrões de componente que deram certo

- **Cabeçalho de página**: sobrelinha (módulo) + título 38px + linha de sincronização com ponto verde
  ("Atualizado às hh:mm · N itens"). Ações à direita em botões circulares de 44px; texto longo explicativo vai
  para um ⓘ com tooltip, não fica fixo.
- **Abas e filtros na mesma linha**: abas de visão em pílula segmentada à esquerda (ativa = fundo forte, texto
  branco, contagem ao lado); chips de filtro à direita (vazio = borda tracejada, ativo = preenchido, "Limpar tudo"
  ao final). Se não couber, o grupo de filtros desce inteiro, alinhado à direita.
- **Grade de indicadores (bento)**: 3 a 4 cards de larguras desiguais (herói 1,5x). Cada um: rótulo + botão
  circular ↗ que abre o detalhe, número grande, linha de apoio em cinza e pílula de variação (verde/neutra/laranja).
- **Card de item**: fundo com leve degradê da cor do tipo, borda de topo de 4px na cor do tipo, selo de fase em
  pílula, chave/ID em mono pequena, rodapé com responsável (avatares sobrepostos) e data. Agrupar por mês ou fase
  com cabeçalho de seção: barra vertical colorida + título + contagem em pílula.
- **Tabela**: card branco com raio grande e `overflow: hidden`; barra de ferramentas no topo (título, contagem,
  busca em pílula, botões Visão/Colunas/Densidade/Exportar); cabeçalho 12px cinza com alça de arrastar no hover;
  coluna-chave fixa à esquerda com sombra de separação; hover de linha em tom azulado; rodapé com "Mostrando N de M"
  e médias; linha de total fixa no topo.
- **Gráficos**: barras com topo arredondado, só a barra atual em destaque e as outras em tom apagado; rótulo do
  valor em pílula; linha de 2px com área em degradê que some até 0 e ponto final com borda branca; barra
  empilhada fina em pílula para etapas, com legenda e valor à direita. Sem grade pesada nem eixo Y quando o rótulo basta.
- **Painel lateral**: card flutuante à direita sobre fundo escurecido, `role=dialog`, Esc e clique fora fecham,
  foco preso e devolvido. Dentro, linha do tempo com trilho de 2px, marcadores de 12px (atual preenchido).
- **Timeline de novidades (vitrine)**: seções por mês, cada uma um card com cabeçalho e linhas; selo claro para
  estados (publicado, agendado, "data passou, aguardando"); "novo desde a sua última visita" marcado; link
  direto por item e ícone de copiar; busca e filtros no topo; rodapé com horário da última atualização.
- **Estados vazios e carregando**: vazio = título + frase dizendo qual filtro remover e quantos itens voltam;
  carregando = esqueleto (blocos cinza com raio), nunca "Carregando…". Erro usa `role=alert` e ação de tentar de novo.
- **Faixa de alerta**: borda tingida + barra lateral de 6px na cor de perigo, fundo a 10% da cor.
- **Painel de regra/explicação (tema escuro)**: cartões em coluna, cada um com borda-esquerda de 3px indicando a
  categoria, mini-tabelas de 12,5px, selos de grau de certeza em pílula, bloco de código em mono sobre o chão.

## 4. O que evitar

- Visual "adaptado ao que já existe" quando ele pediu mudança: mudar o conjunto, não item por item.
- Entregar sem screenshot conferido; dizer "pronto" sem prova.
- Fontes monoespaçadas para datas e números de tabela (usar sans com `tabular-nums`).
- Texto de explicação fixo ocupando a tela; cor sozinha como único sinal de estado.
- Muitas cores de destaque, gradientes em tudo, sombras duras, bordas grossas, cantos retos misturados com pílulas.
- Menu lateral que empurra o conteúdo ao passar o mouse (abrir por cima, só o modo fixado desloca).
- "Catálogo de filtros" sem busca nem atalhos; filtro por dado que ninguém usa.
- Estado vazio mudo, spinner genérico, tabela sem rodapé de contagem.
- Emoji e exclamação em interface de produto; texto em português, tom neutro e instrutivo.
- Ícone com cor fixa que some no tema escuro; contraste abaixo de 4,5:1.

## 5. Checklist rápido antes de mostrar

1. Há um único elemento herói e a leitura começa nele (sobrelinha, título, indicadores, tabela)?
2. Cores vêm de tokens, com uma só cor de destaque e semântica verde/laranja/vermelho respeitada?
3. Raios, sombras e espaçamentos seguem a escala (nada avulso), e as pílulas não brigam com quinas retas?
4. Números alinhados com `tabular-nums` e rótulos de coluna em 12px cinza?
5. Todo estado tem tratamento: vazio com instrução, carregando com esqueleto, erro com ação, foco visível?
6. Status nunca depende só da cor (ponto, texto ou ícone junto) e o contraste passa de 4,5:1?
7. Funciona em largura estreita e no tema escuro, sem rolagem horizontal da página?
8. Abri o resultado em screenshot (desktop e estreito) e comparei com a referência antes de dizer "pronto"?
