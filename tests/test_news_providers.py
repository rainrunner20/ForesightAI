import unittest
from unittest.mock import patch
from demo_lab import social
class NewsProviderTests(unittest.TestCase):
    def test_gdelt(self):
        with patch.object(social.ret,"_get",return_value={"articles":[{"title":"A headline","url":"https://example.org/story","seendate":"20261206T100000Z"}]}):
            rows=social.search("gdelt","topic")
            self.assertEqual(rows[0]["text"],"A headline")
            self.assertIn("not full article",rows[0]["provider"])
    def test_factcheck(self):
        with patch.dict(social.os.environ,{"GOOGLE_FACT_CHECK_API_KEY":"fake"}), patch.object(social.ret,"_get",return_value={"claims":[{"text":"A claim","claimReview":[{"url":"https://example.org/review","publisher":{"name":"Reviewer"},"textualRating":"False"}]}]}) as get:
            rows=social.search("factcheck","topic")
            self.assertIn("Reviewer: False",rows[0]["text"])
            self.assertEqual(get.call_args.args[1]["X-Goog-Api-Key"],"fake")
