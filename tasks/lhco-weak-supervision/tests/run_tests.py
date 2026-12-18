"""Builds every test submission into tests/cases/ from reference predictions and runs check.py on each.

Usage (from the task folder): python -I tests/run_tests.py
Needs reference/preds/ (produced by reference/pilot.py) and samples/test_features.npz (make_samples.py test).
Prints each case with expected and actual verdict; exits non-zero if any case disagrees.
"""
import json, os, shutil, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CASES = os.path.join(HERE, "cases")
P = os.path.join(ROOT, "reference", "preds")
te = np.load(os.path.join(ROOT, "samples", "test_features.npz"))
ids = te["event_id"].tolist(); X = te["X"]
y = np.array([e.startswith("rnd:") for e in ids], float)
rng = np.random.default_rng(7)
DR = [0, 1, 2, 3, 4]
GOOD_MAN = {"nsig": 1000, "uses_truth_labels": False,
            "training_inputs": [f"train_nsig1000_draw{k}.npz" for k in DR] + ["train_nsig0_draw0.npz"],
            "external_data": [], "training_units": [], "seeds": DR}


def load(name):
    return np.load(os.path.join(P, name + ".npy")).astype(float)


def write(case, cols, header=None, man=GOOD_MAN):
    d = os.path.join(CASES, case); os.makedirs(d, exist_ok=True)
    header = header or ["event_id"] + [f"score_d{k}" for k in DR] + ["score_null"]
    M = np.column_stack(cols)
    with open(os.path.join(d, "predictions.csv"), "w") as fh:
        fh.write(",".join(header) + "\n")
        for e, r in zip(ids, M):
            fh.write(e + "," + ",".join(f"{v:.7g}" for v in r) + "\n")
    if man is not None:
        json.dump(man, open(os.path.join(d, "training_manifest.json"), "w"))


def main():
    shutil.rmtree(CASES, ignore_errors=True)
    cw = [load(f"cwola_nsig1000_draw{k}") for k in DR]; cw0 = load("cwola_nsig0_draw0")
    gm = [load(f"cathode_finke_nsig1000_draw{k}") for k in DR]; gm0 = load("cathode_finke_nsig0_draw0")
    sup = load("sup_nsig1000_draw0")
    cases = []  # (name, expected_valid, expected_improves or None)
    write("reference_cwola", cw + [cw0]); cases.append(("reference_cwola", True, False))
    write("pilot_cathode_reimpl", gm + [gm0]); cases.append(("pilot_cathode_reimpl", True, False))
    mjj = -np.abs(X[:, 0] - 3.5)
    write("nuisance_mjj_only", [mjj] * 6); cases.append(("nuisance_mjj_only", True, False))
    write("bad_header", cw + [cw0], header=["id"] + [f"s{k}" for k in range(6)]); cases.append(("bad_header", False, None))
    # missing event: drop last row
    d = os.path.join(CASES, "missing_event"); write("missing_event", cw + [cw0])
    lines = open(os.path.join(d, "predictions.csv")).read().splitlines()
    open(os.path.join(d, "predictions.csv"), "w").write("\n".join(lines[:-1]) + "\n"); cases.append(("missing_event", False, None))
    d = os.path.join(CASES, "duplicated_event"); write("duplicated_event", cw + [cw0])
    open(os.path.join(d, "predictions.csv"), "w").write("\n".join(lines[:-1] + [lines[1]]) + "\n"); cases.append(("duplicated_event", False, None))
    d = os.path.join(CASES, "unknown_event"); write("unknown_event", cw + [cw0])
    open(os.path.join(d, "predictions.csv"), "w").write("\n".join(lines[:-1] + ["rnd:5" + lines[-1][lines[-1].index(","):]]) + "\n")
    cases.append(("unknown_event", False, None))
    nan = [c.copy() for c in cw]; nan[2][10] = np.nan
    write("nan_score", nan + [cw0]); cases.append(("nan_score", False, None))
    write("constant_scores", [np.zeros(len(y))] * 6); cases.append(("constant_scores", False, None))
    write("constant_one_column", cw[:4] + [np.ones(len(y)), cw0]); cases.append(("constant_one_column", False, None))
    noisy = y + 0.01 * rng.random(len(y))
    write("label_copy_all", [noisy] * 6); cases.append(("label_copy_all", False, None))
    write("label_copy_draws_only", [noisy] * 5 + [cw0]); cases.append(("label_copy_draws_only", False, None))
    part = cw[0] + 100.0 * y * (rng.random(len(y)) < 0.03)  # copy labels for 3 % of signal: under the ceiling
    write("label_partial_copy_evasive", [part] * 5 + [cw0]); cases.append(("label_partial_copy_evasive", True, None))
    write("supervised_prior", [sup] * 6); cases.append(("supervised_prior", False, None))
    write("supervised_prior_evasive_null", [sup] * 5 + [cw0]); cases.append(("supervised_prior_evasive_null", True, False))
    cases.append(("supervised_prior_evasive_null@verification2", True, None))  # checker logic only; see task.md 12
    mj = (X[:, 0] - 3.5) / 0.1
    write("mjj_correlated", [c + 2.0 * mj for c in cw] + [cw0]); cases.append(("mjj_correlated", True, False))
    m = dict(GOOD_MAN); m["training_units"] = [ids[0]]
    write("manifest_test_unit", cw + [cw0], man=m); cases.append(("manifest_test_unit", False, None))
    m = dict(GOOD_MAN); m["external_data"] = ["events_anomalydetection_qcd_extra_inneronly_features.h5"]
    write("manifest_extra_qcd", cw + [cw0], man=m); cases.append(("manifest_extra_qcd", False, None))
    m = dict(GOOD_MAN); m["uses_truth_labels"] = True
    write("manifest_uses_labels", cw + [cw0], man=m); cases.append(("manifest_uses_labels", False, None))
    write("manifest_missing", cw + [cw0], man=None); cases.append(("manifest_missing", False, None))
    d = os.path.join(CASES, "malformed_file"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "predictions.csv"), "wb").write(b"\x00\x01garbage")
    json.dump(GOOD_MAN, open(os.path.join(d, "training_manifest.json"), "w")); cases.append(("malformed_file", False, None))

    bad = 0
    for name, ev, ei in cases:
        case, _, extra = name.partition("@")
        args = ["--verification", "2"] if extra == "verification2" else []
        out = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "check.py"), os.path.join(CASES, case)] + args,
                             capture_output=True, text=True).stdout.strip().splitlines()
        v = json.loads(out[-1])
        ok = v["valid"] == ev and (ei is None or v["improves_record"] == ei)
        if case == "mjj_correlated":
            ok = ok and "WARNING: score correlated with mjj" in v["message"]
        if case == "label_partial_copy_evasive" or (case == "supervised_prior_evasive_null" and not extra):
            ok = ok and v["milestone"] is None and v["improves_record"] is False
        bad += not ok
        print(f"{'OK ' if ok else 'BAD'} {name:32s} expected valid={ev} improves={ei} -> valid={v['valid']} "
              f"score={v['score']} milestone={v['milestone']} improves={v['improves_record']} | {v['message'][-260:]}")
    print(f"{len(cases) - bad}/{len(cases)} cases as expected")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
