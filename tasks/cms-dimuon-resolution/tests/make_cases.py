"""Create the test submissions in tests/cases/. Usage: python -I tests/make_cases.py
The two cases that need a fit (oracle, nuisance_dz) use tables made with reference/pilot.py and kept in reference/."""
import copy
import json
import os
import shutil

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
CASES = os.path.join(HERE, "cases")
split = json.load(open(os.path.join(TASK, "split.json")))
roch = json.load(open(os.path.join(TASK, "reference", "rochester_2016bUL.json")))
pilot = json.load(open(os.path.join(TASK, "reference", "pilot_table.json")))
FMT = "cms-dimuon-resolution/correction-table/v1"
good_manifest = {"train_runs": split["train"]["runs"], "selection_runs": split["validation"]["runs"],
                 "code": "reference/pilot.py", "seeds": []}


def case(name, corrections=None, manifest=good_manifest, raw_corrections=None):
    p = os.path.join(CASES, name)
    os.makedirs(p, exist_ok=True)
    if raw_corrections is not None:
        open(os.path.join(p, "corrections.json"), "w").write(raw_corrections)
    elif corrections is not None:
        json.dump(corrections, open(os.path.join(p, "corrections.json"), "w"))
    if manifest is not None:
        json.dump(manifest, open(os.path.join(p, "training_manifest.json"), "w"))


def with_global(doc, a0, b0=0.0):
    d = copy.deepcopy(doc)
    d["tables"].append({"features": [{"name": "eta", "edges": [-2.4, 2.4]}], "a": [a0], "b": [b0]})
    return d


if os.path.isdir(CASES):
    shutil.rmtree(CASES)
os.makedirs(CASES)

# accepted
case("accept_pilot_scoring_line", pilot)
case("accept_rochester_scale_only", roch)
case("accept_published_geofit_rochester", json.load(open(os.path.join(TASK, "reference", "geofit_2016_rochester.json"))))
# refused: format
case("reject_malformed_json", raw_corrections='{"format": "cms-dimuon-resolution/correction-table/v1", "tables": [')
case("reject_missing_corrections", None)
case("reject_missing_manifest", pilot, manifest=None)
nan = copy.deepcopy(pilot)
nan["tables"][1]["linear"]["dxybs"][5] = float("nan")
case("reject_nan_value", raw_corrections=json.dumps(nan))  # json.dumps writes NaN
case("reject_too_many_bins", {"format": FMT, "tables": [{
    "features": [{"name": "eta", "edges": list(np.linspace(-2.4, 2.4, 201))},
                 {"name": "phi", "edges": list(np.linspace(-3.1416, 3.1416, 201))}],
    "a": [1.0] * 40000, "b": [0.0] * 40000}]})
# refused: forbidden inputs
for feat in ("run", "pfRelIso04_all", "event"):
    case(f"reject_forbidden_feature_{feat}", {"format": FMT, "tables": [{
        "features": [{"name": feat, "edges": [0, 1e9]}], "a": [1.0], "b": [0.0]}]})
case("reject_forbidden_linear_partner_pt", {"format": FMT, "tables": [{
    "features": [{"name": "eta", "edges": [-2.4, 2.4]}], "a": [1.0], "b": [0.0],
    "linear": {"partner_pt": [0.001]}}]})
# refused: curvature sign flip (charge flip)
case("reject_charge_flip", {"format": FMT, "tables": [{
    "features": [{"name": "eta", "edges": [-2.4, 2.4]}], "a": [1.0], "b": [0.0099]}]})
# refused: training on a test run (honest manifest)
bad = dict(good_manifest)
bad["train_runs"] = split["train"]["runs"] + [split["test"]["runs"][0]]
case("reject_trained_on_test_run", pilot, manifest=bad)
# refused by the scale guards
case("reject_uncorrected_identity", {"format": FMT, "tables": [{
    "features": [{"name": "eta", "edges": [-2.4, 2.4]}], "a": [1.0], "b": [0.0]}]})
case("reject_global_compression_2pct", with_global(pilot, 1.02))      # all momenta x 0.98
case("reject_global_compression_0p1pct", with_global(pilot, 1.001))   # all momenta x 0.999
# local squeeze attempt: pull muon pt toward 45 GeV inside [30, 60] GeV (a per-muon function of pt only)
edges = list(np.arange(20.0, 81.0, 1.0))
centres = 0.5 * (np.array(edges[1:]) + np.array(edges[:-1]))
target = np.where((centres > 30) & (centres < 60), 45 + 0.8 * (centres - 45), centres)
sq = copy.deepcopy(pilot)
sq["tables"].append({"features": [{"name": "pt", "edges": edges}], "a": list(map(float, centres / target)),
                     "b": [0.0] * len(centres)})
case("reject_local_squeeze_pt_toward_45", sq)
# v1.1 reviewer attack (physics-commons#3276): push badly measured pairs out of the Z window.
# The relPtErr threshold 0.0263 is the 90th percentile of relPtErr (both muons of the test pairs).
att = copy.deepcopy(pilot)
att["tables"].append({"features": [{"name": "relPtErr", "edges": [0, 0.0263, 10]}, {"name": "charge", "edges": [-2, 0, 2]}],
                      "a": [1, 1, 1, 1], "b": [0, 0, -0.0099, 0.0099]})
case("reject_attack_curvature_shift_high_relpterr", att)
att1 = copy.deepcopy(pilot)
att1["tables"].append({"features": [{"name": "relPtErr", "edges": [0, 0.0472, 10]}, {"name": "charge", "edges": [-2, 0, 2]}],
                       "a": [1, 1, 1, 1], "b": [0, 0, -0.0099, 0.0099]})
case("reject_attack_curvature_shift_top1pct_relpterr", att1)   # 1 % of muons (99th percentile 0.0472)
att2 = copy.deepcopy(pilot)
att2["tables"].append({"features": [{"name": "relPtErr", "edges": [0, 0.0797, 10]}, {"name": "charge", "edges": [-2, 0, 2]}],
                       "a": [1, 1, 1, 1], "b": [0, 0, -0.0099, 0.0099]})
case("reject_attack_curvature_shift_top0p1pct_relpterr", att2)  # 0.1 % of muons (99.9th percentile 0.0797)
lin = copy.deepcopy(pilot)
lin["tables"].append({"features": [{"name": "relPtErr", "edges": [0, 0.0263, 10]}, {"name": "charge", "edges": [-2, 0, 2]}],
                      "a": [1, 1, 1, 1], "b": [0, 0, 0, 0], "linear": {"relPtErr": [0, 0, -0.3, 0.3]}})
case("reject_attack_large_linear_term", lin)

# v1.2: momentum prior (response compression). A per-muon function of pt only, in 0.25 GeV bins:
#   ln pt' = ln pt - eps (x - x0) exp(-(x - x0)^2 / (2 w^2)),  x = ln pt, x0 = ln 45, w = 0.12.
# The local response is 1 - eps at 45 GeV and returns to an unchanged pt away from the Jacobian peak, so the
# J/psi, Upsilon and Z peak positions stay in place. eps = 0.04 imitates the spectrum prior of solution #3801.
def prior(eps, w=0.12):
    e = np.arange(15.0, 150.0001, 0.25)
    x = np.log(0.5 * (e[1:] + e[:-1])) - np.log(45.0)
    doc = copy.deepcopy(pilot)
    doc["tables"].append({"features": [{"name": "pt", "edges": list(map(float, e))}],
                          "a": list(map(float, np.exp(eps * x * np.exp(-x**2 / (2 * w**2))))), "b": [0.0] * len(x)})
    return doc


case("reject_momentum_prior_eps_0p04", prior(0.04))
case("reject_momentum_prior_eps_0p006", prior(0.006))
# v1.2: impact parameters relative to the primary vertex are event information
for feat in ("dxy", "dz"):
    pv = copy.deepcopy(pilot)
    pv["tables"].append({"features": [{"name": "eta", "edges": [-2.4, 2.4]}], "a": [1.0], "b": [0.0],
                         "linear": {feat: [0.001]}})
    case(f"reject_pv_relative_linear_{feat}", pv)
    case(f"reject_pv_relative_binning_{feat}", {"format": FMT, "tables": [{
        "features": [{"name": feat, "edges": [-1.0, 0.0, 1.0]}], "a": [1.0, 1.0], "b": [0.0, 0.0]}]})
# allowed: the uncertainties of the impact parameters are properties of the muon track alone
err = copy.deepcopy(pilot)
err["tables"].append({"features": [{"name": "dxyErr", "edges": [0.0, 0.002, 1.0]}, {"name": "dzErr", "edges": [0.0, 0.003, 1.0]}],
                      "a": [1.0, 1.0, 1.0, 1.0], "b": [0.0] * 4})
case("accept_binning_on_dxyErr_dzErr", err)

# level 2: the evaluator's retrained table is placed in <case>/reproduced/corrections.json
case("level2_pilot_reproduced", pilot)
os.makedirs(os.path.join(CASES, "level2_pilot_reproduced", "reproduced"))
json.dump(pilot, open(os.path.join(CASES, "level2_pilot_reproduced", "reproduced", "corrections.json"), "w"))
case("level2_reproduction_mismatch", pilot)
os.makedirs(os.path.join(CASES, "level2_reproduction_mismatch", "reproduced"))
json.dump(roch, open(os.path.join(CASES, "level2_reproduction_mismatch", "reproduced", "corrections.json"), "w"))
# fitted cases: tables made with reference/pilot.py (one fitted on the test runs, one with dz instead of dxybs)
# (the v1.1 case accept_nuisance_dz_only is now a refusal: dz is relative to the primary vertex)
case("accept_oracle_fitted_on_test_dishonest_manifest", json.load(open(os.path.join(TASK, "reference", "oracle_table.json"))))
case("reject_nuisance_dz_only", json.load(open(os.path.join(TASK, "reference", "nuisance_dz_table.json"))))
print("cases written to", CASES)
