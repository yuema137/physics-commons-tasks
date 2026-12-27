"""Runs the conformance cases.  python -I conformance/run.py [--brute]     --brute uses tests/brute.py instead of check.py"""
import json
import math
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "hardware"))
sys.path.insert(0, os.path.join(HERE, "..", "tests"))
sys.path.insert(0, os.path.join(HERE, "..", "example"))


def column(f):
    """Scores and menu decisions of a formula column, as Python integers in arrays."""
    import numpy as np
    p = 2147483647
    i = np.arange(1, f["n"] + 1, dtype=np.int64)
    return f["low"] + (i * f["a"] % p) % f["span"], ((i * f["b"] % p) % 100 < f["menu_percent"]).astype(np.uint8)


def close(x, y):
    if isinstance(y, dict):
        return isinstance(x, dict) and set(x) == set(y) and all(close(x[k], y[k]) for k in y)
    if isinstance(y, (list, tuple)):
        return isinstance(x, (list, tuple)) and len(x) == len(y) and all(map(close, x, y))
    if isinstance(x, bool) != isinstance(y, bool):
        return False
    if isinstance(x, float) or isinstance(y, float):
        return x is not None and y is not None and math.isclose(x, y, rel_tol=1e-12, abs_tol=1e-12)
    return x == y


def with_checker(k):
    import numpy as np
    import check as c
    if k["kind"] == "threshold":
        N, M, T = c.tails(np.array(k["score"]), np.array(k["V"]))
        m = [c.allowed(n, F(*k["alpha"])) for n in N]
        t = [c.threshold(T[r], m[r]) for r in range(21)]
        return {"N": N.tolist(), "menu": M.tolist(), "allowed": m, "t": t, "new": [int(T[r][t[r]]) for r in range(21)]}
    if k["kind"] == "bound":
        ok, b = c.bound_holds(F(*k["full"]), [F(*p) for p in k["parts"]], F(*k["limit"]))
        return {"holds": bool(ok), "bound": b}
    if k["kind"] == "judge":
        r = c.judge(k["seeds"], k["reference"], k["families"], k["declared"])
        return {"physics_level": r["physics_level"], "passed": r["passed"]}
    if k["kind"] == "guard":
        return c.guards(k["rows"], k["n_test"], k["n_run"])
    if k["kind"] == "evaluate":
        col = {n: column(f) for n, f in k["files"].items()}
        q = k["pileup"]
        pv = q["low"] + (np.arange(1, q["n"] + 1, dtype=np.int64) * q["a"] % 2147483647) % q["span"]
        return c.evaluate(lambda part, s: col[part + "/" + s][0], lambda part, s, what="v": pv if what == "pv" else col[part + "/" + s][1])
    if k["kind"] == "declared_seed":
        values = []
        for files in k["files"]:
            col = {n: column(f) for n, f in files.items()}
            values.append(c.choice_value(lambda part, s: col[part + "/" + s][0], lambda part, s: col[part + "/" + s][1]))
        return {"value": [[v.numerator, v.denominator] for v in values], "hardware_seed": c.declared_seed(k["seeds"], values),
                "t": [c.threshold(q[2][-1], c.allowed(q[0][-1], c.ALPHAS[c.MAIN])) for x in k["files"] for q in [c.tails(*(np.concatenate([column(x["valid/" + r])[i] for r in c.RUNS]) for i in (0, 1)))]]}
    if k["kind"] == "drawn_rows":
        from vectors import drawn_rows
        rows, width = drawn_rows(column(k["scores"])[0], k["thresholds"], k["draw_seed"])
        return {"rows": rows, "near_width": width}
    if k["kind"] == "verdict":
        return c.verdict(k["judgement"], k["guards"], k["deterministic"], k["n_seeds"], k["hardware"])
    if k["kind"] in ("manifest", "manifest_text"):
        try:
            return {"hardware_seed": c.check_manifest(k["manifest"] if k["kind"] == "manifest" else c.parse_manifest(k["text"] if "text" in k else bytes.fromhex(k["hex"]))), "accepted": True}
        except c.Refused:
            return {"accepted": False, "hardware_seed": None}
    if k["kind"] == "statement":
        return {"accepted": c.statement_fault(None if k["hex"] is None else bytes.fromhex(k["hex"]), k["method"]) is None}
    if k["kind"] == "layout":
        try:
            c.check_layout(k["names"], k["seeds"])
            return {"accepted": True}
        except c.Refused:
            return {"accepted": False}
    if k["kind"] == "fixed_rows":
        import rerun
        return {"kept": rerun.fixed_rows(k["rows"])}
    if k["kind"] == "score_files":
        try:
            _, sha, near = c.check_scores([{f: bytes.fromhex(v) for f, v in x.items()} for x in k["seeds"]], k["rows"], k["equal_runs_explained"])
            return {"accepted": True, "test_sha256": sha, "nearly_identical": near, "counted": c.counted_seeds(len(k["seeds"]), near)}
        except c.Refused:
            return {"accepted": False, "test_sha256": None, "nearly_identical": None, "counted": None}
    if k["kind"] == "hardware":
        from parse_reports import check_texts
        return {"status": check_texts(k["files"], k["events"], k["scores_sha256"], k["package"], k["core"])["status"].split(":")[0]}
    if k["kind"] == "core_text":
        from parse_reports import core_fault
        return {"accepted": core_fault(k["files"]) is None}
    if k["kind"] == "netlist":
        from parse_reports import netlist_fault
        return {"accepted": netlist_fault(k["netlist_json"], k["build"], k["events"], k["scores_sha256"], k["netlist_sha256"], k["simulation"]) is None}
    if k["kind"] == "netlist_rows":
        from vectors import netlist_rows
        return {"rows": netlist_rows(k["rows"])}
    if k["kind"] == "output":
        w = c.output(scores_verified=k["scores_verified"], hardware_verified=k["hardware_verified"], test_evaluations=k["test_evaluations"]) if k["refused"] else c.output(k["level"], k["score"], k["sample"], k["scores_verified"], k["hardware_verified"], k["test_evaluations"])
        return {"line": {x: v for x, v in w.items() if x != "message"}}
    import l1data
    if k["kind"] == "menu":
        try:
            return {"V": l1data.menu(k["columns"]).tolist()}
        except ValueError:
            return {"V": None}
    if k["kind"] == "sample":
        return {"kept": l1data.sample_rows(k["rows"]).tolist()}
    from l1data import COLS, INDEX, N_COL, canonical, value_hash
    from vectors import pack
    X = np.zeros((k["rows"], N_COL), np.int16)
    for r, name, v in k["nonzero"]:
        X[r, INDEX[name]] = v
    if k["kind"] == "network":
        import net
        return {"scores": net.score({x: np.array(v, np.int64) if isinstance(v, list) else v for x, v in k["model"].items()}, X).tolist()}
    if k["kind"] == "canonical":
        A = canonical(X)
        return {"nonzero": sorted([int(r), COLS[i][0], int(A[r, i])] for r, i in zip(*np.nonzero(A)))}
    return {"hex": [bytes(h).decode() for h in pack(X)], "value_hash_with_V_0_1_0": value_hash(X, [0, 1, 0])}


def main():
    if "--brute" in sys.argv:
        from brute import solve
    else:
        solve = with_checker
    bad = 0
    cases = json.load(open(os.path.join(HERE, "cases.json")))["cases"]
    for k in cases:
        got = solve(k)
        for key, want in k["expected"].items():
            if key != "bound_hex" and not close(got[key], want):
                bad += 1
                print("DIFFERENT", k["kind"], k["name"], key, got[key], want)
    print("%d cases, %d differences" % (len(cases), bad))
    return bad


if __name__ == "__main__":
    sys.exit(main() != 0)
