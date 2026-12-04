# Lista vazia e filtro sem resultados

**Caso fictício e ilustrativo.** Especificação ilustrativa; nenhuma implementação, medição ou avaliação com usuários foi executada.

## Brief e profundidade

Cenário fictício: um produto conhecido lista registros. O serviço distingue coleção total vazia, resultado filtrado vazio e falha de consulta. O papel pode criar registros, mas limpar filtro não altera dados.

Nível: Incremental. Nova jornada no contexto de um produto conhecido. Reutilizar a identificação e restrições já fornecidas no cenário; esclarecer dados, estados e aceite.

## Trecho da entrevista

**Responsável fictício:** Se não tiver nada, deixe uma mensagem boa.

**Skill:** Não ter nada significa que a coleção nunca recebeu registros ou que a busca não encontrou os registros existentes? Qual ação ajuda em cada situação?

**Responsável fictício:** Na coleção vazia, começar um cadastro; na busca vazia, ajustar ou limpar os filtros.

**Responsável fictício:** O botão limpar deve excluir tudo, mas nenhuma ação dessa tela pode apagar registros.

**Skill:** Excluir registros e proibir exclusão são comportamentos incompatíveis. Limpar aqui deve remover apenas filtros?

**Responsável fictício:** Isso. Limpar filtros só muda a consulta, nunca exclui dados.

## Decisão

DEC-01: distinguir coleção vazia, filtro sem resultado e erro por estados explícitos do serviço. Criar inicia cadastro separado; limpar filtros altera somente os parâmetros da consulta. Nunca converter falha em estado vazio.

## Requisitos completos

```json
[
  {
    "id": "REQ-001",
    "tipo": "funcional",
    "enunciado": "Distinguir coleção vazia, consulta filtrada sem resultado e falha",
    "papel": "Operador",
    "necessidade": "Oferecer explicação e ação adequadas",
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
      "coleção vazia",
      "filtro sem resultado",
      "falha"
    ],
    "dependencias": [
      "Contrato de serviço ainda a validar"
    ],
    "aceite": [
      {
        "contexto": "Coleção confirmada vazia e pessoa autorizada a criar",
        "acao": "Abrir lista",
        "resultado": "Mensagem de primeiro cadastro e ação Criar registro",
        "metodo": "Executar o cenário em protótipo ou implementação e observar dados, conteúdo e foco",
        "estadoDaVerificacao": "planejada",
        "evidencia": null
      },
      {
        "contexto": "Filtro ativo sem correspondência",
        "acao": "Consultar",
        "resultado": "Mensagem identifica ausência de correspondência e oferece ajustar ou limpar filtros",
        "metodo": "Executar o cenário em protótipo ou implementação e observar dados, conteúdo e foco",
        "estadoDaVerificacao": "planejada",
        "evidencia": null
      },
      {
        "contexto": "Serviço falha",
        "acao": "Consultar",
        "resultado": "Mensagem de erro e nova tentativa, sem declarar coleção vazia",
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
      "UX-007",
      "UX-019",
      "UX-021"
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
    "enunciado": "Limpar filtros sem excluir registros e restaurar a consulta inicial",
    "papel": "Operador",
    "necessidade": "Recuperar a lista sem ação destrutiva",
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
      "filtrado",
      "atualizando",
      "lista",
      "falha"
    ],
    "dependencias": [
      "Contrato de serviço ainda a validar"
    ],
    "aceite": [
      {
        "contexto": "Filtro ativo sem resultado",
        "acao": "Acionar Limpar filtros",
        "resultado": "Parâmetros voltam ao padrão definido e nenhum registro é excluído",
        "metodo": "Executar o cenário em protótipo ou implementação e observar dados, conteúdo e foco",
        "estadoDaVerificacao": "planejada",
        "evidencia": null
      },
      {
        "contexto": "Filtro não tem resultado e nova consulta falha",
        "acao": "Limpar filtros",
        "resultado": "Erro é informado e pode haver nova tentativa; nenhum dado é apagado",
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
      "UX-013",
      "UX-019",
      "UX-024",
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
- **tarefa:** Entender ausência de conteúdo
- **gatilho:** Abrir a lista
- **estado inicial:** Consulta ainda não concluída
- **dados e origem:** Resposta fictícia com estado e total da coleção
- **regra de negócio:** Estado vazio exige confirmação; erro não é vazio
- **controle:** Criar registro ou ajustar consulta conforme estado
- **persistência:** Consulta não altera registros; cadastro tem fluxo separado
- **estado intermediário:** Carregamento
- **sucesso:** Explicação corresponde à ausência identificada
- **erro e recuperação:** Falha tem mensagem e nova tentativa
- **permissão:** Criar só aparece como ação permitida ao papel
- **foco e anúncio pertinentes:** Estado apresentado em conteúdo textual; mudanças assíncronas anunciadas quando necessárias
- **retorno e contexto:** Preservar filtros existentes
- **layout e conteúdo:** Título, explicação e ação associados ao estado
- **regra de aprendizado:** UX-007 (R03), UX-019 (R06), UX-021 (R06)
- **critério de aceite:** REQ-001, aceites 1 a 3
- **verificação:** Planejada; sem serviço ou UI executados

### Interação 2

- **papel:** Operador
- **tarefa:** Restaurar a lista
- **gatilho:** Acionar Limpar filtros
- **estado inicial:** Filtro sem correspondência
- **dados e origem:** Parâmetros de consulta do projeto
- **regra de negócio:** Limpar altera consulta; não exclui registros
- **controle:** Botão Limpar filtros
- **persistência:** Somente parâmetros da consulta
- **estado intermediário:** Nova consulta em andamento
- **sucesso:** Lista padrão ou coleção vazia confirmada
- **erro e recuperação:** Erro de consulta com nova tentativa; nunca afirmar exclusão
- **permissão:** Permissão de consulta permanece
- **foco e anúncio pertinentes:** Manter foco em controle persistente ou no resumo definido se o controle desaparecer; verificar percurso de teclado
- **retorno e contexto:** Documentar filtros removidos e preservar contexto que não depende deles
- **layout e conteúdo:** Ação textual específica e estado atualizado
- **regra de aprendizado:** UX-013 (R04), UX-019 (R06), UX-024 (R06)
- **critério de aceite:** REQ-002, aceites 1 e 2
- **verificação:** Planejada; contrato de foco precisa de avaliação na implementação

## Regras aplicadas e cobertura final

```json
{
  "regrasAplicadas": [
    {
      "id": "UX-007",
      "familia": "R03",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    },
    {
      "id": "UX-013",
      "familia": "R04",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    },
    {
      "id": "UX-019",
      "familia": "R06",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    },
    {
      "id": "UX-021",
      "familia": "R06",
      "estado": "aplicada com verificação pendente",
      "justificativa": "Aplicada à especificação fictícia; comportamento depende de protótipo ou implementação.",
      "evidenciaDeExecucao": null
    },
    {
      "id": "UX-024",
      "familia": "R06",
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
        "UX-007",
        "UX-019",
        "UX-021"
      ],
      "aceites": [
        "REQ-001-AC-1",
        "REQ-001-AC-2",
        "REQ-001-AC-3"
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
        "UX-013",
        "UX-019",
        "UX-024",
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
