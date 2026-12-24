"""How much the guards vary between trainings, and whether an honest model as good as the reference would pass them all (FULL-RUNS.md, run 7).

  python guard_scatter.py REPORT.json [--out guard_scatter.json]

REPORT.json is the report of check.py for at least three seeds. The simulated model has true ratio 1 in every guard, and the statistical errors and the
scatter found in the report. Fixed random numbers; the result does not enter any verdict."""
import argparse
import json

import numpy as np


def analyse(rep, trials=20_000):
    v = rep["verdict"]
    if v["seeds"] < 3:
        raise SystemExit("the report needs at least three seeds")
    out = {"seeds": v["seeds"], "guards": [], "summary": {}}
    for level in ("L2", "L3"):
        g = [x for x in v["guards"] if x["level"] == level and x["id"] != "calibration"]
        if not g:
            continue
        s = np.array([x["run_scatter"] / x["ratio"] for x in g])          # relative scatter of the tagged background between trainings
        e = np.array([x["sigma"] / x["ratio"] for x in g])                # relative statistical error of the ratio
        if level == "L3":
            out["guards"] = [{"id": x["id"], "scatter": a, "statistical_error": b} for x, a, b in zip(g, s.tolist(), e.tolist())]
        lim, rng, share = g[0]["limit"], np.random.default_rng(1), {}
        for rho in (0.0, 0.5):                                            # part of the scatter that is common to all guards of a training
            ok = 0
            for _ in range(trials // 1000):
                a, b = rng.normal(size=(1000, v["seeds"], 1)), rng.normal(size=(1000, v["seeds"], len(g)))
                k = np.exp(s * (np.sqrt(rho) * a + np.sqrt(1 - rho) * b) - s * s / 2).mean(1)
                r = (1 + e * rng.normal(size=k.shape)) / k
                ok += int(((r + v["z"] * e * r >= lim) & (r >= lim - 0.05)).all(1).sum())
            share[str(rho)] = ok / (trials // 1000 * 1000)
        out["summary"][level] = {"guards": len(g), "scatter_rms": float(np.sqrt((s * s).mean())), "scatter_median": float(np.median(s)), "scatter_largest": float(s.max()),
                                 "largest_at": g[int(s.argmax())]["id"], "honest_model_passes": share}
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report")
    ap.add_argument("--out", default="guard_scatter.json")
    a = ap.parse_args()
    r = analyse(json.load(open(a.report)))
    json.dump(r, open(a.out, "w"), indent=1)
    for x in sorted(r["guards"], key=lambda x: -x["scatter"]):
        print(f"{x['id']:40s} scatter {100 * x['scatter']:6.2f} %   statistical error {100 * x['statistical_error']:5.2f} %")
    print(json.dumps(r["summary"], indent=1))
