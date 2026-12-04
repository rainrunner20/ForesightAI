import unittest
from demo_lab.server import build_messages
class DemoTest(unittest.TestCase):
    def test_history(self):
        b={"options":["a","b","c"],"turns":["first","opinion","new"],"previous":["answer1","answer2"]}
        a=build_messages(b,False);g=build_messages(b,True)
        self.assertEqual(a[1:],g[1:])
        self.assertEqual([m["content"] for m in a if m["role"]=="assistant"],["answer1","answer2"])
        self.assertNotEqual(a[0],g[0])
    def test_bad_input(self):
        with self.assertRaises(ValueError):build_messages({"options":["a"],"turns":["x"]},False)
if __name__=="__main__":unittest.main()
