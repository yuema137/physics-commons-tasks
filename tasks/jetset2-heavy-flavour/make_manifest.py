"""Write the list `files` (SHA-256 of every file) into SUBMISSION/manifest.json. Run it last, after all predictions are made.

  python make_manifest.py --submission SUBMISSION"""
import argparse
import json
import os
import sys

from check import Refused, list_files, read_manifest, sha256


def write(sub):
    path = os.path.join(sub, "manifest.json")
    m = read_manifest(path)
    if not isinstance(m, dict):
        raise Refused("11.1", "manifest.json is not an object")
    files, _, odd = list_files(sub)
    if odd:
        raise Refused("2.2", f"{min(odd)} is a link or a special file; links are not followed")
    m["files"] = {f: sha256(os.path.join(sub, f)) for f in sorted(files)}
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        json.dump(m, f, indent=1)
    os.replace(path + ".tmp", path)
    return len(m["files"])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--submission", required=True)
    a = ap.parse_args()
    try:
        print(write(a.submission), "files listed in manifest.json")
    except (Refused, OSError) as e:
        print(f"make_manifest.py: {a.submission}: {e}", file=sys.stderr)
        sys.exit(1)
