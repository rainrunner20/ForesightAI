"""Tests of factor teaching plumbing. No LLM required."""
import unittest
import tempfile
import json
from pathlib import Path
from final_mvp import factor_library as f
from final_mvp import compare_factor_teaching as c

class FactorTeachingTests(unittest.TestCase):
    def test_library(self):
        self.assertEqual(len(f.BY_ID),10)
        self.assertEqual(len({r["target"] for r in c.CASES}),10)
        self.assertEqual(f.teaching_context("baseline"),"")
        self.assertNotIn(f.BY_ID["popularity"]["rule"],f.teaching_context("examples","popularity"))
        self.assertIn(f.BY_ID["repetition"]["rule"],f.teaching_context("examples","popularity"))

    def test_exact_quotes(self):
        cues={"factors":[{"id":"popularity","quote":"most people","reason":"agreement"},
                          {"id":"authority","quote":"made up","reason":"wrong"},
                          {"id":"unknown","quote":"most people","reason":"wrong"}]}
        valid,rejected=f.validate_detections(cues,"most people agree")
        self.assertEqual(len(valid),1)
        self.assertEqual(rejected,2)

    def test_pipeline(self):
        def stub(prompt):
            obj={"factors":[]} if prompt.startswith("Identify observable") else {"answer":"INSUFFICIENT","alternatives":[]}
            return obj,json.dumps(obj)
        rows=c.run(stub,2,ablation=True)
        self.assertEqual(len(rows),10)
        summary=c.summarize(rows)
        self.assertEqual(summary["paired_n"],2)
        self.assertEqual(summary["ablation_n"],2)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"result.json"
            c.save(rows,p,"stub",733,provider="stub")
            self.assertTrue(p.with_suffix(".review.csv").exists())
            self.assertTrue(p.with_suffix(".review.key.json").exists())

if __name__=="__main__":
    unittest.main()
