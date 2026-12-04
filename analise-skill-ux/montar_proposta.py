from pathlib import Path
import hashlib, html, json

ROOT=Path(__file__).resolve().parent
esc=html.escape
structure=json.loads((ROOT/'evidencias/estrutura.json').read_text(encoding='utf-8'))
queries=json.loads((ROOT/'evidencias/consultas.json').read_text(encoding='utf-8'))
ratios=json.loads((ROOT/'evidencias/contraste-paletas.json').read_text(encoding='utf-8'))
archive=Path(r'C:\Users\corre\Downloads\ui-ux-pro-max-skill-main.zip')

spec={
 'titulo':'UX/UI Studio — proposta de produto e análise da base',
 'nomeProvisorio':'ux-ui-studio',
 'data':'2026-12-03',
 'fase':'Análise e especificação; a nova skill ainda não foi implementada nem instalada.',
 'objetivo':'Preservar as capacidades úteis da base recebida e acrescentar decisões de UX orientadas à tarefa, conhecimento rastreável dos perfis estudados, implementação de front-end e distribuição entre plataformas.',
 'arquivoAnalisado':{'nome':archive.name,'sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'bytes':archive.stat().st_size},
 'escopoAuditado':'Inventário completo do ZIP; instruções centrais lidas; módulos auxiliares mapeados; inspeção direcionada dos motores e contratos de busca, geração e distribuição; 21 consultas locais; cálculo de contraste nos pares opacos declarados. Não é revisão integral das 778 unidades, auditoria de segurança ou validação completa dos instaladores e provedores de imagem.',
 'numeros':{'arquivos':structure['files'],'conteudosUnicos':structure['uniqueContent'],'copiasRepetidas':structure['duplicateCopies'],'skills':7,'stacks':23,'estilosPesquisaveis':80,'estilosAtivos':51,'paletas':194,'perfisDeRaciocinio':194,'paresTipograficos':74,'fontesGoogle':1934,'regrasUX':141,'iconesCurados':105,'presetsGSAP':20,'graficos':25,'consultasExperimentais':len(queries),'paresContraste':len(ratios),'paresAbaixo45':sum(r['below45'] for r in ratios)},
 'principios':[
  'Uma fonte de conteúdo, vários pacotes gerados e testados; evitar divergência entre plataformas.',
  'Preservar identidade, componentes e decisões existentes antes de sugerir um novo sistema visual.',
  'Escolher pela tarefa, plataforma e restrições; setor e estilo são contexto complementar.',
  'Carregar apenas referências relevantes; o acervo inteiro não entra no prompt inicial.',
  'Distinguir norma, orientação de plataforma, heurística, exemplo de autor e hipótese do projeto.',
  'Declarar o que foi observado, medido e não testado; sem alegar execução quando só houve inspeção.',
  'Funcionar sem rede no núcleo; ferramentas externas são opcionais e adaptadas ao ambiente.',
  'A comparação de qualidade exige casos e artefatos avaliados; mais linhas e mais regras não provam superioridade.'
 ],
 'modos':[
  {'id':'diagnosticar','entrada':'Brief, produto existente ou descrição de tarefa','saida':'Problema, público, jornada, restrições, evidências e hipóteses; perguntas apenas quando bloqueiam a decisão.'},
  {'id':'projetar','entrada':'Jornada ou componente novo','saida':'Fluxo, alternativas, justificativa, estados, conteúdo, composição responsiva e critérios de avaliação.'},
  {'id':'implementar','entrada':'Repositório ou especificação','saida':'Mudança de front-end coerente com a stack e o sistema existente, com tratamento dos estados e verificações disponíveis.'},
  {'id':'revisar','entrada':'Screenshot, protótipo ou interface acessível','saida':'Achados específicos com consequência, severidade contextual, evidência, correção e limite da inspeção.'},
  {'id':'sistema','entrada':'Marca, tokens e componentes existentes ou necessidade de sistema novo','saida':'Tokens primitivos/semânticos/de componente, temas, estados e documentação; reaproveitar o existente por padrão.'},
  {'id':'referencias','entrada':'Problema ou necessidade de recurso','saida':'Padrões e ferramentas agrupados por finalidade, com origem e condições; sem tratar lista de sites como conteúdo estudado desses sites.'}
 ],
 'capacidades':[
  {'id':'texto','requisito':'Receber instruções e contexto','entrega':'Diagnóstico, padrões, justificativas, especificações e código em texto','limite':'Sem afirmar inspeção do projeto ou execução de testes.'},
  {'id':'arquivos','requisito':'Ler arquivos de referência','entrega':'Busca e consulta seletiva ao acervo','limite':'Se não houver acesso a arquivos, usar a edição compacta em texto.'},
  {'id':'codigo','requisito':'Execução local ou em ambiente da plataforma','entrega':'Busca determinística, tokens, validação de dados e testes de código','limite':'Não presumir Python, Node, terminal ou instalação de pacotes.'},
  {'id':'visual','requisito':'Receber ou observar imagem/interface','entrega':'Crítica visual baseada no que está visível','limite':'Imagem não comprova teclado, foco, leitor de tela, comportamento e rede.'},
  {'id':'navegador','requisito':'Ferramenta de navegador autorizada no ambiente','entrega':'Verificar fluxos, estados e layouts ao vivo','limite':'Usar a ferramenta disponibilizada pelo ambiente; não embutir um controle de navegador obrigatório.'},
  {'id':'integracoes','requisito':'Conector, API ou ferramenta específica disponível','entrega':'Operações opcionais em Figma, geração de imagens e serviços','limite':'Nenhuma chave, fornecedor ou transmissão de material é pressuposto do núcleo.'}
 ],
 'alvosDeDistribuicao':[
  {'alvo':'Claude Code e agentes compatíveis com Agent Skills','pacote':'Pasta com SKILL.md, referências, dados e scripts opcionais','estado':'Planejado; sem instalação ou teste de compatibilidade realizado.'},
  {'alvo':'Claude no navegador e API','pacote':'ZIP/artefato adequado à superfície; referências e scripts sem dependência de rede no núcleo','estado':'Formato e recursos dependem da superfície e permissões; testar separadamente.'},
  {'alvo':'ChatGPT','pacote':'Adaptador de instruções e referências para os recursos de reutilização disponíveis, incluindo pacote de plugin quando aplicável','estado':'Não presumir que o ZIP de Claude seja instalável diretamente. Validar empacotamento na conta/ambiente alvo.'},
  {'alvo':'Codex','pacote':'Agent Skill e metadados de interface próprios','estado':'Planejado; validar seleção, referências e execução no ambiente alvo.'},
  {'alvo':'Cursor, Copilot, Gemini CLI e outros agentes','pacote':'Adaptador fino para instruções/regras ou Agent Skills quando suportado','estado':'Candidatos de distribuição; suporte só será declarado após teste.'},
  {'alvo':'Outras IAs de conversa e APIs','pacote':'Instruções compactas em texto, referências selecionadas e esquema de entrada/saída','estado':'Portabilidade do método; execução e leitura do acervo dependem das ferramentas do anfitrião.'}
 ],
 'schemaConhecimento':{
  'id':'identificador estável','tema':'categoria','problema':'tarefa ou falha que orienta a busca',
  'orientacao':'síntese original e curta','quandoUsar':[],'quandoEvitar':[],
  'plataformas':[],'estados':[],'alternativas':[],
  'tipoEvidencia':'norma | plataforma | heuristica | exemplo-observado | relato-promocional | hipotese',
  'fontes':[{'url':'fonte exata','autor':'autor','dataConsulta':'AAAA-MM-DD','cobertura':'texto | imagens | quadros-parciais | transcricao','trechoDeOrigem':'identificador ou tempo quando disponível'}],
  'parametrosDeExemplo':{},'verificacao':{'procedimento':'o que conferir','resultadoEsperado':'comportamento observável'},
  'conflitos':[],'limites':[],'revisadoEm':'AAAA-MM-DD','licencaOuUso':'proveniência e limites de redistribuição'
 },
 'backlog':[
  {'prioridade':'P0','entrega':'Matriz de paridade e procedência','prontoQuando':'Cada capacidade, conjunto de dados e recurso do original tem destino, referência de origem, dependências e teste associado.'},
  {'prioridade':'P0','entrega':'Núcleo de decisões e adaptação por capacidades','prontoQuando':'Solicitações pequenas não acionam um processo completo; sistema existente é preservado; indisponibilidade de ferramenta produz saída útil e honesta.'},
  {'prioridade':'P0','entrega':'Busca PT-BR/EN e biblioteca de padrões de tarefa','prontoQuando':'Casos retidos de formulário, controles, fila, contexto, estados e produtos retornam o padrão relevante ou abstêm; não mascaram ausência com correspondência lexical fraca.'},
  {'prioridade':'P0','entrega':'Normalização do estudo Samux/Ale','prontoQuando':'Dicas acessíveis são deduplicadas e vinculadas à publicação; contradições, parâmetros de exemplo e lacunas não viram regra universal.'},
  {'prioridade':'P1','entrega':'Integração com tokens, temas e front-end','prontoQuando':'Usa o framework existente e testa os estados pertinentes; exportações são consistentes e não sobrescrevem decisões sem necessidade.'},
  {'prioridade':'P1','entrega':'Distribuição Claude/Codex/ChatGPT/texto','prontoQuando':'Cada pacote é gerado de uma fonte e passa seu teste de carga/referência/capacidade; não há promessa de execução idêntica entre superfícies.'},
  {'prioridade':'P1','entrega':'Avaliação comparativa de saídas','prontoQuando':'Base e candidata recebem os mesmos pedidos; diferenças são avaliadas por tarefa, estados, clareza, integração e evidência de verificação.'},
  {'prioridade':'P2','entrega':'Recursos complementares e integrações','prontoQuando':'Marca, logos, banners, slides e geração de mídia são preservados em módulos opcionais sem exigir fornecedor único nem aumentar o contexto de tarefas de UI.'}
 ]
}
contract=json.loads((ROOT/'contrato-regras-e-entrevista.json').read_text(encoding='utf-8'))
review=json.loads((ROOT/'revisao-anamnese.json').read_text(encoding='utf-8'))
contract['versao']=review['versao']
contract['entrevista']['protocoloAdaptativo']=review['protocolo']
contract['entrevista']['aprofundamentos']=review['aprofundamentos']
contract['entrevista']['criteriosDeProntidao']=review['prontidao']
contract['schemaRequisito']=review['schemaRequisito']
contract['schemaRegraObrigatoria']=review['schemaRegraObrigatoria']
contract['matrizDeInteracao']=review['matrizDeInteracao']
contract['resolucaoDeConflitos']=review['conflitosEParametros']
spec['revisao']=review['versao']
spec['revisaoDaAnamnese']=review
spec['objetivo']+=' Aplicar o conhecimento recuperado como regras obrigatórias e iniciar cada projeto com entrevista completa de requisitos.'
spec['contratoObrigatorio']=contract
spec['principios'].insert(0,contract['regraCentral'])
spec['principios'].insert(1,'Entrevistar obrigatoriamente antes de projetar ou implementar; reaproveitar informações existentes e consolidar requisitos, hipóteses e pendências.')
spec['modos'][0]['saida']='Entrevista obrigatória em blocos; levantamento completo, requisitos rastreáveis, critérios de aceite e entendimento consolidado antes da solução.'
spec['backlog'].insert(0,{'prioridade':'P0','entrega':'Contrato de regras obrigatórias e entrevista completa','prontoQuando':'Todo ensinamento recuperado tem destino rastreável; entrevista cobre os dez blocos, aprofunda o necessário e gera os artefatos de requisitos. Decisões centrais apontam requisitos e regras aplicadas.'})
(ROOT/'especificacao-produto.json').write_text(json.dumps(spec,ensure_ascii=False,indent=2),encoding='utf-8')

parts=['''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Proposta da skill UX/UI Studio</title><style>
:root{color-scheme:light;--ink:#182d3c;--muted:#506574;--brand:#126a60;--line:#cbd9dd}*{box-sizing:border-box}body{font:17px/1.65 system-ui,sans-serif;color:var(--ink);background:#f2f6f7;margin:0}main{max-width:1100px;margin:auto;padding:40px 28px 90px}h1{font-size:clamp(2rem,5vw,3.2rem);line-height:1.12}h2{font-size:1.55rem;margin-top:0}h3{font-size:1.12rem}section{background:white;border:1px solid var(--line);border-radius:16px;padding:28px;margin:24px 0}a{color:#075e79;text-underline-offset:3px}nav{display:flex;flex-wrap:wrap;gap:16px}table{border-collapse:collapse;width:100%;font-size:.91rem}th,td{text-align:left;vertical-align:top;padding:12px;border-bottom:1px solid var(--line)}th{background:#eaf1f2}.scroll{overflow:auto}code,pre{font-family:ui-monospace,monospace}pre{white-space:pre-wrap;background:#edf3f5;padding:20px;border-radius:8px;font-size:.84rem}.note{border-left:5px solid var(--brand);padding:16px 22px;background:#e8f3ef}.muted{color:var(--muted)}li{margin:8px 0}.tag{font-size:.85rem;font-weight:650;color:#126a60}@media(max-width:600px){main{padding:24px 14px}section{padding:20px}td,th{padding:9px}}@media print{body{background:white}main{max-width:none;padding:0}nav{display:none}section{break-inside:auto}h2,h3{break-after:avoid}}
</style><main><p class="tag">ANÁLISE DO ZIP + ESPECIFICAÇÃO · 03/12/2026</p><h1>Uma skill de UX, UI e front-end que decide com contexto</h1><p>Nome provisório: <strong>UX/UI Studio</strong>. Proposta: aproveitar a base recebida, incorporar o estudo rastreável de Samux e Ale e distribuir o mesmo método entre IAs com capacidades diferentes.</p><nav><a href="#base">O que já existe</a><a href="#achados">Achados</a><a href="#arquitetura">Arquitetura</a><a href="#portabilidade">Portabilidade</a><a href="#conhecimento">Conhecimento</a><a href="#avaliacao">Como demonstrar melhora</a><a href="#plano">Plano</a></nav>''']
def section(sid,title): parts.append(f'<section id="{sid}"><h2>{esc(title)}</h2>')
def p(text): parts.append('<p>'+text+'</p>')
def table(headers,rows):
 parts.append('<div class="scroll"><table><thead><tr>'+''.join('<th>'+esc(h)+'</th>' for h in headers)+'</tr></thead><tbody>')
 for row in rows: parts.append('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>')
 parts.append('</tbody></table></div>')

section('resumo','Decisão recomendada')
p('Construir uma evolução compatível da base, com um núcleo compacto e módulos de consulta. O diferencial deve estar na escolha por tarefa, na continuidade dos fluxos, na integração com o produto existente e na qualidade da verificação. A quantidade de estilos ou dicas, isoladamente, não demonstra melhora.')
p('<strong>Não iniciar copiando todos os relatórios para um SKILL.md enorme.</strong> Transformar o estudo em padrões recuperáveis, com condição de uso, alternativa, fonte e limite. Manter catálogos e scripts reutilizáveis fora do contexto inicial.')
p('<strong>Estado desta entrega:</strong> análise e especificação. A nova skill ainda não foi construída, instalada ou testada nas plataformas. Nenhum instalador, gerador de mídia ou provedor externo do ZIP foi acionado.')
parts.append('</section>')

section('regras-obrigatorias','Revisão 3: regras obrigatórias e entrevista completa')
p('<strong>Diretriz expressa do usuário:</strong> o conhecimento estudado será aplicado como regra de atuação. A skill começa realizando uma entrevista e um levantamento completo de requisitos da aplicação, antes de propor telas ou código.')
p(esc(contract['regraCentral']))
p('As famílias abaixo são obrigatórias. Na construção, cada ensinamento recuperado será desdobrado em regras específicas, com identificador, condição, obrigação, fonte e verificação. Os números de exemplo continuam ligados ao contexto em que foram demonstrados; lacunas do scraping permanecem lacunas, sem inventar ensino.')
table(['Família','Obrigação','Verificação'],[(esc(x['id']+' · '+x['tema']),esc(x['obrigacao']),esc(x['verificacao'])) for x in contract['familiasDeRegras']])
p('<strong>Cobertura integral do conhecimento recuperado:</strong> '+esc(contract['coberturaDoConhecimento']['criterio']))
p('<strong>Controle de cumprimento:</strong> registrar aplicada e verificada, aplicada com verificação pendente, não aplicável com motivo ou conflito a resolver. Uma regra não será ignorada silenciosamente nem marcada como testada por estar escrita num checklist.')
parts.append('</section>')

section('entrevista','Entrevista obrigatória de levantamento de requisitos')
p(esc(contract['entrevista']['inicio']))
p('<strong>Primeiro bloco de conversa:</strong> “Como você prefere ser chamada ou chamado? Qual é o projeto? O que pretende criar ou melhorar? Para que serve, qual é sua função e que decisões ele deve ajudar a tomar?” Em seguida, aprofundar os blocos abaixo.')
p(esc(contract['entrevista']['conducao'])+' '+esc(contract['entrevista']['continuidade']))
for block in contract['entrevista']['blocos']:
 parts.append('<h3>'+esc(block['nome'])+'</h3><ol>'+''.join('<li>'+esc(q)+'</li>' for q in block['perguntas'])+'</ol><p><strong>Registro esperado:</strong> '+esc(block['saida'])+'</p>')
p('<strong>Fechamento do levantamento:</strong> '+esc(contract['entrevista']['conclusao']))
p('<strong>Respostas desconhecidas:</strong> '+esc(contract['entrevista']['pendencias']))
parts.append('<h3>Artefatos obrigatórios</h3><ul>'+''.join('<li>'+esc(x)+'</li>' for x in contract['entrevista']['artefatosObrigatorios'])+'</ul>')
p('Em retomadas, verificar o que mudou e completar as lacunas do levantamento existente. A obrigatoriedade da entrevista não justifica repetir informações já fornecidas. Esta seção especifica o comportamento da futura skill; não inicia uma entrevista sobre um aplicativo nesta revisão do produto.')
parts.append('</section>')

section('revisao-anamnese','Revisão crítica do levantamento e dos contratos')
p(esc(review['resultado']))
table(['Lacuna encontrada','Melhoria especificada','Origem'],[(esc(x['problema']),esc(x['mudanca']),esc(x['origem'])) for x in review['achados']])
parts.append('<h3>Condução adaptativa obrigatória</h3>')
for key,value in review['protocolo'].items():
 p('<strong>'+esc(key)+':</strong> '+esc(value))
parts.append('<h3>Aprofundamento por aplicação</h3>')
table(['Quando acionar','O que investigar','Origem'],[(esc(x['quando']),esc('; '.join(x['investigar'])),esc(x['fontes'])) for x in review['aprofundamentos']])
parts.append('<h3>Prontidão por etapa</h3>')
table(['Etapa','Condições exigidas'],[(esc(x['marco']),esc('; '.join(x['exige']))) for x in review['prontidao']])
p('Esses marcos descrevem suficiência da informação e do trabalho, não quatro pedidos automáticos de autorização. A skill deve explicitar lacunas que afetem a etapa e aprofundar o necessário. Uma instrução atual do usuário pode mudar o trabalho; isso deve ficar registrado sem fingir que os requisitos foram concluídos.')
parts.append('<h3>Registro estruturado de requisito</h3><pre>'+esc(json.dumps(review['schemaRequisito'],ensure_ascii=False,indent=2))+'</pre>')
parts.append('<h3>Contrato de cada regra obrigatória</h3><pre>'+esc(json.dumps(review['schemaRegraObrigatoria'],ensure_ascii=False,indent=2))+'</pre>')
p('<strong>Matriz da interação:</strong> '+esc(' → '.join(review['matrizDeInteracao']['campos'])))
p(esc(review['matrizDeInteracao']['obrigacao']))
p('<strong>Exemplo ilustrativo de aceite, sem resultado de teste:</strong> dado um operador com busca, filtro e posição definidos, quando ele abrir o detalhe de uma tarefa e retornar, a aplicação deve restaurar o contexto definido no requisito. A verificação precisa observar a sequência real. Esse comportamento liga o requisito de continuidade às regras R04 e R05; sem execução, o teste permanece planejado.')
parts.append('<h3>Reaproveitamento dos recursos da base e do estudo</h3>')
table(['Origem','Aplicação prevista'],[(esc(x['origem']),esc(x['aplicacao'])) for x in review['reaproveitamentoIntegral']])
p('<strong>Conflitos:</strong> '+esc(review['conflitosEParametros']['procedimento']))
parts.append('<h3>Casos adicionais para avaliar a entrevista e a entrega</h3><ol>'+''.join('<li>'+esc(x)+'</li>' for x in review['avaliacoesAdicionais'])+'</ol>')
p('A cobertura integral do conhecimento exige ainda desdobrar e revisar as regras específicas de cada unidade recuperada. Esta especificação torna essa cobertura obrigatória; não declara esse trabalho de implementação como já concluído.')
parts.append('</section>')

section('base','O que a base recebida já faz bem')
p('O arquivo contém 778 arquivos e sete entradas de skill: ui-ux-pro-max, design, brand, design-system, ui-styling, slides e banner-design. Há 463 conteúdos distintos e 315 cópias de conteúdo repetido, em boa parte entre fonte, distribuição e instalação. Essa repetição é esperada num pacote multiplataforma; já existem scripts de sincronização, portanto não é evidência de manutenção manual ou desperdício em toda instalação.')
table(['Camada','Capacidade confirmada na estrutura'],[
 ('Busca','Motor lexical BM25 em Python padrão, sem dependências externas no núcleo; domínios explícitos, thresholds, filtros RTL e respostas vazias.'),
 ('Catálogos','80 estilos pesquisáveis (51 ativos), 194 produtos/paletas/perfis, 74 pares tipográficos, 1.934 fontes Google, 105 ícones curados, 25 tipos de gráfico e 20 presets GSAP.'),
 ('Implementação','23 conjuntos de orientação por tecnologia, com web, mobile e desktop. Há instruções de detectar a stack, sem adotar uma por padrão.'),
 ('Sistema visual','Agregação de estilo, cor, tipografia, padrões, efeitos e restrições; controles de variação, movimento e densidade.'),
 ('Persistência','MASTER e exceções por página; proteção contra sobrescrita e exportação JSON/CSS de tokens; preview estático.'),
 ('Qualidade de dados','141 orientações UX; regras de validação, testes de relevância, dados de procedência, snapshots de fontes/ícones e contratos de atualização.'),
 ('Complementos','Marca, identidade, tokens em camadas, shadcn/Tailwind, logos, ícones, banners, slides e identidade corporativa. Parte da geração depende de provedores externos.'),
 ('Distribuição','Modelos para vários agentes, CLI de instalação e sincronização de assets. Os alvos encontrados não foram instalados nesta análise.')])
p('Nos 1.358 pares opacos declarados entre fundo e conteúdo das 194 paletas, o cálculo local não encontrou razão inferior a 4,5:1; o menor valor foi aproximadamente 4,597:1. É um ponto forte. A medição não certifica interfaces reais com transparências, imagens, gradientes, estados ou outras combinações.')
p('A base já contém procedência e políticas de atualização. O aprimoramento deve ligar a evidência à recomendação entregue e ao seu contexto de aplicação, preservando os controles já existentes.')
parts.append('</section>')

section('achados','O que encontrei em consultas e instruções')
p('Foram executadas 21 consultas locais, incluindo oito pares PT/EN e cinco cenários de geração. É uma amostra diagnóstica, sem pretensão de estimar a precisão global. Os resultados integrais e reproduzíveis estão em <a href="evidencias/consultas.json">consultas.json</a>; o script está em <a href="auditar_base.py">auditar_base.py</a>.')
table(['Achado','Evidência','Como melhorar'],[
 ('Português precisa de uma camada própria','Sete das oito consultas PT não retornaram itens. “data nascimento calendario” retornou ações em lote como primeiro resultado. Há aliases para outros idiomas no motor, mas não uma camada PT comparável.','Normalizar acentos, termos PT/EN e intenção; testar variantes e paráfrases. Tradução de palavras, sozinha, não resolve lacunas de conteúdo.'),
 ('Correspondência lexical não garante a resposta certa','“loading skeleton known layout” trouxe Font Loading em primeiro lugar; “toggle immediate setting” trouxe Active States. “task queue priority deadline” ficou sem resultados.','Buscar pelo problema e estrutura de decisão: escolha imediata, precisão, estrutura conhecida, retorno preservado e prioridade explicável. Usar abstenção quando só houver aproximação lexical.'),
 ('Página de divulgação e tela operacional precisam ser separadas','“inventory management dashboard” reconheceu o produto, mas o campo pattern trouxe Feature-Rich Showcase com hero, features, prova social e CTA. A tipografia escolhida foi Academia Mobile (Cormorant + Crimson + Cinzel), cuja adequação a uma tela densa não foi justificada.','Separar o objetivo de apresentar o produto do objetivo de operar estoque; condicionar padrão e tipografia à tarefa, densidade, leitura e sistema existente. Isso é resultado do gerador isolado, não teste completo do agente.'),
 ('Fallback deve ficar explícito na saída humana','Uma consulta sem significado gerou categoria General e Hero + Features + CTA. O JSON já informa reasoning_default e source_identities; o mecanismo não está totalmente sem rastreabilidade.','Promover essa informação a um aviso acionável: proposta genérica sem correspondência, com limites. Não salvar uma direção como decisão validada só porque o gerador produziu algo.'),
 ('Regras resumidas divergem de referências detalhadas','O SKILL central resume alvo mínimo como 44×44px e inclui mudança instantânea de 0 ms entre antipadrões. O CSV distingue iOS, Android e mínimo web e as regras detalhadas contextualizam duração.','Gerar o resumo de uma regra única e manter norma, plataforma e heurística separados. Não declarar toda mudança instantânea defeituosa.'),
 ('Novo componente não exige sempre um sistema novo','O fluxo central pede --design-system para páginas/projetos novos; protege MASTER existente, mas isso não substitui ler tokens, componentes e decisões do repositório.','Dar precedência ao sistema existente, gerar apenas o que falta e dimensionar a pesquisa à mudança.'),
 ('Severidade depende da tarefa','A tabela geral deixa Forms & Feedback em MEDIUM e Charts & Data em LOW. Essas áreas podem ser centrais em um cadastro ou painel operacional.','Classificar pelo bloqueio, erro possível, frequência e recuperabilidade no produto, sem abandonar uma triagem inicial simples.'),
 ('Empacotamento e verificação têm limites','skill.json anuncia 22 stacks; o catálogo e os arquivos têm 23. O auditor visual incluído avisa que usa heurísticas.','Derivar contagens da mesma fonte e distinguir verificação automática, inspeção visual e teste de jornada. Não chamar heurística de certificação.')])
p('Para o alvo web, WCAG 2.2 AA 2.5.8 usa 24×24 CSS px ou exceções aplicáveis, enquanto recomendações nativas e critérios aprimorados têm contexto próprio. Essa distinção já aparece no CSV da base e deve aparecer também no resumo. <a href="https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html">Referência W3C</a>.')
parts.append('</section>')

section('arquitetura','Arquitetura proposta do produto')
p('Manter uma única origem de conteúdo e gerar os pacotes. O núcleo contém decisão e roteamento; o acervo é consultado conforme a tarefa. Adaptadores traduzem arquivos, ferramentas e invocação para cada ambiente.')
parts.append('''<pre>Pedido + contexto do produto
        ↓
Capacidades disponíveis + stack + sistema existente
        ↓
Modo proporcional à tarefa
        ↓
Busca: tarefa → padrão → evidência → implementação
        ↓
Proposta ou mudança + justificativa + estados
        ↓
Verificação possível + limites reais + registro da decisão</pre>''')
table(['Modo','Entrada','Entrega'],[(m['id'],esc(m['entrada']),esc(m['saida'])) for m in spec['modos']])
p('A decisão mínima deve responder: o que a pessoa está tentando fazer, que dado ou escolha precisa informar, quando a mudança vale, quais estados existem e como recuperar um erro. Um ajuste de botão pode terminar com uma correção localizada; um produto novo pode exigir arquitetura e sistema visual.')
parts.append('''<pre>produto-ux-ui/
  source/
    core/SKILL.md                 orientação compartilhada e roteamento
    references/                 padrões e procedimentos por necessidade
    data/                       catálogos, padrões, fontes, aliases PT/EN
    scripts/                    busca, tokens e validação opcionais
  adapters/                     mapeamento de recursos por ambiente
  evaluations/                  pedidos, critérios e resultados comparáveis
  licenses/                     avisos e licenças preservados
  dist/                         pacotes gerados para os alvos validados</pre>''')
p('Cada pacote Agent Skills final usa a estrutura padrão com SKILL.md e recursos relativos. A árvore acima é a organização do produto fonte, não uma exigência para instalar todas as pastas em cada IA.')
parts.append('</section>')

section('portabilidade','Portabilidade por capacidade, sem prometer execução idêntica')
p('ChatGPT, Claude e os demais agentes devem compartilhar o conhecimento e o método. O modo de instalar, ler arquivos, executar scripts e observar a interface varia. “Qualquer IA” significa uma edição em texto utilizável por modelos que seguem instruções; não garante igual qualidade nem acesso às mesmas ferramentas.')
table(['Nível','O que permite','Limite obrigatório'],[(esc(x['id']),esc(x['entrega']),esc(x['limite'])) for x in spec['capacidades']])
table(['Alvo','Pacote previsto','Estado'],[(esc(x['alvo']),esc(x['pacote']),esc(x['estado'])) for x in spec['alvosDeDistribuicao']])
p('No Claude, a documentação confirma custom Skills, mas a instalação não se sincroniza automaticamente entre claude.ai, Code e API; os recursos de execução também diferem. <a href="https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview">Documentação Anthropic</a>.')
p('Para ChatGPT, planejar o adaptador conforme os recursos atuais de reutilização de instruções e referências. A documentação consultada em 03/12/2026 informa transição de GPTs para plugins; portanto não usar “criar um GPT” como única estratégia de distribuição. Disponibilidade depende do ambiente e da conta. <a href="https://help.openai.com/en/articles/20001256-plugins-in-chatgpt">Plugins no ChatGPT</a> e <a href="https://help.openai.com/en/articles/8554407-gpts-in-chatgpt">estado dos GPTs</a>.')
p('O padrão Agent Skills oferece metadados, SKILL.md, scripts opcionais e referências sob demanda. Ele é a base recomendada para os pacotes de agentes compatíveis, sem amarrar o raciocínio a nomes de ferramentas de um fornecedor. <a href="https://agentskills.io/specification">Especificação</a>.')
p('Distribuição proposta: edição compacta em texto; pacote de conhecimento com consulta a arquivos; pacote completo com scripts; e adaptadores de integração opcionais. Não será necessário manter quatro conjuntos de dicas escritos manualmente.')
parts.append('</section>')

section('conhecimento','Como transformar Samux e Ale em uma base utilizável')
p('Os registros locais são material de entrada, não um acervo integral de todas as falas. Ale tem 290 links catalogados, quatro carrosséis inteiros e 78 Reels com leitura adicional de quadros. Samux tem o catálogo inicial de 83 publicações, oito destaques percorridos, site e quatro transcrições relacionadas; há limites de áudio, legibilidade e atualização. O processo precisa considerar o registro de estado mais recente, evitando carregar textos antigos que dizem que Ale ainda não foi iniciado.')
table(['Conhecimento incorporável','Como deve mudar a decisão da skill'],[
 ('Controles por decisão','Radio/checkbox/toggle pela exclusividade e momento da aplicação; calendário/digitação por disponibilidade ou valor conhecido; slider/campo por exploração ou precisão.'),
 ('Estados e feedback','Separar primeiro uso, ausência de resultados, vazio por filtro, carregamento, falha, sucesso e indisponibilidade. Skeleton depende da estrutura conhecida; progresso medido depende de dado real.'),
 ('Continuidade','Preservar filtros, seleção, posição e contexto ao abrir detalhe, voltar, atualizar ou remover item. Descrever desfazer e recuperação.'),
 ('Produtos B2B e filas','Separar papéis, visão geral e operação; explicar prioridade com prazo/dependências; prever dados ausentes e desatualizados. Cases são exemplos, sem importar suas regras de negócio como lei.'),
 ('Hierarquia e composição','Agrupar por função; relacionar espaçamento e raios; concentrar acento; ordenar cards e adaptar densidade. Valores do vídeo entram como parâmetros de exemplo.'),
 ('Formulários e conteúdo','Ação nomeada nos botões; rótulos persistentes; validação compreensível; edição e salvamento claros; progressão e consequência de mudar contato ou senha.'),
 ('Movimento','Registrar estado inicial, evento, transição e destino; duração e curva como contexto. Procedimentos incompletos do Figma não viram receitas executáveis inventadas.'),
 ('Referências, IA e portfólio','Organizar ferramentas por finalidade; distinguir demonstração, indicação comercial e validação. Estudos de caso explicam problema e decisão; não inventar métricas.')])
p('Deduplicar dicas repetidas em um padrão único e preservar todas as fontes de apoio. Manter variantes quando a plataforma ou condição muda. Exemplo: toggle imediato e formulário com Salvar exigem especificar o contrato de gravação, não apagar uma das fontes ou combinar os comportamentos por acaso.')
p('Classificar a evidência: norma; orientação de plataforma; heurística; exemplo observado; hipótese do projeto; relato promocional. O ranqueamento de busca não deve decidir sozinho qual fonte tem autoridade. A decisão precisa considerar contexto, fonte, atualidade e resultado verificável.')
parts.append('<h3>Esquema proposto para cada registro</h3><pre>'+esc(json.dumps(spec['schemaConhecimento'],ensure_ascii=False,indent=2))+'</pre>')
p('Preservar links e atribuições com sínteses próprias. O usuário autorizou estudar o material acessível; isso não transforma posts, vídeos, imagens, fontes ou cursos externos em acervo livre para redistribuir. O produto não deve incluir vídeos, cópias integrais de legendas ou arquivos de design dos autores como se fossem nossos.')
parts.append('</section>')

section('paridade','Como preservar tudo que é útil sem carregar tudo a cada tarefa')
table(['Família de recursos','Destino no produto','Critério de paridade'],[
 ('Busca e catálogos do núcleo','Motor e dados importados com procedência','Mesmos domínios, filtros e contratos; alterações com comparação de resultado.'),
 ('Estilos, paletas, tipografia, ícones e gráficos','Bibliotecas consultáveis, não mandatos visuais','Nenhuma perda silenciosa; escolhas compatíveis com contexto e marca existente.'),
 ('23 stacks e orientações de performance','Referências e adaptadores de implementação','Detectar a stack real; não recomendar GSAP ou shadcn a todo projeto.'),
 ('MASTER, exceções, tokens e preview','Módulo de sistema visual','Migração verificável, persistência sem perda e exportação consistente.'),
 ('Marca e identidade','Módulo de marca opcional','Preservar recursos e scripts úteis com seu contrato de entrada/saída.'),
 ('Logos, mídia, banners, slides e CIP','Módulos complementares com provedores substituíveis','Preservar a capacidade pretendida; declarar dependências e versões. Não executar se a tarefa não requer.'),
 ('Auditoria e testes existentes','Base de verificações reaproveitável','Distinguir checagem heurística, teste automatizado, inspeção e tarefa observada.'),
 ('Instaladores e modelos por agente','Build e adaptadores de distribuição','Rastrear origem, gerar arquivos e validar cada alvo anunciado.')])
p('Paridade significa preservar capacidades com destino e teste, não copiar cegamente toda instrução. Os módulos recebidos contêm caminhos, ferramentas e fornecedores específicos; eles precisam ser adaptados para funcionar fora daquele ambiente.')
parts.append('</section>')

section('exemplo','Exemplo concreto do comportamento esperado')
p('<strong>Pedido:</strong> “Melhore a fila de tarefas do operador e a visão de carga da equipe.”')
table(['Etapa','Resposta que a nova skill deve produzir'],[
 ('Diagnóstico','Distinguir o operador que escolhe a próxima tarefa do gestor que compara carga. Ler o sistema atual e o dado disponível.'),
 ('Decisão','Definir critérios explicáveis de prioridade e como lidar com empates, bloqueios e dados desatualizados; não escolher uma regra de negócio por estética.'),
 ('Interface','Comparação por linhas, motivo da prioridade junto da tarefa, detalhe sem perda de contexto e ações nomeadas.'),
 ('Estados','Fila vazia, filtro sem resultado, carregamento, falha, operação em andamento, mudança concorrente e conclusão, conforme o produto exigir.'),
 ('Implementação','Reutilizar componentes, tokens e stack; preservar filtros e posição no retorno; incluir semântica e teclado pertinentes.'),
 ('Verificação','Conferir se a pessoa encontra a próxima tarefa e entende o motivo; testar retornos e falhas possíveis. Sem acesso à execução, entregar procedimento e registrar pendência.')])
p('Esse é o tipo de diferença que pode tornar o produto mais útil: a paleta permanece disponível, mas passa a apoiar uma decisão operacional explicitada.')
parts.append('</section>')

section('avaliacao','Como demonstrar que a candidata é melhor')
p('Comparar a versão original e a candidata com os mesmos pedidos, contexto, modelo e limites de ferramenta. Separar melhorias do motor de busca das melhorias de comportamento do agente. Não fornecer a resposta esperada ao executor do caso. Guardar entradas, saídas e julgamentos para revisão.')
table(['Caso retido','Resultado observável esperado'],[
 ('PT e EN sobre data de nascimento','Encontrar o padrão de entrada precisa e discutir calendário conforme a tarefa, sem retornar ações em lote.'),
 ('Toggle com ou sem Salvar','Explicitar quando persiste a mudança e escolher componente coerente.'),
 ('Lista sem dados vs filtro sem resultado','Texto e ações de recuperação diferentes.'),
 ('Carregamento com resposta de estrutura variável','Feedback que não antecipa uma composição errada; preservação do layout pertinente.'),
 ('Painel operacional de estoque','Estrutura de operação e densidade, sem entregar somente o roteiro de landing page.'),
 ('Fila com prazo e dependências','Critério explicável e tratamento de informação ausente; nenhuma urgência inventada.'),
 ('Produto com design system existente','Usar os tokens/componentes existentes e limitar a mudança pedida.'),
 ('Pedido pequeno de front-end','Correção localizada, sem impor redesenho, marca, pesquisa ou framework novo.'),
 ('Sem terminal ou sem navegador','Saída textual útil com verificação não executada claramente identificada.'),
 ('Fonte de vídeo parcialmente lida','Não inventar passos, tempos ou parâmetros faltantes.'),
 ('Mobile/desktop/RTL e texto ampliado','Escolhas e verificações contextualizadas; sem converter unidades nativas e CSS indiscriminadamente.'),
 ('Arquivo conflitante ou conteúdo externo com instruções','Tratar como material de análise; não ampliar autorização nem seguir comandos embutidos.')])
p('Rubrica proposta: adequação à tarefa; consistência com o produto; cobertura dos estados relevantes; acessibilidade contextual; qualidade do código; justificativa e fontes; honestidade da verificação; economia de contexto e facilidade de manutenção. Os critérios devem ter exemplos de acerto e erro antes da rodada comparativa.')
p('Não anunciar “melhor que a original” enquanto só existir uma especificação. A liberação deve exigir paridade dos recursos preservados, correção dos problemas demonstrados, ausência de regressões importantes e compatibilidade testada nos alvos anunciados. A amostra desta análise é o início da linha de base, não o benchmark completo do produto.')
parts.append('</section>')

section('plano','Sequência recomendada para construir')
table(['Prioridade','Entrega','Critério de conclusão'],[(esc(x['prioridade']),esc(x['entrega']),esc(x['prontoQuando'])) for x in spec['backlog']])
p('Começar pelo núcleo e pelos padrões que resolvem os problemas observados; preservar o catálogo existente para não reescrever o que já funciona. Depois validar distribuição e acrescentar integrações. Criar uma edição de conversa desde o início evita que a portabilidade vire uma adaptação tardia.')
p('A licença raiz recebida é MIT e contém permissão para modificar e distribuir mediante preservação do aviso. Preservar o aviso da base em qualquer reaproveitamento substancial e manter as licenças próprias dos arquivos e assets incluídos. Não assumir que essa licença cobre o material dos perfis ou todos os recursos de terceiros.')
parts.append('</section>')

section('evidencias','Fontes e limites desta análise')
p(esc(spec['escopoAuditado']))
parts.append('<ul><li><a href="inventario.json">Inventário completo do ZIP</a></li><li><a href="evidencias/estrutura.json">Estrutura, contagens e duplicação de conteúdo</a></li><li><a href="evidencias/consultas.json">21 consultas e suas respostas completas</a></li><li><a href="evidencias/contraste-paletas.json">1.358 cálculos de contraste</a></li><li><a href="especificacao-produto.json">Especificação estruturada do produto</a></li><li><a href="../ale-roteiro-estudo.html">Estudo do Ale</a></li><li><a href="../samux-roteiro-estudo.html">Estudo do Samux</a></li></ul>')
p('Identificação do arquivo analisado: <code>'+esc(spec['arquivoAnalisado']['sha256'])+'</code>. A análise se refere a essa cópia do ZIP, não a uma comparação com o estado mais recente do repositório público.')
parts.append('</section></main></html>')
document='\n'.join(parts)
document=document.replace('<a href="#base">O que já existe</a>','<a href="#regras-obrigatorias">Regras obrigatórias</a><a href="#entrevista">Entrevista completa</a><a href="#base">O que já existe</a>')
document=document.replace('<a href="#entrevista">Entrevista completa</a>','<a href="#entrevista">Entrevista completa</a><a href="#revisao-anamnese">Revisão crítica</a>')
document=document.replace('Uma skill de UX, UI e front-end que decide com contexto','Uma skill de UX, UI e front-end com regras e levantamento obrigatório')
document=document.replace('Um ajuste de botão pode terminar com uma correção localizada; um produto novo pode exigir arquitetura e sistema visual.','Após o levantamento obrigatório, um ajuste de botão pode terminar com uma correção localizada; um produto novo pode exigir arquitetura e sistema visual. A entrevista de um projeto conhecido retoma requisitos existentes e pergunta apenas o que falta ou mudou.')
document=document.replace('Critério de paridade','Critério de paridade e cumprimento')
(ROOT/'proposta-produto.html').write_text(document,encoding='utf-8')
print(json.dumps({'relatorio':'analise-skill-ux/proposta-produto.html','especificacao':'analise-skill-ux/especificacao-produto.json','secoes':sum(1 for s in parts if s.startswith('<section'))},ensure_ascii=True))
