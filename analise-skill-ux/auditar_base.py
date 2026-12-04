from pathlib import Path
from collections import Counter, defaultdict
import csv, hashlib, json, os, subprocess, sys

ROOT=Path(__file__).resolve().parent
BASE=ROOT/'original/ui-ux-pro-max-skill-main'
DATA=BASE/'src/ui-ux-pro-max/data'
SCRIPT=BASE/'src/ui-ux-pro-max/scripts/search.py'
OUT=ROOT/'evidencias'
OUT.mkdir(exist_ok=True)

catalog={}
for p in sorted(DATA.rglob('*.csv')):
 with p.open(encoding='utf-8-sig',newline='') as f:
  reader=csv.DictReader(f); rows=list(reader)
 catalog[str(p.relative_to(DATA))]={'rows':len(rows),'columns':reader.fieldnames,
  'status':dict(Counter(r.get('Status','') for r in rows)) if any('Status' in r for r in rows) else None}

hashes=defaultdict(list)
for p in BASE.rglob('*'):
 if p.is_file(): hashes[hashlib.sha256(p.read_bytes()).hexdigest()].append(str(p.relative_to(BASE)))
duplicates=[v for v in hashes.values() if len(v)>1]
prov=json.loads((DATA/'data-provenance.json').read_text(encoding='utf-8'))
inventory={'catalog':catalog,'files':sum(map(len,hashes.values())),
 'uniqueContent':len(hashes),'duplicateGroups':len(duplicates),
 'duplicateCopies':sum(len(v)-1 for v in duplicates),
 'provenanceRecordCount':len(prov['records']),
 'provenanceEntityKinds':dict(Counter(x.get('entityKind') for x in prov['records'])),
 'duplicatePaths':duplicates}
(OUT/'estrutura.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2),encoding='utf-8')

cases=[
 ('pt-erro','erro formulario validacao',['--domain','ux']),
 ('en-error','error summary validation',['--domain','ux']),
 ('pt-toggle','alternancia aplicar imediatamente',['--domain','ux']),
 ('en-toggle','toggle immediate setting',['--domain','ux']),
 ('pt-empty','estado vazio sem resultados',['--domain','ux']),
 ('en-empty','empty state no results',['--domain','ux']),
 ('pt-date','data nascimento calendario',['--domain','ux']),
 ('en-date','birth date input calendar',['--domain','ux']),
 ('pt-context','preservar filtros ao voltar',['--domain','ux']),
 ('en-context','preserve filters back navigation',['--domain','ux']),
 ('pt-loading','carregamento estrutura conhecida',['--domain','ux']),
 ('en-loading','loading skeleton known layout',['--domain','ux']),
 ('pt-product','sistema gestao estoque',['--domain','product']),
 ('en-product','inventory management',['--domain','product']),
 ('pt-task','fila tarefas prioridade prazo',['--domain','ux']),
 ('en-task','task queue priority deadline',['--domain','ux']),
 ('pt-ds','sistema gestao estoque',['--design-system']),
 ('en-ds','inventory management dashboard',['--design-system']),
 ('existing-ds','existing design system preserve tokens',['--design-system']),
 ('unknown-ds','qzxvplm nnnqqq',['--design-system']),
 ('queue-ds','manufacturing operator task queue deadline priority',['--design-system'])
]
results=[]
env={**os.environ,'PYTHONIOENCODING':'utf-8','PYTHONDONTWRITEBYTECODE':'1'}
for name,query,opts in cases:
 run=subprocess.run([sys.executable,str(SCRIPT),query,*opts,'--json'],capture_output=True,text=True,encoding='utf-8',env=env,timeout=30)
 try: value=json.loads(run.stdout)
 except json.JSONDecodeError: value={'raw':run.stdout}
 item={'case':name,'query':query,'options':opts,'exit':run.returncode,'stderr':run.stderr,'result':value}
 results.append(item)
(OUT/'consultas.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'files':inventory['files'],'uniqueContent':inventory['uniqueContent'],
 'duplicateCopies':inventory['duplicateCopies'],'csvFiles':len(catalog),
 'stackFiles':len([k for k in catalog if k.startswith('stacks')]),
 'provenanceRecords':inventory['provenanceRecordCount'],'probes':len(results)},ensure_ascii=True))
for r in results:
 v=r['result']; ds=v.get('design_system')
 if ds:
  brief={'category':ds.get('category'),'pattern':ds.get('pattern'),'style':ds.get('style',{}).get('name'),'search_meta':ds.get('search_metadata',ds.get('reasoning',{}))}
 else:
  brief={'count':v.get('count'),'keys':list(v),'top':v.get('results',[])[:1]}
 print(json.dumps({'case':r['case'],'exit':r['exit'],'brief':brief},ensure_ascii=True)[:1900])
