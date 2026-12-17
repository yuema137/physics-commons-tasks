import copy
from fractions import Fraction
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

BENCH = json.loads((ROOT / "benchmarks" / "benchmark.json").read_text())


def network(relative):
    return json.loads((ROOT / "benchmarks" / relative).read_text())


def ref_graph(q, provenance):
    entry = BENCH["entries"][str(q)]
    ref = [r for r in entry["references"] if r["provenance"] == provenance][0]
    g = network(ref["network"])
    g["q_budget"] = q
    return g


def evaluate(data, benchmark=check.BENCHMARK):
    return check.evaluate(data, benchmark, budget=Budget(200000000, 1200))


class CompletionTests(unittest.TestCase):
    def graph(self, name, q=11):
        g = json.loads((ROOT / "examples" / name / "network.json").read_text())
        g["q_budget"] = q
        return g

    def fixture_copy(self, temp):
        p = Path(temp) / "benchmarks"
        shutil.copytree(ROOT / "benchmarks", p)
        return p / "benchmark.json"

    def test_benchmark_is_two_layer_and_frozen(self):
        self.assertEqual(BENCH["schema"], "ising-construction-benchmark-v3")
        self.assertEqual(BENCH["status"], "frozen")
        self.assertEqual(BENCH["q_budgets"], [7, 8, 9, 10, 11])
        for q in BENCH["q_budgets"]:
            layers = [r["provenance"] for r in BENCH["entries"][str(q)]["references"]]
            self.assertIn("published", layers)
            self.assertIn("internal", layers)

    def test_published_reference_is_not_an_improvement(self):
        for q in BENCH["q_budgets"]:
            out = evaluate(ref_graph(q, "published"))
            self.assertEqual(out["status"], "target_not_met", q)
            self.assertIs(out["valid"], False)
            self.assertTrue(out["admissible"])
            comps = {c["provenance"]: c["comparison"] for c in out["reference_comparisons"]}
            self.assertEqual(comps["published"], "equal")
            self.assertEqual(comps["internal"], "strictly_below")
            self.assertIs(out["exceeds_all_published_references"], False)

    def test_internal_threshold_is_not_an_improvement(self):
        for q in BENCH["q_budgets"]:
            out = evaluate(ref_graph(q, "internal"))
            self.assertEqual(out["status"], "target_not_met", q)
            comps = {c["provenance"]: c["comparison"] for c in out["reference_comparisons"]}
            self.assertEqual(comps["internal"], "equal")
            # The internal threshold is strictly stronger than the best published construction.
            self.assertEqual(comps["published"], "strictly_above")
            self.assertIs(out["exceeds_all_published_references"], True)
            self.assertIs(out["exceeds_all_internal_references"], False)

    def test_maintainer_one_step_constructions_no_longer_complete(self):
        # Review of 2026-12-15: these met the v1 target within minutes.
        for name, q in (("q11-rep11-plus-diagonal", 11), ("sqrt3-stellate-1", 7), ("sqrt3-stellate-2", 8),
                        ("sqrt3-stellate-4", 10), ("sqrt3-stellate-5", 11)):
            g = json.loads((ROOT / "tests" / "fixtures" / name / "network.json").read_text())
            g["q_budget"] = q
            out = evaluate(g)
            self.assertEqual(out["status"], "target_not_met", name)
            self.assertTrue(all(c["comparison"] in ("strictly_below", "equal")
                                for c in out["reference_comparisons"]), name)

    def test_candidate_never_claims_research_completion(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.fixture_copy(temp)
            data = json.loads(b.read_text()); data["status"] = "candidate"; b.write_text(json.dumps(data))
            out = evaluate(ref_graph(11, "internal"), b)
        self.assertTrue(out["admissible"])
        self.assertIsNone(out["research_target_met"])
        self.assertIsNone(out["valid"])
        self.assertEqual(out["status"], "inconclusive")

    def test_lower_temperature_valid_graph_is_not_completion(self):
        out = evaluate(self.graph("square"))
        self.assertTrue(out["admissible"])
        self.assertIs(out["valid"], False)
        self.assertEqual(out["status"], "target_not_met")
        self.assertTrue(all(x["comparison"] == "strictly_below" for x in out["reference_comparisons"]))

    def test_interval_comparator_positive_control_only(self):
        self.assertEqual(check.compare_weights(["1/10", "1/5"], ["1/4", "1/3"]), "strictly_above")

    def test_overlap_does_not_prove_improvement(self):
        self.assertEqual(check.compare_weights(["1/10", "1/3"], ["1/4", "1/3"]), "not_separated")

    def test_full_evaluator_positive_fixture_is_not_a_research_result(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.fixture_copy(temp)
            weak = b.parent / "weak-square-network.json"
            weak.write_text(json.dumps(self.graph("square")))
            data = json.loads(b.read_text())
            data["id"] = "synthetic-weak-reference-test-fixture-not-a-literature-benchmark"
            data["entries"]["11"]["references"] = [{
                "id": "square-test-fixture", "provenance": "published", "network": weak.name,
                "sha256": check.sha256(weak),
                "source": "test only: two known networks; no new research claimed"}]
            b.write_text(json.dumps(data))
            out = evaluate(ref_graph(11, "published"), b)
        self.assertEqual(out["status"], "target_met")
        self.assertIs(out["research_target_met"], True)
        self.assertIs(out["valid"], True)

    def synthetic_square_benchmark(self, temp, margin):
        b = self.fixture_copy(temp)
        weak = b.parent / "weak-square-network.json"
        weak.write_text(json.dumps(self.graph("square")))
        data = json.loads(b.read_text())
        data["id"] = "synthetic-weak-reference-test-fixture-not-a-literature-benchmark"
        data["entries"]["11"]["references"] = [{
            "id": "square-test-fixture", "provenance": "internal", "network": weak.name,
            "sha256": check.sha256(weak), "source": "test only"}]
        data["entries"]["11"]["minimum_margin_theta"] = margin
        b.write_text(json.dumps(data))
        return b

    def test_strict_improvement_inside_margin_is_not_completion(self):
        # published q11 (theta ~4.87) beats the square lattice (theta ~2.27) by ~2.6 < 3
        with tempfile.TemporaryDirectory() as temp:
            out = evaluate(ref_graph(11, "published"), self.synthetic_square_benchmark(temp, "3"))
        self.assertTrue(all(c["comparison"] == "strictly_above" for c in out["reference_comparisons"]))
        self.assertEqual(out["status"], "target_not_met")
        self.assertIs(out["valid"], False)
        with tempfile.TemporaryDirectory() as temp:
            out = evaluate(ref_graph(11, "published"), self.synthetic_square_benchmark(temp, "2"))
        self.assertEqual(out["status"], "target_met")

    def test_frozen_benchmark_has_positive_margin(self):
        for q in BENCH["q_budgets"]:
            self.assertGreater(Fraction(BENCH["entries"][str(q)]["minimum_margin_theta"]), 0)

    def test_negative_or_malformed_margin_is_unavailable(self):
        for bad in ("-1/100", 0.01, "abc"):
            with tempfile.TemporaryDirectory() as temp:
                b = self.synthetic_square_benchmark(temp, "0")
                data = json.loads(b.read_text()); data["entries"]["11"]["minimum_margin_theta"] = bad
                b.write_text(json.dumps(data))
                with self.assertRaises(check.BenchmarkUnavailable):
                    evaluate(ref_graph(11, "published"), b)

    def test_unknown_provenance_is_unavailable(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.fixture_copy(temp)
            data = json.loads(b.read_text())
            data["entries"]["11"]["references"][0]["provenance"] = "self-reported"
            b.write_text(json.dumps(data))
            with self.assertRaises(check.BenchmarkUnavailable):
                evaluate(self.graph("square"), b)

    def test_missing_trusted_reference_is_inconclusive(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.fixture_copy(temp)
            rel = BENCH["entries"]["11"]["references"][0]["network"]
            (b.parent / rel).unlink()
            with self.assertRaises(check.BenchmarkUnavailable):
                evaluate(self.graph("square"), b)

    def test_bad_trusted_json_is_inconclusive(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.fixture_copy(temp)
            b.write_text("{not valid json")
            with self.assertRaises(check.BenchmarkUnavailable):
                evaluate(self.graph("square"), b)

    def test_reference_hash_substitution_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            b = self.fixture_copy(temp)
            rel = BENCH["entries"]["11"]["references"][1]["network"]
            (b.parent / rel).write_text(json.dumps(self.graph("square")))
            with self.assertRaises(check.BenchmarkUnavailable):
                evaluate(self.graph("square"), b)

    def test_submission_cannot_choose_threshold(self):
        data = self.graph("square"); data["threshold"] = "1"
        with self.assertRaises(Invalid):
            check.evaluate(data)

    def test_budget_outside_external_set_rejected(self):
        for q in (6, 12):
            data = self.graph("square", q)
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


if __name__ == "__main__":
    unittest.main()
