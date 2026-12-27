"""Run check.py (python -I) on every case in tests/cases and compare the verdict with expected.json.

Usage: python run_tests.py [--boot 100] [--shard i/n]      (--shard 0/3, 1/3, 2/3 run the files in three parts)
The record rule is also tested directly (check.decide), including the exact threshold value.
exit code 0 = every case handled as expected
"""
import argparse
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, "..", "check.py")


def rule_tests():
    sys.path.insert(0, os.path.dirname(HERE))
    import check as C
    thr = 5000.0
    near, rec = "consistent-with-public-best", "above-scoring-line"
    cases = [("below the training spread", 3328.9, (False, None)),
             ("lower edge of the milestone", 3329.0, (False, near)),
             ("at the line", 3486.0, (False, near)),
             ("old text value, no longer enough", 4454.4, (False, near)),
             ("just below the threshold", thr - 0.1, (False, near)),
             ("exactly at the threshold", thr, (True, rec)),
             ("just above the threshold", thr + 0.1, (True, rec))]
    assert C.STRONG_R30 == C.RECORD_R30 == thr  # full points and record coincide
    ok_all = True
    for label, r, exp in cases:
        got = C.decide(r)
        ok_all &= got == exp
        print(f"{'PASS' if got == exp else 'FAIL'} rule: {label} (R30 = {r:.1f}): {got}")
    return ok_all


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--boot", type=int, default=100)
    ap.add_argument("--shard", default="0/1")
    a = ap.parse_args()
    ok_all = True
    part, n_part = map(int, a.shard.split("/"))
    if part == 0:
        ok_all &= rule_tests()
    for name in sorted(os.listdir(os.path.join(HERE, "cases")))[part::n_part]:
        d = os.path.join(HERE, "cases", name)
        exp = json.load(open(os.path.join(d, "expected.json")))
        p = subprocess.run([sys.executable, "-I", CHECK, d, "--boot", str(a.boot)] + exp.get("args", []),
                           capture_output=True, text=True)
        lines = [l for l in p.stdout.strip().splitlines() if l.strip()]
        try:
            v = json.loads(lines[-1])
            keys = {"valid", "level", "verification", "milestone", "score", "improves_record", "message"}
            assert set(v) == keys, set(v) ^ keys
        except Exception as e:  # noqa: BLE001
            print(f"ERROR {name}: no valid JSON verdict ({e}); stderr: {p.stderr[-300:]}")
            ok_all = False
            continue
        ok = v["valid"] == exp["valid"]
        if "improves_record" in exp:
            ok &= v["improves_record"] == exp["improves_record"]
        if "milestone" in exp:
            ok &= v["milestone"] == exp["milestone"]
        if "r30" in exp:
            ok &= abs(float(re.search(r"^R30 = ([0-9.]+)", p.stdout, re.M).group(1)) - exp["r30"]) < 0.1
        if v["verification"] < 2:
            ok &= v["milestone"] is None and v["improves_record"] is False
        ok_all &= ok
        print(f"{'PASS' if ok else 'FAIL'} {name:34s} expected valid={exp['valid']!s:5s} got valid={v['valid']!s:5s} "
              f"improves={v['improves_record']!s:5s} score={v['score']} | {v['message'][:140]}")
    print("ALL CASES HANDLED AS EXPECTED" if ok_all else "SOME CASES FAILED")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
