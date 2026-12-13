import sys,unittest,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from bd62_audit import audit,EXPECTED_SHA
class AuditTests(unittest.TestCase):
 def test_sha_shape(self):self.assertEqual(len(EXPECTED_SHA),64)
 def test_missing_zip(self):
  with self.assertRaises(FileNotFoundError):audit('/file/that/does/not/exist.zip')
 def test_html_does_not_execute_exploit(self):
  s=(pathlib.Path(__file__).resolve().parents[1]/'bd62-diagnostics.html').read_text()
  self.assertNotIn('afterglow=run',s);self.assertNotIn('eval(',s);self.assertNotIn('WebAssembly.instantiate',s)
if __name__=='__main__':unittest.main()
