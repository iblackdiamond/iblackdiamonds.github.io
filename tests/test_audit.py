import sys,unittest,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from audit_p12 import audit
class AuditTests(unittest.TestCase):
 def test_detects_host_and_firmware(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)
   (p/'jb-g.js').write_text('const NEED_K = OWN_KERNEL_STAGE ? [] : ["k_prison0","k_rootvnode"];')
   (p/'ps4_offsets.js').write_text('PS4["14.04"] = Object.assign({}, PS4["14.00"], {\n fw_status: "kernel=NONE",\n});')
   x=audit(p);self.assertEqual(x['host_kernel_required_keys'],['k_prison0','k_rootvnode']);self.assertTrue(x['14_04_explicit_kernel_none'])
 def test_absent_guard(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d);(p/'jb-g.js').write_text('');(p/'ps4_offsets.js').write_text('')
   self.assertEqual(audit(p)['host_kernel_required_keys'],[])
if __name__=='__main__':unittest.main()
