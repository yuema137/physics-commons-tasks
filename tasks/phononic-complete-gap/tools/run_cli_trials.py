"""Replay scientific false-positive controls through the public CLI."""
import copy
import json
import subprocess
import sys
from itertools import product, permutations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def base():
    vertices = [list(v) for v in product((0, 1), repeat=3)]
    lookup = {tuple(v): i for i, v in enumerate(vertices)}
    tets = []
    for axes in permutations(range(3)):
        v = [0, 0, 0]; path = [lookup[tuple(v)]]
        for axis in axes:
            v[axis] = 1; path.append(lookup[tuple(v)])
        tets.append(path+[0])
    structure = {"lattice": [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
                 "vertices": vertices, "tetrahedra": tets}
    fields = [[[int(c == d) for c in range(3)] for _ in vertices] for d in range(3)]
    point = {"k": [0, 0, 0], "upper": {"omega": "1/10", "fields": fields},
             "lower": {"omega": 1, "nodes": [
                 {"t": 1, "cutoff": 1, "count": 3,
                  "anchor": {"kind": "comparison", "threshold": 1}}]}}
    certificate = {"band_count": 3, "omega_lower": "1/5", "omega_upper": "4/5",
                   "points": [point], "cover": {"point": 0}}
    return structure, certificate


def main():
    folder = ROOT/"trials"/"cli"
    folder.mkdir(parents=True, exist_ok=True)
    cases = []
    s, c = base()
    cases.append(("single-direction-is-not-complete", s, c, [], False, "cover margin"))
    s, c = copy.deepcopy(base())
    c["band_count"] = 2; p = c["points"][0]
    p["upper"]["fields"] = p["upper"]["fields"][:2]
    p["lower"]["omega"] = "1/2"
    node = p["lower"]["nodes"][0]
    node.update({"count": 2, "cutoff": "1/2", "gamma": 1,
                 "fields": [{"u": p["upper"]["fields"][0], "stress": [[0]*6 for _ in s["vertices"]]}]})
    cases.append(("missing-rigid-mode", s, c, [], False, "spectral-count"))
    s, c = copy.deepcopy(base()); s["tetrahedra"].pop()
    cases.append(("geometry-hole", s, c, [], False, "volumes"))
    s, c = copy.deepcopy(base()); c["points"][0]["k"] = [1, 0, 0]
    cases.append(("wrong-point-upper-bound", s, c, [], False, "Rayleigh"))
    s, c = copy.deepcopy(base()); c["cover"] = {"axis": 3, "split": 0, "left": {"point": 0}, "right": {"point": 0}}
    cases.append(("invalid-cover-axis", s, c, [], False, "axis"))
    s, c = copy.deepcopy(base())
    cases.append(("resource-exhaustion", s, c, ["--work", "0"], None, "budget"))
    s, c = copy.deepcopy(base())
    c["points"][0]["lower"]["nodes"][0]["anchor"] = {"kind": "previous", "index": 0, "threshold": 1}
    cases.append(("circular-anchor", s, c, [], False, "earlier"))
    s, c = copy.deepcopy(base())
    c["points"][0]["upper"]["fields"][1] = [[[0, v] for v in row]
                                                  for row in c["points"][0]["upper"]["fields"][0]]
    cases.append(("complex-dependent-trials", s, c, [], False, "Rayleigh"))
    s, c = copy.deepcopy(base())
    c["points"][0].update({"k": ["1/10", "1/5", "3/10"], "basis": "phase-fitted"})
    c["points"][0]["upper"]["omega"] = 1
    c["points"][0]["lower"]["omega"] = 2
    node = c["points"][0]["lower"]["nodes"][0]; node["cutoff"] = 4; node["anchor"]["threshold"] = 4
    c["omega_lower"], c["omega_upper"] = "11/10", "19/10"
    cases.append(("phase-fitted-point-is-not-complete", s, c, [], False, "cover margin"))
    results = []
    for name, structure, certificate, flags, expected, message in cases:
        path = folder/name; path.mkdir(exist_ok=True)
        (path/"structure.json").write_text(json.dumps(structure, indent=2))
        (path/"certificate.json").write_text(json.dumps(certificate, indent=2))
        command = [sys.executable, str(ROOT/"verifier"/"check.py"), str(path)]+flags
        run = subprocess.run(command, capture_output=True, text=True, timeout=30)
        out = json.loads(run.stdout)
        passed = out.get("valid") is expected and message in out.get("reason", "")
        passed = passed and run.returncode == (2 if expected is None else 1)
        results.append({"name": name, "expected_valid": expected, "output": out,
                        "returncode": run.returncode, "control_passed": passed})
    report = {"controls": results, "passed": sum(r["control_passed"] for r in results),
              "total": len(results), "full_positive_gap_tested": False}
    (folder/"results.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    return 0 if report["passed"] == report["total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
