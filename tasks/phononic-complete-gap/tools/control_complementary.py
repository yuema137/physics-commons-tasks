"""A nontrivial continuum lower-bound control, not a global band-gap solution."""
import json
import math
from pathlib import Path
from fractions import Fraction as F
from numerical import grid_mesh
from geometry import Mesh
from exact import Budget
from check import point


def build(n=16, gamma=10):
    data = grid_mesh((n, 2, 2), lattice=[[2, 0, 0], [0, 1, 0], [0, 0, 1]], homogeneous=True)
    mesh = Mesh(data, Budget())
    fields = []
    for component in (1, 2):
        for trig in ("sin", "cos"):
            u, stress = [], []
            for vertex in mesh.vertices:
                theta = 2*math.pi*float(vertex[0])
                value = math.sin(theta) if trig == "sin" else math.cos(theta)
                derivative = math.pi*(math.cos(theta) if trig == "sin" else -math.sin(theta))
                uv, sv = [0]*3, [0]*6
                uv[component] = format(value, ".10f")
                sv[3 if component == 1 else 4] = format(derivative/(math.pi**2+gamma), ".10f")
                # Periodic seam values must agree exactly, not approximately.
                if vertex[0] == 1:
                    uv[component] = "0.0000000000" if trig == "sin" else "1.0000000000"
                    sv[3 if component == 1 else 4] = format((math.pi if trig == "sin" else 0)/(math.pi**2+gamma), ".10f")
                u.append(uv); stress.append(sv)
            fields.append({"u": u, "stress": stress})
    constants = [[[int(c == d) for c in range(3)] for _ in mesh.vertices] for d in range(3)]
    cert = {"k": [0, 0, 0], "upper": {"omega": "1/10", "fields": constants},
            "lower": {"omega": "5/2", "nodes": [
                {"t": 1, "cutoff": 7, "count": 3, "gamma": gamma,
                 "anchor": {"kind": "comparison", "threshold": 15}, "fields": fields}]}}
    return data, cert


def main():
    import time
    folder = Path(__file__).resolve().parents[1]/"trials"/"complementary-homogeneous"
    folder.mkdir(parents=True, exist_ok=True)
    data, cert = build()
    (folder/"structure.json").write_text(json.dumps(data, indent=2))
    (folder/"point.json").write_text(json.dumps(cert, indent=2))
    mesh = Mesh(data, Budget())
    start = time.monotonic()
    budget = Budget(300, 10000000)
    try:
        k, u, l = point(mesh, cert, 3, budget)
        result = {"point_bound_passed": True, "global_gap_verified": False,
                  "k": [str(x) for x in k], "omega3_upper": str(u), "omega4_lower": str(l),
                  "known_exact_omega4": "pi", "work_units": budget.used,
                  "seconds": time.monotonic()-start}
    except Exception as e:
        result = {"point_bound_passed": False, "global_gap_verified": False,
                  "exception": type(e).__name__, "reason": str(e), "seconds": time.monotonic()-start}
    (folder/"result.json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
