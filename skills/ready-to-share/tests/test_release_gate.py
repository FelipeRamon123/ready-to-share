import importlib.util
import unittest
from pathlib import Path
spec = importlib.util.spec_from_file_location("release_gate", Path(__file__).resolve().parents[1] / "scripts" / "release_gate.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

class ReleaseGateTests(unittest.TestCase):
    def review(self, privacy="pass", install="pass", preview="not_applicable"):
        return {
            "checks": [{"id": name, "required": name != "preview"} for name in ("privacy", "install", "preview")],
            "results": [{"id": name, "status": status, "evidence": "synthetic evidence"} for name, status in zip(("privacy", "install", "preview"), (privacy, install, preview))]
        }
    def test_ready(self):
        self.assertEqual(gate.evaluate(self.review())["verdict"], "ready")
    def test_blocked_precedes_unverified(self):
        self.assertEqual(gate.evaluate(self.review("fail", "not_verified"))["verdict"], "blocked")
    def test_missing_required_observation(self):
        review = self.review()
        review["results"] = review["results"][:1]
        result = gate.evaluate(review)
        self.assertEqual(result["verdict"], "unverified")
        self.assertEqual(result["checks"][1]["status"], "not_verified")
    def test_optional_gaps_visible(self):
        r = gate.evaluate(self.review(preview="fail"))
        self.assertEqual(r["verdict"], "ready")
        self.assertEqual(r["optional_gaps"], ["preview"])
    def test_required_not_applicable_rejected(self):
        with self.assertRaises(ValueError):
            gate.evaluate(self.review(install="not_applicable"))
    def test_without_evidence_rejected(self):
        r = self.review()
        r["results"][0]["evidence"] = " "
        with self.assertRaises(ValueError):
            gate.evaluate(r)
    def test_duplicate_or_unplanned_rejected(self):
        for extra in (self.review()["results"][0], {"id": "other", "status": "pass", "evidence": "x"}):
            r = self.review()
            r["results"].append(extra)
            with self.assertRaises(ValueError):
                gate.evaluate(r)
    def test_no_required_check_rejected(self):
        r = self.review()
        for c in r["checks"]:
            c["required"] = False
        with self.assertRaises(ValueError):
            gate.evaluate(r)
    def test_evidence_not_echoed(self):
        r = self.review()
        r["results"][0]["evidence"] = "sensitive-example-value"
        self.assertNotIn("sensitive-example-value", str(gate.evaluate(r)))
