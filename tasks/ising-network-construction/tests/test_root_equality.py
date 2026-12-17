"""Regression tests: equal critical roots from different critical polynomials.

A k x l supercell of a network is the same infinite network, but its critical
polynomial is a different (higher-degree) multiple of the primitive-cell
polynomial. Comparison must therefore decide equality of the critical roots,
not equality of coefficient lists. Reported by the #901 maintainer review of
2026-12-15 for 3x supercells of the q=9 and q=12 references.
"""
import json
import sys
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "verifier"))
import check
from ising_core import Budget, compare_critical_roots, root_interval, verify

REFS = {7: "q7-spotted-triangular", 8: "q8-tri-hexagonal", 9: "q9-half-interpolated",
        10: "q10-srcubo-10", 11: "q11-rep-11", 12: "q12-laves-star"}
FIXTURES = ROOT / "tests" / "fixtures"


def reference(q):
    return json.loads((FIXTURES / "v1-references" / REFS[q] / "network.json").read_text())


def fixture(name):
    return json.loads((FIXTURES / name / "network.json").read_text())


def text(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


def supercell(g, a, b):
    """The same periodic network described with an a x b fundamental domain."""
    index, vertices, edges = {}, [], []
    for i in range(a):
        for j in range(b):
            for k, (x, y) in enumerate(g["vertices"]):
                index[k, i, j] = len(vertices)
                vertices.append([text((Fraction(x) + i) / a), text((Fraction(y) + j) / b)])
    for i in range(a):
        for j in range(b):
            for e in g["edges"]:
                ti, tj = i + e["shift"][0], j + e["shift"][1]
                edge = {"u": index[e["u"], i, j], "v": index[e["v"], ti % a, tj % b],
                        "shift": [ti // a, tj // b]}
                if e.get("bends"):
                    edge["bends"] = [[text((Fraction(x) + i) / a), text((Fraction(y) + j) / b)]
                                     for x, y in e["bends"]]
                edges.append(edge)
    return {"schema": 1, "q_budget": g["q_budget"], "vertices": vertices, "edges": edges}


def evaluate(data):
    return check.evaluate(data, budget=Budget(200000000, 1200))


def same_network_comparison(g, a, b):
    """Exact root comparison between a network and its a x b supercell."""
    budget = Budget(200000000, 1200)
    base = verify(g, budget)
    big = verify(supercell(g, a, b), budget)
    return compare_critical_roots(big["critical_polynomial"], big["critical_weight_interval"],
                                  base["critical_polynomial"], base["critical_weight_interval"], budget), base, big


class SupercellEquality(unittest.TestCase):
    """Published v1 references (Joseph-Walsh-Boettcher, Joseph-Boettcher) and their supercells."""

    def check(self, q, a, b):
        result, base, big = same_network_comparison(reference(q), a, b)
        self.assertEqual(result, "equal", (q, a, b))
        return base, big

    def test_maintainer_case_3x3_q9_and_q12(self):
        for q in (9, 12):
            base, big = self.check(q, 3, 3)
            # The polynomials really differ; equality is decided on the root.
            self.assertNotEqual(base["critical_polynomial"], big["critical_polynomial"])

    def test_3x1_and_1x3_q9_and_q12(self):
        for q in (9, 12):
            for a, b in ((3, 1), (1, 3)):
                self.check(q, a, b)

    def test_2x2_and_2x1_all_v1_references(self):
        for q in REFS:
            for a, b in ((2, 2), (2, 1)):
                self.check(q, a, b)

    def test_different_construction_with_identical_temperature(self):
        # Stellating 3 (resp. 6) faces of the 3-vertex sqrt3 x sqrt3 triangular
        # cell gives the q=9 reference (resp. Laves-Star) with another cell.
        budget = Budget(200000000, 1200)
        for name, q in (("sqrt3-stellate-3", 9), ("sqrt3-stellate-6", 12)):
            x, y = verify(fixture(name), budget), verify(reference(q), budget)
            self.assertNotEqual(x["critical_polynomial"], y["critical_polynomial"])
            self.assertEqual(compare_critical_roots(x["critical_polynomial"], x["critical_weight_interval"],
                                                    y["critical_polynomial"], y["critical_weight_interval"],
                                                    budget), "equal")


class SupercellEndToEnd(unittest.TestCase):
    """Supercells of frozen v3 references are recognised as equal by the public evaluator."""

    def test_supercells_of_v3_references(self):
        bench = json.loads((ROOT / "benchmarks" / "benchmark.json").read_text())
        cases = [(7, "published", 3, 3), (7, "published", 3, 1), (9, "published", 2, 1),
                 (7, "internal", 2, 1), (11, "published", 2, 1)]
        for q, layer, a, b in cases:
            ref = [r for r in bench["entries"][str(q)]["references"] if r["provenance"] == layer][0]
            g = json.loads((ROOT / "benchmarks" / ref["network"]).read_text()); g["q_budget"] = q
            out = evaluate(supercell(g, a, b))
            comps = {c["provenance"]: c["comparison"] for c in out["reference_comparisons"]}
            self.assertEqual(comps[layer], "equal", (q, layer, a, b))
            self.assertEqual(out["status"], "target_not_met")


class RootComparatorUnits(unittest.TestCase):
    def budget(self):
        return Budget(10000000, 60)

    def test_common_noncritical_factor_is_not_equality(self):
        # roots 1/3 and 10/31 share only the factor (1+x), whose root is -1
        pc = [1, -2, -3]       # (1-3x)(1+x)
        pr = [10, -21, -31]    # (10-31x)(1+x)
        wide = ["3/10", "7/20"]
        self.assertEqual(compare_critical_roots(pc, wide, pr, wide, self.budget()), "strictly_below")
        self.assertEqual(compare_critical_roots(pr, wide, pc, wide, self.budget()), "strictly_above")

    def test_multiple_polynomial_is_equality(self):
        pc = [1, -3]                 # root 1/3
        pr = [1, -2, -3]             # (1-3x)(1+x)
        b = self.budget()
        self.assertEqual(compare_critical_roots(pc, root_interval(pc, 40, b),
                                                pr, root_interval(pr, 80, b), b), "equal")

    def test_exact_dyadic_root(self):
        pc = [1, -2]                 # root exactly 1/2, returned as [1/2, 1/2]
        pr = [1, -1, -2]             # (1-2x)(1+x)
        b = self.budget()
        ic = root_interval(pc, 80, b)
        self.assertEqual(ic[0], ic[1])
        self.assertEqual(compare_critical_roots(pc, ic, pr, root_interval(pr, 80, b), b), "equal")

    def test_close_distinct_roots_are_refined_not_inconclusive(self):
        # roots 1/3 and 1/3 + 2^-100: initial 80-bit brackets overlap
        n = 1 << 100
        pc = [1, -3]
        pr = [3 * n, -(9 * n + 9)]   # root n/(3n+3), about 2^-101 below 1/3
        b = self.budget()
        out = compare_critical_roots(pc, root_interval(pc, 32, b), pr, root_interval(pr, 32, b), b)
        self.assertEqual(out, "strictly_below")


if __name__ == "__main__":
    unittest.main()
