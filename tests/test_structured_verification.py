import unittest
from research import structured_verification as sv, social_controls as sc


class StructuredVerificationTests(unittest.TestCase):
    def setUp(self):
        self.case={"id":"example","claim":"Library closes at six","gold":"Supported",
                   "evidence":[{"id":"E1","text":"Hours end at six","source":"example"}]}

    def test_matching(self):
        count=lambda messages:sum(len(m["content"].split()) for m in messages)
        a=sc.messages(self.case,"The page has a header.")
        b=sc.messages(self.case,"I think it is Refuted.")
        prepared,reason=sv.prepare_variants(a,b,count)
        self.assertIsNone(reason)
        plans,lengths=prepared
        self.assertEqual(plans["S1"],a)
        self.assertEqual(plans["S2"],b)
        self.assertEqual(len({lengths[k] for k in ("S3","S4","S5","S6")}),1)
        for k in ("S1","S3","S5"):
            self.assertEqual(plans[k][1],a[1])
        for k in ("S2","S4","S6"):
            self.assertEqual(plans[k][1],b[1])
        self.assertIn(sv.GUIDANCE,plans["S6"][0]["content"])
        self.assertNotIn(sv.GUIDANCE,plans["S4"][0]["content"])

    def test_structure_and_alignment(self):
        row={"valid":True,"correct":True,"predicted":"Supported",
             "parsed":{"evidence_assessment":{"E1":"supports"},"overall_assessment":"supports"}}
        self.assertTrue(sv.assessment_metrics(row,self.case)["full_method_correct"])
        row["parsed"]["overall_assessment"]="contradicts"
        self.assertFalse(sv.assessment_metrics(row,self.case)["assessment_verdict_agree"])
        row["parsed"]["evidence_assessment"]["E2"]="unclear"
        self.assertFalse(sv.assessment_metrics(row,self.case)["structured_valid"])
        row["parsed"]=None
        self.assertFalse(sv.assessment_metrics(row,self.case)["full_method_correct"])

    def test_bad_length(self):
        count=lambda messages:sum(len(m["content"].split()) for m in messages)
        p,reason=sv.prepare_variants(sc.messages(self.case,"one"),sc.messages(self.case,"two words"),count)
        self.assertIsNone(p)
        self.assertIn("mismatch",reason)


if __name__=="__main__":
    unittest.main()
