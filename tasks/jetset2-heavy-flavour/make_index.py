"""Rebuild files.json from the CERN Open Data record and the file headers. Not needed for normal use; files.json is in the package."""
import concurrent.futures as cf
import json
import sys

import h5py
import requests

from remote import BASE, HttpFile

EXPECTED = {"train": 9859015723, "test": 1096231479}


def rows(name):
    for k in range(5):
        try:
            with h5py.File(HttpFile(BASE + name), "r") as f:
                return f["jets"].shape[0]
        except OSError as e:
            err = e
    raise err


def main(out):
    m = requests.get("https://opendata.cern.ch/api/records/atlas-160006", timeout=120).json()["metadata"]
    res = {"task": "jetset2-heavy-flavour", "record": "atlas-160006", "sample": False, "train": [], "test": []}
    for ix in m["_file_indices"]:
        for f in ix["files"]:
            name = f["uri"].split("ATL-SOFT-PUB-2026-002/")[1]
            kind = name.split("/")[0]
            e = {"name": name, "size": f["size"], "adler32": f["checksum"].split(":")[1]}
            if kind == "test":
                e["process"] = name.split("/")[1]
            res[kind].append(e)
    for kind in ("train", "test"):
        res[kind].sort(key=lambda e: (e.get("process", ""), int(e["name"].rsplit("_", 1)[1][:-3])))
        with cf.ProcessPoolExecutor(6) as ex:
            for e, n in zip(res[kind], ex.map(rows, [e["name"] for e in res[kind]])):
                e["rows"] = n
        total = sum(e["rows"] for e in res[kind])
        print(kind, len(res[kind]), "files", total, "jets")
        assert total == EXPECTED[kind], "row total differs from the record"
    with open(out, "w") as h:
        json.dump(res, h, indent=1)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "files.json")
