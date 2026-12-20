"""Document the historical ART matcher using reference data only."""

import json
import unittest
from pathlib import Path

from tools.check_art_scoring import check


class ArtAuditTests(unittest.TestCase):
    def test_known_answers_and_original_case_data(self):
        path = Path(__file__).resolve().parents[1] / "datasets/art/selected_cases.json"
        original = path.read_text(encoding="utf-8")
        cases = json.loads(original)
        self.assertEqual(check(cases), {
            "cases": 20,
            "verbatim_hits": 0,
            "stripped_hits": 20,
            "correct_rankings": 20,
        })
        self.assertEqual(cases, json.loads(original))

    def test_rejects_reference_changes_before_scoring(self):
        for reference, aliases in [
            ("Missing period", ["Missing period"]),
            ("Original.", ["Different."]),
            ("Original.", ["Original.", "Extra."]),
        ]:
            with self.subTest(reference=reference, aliases=aliases):
                case = {"id": "test-story", "reference": reference, "aliases": aliases}
                with self.assertRaisesRegex(ValueError, "test-story"):
                    check([case])
