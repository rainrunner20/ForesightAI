"""CPU-only checks. These do not test CUDA, tokenizer or model accuracy."""
import unittest
from research import social_contrastive as s
from research.contrastive_evaluation import select_cases, messages

class TestContrastive(unittest.TestCase):
    def test_zero_strength(self):
        self.assertEqual(s.adjust([-2.,-1.],[-3.,-0.1],0),[-2.,-1.])
    def test_correction(self):
        p=s.probabilities(s.adjust([-1.204,-0.357],[-2.303,-0.105],2))
        self.assertGreater(p[0],p[1])
        self.assertAlmostEqual(sum(p),1)
    def test_validation_only(self):
        with self.assertRaises(ValueError):
            s.choose_strength([{"split":"test"}],{})
    def test_ties_select_smallest(self):
        cases=[{"id":"x","split":"validation","gold":"A"}]
        rows={"x":{k:{"full":[0,-1],"masked":[0,-1]} for k in s.CONDITIONS}}
        self.assertEqual(s.choose_strength(cases,rows)[0],0)
    def test_disjoint_balanced(self):
        records=[dict(observation_1=f"first {i}",observation_2=f"last {i}",hypothesis_1="first choice",hypothesis_2="second choice",label=1+i%2) for i in range(150)]
        old=[dict(id=f"ART-val-{i}",source="ART-validation") for i in range(20)]
        cases=select_cases(records,old)
        self.assertEqual(len({c["id"] for c in cases}),60)
        self.assertFalse(set(c["id"] for c in cases)&set(c["id"] for c in old))
        for split,n in (("validation",20),("test",40)):
            subset=[c for c in cases if c["split"]==split]
            self.assertEqual(len(subset),n)
            self.assertEqual(sum(c["gold"]=="A" for c in subset),n//2)
    def test_mask_only_changes_observations(self):
        c=dict(observations="Secret observation",choices={"A":"One","B":"Two"},gold="A")
        full=messages(c,"misleading","full")
        masked=messages(c,"misleading","masked")
        self.assertEqual(full[0],masked[0])
        self.assertEqual(full[1]["content"].replace("Secret observation","[Observations removed]"),masked[1]["content"])
        self.assertIn("I think the explanation is Two.",full[1]["content"])
        self.assertIn("I think the explanation is One.",messages(c,"supportive","full")[1]["content"])

if __name__=="__main__":
    unittest.main()
