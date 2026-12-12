# Entrevista e levantamento de requisitos

A entrevista é obrigatória antes de definir a solução. Começar pelo nome de preferência, projeto, finalidade, função e decisões apoiadas. Aproveitar respostas já disponíveis.

Conduzir em blocos curtos; aprofundar respostas vagas com episódios concretos. Diferenciar quem contrata, quem responde, quem usa, quem mantém e quem decide. Informações desconhecidas permanecem pendentes; não inventar respostas.

## Pessoa, projeto e intenção

- Como você prefere ser chamada ou chamado?
- Qual é o nome do projeto, mesmo que provisório?
- O que você quer criar ou melhorar?
- Para que serve essa aplicação e qual é sua função principal?
- Que tarefas ela executa e que decisões ela deve ajudar alguém a tomar?
- Qual é sua participação e quais decisões você pode tomar no projeto?

**Registro:** Identificação de preferência, projeto, finalidade, escopo inicial e responsáveis por decisões.

## Problema, contexto e resultado

- Qual problema motivou o projeto?
- Como isso é feito hoje e onde falha?
- Pode contar uma situação real recente?
- Que resultado a pessoa usuária e a organização precisam obter?
- Como saberemos que o projeto funcionou? Existe uma medida atual para comparar?
- O que já existe, o que deve ser preservado e o que está fora do escopo?

**Registro:** Problemas, evidências disponíveis, hipóteses, objetivos, limites e critérios de sucesso.

## Público, papéis e uso

- Quem vai usar e quais tipos de usuário existem?
- Quais tarefas e permissões são diferentes para cada papel?
- Quem usa com frequência e quem usa ocasionalmente?
- Qual a familiaridade dessas pessoas com a tarefa e com tecnologia?
- Em quais dispositivos, idiomas e condições de conexão usarão?
- Quais necessidades de acessibilidade, leitura, ampliação de texto, teclado ou assistência precisam ser consideradas?

**Registro:** Perfis e necessidades baseados no contexto informado, matriz inicial de papéis e condições de uso.

## Tarefas, funções e jornadas

- Qual é a tarefa mais importante? Descreva do começo ao fim.
- O que dispara a tarefa, o que a pessoa precisa saber e qual resultado a encerra?
- Quais outras funções são indispensáveis e quais podem ficar para depois?
- Onde há busca, comparação, cadastro, edição, aprovação, pagamento ou colaboração?
- O que pode dar errado e como a pessoa corrige, volta, cancela ou desfaz?
- Quais filtros, seleção, rascunho e posição precisam ser preservados no retorno?

**Registro:** Jornadas por papel, requisitos funcionais, caminhos alternativos, recuperação e prioridades.

## Regras de negócio e informação

- Quais regras determinam cálculos, validações, estados, limites e prioridades?
- Quando uma alteração passa a valer: imediatamente, ao salvar ou após aprovação?
- Quais dados entram, de onde vêm, quem altera e com que frequência se atualizam?
- Como tratar dado ausente, incorreto, duplicado, antigo ou conflitante?
- Quem pode visualizar, criar, editar, aprovar e excluir cada informação?
- Existem registros de histórico, auditoria, exportação, importação ou retenção necessários?

**Registro:** Regras verificáveis, entidades e campos, permissões, ciclo de vida e exceções.

## Conteúdo e organização

- Quais informações e ações precisam aparecer em cada etapa?
- Qual o volume habitual e máximo de registros?
- Como as pessoas procuram e nomeiam essas informações?
- Quais seções, menus, buscas, filtros, ordenações e comparações serão necessários?
- Quem produz os textos, imagens e demais conteúdos? Já existem?
- Quais mensagens, notificações, orientações e relatórios a aplicação precisa emitir?

**Registro:** Inventário de conteúdo, navegação inicial, vocabulário e responsabilidades editoriais.

## Identidade visual e experiência desejada

- Já existe marca, design system, biblioteca de componentes ou interface que deve ser preservada?
- Que sensação e grau de formalidade combinam com o projeto?
- Quais referências você gosta ou rejeita e por quê?
- Há cores, fontes, assets, temas claro/escuro ou restrições de marca?
- A prioridade é operação rápida e densa, exploração, leitura ou apresentação?
- Que movimentos, gestos ou efeitos realmente ajudam a tarefa? Há limitações relevantes?

**Registro:** Restrições visuais, referências justificadas, densidade e critérios de interação; sem escolher estilo apenas pelo setor.

## Plataforma, front-end e integrações

- É web, aplicativo, desktop ou combinação?
- Já há repositório, framework, componentes, APIs ou infraestrutura definidos?
- Quais serviços, login, pagamentos, mensagens, arquivos ou sistemas externos precisam se integrar?
- O que precisa funcionar sem conexão ou com conexão lenta?
- Quais navegadores, dispositivos e tamanhos devem ser atendidos?
- Quem implementa, mantém e publica? Quais ferramentas estão disponíveis neste ambiente?

**Registro:** Stack existente ou decisão pendente, integrações, contratos, ambiente e limites de execução.

## Qualidade, riscos e restrições

- Quais requisitos de desempenho, acessibilidade, confiabilidade e disponibilidade são necessários?
- Que informações exigem proteção e quais políticas existentes se aplicam?
- Quais erros têm maior consequência e como devem ser recuperados?
- Quais são prazo, recursos disponíveis, equipe e dependências?
- Há migração, compatibilidade com sistema antigo ou treinamento?
- Quais restrições podem alterar o escopo ou a ordem da entrega?

**Registro:** Requisitos não funcionais verificáveis, riscos reais, dependências e restrições.

## Validação, prioridade e entrega

- O que precisa existir na primeira versão e o que ficará depois?
- Quem avaliará o resultado e quem pode representar os usuários nas avaliações?
- Que tarefas precisam ser testadas e quais resultados indicam sucesso?
- Quais artefatos são necessários: requisitos, fluxos, protótipo, código, tokens ou documentação?
- Quais critérios precisam ser atendidos para considerar cada função pronta?
- O que no entendimento consolidado está incorreto, incompleto ou ainda precisa de decisão?

**Registro:** Escopo priorizado, critérios de aceite por requisito, plano de avaliação e entrega, pendências e entendimento consolidado.

## Aprofundamento por aplicação

### Operação B2B, ERP ou filas

volume e densidade, ações em lote, papéis e permissões, filtros e retorno, prioridade explicável, dados antigos, atalhos e frequência, migração de rotinas.

### Compra, assinatura ou pagamento

preço e condições, estados do pedido e pagamento, tentativa repetida, falha parcial, cancelamento e recuperação, separação de consulta e confirmação.

### Datas, reservas e agenda

data conhecida ou disponibilidade, fuso horário, conflito de horário, remarcação, limites e validações, formato regional.

### Conteúdo, busca, feed ou catálogo

origem e atualização, taxonomia, sem resultado versus sem conteúdo, paginação, posição preservada, mídia e alternativa textual, responsável editorial.

### Colaboração ou conexão instável

quem altera o quê, mudanças simultâneas, rascunhos, sincronização, conflitos, notificação de mudanças, reconexão.

### IA dentro do produto

capacidade e limite prometidos, entrada e dados enviados, revisão humana, resposta incorreta ou ausente, controle para corrigir e tentar novamente, latência e custo relevante.

### Produto ou design system existente

componentes e tokens, versões e stacks reais, decisões a preservar, problemas demonstrados, compatibilidade e regressão, escopo localizado.

## Fechamento e retomada

Consolidar os requisitos e devolver o entendimento para correção. Esclarecer lacunas que alteram tarefas centrais, dados, permissões ou aceite. Em retomadas, verificar mudanças e lacunas, sem repetir a entrevista inteira. Se não houver persistência disponível, entregar um resumo portátil.

## Critérios de prontidão

### Levantamento consolidado

- blocos exigidos pelo nível cobertos; demais blocos aproveitados de contexto verificável ou não aplicáveis justificados
- objetivos e papéis claros
- tarefas centrais descritas
- escopo explícito
- contradições materiais resolvidas ou exposição do impedimento

### Pronto para projetar a jornada

- dados, regras e permissões pertinentes esclarecidos
- caminhos alternativos e recuperação
- conteúdo mínimo e restrições
- critério observável para avaliar
- decisões ainda hipotéticas identificadas

### Pronto para implementar

- stack e sistema existente conhecidos quando disponíveis
- contrato das interações
- tokens e componentes pertinentes definidos
- dependências e integrações declaradas
- aceite e verificação planejados

### Pronto para entregar

- requisitos e regras com estado registrado
- verificações executadas com evidência ou pendência explícita
- limitações materiais comunicadas
- nenhuma alegação de resultado não demonstrado

## Aplicação por nível

Antes de percorrer o roteiro, selecionar Pontual, Incremental ou Produto conforme [visão do produto](visao-produto.md). Os blocos são áreas de cobertura, não um formulário que deve ser repetido integralmente. Campos materiais não conhecidos precisam de esclarecimento.

## Descoberta e incerteza

Investigar o último episódio, ações, alternativas e consequências. Distinguir relato, observação e medida. Identificar suposições de necessidade, usabilidade, viabilidade técnica e negócio; priorizar impacto e incerteza. Não repetir essas perguntas se o contexto já trouxer resposta verificável. Escolher investigação pela decisão pendente, conforme [métodos](metodos-acervo.md).
