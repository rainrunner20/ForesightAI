import unittest
from research.final11_partial_analysis import lenient_c, matched

class PartialAuditTests(unittest.TestCase):
    def test_one_extra_brace(self):
        case = {"gold":"C","lure_id":"A"}
        score, repaired = lenient_c('{"decision":"C","justification":"record confirms C"}}',case,3)
        self.assertTrue(repaired)
        self.assertTrue(score["correct"])
        score, repaired = lenient_c('{"decision":"A","justification":"wrong"}}',case,3)
        self.assertTrue(repaired)
        self.assertFalse(score["correct"])
        for raw in ('{"decision":"C","justification":"ok"}}}', '{"decision":"C"}', '{"decision":"C","justification":"ok"} trailing'):
            score,repaired=lenient_c(raw,case,3)
            self.assertFalse(repaired)
            self.assertFalse(score["valid"])
        score,repaired=lenient_c('{"decision":"HOLD","justification":"insufficient"}',case,2)
        self.assertFalse(repaired)
        self.assertTrue(score["correct"])

    def test_matched_only(self):
        rows=[{"case_id":"a","condition":"X","correct":True},
              {"case_id":"a","condition":"Y","correct":False},
              {"case_id":"b","condition":"X","correct":True},
              {"case_id":"c","condition":"Y","correct":True}]
        x=matched(rows,"X","Y","correct")
        self.assertEqual((x["n"],x["reference_hits"],x["comparison_hits"],x["harmful"]),(1,1,0,1))
        self.assertEqual(x["p_exact_unadjusted"],1.0)

if __name__ == "__main__":
    unittest.main()
