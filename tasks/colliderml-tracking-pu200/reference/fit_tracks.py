"""Kalman fit of task.md 7.3 for the tracks of a prediction file, with the published code and pyacts 48.5.0 (CPU).

  python reference/fit_tracks.py --taf work/Track-And-Field-Public --data sample-data --inputs inputs-sample \
         --predictions submission-sample/run0.parquet --out fits.parquet

Reported quantities only: no level depends on them. Needs Python 3.12 and `pip install -r reference/requirements-fit.txt`.
Every data file that is used is loaded by the reader as a whole (about 1.5 GB for a full file of 100 events).
"""
import argparse
import os
import sys

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import data_io as io_  # noqa: E402
import scoring as S  # noqa: E402

MIN_PT, MIN_MEAS, MAX_HOLES, MAX_OUTLIERS = 0.9, 7, 2, 2


def fit_file(taf, data, shard, tracks_of, threads):
    """{event id: [per track (fitted, passed, chi2, ndf, pt, d0, z0, phi, theta, qop)]}.

    tracks_of: {event id: list of arrays of ORIGINAL hit rows}. Tracks need at least 7 hits.
    """
    sys.path.insert(0, os.path.join(taf, "packages", "tracking_core", "src"))
    import acts
    import acts.examples as ex
    from acts.examples.dataset import addColliderML
    from tracking_core import colliderml_readers as cr
    from tracking_core import definitions as d
    from tracking_core import eval as ev

    u = acts.UnitConstants
    cfg = os.path.join(taf, "config")
    geometry = cr.load_tracking_geometry_from_json(os.path.join(cfg, "odd.json.zst"),
                                                   material_json=os.path.join(cfg, "material_map.json.zst"))
    field = acts.ConstantBField(acts.Vector3(0, 0, d.DEFAULT_BFIELD_TESLA * u.T))
    ids = pq.ParquetFile(io_.local_file(data, "tracker_hits", shard)).read(columns=["event_id"]).column(0).to_pylist()
    results = {}

    class Reader(ex.IAlgorithm):
        def __init__(self):
            ex.IAlgorithm.__init__(self, "TrackReader", acts.logging.WARNING)
            self.out = ex.WriteDataHandle(self, ex.ProtoTrackContainer, "out")
            self.out.initialize("prototracks")

        def execute(self, ctx):
            box = ex.ProtoTrackContainer()
            for hits in tracks_of.get(ids[ctx.eventNumber], []):
                t = ex.ProtoTrack()
                for i in hits.tolist():
                    t.append(i)
                box.append(t)
            self.out(ctx, box)
            return ex.ProcessCode.SUCCESS

    class Collector(ex.IAlgorithm):
        def __init__(self):
            ex.IAlgorithm.__init__(self, "FitCollector", acts.logging.WARNING)
            self.tracks = ex.ReadDataHandle(self, ex.ConstTrackContainer, "in")
            self.tracks.initialize("input_kf_tracks")

        def execute(self, ctx):
            event = ids[ctx.eventNumber]
            want = [set(h.tolist()) for h in tracks_of.get(event, [])]
            res, k = [None] * len(want), -1
            for t in self.tracks(ctx.eventStore):         # same order as the input tracks; failed fits are absent
                used = {ex.IndexSourceLink.fromSourceLink(s.uncalibratedSourceLink).index()
                        for s in t.trackStatesReversed if s.hasUncalibratedSourceLink}
                k += 1
                while k < len(want) and not used <= want[k]:
                    k += 1
                if k == len(want):
                    raise RuntimeError("a fitted track cannot be linked to an input track")
                p = [float(t.parameters[i]) for i in range(5)]
                pt = float(t.transverseMomentum) / u.GeV
                ok = pt >= MIN_PT and t.nMeasurements >= MIN_MEAS and t.nHoles <= MAX_HOLES and t.nOutliers <= MAX_OUTLIERS
                res[k] = (True, bool(ok), float(t.chi2), int(t.nDoF), pt, *p)
            results[event] = [r or (False, False, np.nan, 0, *([np.nan] * 6)) for r in res]
            return ex.ProcessCode.SUCCESS

    seq = ex.Sequencer(events=len(ids), numThreads=threads, logLevel=acts.logging.WARNING, failOnUnmaskedFpe=False)
    here = {t: os.path.abspath(os.path.dirname(io_.local_file(data, t, shard))) for t in ("tracker_hits", "particles")}
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:            # the reader takes directories: give it one file of each
        for t in here:
            os.makedirs(os.path.join(tmp, t))
            os.symlink(os.path.abspath(io_.local_file(data, t, shard)), os.path.join(tmp, t, "events.parquet"))
        with cr._plain_path(os.path.join(cfg, "geoid_map.csv.zst"), suffix=".csv") as gmap:
            from pathlib import Path
            addColliderML(seq, geometry, particlesDir=os.path.join(tmp, "particles"),
                          hitsDir=os.path.join(tmp, "tracker_hits"), tracksDir=None, readTracks=False,
                          geoIdMapPath=Path(gmap), logLevel=acts.logging.WARNING)
        seq.addAlgorithm(Reader())
        seq.addAlgorithm(ex.SpacePointMaker(
            level=acts.logging.WARNING, trackingGeometry=geometry, inputMeasurements="measurement_subset",
            outputSpacePoints="spacepoints",
            geometrySelection=[acts.GeometryIdentifier(volume=v) for v in d.PIXEL_SHORTSTRIP_VOLUMES]))
        ev._add_sample_reconstruction(
            seq, "input", "prototracks", geometry=geometry, field=field, fit=ev.make_kalman_fitter(geometry, field),
            calibrator=ex.makePassThroughCalibrator(), min_measurements=MIN_MEAS,
            measurement_groups=cr.detector_subregion_volumes(os.path.join(cfg, "odd.json.zst")))
        seq.addAlgorithm(Collector())
        seq.run()
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--taf", required=True, help="checkout of Track-And-Field-Public at v1.2.1-paper")
    ap.add_argument("--data", required=True)
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--predictions", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--no-cleanup", action="store_true", help="fit every track with at least 7 hits (for merge.py)")
    a = ap.parse_args()
    emap = io_.read_json(os.path.join(a.inputs, "event_map.json"))
    f = io_.PredictionFile(a.predictions)
    by = {}
    for x in emap["events"]:
        by.setdefault(x["event_id"] // io_.PER_FILE, []).append(x)
    rows, found, total = [], 0, 0
    for shard, entries in sorted(by.items()):
        tracks, labels, preds = {}, {}, {}
        for x in entries:
            n, order = x["n_hits"], io_.hit_order(emap["seed"], x["event_id"], x["n_hits"])
            pred = f.get(x["label"])
            h, ti, rank, lab = S.check_prediction(n, *pred)
            kept = S.clean_up(h, ti, rank, n, not a.no_cleanup)
            o = np.argsort(ti, kind="stable")
            cut = np.searchsorted(ti[o], np.arange(len(rank) + 1))
            tracks[x["event_id"]] = [np.sort(order[h[o[cut[k]:cut[k + 1]]]]) for k in kept.tolist()]
            labels[x["event_id"]], preds[x["event_id"]] = lab[kept], pred
        fits = fit_file(a.taf, a.data, shard, tracks, a.threads)
        want = [x["event_id"] for x in entries]
        hits = io_.iter_events(io_.local_file(a.data, "tracker_hits", shard), ["particle_id"], want)
        parts = io_.iter_events(io_.local_file(a.data, "particles", shard), io_.PARTICLE_COLUMNS, want)
        lab_of = {x["event_id"]: x["label"] for x in entries}
        for (e, h), (_, p) in zip(hits, parts):
            for lb, r in zip(labels[e].tolist(), fits[e]):
                rows.append((lab_of[e], lb, *r))
            pid = io_.to_np(h["particle_id"])
            truth = S.load_truth_arrays(pid[io_.hit_order(emap["seed"], e, len(pid))],
                                        *(io_.to_np(p[c]) for c in io_.PARTICLE_COLUMNS))
            hit, trk, rank, _ = preds[e]                 # keep the hits of passing tracks, free all others
            good = np.array([lb for lb, r in zip(labels[e].tolist(), fits[e]) if r[1]], dtype=np.int64)
            on = np.isin(trk, good) & (trk >= 0)
            off = np.setdiff1d(np.arange(len(pid)), hit[on].astype(np.int64))
            c, _ = S.score_event(truth, np.r_[hit[on].astype(np.int64), off], np.r_[trk[on], np.full(len(off), -1)],
                                 np.r_[rank[on], np.zeros(len(off), dtype=np.int64)], cleanup=False)
            found += c[S.INDEX["M_T_50"]]
            total += c[S.INDEX["N_T"]]
    names = ["event_id", "predicted_track_id", "fitted", "passed", "chi2", "ndf", "pt", "d0", "z0", "phi", "theta", "qop"]
    cols = list(zip(*rows)) if rows else [[] for _ in names]
    pq.write_table(pa.table({n: pa.array(list(c), pa.uint64() if n == "event_id" else None) for n, c in zip(names, cols)}), a.out)
    n = len(rows)
    print(f"{n} tracks, {sum(cols[2])} fitted, {sum(cols[3])} passed; efficiency after the fit "
          f"{found}/{total} = {100 * found / total if total else float('nan'):.3f} %")


if __name__ == "__main__":
    main()
