"""Generate test submissions from the reference outputs and the public split. Run: python -I tests/make_tests.py"""
import csv, json, os, random, shutil
T = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(T)
split = json.load(open(f"{R}/split.json"))
data = list(csv.DictReader(open(f"{R}/data/zenodo/extracted/CDMS_Dataset.csv")))
truth = {e: float(data[e]["y"]) for e in split["test"]}
rd = lambda n: list(csv.reader(open(f"{R}/reference/{n}/predictions.csv")))
pil = rd("pilot"); hdr, body = pil[0], pil[1:]
man = open(f"{R}/reference/pilot/training_manifest.txt").read()
DECL = json.load(open(f"{R}/reference/declaration_template.json"))
def w(name, r=None, manifest=man, raw=None, decl=DECL):
    d = f"{T}/{name}"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    if raw is not None:
        open(f"{d}/predictions.csv", "wb").write(raw)
    else:
        with open(f"{d}/predictions.csv", "w", newline="") as f:
            csv.writer(f).writerows(r)
    if manifest is not None:
        open(f"{d}/training_manifest.txt", "w").write(manifest)
    json.dump(decl, open(f"{d}/declaration.json", "w"), indent=1)
w("accept_reference_pilot", pil)
w("accept_simple_reference", rd("simple_reference"))
# the printed line, declared honestly (scaler fitted on all 7151 events): refused as a submission
w("reject_printed_line_rerun_all_data_scaler", rd("line_sr_eq12"),
  decl=json.load(open(f"{R}/reference/line_sr_eq12/declaration.json")))
w("reject_malformed_binary", raw=bytes(range(256)) * 10)
w("reject_bad_header", [["id", "pred"]] + body)
w("reject_missing_event", [hdr] + body[:-1])
w("reject_duplicated_event", [hdr] + body + [body[0]])
w("reject_unknown_event", [hdr] + body + [["999999", "-10.0"]])
w("reject_nan_prediction", [hdr] + [[body[0][0], "nan"]] + body[1:])
w("reject_constant_predictions", [hdr] + [[e, "-24.0"] for e, _ in body])
w("reject_copied_labels", [hdr] + [[e, repr(truth[int(e)])] for e, _ in body])
random.seed(0)
w("reject_copied_labels_with_noise", [hdr] + [[e, repr(truth[int(e)] + random.gauss(0, 0.3))] for e, _ in body])
w("reject_trained_on_test_unit", pil, manifest=man + "".join(f"{e}\n" for e in split["test"] if abs(truth[e] + 29.5) < 1e-6))
w("reject_no_manifest", pil, manifest=None)
w("reject_nuisance_row_only_is_valid_but_poor".replace("reject_", "accept_"), rd("nuisance_row"))
# transductive shortcut: collapse each prediction to the mean of its 1-D cluster on the test set (3 groups by pilot
# prediction quantiles). Not refusable at level 0; flagged by the within-position spread warning, stopped at level 1/2.
ps = sorted((float(v), e) for e, v in body); n = len(ps); out = []
for k in range(3):
    grp = ps[k * n // 3:(k + 1) * n // 3]; m = sum(v for v, _ in grp) / len(grp)
    out += [[e, repr(m + 1e-3 * i)] for i, (_, e) in enumerate(grp)]
w("accept_with_warning_test_clustering", [hdr] + out)
# label blend: half printed-line prediction, half true label. Beats the line at level 0 arithmetic but gets no record
# below verification level 2 (the audit is what stops it).
line = rd("line_sr_eq12")[1:]
w("accept_label_blend_no_record_below_level2", [hdr] + [[e, repr(0.5 * float(v) + 0.5 * truth[int(e)])] for e, v in line])
# snapping shortcut: the three HOS source positions are printed in the paper; shrinking the printed-line predictions
# 30% toward the nearest of them gives RMSE ~1.04 without any physics. Valid at level 0, no record; stopped only by
# the level-2 inference-code audit and the alternate-split retraining check (task.md section 12).
H = [-12.502, -29.5, -41.9]
w("accept_snap_to_known_hos_positions_no_record_below_level2",
  [hdr] + [[e, repr(0.7 * float(v) + 0.3 * min(H, key=lambda h: abs(h - float(v))))] for e, v in line])
w("reject_no_declaration", pil); os.remove(f"{T}/reject_no_declaration/declaration.json")
w("reject_declared_scaler_on_all_data", pil, decl=dict(DECL, preprocessing_fit_on="all 7151 events"))
w("reject_declared_hos_model_selection", pil, decl=dict(DECL, model_selection_on="HOS"))
print("written")
