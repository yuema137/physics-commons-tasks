"""Split check for supercdms-position. Usage: python -I split_check.py   (exit 0 = pass, and the planted leak fails)."""
import copy, csv, hashlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "data", "zenodo", "extracted", "CDMS_Dataset.csv")
EXPECTED = {"train": 5636, "test": 1515}
HOS = {-12.502, -29.5, -41.9}


def check(s, pos):
    errs = []
    for k, n in EXPECTED.items():
        if len(s[k]) != n or len(set(s[k])) != n:
            errs.append(f"{k}: {len(s[k])} ids ({len(set(s[k]))} unique), expected {n}")
    tr_u = {pos[i] for i in s["train"]}; te_u = {pos[i] for i in s["test"]}
    if te_u != HOS:
        errs.append(f"test units {sorted(te_u)} != published HOS {sorted(HOS)}")
    if tr_u & te_u:
        errs.append(f"unit leak: positions {sorted(tr_u & te_u)} appear in train and test")
    if set(s["train"]) & set(s["test"]):
        errs.append("event ids shared by train and test")
    return errs


def main():
    raw = open(CSV, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    s = json.load(open(os.path.join(HERE, "split.json")))
    rows = list(csv.DictReader(open(CSV)))
    pos = [round(float(r["y"]), 3) for r in rows]
    print("data sha256", sha, "| split.json records", s["data_sha256"])
    ok = sha == s["data_sha256"]
    errs = check(s, pos)
    print("split check:", "PASS" if ok and not errs else f"FAIL {errs}")
    # planted leak: move one test unit (all events of position -29.5) into train
    bad = copy.deepcopy(s)
    moved = [i for i in bad["test"] if pos[i] == -29.5]
    bad["train"] += moved
    leak_errs = check(bad, pos)
    print("planted leak (position -29.5 also in train):", "detected" if leak_errs else "NOT detected", leak_errs[:2])
    print("code: split_check.py sha256", hashlib.sha256(open(__file__, "rb").read()).hexdigest()[:16])
    sys.exit(0 if ok and not errs and leak_errs else 1)


main()
