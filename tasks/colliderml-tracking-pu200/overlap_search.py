"""Overlap search of task.md section 5: which training events share a collision with a validation or test event?

  python overlap_search.py --control --out overlap-control     positive control on two pairs of files (0.22 GB)
  python overlap_search.py --out overlap --jobs 8              the full search; run the same command again to resume

Three steps, each resumed file by file:
  1. reduce   read event_id, vertex_primary, primary and energy of every `particles` file of ttbar_pu200 and ttbar_pu0 over
              HTTP (or from --data DIR), and keep the energies of the primary particles of each collision;
  2. index    a sorted list of all energies of 3,000 validation and test events, used by all processes through one memory map;
  3. compare  every collision of every event with this index. Steps 2 and 3 are repeated for the next 3,000 events, and so on.

A collision is the set of particles of one event with `primary` true and the same `vertex_primary`. Two collisions of different
events match if they have at least 5 equal energies, and at least half as many as the smaller collision has particles.
Energies are equal if their binary32 values are the same; a value that occurs several times counts as often as it occurs in both.
Collisions with fewer than 5 primary particles are skipped. No rounding: an energy that differs in the last bit is another energy.

The directory --out gets overlap_report.txt and overlap_report.json. Only a complete search (all files of both data sets) also
writes overlap_forbidden.json = {data set: [event ids]}. Copy that file next to check.py: this opens ttbar_pu0 for training.
Memory: at most 3.5 GB while an index is built; else 1.7 GB for the index, shared by all processes, and 1.3 GB per process.
Exit code: 0 complete or control passed; 1 failed, run again; 3 partial search as asked, no list written.
"""
import argparse
import hashlib
import multiprocessing
import os
import shutil
import sys
import time
import zipfile

import numpy as np
import pyarrow.parquet as pq

import data_io as io_

LAYOUT = {"ttbar_pu200": (1000, 100), "ttbar_pu0": (1000, 1000)}      # files, events per file
COLUMNS = ["event_id", "vertex_primary", "primary", "energy"]
MIN_COMMON = 5
PAIRS_AT_ONCE = 5_000_000
EVENTS_PER_INDEX = 3000                                          # sets the memory: 140 million energies, 1.7 GB on disk
FORMAT = 1
# Control. Files of pileup_only_pu0 and ttbar_pu200; then, by tests/overlap_brute_force.py, which shares no code with this program:
# collisions with 5 or more primary particles, those that match, and the ttbar_pu200 events they are in (number, first, last)
CONTROL = {(500, 900): (7738, 4926, 32, 90016, 90047), (42, 414): (7725, 3707, 24, 41473, 41499)}


def data_path(sample, k):
    return f"data/{sample}_particles/train-{k:05d}-of-01000.parquet"


def save(path, **arrays):
    """All or nothing: an interrupted run leaves no half-written file under the final name."""
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "wb") as f:
        np.savez(f, **arrays)
    os.replace(tmp, path)


def load(path):
    """Arrays of a finished file, or None if it is missing or damaged (then it is made again)."""
    try:
        with np.load(path) as z:
            return {k: z[k] for k in z.files}                    # reading checks the CRC of every array
    except (OSError, ValueError, KeyError, EOFError, zipfile.BadZipFile):
        return None


# --- step 1 ----------------------------------------------------------------------------------------------------------
def collisions(event, offsets, vertex, primary, energy):
    """Energies (as binary32 bit patterns) sorted by event, vertex and value, and the table of collisions."""
    ev = np.repeat(np.arange(len(event), dtype=np.uint64), np.diff(offsets))
    if vertex.min(initial=0) < 0 or vertex.max(initial=0) >= 1 << 16:
        raise ValueError("vertex_primary does not fit in 16 bits")
    bits = energy.astype("<f4").view("<u4").astype(np.uint64)
    key = np.sort((ev << np.uint64(48) | vertex.astype(np.uint64) << np.uint64(32) | bits)[primary])
    group = key >> np.uint64(32)
    first = np.flatnonzero(np.r_[True, group[1:] != group[:-1]]) if len(key) else np.zeros(0, np.int64)
    size = np.diff(np.r_[first, len(key)])
    keep = size >= MIN_COMMON
    return {"energy": (key & np.uint64(0xFFFFFFFF)).astype(np.uint32)[np.repeat(keep, size)], "size": size[keep].astype(np.uint32),
            "event": event[(group[first[keep]] >> np.uint64(16)).astype(np.int64)],
            "vertex": (group[first[keep]] & np.uint64(0xFFFF)).astype(np.uint16), "skipped": np.array([int((~keep).sum())])}


def reduce_file(job):
    sample, k, per_file, data, dst = job
    t0 = time.time()
    try:
        local = data and os.path.join(data, data_path(sample, k))
        src = local if local and os.path.exists(local) else io_.RangeFile(io_.BASE_URL + data_path(sample, k))
        f = pq.ParquetFile(src, pre_buffer=False)
        parts, ids = [], []
        for b in f.iter_batches(batch_size=max(1, per_file // 20), columns=COLUMNS, use_threads=False):
            col = {c: b.column(b.schema.get_field_index(c)) for c in COLUMNS}
            if any(c.null_count for c in col.values()) or any(col[c].flatten().null_count for c in COLUMNS[1:]):
                raise ValueError("null values")
            off = {c: io_.to_np(col[c].offsets).astype(np.int64) for c in COLUMNS[1:]}
            off = {c: o - o[0] for c, o in off.items()}
            if any(not np.array_equal(off["energy"], o) for o in off.values()):
                raise ValueError("lists of different length in one event")
            flat = {c: io_.to_np(col[c].flatten()) for c in COLUMNS[1:]}
            if flat["energy"].dtype != np.float32 or flat["primary"].dtype != bool:
                raise ValueError("unexpected column type")
            ids.append(io_.to_np(col["event_id"]).astype(np.int64))
            parts.append(collisions(ids[-1], off["energy"], flat["vertex_primary"].astype(np.int64), flat["primary"], flat["energy"]))
        ids = np.concatenate(ids)
        if len(np.unique(ids)) != len(ids) or ids.min() < k * per_file or ids.max() >= (k + 1) * per_file:
            raise ValueError("event ids occur twice or do not belong to this file")
        out = {c: np.concatenate([p[c] for p in parts]) for c in parts[0]}
        out["skipped"] = out["skipped"].sum(keepdims=True)
        save(dst, ids=ids, format=np.array([FORMAT]), **out)
        return None, f"{sample} file {k}: {len(ids)} events, {len(out['size'])} collisions, {getattr(src, 'transferred', 0) / 1e6:.0f} MB transferred, {time.time() - t0:.0f} s"
    except Exception as e:                                        # one bad file must not stop the others
        return f"{sample} file {k}: {type(e).__name__}: {e}", None


# --- step 2 ----------------------------------------------------------------------------------------------------------
def build_index(files, wanted, directory):
    """keys.npy: sorted (energy bits << 32 | collision number); energy.npy, start.npy, event.npy, vertex.npy in collision order."""
    energy, size, event, vertex, found = [], [], [], [], set()
    for path in files:
        d = load(path)
        if d is None:
            raise RuntimeError(f"{path} is missing or damaged; delete it and run again")
        found |= set(d["ids"].tolist()) & wanted if wanted is not None else set(d["ids"].tolist())
        use = np.isin(d["event"], list(wanted)) if wanted is not None else np.ones(len(d["event"]), bool)
        energy.append(d["energy"][np.repeat(use, d["size"])])
        size.append(d["size"][use])
        event.append(d["event"][use])
        vertex.append(d["vertex"][use])
    energy, size = np.concatenate(energy), np.concatenate(size).astype(np.int64)
    arrays = {"energy": energy, "start": np.r_[0, np.cumsum(size)], "event": np.concatenate(event), "vertex": np.concatenate(vertex)}
    os.makedirs(directory, exist_ok=True)
    for k, a in arrays.items():
        np.save(os.path.join(directory, k + ".npy"), a)
    keys = energy.astype(np.uint64)
    del energy, arrays
    keys <<= np.uint64(32)
    keys |= np.repeat(np.arange(len(size), dtype=np.uint64), size)
    keys.sort()
    np.save(os.path.join(directory, "keys.npy"), keys)
    io_.write_json(os.path.join(directory, "done.json"), {"events": sorted(found), "collisions": len(size), "energies": len(keys)}, None)


# --- step 3 ----------------------------------------------------------------------------------------------------------
def common(a, b):
    """Number of equal values of two lists, with multiplicity."""
    (x, n), (y, m) = np.unique(a, return_counts=True), np.unique(b, return_counts=True)
    _, i, j = np.intersect1d(x, y, assume_unique=True, return_indices=True)
    return int(np.minimum(n[i], m[j]).sum())


def compare_arrays(d, ref, same_sample):
    """Rows (event, vertex, size, reference event, vertex, size, equal energies) of all pairs with at least MIN_COMMON equal energies."""
    e, size = d["energy"], d["size"].astype(np.int64)
    start = np.r_[0, np.cumsum(size)]
    order = np.argsort(e, kind="stable")                          # sorted look-ups stay close together in the index
    q = e[order].astype(np.uint64) << np.uint64(32)
    lo, hi = np.empty(len(e), np.int64), np.empty(len(e), np.int64)
    lo[order] = np.searchsorted(ref["keys"], q)
    hi[order] = np.searchsorted(ref["keys"], q | np.uint64(0xFFFFFFFF), side="right")
    n = hi - lo
    total, rows, a = np.r_[0, np.cumsum(n)], [], 0
    n_ref = len(ref["event"])
    while a < len(size):                                          # whole collisions, so that all their pairs are counted together
        b = max(a + 1, int(np.searchsorted(total[start], total[start[a]] + PAIRS_AT_ONCE, side="right")) - 1)
        s = slice(start[a], start[b])
        m = n[s]
        at = np.repeat(lo[s] - np.r_[0, np.cumsum(m)[:-1]], m) + np.arange(m.sum())
        r = (np.asarray(ref["keys"][at]) & np.uint64(0xFFFFFFFF)).astype(np.int64)
        c = np.repeat(np.repeat(np.arange(a, b), size[a:b]), m)
        pair, count = np.unique(c * n_ref + r, return_counts=True)
        for p in pair[count >= MIN_COMMON].tolist():              # count is never too small; repeated values can make it too large
            i, j = divmod(p, n_ref)
            if same_sample and d["event"][i] == ref["event"][j]:
                continue
            other = ref["energy"][ref["start"][j]:ref["start"][j + 1]]
            k = common(e[start[i]:start[i + 1]], other)
            if k >= MIN_COMMON:
                rows.append([int(d["event"][i]), int(d["vertex"][i]), int(size[i]), int(ref["event"][j]), int(ref["vertex"][j]), len(other), k])
        a = b
    return rows


def compare_file(job):
    sample, k, src, directory, dst = job
    t0 = time.time()
    try:
        d = load(src)
        if d is None:
            os.path.exists(src) and os.remove(src)
            raise ValueError("the reduced file was damaged and is removed; run again")
        ref = {n: np.load(os.path.join(directory, n + ".npy"), mmap_mode="r") for n in ("keys", "energy", "start", "event", "vertex")}
        rows = compare_arrays(d, ref, sample == "ttbar_pu200")
        io_.write_json(dst, {"sample": sample, "file": k, "events": len(d["ids"]), "collisions": len(d["size"]),
                             "skipped": int(d["skipped"][0]), "pairs": rows}, None)
        return None, f"compared {sample} file {k}: {len(rows)} pairs with {MIN_COMMON} or more equal energies, {time.time() - t0:.1f} s"
    except Exception as e:
        return f"compare {sample} file {k}: {type(e).__name__}: {e}", None


def is_match(row):
    return row[6] >= MIN_COMMON and 2 * row[6] >= min(row[2], row[5])


# --- all steps -------------------------------------------------------------------------------------------------------
def in_parallel(fn, tasks, jobs):
    """Runs all tasks, also after an error. Returns the errors."""
    bad = []

    def note(i, r):
        if r[0]:
            bad.append(r[0])
        print(f"[{i}/{len(tasks)}] {r[0] and 'FAILED ' + r[0] or r[1]}", flush=True)
    if jobs > 1 and len(tasks) > 1:
        with multiprocessing.get_context("spawn").Pool(jobs) as pool:
            for i, r in enumerate(pool.imap_unordered(fn, tasks), 1):
                note(i, r)
    else:
        for i, t in enumerate(tasks, 1):
            note(i, fn(t))
    return bad


def numbers(text, n):
    out = set()
    for part in text.split(",") if text else []:
        lo, _, hi = part.partition("-")
        out |= set(range(int(lo), int(hi or lo) + 1))
    if out and max(out) >= n:
        raise SystemExit(f"file numbers go from 0 to {n - 1}")
    return sorted(out)


def search(out, chosen, layout, wanted, data, jobs):
    """chosen: {data set: file numbers}. Returns (index summary, results per file) or None after an error."""
    red = lambda s, k: os.path.join(out, "reduced", f"{s}-{k:05d}.npz")
    os.makedirs(os.path.join(out, "reduced"), exist_ok=True)
    files = [(s, k) for s in chosen for k in chosen[s]]
    todo = [(s, k, layout[s][1], data, red(s, k)) for s, k in files if not os.path.exists(red(s, k))]
    print(f"step 1: {len(files) - len(todo)} files are done, {len(todo)} to read", flush=True)
    if in_parallel(reduce_file, todo, jobs):
        return None
    groups = [None]
    if wanted is not None:
        groups = [sorted(wanted)[i:i + EVENTS_PER_INDEX] for i in range(0, len(wanted), EVENTS_PER_INDEX)]
    total, merged = {"events": [], "collisions": 0, "energies": 0}, {}
    for g, events in enumerate(groups, 1):
        name = hashlib.sha256(repr((FORMAT, MIN_COMMON, chosen["ttbar_pu200"], events)).encode()).hexdigest()[:12]
        index, res = os.path.join(out, "index-" + name), os.path.join(out, "compared-" + name)
        os.makedirs(res, exist_ok=True)
        path = lambda s, k: os.path.join(res, f"{s}-{k:05d}.json")
        todo = [(s, k, red(s, k), index, path(s, k)) for s, k in files if not os.path.exists(path(s, k))]
        if not os.path.exists(os.path.join(res, "index.json")) or todo and not os.path.exists(os.path.join(index, "done.json")):
            print(f"step 2, part {g} of {len(groups)}: building the index", flush=True)
            build_index([red("ttbar_pu200", k) for k in chosen["ttbar_pu200"]], None if events is None else set(events), index)
            shutil.copy(os.path.join(index, "done.json"), os.path.join(res, "index.json"))
        summary = io_.read_json(os.path.join(res, "index.json"))
        print(f"step 3, part {g} of {len(groups)}: {len(summary['events'])} events, {summary['collisions']} collisions, "
              f"{summary['energies']} energies in the index; {len(todo)} files to compare", flush=True)
        if in_parallel(compare_file, todo, jobs):
            return None
        shutil.rmtree(index, ignore_errors=True)                  # the results are kept, the index is not needed again
        for k in total:
            total[k] += summary[k]
        for f in files:
            r = io_.read_json(path(*f))
            if f in merged:
                merged[f]["pairs"] += r["pairs"]
            else:
                merged[f] = r
    return total, list(merged.values())


def report(out, layout, split, summary, results):
    test, val = set(split["test"]["event_ids"]), set(split["validation"])
    forbidden, lines, matches, near = {s: set() for s in layout}, [], [], 0
    shared = set()                                                # matches between two validation or test events
    for r in results:
        for row in r["pairs"]:
            if not is_match(row):
                near += 1
                continue
            matches.append([r["sample"], *row])
            if r["sample"] == "ttbar_pu200" and row[0] in test | val:
                shared.add((min(row[0], row[3]), max(row[0], row[3])))
            else:
                forbidden[r["sample"]].add(row[0])
    lost = sorted((test | val) - set(summary["events"]))
    complete = not lost
    for s, (n, per) in layout.items():
        mine = [r for r in results if r["sample"] == s]
        complete &= len(mine) == n
        events = sum(r["events"] for r in mine)
        lines.append(f"{s}: {len(mine)} of {n} files, {events} events" + (f" ({len(mine) * per - events} fewer than expected)" if events != len(mine) * per else "")
                     + f", {sum(r['collisions'] for r in mine)} collisions, {sum(r['skipped'] for r in mine)} skipped (fewer than {MIN_COMMON} primary particles); "
                     f"training events with a match: {len(forbidden[s])}")
    head = [f"Overlap search, {io_.REPO} at revision {io_.REVISION}", "COMPLETE" if complete else "PARTIAL: overlap_forbidden.json is not written",
            f"index: {len(summary['events'])} of {len(test | val)} validation and test events, {summary['collisions']} collisions, {summary['energies']} energies"]
    tail = [f"matching pairs of collisions: {len(matches)}", f"pairs with {MIN_COMMON} or more equal energies, but fewer than half of the smaller collision (no match): {near}",
            f"pairs of validation or test events that share a collision (reported only): {len(shared)}"]
    text = "\n".join(head + lines + tail)
    with open(os.path.join(out, "overlap_report.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    io_.write_json(os.path.join(out, "overlap_report.json"), {
        "complete": complete, "revision": io_.REVISION, "summary": text.split("\n"), "validation_or_test_pairs": sorted(shared),
        "match_columns": ["data set", "event", "vertex", "primary particles", "validation or test event", "its vertex", "its primary particles", "equal energies"],
        "matches": matches}, None)
    path = os.path.join(out, "overlap_forbidden.json")
    if complete:
        io_.write_json(path, {s: sorted(v) for s, v in forbidden.items()}, None)
    elif os.path.exists(path):
        os.remove(path)
    print(text)
    return complete


def control(out, data, jobs):
    """pileup_only_pu0 shares collisions with ttbar_pu200. Two file pairs with counts from a separate program."""
    layout = {"ttbar_pu200": (1000, 100), "pileup_only_pu0": (1000, 10000)}
    r = search(out, {"ttbar_pu200": [b for _, b in CONTROL], "pileup_only_pu0": [a for a, _ in CONTROL]}, layout, None, data, jobs)
    if r is None:
        return False
    by, ok = {(x["sample"], x["file"]): x for x in r[1]}, True
    for (a, b), want in CONTROL.items():
        found = [x for x in by["pileup_only_pu0", a]["pairs"] if is_match(x)]
        events = {x[3] for x in found}
        got = (by["pileup_only_pu0", a]["collisions"], len({(x[0], x[1]) for x in found}), len(events), min(events, default=None), max(events, default=None))
        ok &= got == want
        print(f"pileup_only_pu0 file {a}, ttbar_pu200 file {b}: {got[1]} of {got[0]} collisions match, in {got[2]} events, {got[3]} to {got[4]}; "
              + ("as expected" if got == want else f"EXPECTED {want}"))
    inside = sum(is_match(x) for b in (b for _, b in CONTROL) for x in by["ttbar_pu200", b]["pairs"])
    ok &= inside == 0
    print(f"between different events of ttbar_pu200: {inside} matches, expected 0")
    print("CONTROL PASSED" if ok else "CONTROL FAILED: do not use this program's lists")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="overlap", help="working directory; keep it to resume")
    ap.add_argument("--data", help="use DATA/data/<data set>_particles/... where the file is there, and HTTP for the rest")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--pu200", default=None, help="file numbers, e.g. 0-9,42 (default: all)")
    ap.add_argument("--pu0", default=None, help="file numbers (default: all)")
    ap.add_argument("--control", action="store_true")
    a = ap.parse_args()
    if a.control:
        sys.exit(0 if control(a.out, a.data, a.jobs) else 1)
    chosen = {s: numbers(f"0-{LAYOUT[s][0] - 1}" if x is None else x, LAYOUT[s][0]) for s, x in (("ttbar_pu200", a.pu200), ("ttbar_pu0", a.pu0))}
    if not chosen["ttbar_pu200"]:
        ap.error("--pu200 needs at least one file")
    split = io_.read_json(os.path.join(io_.HERE, "split.json"))
    r = search(a.out, chosen, LAYOUT, set(split["test"]["event_ids"]) | set(split["validation"]), a.data, a.jobs)
    if r is None:
        sys.exit("FAILED for the files above. Finished files are kept: run the same command again.")
    sys.exit(0 if report(a.out, LAYOUT, split, *r) else 3)


if __name__ == "__main__":
    main()
