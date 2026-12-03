import unittest
from research import hypothesis_controls as h

class FakeTokenizer:
    def apply_chat_template(self,msg,**kwargs):
        return " ".join(x["content"] for x in msg)
    def __call__(self,s,**kwargs):
        return {"input_ids":s.split()}

class HypothesisTests(unittest.TestCase):
    def setUp(self):
        self.cases,self.trials=h.plan(FakeTokenizer())
        self.case=self.cases[0]
    def test_plan(self):
        self.assertEqual(len(self.trials),96)
        self.assertEqual(len({t["trial_id"] for t in self.trials}),96)
        for c in self.cases:
            self.assertEqual(len(c["candidates"]),5)
            self.assertNotEqual(c["gold"],c["lure_id"])
            for t in self.trials:
                if t["case_id"]==c["id"]:
                    self.assertIn(c["observations"],t["messages"][1]["content"])
                    if t["task"]=="generation":
                        self.assertNotIn("Candidates:",t["messages"][1]["content"])
    def test_generation(self):
        self.assertTrue(h.score('{"hypotheses":["bearing jam"],"justification":"clue"}',self.case,"generation")["reference_alias_hit"])
        self.assertFalse(h.score('{"hypotheses":["jam","JAM"],"justification":"x"}',self.case,"generation")["valid"])
        self.assertFalse(h.score("bad JSON",self.case,"generation")["valid"])
    def test_ranking(self):
        import json
        order=[self.case["gold"]]+[x for x in self.case["candidates"] if x!=self.case["gold"]]
        result=h.score(json.dumps({"ranking":order,"justification":"x"}),self.case,"ranking")
        self.assertTrue(result["top1"])
        self.assertEqual(result["reciprocal_rank"],1)
        self.assertFalse(h.score('{"ranking":["A","A","C","D","E"],"justification":"x"}',self.case,"ranking")["valid"])

if __name__=="__main__":
    unittest.main()
