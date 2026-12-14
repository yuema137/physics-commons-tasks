#!/usr/bin/env python3
"""Replay a diagnostic single-wave-vector certificate, not a global solution."""
import argparse
import json
import sys
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"verifier"))
from exact import Budget, Invalid, Unresolved
from geometry import Mesh
from check import point, no_duplicates


def main():
    p = argparse.ArgumentParser()
    p.add_argument("directory", type=Path)
    p.add_argument("--seconds", type=float, default=120)
    args = p.parse_args()
    start = time.monotonic()
    budget = Budget(args.seconds, 10000000)
    try:
        mesh = Mesh(json.loads((args.directory/"structure.json").read_text(), object_pairs_hook=no_duplicates), budget)
        cert = json.loads((args.directory/"point.json").read_text(), object_pairs_hook=no_duplicates)
        j = cert.get("diagnostic_band_count", 3)
        if type(j) is not int or j < 1:
            raise Invalid("invalid diagnostic band count")
        k, u, l = point(mesh, cert, j, budget)
        result = {"scope": "one-wave-vector", "point_bounds_verified": True,
                  "band_count": j, "k": [str(x) for x in k],
                  "omega_j_upper": str(u), "omega_j_plus_one_lower": str(l),
                  "work_units": budget.used, "seconds": time.monotonic()-start}
        status = 0
    except Unresolved as e:
        result = {"scope":"one-wave-vector", "point_bounds_verified":None, "reason":str(e)}
        status = 2
    except (Invalid, ValueError, KeyError, TypeError, IndexError, OSError) as e:
        result = {"scope":"one-wave-vector", "point_bounds_verified":False, "reason":str(e)}
        status = 1
    print(json.dumps(result, sort_keys=True))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
