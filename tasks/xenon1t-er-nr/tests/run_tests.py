"""Run check.py on every case in tests/ and compare with the expected verdict (folder prefix accept_/reject_)."""
import json, os, subprocess, sys
T = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(T)
ok = True
for name in sorted(os.listdir(T)):
    d = f"{T}/{name}"
    if not os.path.isdir(d):
        continue
    out = subprocess.run([sys.executable, "-I", f"{R}/check.py", f"{d}/predictions.csv", f"{d}/training_manifest.txt"],
                         capture_output=True, text=True).stdout.strip().splitlines()[-1]
    v = json.loads(out)
    exp = name.startswith("accept")
    good = v["valid"] == exp and (name != "accept_with_warning_noisy_labels" or "WARNING" in v["message"])
    ok &= good
    print(f"{'PASS' if good else 'FAIL'} {name:36s} valid={v['valid']!s:5s} score={v['score']} | {v['message'][:150]}")
# verification-level gating: the same reference at verification 0, 1 and 2
for lvl, exp_m in [(0, None), (1, None), (2, "below-simple-reference")]:
    d = f"{T}/accept_reference_pilot"
    out = subprocess.run([sys.executable, "-I", f"{R}/check.py", f"{d}/predictions.csv", f"{d}/training_manifest.txt",
                          "--verification", str(lvl)], capture_output=True, text=True).stdout.strip().splitlines()[-1]
    v = json.loads(out)
    good = v["valid"] and v["verification"] == lvl and v["milestone"] == exp_m and v["improves_record"] is False
    ok &= good
    print(f"{'PASS' if good else 'FAIL'} reference pilot at verification {lvl}: milestone={v['milestone']} improves={v['improves_record']}")
print("ALL TESTS PASS" if ok else "SOME TESTS FAILED")
sys.exit(0 if ok else 1)
