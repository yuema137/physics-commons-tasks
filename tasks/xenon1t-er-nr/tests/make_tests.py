"""Generate the test submissions from the reference pilot predictions and the public split. Run from the task folder."""
import csv, json, os, random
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
print("written")
