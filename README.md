# UI | UX - Leonardo Costa

Skill de UX, UI e engenharia de front-end com levantamento obrigatório de requisitos, regras contextualizadas e verificação rastreável.

**Versão 0.2.0-especificacao.** O pacote contém o ponto de entrada Agent Skills, contratos, regras, parâmetros e exemplos fictícios. Validação estrutural e avaliação do comportamento da IA são atividades diferentes; compatibilidade entre plataformas só é declarada após teste no ambiente.

## Usar

O ponto de entrada é [SKILL.md](SKILL.md). Instale ou copie o pacote completo em uma pasta chamada `ui-ux-leonardo-costa` no diretório de skills aceito pelo agente. O nome público do repositório continua UI-UX-Leonardo-Costa. A pasta de instalação deve corresponder ao campo name.

O núcleo não exige biblioteca externa nem rede. Quando houver Python, o validador e os testes usam apenas a biblioteca padrão. Sem execução, a skill ainda orienta entrevista e especificação, mas deve declarar verificações não realizadas.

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
