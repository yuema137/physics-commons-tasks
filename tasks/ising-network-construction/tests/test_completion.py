import copy
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "verifier"))
import check
from ising_core import Budget, Exhausted, Invalid


class CompletionTests(unittest.TestCase):
    def graph(self, name):
        return json.loads((ROOT / "examples" / name / "network.json").read_text())

    def frozen_fixture(self, temp):
        """An evaluator fixture, expressly NOT a claim about current literature."""
        p = Path(temp) / "benchmarks"
        shutil.copytree(ROOT / "benchmarks", p)
        b = json.loads((p / "benchmark.json").read_text())
        b["status"] = "frozen"
        b["entries"]["12"]["literature_review_complete"] = True
        (p / "benchmark.json").write_text(json.dumps(b))
        return p / "benchmark.json"

    def test_candidate_never_claims_research_completion(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.frozen_fixture(temp)
            data = json.loads(b.read_text())
            data["status"] = "candidate"
            b.write_text(json.dumps(data))
            out = check.evaluate(self.graph("laves-star"), b)
        self.assertTrue(out["admissible"])
        self.assertTrue(out["critical_temperature_verified"])
        self.assertIsNone(out["research_target_met"])
        self.assertIsNone(out["valid"])
        self.assertEqual(out["status"], "inconclusive")

    def test_known_reference_is_not_an_improvement(self):
        with tempfile.TemporaryDirectory() as temp:
            out = check.evaluate(self.graph("laves-star"), self.frozen_fixture(temp))
        self.assertEqual(out["status"], "target_not_met")
        self.assertIs(out["research_target_met"], False)
        self.assertIs(out["valid"], False)
        self.assertIn("equal", [x["comparison"] for x in out["reference_comparisons"]])

    def test_lower_temperature_valid_graph_is_not_completion(self):
        with tempfile.TemporaryDirectory() as temp:
            out = check.evaluate(self.graph("square"), self.frozen_fixture(temp))
        self.assertTrue(out["admissible"])
        self.assertIs(out["valid"], False)
        self.assertTrue(out["critical_temperature_verified"])
        self.assertEqual(out["status"], "target_not_met")
        self.assertTrue(all(x["comparison"] == "strictly_below" for x in out["reference_comparisons"]))

    def test_interval_comparator_positive_control_only(self):
        self.assertEqual(check.compare_weights(["1/10", "1/5"], ["1/4", "1/3"]), "strictly_above")

    def test_full_evaluator_positive_fixture_is_not_a_research_result(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.frozen_fixture(temp)
            weak = b.parent / "weak-square-network.json"
            weak.write_text(json.dumps(self.graph("square")))
            data = json.loads(b.read_text())
            data["id"] = "synthetic-weak-reference-test-fixture-not-a-literature-benchmark"
            data["entries"]["12"]["references"] = [{
                "id": "square-test-fixture", "network": weak.name,
                "sha256": check.sha256(weak),
                "source": "test only: two known networks; no new research claimed",
            }]
            b.write_text(json.dumps(data))
            out = check.evaluate(self.graph("laves-star"), b)
        self.assertEqual(out["status"], "target_met")
        self.assertIs(out["research_target_met"], True)
        self.assertIs(out["valid"], True)

    def test_missing_trusted_reference_is_inconclusive(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.frozen_fixture(temp)
            (b.parent / "references/q12-laves-star/network.json").unlink()
            with self.assertRaises(check.BenchmarkUnavailable):
                check.evaluate(self.graph("laves-star"), b)

    def test_bad_trusted_json_is_inconclusive(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.frozen_fixture(temp)
            b.write_text("{not valid json")
            with self.assertRaises(check.BenchmarkUnavailable):
                check.evaluate(self.graph("laves-star"), b)

    def test_overlap_does_not_prove_improvement(self):
        self.assertEqual(check.compare_weights(["1/10", "1/3"], ["1/4", "1/3"]), "not_separated")

    def test_submission_cannot_choose_threshold(self):
        data = self.graph("square")
        data["threshold"] = "1"
        with self.assertRaises(Invalid):
            check.evaluate(data)

    def test_budget_outside_external_set_rejected(self):
        data = self.graph("square")
        data["q_budget"] = 6
        with self.assertRaises(Invalid):
            check.evaluate(data)

    def test_invalid_network_rejected(self):
        data = self.graph("square")
        data["edges"].append(copy.deepcopy(data["edges"][0]))
        with self.assertRaises(Invalid):
            check.evaluate(data)

    def test_resource_exhaustion_is_not_improvement(self):
        with self.assertRaises(Exhausted):
            check.evaluate(self.graph("square"), budget=Budget(1, 120))

    def test_reference_hash_substitution_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.frozen_fixture(temp)
            network = b.parent / "references/q12-laves-star/network.json"
            network.write_text(json.dumps(self.graph("square")))
            with self.assertRaises(check.BenchmarkUnavailable):
                check.evaluate(self.graph("laves-star"), b)


if __name__ == "__main__":
    unittest.main()
