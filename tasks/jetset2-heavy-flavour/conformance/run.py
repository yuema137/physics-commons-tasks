"""Compare the reference implementation with vectors.json. An implementation in another language does the same comparison.

Integers, strings, booleans and nulls must be equal. Hexadecimal floats: exact for the kinds `scores` and `counting`, otherwise
|a - b| <= 1e-10 * max(1, |b|), and 1e-9 for calibration values. The rule number of a refusal is compared too."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compute  # noqa: E402


def same(a, b, tol, path=""):
    if isinstance(b, dict):
        return isinstance(a, dict) and set(a) == set(b) and all(same(a[k], b[k], 1e-9 if k == "calibration" else tol, path + "/" + k) for k in b)
    if isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(b) and all(same(x, y, tol, path) for x, y in zip(a, b))
    if isinstance(b, str) and (b.lstrip("-").startswith("0x") or b in ("inf", "nan")):
        if a == b or a is None:
            return a == b
        x, y = float.fromhex(a), float.fromhex(b)
        return x == y or abs(x - y) <= tol * max(1.0, abs(y))
    return type(a) is type(b) and a == b


def main():
    bad = 0
    cases = json.load(open(os.path.join(HERE, "vectors.json")))["cases"]
    for c in cases:
        try:
            ok = same(json.loads(json.dumps(compute.KINDS[c["kind"]](c["input"]))), c["expected"], 0.0 if c["kind"] in ("scores", "counting") else 1e-9 if c["kind"] == "calibration" else 1e-10)
        except Exception as e:                                    # a crash is a failed case
            ok = False
            print(type(e).__name__, e)
        if not ok:
            bad += 1
            print("FAIL", c["kind"], c["name"])
    print(f"{len(cases) - bad} of {len(cases)} cases passed")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
