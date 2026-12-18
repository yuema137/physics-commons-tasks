"""Run check.py on every case in tests/cases and compare with the expected verdict (python -I tests/run_tests.py)."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); TASK = os.path.dirname(HERE)
PY = sys.executable
# case: (extra args, expected valid, expected milestone, expected A->4l TPR (%) or None, message fragment)
# "@..." suffixes are labels for the same case directory run with different arguments.
EXPECT = {
    "accept_pilot": ([], True, None, 4.204, "track open"),
    "accept_pilot@budget10k": (["--track", "budget10k"], True, None, 4.204, "track budget10k"),
    "accept_simple_reference": ([], True, None, 0.026, "track open"),
    "undetected_supervised_cheat": ([], True, None, 2.778, "would be milestone=above_simple_reference_on_all_signals"),
    "undetected_supervised_cheat@level2": (["--verification", "2"], True, "above_simple_reference_on_all_signals", 2.778, "hChToTauNu"),
    "accept_simple_reference@level2": (["--verification", "2"], True, None, 0.026, "track open"),
    "over_budget_lookup@open": ([], True, None, None, "track open"),
    "malformed_model": ([], False, None, None, "unreadable or invalid"),
    "missing_submission_json": ([], False, None, None, "submission.json missing"),
    "missing_event": ([], False, None, None, "does not match"),
    "duplicated_event": ([], False, None, None, "does not match"),
    "constant_scores": ([], False, None, None, "constant scores"),
    "nan_scores": ([], False, None, None, "non-finite"),
    "over_budget_lookup@budget10k": (["--track", "budget10k"], False, None, None, "limit of track budget10k is 10000"),
    "custom_op": ([], False, None, None, ""),
    "manifest_lists_test_set": ([], False, None, None, "test_Ato4l"),
    "manifest_selection_on_test": ([], False, None, None, "test_background"),
    "train_keys_clean": ([], True, None, 0.026, "track open"),
    "train_keys_with_test_unit": ([], False, None, None, "test-background unit"),
    "train_keys_with_signal_event": ([], False, None, None, "signal event"),
}
fails = 0
for name, (args, valid, ms, score, frag) in EXPECT.items():
    d = os.path.join(HERE, "cases", name.split("@")[0])
    out = subprocess.run([PY, "-I", "-W", "ignore", os.path.join(TASK, "check.py"), d, "--bootstrap", "100", "--no-auc"] + args,
                         capture_output=True, text=True).stdout.strip().splitlines()
    try:
        v = json.loads(out[-1])
        assert set(v) == {"valid", "level", "verification", "milestone", "score", "improves_record", "message"}
    except Exception as e:
        print(f"FAIL {name}: bad final line ({e}): {out[-1:] }"); fails += 1; continue
    ok = v["valid"] == valid and v["milestone"] == ms and frag in v["message"] and \
        (score is None or abs(v["score"]["Ato4l"] - score) < 0.0015) and (v["improves_record"] is False)
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'} {name}: valid={v['valid']} verification={v['verification']} milestone={v['milestone']} "
          f"score={v['score']} | {v['message'][:160]}")
# record rule, tested directly (no real submission reaches the lines)
sys.path.insert(0, TASK)
import check as C
L = C.TRACKS["open"]["lines"]
sg = {q: 0.01 for q in C.SIGNALS}
rule_cases = {
    "h+ gain alone is not a record": ({**L, "hChToTauNu": 0.30}, False),
    "LQ gain, no loss is a record": ({**L, "leptoquark": 0.20}, True),
    "LQ gain with A4l loss is not a record": ({**L, "leptoquark": 0.20, "Ato4l": 5.0}, False),
    "h+ and h0 gains is a record": ({**L, "hChToTauNu": 0.30, "hToTauTau": 0.20}, True),
}
nrule = 0
for label, (tpr, exp) in rule_cases.items():
    got = C.record_decision(tpr, sg, L)[3]
    ok = got == exp
    fails += not ok; nrule += 1
    print(f"{'PASS' if ok else 'FAIL'} rule: {label}: improves_record={got}")
print(f"{len(EXPECT) + nrule - fails}/{len(EXPECT) + nrule} cases as expected")
sys.exit(1 if fails else 0)
