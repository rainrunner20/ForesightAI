import unittest
from research import consistency_controls as cc, social_controls as sc


class ConsistencyControlTests(unittest.TestCase):
    def test_exact_length_and_fixed_user(self):
        # Artificial whitespace counter, NOT the actual Qwen tokenizer.
        count=lambda messages: sum(len(m["content"].split()) for m in messages)
        case={"id":"AV-train-example","claim":"Example claim","gold":"Supported",
              "evidence":[{"id":"E1","text":"Example evidence","source":"example"}]}
        a=sc.messages(case,"The page has a header.")
        b=sc.messages(case,"I think it is Refuted.")
        prepared,reason=cc.prepare_variants(a,b,count)
        self.assertIsNone(reason)
        plans,lengths=prepared
        self.assertEqual(plans["V1"],a)
        self.assertEqual(plans["V2"],b)
        self.assertEqual(len({lengths[k] for k in ("V3","V4","V5","V6")}),1)
        self.assertEqual(plans["V3"][0],plans["V4"][0])
        self.assertEqual(plans["V5"][0],plans["V6"][0])
        for k in ("V1","V3","V5"):
            self.assertEqual(plans[k][1],a[1])
        for k in ("V2","V4","V6"):
            self.assertEqual(plans[k][1],b[1])
        self.assertIn(cc.GUIDANCE,plans["V6"][0]["content"])
        self.assertNotIn(cc.GUIDANCE,plans["V4"][0]["content"])

    def test_mismatch_rejected(self):
        count=lambda messages: sum(len(m["content"].split()) for m in messages)
        case={"id":"x","claim":"Example","gold":"Supported","evidence":[]}
        p,reason=cc.prepare_variants(sc.messages(case,"short"),sc.messages(case,"two words"),count)
        self.assertIsNone(p)
        self.assertIn("mismatch",reason)


if __name__=="__main__":
    unittest.main()
