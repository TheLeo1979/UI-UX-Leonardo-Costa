"""Valida estrutura e vínculos do pacote, sem dependências externas."""
from pathlib import Path
from collections import Counter
import argparse
import json
import re
import hashlib

ROOT=Path(__file__).resolve().parents[1]
EXPECTED_LEVELS={'1.4.3':'AA','1.4.11':'AA','2.4.7':'AA','2.4.11':'AA','2.4.13':'AAA','2.5.8':'AA','2.3.3':'AAA'}

def validate_coverage(record, lawids, methodids):
 errors=[]
 states={'aplicada e verificada','aplicada com verificação pendente','não aplicável com motivo','conflito explícito a resolver'}
 for key,expected in [('leis',lawids),('metodos',methodids)]:
  rows=record.get(key,[]);seen=[]
  for row in rows:
   seen.extend(row.get('ids',[]))
   if row.get('estado') not in states:errors.append(f'{key}: estado de cobertura inválido')
   if not all(row.get(x) for x in ['escopo','justificativa','decisao','metodoDeVerificacao']):errors.append(f'{key}: decisão de cobertura incompleta')
   if row.get('estado')=='aplicada e verificada' and not row.get('evidencia'):errors.append(f'{key}: verificação sem evidência')
   if row.get('estado') in {'aplicada com verificação pendente','conflito explícito a resolver'} and not row.get('pendencia'):errors.append(f'{key}: pendência não informada')
   if record.get('nivel')=='Produto' and key=='leis' and len(row.get('ids',[]))!=1:errors.append('Produto: leis exigem registro individual')
  if set(seen)!=set(expected) or len(seen)!=len(set(seen)):errors.append(f'{key}: cobertura incompleta, repetida ou desconhecida')
 if record.get('ficticio') and any(r.get('estado')=='aplicada e verificada' for k in ['leis','metodos'] for r in record.get(k,[])):errors.append('Exemplo fictício não demonstra execução real')
 return errors

def validate(root=ROOT, strict_folder=False):
 root=Path(root).resolve();errors=[]
 def check(condition,message):
  if not condition:errors.append(message)
 def get(path):
  try:return json.loads((root/path).read_text(encoding='utf-8'))
  except (OSError,ValueError) as exc:errors.append(f'{path}: {exc}');return None
 try:skill=(root/'SKILL.md').read_text(encoding='utf-8')
 except OSError:return ['SKILL.md ausente']
 match=re.match(r'\A---\n(.*?)\n---\n',skill,re.S)
 check(match is not None,'Frontmatter ausente ou inválido')
 fields={}
 if match:
  for line in match.group(1).splitlines():
   pair=re.fullmatch(r'([a-z-]+): (.+)',line)
   check(pair is not None,'Frontmatter deve conter campos escalares simples')
   if pair:
    check(pair[1] not in fields,'Campo repetido no frontmatter');fields[pair[1]]=pair[2]
 check(set(fields)=={'name','description'},'Frontmatter deve conter apenas name e description')
 check(fields.get('name')=='ui-ux-leonardo-costa','Nome de skill incorreto')
 check(1<=len(fields.get('description',''))<=200,'Descrição deve ter até 200 caracteres')
 check(len(skill.splitlines())<=150,'SKILL.md excede 150 linhas')
 if strict_folder:check(root.name==fields.get('name'),'Pasta instalada deve corresponder ao nome da skill')
 contract=get('spec/contrato-operacional.json')
 params=get('spec/parametros-referencia.json')
 quality=get('spec/criterios-qualidade.json')
 req_model=get('spec/modelos/requisito.json');rule_model=get('spec/modelos/regra.json')
 if not all(x is not None for x in [contract,params,quality,req_model,rule_model]):return errors
 check(contract.get('versao')=='0.4.0-especificacao','Versão do contrato divergente')
 check(params.get('versao')==quality.get('versao')==contract.get('versao'),'Versões estruturadas divergentes')
 families=contract.get('familiasDeRegras',[]);rules=contract.get('regrasUX',[])
 famids=[f['id'] for f in families];ruleids=[r['id'] for r in rules]
 check(set(famids)=={f'R{i:02}' for i in range(1,16)} and len(famids)==15,'Famílias R01 a R15 ausentes ou repetidas')
 check(len(ruleids)==len(set(ruleids)),'IDs UX repetidos')
 check({f'UX-{i:03}' for i in range(1,49)}<=set(ruleids),'IDs UX originais não preservados')
 assignments=Counter(rid for fam in families for rid in fam.get('regras',[]))
 check(set(assignments)==set(ruleids),'Mapeamento de famílias contém regras ausentes ou desconhecidas')
 check(all(n==1 for n in assignments.values()),'Cada UX precisa de uma família principal única')
 for fam in families:
  check(bool(fam.get('regras')),f'{fam["id"]}: família sem regras')
  for rid in fam.get('regras',[]):
   linked=[r for r in rules if r['id']==rid]
   check(len(linked)==1 and linked[0].get('familia')==fam['id'],f'{rid}: família inconsistente')
 for r in rules:
  check(r.get('familia') in famids,f'{r["id"]}: família inexistente')
  check(bool(r.get('obrigacao')),f'{r["id"]}: obrigação vazia')
 laws=get('spec/leis-ux.json');methods=get('spec/metodos-acervo.json');procedures=get('spec/procedimentos-metodos.json')
 if laws and methods and procedures:
  check(laws.get('versao')==methods.get('versao')==procedures.get('versao')==contract['versao'],'Versão do conhecimento divergente')
  lawids=[x['id'] for x in laws.get('leis',[])]
  methodids=[x['id'] for x in methods.get('metodos',[])]
  check(set(lawids)=={f'LEI-{i:02}' for i in range(1,21)} and len(lawids)==20,'Vinte leis ausentes ou repetidas')
  check(set(methodids)=={f'MET-{i:02}' for i in range(1,67)} and len(methodids)==66,'Métodos do acervo ausentes ou repetidos')
  check({x['id'] for x in procedures.get('procedimentos',[])}=={f'PROC-{i:02}' for i in range(1,25)},'Procedimentos ausentes')
  check({'UX-057','UX-058'}<=set(ruleids),'Regras de avaliação do conhecimento ausentes')
  check(contract.get('conhecimentoAplicado',{}).get('politica',{}).get('triagemObrigatoria') is True,'Triagem obrigatória ausente')
  for law in laws.get('leis',[]):
   check(all(law.get(k) for k in ['nome','quando','obrigacao','verificacao','limite','fonte']),f'{law["id"]}: lei sem contexto, limite ou verificação')
   check(set(law.get('regrasRelacionadas',[]))<=set(ruleids),f'{law["id"]}: referência UX inexistente')
  for method in methods.get('metodos',[]):
   check(all(method.get(k) for k in ['quando','obrigacao','verificacao','limite','arquivo']),f'{method["id"]}: método incompleto')
  members=methods.get('arquivos',[])
  check(len(members)==424 and len({m['arquivo'] for m in members})==424,'Biblioteca canônica incompleta ou repetida')
  for member in members:
   file=(root/member['arquivo']).resolve()
   check(file.is_relative_to(root) and file.is_file(),f'Biblioteca ausente: {member["arquivo"]}')
   if file.is_relative_to(root) and file.is_file():check(hashlib.sha256(file.read_bytes()).hexdigest()==member['sha256'],f'Biblioteca alterada: {member["arquivo"]}')
  paths={m['arquivo'] for m in members}
  for method in methods.get('metodos',[]):
   check(method['arquivo'] in paths and set(method.get('referencias',[]))<=paths,f'{method["id"]}: arquivo não catalogado')
  licensepath=root/'references/wondel/LICENSE.txt'
  check(licensepath.is_file() and 'Copyright (c) 2025 Wondel.ai sp. z o.o.' in licensepath.read_text(encoding='utf-8'),'Licença Wondel ausente')
  coverage=get('exemplos/cobertura-conhecimento.json')
  if coverage:errors.extend(validate_coverage(coverage,lawids,methodids))
 details=get('spec/detalhes-interacao.json')
 if details:
  check(details.get('versao')==contract['versao'],'Versão dos detalhes divergente')
  items=details.get('detalhes',[]);ids=[x['id'] for x in items]
  check(set(ids)=={f'DET-{i:02}' for i in range(1,11)} and len(ids)==10,'Dez detalhes ausentes ou repetidos')
  check('UX-059' in ruleids and contract.get('conhecimentoAplicado',{}).get('detalhes')=='spec/detalhes-interacao.json','Detalhes sem integração ao contrato')
  lawrefs={x['id'] for x in (laws or {}).get('leis',[])}
  for item in items:
   check(all(item.get(k) for k in ['nome','quando','obrigacao','acessibilidade','verificacao','limite','interpretacao']),f'{item["id"]}: detalhe sem contexto, acesso ou limite')
   check(set(item.get('regrasRelacionadas',[]))<=set(ruleids),f'{item["id"]}: regra UX desconhecida')
   check(set(item.get('leisRelacionadas',[]))<=lawrefs,f'{item["id"]}: lei desconhecida')
  for did,expected in [('DET-08','LEI-01'),('DET-09','LEI-02'),('DET-10','LEI-08')]:
   linked=next((x for x in items if x['id']==did),{})
   check(linked.get('leisRelacionadas')==[expected],f'{did}: lei existente não reutilizada')
 libraries=get('spec/bibliotecas-ui.json')
 if libraries:
  check(libraries.get('versao')==contract['versao'],'Versão das bibliotecas divergente')
  sources=libraries.get('fontes',[]);sourceids=[s['id'] for s in sources]
  expected={'FONTE-VENGEANCE','FONTE-ANIMATE','FONTE-UIVERSE','FONTE-FORGE','FONTE-UILORA'}
  check(set(sourceids)==expected and len(sourceids)==5,'Cinco bibliotecas ausentes ou repetidas')
  principles=libraries.get('principios',[]);ids=[x['id'] for x in principles]
  check(set(ids)=={f'BIB-{i:02}' for i in range(1,21)} and len(ids)==20,'Princípios de bibliotecas ausentes ou repetidos')
  check('UX-060' in ruleids and contract.get('conhecimentoAplicado',{}).get('bibliotecas')=='spec/bibliotecas-ui.json','Bibliotecas sem integração ao contrato')
  check(libraries.get('codigoDeTerceirosEmbutidoNesteModulo') is False,'Módulo não deve redistribuir componentes restritos')
  for source in sources:
   check(all(source.get(k) for k in ['nome','url','licenca','cobertura','aplicacao']),f'{source["id"]}: origem, licença ou cobertura ausente')
   check(source.get('codigoIncluidoNoProduto') is False,f'{source["id"]}: componentes não autorizados no módulo')
  for principle in principles:
   check(all(principle.get(k) for k in ['titulo','quando','obrigacao','verificacao','limite','fontes']),f'{principle["id"]}: princípio incompleto')
   check(set(principle.get('fontes',[]))<=set(sourceids),f'{principle["id"]}: fonte desconhecida')
   check(set(principle.get('regrasRelacionadas',[]))<=set(ruleids),f'{principle["id"]}: regra desconhecida')
 doc=(root/'docs/regras-design.md').read_text(encoding='utf-8')
 documented=re.findall(r'\*\*(UX-\d{3}) \((R\d{2})\):\*\*\s*([^\n]+)',doc)
 check(Counter(x[0] for x in documented)==Counter(ruleids),'Documento e catálogo UX divergem')
 for rid,fam,obligation in documented:
  linked=next((r for r in rules if r['id']==rid),None)
  check(linked is not None and (linked['familia'],linked['obrigacao'])==(fam,obligation),f'{rid}: texto ou família divergente da fonte estruturada')
 blocks={b['id'] for b in contract['entrevista']['blocos']}
 matrix=set(contract['matrizDeInteracao']['campos'])
 check(matrix<=set(contract.get('glossario',{})),'Campos da matriz sem definição')
 levels=contract.get('niveisDeProfundidade',{}).get('niveis',[])
 check({x['id'] for x in levels}=={'Pontual','Incremental','Produto'} and len(levels)==3,'Níveis de profundidade incorretos')
 for level in levels:
  interview=level['entrevista'];a=interview['blocosObrigatorios'];b=interview['blocosAproveitaveisDoContexto']
  check(set(a).isdisjoint(b) and set(a+b)==blocks,f'{level["id"]}: cobertura incompleta ou ambígua dos blocos')
  required=level['matriz']['camposObrigatorios'];conditional=level['matriz']['camposCondicionais']
  check(set(required).isdisjoint(conditional) and set(required+conditional)==matrix,f'{level["id"]}: cobertura da matriz inconsistente')
  check(bool(level.get('marcos')),f'{level["id"]}: marcos ausentes')
 product=next((x for x in levels if x['id']=='Produto'),None)
 if product:check(set(product['entrevista']['blocosObrigatorios'])==blocks,'Produto precisa cobrir os dez blocos')
 check(bool(contract.get('niveisDeProfundidade',{}).get('escalonamento')),'Escalonamento ausente')
 for par in params.get('parametrosDeExemplo',[]):
  source=par.get('fonte',{});kind=par.get('tipo')
  check(bool(par.get('contexto')) and bool(par.get('unidade')),f'{par["id"]}: contexto ou unidade ausente')
  if kind=='requisito normativo':
   criterion=source.get('criterio');check(criterion in EXPECTED_LEVELS,f'{par["id"]}: critério não identificado')
   check(source.get('nivel')==EXPECTED_LEVELS.get(criterion),f'{par["id"]}: nível WCAG incorreto')
   check(bool(source.get('url')) and bool(source.get('nome')),f'{par["id"]}: fundamento normativo ausente')
  elif kind=='orientação de plataforma':
   check(bool(source.get('nome')) and bool(source.get('url')),f'{par["id"]}: orientação sem fonte')
  elif kind=='exemplo ajustável':
   check(par.get('estado')=='exemplo ajustável' and source.get('criterio') is None,f'{par["id"]}: exemplo confundido com norma')
  else:check(par.get('estado')=='a verificar na fonte',f'{par["id"]}: classificação desconhecida')
 check(len({p['id'] for p in params['parametrosDeExemplo']})==len(params['parametrosDeExemplo']),'IDs de parâmetro repetidos')
 cases=quality.get('exemplosIlustrativos',[])
 check(len(cases)>=2,'Dois exemplos estruturados são necessários')
 for path in cases:
  case=get(path)
  if case is None:continue
  check(case.get('ficticio') is True,f'{path}: caso deve ser fictício')
  reqs=case.get('requisitos',[]);ridset={q['id'] for q in reqs}
  check(bool(reqs) and len(ridset)==len(reqs),f'{path}: requisitos ausentes ou repetidos')
  for req in reqs:
   check(set(req_model)<=set(req),f'{path}/{req["id"]}: modelo de requisito incompleto')
   check(set(req.get('regrasRelacionadas',[]))<=set(ruleids),f'{path}/{req["id"]}: regra desconhecida')
   check(bool(req.get('aceite')),f'{path}/{req["id"]}: aceite ausente')
   for a in req.get('aceite',[]):
    check(all(a.get(k) for k in ['contexto','acao','resultado','metodo']),f'{path}: aceite não observável ou sem método')
    check(a.get('estadoDaVerificacao')=='planejada' and a.get('evidencia') is None,f'{path}: exemplo não deve alegar execução real')
  for row in case.get('matrizDeInteracao',[]):
   check(set(row)==matrix and all(isinstance(v,str) and v.strip() for v in row.values()),f'{path}: matriz incompleta')
   for rid in re.findall(r'UX-\d{3}',row.get('regra de aprendizado','')):check(rid in ruleids,f'{path}: referência UX inexistente')
  applied=case.get('regrasAplicadas',[])
  check({r for q in reqs for r in q['regrasRelacionadas']}<={r['id'] for r in applied},f'{path}: cobertura de regras insuficiente')
  for rule in applied:
   linked=next((r for r in rules if r['id']==rule['id']),None)
   check(linked is not None and linked['familia']==rule.get('familia'),f'{path}: família de regra incorreta')
   check(rule.get('estado')=='aplicada com verificação pendente' and rule.get('evidenciaDeExecucao') is None,f'{path}: regra ilustrativa não pode declarar execução')
  coverage=case.get('coberturaFinal',[])
  check({x['requisito'] for x in coverage}==ridset,f'{path}: cobertura final não cobre requisitos')
  pids={p['id'] for p in case.get('pendencias',[])}
  for entry in coverage:
   check(set(entry.get('pendencias',[]))<=pids,f'{path}: pendência inexistente')
   check(set(entry.get('regras',[]))<=set(ruleids),f'{path}: cobertura referencia regra inexistente')
   check(entry.get('resultadoObservado') is None,f'{path}: resultado real não demonstrado')
 for file in root.rglob('*'):
  if not file.is_file() or any(x.startswith('.') for x in file.relative_to(root).parts):continue
  if file.suffix=='.json':
   try:json.loads(file.read_text(encoding='utf-8'))
   except (ValueError,OSError) as exc:errors.append(f'{file.name}: JSON inválido: {exc}')
  if file.suffix in {'.md','.json','.py'}:
   data=file.read_text(encoding='utf-8');check('\u2014' not in data and '\u2013' not in data,f'{file.name}: travessão não permitido')
  if file.suffix=='.md':
   for link in re.findall(r'\]\(([^)]+)\)',file.read_text(encoding='utf-8')):
    if re.match(r'[a-z]+://|mailto:|#',link):continue
    target=(file.parent/link.split('#')[0]).resolve()
    check(target.is_relative_to(root) and target.is_file(),f'{file.relative_to(root)}: caminho local inválido: {link}')
 return errors

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('pasta',nargs='?',default=str(ROOT))
 parser.add_argument('--strict-folder',action='store_true')
 args=parser.parse_args();errors=validate(args.pasta,args.strict_folder)
 print(json.dumps({'valido':not errors,'erros':errors,'escopo':'Validação estrutural; não é avaliação de agente ou interface'},ensure_ascii=True,indent=2))
 raise SystemExit(1 if errors else 0)
