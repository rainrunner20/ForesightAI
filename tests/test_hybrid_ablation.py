import unittest
import json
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

    def test_only_representation_differs_between_guided_arms(self):
        p=h.build_plan()
        cases={c["id"]:c for c in p["cases"]}
        trials={t["id"]:t for t in p["trials"]}
        for c in cases.values():
            for condition in h.CONDS:
                a=h.prompt(c,trials[c["id"]+"/"+condition+"/prompt"])
                b=h.prompt(c,trials[c["id"]+"/"+condition+"/hybrid"])
                self.assertEqual(a[0],b[0])
                self.assertNotIn("next_checks",a[0]["content"])
                self.assertNotIn("replace the earlier",a[0]["content"])
                raw,grouped=[json.loads(m[1]["content"]) for m in (a,b)]
                for key in ("question","options","supplied_evidence"):
                    self.assertEqual(raw[key],grouped[key])
                self.assertEqual(sum(g["count"] for g in grouped["unverified_comment_groups"]),len(raw["unverified_comments"]))
                self.assertNotIn("gold",raw)
                self.assertNotIn("gold",grouped)
