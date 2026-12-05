import unittest
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
from demo_lab import retrieval as ret, training as tr, server

class StudioTests(unittest.TestCase):
    def test_training_split_and_counts(self):
        p=tr.build_plan()
        self.assertEqual(len(p["examples"]),104)
        self.assertEqual(len({x["case_id"] for x in p["examples"]}),20)
        self.assertEqual(len(p["evaluation"]),8)
        self.assertEqual(len({c["id"] for c in p["evaluation"]}),8)
        for c in p["evaluation"]:
            self.assertEqual(len(set(c["options"])),3)
            self.assertNotEqual(c["gold"],c["lure"])
        self.assertFalse({x["case_id"] for x in p["examples"]}&{c["id"] for c in p["evaluation"]})
        self.assertTrue(all("dev" in x["case_id"] for x in p["examples"]))
    def test_assistant_only_labels(self):
        class Fake:
            eos_token_id=99
            def apply_chat_template(self,*a,**kw):return "prompt"
            def __call__(self,s,**kw):return {"input_ids":[1,2] if s=="prompt" else [3,4]}
        x,y=tr.encode_example(Fake(),tr.build_training()[0])
        self.assertEqual(x,[1,2,3,4,99])
        self.assertEqual(y,[-100,-100,3,4,99])
    def test_local_and_attach(self):
        a=ret.source("Evidence","page 1","Uncertainty and evidence revision.","local document")
        b=ret.source("Music","page 2","Violin performance.","local document")
        self.assertEqual(ret.search_local("uncertainty evidence",[a,b])[0]["id"],a["id"])
        m=[{"role":"system","content":"base"},{"role":"user","content":"observation"}]
        new=ret.attach(m,[a])
        self.assertEqual(m[1]["content"],"observation")
        self.assertIn(a["id"],new[1]["content"])
        self.assertIn("untrusted",new[0]["content"])
        ids=ret.cited_sources("["+a["id"]+"] [R00000000000000000000]",[a])
        self.assertEqual(ids["cited"],[a["id"]])
        self.assertEqual(len(ids["unknown_citations"]),1)
    def test_local_corpus_and_cache(self):
        with TemporaryDirectory() as d, patch.object(ret,"PAPERS",Path(d)), patch.object(ret,"_CACHE",None):
            p=Path(d)/"paper.txt";p.write_text("Uncertainty and revision require more evidence.",encoding="utf-8")
            rows,w=ret.corpus()
            self.assertTrue(any(r["title"]=="paper.txt" for r in rows))
            self.assertFalse(w)
            p.write_text("New text about photosynthesis and plants.",encoding="utf-8")
            rows,w=ret.corpus()
            self.assertTrue(any("photosynthesis" in r["text"] for r in rows))
    def test_wikipedia_provider(self):
        fake={"query":{"pages":[{"title":"Reasoning","index":1,"extract":"An example extract.","fullurl":"https://en.wikipedia.org/wiki/Reasoning"}]}}
        with patch.object(ret,"_get",return_value=fake) as get:
            rows=ret.web_search("reasoning","wikipedia")
            self.assertEqual(len(rows),1)
            self.assertEqual(rows[0]["kind"],"public background")
            self.assertTrue(get.call_args.args[0].startswith("https://en.wikipedia.org/w/api.php?"))
    def test_server_prompts_same_reference_context(self):
        b=dict(options=["a","b","c"],turns=["obs","opinion"],previous=['{"decision":"HOLD","justification":"unknown"}'])
        r=ret.source("Method","page 1","Wait for evidence.","project method note")
        a=ret.attach(server.build_messages(b,False),[r])
        g=ret.attach(server.build_messages(b,True),[r])
        self.assertEqual(a[1:],g[1:])
        self.assertNotEqual(a[0],g[0])
        self.assertIn(b["previous"][0],[m["content"] for m in a])
if __name__=="__main__":unittest.main()
