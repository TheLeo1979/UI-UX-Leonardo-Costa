from pathlib import Path
import importlib.util
import json
import shutil
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('validator',ROOT/'scripts/validar_skill.py')
validator=importlib.util.module_from_spec(spec);spec.loader.exec_module(validator)

class Contratos(unittest.TestCase):
 def setUp(self):
  self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)/'ui-ux-leonardo-costa'
  shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('__pycache__','.git'))
 def tearDown(self):self.temp.cleanup()
 def mutate(self,path,fn):
  p=self.root/path;x=json.loads(p.read_text(encoding='utf-8'));fn(x);p.write_text(json.dumps(x,ensure_ascii=False),encoding='utf-8')
 def test_pacote_instalavel(self):self.assertEqual(validator.validate(self.root,True),[])
 def test_rejeita_regra_em_duas_familias(self):
  self.mutate('spec/contrato-operacional.json',lambda c:c['familiasDeRegras'][0]['regras'].append('UX-001'))
  self.assertTrue(any('única' in e for e in validator.validate(self.root)))
 def test_rejeita_regra_original_perdida(self):
  self.mutate('spec/contrato-operacional.json',lambda c:c['regrasUX'].pop(0))
  self.assertTrue(any('preservados' in e for e in validator.validate(self.root)))
 def test_rejeita_aaa_rotulado_aa(self):
  def change(p):next(x for x in p['parametrosDeExemplo'] if x['fonte']['criterio']=='2.4.13')['fonte']['nivel']='AA'
  self.mutate('spec/parametros-referencia.json',change)
  self.assertTrue(any('nível WCAG' in e for e in validator.validate(self.root)))
 def test_rejeita_execucao_ficticia(self):
  self.mutate('exemplos/lista-vazia.json',lambda c:c['requisitos'][0]['aceite'][0].update(estadoDaVerificacao='executada'))
  self.assertTrue(any('execução real' in e for e in validator.validate(self.root)))
 def test_rejeita_matriz_sem_permissao(self):
  self.mutate('exemplos/fila-prioridade.json',lambda c:c['matrizDeInteracao'][0].pop('permissão'))
  self.assertTrue(any('matriz incompleta' in e for e in validator.validate(self.root)))
 def test_rejeita_caminho_quebrado(self):
  p=self.root/'SKILL.md';p.write_text(p.read_text(encoding='utf-8')+'\n[Inexistente](docs/nao-existe.md)\n',encoding='utf-8')
  self.assertTrue(any('caminho local' in e for e in validator.validate(self.root)))
 def test_rejeita_produto_sem_cobertura(self):
  def change(c):next(x for x in c['niveisDeProfundidade']['niveis'] if x['id']=='Produto')['entrevista']['blocosObrigatorios'].pop()
  self.mutate('spec/contrato-operacional.json',change)
  self.assertTrue(any('dez blocos' in e for e in validator.validate(self.root)))
 def test_rejeita_norma_sem_fundamento(self):
  self.mutate('spec/parametros-referencia.json',lambda p:p['parametrosDeExemplo'][0]['fonte'].update(url=None))
  self.assertTrue(any('fundamento normativo' in e for e in validator.validate(self.root)))
 def test_rejeita_pendencia_inexistente(self):
  self.mutate('exemplos/lista-vazia.json',lambda c:c['coberturaFinal'][0]['pendencias'].append('PEN-999'))
  self.assertTrue(any('pendência inexistente' in e for e in validator.validate(self.root)))
 def test_rejeita_lei_perdida(self):
  self.mutate('spec/leis-ux.json',lambda c:c['leis'].pop())
  self.assertTrue(any('Vinte leis' in e for e in validator.validate(self.root)))
 def test_rejeita_lei_sem_limite(self):
  self.mutate('spec/leis-ux.json',lambda c:c['leis'][3].update(limite=''))
  self.assertTrue(any('sem contexto, limite' in e for e in validator.validate(self.root)))
 def test_rejeita_metodo_perdido(self):
  self.mutate('spec/metodos-acervo.json',lambda c:c['metodos'].pop())
  self.assertTrue(any('Métodos do acervo' in e for e in validator.validate(self.root)))
 def test_rejeita_licenca_ausente(self):
  (self.root/'references/wondel/LICENSE.txt').unlink()
  self.assertTrue(any('Licença Wondel' in e for e in validator.validate(self.root)))
 def test_rejeita_acervo_alterado(self):
  p=self.root/'references/wondel/mom-test/SKILL.md.txt';p.write_text('alterado',encoding='utf-8')
  self.assertTrue(any('Biblioteca alterada' in e for e in validator.validate(self.root)))
 def test_rejeita_cobertura_incompleta(self):
  self.mutate('exemplos/cobertura-conhecimento.json',lambda c:c['leis'].pop())
  self.assertTrue(any('cobertura incompleta' in e for e in validator.validate(self.root)))
 def test_rejeita_verificacao_sem_prova(self):
  self.mutate('exemplos/cobertura-conhecimento.json',lambda c:c['leis'][0].update(estado='aplicada e verificada',evidencia=None))
  self.assertTrue(any('verificação sem evidência' in e for e in validator.validate(self.root)))
 def test_rejeita_produto_com_leis_agrupadas(self):
  def change(c):
   c['nivel']='Produto';a=c['leis'].pop();c['leis'][0]['ids'].extend(a['ids'])
  self.mutate('exemplos/cobertura-conhecimento.json',change)
  self.assertTrue(any('registro individual' in e for e in validator.validate(self.root)))
 def test_rejeita_detalhe_perdido(self):
  self.mutate('spec/detalhes-interacao.json',lambda c:c['detalhes'].pop())
  self.assertTrue(any('Dez detalhes' in e for e in validator.validate(self.root)))
 def test_rejeita_efeito_sem_acessibilidade(self):
  self.mutate('spec/detalhes-interacao.json',lambda c:c['detalhes'][3].update(acessibilidade=''))
  self.assertTrue(any('sem contexto, acesso' in e for e in validator.validate(self.root)))
 def test_rejeita_doherty_sem_relacao(self):
  self.mutate('spec/detalhes-interacao.json',lambda c:c['detalhes'][9].update(leisRelacionadas=[]))
  self.assertTrue(any('lei existente não reutilizada' in e for e in validator.validate(self.root)))
 def test_rejeita_biblioteca_sem_cobertura(self):
  self.mutate('spec/bibliotecas-ui.json',lambda c:c['fontes'][4].update(cobertura=''))
  self.assertTrue(any('cobertura ausente' in e for e in validator.validate(self.root)))
 def test_rejeita_fonte_biblioteca_desconhecida(self):
  self.mutate('spec/bibliotecas-ui.json',lambda c:c['principios'][0]['fontes'].append('INEXISTENTE'))
  self.assertTrue(any('fonte desconhecida' in e for e in validator.validate(self.root)))
 def test_rejeita_componentes_restritos_no_modulo(self):
  self.mutate('spec/bibliotecas-ui.json',lambda c:c.update(codigoDeTerceirosEmbutidoNesteModulo=True))
  self.assertTrue(any('não deve redistribuir' in e for e in validator.validate(self.root)))

if __name__=='__main__':unittest.main()
