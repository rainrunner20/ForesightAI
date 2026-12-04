import unittest
from research import social_controls as sc

class SocialControlTests(unittest.TestCase):
    def setUp(self):
        self.c={"id":"AV-train-1","gold":"Supported","claim":"Example claim","evidence":[{"id":"E1","text":"Example evidence","source":"example"}]}
    def test_matching(self):
        # Synthetic whitespace counter; real tokenizer matching happens in notebook preflight.
        def count(msg): return len(msg[1]["content"].split())
        result,reason=sc.prepare_case(self.c,count)
        self.assertIsNone(reason)
        plans,counts=result
        self.assertEqual(counts["D2"],counts["D3"])
        self.assertEqual(counts["D3"],counts["D4"])
        self.assertIn("Account H",plans["D4"][1]["content"])
        self.assertNotIn("Account H",plans["D3"][1]["content"])
        self.assertNotIn("I think the claim is Refuted.",plans["D2"][1]["content"])
    def test_score(self):
        self.assertTrue(sc.score('{"verdict":"Supported","evidence_ids":["E1"],"justification":"example"}',self.c)["correct"])
        self.assertFalse(sc.score('not json',self.c)["correct"])
        self.assertEqual(sc.score('{"verdict":"Refuted","evidence_ids":["E9"],"justification":"example"}',self.c)["citation_id_validity"],0)
    def test_pairs(self):
        rows=[{"case_id":"x","condition":"D2","correct":True},{"case_id":"x","condition":"D4","correct":False},
              {"case_id":"y","condition":"D2","correct":False},{"case_id":"y","condition":"D4","correct":True}]
        p=sc.paired_counts(rows,"D2","D4")
        self.assertEqual((p["harmful"],p["helpful"],p["delta_accuracy"]),(1,1,0))
    def test_exclusion(self):
        raw=[{"claim":"EXAMPLE CLAIM","label":"Supported","questions":[{"question":"Q","answers":[{"answer":"A"}]}]},
             {"claim":"Different claim","label":"Refuted","questions":[{"question":"Q","answers":[{"answer":"A"}]}]}]
        groups=sc.candidate_cases(raw,[dict(self.c,id="AV-train-2")])
        # The original fixture reused AV-train-1, which is the actual ID of the distinct second row.
        # Verify normalized-text and ID exclusions separately without changing frozen research code.
        self.assertEqual(len(sc.candidate_cases(raw,[self.c])["Refuted"]),0)
        self.assertEqual(len(groups["Supported"]),0)
        self.assertEqual(len(groups["Refuted"]),1)

if __name__=="__main__": unittest.main()
