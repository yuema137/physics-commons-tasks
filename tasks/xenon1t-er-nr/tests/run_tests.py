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
# plausibility floor: flagged below 0.001 at every level; milestone and record are withheld below level 2 only
for case, score, warn in [("accept_leakage_just_below_floor", 0.00099, True), ("accept_leakage_just_above_floor", 0.00109, False)]:
    d = f"{T}/{case}"
    for lvl, exp in [(1, (None, False)), (2, ("strong-target", True))]:
        out = subprocess.run([sys.executable, "-I", f"{R}/check.py", f"{d}/predictions.csv", f"{d}/training_manifest.txt",
                              "--verification", str(lvl)], capture_output=True, text=True).stdout.strip().splitlines()[-1]
        v = json.loads(out)
        good = (v["valid"] and v["verification"] == lvl and (v["milestone"], v["improves_record"]) == exp
                and v["score"] == score and ("WARNING" in v["message"]) == warn)
        ok &= good
        print(f"{'PASS' if good else 'FAIL'} {case} at verification {lvl}: score={v['score']} milestone={v['milestone']} "
              f"improves={v['improves_record']} warning={'WARNING' in v['message']}")
# exactly at the floor: not possible with 10,142 scored ER events, so the rule itself is tested
sys.path.insert(0, R)
import check  # noqa: E402
cfg = json.load(open(f"{R}/task_config.json")); F = cfg["plausibility_floor"]
for L, warn in [(F - 1e-9, True), (F, False), (F + 1e-9, False)]:
    for lvl, exp in [(1, (None, False)), (2, ("strong-target", True))]:
        m, imp, note = check.gate(L, True, cfg, lvl)
        good = (m, imp) == exp and ("WARNING" in note) == warn
        ok &= good
        print(f"{'PASS' if good else 'FAIL'} rule at leakage {L:.9f}, verification {lvl}: milestone={m} improves={imp} warning={'WARNING' in note}")
print("ALL TESTS PASS" if ok else "SOME TESTS FAILED")
sys.exit(0 if ok else 1)
