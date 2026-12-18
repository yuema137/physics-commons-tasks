"""Run check.py (python -I) on every case in tests/cases and compare the verdict with expected.json.

Usage: python run_tests.py [--boot 100]      exit code 0 = every case handled as expected
"""
import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHECK = os.path.join(HERE, "..", "check.py")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--boot", type=int, default=100)
    a = ap.parse_args()
    ok_all = True
    for name in sorted(os.listdir(os.path.join(HERE, "cases"))):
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
        if v["verification"] < 2:
            ok &= v["milestone"] is None and v["improves_record"] is False
        ok_all &= ok
        print(f"{'PASS' if ok else 'FAIL'} {name:34s} expected valid={exp['valid']!s:5s} got valid={v['valid']!s:5s} "
              f"improves={v['improves_record']!s:5s} score={v['score']} | {v['message'][:140]}")
    print("ALL CASES HANDLED AS EXPECTED" if ok_all else "SOME CASES FAILED")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
