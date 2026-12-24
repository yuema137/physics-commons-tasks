"""Score the released CKF tracks and compare with the published counts of arXiv:2612.25133 (no submission needed).

  python verify_ckf.py --data DATA --shards 625,969        files that are on disk
  python verify_ckf.py --remote --shards 0-999 --out ckf   whole test list, file by file over HTTP (about 0.57 TB
                                                            transferred, no file kept); rerun the command to resume

Each file gives one small JSON in --out; memory use does not grow with the number of files.
"""
import argparse
import os
import time

import numpy as np

import data_io as io_
import scoring as S

PUBLISHED = {"N_T": 8084608, "N_P": 8876262, "N_H": 458104, "M_T_50": 7791804, "M_T_90": 6703522,
             "tracks": 15123440, "fakes": 496600, "duplicates_T": 676, "M_P_50": 7844483, "M_P_90": 6703522,
             "M_P_100": 5596000, "M_H_50": 414264, "M_H_90": 367563, "M_H_100": 315870, "duplicates_H": 24}


def ckf_prediction(hit_ids, track_id, n_hits):
    """The released tracks as (hit, track, rank); rank: most hits first, ties to the smaller track_id."""
    flat, off = io_.to_np(hit_ids.values).astype(np.int64), io_.to_np(hit_ids.offsets).astype(np.int64)
    n = np.diff(off)
    flat = flat[off[0]:off[-1]]
    t = np.repeat(np.arange(len(n)), n)
    rank = np.empty(len(n), dtype=np.int64)
    rank[np.lexsort((track_id, -n))] = np.arange(1, len(n) + 1)
    pairs = np.unique(t * n_hits + flat)          # a hit listed twice on one track counts once
    t, h = pairs // n_hits, pairs % n_hits
    off_track = np.setdiff1d(np.arange(n_hits), h)
    return (np.concatenate([h, off_track]), np.concatenate([t, np.full(len(off_track), -1)]),
            np.concatenate([rank[t], np.zeros(len(off_track), dtype=np.int64)]), len(flat) - len(pairs))


def run_shard(shard, wanted, data, remote, near):
    src = [io_.RangeFile(io_.BASE_URL + io_.shard_path(t, shard)) if remote
           else io_.local_file(data, t, shard) for t in io_.TABLES]
    its = [io_.iter_events(s, c, wanted) for s, c in
           zip(src, (["particle_id"], io_.PARTICLE_COLUMNS, ["hit_ids", "track_id"]))]
    rows = {}
    for (e, hits), (e2, parts), (e3, trk) in zip(*its):
        assert e == e2 == e3, "tables are not in the same event order"
        try:
            truth = S.load_truth_arrays(io_.to_np(hits["particle_id"]),
                                        *(io_.to_np(parts[c]) for c in io_.PARTICLE_COLUMNS))
        except S.BrokenEvent as why:
            print(f"event {e} skipped: {why}", flush=True)
            continue
        h, t, r, rep = ckf_prediction(trk["hit_ids"], io_.to_np(trk["track_id"]), len(truth["hit_particle"]))
        raw, sums = S.score_event(truth, h, t, r, cleanup=False)
        cl, _ = S.score_event(truth, h, t, r)
        rows[str(e)] = {"raw": raw.tolist(), "clean": cl.tolist(), "sums": sums.tolist(), "repeated_hits": rep}
        if near is not None:
            edge_distance(truth, near)
    return rows


def edge_distance(truth, near):
    """Smallest relative distance of any candidate particle to each selection edge."""
    base = truth["n_p"] >= 1
    p2, z2, r2 = truth["pt2"][base], truth["pz2"][base], truth["rho2"][base]
    for name, val, edge in ([(f"pt2_{k}", p2, e) for k, e in enumerate(S.PT2_EDGES)]
                            + [(f"eta_{k}", z2 / np.where(p2 > 0, p2, np.inf), e) for k, e in enumerate(S.SINH2_ETA) if k]
                            + [("rho2_4", r2, 4.0), ("abs_vz_200", np.abs(truth["vz"][base]), 200.0)]):
        d = np.abs(val / edge - 1)
        a = near.setdefault(name, [1.0, 0, 0])
        a[0] = min(a[0], float(d.min()))
        a[1] += int((d < 1e-6).sum())
        a[2] += int((d < 2.0 ** -50).sum())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", default="data")
    ap.add_argument("--remote", action="store_true")
    ap.add_argument("--shards", default="0-999")
    ap.add_argument("--all-events", action="store_true", help="also events outside the test list")
    ap.add_argument("--out", default="ckf_counts")
    ap.add_argument("--per-event-tracks", help="JSON {event id: published number of tracks} to compare with")
    ap.add_argument("--edges", action="store_true", help="print how close particles come to the selection edges")
    a = ap.parse_args()
    shards = []
    for part in a.shards.split(","):
        lo, _, hi = part.partition("-")
        shards += range(int(lo), int(hi or lo) + 1)
    split = io_.read_json(os.path.join(io_.HERE, "split.json"))
    scored = set(split["test"]["event_ids"]) - set(split["test"]["excluded_from_results"])
    excluded = set(split["test"]["excluded_from_results"])
    os.makedirs(a.out, exist_ok=True)
    near = {} if a.edges else None
    raw, clean, ids, rep = [], [], [], 0
    for s in shards:
        path = os.path.join(a.out, f"shard-{s:05d}{'-all' if a.all_events else ''}.json")
        wanted = [e for e in range(s * 100, s * 100 + 100) if (a.all_events and e not in excluded) or e in scored]
        t0 = time.time()
        if a.edges or not os.path.exists(path):
            io_.write_json(path, run_shard(s, wanted, a.data, a.remote, near) if wanted else {}, None)
        rows = io_.read_json(path)
        for e in rows:
            ids.append(int(e))
            raw.append(rows[e]["raw"])
            clean.append(rows[e]["clean"])
            rep += rows[e]["repeated_hits"]
        print(f"file {s}: {len(rows)} events, {time.time() - t0:.0f} s", flush=True)
    raw, clean = np.array(raw), np.array(clean)
    print(f"{len(ids)} events; repeated hits inside a released track: {rep}")
    complete = set(ids) == scored
    ok = True
    for label, c in (("without clean-up", raw), ("with clean-up", clean)):
        tot = dict(zip(S.COUNT_NAMES, c.sum(0).tolist()))
        tot["duplicates_T"], tot["duplicates_H"] = tot["L_T"] - tot["M_T_50"], tot["L_H"] - tot["M_H_50"]
        print(label)
        for k, v in PUBLISHED.items():
            line = f"  {k:13s} {tot[k]:>10d}   per event {tot[k] / len(ids):10.4f}   published {v / 9998:10.4f}"
            if complete and label == "without clean-up":
                ok &= tot[k] == v
                line += f"   {'EQUAL' if tot[k] == v else 'DIFFERENT'} ({v})"
            print(line)
        for m in ("eff_T_90", "eff_T_50", "eff_high_pT_90", "fake_rate"):
            q = S.Metric(m, [c])
            print(f"  {m:15s} {float(q.mean) * 100:.3f} +- {S.to_float(q.b2, 100):.3f} %")
    if a.per_event_tracks:
        pub = {int(k): v for k, v in io_.read_json(a.per_event_tracks).items()}
        both = [(raw[i][S.INDEX["tracks"]], pub[e]) for i, e in enumerate(ids) if e in pub]
        print(f"scored tracks per event: {sum(x == y for x, y in both)} of {len(both)} events equal the published number")
    if near is not None:
        print("edge: smallest relative distance, particles within 1e-6, within 2^-50")
        for k, v in near.items():
            print(f"  {k:12s} {v[0]:.2e} {v[1]} {v[2]}")
    print("RESULT:", "all published counts reproduced" if complete and ok else
          "published counts NOT reproduced" if complete else "partial sample; totals cannot be compared")


if __name__ == "__main__":
    main()
