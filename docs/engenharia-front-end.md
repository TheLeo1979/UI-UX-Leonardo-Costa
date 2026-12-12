# Engenharia de front-end

## Requisitos e arquitetura

Identificar requisitos, contexto tecnológico, contratos de dados e componentes existentes. Separar responsabilidades entre apresentação, estado, integração, validação e regras de negócio. Aplicar coesão, baixo acoplamento, composição e abstrações justificadas.

## Contrato da interação

Definir entrada, condição de execução, permissão, persistência, estado intermediário, resultado, falha, recuperação, conteúdo e acessibilidade. Relacionar o contrato ao requisito e seu aceite.

## Construção incremental

Implementar partes pequenas e verificáveis. Limitar alterações ao escopo. Reutilizar componentes e tokens; evitar duplicação sem justificativa. Não impor um framework universal. Documentar dependências e decisões que afetem manutenção.

## Qualidade

Escolher verificações conforme o comportamento e o risco: regras e transformações, integração, jornadas críticas, responsividade, apresentação, acessibilidade e desempenho. Identificar os dados, ambiente e método usados. Revisão visual, teste automatizado e avaliação com pessoas demonstram aspectos diferentes.

## Entrega e evolução

Conferir critérios de aceite, registrar limitações e orientar configuração e manutenção. Identificar impactos de mudanças sobre requisitos, contratos e testes. Não declarar segurança, compatibilidade ou resultado sem verificação correspondente.

## Disciplina de engenharia aplicada

Aplicar PROC-19 a PROC-24 de [métodos](metodos-acervo.md) quando pertinentes. Registrar decisões difíceis de reverter e fronteiras justificadas; caracterizar comportamento relevante antes de refatorar, mudar em passos pequenos e verificar regressão. Não descartar alterações preexistentes. Em migração de contrato, considerar expandir, migrar e remover somente depois da transição. Medir antes de otimizar; tratar falha parcial, expiração, cancelamento e resposta fora de ordem no contrato da interação. Não impor DDD, camadas ou framework universal a uma alteração pontual.

## Componentes de bibliotecas

Ao integrar componentes externos, aplicar os princípios pertinentes de [bibliotecas](bibliotecas-componentes.md). Conferir payload instalável, versões, dependências mínimas, hidratação, foco, estados, identidade de itens, limpeza de efeitos e permissões de uso. Distinguir ilustração de função implementada.
