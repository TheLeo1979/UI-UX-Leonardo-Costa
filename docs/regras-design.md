# Regras de UX e UI

Cada regra tem uma família principal única. Outras relações podem ser registradas sem duplicar a obrigação. Aplicar conforme o contexto e verificar o comportamento definido.

## R01 Entrevista e requisitos

- **UX-049 (R01):** Conduzir o levantamento no nível adequado, reutilizar respostas verificadas e registrar informações materiais ainda desconhecidas.
- **UX-050 (R01):** Registrar o nível de profundidade, sua justificativa e qualquer escalonamento antes de ampliar a solução.
- **UX-051 (R01):** Separar requisito confirmado, hipótese e conflito, mantendo a origem identificada no contexto do projeto.

## R02 Escolha de controles

- **UX-001 (R02):** Definir exclusividade, precisão e momento da gravação antes de escolher o componente.
- **UX-002 (R02):** Usar seleção exclusiva para alternativas mutuamente exclusivas e seleção múltipla para escolhas coexistentes.
- **UX-003 (R02):** Definir claramente se a alteração vale imediatamente ou depende de salvar ou aprovar.
- **UX-004 (R02):** Distinguir data conhecida de escolha de disponibilidade.
- **UX-005 (R02):** Oferecer entrada precisa quando um controle de exploração não permite informar o valor necessário.
- **UX-006 (R02):** Manter controles combinados sincronizados e documentar limites e valores inválidos.

## R03 Estados e recuperação

- **UX-007 (R03):** Distinguir primeiro uso, ausência de dados, ausência de resultado por filtro, carregamento, falha e sucesso.
- **UX-008 (R03):** Antecipar a estrutura durante o carregamento apenas quando ela for conhecida.
- **UX-009 (R03):** Exibir progresso determinado somente quando houver medida real.
- **UX-010 (R03):** Preservar os dados informados quando isso permitir corrigir uma falha.
- **UX-011 (R03):** Definir cancelamento, nova tentativa e desfazer conforme a consequência da ação.
- **UX-012 (R03):** Tratar repetição de comando, falha parcial, expiração e conflito quando pertinentes ao produto.
- **UX-041 (R03):** Dimensionar interrupções conforme a importância da informação ou decisão.

## R04 Continuidade

- **UX-013 (R04):** Preservar filtros, seleção, posição e rascunho necessários ao retornar.
- **UX-018 (R04):** Evitar deslocar silenciosamente a leitura ao atualizar conteúdo.

## R05 Arquitetura e navegação

- **UX-014 (R05):** Escolher navegação pela frequência, quantidade de destinos, profundidade e dispositivo.
- **UX-015 (R05):** Definir localização atual, acesso ao detalhe e retorno compreensível.
- **UX-016 (R05):** Escolher paginação, carregar mais ou exploração contínua conforme a tarefa e a recuperação de posição.
- **UX-017 (R05):** Sinalizar conteúdo oculto e estado aberto ou fechado em revelação progressiva.

## R06 Formulários e microtexto

- **UX-019 (R06):** Nomear ações pelo resultado esperado, sobretudo em decisões destrutivas.
- **UX-020 (R06):** Manter identificação compreensível dos campos durante o preenchimento.
- **UX-021 (R06):** Explicar erros e sua correção no contexto adequado.
- **UX-022 (R06):** Permitir colagem, correção e preenchimento assistido quando pertinentes ao campo.
- **UX-023 (R06):** Revisar a correspondência entre título, ícone, rótulo, ação e consequência.
- **UX-024 (R06):** Explicar confirmação, gravação e etapas posteriores antes de concluir alterações relevantes.

## R07 Hierarquia e composição

- **UX-025 (R07):** Definir informação principal, apoio e ação pela tarefa.
- **UX-026 (R07):** Usar espaçamento para agrupar elementos relacionados e separar grupos distintos.
- **UX-028 (R07):** Preservar proporção de imagens e leitura de texto sobre mídia.
- **UX-029 (R07):** Relacionar raios, bordas e distâncias nos elementos aninhados.
- **UX-055 (R07):** Justificar direção estética por tarefa, conteúdo, marca e contexto; avaliar conteúdo real para evitar composição genérica.

- **UX-057 (R07):** Avaliar as vinte leis de UX em relação ao escopo e registrar aplicação, verificação pendente, não pertinência justificada ou conflito, respeitando requisitos obrigatórios e limites de cada princípio.

## R08 Cores e temas

- **UX-031 (R08):** Definir cores por papéis semânticos e concentrar destaque nas prioridades.
- **UX-032 (R08):** Avaliar temas claro e escuro conforme seu uso real, incluindo estados.
- **UX-033 (R08):** Verificar contraste nas combinações efetivamente utilizadas.

## R09 Tipografia e conteúdo

- **UX-027 (R09):** Aplicar escalas coerentes de tamanho, entrelinha, peso, medidas e intervalos.
- **UX-030 (R09):** Verificar conteúdo real, textos longos, idiomas e ampliação nas larguras pertinentes.

## R10 Acessibilidade e plataforma

- **UX-034 (R10):** Não depender apenas da cor para comunicar informação ou estado.
- **UX-035 (R10):** Definir nome, função, estado, teclado e foco dos controles pertinentes.
- **UX-036 (R10):** Distinguir unidades e critérios de plataforma; justificar área de interação e alternativas de gesto.
- **UX-042 (R10):** Manter foco e semântica pertinentes quando carregamento e outros estados coexistirem.

## R11 Movimento

- **UX-037 (R11):** Definir estado inicial, evento, transição e estado final.
- **UX-038 (R11):** Escolher duração e curva conforme distância, complexidade, frequência e plataforma.
- **UX-039 (R11):** Manter resposta compreensível sem depender de animação decorativa.
- **UX-040 (R11):** Prever redução de movimento e alternativas pertinentes.

- **UX-059 (R11):** Avaliar os dez detalhes de interação pertinentes ao escopo, explicitar interpretações ambíguas e vincular feedback, estados, foco, movimento reduzido e verificação à tarefa, sem impor efeitos decorativos nem prazo universal de 400 ms.

## R12 Dados, gráficos e prioridade

- **UX-043 (R12):** Escolher gráfico pela pergunta e oferecer distinção compreensível das séries.
- **UX-044 (R12):** Explicar regras de prioridade com dados e motivos.
- **UX-045 (R12):** Prever dados ausentes, antigos, incorretos e conflitantes.

## R13 Design system e implementação

- **UX-046 (R13):** Separar ações e informação conforme papéis e permissões.
- **UX-047 (R13):** Reutilizar arquitetura, componentes e tokens existentes quando atendem ao requisito.
- **UX-056 (R13):** Planejar e executar verificações proporcionais à mudança e registrar impacto sobre os comportamentos existentes.

## R14 Recursos, ferramentas e IA

- **UX-048 (R14):** Revisar saídas de IA e verificar comportamento; documentar testes não executados.
- **UX-054 (R14):** Selecionar ferramentas e assets pela necessidade, disponibilidade e licença; não presumir fornecedor ou acesso.

- **UX-060 (R14):** Ao selecionar ou integrar componentes externos, avaliar os princípios de bibliotecas pertinentes e verificar origem, licença, compatibilidade, contrato funcional, acesso e desempenho, distinguindo demonstração, uso em aplicação e redistribuição.

## R15 Entrega, portfólio e evidência

- **UX-052 (R15):** Relatar apenas verificações efetivamente realizadas e distinguir resultado observado, expectativa e pendência.
- **UX-053 (R15):** Entregar a ligação entre requisito, decisão, regra e critério de aceite, com limitações materiais explícitas.

- **UX-058 (R15):** Fazer a triagem dos métodos do acervo, aplicar os procedimentos pertinentes e vincular método, decisão, aceite e evidência, sem tratar exemplos, pontuações ou receitas como resultados ou normas universais.

## Qualidade visual e direção estética

Derivar a direção da tarefa, conteúdo, marca, público, densidade, plataforma e restrições do brief. Explicitar quais decisões são existentes e quais precisam ser propostas. Setor sozinho não determina estética.

Quando houver uma escolha relevante, comparar alternativas de hierarquia, tipografia, proporção, imagem e movimento pelo efeito sobre a tarefa. Justificar referências pelo mecanismo útil e adaptar ao produto. Não copiar identidade de outra aplicação.

Para evitar aparência genérica, trabalhar com conteúdo e volumes reais, hierarquia específica, estados completos e composição coerente com a marca. Personalizar com intenção; decoração aleatória, excesso de efeitos ou tipografia exótica não substituem clareza. Verificar densidade, quebras, alinhamento e consistência nos contextos pertinentes.

## Parâmetros e aplicação

Consultar [parâmetros de referência](parametros-referencia.md) quando a regra exigir valor técnico ou ponto de partida. Norma, orientação de plataforma e exemplo ajustável têm funções diferentes.

Registrar estado: não avaliada; aplicada e verificada; aplicada com verificação pendente; não aplicável com motivo; conflito explícito a resolver. Uma lista preenchida não é evidência de teste.
