import json
import unittest
from unittest.mock import patch
from demo_lab import narrative,social

class NarrativeTests(unittest.TestCase):
    def test_exact_groups_and_minority(self):
        r=narrative.ledger(["Same rumor"," SAME  RUMOR ","Receipt and log show 3 defects"])
        self.assertEqual((r["posts"],r["distinct"],r["repeats"]),(3,2,1))
        self.assertEqual(r["dominant"],["C1"])
        self.assertEqual(r["minority"],["C2"])
        self.assertEqual(r["groups"][0]["members"],["P1","P2"])
        self.assertFalse(r["nli_evaluated"])
    def test_conflict_does_not_merge(self):
        with patch.object(narrative,"neural_pairs",return_value={(0,1):(.95,[{"contradiction":.9},{"contradiction":.8}])}):
            r=narrative.ledger(["It works","It does not work"],True)
        self.assertEqual(r["distinct"],2)
        self.assertEqual(r["conflicts"][0]["ids"],["C1","C2"])
        self.assertFalse(r["similar"])
    def test_hybrid_prompt_reduces_repeats(self):
        b={"topic":"What happened?","posts":["Rumor","Rumor","Record"],"method":"hybrid"}
        a=json.loads(social.messages(b,False)[1]["content"])
        g=json.loads(social.messages(b,True)[1]["content"])
        self.assertEqual(len(a["unverified_posts"]),3)
        self.assertEqual(len(g["untrusted_excerpt_groups"]),2)
        self.assertEqual(g["untrusted_excerpt_groups"][0]["count"],2)
    def test_validation(self):
        with self.assertRaises(ValueError):narrative.ledger([])
        with self.assertRaises(ValueError):narrative.ledger(["x"],"yes")
