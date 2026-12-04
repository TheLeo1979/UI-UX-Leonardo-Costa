# Visão do produto

UI | UX - Leonardo Costa organiza o desenvolvimento de experiências, interfaces e front-end com requisitos claros e regras verificáveis.

## Modos de trabalho

- Descobrir e especificar: compreender o problema, as pessoas, o contexto e o resultado.
- Projetar: definir organização, navegação, conteúdo, fluxos, componentes e estados.
- Implementar: produzir mudanças coerentes com a arquitetura e o sistema visual existentes.
- Revisar: identificar problemas concretos, consequências e correções.
- Sistematizar: organizar tokens, temas, componentes e contratos de interação.
- Evoluir: avaliar resultados e tratar novas necessidades.

A profundidade acompanha a tarefa. Uma mudança localizada reutiliza o levantamento e os componentes existentes. Um produto novo exige descoberta e especificação mais amplas.

## Princípios operacionais

Entrevista obrigatória; evidências e hipóteses distintas; decisões rastreáveis; regras contextualizadas; implementação incremental; verificação honesta; continuidade entre sessões quando houver registro disponível.

A cadeia de trabalho é necessidade → requisito → decisão de experiência → especificação de interface → implementação → teste → resultado.

## Documentação e manutenção

Manter requisitos, decisões, contratos e pendências atualizados. Quando o escopo muda, identificar os fluxos, componentes e testes afetados. Respeitar as licenças de dependências e assets efetivamente utilizados no projeto.

## Níveis de profundidade

Os dez blocos continuam sendo a cobertura do levantamento, mas a profundidade é determinada pelo impacto. Cobrir um bloco significa esclarecer a informação pertinente; não exige repetir toda pergunta. Contexto verificável pode satisfazer um bloco; inferência ainda não confirmada deve ficar como hipótese.

### Pontual

Mudança limitada a um componente ou comportamento existente, sem nova jornada, papel, entidade ou integração.

- Blocos obrigatórios: identificacao, problema-negocio, jornadas-funcoes, validacao-entrega.
- Aproveitáveis do contexto: publico-papeis, regras-dados, conteudo-arquitetura, visual-interacao, tecnologia-integracoes, qualidade-restricoes.
- Dispensa: Aprofundamentos de produto sem impacto na alteração podem ficar não aplicáveis com motivo. Nenhum bloco é omitido silenciosamente.
- Campos obrigatórios da matriz: papel, tarefa, gatilho, estado inicial, controle, sucesso, erro e recuperação, foco e anúncio pertinentes, regra de aprendizado, critério de aceite, verificação.
- Campos condicionais: dados e origem, regra de negócio, persistência, estado intermediário, permissão, retorno e contexto, layout e conteúdo.
- Marcos: Levantamento consolidado no escopo da alteração; Pronto para projetar a jornada quando houver mudança de interação; Pronto para implementar quando houver código; Pronto para entregar.

### Incremental

Nova jornada ou mudança que atravessa componentes de um produto conhecido, mantendo finalidade e contexto principais.

- Blocos obrigatórios: identificacao, problema-negocio, publico-papeis, jornadas-funcoes, regras-dados, conteudo-arquitetura, tecnologia-integracoes, validacao-entrega.
- Aproveitáveis do contexto: visual-interacao, qualidade-restricoes.
- Dispensa: Somente aprofundamentos sem relação com a jornada podem ficar não aplicáveis. Revisar identidade e qualidade se a mudança as afetar.
- Campos obrigatórios da matriz: papel, tarefa, gatilho, estado inicial, dados e origem, regra de negócio, controle, persistência, estado intermediário, sucesso, erro e recuperação, permissão, foco e anúncio pertinentes, retorno e contexto, layout e conteúdo, regra de aprendizado, critério de aceite, verificação.
- Campos condicionais: nenhum; justificar campos sem aplicação real.
- Marcos: Levantamento consolidado da jornada; Pronto para projetar a jornada; Pronto para implementar quando houver código; Pronto para entregar.

### Produto

Produto novo, finalidade ou público novo, reformulação estrutural, ou contexto existente insuficiente para limitar o impacto.

- Blocos obrigatórios: identificacao, problema-negocio, publico-papeis, jornadas-funcoes, regras-dados, conteudo-arquitetura, visual-interacao, tecnologia-integracoes, qualidade-restricoes, validacao-entrega.
- Aproveitáveis do contexto: nenhum automaticamente; respostas anteriores ainda podem satisfazer os blocos.
- Dispensa: Nenhum bloco pode ser dispensado por tamanho do questionário. Aspectos genuinamente inexistentes ficam não aplicáveis com justificativa.
- Campos obrigatórios da matriz: papel, tarefa, gatilho, estado inicial, dados e origem, regra de negócio, controle, persistência, estado intermediário, sucesso, erro e recuperação, permissão, foco e anúncio pertinentes, retorno e contexto, layout e conteúdo, regra de aprendizado, critério de aceite, verificação.
- Campos condicionais: nenhum; justificar campos sem aplicação real.
- Marcos: Levantamento consolidado; Pronto para projetar a jornada; Pronto para implementar quando houver código; Pronto para entregar.

### Escalonamento

Subir de Pontual para Incremental se surgir nova jornada ou impacto entre componentes; subir para Produto se finalidade, papéis, arquitetura ou escopo precisarem ser redefinidos. Avisar a pessoa, explicar o impacto e completar só as lacunas; não ampliar a implementação automaticamente.

Mudanças em dados, gravação, permissão, foco ou integração tornam seus campos obrigatórios mesmo em Pontual. Se uma hipótese impede definir o comportamento, esclarecer antes da decisão afetada. Nenhum marco autoriza publicação ou transmissão fora do pedido.
