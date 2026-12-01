"""Regression checks for the final MVP without downloading or running a model."""
import json
import tempfile
import unittest
from pathlib import Path
from final_mvp import experiment as lab

class FinalMVPTests(unittest.TestCase):
    def test_self_test(self):
        lab.self_test()

    def test_paired_and_review(self):
        def stub(p):
            obj={"selected":list(lab.METHODS)[:5]} if p.startswith("Choose") else {"answer":lab.UNKNOWN,"alternatives":[]}
            return obj,json.dumps(obj)
        rows=lab.run_synthetic(stub,2)
        self.assertEqual(len(rows),60)
        summary=lab.summarize(rows)
        self.assertEqual(summary["paired_n"],14)
        self.assertEqual(len(summary["selection_comparisons"]),2)
        self.assertEqual(summary["harmful_flips"],0)
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"review.csv"
            lab.export_review(rows,path)
            self.assertTrue(path.exists())
            self.assertEqual(len(json.loads(path.with_suffix(".key.json").read_text())),18)

    def test_bad_output(self):
        self.assertEqual(lab.evaluate({},["x"])["exact_match"],0)
        self.assertFalse(lab.evaluate({"answer":[]} ,["x"])["valid"])

if __name__ == "__main__":
    unittest.main()
