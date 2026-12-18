"""Verify the downloaded files against the record's adler32 checksums and write data_manifest.json
with SHA-256. Usage: python -I reference/make_manifest.py <record_json> <data_dir> <out>"""
import hashlib
import json
import os
import sys
import zlib


def digests(path):
    a = 1
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 24)
            if not b:
                break
            a = zlib.adler32(b, a)
            h.update(b)
    return f"{a & 0xffffffff:08x}", h.hexdigest()


def main(record_json, data, out):
    rec = json.load(open(record_json))["metadata"]
    index = {f["filename"]: f for f in rec["_file_indices"][0]["files"]}
    files = []
    for name in sorted(os.listdir(data)):
        if not name.endswith(".root"):
            continue
        p = os.path.join(data, name)
        ad, sha = digests(p)
        ref = index[name]
        ok = ref["checksum"] == f"adler32:{ad}" and ref["size"] == os.path.getsize(p)
        print(name, ad, ref["checksum"], "OK" if ok else "MISMATCH")
        if not ok:
            raise SystemExit(f"checksum mismatch for {name}")
        files.append({"name": name, "bytes": os.path.getsize(p), "adler32": ad, "sha256": sha,
                      "uri": ref["uri"]})
    g = "Cert_271036-284044_13TeV_Legacy2016_Collisions16_JSON.txt"
    gad, gsha = digests(os.path.join(data, g))
    man = {
        "source": "CERN Open Data Portal record 30522, /DoubleMuon/Run2016G-UL2016_MiniAODv2_NanoAODv9-v2/NANOAOD",
        "doi": rec["doi"],
        "version": "record 30522 as published 2024 (dataset version -v2); 29 files, 45,235,604 events, 42,213,844,893 bytes",
        "license": rec["license"]["attribution"],
        "subset": "9 of the 29 files, chosen by size (0.13-1.39 GB) before looking at their content",
        "files": files,
        "validated_runs": {"record": "CERN Open Data Portal record 14220 (2023)", "name": g, "bytes": os.path.getsize(os.path.join(data, g)),
                            "adler32": gad, "sha256": gsha,
                            "uri": "https://opendata.cern.ch/record/14220/files/" + g},
        "rochester_corrections": {
            "name": "RoccoR2016bUL.txt",
            "sha256": "53b6e1a2f511775520ff40f87a8ed4540ab9aa6cbfcfda7795be81bc7af54544",
            "uri": "https://raw.githubusercontent.com/cms-btv-pog/BTVNanoCommissioning/master/src/BTVNanoCommissioning/data/MUO/roccor/RoccoR2016bUL.txt",
            "identical_copy": "https://raw.githubusercontent.com/latinos/LatinoAnalysis/UL_production/NanoGardener/python/data/RoccoR2016bUL.txt (first committed 2021-12-07)",
            "note": "official source gitlab.cern.ch/akhukhun/roccor requires a CERN login; the two public copies are byte-identical"},
    }
    json.dump(man, open(out, "w"), indent=1)
    print("wrote", out, "total bytes", sum(f["bytes"] for f in files))


if __name__ == "__main__":
    main(*sys.argv[1:4])
