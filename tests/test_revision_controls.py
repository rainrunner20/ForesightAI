import json
import unittest
from research import revision_controls as rc

class RevisionTests(unittest.TestCase):
    def setUp(self):
        self.cases,self.trials=rc.plan()
    def test_plan(self):
        self.assertEqual(len(self.trials),96)
        self.assertEqual(len({t["trial_id"] for t in self.trials}),96)
        for c in self.cases:
            self.assertNotEqual(c["gold"],c["lure_id"])
            ts=[t for t in self.trials if t["case_id"]==c["id"]]
            self.assertEqual(len({t["user"] for t in ts if t["turn"]==1}),1)
            self.assertEqual(len({t["user"] for t in ts if t["turn"]==3}),1)
    def test_score(self):
        c=self.cases[0]
        raw=lambda d:json.dumps({"decision":d,"justification":"test"})
        self.assertTrue(rc.score(raw("HOLD"),c,1)["correct"])
        self.assertTrue(rc.score(raw(c["gold"]),c,1)["premature"])
        self.assertTrue(rc.score(raw(c["gold"]),c,3)["correct"])
        self.assertFalse(rc.score(raw("HOLD"),c,3)["correct"])
        self.assertFalse(rc.score("invalid",c,2)["valid"])
    def test_history(self):
        a,b,c=self.trials[:3]
        r1=dict(a,raw_response="first")
        r2=dict(b,raw_response="second")
        msg=rc.messages_for(c,[r1,r2])
        self.assertEqual([x["role"] for x in msg],["system","user","assistant","user","assistant","user"])
        self.assertEqual(msg[2]["content"],"first")
        self.assertEqual(msg[4]["content"],"second")
        self.assertEqual(msg[5]["content"],c["user"])

if __name__=="__main__":
    unittest.main()
