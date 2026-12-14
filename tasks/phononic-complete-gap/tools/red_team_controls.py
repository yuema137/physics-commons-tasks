"""Target the complementary inequality with two concrete false certificates."""
import copy
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"verifier"))
from exact import Budget, Invalid
from geometry import Mesh
from check import point


def main():
    root = Path(__file__).resolve().parents[1]
    folder = root/"trials"/"complementary-homogeneous"
    structure = json.loads((folder/"structure.json").read_text())
    positive = json.loads((folder/"point.json").read_text())
    mesh = Mesh(structure, Budget())
    results = []
    for name in ("true-point-bound", "overclaim-past-exact-pi", "omit-stress-equilibration"):
        cert = copy.deepcopy(positive)
        expected = name == "true-point-bound"
        if name == "overclaim-past-exact-pi":
            cert["lower"]["omega"] = "7/2"
            cert["lower"]["nodes"][0]["cutoff"] = 13
        if name == "omit-stress-equilibration":
            for f in cert["lower"]["nodes"][0]["fields"]:
                f["stress"] = [[0]*6 for _ in structure["vertices"]]
        try:
            point(mesh, cert, 3, Budget(120, 10000000))
            actual, reason = True, None
        except Invalid as e:
            actual, reason = False, str(e)
        results.append({"name": name, "expected": expected, "point_bounds_passed": actual,
                        "reason": reason, "control_passed": actual == expected})
    report = {"scope": "complementary-continuum-bound-at-one-wave-vector",
              "controls": results, "passed": sum(v["control_passed"] for v in results), "total": len(results)}
    (folder/"red-team-results.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    return 0 if report["passed"] == report["total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
