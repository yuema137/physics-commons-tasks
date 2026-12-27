"""Download the three archives of the Zenodo record and check their SHA-256.  python -I download.py RAW_DIR [--parts valid test]"""
import argparse
import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l1data import ARCHIVES, RECORD, file_sha256

ap = argparse.ArgumentParser()
ap.add_argument("raw")
ap.add_argument("--parts", nargs="+", default=["train", "valid", "test"], choices=["train", "valid", "test"])
a = ap.parse_args()
os.makedirs(a.raw, exist_ok=True)
for part in a.parts:
    name = part + ".tar"
    path = os.path.join(a.raw, name)
    if not (os.path.exists(path) and file_sha256(path) == ARCHIVES[name]):
        req = urllib.request.Request(RECORD.format(name), headers={"User-Agent": "research-client/1.0"})
        with urllib.request.urlopen(req) as r, open(path + ".part", "wb") as f:
            for b in iter(lambda: r.read(1 << 22), b""):
                f.write(b)
        got = file_sha256(path + ".part")
        if got != ARCHIVES[name]:
            sys.exit("%s: SHA-256 is %s, expected %s; the file is kept as %s.part" % (name, got, ARCHIVES[name], name))
        os.replace(path + ".part", path)
    print(name, "SHA-256 confirmed", flush=True)
