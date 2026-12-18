"""Build split.json, answer_key.csv and task_config.json (bin edges) from the derived npz files.
Unit of independence = simulated event. Fixed seed. Run once; outputs are frozen with the task."""
import json, numpy as np, csv
rng = np.random.default_rng(20261218)
D = {k: np.load(f"data/derived/{k}.npz") for k in ["ER", "NR500", "RN"]}
split = {"data_source": "Zenodo 10.5281/zenodo.12103135 (v1, only version), files ER.tar.xz, mDM500GeV.tar.xz, RN.tar.xz",
         "unit": "simulated event (event_id = <source>/ev_<k>, k = HDF5 key, row k-1 of the .txt files)",
         "train": [], "validation": [], "test": [], "test_aux": []}
for k in ["ER", "NR500"]:
    ids = D[k]["event_id"].astype(str)
    p = rng.permutation(len(ids)); n = len(ids)
    a, b = int(0.5 * n), int(0.6 * n)
    split["train"] += sorted(ids[p[:a]]); split["validation"] += sorted(ids[p[a:b]]); split["test"] += sorted(ids[p[b:]])
split["test_aux"] = sorted(D["RN"]["event_id"].astype(str))
split["expected_sizes"] = {s: len(split[s]) for s in ["train", "validation", "test", "test_aux"]}
json.dump(split, open("split.json", "w"), indent=0)

# S1 bin edges: deciles of training NR S1 area inside the window, with event selection dt > 0
S1LO, S1HI = 3.0, 70.0
d = D["NR500"]; ids = d["event_id"].astype(str); tr = set(split["train"])
s1 = d["ppeakS1"][:, 1]; dt = d["ppeakS2"][:, 0] - d["ppeakS1"][:, 0]
m = np.array([e in tr for e in ids]) & (s1 >= S1LO) & (s1 < S1HI) & (dt > 0)
edges = np.quantile(s1[m], np.linspace(0, 1, 11)); edges[0], edges[-1] = S1LO, S1HI
cfg = json.load(open("task_config.json")) if False else {}
cfg.update({"s1_window_pe": [S1LO, S1HI], "s1_bin_edges": [round(float(x), 3) for x in edges],
            "selection": "3 <= pA_S1 < 70 PE and dt = pT0_S2 - pT0_S1 > 0"})
json.dump(cfg, open("reference/bins.json", "w"), indent=1)
print(cfg)

# answer key: test + test_aux; events failing the selection get s1_area = -1 (outside every bin)
setof = {e: "test" for e in split["test"]}; setof.update({e: "test_aux" for e in split["test_aux"]})
with open("answer_key.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["event_id", "set", "is_nr", "s1_area"])
    for k, nr in [("ER", 0), ("NR500", 1), ("RN", 1)]:
        d = D[k]; s1 = d["ppeakS1"][:, 1]; dt = d["ppeakS2"][:, 0] - d["ppeakS1"][:, 0]
        for e, a, t in zip(d["event_id"].astype(str), s1, dt):
            if e in setof:
                w.writerow([e, setof[e], nr, f"{a:.6f}" if t > 0 else "-1"])
print(split["expected_sizes"])
