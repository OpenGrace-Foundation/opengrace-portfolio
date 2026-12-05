import copy
import json
import tempfile
import unittest
from pathlib import Path
from progress_recovery import Recovery
from evidence_validator import record_errors, load_document

class ProgressRecoveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.record=dict(id='T',role='ARCHITECT',next_action='Continue',last_updated='2026-12-04',completed=['A','B'],decisions=['D'])
    def write(self,path,value):
        p=self.root/path
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(json.dumps(value))
    def partition(self,field,path,mode='ON_DEMAND'):
        self.record[field]={'ref':{'path':path},'load':mode}
        self.write('PROGRESS.yaml',self.record)
    def test_inline_file_folder(self):
        original=copy.deepcopy(self.record)
        self.write('PROGRESS.yaml',original)
        self.assertEqual(Recovery(self.root).recover(),original)
        self.partition('completed','completed.yaml')
        self.write('completed.yaml',['A','B'])
        r=Recovery(self.root)
        self.assertEqual(r.recover(all_fields=True),original)
        self.partition('completed','completed/')
        self.write('completed/01.yaml',['A'])
        self.write('completed/02.yaml',['B'])
        r=Recovery(self.root)
        self.assertEqual(r.recover(all_fields=True),original)
        self.assertEqual((r.reads,r.listings),(3,1))
    def test_lazy_and_immediate(self):
        self.partition('completed','missing.yaml')
        r=Recovery(self.root)
        self.assertEqual(r.recover()['completed'],self.record['completed'])
        self.assertEqual(r.reads,1)
        with self.assertRaises(ValueError): r.recover(all_fields=True)
        self.partition('completed','missing.yaml','IMMEDIATE')
        with self.assertRaises(ValueError): Recovery(self.root).recover()
    def test_cycle(self):
        self.partition('completed','completed.yaml','IMMEDIATE')
        self.write('completed.yaml',{'completed':self.record['completed']})
        with self.assertRaisesRegex(ValueError,'cycle'): Recovery(self.root).recover()
    def test_bad_members(self):
        self.partition('completed','completed/','IMMEDIATE')
        self.write('completed/01.yaml',[42])
        with self.assertRaises(ValueError): Recovery(self.root).recover()
    def test_escape(self):
        self.partition('completed','../outside.yaml','IMMEDIATE')
        with self.assertRaises(ValueError): Recovery(self.root).recover()
    def test_entry_folder(self):
        self.record['entries']=[{'id':'D','load':'IMMEDIATE','ref':{'path':'design/'}}]
        self.write('PROGRESS.yaml',self.record)
        self.write('design/01.yaml',{'a':1})
        self.write('design/02.yaml',{'b':2})
        r=Recovery(self.root); r.recover()
        self.assertEqual(len(r.loaded_entries),2)
