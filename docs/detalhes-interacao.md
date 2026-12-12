# Dez detalhes de design e interação

Consultar ao projetar ou revisar feedback, cartões, ícones, transições, camadas, ações frequentes e latência. A avaliação de pertinência é obrigatória no escopo; usar todos os efeitos em toda tela não é. Manter a decisão ligada à tarefa, ao estado e à evidência. A fonte estruturada é [detalhes-interacao.json](../spec/detalhes-interacao.json).

## Relação com o conhecimento existente

Fitts, Hick e a referência de Doherty reutilizam LEI-01, LEI-02 e LEI-08 de [vinte leis](leis-ux.md). Não criam uma segunda norma nem um novo limite universal. Desfoque e uso frequente têm apenas títulos na imagem; suas interpretações são explicitadas, não tratadas como demonstração observada.

Para cada detalhe selecionado, registrar ID, requisito, gatilho, estado inicial, estado intermediário, estado final, recuperação, foco e semântica, alternativa com movimento reduzido quando pertinente, verificação executada ou pendente e justificativa. Um ajuste simples pode usar registro curto; não exige um formulário por efeito não utilizado.

## DET-01 - Pulsar para confirmar

**Quando:** Comando que precisa de reconhecimento perceptível.

**Obrigação:** Distinguir recebimento do comando de sucesso efetivo; usar pulso breve apenas se comunicar o estado correto.

**Acesso e alternativa:** Feedback textual ou semântico equivalente; respeitar movimento reduzido e não usar animação como única informação.

**Conferir:** Testar entrada, processamento, sucesso e erro separadamente, inclusive sem animação.

**Limite:** Não indicar sucesso antes da confirmação real; a tarefa não depende de animationend.

**Interpretação:** Descrição operacional; não fixa uma animação universal.

**Relações:** UX-009, UX-012, UX-037, UX-039, UX-040.

## DET-02 - Expandir o cartão

**Quando:** Detalhes relacionados que podem ser revelados mantendo contexto.

**Obrigação:** Definir gatilho, estado aberto, fechamento, escopo de ações e retorno; preservar contexto de leitura.

**Acesso e alternativa:** Usar controle nomeado com estado de expansão e relação programática quando pertinente; teclado e foco coerentes.

**Conferir:** Verificar abertura e fechamento por teclado e toque, reflow, retorno, textos longos e foco.

**Limite:** Expansão inline não exige prender o foco; se virar diálogo modal, aplicar o contrato modal correspondente.

**Interpretação:** O título não determina se o padrão original era inline ou modal.

**Relações:** UX-013, UX-017, UX-030, UX-035, UX-037.

## DET-03 - Ícone com desfoque

**Quando:** Proposta de brilho, sombra ou transição de ícone que precisa ter seu objetivo definido.

**Obrigação:** Explicitar se o desfoque é camada decorativa ou transição, manter o símbolo principal reconhecível e preservar significado do estado.

**Acesso e alternativa:** Manter nome acessível e pistas suficientes; decoração não cria informação indispensável nem interfere no acionamento.

**Conferir:** Comparar com e sem efeito, em temas e fundos pertinentes, com teclado e movimento reduzido.

**Limite:** O título isolado não identifica a técnica original. Registrar a interpretação escolhida; não apresentar uma delas como fato observado.

**Interpretação:** Ambíguo na imagem: pode ser brilho ou sombra desfocada ou uma transição; procedimento exige escolha explícita.

**Relações:** UX-023, UX-033, UX-035, UX-039, UX-040.

## DET-04 - Efeito elástico

**Quando:** Transição com comportamento de mola que ajude a compreender resposta ou posicionamento.

**Obrigação:** Usar oscilação controlada somente se servir à interação; permitir novo comando e não atrasar disponibilidade da ação.

**Acesso e alternativa:** Substituir movimento não essencial na preferência por movimento reduzido, mantendo foco, conteúdo e estado.

**Conferir:** Conferir repetição rápida, interrupção, uso recorrente e alternativa sem oscilação.

**Limite:** Não impor mola em toda ação nem amplitudes e durações fixas; evitar movimento que cause desconforto ou confusão.

**Interpretação:** Padrão de movimento possível, não obrigação estética.

**Relações:** UX-037, UX-038, UX-039, UX-040.

## DET-05 - Revelar com máscara

**Quando:** Revelação por recorte que explique aparecimento ou ligação entre estados.

**Obrigação:** Definir conteúdo revelado, área de recorte, início e fim; garantir disponibilidade correta e alternativa estática.

**Acesso e alternativa:** Elementos ocultos indisponíveis não recebem foco ou acionamento indevido; estado visual, DOM e semântica permanecem coerentes.

**Conferir:** Testar teclado, recorte responsivo, interrupção, falha de animação e movimento reduzido.

**Limite:** Não esconder informação ou foco essenciais, atrasar a tarefa ou depender de evento de animação para concluir a operação.

**Interpretação:** Máscara é técnica de apresentação, não validação de estado.

**Relações:** UX-030, UX-035, UX-037, UX-039, UX-040, UX-042.

## DET-06 - Escurecer o fundo

**Quando:** Camada em destaque que precisa comunicar sua relação com o restante da interface.

**Obrigação:** Definir primeiro se a camada é modal ou não modal; ajustar fundo e interatividade ao contrato escolhido.

**Acesso e alternativa:** Em modal, levar e conter foco no diálogo, tornar o fundo inerte e prever saída e retorno pertinentes; em camada não modal, não prender foco indevidamente.

**Conferir:** Conferir teclado, leitor de tela, saída prevista, retorno ao acionador e ausência de clique através da camada.

**Limite:** Backdrop sozinho não implementa um modal; clique fora e Escape dependem do contrato, sem criar uma situação sem saída.

**Interpretação:** O escurecimento pode acompanhar diferentes componentes; não presume modalidade.

**Relações:** UX-011, UX-035, UX-041, UX-042.

## DET-07 - Uso frequente

**Quando:** Ações repetidas ou tarefas recorrentes identificadas no levantamento.

**Obrigação:** Priorizar acesso a ações frequentes com evidência ou hipótese explícita; considerar atalhos e manter posição previsível.

**Acesso e alternativa:** Não esconder ações raras críticas, rótulos essenciais ou caminhos para quem não usa atalhos; comunicar atalhos quando oferecidos.

**Conferir:** Avaliar primeiro uso, uso recorrente, retorno após intervalo, estabilidade e ações de alto impacto.

**Limite:** Não reorganizar controles silenciosamente nem inferir competência apenas por contagem de uso.

**Interpretação:** Interpretação provável: facilitar tarefas frequentes; não comprova o exemplo original.

**Relações:** UX-014, UX-023, UX-044, UX-047.

## DET-08 - Lei de Fitts

**Quando:** Dimensionamento e posicionamento de alvos.

**Obrigação:** Aplicar LEI-01 às áreas realmente acionáveis, distância e separação de ações, conforme tarefa e plataforma.

**Acesso e alternativa:** Conferir alternativas de teclado e critérios de alvo aplicáveis com suas unidades.

**Conferir:** Inspecionar área de clique, toque, espaçamento e precisão no dispositivo pertinente.

**Limite:** Reutilizar LEI-01; não duplicar regra nem impor medida normativa sem fonte ou contexto.

**Interpretação:** Já integra o catálogo das vinte leis.

**Relações:** UX-035, UX-036, UX-057, LEI-01.

## DET-09 - Lei de Hick

**Quando:** Escolha entre alternativas e organização de opções.

**Obrigação:** Aplicar LEI-02 para organizar escolhas por tarefa com rótulos compreensíveis e revelação progressiva quando útil.

**Acesso e alternativa:** Preservar descoberta e acesso às alternativas necessárias; não esconder opções essenciais para reduzir contagem.

**Conferir:** Avaliar compreensão, erros, descoberta e esforço de decisão, sem reduzir a análise ao número de cliques.

**Limite:** Reutilizar LEI-02; menos opções visíveis não garante tarefa mais simples.

**Interpretação:** Já integra o catálogo das vinte leis.

**Relações:** UX-014, UX-017, UX-057, LEI-02.

## DET-10 - Referência de 400 ms

**Quando:** Latência entre comando, feedback e conclusão.

**Obrigação:** Aplicar LEI-08; registrar separadamente tempo até reconhecimento perceptível e tempo até conclusão real, em condições de medição definidas.

**Acesso e alternativa:** Manter processamento, sucesso e falha compreensíveis sem exigir animação nem sinal visual isolado.

**Conferir:** Medir entrada até feedback e até conclusão com ambiente, rede e volume pertinentes; verificar espera, erro e nova tentativa.

**Limite:** 400 ms é referência histórica contextual, não SLA universal, duração obrigatória de animação ou autorização para simular sucesso.

**Interpretação:** O título da imagem diz limite; a skill preserva a interpretação contextual já definida em LEI-08.

**Relações:** UX-008, UX-009, UX-012, UX-057, LEI-08.

## Exemplo fictício de decisão

Em um cartão com detalhes inline, usar um botão nomeado para expandir, manter o foco nesse controle e informar seu estado. Fechar não deve apagar o rascunho nem perder a posição necessária. Se a solução escolhida for um diálogo modal, aplicar seu contrato de foco e fundo inerte. Não prender o foco em uma expansão inline apenas porque há uma animação.

No envio de uma alteração, o pulso pode reconhecer o toque. O estado de sucesso aparece somente após confirmação real; em falha, preservar o valor e explicar a recuperação. Com movimento reduzido, manter o mesmo contrato usando feedback sem movimento não essencial. Este exemplo é especificação; não demonstra teste de interface real.

## Referências de implementação para consulta

- [WAI-ARIA APG: diálogo modal](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
- [WAI-ARIA APG: disclosure](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/)
- [Parâmetros da skill e movimento reduzido](parametros-referencia.md)
- [Métodos de microinteração e engenharia](metodos-acervo.md)
