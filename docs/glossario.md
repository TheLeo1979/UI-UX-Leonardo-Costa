# Glossário operacional

## papel

Tipo de pessoa que executa a tarefa e suas responsabilidades.

## tarefa

Resultado de uso que a pessoa busca obter.

## gatilho

Evento que inicia a interação.

## estado inicial

Condição da interface e dos dados antes do evento.

## dados e origem

Informações consumidas ou alteradas e o serviço, documento ou entrada que as fornece.

## regra de negócio

Condição do produto que determina resultado, validação, ordenação ou permissão.

## controle

Elemento de interação e seu comportamento, não apenas a aparência.

## persistência

Quando e onde a mudança fica gravada, com confirmação e limites conhecidos.

## estado intermediário

Condição durante a operação, como espera ou confirmação pendente.

## sucesso

Resultado observável da operação concluída.

## erro e recuperação

Falha prevista, informação ao usuário e caminho de correção, cancelamento ou nova tentativa.

## permissão

Quem pode executar a ação e como o sistema comunica ausência ou mudança de autorização.

## foco e anúncio pertinentes

Destino e visibilidade do foco e informação acessível necessária para compreender o resultado.

## retorno e contexto

Filtros, seleção, posição e valores que devem ser preservados ao voltar.

## layout e conteúdo

Composição, texto e adaptação necessários ao comportamento.

## regra de aprendizado

Nome histórico do campo que registra IDs UX e suas famílias R aplicados à interação. Exemplo: UX-013 (R04). Não se refere à origem externa do produto. Não aplicável só para registros sem decisão de interface, com motivo; interações centrais devem apontar regras pertinentes.

## critério de aceite

Condição observável e método que permitem avaliar se o requisito foi atendido.

## verificação

Procedimento, estado de execução, resultado e evidência; planejamento não equivale a teste executado.

## hipótese

Afirmação ainda sem confirmação suficiente para orientar uma decisão como fato.

## evidência

Registro identificável de resposta, documento, código, observação ou medição, com limite de interpretação.

## pendência material

Informação ausente que pode alterar escopo, dados, permissões, jornada, risco ou aceite.

## contradição

Afirmações ou requisitos que exigem comportamentos incompatíveis sem uma decisão adicional.

## não aplicável

Aspecto sem ocorrência no escopo, acompanhado de justificativa; não significa desconhecido.

## nível

Classificação Pontual, Incremental ou Produto que define cobertura e aprofundamento.

## marco de prontidão

Critério de suficiência para a etapa pertinente; não é autorização automática para ações externas.

## jornada

Sequência de tarefas, estados e decisões para atingir um objetivo.

## jornada central

Jornada necessária ao objetivo prioritário do escopo escolhido.

## critério técnico

Obrigação ou orientação cujo contexto e fundamento podem ser identificados.

## parâmetro de exemplo

Ponto de partida ajustável, sem força normativa por si só.

## token

Nome reutilizável de uma decisão visual ou de interação, com valor definido pelo sistema.

## design system

Conjunto mantido de decisões, componentes, tokens e orientações do produto.

## stack

Tecnologias e versões efetivamente presentes ou escolhidas no projeto.

## incremento

Parte delimitada do produto com comportamento verificável.

## fonte normativa

Critério formal com identificação, nível e condições; não inclui qualquer preferência ou tutorial.

## família principal

Um único agrupamento R responsável por uma regra UX; relações adicionais não mudam sua identidade.

## relacao secundaria

Ligação complementar de uma regra a outra família ou regra, sem duplicação da obrigação.

## estado de curadoria

Proposta: ainda não revisada; revisada: coerência examinada; avaliada em caso: usada em avaliação declarada. Não prova validação com usuários.

## estado do requisito

Proposto: precisa de esclarecimento; esclarecido: comportamento definido; em conflito: há incompatibilidade; pendente: falta informação; substituído: foi sucedido por outro requisito.

## estado da regra

Não avaliada: aplicação ainda não decidida; aplicada e verificada: existe evidência; aplicada com verificação pendente: decisão especificada, checagem não feita; não aplicável com motivo: fora do contexto; conflito explícito a resolver: decisão incompatível ainda aberta.

## prioridade

Essencial: necessário ao escopo atual; posterior: planejado fora da entrega atual; fora do escopo: explicitamente excluído.

## estado da verificação

Planejada: método definido sem execução; executada: procedimento realizado com registro; não disponível: ambiente ou recurso ausente.

## origem do requisito

Resposta, documento, observação ou hipótese do projeto com referência identificável.

## medida

Linha de base é o valor observado antes; meta é o resultado desejado; contexto e método delimitam comparação; responsável identifica quem obtém ou esclarece o dado.

## matriz de cobertura

Ligação entre requisitos, decisões, regras, verificações e pendências.

## schemaRequisito e schemaRegraObrigatoria

Modelos de registro com exemplos de campos. Não são JSON Schema formais nem executam validação por si mesmos.

## anamnese

Entrevista de descoberta e levantamento de requisitos da aplicação, sem finalidade clínica.

## campos de rastreabilidade

regrasRelacionadas e decisoesRelacionadas são IDs; dependencias apontam requisitos ou integrações; impactoDeMudanca identifica itens afetados; parametrosDeExemplo aponta referência ou ajuste; excecao exige motivo e decisão; justificativa explica adequação ao requisito.

## relacoesSecundarias

IDs complementares R ou UX que ajudam a localizar relações, sem criar uma segunda família principal.

## Convenções dos modelos

Listas contêm referências ou valores do projeto. `null` significa valor ainda não definido; não é resultado zero. Expressões separadas por `|` nos modelos são opções de preenchimento, não um valor a copiar para um requisito real. Identificadores são únicos no projeto. Objetos de origem, aceite, medida e exceção devem ser preenchidos com registros concretos ou pendência explícita.
