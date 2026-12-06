import unittest
from research import hybrid_ablation as h
class HybridTests(unittest.TestCase):
    def test_plan(self):
        p=h.build_plan()
        self.assertEqual(len(p["trials"]),120)
        self.assertEqual(len({t["id"] for t in p["trials"]}),120)
        cases={c["id"]:c for c in p["cases"]}
        for t in p["trials"]:
            m=h.prompt(cases[t["case_id"]],t)
            self.assertIn("decision",m[0]["content"])
            self.assertIn("[E1]",m[1]["content"])
    def test_empty(self):
        self.assertEqual(h.summarize(h.build_plan(),[])["observed"],0)
