"""Download the data.

  python download.py sample --out sample                  # about 160 MB: the first rows of 9 files, with the released layout
  python download.py full --what test --out data          # 1.59 TB (train: 14.19 TB); resumes, and checks Adler-32

  python download.py full --what test --out data --source xrootd         # the same by XRootD, needs requirements-xrootd.txt

  python download.py verify --what test --out data --report hashes.json   # sizes, Adler-32 and SHA-256 of files already present

Repeat the same command after an interruption."""
import argparse
import hashlib
import json
import os
import sys
import time
import zlib

import h5py
import numpy as np
import requests

from remote import COUNTER, ChunkedDataset, add_options, fetch, is_remote, limit, open_file

HERE = os.path.dirname(os.path.abspath(__file__))
SAMPLE = {"train": [("train/jetset2-release_v1.pp_output_train-full_0.h5", 50_000), ("train/jetset2-release_v1.pp_output_train-full_176.h5", 10_000)],
          "test": [("test/ttbar/pp_output_test_ttbar_0.h5", 40_000), ("test/Zprime/pp_output_test_Zprime_5.h5", 10_000),
                   ("test/qcd/pp_output_test_qcd_20.h5", 8_000), ("test/VHbb/pp_output_test_VHbb_0.h5", 3_000),
                   ("test/VHcc/pp_output_test_VHcc_0.h5", 3_000), ("test/VHtautau/pp_output_test_VHtautau_0.h5", 3_000),
                   ("test/Gammatautau/pp_output_test_Gammatautau_0.h5", 3_000)]}
OBJECTS = ("jets", "tracks", "electrons", "flows")
SCORES = ("TN25-86M_pb", "TN25-86M_pc", "TN25-86M_pu", "TN25-86M_ptau")


def head_of_chunk(url, dset, src, n):
    """First n values of a flat dataset with very large gzip chunks, without reading the whole chunk."""
    off, size = ChunkedDataset(src, dset).index(0, 1)[(0,)]
    need = min(size, n * dset.dtype.itemsize + 65536)
    raw = zlib.decompressobj().decompress(fetch(url, off, off + need))
    if len(raw) < n * dset.dtype.itemsize:
        raw = zlib.decompress(fetch(url, off, off + size))
    return np.frombuffer(raw[: n * dset.dtype.itemsize], dset.dtype)


def value_hash(path):
    """SHA-256 over names, types and values, independent of the HDF5 container."""
    d = hashlib.sha256()
    with h5py.File(path, "r") as f:
        for k in sorted(f):
            a = f[k][:]
            for n in a.dtype.names or [None]:
                x = np.ascontiguousarray(a if n is None else a[n])
                d.update(f"{k}/{n}/{x.dtype.str}/{x.shape}".encode())
                d.update(x.tobytes())
    return d.hexdigest()


def sample(out, source):
    full = json.load(open(os.path.join(HERE, "files.json")))
    known_path = os.path.join(HERE, "sample_sha256.json")
    known = json.load(open(known_path)) if os.path.exists(known_path) else {}
    index, bad = {"task": full["task"], "record": full["record"], "sample": True, "train": [], "test": []}, []
    for kind, items in SAMPLE.items():
        for name, n in items:
            dst = os.path.join(out, name)
            if not os.path.exists(dst):
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                t = time.time()
                f, reader = open_file(source, name)
                with h5py.File(dst + ".part", "w") as g:
                    for k in OBJECTS:
                        g.create_dataset(k, data=reader(k)(0, n), chunks=(1000,) + f[k].shape[1:], compression="gzip", compression_opts=1)
                    for k in SCORES if kind == "test" else ():
                        x = head_of_chunk(source + name, f[k], f_src(source, name), n) if is_remote(source) else f[k][:n]
                        g.create_dataset(k, data=x)
                os.replace(dst + ".part", dst)
                print(f"{name}: {n} rows, {time.time() - t:.0f} s, {COUNTER['bytes'] / 1e6:.0f} MB so far", flush=True)
            h = value_hash(dst)
            if name in known and known[name] != h:
                bad.append(name)
            e = {"name": name, "rows": n, "size": os.path.getsize(dst), "value_sha256": h}
            if kind == "test":
                e["process"] = name.split("/")[1]
            index[kind].append(e)
    json.dump(index, open(os.path.join(out, "files.json"), "w"), indent=1)
    if bad:
        raise SystemExit("values differ from sample_sha256.json: " + ", ".join(bad) + "; delete these files and repeat")
    print("sample complete" + (", hashes match" if known else ", no reference hashes in the package"))


def f_src(source, name):
    from remote import HttpFile
    return HttpFile(source + name)


def adler(path):
    a = 1
    with open(path, "rb") as f:
        while b := f.read(1 << 24):
            a = zlib.adler32(b, a)
    return f"{a:08x}"


def verify(out, what, match, report):
    """Reads every file once. Files already in the report with the same size and time stamp are not read again."""
    index = json.load(open(os.path.join(HERE, "files.json")))
    items = [e for k in (("train", "test") if what == "all" else (what,)) for e in index[k] if match in e["name"]]
    done = json.load(open(report)) if os.path.exists(report) else {}
    count = {"ok": 0, "FAIL": 0, "missing": 0}
    for e in items:
        path = os.path.join(out, e["name"])
        if not os.path.exists(path):
            count["missing"] += 1
            print("missing", e["name"])
            continue
        st, r = os.stat(path), done.get(e["name"])
        if not r or (r["size"], r["mtime_ns"]) != (st.st_size, st.st_mtime_ns):
            a, d = 1, hashlib.sha256()
            with open(path, "rb") as f:
                while b := f.read(1 << 24):
                    a = zlib.adler32(b, a)
                    d.update(b)
            r = done[e["name"]] = {"size": st.st_size, "mtime_ns": st.st_mtime_ns, "adler32": f"{a:08x}", "sha256": d.hexdigest()}
            with open(report + ".tmp", "w") as f:
                json.dump(done, f, indent=1)
            os.replace(report + ".tmp", report)
        status = "ok" if (r["size"], r["adler32"]) == (e["size"], e["adler32"]) else "FAIL"
        count[status] += 1
        print(status, e["name"], r["sha256"], flush=True)
    print(f"{count['ok']} ok, {count['FAIL']} failed, {count['missing']} missing of {len(items)}")
    return 0 if count["ok"] == len(items) else 1


def full(out, what, source, match):
    index = json.load(open(os.path.join(HERE, "files.json")))
    items = [e for k in (("train", "test") if what == "all" else (what,)) for e in index[k] if match in e["name"]]
    print(f"{len(items)} files, {sum(e['size'] for e in items) / 1e12:.2f} TB")
    for e in items:
        dst = os.path.join(out, e["name"])
        if os.path.exists(dst):
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        part = dst + ".part"
        for k in range(1000):
            have = os.path.getsize(part) if os.path.exists(part) else 0
            if have >= e["size"]:
                break
            try:
                if source.startswith("root://"):
                    with open(part, "ab") as f:
                        while have < e["size"]:
                            b = fetch(source + e["name"], have, min(have + (1 << 24), e["size"]), tries=1)
                            f.write(b)
                            have += len(b)
                    continue
                with requests.get(source + e["name"], headers={"Range": f"bytes={have}-"}, stream=True, timeout=60) as r:
                    if r.status_code != 206:
                        raise OSError(f"HTTP {r.status_code}")
                    with open(part, "ab") as f:
                        for b in r.iter_content(1 << 20):
                            f.write(b)
            except (requests.RequestException, OSError) as err:
                print(f"{e['name']}: {err}; trying again", flush=True)
                time.sleep(min(2 ** k, 60))
        if os.path.getsize(part) != e["size"] or adler(part) != e["adler32"]:
            raise SystemExit(f"{part}: size or Adler-32 differs from the record; delete it and repeat")
        os.replace(part, dst)
        print("ok", e["name"], flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["sample", "full", "verify"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--what", choices=["train", "test", "all"], default="test")
    ap.add_argument("--match", default="", help="full and verify: only files whose name contains this text")
    add_options(ap)
    ap.add_argument("--report", default="hashes.json", help="verify mode: result file")
    a = ap.parse_args()
    limit(a.connections)
    if a.mode == "sample":
        sample(a.out, a.source)
    elif a.mode == "verify":
        sys.exit(verify(a.out, a.what, a.match, a.report))
    else:
        full(a.out, a.what, a.source, a.match)
    sys.exit(0)
