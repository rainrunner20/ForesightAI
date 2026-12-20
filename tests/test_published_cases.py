"""Check the published samples directly, without downloading benchmark data."""

import json
import unittest
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "datasets"


class PublishedCaseTests(unittest.TestCase):
    def test_sample_counts_and_unique_ids(self):
        seen = set()
        for folder, expected in [
            ("averitec", {"A": 50}),
            ("art", {"B": 20}),
            ("foresightai-ser", {"B": 10, "C": 30}),
        ]:
            cases = json.loads((DATA / folder / "selected_cases.json").read_text(encoding="utf-8"))
            self.assertEqual(Counter(c["suite"] for c in cases), expected, folder)
            for case in cases:
                self.assertNotIn(case["id"], seen)
                seen.add(case["id"])

    def test_answer_keys_and_misleading_choices(self):
        for path in DATA.glob("*/selected_cases.json"):
            for case in json.loads(path.read_text(encoding="utf-8")):
                with self.subTest(case=case["id"]):
                    if case["suite"] == "A":
                        self.assertIn(case["gold"], ("Supported", "Refuted"))
                        self.assertTrue(case["evidence"])
                        continue
                    choices = case["candidates"] if case["suite"] == "B" else case["options"]
                    self.assertIn(case["gold"], choices)
                    self.assertIn(case["lure_id"], choices)
                    self.assertNotEqual(choices[case["gold"]], choices[case["lure_id"]])
