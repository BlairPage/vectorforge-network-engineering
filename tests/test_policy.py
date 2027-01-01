import copy,json,unittest
from pathlib import Path
from src.policy import validate,permitted
P=json.loads((Path(__file__).resolve().parents[1]/'intent/policy.json').read_text())
class PolicyTests(unittest.TestCase):
    def test_baseline(self): self.assertEqual(validate(P),[])
    def test_overlap(self):
        p=copy.deepcopy(P); p['cloud_cidrs'].append('10.60.0.0/16'); self.assertTrue(validate(p))
    def test_duplicate_vlan(self):
        p=copy.deepcopy(P); p['segments'][1]['vlan']=310; self.assertTrue(validate(p))
    def test_guest_denied(self): self.assertFalse(permitted(P,'guest','gaming','tcp',443))
    def test_pos_allowed(self): self.assertTrue(permitted(P,'pos','services','tcp',443))
    def test_bad_flow(self):
        p=copy.deepcopy(P); p['allowed_flows'].append(dict(source='guest',destination='pos',protocol='tcp',port=443)); self.assertTrue(validate(p))
