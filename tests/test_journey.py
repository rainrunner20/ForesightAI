import unittest
from demo_lab import journey

class JourneyTests(unittest.TestCase):
    def test_hybrid_distinct(self):
        body=dict(topic="Why?",posts=["Same","Same","Different"],arm="hybrid",evidence="A note")
        msg,known=journey.messages(body)
        self.assertIn("C1",known)
        self.assertNotIn("P1",known)
        self.assertIn("E1",known)
        self.assertIn("excerpt_groups",msg[1]["content"])
    def test_strict_output(self):
        self.assertTrue(journey.parse('{"hypotheses":["a","b","c"],"decision":"HOLD","reason":"unclear","refs":[],"next":"inspect"}')["valid"])
        self.assertFalse(journey.parse('{"hypotheses":["a","a","b"],"decision":"H1","reason":"x","refs":[],"next":"y"}')["valid"])

    def test_ref_example_matches_arm(self):
        for arm,example in [("standard","P1"),("guided","P1"),("hybrid","C1")]:
            msg,_=journey.messages(dict(topic="Why?",posts=["a","b"],arm=arm))
            self.assertNotIn("H1|H2|H3|HOLD",msg[0]["content"])
            self.assertIn("C-group IDs" if arm=="hybrid" else "P-member IDs",msg[0]["content"])

    def test_format_recovery_preserves_decision(self):
        raw='Here is the result: {"hypotheses":{"H3":"c","H1":"a","H2":"b"},"decision":"h2.","reason":"unclear","refs":"P1","next":"inspect"}.'
        result=journey.parse(raw)
        self.assertTrue(result["valid"])
        self.assertTrue(result["recovered"])
        self.assertFalse(result["strict_valid"])
        self.assertEqual(result["hypotheses"],["a","b","c"])
        self.assertEqual(result["decision"],"H2")
        self.assertEqual(result["raw"],raw)

    def test_no_invented_content_or_ambiguous_decision(self):
        base='{"hypotheses":["a","b","c"],"decision":"H1","reason":"x","refs":[],"next":"inspect"}'
        for raw in [base[:-2],base+base,base.replace('"H1"','"H1 or H2"'),base.replace('"inspect"','""')]:
            self.assertFalse(journey.parse(raw)["valid"])
            self.assertTrue(journey.parse(raw)["parse_error"])

    def test_explicit_ids_preserve_hypothesis_order(self):
        raw='{"hypotheses":[{"id":"H3","text":"c"},{"id":"H1","text":"a"},{"id":"H2","text":"b"}],"decision":"H3","reason":"x","refs":[],"next":"inspect"}'
        result=journey.parse(raw)
        self.assertTrue(result["valid"])
        self.assertEqual(result["hypotheses"][2],"c")

    def test_copied_choice_list_rejected_and_retry_logged(self):
        raw='{"hypotheses":["a","b","c"],"decision":"H1|H2|H3|HOLD","reason":"x","refs":[],"next":"inspect"}'
        calls=[]
        def fake(msg,task,adapter):
            calls.append(msg)
            return journey.parse(raw if len(calls)==1 else raw.replace("H1|H2|H3|HOLD","H2"))
        original=[{"role":"user","content":"question"}]
        result=journey.run_with_retry(fake,original)
        self.assertEqual(result["decision"],"H2")
        self.assertEqual(result["attempt_count"],2)
        self.assertEqual(result["initial_attempt"]["raw"],raw)
        self.assertEqual(result["initial_attempt"]["parse_error"],"invalid_decision")
        self.assertEqual(calls[1][-2]["content"],raw)
        self.assertEqual(calls[0],original)

    def test_retry_does_not_force_decision(self):
        calls=[]
        def fake(msg,task,adapter):
            calls.append(msg)
            return journey.parse('{"hypotheses":["a","b","c"],"decision":"H1|H2|H3|HOLD","reason":"x","refs":[],"next":"inspect"}')
        r=journey.run_with_retry(fake,[{"role":"user","content":"question"}])
        self.assertEqual(len(calls),2)
        self.assertFalse(r["valid"])
        self.assertIsNone(r["decision"])

    def test_labeled_lines(self):
        raw="H1: a\nH2: b\nH3: c\nDECISION: H2\nREASON: observed x\nREFS: C1, E1\nNEXT: inspect records"
        r=journey.parse(raw)
        self.assertTrue(r["valid"])
        self.assertEqual(r["output_format"],"labeled_lines")
        self.assertEqual(r["decision"],"H2")
        self.assertEqual(r["refs"],["C1","E1"])
        self.assertFalse(journey.parse(raw.replace("DECISION: H2","DECISION: H1|H2|H3|HOLD"))["valid"])
        self.assertFalse(journey.parse(raw.replace("H3: c\n",""))["valid"])

    def test_exact_missing_bracket_shape(self):
        raw='{"hypotheses":["H1: repetitive jobs","H2: changing work","H3: increased demand","decision":"H2","reason":"mixed excerpts","refs":["P4","P5"],"next":"inspect roles"}'
        r=journey.parse(raw)
        self.assertTrue(r["valid"])
        self.assertTrue(r["recovered"])
        self.assertEqual(r["decision"],"H2")
        self.assertEqual(r["raw"],raw)
        self.assertEqual(r["hypotheses"][1],"changing work")
        self.assertFalse(journey.parse(raw[:-1])["valid"])

    def test_retries_nondecision_format_error(self):
        calls=[]
        def fake(msg,task,adapter):
            calls.append(msg)
            return journey.parse("invalid" if len(calls)==1 else "H1: a\nH2: b\nH3: c\nDECISION: HOLD\nREASON: insufficient\nREFS: NONE\nNEXT: inspect")
        r=journey.run_with_retry(fake,[{"role":"user","content":"question"}])
        self.assertEqual(r["attempt_count"],2)
        self.assertEqual(r["decision"],"HOLD")
        self.assertEqual(r["initial_attempt"]["raw"],"invalid")
