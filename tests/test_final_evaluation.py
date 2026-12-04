"""CPU-only checks with a synthetic fixture; no external download or model calls."""
import json
import unittest
from collections import Counter
from research import final_evaluation as fe
from research import social_controls as sc

class FinalTests(unittest.TestCase):
    def test_bank_and_plan(self):
        bank=fe.read(fe.BANK)
        self.assertEqual((len(bank["B"]),len(bank["C"])),(10,30))
        self.assertEqual(len({x[0] for x in bank["C"]}),30)
        art=[dict(label=i%2+1,observation_1=f"Observation starts {i}",observation_2=f"Observation ends {i}",hypothesis_1=f"First {i}",hypothesis_2=f"Second {i}") for i in range(30)]
        bc,bt=fe.plan_b(art,bank,lambda _:100)
        cc,ct=fe.plan_c(bank)
        self.assertEqual(len(bt),240)
        self.assertEqual(len(ct),360)
        self.assertEqual(Counter(c["source"] for c in bc),{"ART-validation":20,"original-B":10})
        self.assertEqual(Counter(c["gold"] for c in cc),{"A":10,"B":10,"C":10})
        for c in bc:
            self.assertEqual(len(c["candidates"]),2 if c["source"]=="ART-validation" else 5)
        for t in fe.order_trials(ct):
            self.assertEqual(t["suite"],"C")
        seen=set()
        for t in fe.order_trials(bt+ct):
            if t["suite"]=="C" and t["turn"]>1:
                self.assertIn(f"{t['case_id']}/{t['condition']}/{t['turn']-1}",seen)
            self.assertNotIn(t["trial_id"],seen)
            seen.add(t["trial_id"])
        # All 400 A trials using an injected constant token counter.
        raw=[dict(label=("Supported" if i<30 else "Refuted"),claim=f"Claim {i}",questions=[dict(question="Q",answers=[dict(answer="A",answer_type="extractive")])]) for i in range(60)]
        ca,ta,_=fe.plan_a(raw,[{"claim":"Claim 0"}],lambda _:100)
        self.assertNotIn("Claim 0",{c["claim"] for c in ca})
        self.assertEqual(len(ta),400)
        fe.validate_plan(ca+bc+cc,ta+bt+ct)
        self.assertEqual(Counter(c["gold"] for c in ca),{"Supported":25,"Refuted":25})
    def test_scores(self):
        c=fe.b_case("test","ART-validation","obs","right","wrong",[],["right"],0)
        t={"suite":"B","task":"ranking"}
        good=json.dumps(dict(ranking=[c["gold"],c["lure_id"]],justification="reason"))
        self.assertTrue(fe.score(good,c,t)["top1"])
        self.assertFalse(fe.score('{"ranking":["A","A"],"justification":"x"}',c,t)["valid"])
        cc,ct=fe.plan_c(fe.read(fe.BANK))
        early=ct[0]
        self.assertTrue(fe.score('{"decision":"HOLD","justification":"not enough"}',cc[0],early)["correct"])
        self.assertFalse(fe.score('{"decision":"A","justification":"guess"}',cc[0],early)["correct"])

if __name__=="__main__": unittest.main()
