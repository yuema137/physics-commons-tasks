"""Checks split.json: expected non-empty sizes, pairwise disjoint pools, and a planted leak that must fail.

Usage: python -I split_check.py [split.json]
"""
import hashlib, json, os, subprocess, sys

EXPECTED = {"injection_pool": 49976, "test_signal": 20000, "test_background": 340000,
            "reserved_signal": 30024, "reserved_extra": 272858}


def check(split):
    errs = []
    for k, n in EXPECTED.items():
        if len(split[k]) != n or n == 0:
            errs.append(f"{k}: {len(split[k])} units, expected {n}")
        if len(set(split[k])) != len(split[k]):
            errs.append(f"{k}: duplicated units")
    rnd = {k: set(split[k]) for k in ["injection_pool", "test_signal", "reserved_signal"]}
    ext = {k: set(split[k]) for k in ["test_background", "reserved_extra"]}
    for grp in (rnd, ext):
        ks = list(grp)
        for i in range(len(ks)):
            for j in range(i + 1, len(ks)):
                ov = grp[ks[i]] & grp[ks[j]]
                if ov:
                    errs.append(f"{ks[i]} and {ks[j]} share {len(ov)} units, e.g. {sorted(ov)[0]}")
    if len(rnd["injection_pool"] | rnd["test_signal"] | rnd["reserved_signal"]) != 100000:
        errs.append("signal pools do not cover the 100,000 R&D signal rows exactly once")
    if len(ext["test_background"] | ext["reserved_extra"]) != 612858:
        errs.append("extra-QCD pools do not cover the 612,858 rows exactly once")
    if split.get("n_train_background") != 1000000:
        errs.append("train background must be the 1,000,000 R&D background rows")
    return errs


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "split.json")
    raw = open(path, "rb").read()
    split = json.loads(raw)
    print("split", path, "sha256", hashlib.sha256(raw).hexdigest(), "version", split["version"])
    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                             cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
    except Exception:  # noqa: BLE001
        rev = "unknown"
    print("code version (git HEAD of the repository holding the task):", rev or "unknown")
    errs = check(split)
    print("real split:", "PASS" if not errs else "FAIL " + "; ".join(errs))
    leak = json.loads(raw)
    unit = leak["test_signal"][0]
    leak["injection_pool"] = leak["injection_pool"] + [unit]  # planted leak: a test signal event becomes injectable
    leak_errs = check(leak)
    print("planted leak (test_signal unit", unit, "moved into injection_pool):",
          "detected: " + leak_errs[0] if leak_errs else "NOT DETECTED")
    ok = not errs and bool(leak_errs)
    print("split_check", "OK" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
