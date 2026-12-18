"""Compare our LorentzNet rerun with the authors' released score.npy using check.py's ROC code."""
import importlib.util, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("check", os.path.join(HERE, "..", "check.py"))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
D = sys.argv[1]
y, _ = C.load_labels(D)

def metrics(y, s):
    o = np.argsort(-s, kind="mergesort"); ss = s[o]
    ends = np.flatnonzero(np.r_[ss[1:] != ss[:-1], True])
    t, f = C.roc_points(ends, (y[o] == 1).astype(float), (y[o] == 0).astype(float))
    return {"R50": C.rejection(t, f, 0.5), "R30": C.rejection(t, f, 0.3), "AUC": C.auc_from_ranks(y, s),
            "acc@0.5": float(((s > 0.5) == (y == 1)).mean()), "n": int(len(y)), "n_top": int(y.sum())}

ours = np.loadtxt(os.path.join(HERE, "runs", "lorentznet", "predictions.csv"), delimiter=",", skiprows=1, usecols=1)
keep = np.ones(len(y), bool); keep[json.load(open(os.path.join(HERE, "..", "split.json")))["sets"]["test"]["duplicate_rows"]] = False
rel = np.load(os.path.join(D, "lorentznet_release", "score.npy"), allow_pickle=False)
out = {"ours_all_404000": metrics(y, ours), "ours_scored_397704": metrics(y[keep], ours[keep]),
       "released_score_npy": metrics(rel[:, 0].astype(int), rel[:, 2].astype(float)),
       "released_test_result_json": {k: v for k, v in json.load(open(os.path.join(D, "lorentznet_release", "test-result.json"))).items() if k.startswith("test")}}
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, "runs", "lorentznet", "compare.json"), "w"), indent=1)
