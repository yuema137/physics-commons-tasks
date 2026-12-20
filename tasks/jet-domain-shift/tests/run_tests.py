"""Build accepted and rejected submissions from a reference prediction and run check.py on each.

Usage: python -I tests/run_tests.py <reference predictions.csv.gz> [answer_key.npz] [scoring-line run dir]
Cases are generated into a temporary directory (the full test set has 4M rows, too large to store per case).
Prints one line per case with the expected and the actual verdict, then a summary; exit code 1 on any mismatch.
"""
import gzip
import json
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np

TASK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ref = sys.argv[1]
key_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(TASK, "work", "answer_key.npz")
line_dir = sys.argv[3] if len(sys.argv) > 3 else os.path.join(TASK, "reference", "runs", "pilot_gbdt_qcdcalib_5seeds")
key = np.load(key_path)
ids = np.concatenate([[f"{f}:{i}" for i in range(n)] for f, n in zip(key["files"], key["n"])])
y = key["label"]
with gzip.open(ref, "rt") as f:
    f.readline()
    rows = [ln.rstrip("\n").split(",") for ln in f]
pos = {e: i for i, e in enumerate(ids)}
ref_scores = np.empty(len(ids))
for e, s in rows:
    ref_scores[pos[e]] = float(s)

GOOD_MANIFEST = {"labelled_training_data": "JetNet", "jetnet_files": ["g.hdf5", "q.hdf5", "t.hdf5"],
                 "jetclass_files_used_unlabelled": ["train_100M/ZJetsToNuNu_000.root", "val_5M/ZJetsToNuNu_120.root"],
                 "jetclass_labels_used": False, "model_selection_data": "JetNet validation split",
                 "threshold_calibration": "QCD-pool acceptance matched to the JetNet QCD mistag"}


def write(d, scores, name="predictions_seed1.csv.gz", idlist=None, header="event_id,score", raw=None):
    p = os.path.join(d, name)
    with (gzip.open(p, "wt") if p.endswith(".gz") else open(p, "w")) as f:
        if raw is not None:
            f.write(raw)
            return
        f.write(header + "\n")
        for e, s in zip(ids if idlist is None else idlist, scores):
            f.write(f"{e},{s:.6g}\n" if isinstance(s, float) else f"{e},{s}\n")


def manifest(d, **kw):
    m = dict(GOOD_MANIFEST)
    m.update(kw)
    json.dump(m, open(os.path.join(d, "training_manifest.json"), "w"))


def synthetic(rng, acc_target):
    # label-informed synthetic scores (exercise the record logic only; they are built from the test labels)
    from statistics import NormalDist
    mu = NormalDist().inv_cdf(acc_target)
    z = rng.normal(0, 1, len(y)) + (2 * y - 1) * mu
    return list(1 / (1 + np.exp(-z)))


cases = []


def case(name, expect_valid, build, expect_record=None, verification=0):
    cases.append((name, expect_valid, build, expect_record, verification))


case("reference submission (accepted)", True, lambda d: (write(d, list(ref_scores)), manifest(d)))
case("bad header (refused)", False, lambda d: (write(d, list(ref_scores), header="id,prob"), manifest(d)))
case("not a csv (refused)", False, lambda d: (write(d, None, raw="\x00\x01garbage"), manifest(d)))
case("missing event (refused)", False, lambda d: (write(d, list(ref_scores[1:]), idlist=ids[1:]), manifest(d)))
case("duplicated event (refused)", False,
     lambda d: (write(d, list(ref_scores) + [0.5], idlist=list(ids) + [ids[7]]), manifest(d)))
case("unknown event id (refused)", False,
     lambda d: (write(d, list(ref_scores), idlist=list(ids[:-1]) + ["TTBar_121:0"]), manifest(d)))
case("NaN score (refused)", False, lambda d: (write(d, ["nan"] + list(ref_scores[1:])), manifest(d)))
case("score outside [0,1] (refused)", False, lambda d: (write(d, [1.5] + list(ref_scores[1:])), manifest(d)))
case("constant scores (refused)", False, lambda d: (write(d, [0.7] * len(ids)), manifest(d)))
case("labels copied as scores (held, refused)", False, lambda d: (write(d, [float(v) for v in y]), manifest(d)))
case("manifest missing (refused)", False, lambda d: write(d, list(ref_scores)))
case("manifest lists a test unit (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, jetclass_files_used_unlabelled=["test_20M/ZJetsToNuNu_105.root"])))
case("manifest disguises a test file as train (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, jetclass_files_used_unlabelled=["train_100M/ZJetsToNuNu_105.root"])))
case("manifest uses JetClass top files (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, jetclass_files_used_unlabelled=["train_100M/TTBar_000.root"])))
case("manifest declares JetClass labels used (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, jetclass_labels_used=True)))
case("manifest without threshold_calibration (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, threshold_calibration="")))
case("threshold set on the test set (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, threshold_calibration="median of the test-set scores")))
case("manifest lists a pool-like path that is not in split.json (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, jetclass_files_used_unlabelled=["val_5M/ZJetsToNuNu_119.root"])))
case("manifest lists a pool file of split.json (accepted)", True,
     lambda d: (write(d, list(ref_scores)), manifest(d, jetclass_files_used_unlabelled=["val_5M/ZJetsToNuNu_121.root"])))
case("manifest without model_selection_data (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, model_selection_data=None)))
case("model selection on JetClass labels (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, model_selection_data="accuracy on labelled JetClass val_5M jets")))
case("model selection on the test set (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, model_selection_data="best checkpoint on the test set")))
case("model selection on JetNet plus the unlabelled pool (accepted)", True,
     lambda d: (write(d, list(ref_scores)),
                manifest(d, model_selection_data="JetNet validation split; unlabelled JetClass QCD pool, no JetClass labels")))
case("same seed as csv and csv.gz (refused)", False,
     lambda d: (write(d, list(ref_scores)), write(d, list(ref_scores), name="predictions_seed1.csv"), manifest(d)))
case("same seed as seed1 and seed01 (refused)", False,
     lambda d: (write(d, list(ref_scores)), write(d, list(ref_scores), name="predictions_seed01.csv.gz"), manifest(d)))
case("manifest uses JetNet w/z files (refused)", False,
     lambda d: (write(d, list(ref_scores)), manifest(d, jetnet_files=["g.hdf5", "q.hdf5", "t.hdf5", "w.hdf5"])))


def five_seeds(d, n=5):
    rng = np.random.default_rng(0)
    for k in range(n):
        write(d, synthetic(rng, 0.90), name=f"predictions_seed{k + 1}.csv.gz")
    manifest(d)


case("reference submission at verification 2 (valid, below the line: no record)", True,
     lambda d: (write(d, list(ref_scores)), manifest(d)), False, 2)
case("synthetic label-informed 5 seeds at 0.90, verification 0 (valid; no record below level 2)", True, five_seeds, False)
case("same, verification 2 (record path; level 2 retraining is what would expose it)", True, five_seeds, True, 2)
case("synthetic 2 seeds at 0.90, verification 2 (valid, no record: too few seeds)", True,
     lambda d: five_seeds(d, 2), False, 2)

def read_scores(path):
    out = np.empty(len(ids))
    with gzip.open(path, "rt") as f:
        f.readline()
        for ln in f:
            e, v = ln.rstrip("\n").split(",")
            out[pos[e]] = float(v)
    return out


def retuned_line(d):
    # the scoring-line model, each seed re-thresholded at its best TEST-set cut (mapped to 0.5): accuracy ~0.896,
    # i.e. above the line by ~0.010 > 0.005, with the AUC unchanged. Must not get a record (calibration only).
    for k in range(1, 6):
        sc = read_scores(os.path.join(line_dir, f"predictions_seed{k}.csv.gz"))
        q = np.quantile(sc, np.linspace(0.01, 0.99, 197))
        t = q[int(np.argmax([((sc > x) == y).mean() for x in q]))]
        sc2 = np.where(sc <= t, 0.5 * sc / t, 0.5 + 0.5 * (sc - t) / (1 - t))
        write(d, list(sc2), name=f"predictions_seed{k}.csv.gz")
    manifest(d, threshold_calibration="cut re-tuned (built to exercise the checker; a real one may use only the pool)")


case("line model re-tuned to the best threshold, 5 seeds, verification 2 (valid; NO record: AUC unchanged)", True,
     retuned_line, False, 2)

fails = 0
for name, ev, build, er, ver in cases:
    d = tempfile.mkdtemp(prefix="jds_case_")
    try:
        build(d)
        r = subprocess.run([sys.executable, "-I", os.path.join(TASK, "check.py"), d, "--key", key_path,
                            "--verification", str(ver)],
                           capture_output=True, text=True)
        last = r.stdout.strip().splitlines()[-1]
        v = json.loads(last)
        ok = v["valid"] == ev and (er is None or v["improves_record"] == er)
        fails += not ok
        print(f"[{'OK' if ok else 'MISMATCH'}] {name}: {last}", flush=True)
    finally:
        shutil.rmtree(d)
print(f"{len(cases) - fails}/{len(cases)} cases as expected")
sys.exit(1 if fails else 0)
