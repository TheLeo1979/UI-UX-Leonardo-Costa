# Padrões de integração: compartilhamento, expansão, FAQ e tooltip

Usar como aprofundamento de [bibliotecas de componentes](bibliotecas-componentes.md), especialmente BIB-04 a BIB-08, BIB-12, BIB-13 e BIB-17. São orientações condicionais para decisões reais, não obrigação de utilizar esses componentes.

O ZIP VengeanceUI-main fornecido pelo usuário corresponde aos 841 arquivos do snapshot `d3a5e69ca63161f39dd0eae19146a5f686cad99b` já estudado, após normalização de quebras de linha. A comparação não identificou arquivos novos, ausentes ou alterados. Esta revisão aprofunda quatro implementações; não representa execução dos componentes ou certificação de acessibilidade.

## 1. Compartilhamento: distinguir pedido, abertura e entrega

**Observação estática:** ShareSheet disponibiliza callbacks ao copiar, abrir destinos e iniciar ações. A abertura de uma janela de rede social não comprova publicação ou entrega da mensagem.

**Aplicar:** definir eventos com significado preciso, como cópia concluída, destino aberto e pedido de compartilhamento. Só registrar envio confirmado quando existir confirmação verificável. Cancelamento e falta de suporte não devem virar sucesso.

**Conferir:** bloqueio de popup, compartilhamento cancelado, falha de permissão, retorno à aplicação e integração de métricas. Não chamar callback de abertura de prova de conversão. Relações: UX-009, UX-012, UX-052; BIB-08 e BIB-17.

## 2. Clipboard: sucesso depende da operação real

**Observação estática:** o exemplo aguarda a escrita na área de transferência e oferece feedback em caso de erro.

**Aplicar:** mostrar confirmação de cópia somente após resultado válido; manter caminho de recuperação quando o navegador negar permissão ou não suportar o recurso. Definir como a confirmação será percebida sem depender de ícone ou animação.

**Conferir:** permissão negada, ausência da API, repetição, conteúdo correto e retorno de foco. Um fallback presente no exemplo deve ser reavaliado no conjunto de navegadores do projeto. Relações: UX-021, UX-035, UX-039; BIB-08.

## 3. Link válido não equivale a link apropriado para compartilhar

**Observação estática:** ShareSheet valida protocolos HTTP/HTTPS, usa URL ilustrativa por padrão e gera QR localmente.

**Aplicar:** substituir placeholders e definir quais URLs podem ser divulgadas, incluindo validade, autorização e dados contidos no link. Não compartilhar automaticamente links privados ou URLs com credenciais por serem sintaticamente válidos. Não enviar conteúdo a terceiros para gerar QR sem necessidade e autorização.

**Conferir:** URL inválida, destino correto, expiração, permissões, tamanho do QR e falha de geração. O exemplo de QR não demonstra política de acesso do produto. Relações: UX-046, UX-048, UX-054; BIB-02 e BIB-17.

## 4. Camadas concorrentes devem preservar o estado global

**Observação estática:** ShareSheet contabiliza bloqueios de rolagem e guarda o valor anterior. ExpandableBentoGrid altera diretamente overflow para hidden ou auto.

**Aplicar:** coordenar sobreposições e restaurar o estado anterior quando a camada encerrar, sem liberar a rolagem necessária a outra camada ainda aberta. Limpar listeners e recursos ao desmontar. Reutilizar o mecanismo existente do projeto quando ele já resolve esse contrato.

**Conferir:** duas camadas, fechamento em ordens diferentes, navegação e desmontagem com camada aberta. Estas diferenças de código motivam investigação; não são falhas reproduzidas em execução nesta revisão. Relações: UX-012, UX-042, UX-047; BIB-05 e BIB-13.

## 5. Cartão que vira sobreposição precisa de contrato próprio

**Observação estática:** ExpandableBentoGrid usa backdrop, Escape, clique fora e superfície fixa. O acionador de cada cartão é uma div com onClick no trecho estudado.

**Aplicar:** decidir se a expansão é inline ou modal. Se modal, definir acionador operável, nome do diálogo, foco inicial, contenção pertinente, fundo inerte, fechamento e retorno. Se inline, preservar a interação de disclosure e não prender foco indevidamente. Um botão de fechar apenas com ícone precisa de nome acessível.

**Conferir:** abrir sem mouse, alcançar o conteúdo, fechar, retornar ao acionador e evitar foco ou clique em conteúdo indisponível. A animação compartilhada não implementa esses contratos por si só. Relações: UX-017, UX-035, UX-042; DET-02 e DET-06.

## 6. Identidade de animação deve resistir a títulos repetidos

**Observação estática:** o grid tem item.id, mas constrói vários layoutId a partir de título e um identificador do componente.

**Aplicar:** vincular a identidade compartilhada a identificadores estáveis e únicos dos dados. Texto exibido, tradução e posição não devem definir sozinhos a identidade da interação.

**Conferir:** títulos iguais, mudança de idioma, edição do título, filtro, remoção e reordenação. Examinar colisões possíveis antes de afirmar que o layout preserva corretamente cada item. Relações: UX-013, UX-018, UX-037; BIB-07.

## 7. FAQ: botão, estado e conteúdo precisam trabalhar juntos

**Observação estática:** FaqAccordion usa button e aria-expanded, mas também outline-none, chave por índice e classes transition-all no arquivo examinado.

**Aplicar:** manter foco visível, definir type do botão quando houver risco de submissão de formulário e usar identidade estável em listas mutáveis. Relacionar conteúdo e controle conforme o padrão escolhido; animar somente propriedades necessárias.

**Conferir:** Enter, Espaço, foco, uso dentro de formulário, múltiplas instâncias e alteração da lista. Os textos padrão da biblioteca devem ser substituídos pelo conteúdo real; uma resposta de FAQ alegando acessibilidade não é evidência de teste. Relações: UX-020, UX-023, UX-035; BIB-05, BIB-07 e BIB-16.

## 8. Conteúdo visualmente recolhido exige conferência semântica

**Observação estática:** a FAQ anima o fechamento por linhas de grid e overflow. Essa técnica visual, isoladamente, não demonstra como descendentes interativos são tratados enquanto recolhidos.

**Aplicar:** sincronizar exposição visual, disponibilidade ao teclado e semântica com o estado aberto ou fechado; oferecer alternativa de movimento apropriada.

**Conferir:** resposta contendo link, campo ou botão, navegação por teclado e tecnologia assistiva durante abertura e fechamento. Não concluir conformidade a partir da altura zero ou de uma screenshot. Relações: UX-035, UX-040, UX-042; BIB-06 e BIB-09.

## 9. Tooltip: operação por foco não resolve toda a semântica

**Observação estática:** SharedTooltipAvatars responde a hover e foco, inclui role tooltip e usa um temporizador de saída. O exemplo não deve ser presumido completo por ter esses mecanismos.

**Aplicar:** definir se o avatar é imagem informativa ou controle acionável, a relação descritiva com o tooltip, a forma de dispensar conteúdo quando pertinente e o acesso por toque. Limpar temporizadores e conferir posicionamento após mudanças de layout.

**Conferir:** foco sem mouse, toque, Escape quando aplicável, alteração da lista, desmontagem antes do timeout e preferência de movimento. Não adicionar tab stops sem função compreensível. Relações: UX-023, UX-035, UX-040; BIB-05, BIB-10 e BIB-13.

## 10. Paridade do registry precisa ser verificada por artefato

Foram comparados os quatro arquivos internos com os respectivos conteúdos em public/r. Os conteúdos correspondem no snapshot estudado. As dependências declaradas variam: ShareSheet usa framer-motion e qrcode-generator; o grid expansível usa framer-motion e lucide-react; os avatares com tooltip usam framer-motion; a FAQ não declara dependências de pacote no item examinado.

**Aplicar:** verificar também imports locais, helpers, estilos e arquivos de apoio. Ausência de dependência de pacote declarada não significa instalação autossuficiente. Conferir paridade novamente quando o snapshot ou payload mudar.

**Conferir:** conteúdo instalado, arquivos transitivos, versões suportadas e build no projeto alvo. Nenhum comando de instalação foi executado nesta revisão. Relações: UX-047, UX-054, UX-056; BIB-03 e BIB-04.

## Fontes de implementação

- [ShareSheet](https://github.com/Ashutoshx11/VengeanceUI/blob/d3a5e69ca63161f39dd0eae19146a5f686cad99b/src/components/ui/share-sheet.tsx)
- [ExpandableBentoGrid](https://github.com/Ashutoshx11/VengeanceUI/blob/d3a5e69ca63161f39dd0eae19146a5f686cad99b/src/components/ui/expandable-bento-grid.tsx)
- [FaqAccordion](https://github.com/Ashutoshx11/VengeanceUI/blob/d3a5e69ca63161f39dd0eae19146a5f686cad99b/src/components/ui/faq-accordion.tsx)
- [SharedTooltipAvatars](https://github.com/Ashutoshx11/VengeanceUI/blob/d3a5e69ca63161f39dd0eae19146a5f686cad99b/src/components/ui/shared-tooltip-avatars.tsx)
- [Registry publicado](https://github.com/Ashutoshx11/VengeanceUI/tree/d3a5e69ca63161f39dd0eae19146a5f686cad99b/public/r)

Este guia contém síntese e critérios próprios, sem reprodução dos componentes. A licença MIT original permanece junto ao acervo local. Observação estática, risco identificado e teste executado devem continuar explicitamente separados.
