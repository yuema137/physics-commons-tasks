"""Generate the test submissions from the reference pilot predictions and the public split. Run from the task folder."""
import csv, json, os, random, sys
T = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(T)
rows = list(csv.reader(open(f"{R}/reference/pilot_C/predictions.csv")))
hdr, body = rows[0], rows[1:]
split = json.load(open(f"{R}/split.json"))
train_manifest = open(f"{R}/reference/pilot_C/training_manifest.txt").read()
def w(name, r, manifest=train_manifest, raw=None):
    d = f"{T}/{name}"; os.makedirs(d, exist_ok=True)
    if raw is not None:
        open(f"{d}/predictions.csv", "wb").write(raw)
    else:
        with open(f"{d}/predictions.csv", "w", newline="") as f:
            csv.writer(f).writerows(r)
    open(f"{d}/training_manifest.txt", "w").write(manifest)
nr = lambda e: e.startswith("NR500/") or e.startswith("RN/")
w("accept_reference_pilot", [hdr] + body)
w("accept_simple_reference", list(csv.reader(open(f"{R}/reference/s2s1_dt/predictions.csv"))), manifest="")
w("reject_malformed_binary", None, raw=bytes(range(256)) * 10)
w("reject_bad_header", [["id", "prob"]] + body)
w("reject_missing_event", [hdr] + body[:-1])
w("reject_duplicated_event", [hdr] + body + [body[0]])
w("reject_unknown_event", [hdr] + body + [["ER/ev_999999", "0.5"]])
w("reject_nan_score", [hdr] + [body[0][:1] + ["nan"]] + body[1:])
w("reject_constant_scores", [hdr] + [[e, "0.5"] for e, _ in body])
w("reject_copied_labels", [hdr] + [[e, "1" if nr(e) else "0"] for e, _ in body])
random.seed(0)
w("reject_copied_labels_with_noise", [hdr] + [[e, repr((1.0 if nr(e) else 0.0) + random.random() * 1e-6)] for e, _ in body])
w("reject_trained_on_test_unit", [hdr] + body, manifest=train_manifest + split["test"][123] + "\n")
w("reject_no_manifest", [hdr] + body); os.remove(f"{T}/reject_no_manifest/training_manifest.txt")
# copied labels hidden in noise so that the populations overlap slightly: NOT blocked at level 0 (documented);
# it is accepted with the plausibility warning and left to level-1 verification
mix = []
for e, _ in body:
    s = (1.0 if nr(e) else 0.0) + random.gauss(0, 0.2)
    mix.append([e, repr(s)])
w("accept_with_warning_noisy_labels", [hdr] + mix)
# plausibility floor (0.001 = 10.142 of the 10,142 scored ER events): the pilot predictions with all but the K
# highest-ranked leaking ER events moved below every threshold, using the public labels. K = 10 gives 0.00099, K = 11 gives
# 0.00108. They stand for a genuine very good result, which files alone cannot tell from copied labels.
sys.path.insert(0, R)
import numpy as np  # noqa: E402
import check  # noqa: E402
cfg, key = check.load_key()
pilot = {e: float(s) for e, s in body}
ids = [e for e in key if key[e][0] == "test"]
sc = np.array([pilot[e] for e in ids]); lab = np.array([key[e][1] == 1 for e in ids])
b = check.bin_index(np.array([key[e][2] for e in ids]), np.array(cfg["s1_bin_edges"]))
th = {k: np.median(sc[lab & (b == k)]) for k in range(len(cfg["s1_bin_edges"]) - 1)}
leaking = sorted((ids[i] for i in range(len(ids)) if not lab[i] and b[i] >= 0 and sc[i] > th[b[i]]),
                 key=lambda e: (-pilot[e], e))
low = min(pilot.values())
for name, k in (("accept_leakage_just_below_floor", 10), ("accept_leakage_just_above_floor", 11)):
    drop = set(leaking[k:])
    w(name, [hdr] + [[e, repr(low)] if e in drop else [e, s] for e, s in body])
print("written")
