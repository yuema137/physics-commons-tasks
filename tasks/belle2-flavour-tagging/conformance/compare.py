"""Compare a report with an expected report, using the tolerances of SCORING.md section 9. Standard library only.

Usage:  python -I conformance/compare.py report.json conformance/cases/<case>/expected.json
"""
import json
import math
import sys


def tolerance(key):
    """(absolute, relative) tolerance for a float value."""
    last = key.rsplit(".", 1)[-1]
    if key.startswith("cal_") or ".cal_" in key:
        return 1e-8, 1e-8
    if key == "G.lower":
        return 1e-9, 0.0
    if last in ("err", "sigma", "t"):
        return 1e-12, 1e-9
    return 1e-11, 0.0


def number(x):
    if isinstance(x, dict):
        return float.fromhex(x["hex"])
    return x


def differences(got, want):
    out = []
    for k in sorted(set(got) | set(want)):
        if k in ("notes", "official_truth"):
            continue
        if k not in got or k not in want:
            out.append(f"{k}: only in {'report' if k in got else 'expected'}")
            continue
        g, w = number(got[k]), number(want[k])
        if isinstance(w, float) and isinstance(g, (int, float)) and not isinstance(g, bool):
            a, r = tolerance(k)
            if not math.isfinite(g) or abs(g - w) > max(a, r * abs(w)):
                out.append(f"{k}: {g!r}, expected {w!r}")
        elif type(g) is not type(w) or g != w:
            out.append(f"{k}: {g!r}, expected {w!r}")
    return out


if __name__ == "__main__":
    with open(sys.argv[1]) as f, open(sys.argv[2]) as h:
        bad = differences(json.load(f), json.load(h))
    print("\n".join(bad) or "conforming")
    sys.exit(bool(bad))
