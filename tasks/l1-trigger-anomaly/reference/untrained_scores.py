"""Untrained scores on this split (version 2 data), as a floor for the record rule. Run with python -I.

Each score is a fixed formula of the trigger objects; nothing is trained. Two groups:
  named   18 one-line scores (pT sums, object counts, MET x lepton count)
  counts  135 weighted sums  n_mu*w1 + n_e*w2 + n_jet*w3 + log(1+MET)*w4 + (log(1+pT_mu) + log(1+pT_e))*w5
For each signal the highest TPR at background rate 1e-5 over all 153 scores is written to results.json
("untrained_best_tpr_percent"). The choice is made with the signals visible, so these are not valid submissions;
they only show what needs no learning.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
sys.path.insert(0, TASK)
import check as C  # noqa: E402

CACHE = os.path.join(TASK, "cache")


def split_objects(x):
    pt = np.asarray(x)[:, 0::3].astype(np.float64)
    return pt, pt[:, 0], pt[:, 1:5], pt[:, 5:9], pt[:, 9:]


def named(x):
    pt, met, e, m, j = split_objects(x)
    st, lep = pt.sum(1), e.sum(1) + m.sum(1)
    ne, nm, nj = (e > 0).sum(1), (m > 0).sum(1), (j > 0).sum(1)
    nl = ne + nm
    return {"pt_sum": st, "met": met, "jet_pt_sum": j.sum(1), "lepton_pt_sum": lep, "max_pt": pt.max(1),
            "n_lepton": nl + 1e-5 * lep, "n_muon": nm + 1e-5 * m.sum(1), "n_electron": ne + 1e-5 * e.sum(1),
            "n_lepton_soft": nl - 1e-5 * lep, "n_jet": nj + 1e-5 * st, "n_object": nl + nj + 1e-5 * st,
            "met_plus_lepton_pt": met + lep, "met_x_n_lepton": met * nl, "pt_sum_x_n_lepton": st * nl,
            "pt_sum_x_n_lepton_sq": st * nl**2, "third_lepton_pt": np.sort(np.concatenate([e, m], 1), 1)[:, -3],
            "n_lepton_then_pt_sum": nl + 1e-5 * st, "n_lepton_plus_log_pt_sum": nl + np.log1p(st)}


WEIGHTS = [(wm, we, wj, wmet, wl) for wm, we in ((1, 1), (1, .7), (1, .5), (.7, 1), (1, 0))
           for wj in (0, .1, .25) for wmet in (0, .2, .5) for wl in (0, -.2, .2)]


def counts(x):
    _, met, e, m, j = split_objects(x)
    ne, nm, nj = (e > 0).sum(1), (m > 0).sum(1), (j > 0).sum(1)
    lmet, lmu, le = np.log1p(met), np.log1p(m.sum(1)), np.log1p(e.sum(1))
    return {f"counts{w}": w[0] * nm + w[1] * ne + w[2] * nj + w[3] * lmet + w[4] * (lmu + le) for w in WEIGHTS}


def over(fn, arr, chunk=1_000_000, top=None):
    out = {}
    for i in range(0, len(arr), chunk):
        for k, v in fn(arr[i:i + chunk]).items():
            if top:  # keep only the largest background scores of each chunk
                v = np.partition(v, -min(top, len(v)))[-min(top, len(v)):]
            out.setdefault(k, []).append(v)
    return {k: np.concatenate(v) for k, v in out.items()}


def main():
    load = {s: np.load(os.path.join(CACHE, f"test_{s}.npy"), mmap_mode="r") for s in ["background"] + C.SIGNALS}
    n_b = len(load["background"])
    best = {s: (-1.0, 0.0, "") for s in C.SIGNALS}
    table = {}
    for fn in (named, counts):
        b = over(fn, load["background"], top=20_000)
        sig = {s: over(fn, load[s]) for s in C.SIGNALS}
        for name, sb in b.items():
            bd = np.sort(sb)[::-1]
            thr = bd[int(np.floor(C.FPR * n_b))]
            t = {s: 100 * float((sig[s][name] > thr).mean()) for s in C.SIGNALS}
            table[name] = t
            for s in C.SIGNALS:
                if t[s] > best[s][0]:
                    best[s] = (t[s], (bd, sig[s][name]), name)
        for s in C.SIGNALS:  # bootstrap error of the current best, same recipe as check.py
            if isinstance(best[s][1], tuple):
                bd, sc = best[s][1]
                asc, rng, ts = np.sort(sc), np.random.default_rng(12345), []
                for _ in range(300):
                    c = np.cumsum(rng.poisson(1.0, 20_000))
                    k = int(np.floor(C.FPR * rng.poisson(n_b)))
                    p = 1 - np.searchsorted(asc, bd[int(np.searchsorted(c, k, side="right"))], side="right") / len(asc)
                    ts.append(rng.binomial(len(asc), p) / len(asc))
                best[s] = (best[s][0], 100 * float(np.std(ts)), best[s][2])
    print(f"{'score':40s} " + " ".join(f"{s:>11s}" for s in C.SIGNALS))
    for name, t in table.items():
        print(f"{name:40s} " + " ".join(f"{t[s]:11.4f}" for s in C.SIGNALS))
    out = {s: {"tpr": round(best[s][0], 4), "sigma": round(best[s][1], 4), "score": best[s][2]} for s in C.SIGNALS}
    print("best per signal:", json.dumps(out, indent=1))
    path = os.path.join(HERE, "results.json")
    res = json.load(open(path))
    res["untrained_best_tpr_percent"] = out
    json.dump(res, open(path, "w"), indent=1)


if __name__ == "__main__":
    main()
