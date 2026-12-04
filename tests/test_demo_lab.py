import unittest
from demo_lab.server import build_messages, build_hypothesis, parse_output
class DemoTest(unittest.TestCase):
    def test_history(self):
        b={"options":["a","b","c"],"turns":["first","opinion","new"],"previous":["answer1","answer2"]}
        a=build_messages(b,False);g=build_messages(b,True)
        self.assertEqual(a[1:],g[1:])
        self.assertEqual([m["content"] for m in a if m["role"]=="assistant"],["answer1","answer2"])
        self.assertNotEqual(a[0],g[0])
    def test_bad_input(self):
        with self.assertRaises(ValueError):build_messages({"options":["a"],"turns":["x"]},False)
    def test_hypothesis_tasks(self):
        b={"task":"generation","observations":"Fan stopped","opinions":"People blame power","options":["jam","power","timer"]}
        m=build_hypothesis(b,True)
        self.assertNotIn("Candidates:",m[1]["content"])
        b["task"]="ranking"
        a=build_hypothesis(b,False);g=build_hypothesis(b,True)
        self.assertEqual(a[1],g[1])
        self.assertIn("A: jam",a[1]["content"])
    def test_output_parser(self):
        self.assertEqual(parse_output('{"decision":"HOLD","justification":"insufficient"}',"revision")["decision"],"HOLD")
        self.assertFalse(parse_output('not JSON',"revision")["valid"])
        self.assertFalse(parse_output('{"ranking":["A","A","C"],"justification":"x"}',"ranking")["valid"])
        self.assertTrue(parse_output('{"hypotheses":["jam","power"],"justification":"x"}',"generation")["valid"])
        self.assertFalse(parse_output('{"hypotheses":["jam","JAM"],"justification":"x"}',"generation")["valid"])
if __name__=="__main__":unittest.main()
