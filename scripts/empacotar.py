"""Empacota a skill com pasta de instalação e caminhos relativos consistentes."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import argparse
import json
from validar_skill import ROOT, validate

def package(output):
 errors=validate(ROOT)
 if errors:raise ValueError('; '.join(errors))
 output=Path(output).resolve();output.parent.mkdir(parents=True,exist_ok=True)
 selected=[]
 for p in sorted(ROOT.rglob('*')):
  if not p.is_file() or p.resolve()==output:continue
  rel=p.relative_to(ROOT)
  if any(part in {'.git','__pycache__','dist','.validation-deps'} for part in rel.parts):continue
  if p.suffix not in {'.md','.json','.py','.txt'} and p.name!='.gitignore':continue
  selected.append((p,rel))
 with ZipFile(output,'w',ZIP_DEFLATED) as archive:
  for p,rel in selected:archive.write(p,'ui-ux-leonardo-costa/'+rel.as_posix())
 with ZipFile(output) as archive:
  assert archive.testzip() is None
  assert 'ui-ux-leonardo-costa/SKILL.md' in archive.namelist()
 return {'arquivo':str(output),'arquivos':len(selected),'pasta':'ui-ux-leonardo-costa','validacao':'Estrutura conferida; compatibilidade de execução depende do ambiente'}

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--output',default=str(ROOT.parent/'UI-UX-Leonardo-Costa-0.3.0.zip'))
 print(json.dumps(package(parser.parse_args().output),ensure_ascii=True))
