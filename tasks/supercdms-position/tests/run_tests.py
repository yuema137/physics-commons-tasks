"""Run check.py on every case in tests/ and compare with the expected verdict (folder prefix accept_/reject_)."""
import json, os, subprocess, sys
T = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(T)
def run(d, *extra):
    out = subprocess.run([sys.executable, "-I", f"{R}/check.py", f"{d}/predictions.csv", f"{d}/training_manifest.txt", *extra],
                         capture_output=True, text=True).stdout.strip().splitlines()[-1]
    return json.loads(out)
ok = True
for name in sorted(os.listdir(T)):
    d = f"{T}/{name}"
    if not os.path.isdir(d) or name.startswith("__"):
        continue
    v = run(d)
    good = v["valid"] == name.startswith("accept") and v["improves_record"] is False and v["milestone"] is None
    if name == "accept_with_warning_test_clustering":
        good &= "WARNING" in v["message"]
    ok &= good
    print(f"{'PASS' if good else 'FAIL'} {name:46s} valid={v['valid']!s:5s} score={v['score']} | {v['message'][:140]}")
# verification gating
for lvl in (0, 1, 2):
    v = run(f"{T}/accept_label_blend_no_record_below_level2", "--verification", str(lvl))
    exp = lvl == 2
    good = v["valid"] and v["verification"] == lvl and v["improves_record"] is exp and (v["milestone"] is not None) is exp
    ok &= good
    print(f"{'PASS' if good else 'FAIL'} label blend at verification {lvl}: milestone={v['milestone']} improves={v['improves_record']}")
v = run(f"{T}/accept_reference_pilot", "--verification", "7")
good = v["valid"] is False; ok &= good
print(f"{'PASS' if good else 'FAIL'} invalid --verification value refused")
print("ALL TESTS PASS" if ok else "SOME TESTS FAILED")
sys.exit(0 if ok else 1)
