#!/usr/bin/env python3
"""Check a graph and a strict improvement over evaluator-owned references.

Only status=target_met (exit 0) completes the construction target. The evaluator
uses its bundled frozen literature references; unfinished candidate benchmarks
cannot award research completion.
"""
import argparse
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

from ising_core import Budget, Exhausted, Invalid, compare_critical_roots, verify as verify_temperature

ROOT = Path(__file__).resolve().parents[1]
BENCHMARK = ROOT / "benchmarks" / "benchmark.json"


SCHEMAS = ("ising-construction-benchmark-v2", "ising-construction-benchmark-v3")
# v3 references carry a provenance layer: "published" (a public construction,
# reported as the best known result) or "internal" (a disclosed internal search
# result, not a published record). The target requires beating every reference.
PROVENANCE = ("published", "internal")


class BenchmarkUnavailable(Exhausted):
    """Evaluator infrastructure cannot support a scientific verdict."""


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(262144), b""):
            h.update(chunk)
    return h.hexdigest()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Invalid("duplicate JSON field")
        result[key] = value
    return result


def parse_integer(token):
    if len(token) > 2500:
        raise Exhausted("integer token exceeds arithmetic budget")
    return int(token)


def read_json(path):
    if path.stat().st_size > 16777216:
        raise Exhausted("input exceeds 16 MiB file budget")
    return json.loads(path.read_text(), object_pairs_hook=unique_object,
                      parse_int=parse_integer,
                      parse_constant=lambda x: (_ for _ in ()).throw(Invalid("nonfinite JSON constant")))


def trusted_json(path):
    try:
        return read_json(path)
    except (Invalid, ValueError, KeyError, TypeError, OSError, OverflowError, RecursionError) as exc:
        raise BenchmarkUnavailable("cannot read evaluator benchmark data: " + str(exc)) from exc


def trusted_sha256(path):
    try:
        return sha256(path)
    except OSError as exc:
        raise BenchmarkUnavailable("cannot read evaluator benchmark artifact: " + str(exc)) from exc


def compare_weights(candidate, reference):
    """Temperature increases strictly when the critical weight decreases."""
    lo, hi = map(Fraction, candidate)
    rlo, rhi = map(Fraction, reference)
    if not (0 < lo <= hi < 1 and 0 < rlo <= rhi < 1):
        raise Invalid("critical-weight interval outside (0,1)")
    if hi < rlo:
        return "strictly_above"
    if lo > rhi:
        return "strictly_below"
    return "not_separated"


def evaluate(data, benchmark_path=BENCHMARK, budget=None):
    """benchmark_path is trusted evaluator configuration, never a submission field."""
    budget = budget or Budget()
    benchmark_path = Path(benchmark_path).resolve()
    benchmark_sha256 = trusted_sha256(benchmark_path)
    benchmark = trusted_json(benchmark_path)
    if trusted_sha256(benchmark_path) != benchmark_sha256:
        raise BenchmarkUnavailable("evaluator benchmark changed while reading")
    if not isinstance(benchmark, dict) or benchmark.get("schema") not in SCHEMAS:
        raise BenchmarkUnavailable("unsupported evaluator benchmark schema")
    budgets = benchmark.get("q_budgets")
    if not isinstance(budgets, list) or not budgets or any(type(x) is not int for x in budgets):
        raise BenchmarkUnavailable("malformed evaluator budget list")
    q = data.get("q_budget") if isinstance(data, dict) else None
    if type(q) is not int or q not in budgets:
        raise Invalid("q_budget must be one of the evaluator benchmark budgets")
    # None of these values may override evaluator configuration.
    if any(k in data for k in ("benchmark", "threshold", "reference", "target_temperature")):
        raise Invalid("reference thresholds are evaluator-owned, not submission fields")

    result = verify_temperature(data, budget)
    result["admissible"] = True
    result["critical_temperature_verified"] = True
    # Top-level validity belongs to the submitted answer to this research task.
    # Graph validity is retained separately, so generic validity consumers cannot
    # mistake a known reference for a completed improvement.
    result["valid"] = None
    result["benchmark_id"] = benchmark.get("id")
    result["benchmark_sha256"] = benchmark_sha256
    result["research_target_met"] = None
    result["status"] = "inconclusive"

    entries = benchmark.get("entries")
    if not isinstance(entries, dict) or not isinstance(entries.get(str(q)), dict):
        raise BenchmarkUnavailable("missing or malformed evaluator budget entry")
    entry = entries[str(q)]
    references = entry.get("references", [])
    if not isinstance(references, list):
        raise BenchmarkUnavailable("malformed evaluator reference list")
    result["reference_comparisons"] = []
    for ref in references:
        if not isinstance(ref, dict) or any(k not in ref for k in ("network", "sha256", "id", "source")):
            raise BenchmarkUnavailable("malformed evaluator reference entry")
        if any(type(ref[k]) is not str for k in ("network", "sha256", "id")):
            raise BenchmarkUnavailable("malformed evaluator reference identity")
        relative = Path(ref["network"])
        path = (benchmark_path.parent / relative).resolve()
        if relative.is_absolute() or benchmark_path.parent not in path.parents:
            raise BenchmarkUnavailable("reference must stay in the evaluator benchmark directory")
        before = trusted_sha256(path)
        if before != ref["sha256"]:
            raise BenchmarkUnavailable("frozen reference network hash mismatch")
        graph = trusted_json(path)
        if not isinstance(graph, dict):
            raise BenchmarkUnavailable("reference network must be an object")
        # The category is a maximum-neighbour budget, not an exact degree.
        graph["q_budget"] = q
        graph["precision_bits"] = data.get("precision_bits", 80)
        try:
            checked = verify_temperature(graph, budget)
        except Invalid as exc:
            raise BenchmarkUnavailable("evaluator reference cannot be verified: " + str(exc)) from exc
        if trusted_sha256(path) != before:
            raise BenchmarkUnavailable("reference network changed during checking")
        # Exact algebraic comparison of the two critical roots. Equal roots can
        # come from different polynomials (for example any supercell of a
        # reference), so equality is decided by a common factor with a root in
        # both isolating intervals, not by identical coefficient lists.
        comparison = compare_critical_roots(
            result["critical_polynomial"], result["critical_weight_interval"],
            checked["critical_polynomial"], checked["critical_weight_interval"], budget)
        provenance = ref.get("provenance", "published")
        if provenance not in PROVENANCE:
            raise BenchmarkUnavailable("unknown reference provenance")
        result["reference_comparisons"].append({
            "id": ref["id"], "source": ref["source"], "provenance": provenance,
            "actual_max_degree": checked["actual_max_degree"],
            "critical_weight_interval": checked["critical_weight_interval"],
            "theta_interval": checked["theta_interval"],
            "comparison": comparison,
        })

    if trusted_sha256(benchmark_path) != benchmark_sha256:
        raise BenchmarkUnavailable("evaluator benchmark changed during checking")

    # A control reference is not silently promoted to the strongest literature
    # baseline. Pending references must not earn a scientific-completion verdict.
    frozen = (benchmark.get("status") == "frozen" and
              entry.get("literature_review_complete") is True and bool(references))
    if not frozen:
        result["reason"] = "literature benchmark not yet frozen for this budget"
        result["benchmark_status"] = "pending"
        return result
    result["benchmark_status"] = "frozen"
    comparisons = [x["comparison"] for x in result["reference_comparisons"]]
    for layer in PROVENANCE:
        layer_comparisons = [x["comparison"] for x in result["reference_comparisons"]
                             if x["provenance"] == layer]
        if layer_comparisons:
            result["exceeds_all_" + layer + "_references"] = all(
                c == "strictly_above" for c in layer_comparisons)
    # Optional evaluator-owned margin (v3): the certified candidate temperature
    # must exceed the strongest reference's certified upper bound by at least
    # this many units of kB*T/J, so that re-rounding a reference or one-step
    # edits of it do not complete the task.
    margin = entry.get("minimum_margin_theta", "0")
    if type(margin) is not str:
        raise BenchmarkUnavailable("malformed evaluator margin")
    try:
        margin = Fraction(margin)
    except (ValueError, ZeroDivisionError) as exc:
        raise BenchmarkUnavailable("malformed evaluator margin") from exc
    if margin < 0:
        raise BenchmarkUnavailable("negative evaluator margin")
    strongest = max(Fraction(x["theta_interval"][1]) for x in result["reference_comparisons"])
    required = strongest + margin
    result["minimum_margin_theta"] = str(margin)
    result["required_theta_lower_bound"] = str(required)
    margin_met = Fraction(result["theta_interval"][0]) > required
    margin_failed = Fraction(result["theta_interval"][1]) <= required
    if all(c == "strictly_above" for c in comparisons) and margin_met:
        result["status"] = "target_met"
        result["research_target_met"] = True
        result["valid"] = True
    elif any(c in ("equal", "strictly_below") for c in comparisons) or margin_failed:
        result["status"] = "target_not_met"
        result["research_target_met"] = False
        result["valid"] = False
        result["reason"] = ("no improvement over every evaluator reference construction by the required margin "
                            "at this budget")
    else:
        result["reason"] = "critical-temperature intervals overlap; increase precision or improve the construction"
    result["work_used"] = budget.used
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("submission", type=Path)
    parser.add_argument("--work-limit", type=int, default=5000000)
    parser.add_argument("--seconds", type=float, default=120)
    args = parser.parse_args()
    try:
        if args.work_limit < 1 or args.seconds <= 0:
            raise Invalid("positive resource budgets required")
        result = evaluate(read_json(args.submission / "network.json"), budget=Budget(args.work_limit, args.seconds))
    except Exhausted as exc:
        result = {"status": "inconclusive", "valid": None, "admissible": None, "research_target_met": None, "reason": str(exc)}
    except (Invalid, ValueError, KeyError, TypeError, OSError, OverflowError, RecursionError) as exc:
        result = {"status": "invalid", "valid": False, "admissible": False, "research_target_met": False, "reason": str(exc)}
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "target_met" else 2 if result["status"] == "inconclusive" else 1


if __name__ == "__main__":
    sys.exit(main())
