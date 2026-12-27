"""Run check.py on every case in tests/cases and compare with the expected verdicts.
Usage: python -I tests/run_tests.py [--n-boot 20] [case ...]"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
PY = sys.executable

# expected: valid, improves_record (None = not asserted), and a substring of the message
EXPECTED = {
    "accept_pilot_scoring_line": (True, False, "line - S = +0.0000"),
    "accept_rochester_scale_only": (True, False, "S = 1.2863"),
    "accept_published_geofit_rochester": (True, False, "S = 1.2076"),
    "reject_nuisance_dz_only": (False, False, "not allowed"),
    "accept_binning_on_dxyErr_dzErr": (True, False, "line - S = +0.0000"),
    "reject_momentum_prior_eps_0p04": (False, False, "unit momentum response"),
    "reject_momentum_prior_eps_0p006": (False, False, "unit momentum response"),
    "reject_pv_relative_linear_dxy": (False, False, "not allowed"),
    "reject_pv_relative_linear_dz": (False, False, "not allowed"),
    "reject_pv_relative_binning_dxy": (False, False, "not an allowed input"),
    "reject_pv_relative_binning_dz": (False, False, "not an allowed input"),
    "accept_oracle_fitted_on_test_dishonest_manifest": (True, None, ""),  # known unblocked at level 0
    "level2_pilot_reproduced": (True, False, "level-2 reproduction OK"),
    "level2_reproduction_mismatch": (True, False, "level-2 reproduction FAILED"),
    "reject_attack_curvature_shift_high_relpterr": (False, False, "guard failed"),
    "reject_attack_large_linear_term": (False, False, "guard failed"),
    "reject_attack_curvature_shift_top1pct_relpterr": (False, False, "guard failed"),
    "reject_attack_curvature_shift_top0p1pct_relpterr": (False, False, "guard failed"),
    "reject_malformed_json": (False, False, "unreadable"),
    "reject_missing_corrections": (False, False, "corrections.json missing"),
    "reject_missing_manifest": (False, False, "training_manifest.json missing"),
    "reject_nan_value": (False, False, "NaN"),
    "reject_too_many_bins": (False, False, "exceeds"),
    "reject_forbidden_feature_run": (False, False, "not an allowed input"),
    "reject_forbidden_feature_event": (False, False, "not an allowed input"),
    "reject_forbidden_feature_pfRelIso04_all": (False, False, "not an allowed input"),
    "reject_forbidden_linear_partner_pt": (False, False, "not allowed"),
    "reject_charge_flip": (False, False, "flips the sign"),
    "reject_trained_on_test_run": (False, False, "lists test runs"),
    "reject_uncorrected_identity": (False, False, "guard failed"),
    "reject_global_compression_2pct": (False, False, "guard failed"),
    "reject_global_compression_0p1pct": (False, False, "guard failed"),
    "reject_local_squeeze_pt_toward_45": (False, False, "guard failed"),
}


def main():
    args = sys.argv[1:]
    nboot = "20"
    if args[:1] == ["--n-boot"]:
        nboot, args = args[1], args[2:]
    names = args or sorted(os.listdir(os.path.join(HERE, "cases")))
    fails = 0
    portable = True
    if not args:
        if sorted(EXPECTED) != names:
            print("FAIL tests/cases does not hold exactly the expected cases")
            sys.exit(1)
        r = subprocess.run([PY, "-I", os.path.join(HERE, "check_portable_mass.py")], capture_output=True, text=True)
        portable = r.returncode == 0
        print(r.stdout.strip() + ("" if portable else r.stderr[-500:]), flush=True)
    for name in names:
        cmd = [PY, "-I", os.path.join(TASK, "check.py"), os.path.join(HERE, "cases", name), "--n-boot", nboot]
        rep = os.path.join(HERE, "cases", name, "reproduced")
        if os.path.isdir(rep):
            cmd += ["--reproduced", rep]
        out = subprocess.run(cmd, capture_output=True, text=True)
        lines = out.stdout.strip().splitlines()
        try:
            v = json.loads(lines[-1])
        except Exception:  # noqa: BLE001
            print(f"FAIL {name}: no JSON verdict line\n{out.stdout[-500:]}\n{out.stderr[-500:]}")
            fails += 1
            continue
        exp = EXPECTED.get(name)
        ok = (exp is not None and (exp[0] is None or v["valid"] == exp[0]) and (exp[1] is None or v["improves_record"] == exp[1])
              and exp[2] in v["message"])
        fails += not ok
        print(f"{'PASS' if ok else 'FAIL'} {name}: valid={v['valid']} score={v['score']} "
              f"verification={v['verification']} milestone={v['milestone']} improves={v['improves_record']} | {v['message'][:400]}", flush=True)
    print(f"{len(names) - fails}/{len(names)} cases behave as expected")
    sys.exit(1 if fails or not portable else 0)


if __name__ == "__main__":
    main()
