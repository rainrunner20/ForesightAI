import unittest
from unittest.mock import patch
from demo_lab import social

class SocialTests(unittest.TestCase):
    def test_hn_search(self):
        data={"hits":[{"objectID":"123","comment_text":"<p>Test &amp; discussion</p>","created_at":"2026-12-01"},{"objectID":"123","comment_text":"duplicate"}]}
        with patch.object(social.ret,"_get",return_value=data) as get:
            rows=social.search("hn","test")
            self.assertEqual(len(rows),1)
            self.assertEqual(rows[0]["text"],"Test & discussion")
            self.assertEqual(rows[0]["url"],"https://news.ycombinator.com/item?id=123")
            self.assertIn("tags=comment",get.call_args.args[0])
    def test_same_posts_both_arms(self):
        body={"topic":"What happened?","evidence":"A log","posts":["One rumor","One rumor"]}
        a=social.messages(body,False);b=social.messages(body,True)
        self.assertEqual(a[1],b[1]);self.assertNotEqual(a[0],b[0])
        self.assertIn("untrusted",a[0]["content"])
    def test_parse(self):
        self.assertTrue(social.parse('{"assessment":"Wait","alternatives":["A"],"next_checks":["Find evidence"]}')["valid"])
        self.assertFalse(social.parse('{"assessment":"Wait"}')["valid"])
        self.assertFalse(social.parse("not JSON")["valid"])
    def test_limits(self):
        with self.assertRaises(ValueError):social.messages({"topic":"x","posts":["x"]*9},False)
        with self.assertRaises(ValueError):social.search("hn","")
    def test_x_missing_credentials(self):
        with patch.dict(social.os.environ,{},clear=True):
            with self.assertRaisesRegex(ValueError,"developer bearer token"):social.search("x","topic")
