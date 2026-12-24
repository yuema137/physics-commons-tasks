"""Literal count of shared collisions between two `particles` files, by the rule of task.md section 5.

  python tests/overlap_brute_force.py A.parquet B.parquet        A: pileup_only_pu0 file, B: ttbar_pu200 file; about 2 minutes, 6 GB of memory

It checks the control of overlap_search.py and imports nothing of this package: dictionaries and multisets instead of a sorted index.
Same author as overlap_search.py. It also prints the count by the short key that version 1.0 of task.md used.
"""
import collections
import sys

import pyarrow.parquet as pq


def collisions(path):
    """{(event_id, vertex_primary): Counter of the energies of the particles with `primary` true}"""
    out = {}
    f = pq.ParquetFile(path)
    for batch in f.iter_batches(batch_size=1, columns=["event_id", "vertex_primary", "primary", "energy"]):
        row = batch.to_pydict()
        for v, p, e in zip(row["vertex_primary"][0], row["primary"][0], row["energy"][0]):
            if p:
                out.setdefault((row["event_id"][0], v), collections.Counter())[e] += 1
    return out


def main():
    a, b = collisions(sys.argv[1]), collisions(sys.argv[2])
    size = {k: sum(c.values()) for d in (a, b) for k, c in d.items()}
    where = collections.defaultdict(list)
    for k, c in b.items():
        if size[k] >= 5:
            for e in c:
                where[e].append(k)
    matched, events = set(), set()
    for k, c in a.items():
        if size[k] < 5:
            continue
        for other in {x for e in c for x in where.get(e, ())}:
            equal = sum((c & b[other]).values())
            if equal >= 5 and 2 * equal >= min(size[k], size[other]):
                matched.add(k)
                events.add(other[0])
    print(f"rule of section 5: {len(matched)} of {sum(size[k] >= 5 for k in a)} collisions of A with at least 5 primary particles match, "
          f"in {len(events)} events of B, {min(events, default=None)} to {max(events, default=None)}")
    print("events of B:", *sorted(events))

    def key(c):
        x = sorted(c.elements(), reverse=True) + [0.0]
        return x[0], x[1], len(x) - 1
    ka, kb = {key(c): k for k, c in a.items()}, {key(c) for c in b.values()}
    print(f"short key of version 1.0 (two largest energies, number of particles): {sum(q in kb and q[2] >= 5 for q in ka)} of {len(ka)} different keys; "
          f"collisions with exactly 2 primary particles: {sum(size[k] == 2 for k in a)}, with 3 or 4: {sum(size[k] in (3, 4) for k in a)}")


if __name__ == "__main__":
    main()
