"""Build the input files: allowed columns only, hits in random order, random event labels.

  python make_inputs.py --data sample-data --split sample     --out inputs-sample
  python make_inputs.py --data data        --split test       --out inputs-test --seed public
  python make_inputs.py --data data        --split validation --out inputs-val

Writes part-0000.parquet, ... (one row per event), timing_labels.json and event_map.json. The map is for the checker
only: a method must not read it. The order and the labels follow from the seed (SCORING.md section 8).
"""
import argparse
import os
import sys

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

import data_io as io_
from download import SAMPLE_SHARD

TYPES = {"x": pa.float32(), "y": pa.float32(), "z": pa.float32(), "detector": pa.uint8(), "volume_id": pa.uint8(),
         "layer_id": pa.uint16(), "surface_id": pa.uint32()}
SCHEMA = pa.schema([("event_id", pa.uint64())] + [(c, pa.list_(t)) for c, t in TYPES.items()])


def events_of(split_name, split):
    if split_name == "test":
        drop = set(split["test"]["excluded_from_results"])
        return [e for e in split["test"]["event_ids"] if e not in drop]
    return list(split["validation"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True)
    ap.add_argument("--split", choices=("test", "validation", "sample"), required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seed", default="public")
    ap.add_argument("--max-events", type=int, help="for trials; the result cannot be scored as a full test set")
    a = ap.parse_args()
    split = io_.read_json(os.path.join(io_.HERE, "split.json"))
    if a.split == "sample":
        f = pq.ParquetFile(io_.local_file(a.data, "tracker_hits", SAMPLE_SHARD))
        events = f.read(columns=["event_id"]).column(0).to_pylist()
    else:
        events = events_of(a.split, split)
    timing = events[:1000]
    events = events[:a.max_events]
    by_shard = {}
    for e in events:
        by_shard.setdefault(e // io_.PER_FILE, []).append(e)
    missing = [s for s in by_shard if not os.path.exists(io_.local_file(a.data, "tracker_hits", s))]
    if missing:
        sys.exit(f"{len(missing)} data files are missing, for example file {missing[0]}; run download.py")
    os.makedirs(a.out, exist_ok=True)
    if any(n.startswith("part-") for n in os.listdir(a.out)):
        sys.exit(f"{a.out} already holds input files; choose a new directory")
    entries = []
    for k, s in enumerate(io_.file_order(a.seed, by_shard)):
        rows = []
        for e, h in io_.iter_events(io_.local_file(a.data, "tracker_hits", s), io_.INPUT_COLUMNS, by_shard[s]):
            n = len(h["x"])
            order = io_.hit_order(a.seed, e, n)
            cols = {c: io_.to_np(h[c])[order] for c in io_.INPUT_COLUMNS}
            label = io_.event_label(a.seed, e)
            rows.append((label, cols))
            entries.append({"label": label, "event_id": e, "n_hits": n,
                            "sha256": io_.value_hash([cols[c].astype(TYPES[c].to_pandas_dtype())
                                                      for c in io_.INPUT_COLUMNS])})
        rows.sort(key=lambda r: r[0])
        with pq.ParquetWriter(os.path.join(a.out, f"part-{k:04d}.parquet"), SCHEMA, compression="zstd") as w:
            for label, cols in rows:
                w.write_table(pa.table([pa.array([label], pa.uint64())]
                                       + [pa.array([v], pa.list_(TYPES[c])) for c, v in cols.items()], schema=SCHEMA))
        print(f"part {k}: {len(rows)} events", flush=True)
    if len({x["label"] for x in entries}) != len(entries):
        sys.exit("two events have the same label; choose another seed")
    entries.sort(key=lambda x: x["label"])
    total = io_.inputs_sha256((x["label"], x["sha256"]) for x in entries)
    label_of = {x["event_id"]: x["label"] for x in entries}
    io_.write_json(os.path.join(a.out, "timing_labels.json"), [label_of[e] for e in timing if e in label_of], None)
    io_.write_json(os.path.join(a.out, "event_map.json"),
                   {"split": a.split, "seed": a.seed, "events": entries, "inputs_sha256": total}, None)
    print(f"{len(entries)} events written\ninputs_sha256 {total}")


if __name__ == "__main__":
    main()
