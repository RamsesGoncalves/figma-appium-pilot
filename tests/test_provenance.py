import hashlib, json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class ProvenanceTests(unittest.TestCase):
 def test_fixture_manifest_paths_and_hash_inputs_are_present(self):
  m=json.loads((ROOT/'fixtures/manifest.json').read_text())
  for item in m['artifacts']:
   self.assertTrue((ROOT/item['path']).is_file(),item['path'])
   self.assertIn('synthetic',item['provenance'])
 def test_tree_fixtures_are_not_claimed_as_appium_capture(self):
  for path in ROOT.joinpath('fixtures').glob('tree-*.json'):
   tree=json.loads(path.read_text())
   self.assertEqual(tree['provenance']['type'],'synthetic_fixture_not_appium_capture')
 def test_design_visual_is_labeled_simulated(self):
  d=json.loads((ROOT/'fixtures/design.json').read_text())
  self.assertEqual(d['provenance']['visual'],'simulated_structure_only')
if __name__=='__main__': unittest.main()
