# UI | UX - Leonardo Costa

Skill de UX, UI e engenharia de front-end com levantamento obrigatório de requisitos, regras contextualizadas e verificação rastreável.

**Versão 0.3.1-especificacao.** O pacote contém o ponto de entrada Agent Skills, contratos, regras, parâmetros e exemplos fictícios. Validação estrutural e avaliação do comportamento da IA são atividades diferentes; compatibilidade entre plataformas só é declarada após teste no ambiente.

## Usar

O ponto de entrada é [SKILL.md](SKILL.md). Instale ou copie o pacote completo em uma pasta chamada `ui-ux-leonardo-costa` no diretório de skills aceito pelo agente. O nome público do repositório continua UI-UX-Leonardo-Costa. A pasta de instalação deve corresponder ao campo name.

O núcleo não exige biblioteca externa nem rede. Quando houver Python, o validador e os testes usam apenas a biblioteca padrão. Sem execução, a skill ainda orienta entrevista e especificação, mas deve declarar verificações não realizadas.

## Conhecimento incorporado

A versão inclui avaliação obrigatória de 20 leis de UX, 24 procedimentos e biblioteca consultável com 66 métodos e 358 referências complementares. As 56 regras anteriores são preservadas e acrescidas de UX-057 e UX-058. O acervo textual é carregado por necessidade; não exige instalação global ou rede. Livros citados pela biblioteca não foram lidos integralmente por esta incorporação.

- [Vinte leis](docs/leis-ux.md)
- [Métodos e procedimentos](docs/metodos-acervo.md)
- [Avisos e licença do acervo](THIRD-PARTY-NOTICES.md)

## Documentação

- [Visão e profundidade](docs/visao-produto.md)
- [Entrevista](docs/entrevista.md)
- [Regras e famílias](docs/regras-design.md)
- [Parâmetros](docs/parametros-referencia.md)
- [Glossário](docs/glossario.md)
- [Engenharia](docs/engenharia-front-end.md)
- [Pesquisa de experiência](docs/pesquisa-experiencia.md)
- [Compatibilidade](docs/compatibilidade.md)
- [Contrato operacional](spec/contrato-operacional.json)
- [Critérios de qualidade](spec/criterios-qualidade.json)
- [Caso fictício de fila](exemplos/fila-prioridade.md)
- [Caso fictício de lista](exemplos/lista-vazia.md)
- [Plano de desenvolvimento](ROADMAP.md)

## Verificar o pacote

```text
python scripts/validar_skill.py
python -m unittest discover -s tests
```

Os comandos verificam estrutura e contratos. Não certificam UX, acessibilidade de uma implementação ou desempenho de um agente.

Responsável pelo produto: **Leonardo Costa**.

## Detalhes de interação da versão 0.3.1

Dez detalhes operacionais em [guia de interação](docs/detalhes-interacao.md), com UX-059, condições, acesso, verificação e limites. Fitts, Hick e Doherty reutilizam as leis existentes. O catálogo agora contém 59 regras UX; os 24 procedimentos e o acervo anterior permanecem disponíveis.
