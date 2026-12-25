"""Score the released CKF tracks and compare with the published counts of arXiv:2612.25133 (no submission needed).

  python verify_ckf.py --data DATA --shards 625,969        files that are on disk
  python verify_ckf.py --remote --shards 0-999 --out ckf   whole test list, file by file over HTTP (about 0.57 TB
                                                            transferred, no file kept); rerun the command to resume

Each file gives one small JSON in --out; memory use does not grow with the number of files. Several processes can share
one --out if they work on different files; a last run over all files then adds the results.

The published counts and our scoring treat one case differently: a track with exactly half of its hits from each of two
particles. We take the smaller particle id. ACTS takes the particle that its loop over the hits meets first, for these
tracks the particle of the first entry of `hit_ids` (sources.md, "Definitions"). This program counts with both rules.
The ACTS rule is used here only, for the comparison; check.py never uses it.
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
FORMAT = 2                                        # of the files in --out; version 1.1 wrote files without a number
LOOSE = ["fakes"] + [f"{q}_{s}{x}" for s in S.SELECTIONS for q, x in (("M", "_50"), ("L", ""))]   # all that a tie can change


def loose_counts(truth, hit_ids, first_wins):
    """The counts LOOSE of one event without clean-up. `hit_ids`: one list per track, in the released order.
    A tie for the majority goes to the particle met first (`first_wins`, ACTS) or to the smaller particle id (ours)."""
    owner, n_p = truth["hit_particle"], truth["n_p"]          # particles are numbered in increasing particle id
    c = dict.fromkeys(LOOSE, 0)
    found = {}
    for hits in hit_ids:
        n_t = len(hits)
        if n_t < S.MIN_HITS:
            continue
        m = {}                                                # keeps the order of first appearance
        for p in owner[hits].tolist():
            if p >= 0:
                m[p] = m.get(p, 0) + 1
        best = max(m.values(), default=0)
        tied = [p for p in m if m[p] == best]
        p = None if not tied else tied[0] if first_wins else min(tied)
        if p is not None and 2 * best >= n_t and 2 * best >= n_p[p]:
            found[p] = found.get(p, 0) + 1
        else:
            c["fakes"] += 1
    for s in S.SELECTIONS:
        inside = [k for p, k in found.items() if truth["sel"][s][p]]
        c[f"M_{s}_50"], c[f"L_{s}"] = len(inside), sum(inside)
    return c


def released_tracks(hit_ids):
    """The hit lists of one event; a hit listed twice on one track counts once, at its first place."""
    flat, off = io_.to_np(hit_ids.values).astype(np.int64), io_.to_np(hit_ids.offsets).astype(np.int64)
    out = [flat[a:b] for a, b in zip(off[:-1], off[1:])]
    return [t if len(np.unique(t)) == len(t) else np.array(list(dict.fromkeys(t.tolist()))) for t in out]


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
        tracks = released_tracks(trk["hit_ids"])
        ours, acts = (loose_counts(truth, tracks, first_wins) for first_wins in (False, True))
        assert all(ours[k] == raw[S.INDEX[k]] for k in LOOSE), "the two counts with our tie rule differ"
        rows[str(e)] = {"raw": raw.tolist(), "clean": cl.tolist(), "acts": [acts[k] for k in LOOSE], "sums": sums.tolist(),
                        "repeated_hits": rep}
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


def read_counts(path):
    """The stored counts of one file, or None if they are missing or of another format."""
    if not os.path.exists(path):
        return None
    d = io_.read_json(path)
    if d.get("format") == FORMAT:
        return d["events"]
    print(f"{path} has another format; it is computed again", flush=True)
    return None


def totals(c):
    t = dict(zip(S.COUNT_NAMES, c.sum(0).tolist()))
    return with_duplicates(t)


def with_duplicates(t):
    for s in ("T", "H"):
        t[f"duplicates_{s}"] = t[f"L_{s}"] - t[f"M_{s}_50"]
    return t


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
    raw, clean, acts, ids, rep = [], [], [], [], 0
    for s in shards:
        name = os.path.join(a.out, f"shard-{s:05d}{'-all' if a.all_events else ''}")
        path = f"{name}.v{FORMAT}.json"
        wanted = [e for e in range(s * 100, s * 100 + 100) if (a.all_events and e not in excluded) or e in scored]
        t0 = time.time()
        rows = None if a.edges else read_counts(path)
        if rows is None:
            if os.path.exists(name + ".json"):
                print(f"{name}.json is from version 1.1 and has no counts with the ACTS tie rule; not used, computing again", flush=True)
            rows = run_shard(s, wanted, a.data, a.remote, near) if wanted else {}
            io_.write_json(path, {"format": FORMAT, "events": rows}, None)
        for e in rows:
            ids.append(int(e))
            raw.append(rows[e]["raw"])
            clean.append(rows[e]["clean"])
            acts.append(rows[e]["acts"])
            rep += rows[e]["repeated_hits"]
        print(f"file {s}: {len(rows)} events, {time.time() - t0:.0f} s", flush=True)
    if not ids:
        print("RESULT: these files have no event to count")
        return
    raw, clean = np.array(raw), np.array(clean)
    print(f"{len(ids)} events; repeated hits inside a released track: {rep}")
    complete = set(ids) == scored
    ours, cleaned = totals(raw), totals(clean)
    theirs = with_duplicates({**ours, **dict(zip(LOOSE, np.array(acts).sum(0).tolist()))})
    print("counts without clean-up. ACTS rule: a tie for the majority goes to the first hit's particle; our rule: to the smaller id")
    print(f"  {'':13s} {'published':>10s} {'ACTS rule':>10s} {'':9s} {'our rule':>10s} {'ours - ACTS rule':>17s} {'with clean-up':>14s}")
    for k, v in PUBLISHED.items():
        word = "" if not complete else "EQUAL" if theirs[k] == v else "DIFFERENT"
        print(f"  {k:13s} {v if complete else '-':>10} {theirs[k]:>10d} {word:9s} {ours[k]:>10d} {ours[k] - theirs[k]:>+17d} {cleaned[k]:>14d}")
    ok = all(theirs[k] == v for k, v in PUBLISHED.items())
    if complete:
        print(f"with our rule, {sum(ours[k] == v for k, v in PUBLISHED.items())} of {len(PUBLISHED)} counts equal the published ones")
    for label, c in (("without clean-up", raw), ("with clean-up", clean)):
        print(f"our rule, {label}")
        for m in ("eff_T_90", "eff_T_50", "eff_high_pT_90", "fake_rate"):
            q = S.Metric(m, [c])
            if q.null:
                print(f"  {m:15s} no value: nothing to count in these events")
                continue
            error = "no event error from one event" if q.b2 is None else f"+- {S.to_float(q.b2, 100):.3f} %"
            print(f"  {m:15s} {float(q.mean) * 100:.3f} {error}")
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
