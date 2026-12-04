# Parâmetros de referência

Valores normativos só são obrigatórios no critério, nível e contexto correspondentes. Os exemplos de motion, tipografia e espaço são decisões iniciais ajustáveis do produto; não são limites normativos. A condição de aplicação continua obrigatória.

## PAR-01 Contraste de texto normal

- Tipo: requisito normativo.
- Valor: `4.5`; unidade: razão.
- Contexto: WCAG web AA. Exceções incluem texto incidental e logotipos; medir o par efetivo.
- Fundamento: [WCAG 2.2 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) 1.4.3 (AA). Consultado em 03/12/2026.

## PAR-02 Contraste de texto grande

- Tipo: requisito normativo.
- Valor: `3`; unidade: razão.
- Contexto: Texto com pelo menos 18 pt ou 14 pt em negrito segundo a definição WCAG. Não confundir esses pt tipográficos com unidade nativa de alvo. Exceções do critério permanecem.
- Fundamento: [WCAG 2.2 Contrast (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) 1.4.3 (AA). Consultado em 03/12/2026.

## PAR-03 Contraste não textual

- Tipo: requisito normativo.
- Valor: `3`; unidade: razão.
- Contexto: Informação visual necessária para identificar componentes/estados e compreender gráficos contra cores adjacentes; exceções incluem controles inativos e aparência nativa não modificada. Não exige que toda borda decorativa tenha esta razão.
- Fundamento: [WCAG 2.2 Non-text Contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) 1.4.11 (AA). Consultado em 03/12/2026.

## PAR-04 Foco visível

- Tipo: requisito normativo.
- Valor: `"indicador visível"`; unidade: comportamento.
- Contexto: Interface operável por teclado deve oferecer modo com foco visível; o critério não fixa espessura universal.
- Fundamento: [WCAG 2.2 Focus Visible](https://www.w3.org/WAI/WCAG22/Understanding/focus-visible.html) 2.4.7 (AA). Consultado em 03/12/2026.

## PAR-05 Foco não totalmente encoberto

- Tipo: requisito normativo.
- Valor: `"não inteiramente oculto"`; unidade: comportamento.
- Contexto: Componente com foco não fica inteiramente escondido por conteúdo criado pelo autor; considerar notas e exceções do critério. Visibilidade integral é meta mais exigente, não este mínimo.
- Fundamento: [WCAG 2.2 Focus Not Obscured (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html) 2.4.11 (AA). Consultado em 03/12/2026.

## PAR-06 Aparência do foco aprimorada

- Tipo: requisito normativo.
- Valor: `{"areaEquivalentePerimetro": 2, "contrasteEntreEstados": 3}`; unidade: CSS px e razão.
- Contexto: Somente meta AAA: área pelo menos equivalente ao perímetro de 2 CSS px e razão de 3:1 nos mesmos pixels entre estados, com exceções. Não impor como requisito AA nem como uma única forma de anel.
- Fundamento: [WCAG 2.2 Focus Appearance](https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html) 2.4.13 (AAA). Consultado em 03/12/2026.

## PAR-07 Alvo web mínimo

- Tipo: requisito normativo.
- Valor: `[24, 24]`; unidade: CSS px.
- Contexto: WCAG web AA: tamanho ou exceção aplicável, incluindo espaçamento, equivalente, inline, agente de usuário e essencial. Área visível não precisa igualar área de interação.
- Fundamento: [WCAG 2.2 Target Size (Minimum)](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html) 2.5.8 (AA). Consultado em 03/12/2026.

## PAR-08 Área de botão Apple

- Tipo: orientação de plataforma.
- Valor: `[44, 44]`; unidade: pt nativos.
- Contexto: Referência geral de hit region para botões na HIG; visionOS tem orientação própria. Não converter em requisito web ou aplicar indistintamente a todos os controles e plataformas.
- Fundamento: [Apple HIG Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons). Consultado em 03/12/2026.

## PAR-09 Alvo Material em Android

- Tipo: orientação de plataforma.
- Valor: `[48, 48]`; unidade: dp.
- Contexto: Área interativa conforme orientação Material documentada no Compose. Verificar expansão e sobreposição entre alvos. dp não é CSS px.
- Fundamento: [Android Developers API defaults, Minimum touch target sizes](https://developer.android.com/develop/ui/compose/accessibility/api-defaults). Consultado em 03/12/2026.

## PAR-10 Movimento de interação desativável

- Tipo: requisito normativo.
- Valor: `"desativável salvo essencial"`; unidade: comportamento.
- Contexto: Critério AAA para movimento iniciado por interação. Não confundir com animação automática. A preferência de movimento reduzido é um meio de implementação, não prova isolada de conformidade.
- Fundamento: [WCAG 2.2 Animation from Interactions](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) 2.3.3 (AAA). Consultado em 03/12/2026.

## PAR-11 Transição de estado discreta

- Tipo: exemplo ajustável.
- Valor: `[100, 200]`; unidade: ms.
- Contexto: Proposta inicial para cor/opacidade ou feedback curto; conferir responsividade, frequência e sistema existente. Sem fonte normativa de duração.
- Fundamento: exemplo ajustável definido para iniciar o projeto; nenhuma fonte normativa de valor é alegada.

## PAR-12 Entrada de painel ou diálogo

- Tipo: exemplo ajustável.
- Valor: `[180, 300]`; unidade: ms.
- Contexto: Proposta inicial a ajustar pela distância, tamanho e contexto; evitar bloquear uso pelo efeito.
- Fundamento: exemplo ajustável definido para iniciar o projeto; nenhuma fonte normativa de valor é alegada.

## PAR-13 Transição entre contextos

- Tipo: exemplo ajustável.
- Valor: `[200, 400]`; unidade: ms.
- Contexto: Proposta inicial para transição espacial justificada; não é tempo de carregamento nem obrigação geral.
- Fundamento: exemplo ajustável definido para iniciar o projeto; nenhuma fonte normativa de valor é alegada.

## PAR-14 Texto de leitura

- Tipo: exemplo ajustável.
- Valor: `{"corpo": 16, "entrelinha": 1.5, "medida": [45, 75]}`; unidade: CSS px; fator sem unidade; ch.
- Contexto: Ponto inicial web, testar fonte, conteúdo, idioma e ampliação; não é mínimo normativo WCAG.
- Fundamento: exemplo ajustável definido para iniciar o projeto; nenhuma fonte normativa de valor é alegada.

## PAR-15 Interface densa

- Tipo: exemplo ajustável.
- Valor: `{"corpo": [14, 16], "entrelinha": [1.4, 1.5]}`; unidade: CSS px; fator sem unidade.
- Contexto: Ponto inicial, subordinado à tarefa e legibilidade; não reduzir texto para acomodar conteúdo sem avaliar alternativas.
- Fundamento: exemplo ajustável definido para iniciar o projeto; nenhuma fonte normativa de valor é alegada.

## PAR-16 Escalas de tipo e espaço

- Tipo: exemplo ajustável.
- Valor: `{"tipografia": [12, 14, 16, 20, 24, 32, 40], "espacamento": [4, 8, 12, 16, 24, 32, 48, 64]}`; unidade: CSS px.
- Contexto: Tokens iniciais para web; 12 px não é recomendação para corpo. Adaptar à identidade e conteúdo, sem converter automaticamente para outras plataformas.
- Fundamento: exemplo ajustável definido para iniciar o projeto; nenhuma fonte normativa de valor é alegada.

## Movimento reduzido

Em `prefers-reduced-motion: reduce`, suprimir ou substituir movimento não essencial, mantendo conteúdo, foco, ação e informação de progresso. Não definir duração zero global nem depender de `animationend` para terminar a tarefa. Não confundir a media query com uma certificação WCAG.

## Valores desconhecidos

Se um valor depender de orientação não confirmada, registrar `a verificar na fonte` com a questão e o contexto. Ele não pode virar obrigação numérica antes da consulta.
