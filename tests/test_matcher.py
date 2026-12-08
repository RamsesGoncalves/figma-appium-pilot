import unittest
from pathlib import Path
from matcher.core import load, exact, semantic_local, validate_candidates
ROOT=Path(__file__).resolve().parents[1]

class MatcherTests(unittest.TestCase):
    def setUp(self): self.design=load(ROOT/'fixtures/design.json')
    def test_exact_only_emits_tree_candidates(self):
        tree=load(ROOT/'fixtures/tree-baseline.json'); result=exact(self.design,tree)
        validate_candidates(result,tree)
        self.assertTrue(all(r.get('candidate_id') in {c['candidate_id'] for c in tree['candidates']} for r in result if 'candidate_id' in r))
    def test_exact_abstains_on_ambiguous_label(self):
        design={'elements':[{'id':'x','label':'Account'}]}; tree=load(ROOT/'fixtures/tree-ambiguous.json')
        self.assertEqual(exact(design,tree)[0]['abstention_reason'],'ambiguous_exact_match')
    def test_semantic_abstains_on_ambiguous_and_absent(self):
        amb=load(ROOT/'fixtures/tree-ambiguous.json'); absent=load(ROOT/'fixtures/tree-absent.json')
        self.assertTrue(any(r.get('abstention_reason')=='ambiguous_semantic_candidates' for r in semantic_local({'elements':[{'id':'x','label':'Account','type':'EditText'}]},amb)))
        self.assertTrue(any('abstention_reason' in r for r in semantic_local({'elements':[{'id':'submit','label':'Sign in','type':'button'}]},absent)))
    def test_rejects_invented_candidate(self):
        with self.assertRaises(ValueError): validate_candidates([{'candidate_id':'invented'}],load(ROOT/'fixtures/tree-baseline.json'))
    def test_renamed_fixture_can_suggest_only_existing_candidate(self):
        tree=load(ROOT/'fixtures/tree-renamed.json')
        result=semantic_local({'elements':[{'id':'login.username','label':'Account identifier','type':'EditText'}]},tree)
        validate_candidates(result,tree)
        self.assertEqual(result[0].get('candidate_id'),'user-field')

if __name__=='__main__': unittest.main()
