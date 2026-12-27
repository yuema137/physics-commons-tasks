"""Builds reference/reference_full.json (or _sample) from the data: counts of every reference, whole sample and jackknife groups.

  python -I make_reference.py DATA_DIR OUT.json [--model example/model_seed1.json]
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "example"))
import numpy as np
from check import ALPHAS, BKG, MAIN, VERSION, data_reader, evaluate, guards
from l1data import COUNTED, INDEX, load


def simple(name, X):
    if name == "HT":
        return np.asarray(X[:, INDEX["HT.Et"]]).astype(np.int64)
    if name == "leading_eg":
        return np.asarray(X[:, INDEX["egammas[0].egIEt"]]).astype(np.int64)
    if name == "second_muon":
        return np.asarray(X[:, INDEX["muons[1].muonIEt"]]).astype(np.int64)
    raise KeyError(name)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("out")
    ap.add_argument("--model")
    a = ap.parse_args()
    methods = {n: (lambda X, n=n: simple(n, X)) for n in ("HT", "leading_eg", "second_muon")}
    if a.model:
        import net
        m = net.load(a.model)
        methods["example_network"] = lambda X: net.score(m, X).astype(np.int64)
    ref = {"version": VERSION, "names": list(methods), "K": {}, "limits": {}, "other_alpha": {}, "thresholds": {}}
    for name, f in methods.items():
        cache = {}

        def get(part, s):
            if (part, s) not in cache:
                cache[part, s] = f(load(a.data, part, s)[0])
            return cache[part, s]
        e = evaluate(get, data_reader(a.data))
        ref["N"], ref["menu"] = e["sizes"], e["menu"]
        ref["K"][name] = {b: e["alpha"][MAIN][b]["K"] for b in BKG}
        ref["thresholds"][name] = {b: e["alpha"][MAIN][b]["t"][-1] for b in BKG}
        ref["other_alpha"][name] = {al: {b: {s: e["alpha"][al][b]["K"][s][-1] for s in COUNTED} for b in BKG} for al in ALPHAS if al != MAIN}
        one = guards([e["guard"]], e["n_test"], e["n_run"])
        one.update(rate_transfer=one["rate_transfer"][0], run_ratio=one["run_ratio"][0])
        ref["limits"][name] = dict(one, **{k: e[k] for k in ("run_transfer", "sim_over_recorded", "auc", "pileup_rate_over_1e-3", "total_rate") if k in e})
        g = ref["limits"][name]
        print(name, "transfer %.3f run ratio %s" % (g["rate_transfer"], g["run_ratio"]), "sim/rec %.2f" % e["sim_over_recorded"])
        for s in COUNTED:
            print("   %-32s menu %.2f  total %.2f / %.2f" % (s, *[100 * x / ref["N"][s][-1] for x in (ref["menu"][s][-1], ref["K"][name]["recorded"][s][-1], ref["K"][name]["simulated"][s][-1])]))
    json.dump(ref, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
