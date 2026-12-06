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
