# Fila com prioridade e dado antigo

**Caso fictício e ilustrativo.** Especificação ilustrativa; nenhuma implementação, medição ou avaliação com usuários foi executada.

## Brief e profundidade

Cenário fictício B2B: um produto existente precisa de uma fila para operadores. O serviço expõe tarefas, ordem confirmada, motivo e validade do dado como atual, antigo ou desconhecido. Esses campos são premissas ilustrativas, não APIs existentes verificadas.

Nível: Incremental. Nova jornada no contexto de um produto conhecido. Reutilizar a identificação e restrições já fornecidas no cenário; esclarecer dados, estados e aceite.

## Trecho da entrevista

**Responsável fictício:** Quero uma fila rápida e clara.

**Skill:** Conte um cenário: qual decisão o operador precisa tomar e como saberá que fez a escolha adequada?

**Responsável fictício:** Ele deve localizar a próxima tarefa entre as atribuídas e entender o motivo da ordem.

**Responsável fictício:** Mesmo se os dados estiverem antigos, mostre a prioridade como confirmada. Não podemos orientar uma decisão com dado não confirmado.

**Skill:** Esses pedidos entram em conflito: apresentar prioridade confirmada com dado antigo contraria a exigência de decisão confirmada. Podemos separar ordem confirmada de indicação indisponível?

**Responsável fictício:** Sim. Ordene os dados atuais pela prioridade confirmada; identifique os antigos sem inventar posição de urgência e ofereça atualizar.

## Decisão

DEC-01: apresentar ordem e motivo confirmados para dados atuais. Em dados antigos ou desconhecidos, informar validade, preservar a tarefa visível e oferecer atualização; não deduzir urgência pela cor ou pelo tempo local.

## Requisitos completos

```json
[
  {
    "id": "REQ-001",
    "tipo": "funcional",
    "enunciado": "Exibir a ordem e o motivo fornecidos para tarefas com dados atuais",
    "papel": "Operador",
    "necessidade": "Escolher a próxima tarefa compreendendo sua prioridade",
    "origem": {
      "tipo": "resposta",
      "referencia": "Entrevista fictícia deste caso",
      "data": "2026-12-03"
    },
    "estado": "esclarecido",
    "prioridade": {
      "classe": "essencial",
      "motivo": "Necessário à jornada central do cenário fictício"
    },
    "condicoes": [
      "Pessoa autenticada e autorizada"
    ],
    "dados": [
      "Contrato de dados fictício descrito no brief"
    ],
    "permissoes": [
      "consulta permitida"
    ],
    "estadosAplicaveis": [
      "carregamento",
      "atual",
      "falha"
    ],
    "dependencias": [
      "Contrato de serviço ainda a validar"
    ],
    "aceite": [
      {
        "contexto": "Tarefas atuais com ordem e motivo recebidos",
        "acao": "Abrir a fila",
        "resultado": "Ordem corresponde ao serviço e o motivo é apresentado junto da tarefa",
        "metodo": "Executar o cenário em protótipo ou implementação e observar dados, conteúdo e foco",
        "estadoDaVerificacao": "planejada",
        "evidencia": null
      }
    ],
    "medida": {
      "linhaDeBase": null,
      "meta": null,
      "contexto": "Ainda sem investigação de uso real",
      "metodo": "A definir com o projeto",
      "responsavel": null
    },
    "regrasRelacionadas": [
      "UX-044",
      "UX-045",
      "UX-025"
    ],
    "decisoesRelacionadas": [
      "DEC-01"
    ],
    "pendencias": [
      "Implementação e avaliação ainda não realizadas"
    ],
    "impactoDeMudanca": [
      "Conteúdo, estados e testes da jornada"
    ]
  },
  {
    "id": "REQ-002",
    "tipo": "funcional",
    "enunciado": "Distinguir dado antigo ou desconhecido e permitir atualização sem perder contexto",
    "papel": "Operador",
    "necessidade": "Não apresentar prioridade não confirmada como fato",
    "origem": {
      "tipo": "resposta",
      "referencia": "Entrevista fictícia deste caso",
      "data": "2026-12-03"
    },
    "estado": "esclarecido",
    "prioridade": {
      "classe": "essencial",
      "motivo": "Necessário à jornada central do cenário fictício"
    },
    "condicoes": [
      "Pessoa autenticada e autorizada"
    ],
    "dados": [
      "Contrato de dados fictício descrito no brief"
    ],
    "permissoes": [
      "consulta permitida"
    ],
    "estadosAplicaveis": [
      "antigo",
      "desconhecido",
      "atualizando",
      "falha",
      "atual"
    ],
    "dependencias": [
      "Contrato de serviço ainda a validar"
    ],
    "aceite": [
      {
        "contexto": "Tarefa com validade antiga ou desconhecida",
        "acao": "Consultar a fila",
        "resultado": "Há aviso textual de validade e nenhuma urgência é fabricada",
        "metodo": "Executar o cenário em protótipo ou implementação e observar dados, conteúdo e foco",
        "estadoDaVerificacao": "planejada",
        "evidencia": null
      },
      {
        "contexto": "Busca e posição ativas, atualização falha",
        "acao": "Atualizar",
        "resultado": "A consulta e os itens permanecem, há mensagem de erro e nova tentativa",
        "metodo": "Executar o cenário em protótipo ou implementação e observar dados, conteúdo e foco",
        "estadoDaVerificacao": "planejada",
        "evidencia": null
      }
    ],
    "medida": {
      "linhaDeBase": null,
      "meta": null,
      "contexto": "Ainda sem investigação de uso real",
      "metodo": "A definir com o projeto",
      "responsavel": null
    },
    "regrasRelacionadas": [
      "UX-045",
      "UX-013",
      "UX-042",
      "UX-052"
    ],
    "decisoesRelacionadas": [
      "DEC-01"
    ],
    "pendencias": [
      "Implementação e avaliação ainda não realizadas"
    ],
    "impactoDeMudanca": [
      "Conteúdo, estados e testes da jornada"
    ]
  }
]
```

## Matriz de interação

### Interação 1

- **papel:** Operador
- **tarefa:** Escolher próxima tarefa
- **gatilho:** Abrir fila
- **estado inicial:** Pessoa autorizada; tarefas disponíveis
- **dados e origem:** Serviço fictício: ordem, motivo e validade
- **regra de negócio:** Só apresentar como confirmada a prioridade com dado atual
- **controle:** Lista ordenada com motivo textual
- **persistência:** Consulta; não grava prioridade
- **estado intermediário:** Carregamento sem estrutura de prioridade inventada
- **sucesso:** Fila com ordem recebida e motivo
- **erro e recuperação:** Falha informa o problema e oferece tentar novamente
- **permissão:** Somente tarefas atribuídas autorizadas
- **foco e anúncio pertinentes:** Ordem de teclado compreensível; estado de carregamento anunciado conforme necessidade
- **retorno e contexto:** Preservar busca e posição ao retornar do detalhe
- **layout e conteúdo:** Lista densa com nome, motivo, validade e ação
- **regra de aprendizado:** UX-025 (R07), UX-044 (R12), UX-045 (R12)
- **critério de aceite:** REQ-001, aceite 1
- **verificação:** Planejada; protótipo e serviço não executados

### Interação 2

- **papel:** Operador
- **tarefa:** Atualizar dado antigo
- **gatilho:** Acionar atualizar
- **estado inicial:** Tarefa com aviso e busca ativa
- **dados e origem:** Resposta do serviço e estado de validade
- **regra de negócio:** Não fabricar prioridade antes de confirmar atualização
- **controle:** Botão Atualizar
- **persistência:** Consulta; dado definitivo vem do serviço
- **estado intermediário:** Atualizando; impedir repetição simultânea sem remover foco necessário
- **sucesso:** Substituir pelo dado recebido e sinalizar o resultado
- **erro e recuperação:** Preservar dado e consulta; aviso e nova tentativa
- **permissão:** Mesma permissão de consulta
- **foco e anúncio pertinentes:** Manter foco em controle persistente e comunicar conclusão/falha sem interrupção repetitiva
- **retorno e contexto:** Preservar filtros e referência visual; revisar posição se a ordem mudar explicitamente
- **layout e conteúdo:** Aviso junto da tarefa; ação rotulada
- **regra de aprendizado:** UX-013 (R04), UX-042 (R10), UX-045 (R12)
- **critério de aceite:** REQ-002, aceites 1 e 2
- **verificação:** Planejada; sem teste de interface

## Regras aplicadas e cobertura final

```json
{
  "regrasAplicadas": [
    {
      "id": "UX-013",
      "familia": "R04",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    },
    {
      "id": "UX-025",
      "familia": "R07",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    },
    {
      "id": "UX-042",
      "familia": "R10",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    },
    {
      "id": "UX-044",
      "familia": "R12",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    },
    {
      "id": "UX-045",
      "familia": "R12",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    },
    {
      "id": "UX-052",
      "familia": "R15",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    }
  ],
  "coberturaFinal": [
    {
      "requisito": "REQ-001",
      "decisao": "DEC-01",
      "regras": [
        "UX-044",
        "UX-045",
        "UX-025"
      ],
      "aceites": [
        "REQ-001-AC-1"
      ],
      "estado": "especificado; verificação planejada",
      "resultadoObservado": null,
      "pendencias": [
        "PEN-01",
        "PEN-02"
      ]
    },
    {
      "requisito": "REQ-002",
      "decisao": "DEC-01",
      "regras": [
        "UX-045",
        "UX-013",
        "UX-042",
        "UX-052"
      ],
      "aceites": [
        "REQ-002-AC-1",
        "REQ-002-AC-2"
      ],
      "estado": "especificado; verificação planejada",
      "resultadoObservado": null,
      "pendencias": [
        "PEN-01",
        "PEN-02"
      ]
    }
  ],
  "pendencias": [
    {
      "id": "PEN-01",
      "descricao": "Validar o contrato do serviço, permissões e fluxo de foco na implementação",
      "impacto": "Pode alterar dados, estados ou percurso de teclado",
      "bloqueia": "Verificação funcional; não bloqueia esta demonstração fictícia",
      "responsavel": "Equipe do projeto fictício"
    },
    {
      "id": "PEN-02",
      "descricao": "Obter contexto e participantes para avaliação das tarefas",
      "impacto": "Não há evidência de compreensão ou desempenho",
      "bloqueia": "Alegações de sucesso com usuários",
      "responsavel": "A definir no projeto"
    }
  ]
}
```

## Entrega e limite

A entrega deste caso é o contrato de comportamento e seu plano de verificação. Não há tela funcionando nem teste executado. Campos de medida permanecem sem valores até haver dados. O arquivo JSON correspondente permite consultar os mesmos registros de forma estruturada.
