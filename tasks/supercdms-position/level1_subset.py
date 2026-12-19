"""Draw the level-1 subset: 1 of the 3 HOS source positions, from HMAC-SHA256(secret, submission commit hash).
Usage: python -I level1_subset.py <secret_file> <commit_hash>
The secret is held outside the task folder; its SHA-256 is published in task.md section 12 and the secret itself is
published when the round closes, so every drawn subset can be recomputed."""
import hashlib, hmac, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
HOS = [-41.9, -29.5, -12.502]  # sorted ascending; index = HMAC mod 3
secret = open(sys.argv[1], "rb").read()
print("secret sha256", hashlib.sha256(secret).hexdigest())
h = hmac.new(secret, sys.argv[2].strip().encode(), hashlib.sha256).hexdigest()
pos = HOS[int(h, 16) % 3]
split = json.load(open(os.path.join(HERE, "split.json")))
import csv
rows = list(csv.DictReader(open(os.path.join(HERE, "data", "zenodo", "extracted", "CDMS_Dataset.csv"))))
ids = [e for e in split["test"] if round(float(rows[e]["y"]), 3) == pos]
print(json.dumps({"commit": sys.argv[2].strip(), "hmac": h, "position_mm": pos, "n_events": len(ids)}))
