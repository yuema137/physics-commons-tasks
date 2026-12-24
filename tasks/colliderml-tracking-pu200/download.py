"""Get the data.

  python download.py sample                    5 validation events, about 0.1 GB transferred, into sample-data/
  python download.py full --shards 0-999       whole files with checksums and resume, into data/ (1.51 TB)
  python download.py full --shards 0-9 --trim  as above, but keep only test and validation events of each file
  python download.py full --dry-run            sizes only
"""
import argparse
import http.client
import os
import shutil
import sys
import time

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

import data_io as io_

SAMPLE_SHARD, SAMPLE_EVENTS = 900, 5


def column_arrays(table, column):
    """Values of a list column of a one-event table, as flat numpy arrays (nested lists give offsets and values)."""
    v = table.column(column).combine_chunks()
    if pa.types.is_integer(v.type):
        return [io_.to_np(v)]
    v = v.flatten()
    if pa.types.is_list(v.type):
        off = io_.to_np(v.offsets).astype(np.int64)
        return [off - off[0], io_.to_np(v.flatten())]
    a = io_.to_np(v)
    return [a.astype(np.uint8) if a.dtype == bool else a]


def sample_hash(root):
    """{table: value hash} over the sample events, all columns in file order (SCORING.md section 9)."""
    out = {"events": [], "hashes": {}}
    for t in io_.TABLES:
        f = pq.ParquetFile(os.path.join(root, io_.shard_path(t, SAMPLE_SHARD)))
        arrays, ids = [], []
        for g in range(f.num_row_groups):
            tab = f.read_row_group(g)
            for i in range(tab.num_rows):
                one = tab.slice(i, 1)
                ids.append(one.column("event_id")[0].as_py())
                for c in tab.column_names:
                    arrays += column_arrays(one, c)
        out["events"], out["hashes"][t] = ids, io_.value_hash(arrays)
    return out


def sample(root):
    val = set(io_.read_json(os.path.join(io_.HERE, "split.json"))["validation"])
    moved = 0
    for t in io_.TABLES:
        dst = os.path.join(root, io_.shard_path(t, SAMPLE_SHARD))
        if os.path.exists(dst):
            print("have", dst)
            continue
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        src = io_.RangeFile(io_.BASE_URL + io_.shard_path(t, SAMPLE_SHARD))
        f = pq.ParquetFile(src, pre_buffer=False, buffer_size=1 << 20)   # read page by page
        n, w = 0, pq.ParquetWriter(dst + ".part", f.schema_arrow.remove_metadata(), compression="zstd")
        for batch in f.iter_batches(batch_size=1, use_threads=False):
            if batch.column("event_id")[0].as_py() in val:
                w.write_table(pa.Table.from_batches([batch]).replace_schema_metadata(None))
                n += 1
                if n == SAMPLE_EVENTS:
                    break
        w.close()
        os.replace(dst + ".part", dst)
        moved += src.transferred
        print(f"{t}: {n} events, {src.transferred / 1e6:.0f} MB transferred", flush=True)
    want = io_.read_json(os.path.join(io_.HERE, "data_manifest.json")).get("sample")
    got = sample_hash(root)
    if want is None:
        print("no sample hash in data_manifest.json")
    elif got != want:
        sys.exit("FAILED: the sample does not have the published values; delete the directory and try again")
    else:
        print(f"sample OK: events {got['events']}, value hashes equal data_manifest.json")


def fetch(entry, dst):
    """Download one file; continues a .part file; checks size and SHA-256."""
    part = dst + ".part"
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    tries = longest = wrong = 0                                  # tries since the .part file last became longer than before
    while tries < 4 and wrong < 4:
        if tries:
            time.sleep(5 * 2 ** (tries - 1))
        tries += 1
        have = os.path.getsize(part) if os.path.exists(part) else 0
        if have > entry["size"]:
            os.remove(part)
            have = 0
        if have < entry["size"]:
            try:
                with io_.http_open(io_.BASE_URL + entry["path"], {"Range": f"bytes={have}-"} if have else {}) as r:
                    with open(part, "ab" if have and r.status == 206 else "wb") as f:
                        shutil.copyfileobj(r, f, 1 << 20)
            except (OSError, http.client.HTTPException) as e:
                print("  interrupted, trying again:", e, flush=True)
        now = os.path.getsize(part) if os.path.exists(part) else 0
        if now > longest:
            tries, longest = 1, now
        if now == entry["size"]:
            if io_.sha256_file(part) == entry["sha256"]:
                os.replace(part, dst)
                return
            os.remove(part)
            wrong, longest = wrong + 1, 0
            print("  wrong checksum, starting this file again", flush=True)
    sys.exit(f"FAILED: {entry['path']}")


def trim(dst, keep):
    f = pq.ParquetFile(dst)
    w = pq.ParquetWriter(dst + ".trim", f.schema_arrow.remove_metadata(), compression="zstd")
    for batch in f.iter_batches(batch_size=1, use_threads=False):
        if batch.column("event_id")[0].as_py() in keep:
            w.write_table(pa.Table.from_batches([batch]).replace_schema_metadata(None))
    w.close()
    os.replace(dst + ".trim", dst + ".trimmed.parquet")
    os.remove(dst)


def full(a):
    man = io_.read_json(os.path.join(io_.HERE, "data_manifest.json"))
    split = io_.read_json(os.path.join(io_.HERE, "split.json"))
    keep = set(split["test"]["event_ids"]) | set(split["validation"])
    shards = []
    for part in a.shards.split(","):
        lo, _, hi = part.partition("-")
        shards += range(int(lo), int(hi or lo) + 1)
    todo = []
    for k in shards:
        for t in a.tables.split(","):
            e = man["tables"][t]["files"][k]
            dst = os.path.join(a.data, e["path"])
            if not os.path.exists(dst) and not os.path.exists(dst + ".trimmed.parquet"):
                todo.append((e, dst))
    size = sum(e["size"] for e, _ in todo)
    print(f"{len(todo)} files to download, {size / 1e9:.1f} GB")
    if a.dry_run:
        return
    os.makedirs(a.data, exist_ok=True)
    need = max((e["size"] for e, _ in todo), default=0) * 2 + size * 0.15 if a.trim else size
    if shutil.disk_usage(a.data).free < need * 1.02:
        sys.exit(f"not enough free disk: about {need / 1e9:.0f} GB needed (see --trim)")
    for i, (e, dst) in enumerate(todo, 1):
        print(f"[{i}/{len(todo)}] {e['path']}", flush=True)
        fetch(e, dst)
        if a.trim:
            trim(dst, keep)
    print("done; every file had the published SHA-256")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=("sample", "full"))
    ap.add_argument("--data", help="target directory (default: sample-data or data)")
    ap.add_argument("--shards", default="0-999", help="e.g. 0-9,42")
    ap.add_argument("--tables", default=",".join(io_.TABLES))
    ap.add_argument("--trim", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    a.data = a.data or ("sample-data" if a.mode == "sample" else "data")
    sample(a.data) if a.mode == "sample" else full(a)


if __name__ == "__main__":
    main()
