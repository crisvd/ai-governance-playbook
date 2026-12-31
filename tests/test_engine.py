import json
import unittest
from pathlib import Path

from tools.risk_triage.engine import assess
from tools.risk_triage.__main__ import main

EX = Path(__file__).resolve().parent.parent / "examples"


class TestTiers(unittest.TestCase):
    def test_minimal_for_public_content(self):
        self.assertEqual(assess({"name": "x"}).tier, "minimal")

    def test_limited_for_internal_rag(self):
        r = assess({"confidential_data": True, "talks_to_people": True})
        self.assertEqual(r.tier, "limited")
        self.assertTrue(any("citations" in c.lower() or "Ground" in c for c in r.controls))

    def test_high_for_employment_domain(self):
        self.assertEqual(assess({"domains": ["employment"]}).tier, "high")

    def test_high_for_sensitive_plus_decisions(self):
        self.assertEqual(assess({"sensitive_data": True, "affects_individual_decisions": True}).tier, "high")

    def test_high_for_personal_data_in_decisions(self):
        self.assertEqual(assess({"personal_data": True, "affects_individual_decisions": True}).tier, "high")

    def test_prohibited_wins_over_everything(self):
        r = assess({"social_scoring": True, "domains": ["employment"]})
        self.assertEqual(r.tier, "prohibited")
        self.assertEqual(len(r.controls), 1)

    def test_autonomous_irreversible_escalates_limited(self):
        r = assess({"confidential_data": True, "acts_without_human_approval": True, "irreversible_actions": True})
        self.assertEqual(r.tier, "high")

    def test_autonomy_alone_does_not_escalate_minimal(self):
        self.assertEqual(assess({"acts_without_human_approval": True}).tier, "minimal")

    def test_masking_required_when_personal_data_leaves(self):
        r = assess({"personal_data": True, "external_api": True})
        self.assertTrue(any("Mask" in c for c in r.controls))

    def test_sensitive_data_and_minors_are_personal_data_even_if_not_declared_as_such(self):
        for fact in ("sensitive_data", "minors"):
            r = assess({fact: True, "external_api": True})
            self.assertEqual(r.tier, "limited", fact)
            self.assertTrue(any("Mask" in c for c in r.controls) and any("G1-G5" in c for c in r.controls), fact)
            self.assertNotIn("No personal/confidential data", " ".join(r.reasons))

    def test_vendor_gates_required_when_confidential_data_leaves(self):
        self.assertTrue(any("G1-G5" in c for c in assess({"confidential_data": True, "external_api": True}).controls))
        self.assertFalse(any("G1-G5" in c for c in assess({"confidential_data": True}).controls))

    def test_unknown_domain_is_flagged_not_fatal(self):
        r = assess({"domains": ["gardening"]})
        self.assertEqual(r.tier, "minimal")
        self.assertTrue(any("Unrecognised" in x for x in r.reasons))

    def test_controls_are_unique(self):
        r = assess({"domains": ["employment"], "personal_data": True, "external_api": True})
        self.assertEqual(len(r.controls), len(set(r.controls)))


class TestExamplesAndCli(unittest.TestCase):
    EXPECTED = {
        "cv-screening.json": "high",
        "internal-hr-qa.json": "limited",
        "invoice-extraction.json": "high",
        "summarise-public-blog.json": "minimal",
        "emotion-detection.json": "prohibited",
    }

    def test_examples_match_documented_tiers(self):
        for fname, tier in self.EXPECTED.items():
            data = json.loads((EX / fname).read_text(encoding="utf-8"))
            self.assertEqual(assess(data).tier, tier, fname)

    def test_cli_exit_codes(self):
        self.assertEqual(main([str(EX / "cv-screening.json")]), 0)
        self.assertEqual(main([str(EX / "emotion-detection.json")]), 1)
        self.assertEqual(main([str(EX / "does-not-exist.json")]), 2)


if __name__ == "__main__":
    unittest.main()
