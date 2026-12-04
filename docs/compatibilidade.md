# Compatibilidade e capacidades

O produto terá um núcleo comum de instruções e regras e pacotes adaptados a cada ambiente. A compatibilidade permanece um objetivo até a validação dos pacotes.

## Capacidades

- Texto: entrevista, requisitos, decisões, especificações e código em texto.
- Arquivos: consulta seletiva e retomada dos registros disponíveis.
- Execução: busca, transformações e testes permitidos pelo ambiente.
- Imagem: revisão do que está visível, sem presumir funcionamento.
- Navegador: verificação de fluxos quando houver ferramenta disponível.
- Integrações: operações opcionais quando autorizadas e necessárias.

## Distribuição prevista

ChatGPT, Claude, Codex e outros agentes de desenvolvimento terão adaptações de carregamento e ferramentas. Uma edição compacta em texto atenderá ambientes sem instalação de skills.

Não presumir terminal, rede, runtime, conector ou fornecedor específico. Declarar o que foi possível executar e o que ficou pendente. O pacote só será anunciado como compatível após verificação no ambiente correspondente.

## Empacotamento e verificação da versão 0.2.0

O pacote padrão tem SKILL.md e arquivos relativos. A pasta instalada deve chamar-se `ui-ux-leonardo-costa`; o título público permanece inalterado. O ZIP de distribuição usa essa pasta na raiz. Um arquivo de entrada válido não garante suporte nativo em todo produto.

Validar carregamento e seleção no ambiente alvo, incluindo um pedido de UI e um pedido fora do escopo, retomada de contexto e ausência de terminal. Esses testes comportamentais permanecem planejados. Não declarar integração nativa com ChatGPT apenas por existir um ZIP Agent Skills.
