"""Rerun the public TN25-86M ONNX file in float32 on test jets and compare with the released scores. tn25_autocast.py does the same in bfloat16.

  python tn25_rerun.py get    --model TN25-86M.onnx                                   # 344 MB, checked against the ATLAS SHA-256
  python tn25_rerun.py run    --model TN25-86M.onnx --out rerun --rows 0:1000000      # resumable, blocks of 1000 jets
  python tn25_rerun.py report --out rerun                                             # writes rerun/report.json

This is a diagnosis only: the released scores define the reference, whatever the result (task.md, section 10).
The ONNX file takes one jet per call. Use --workers for more processes. For a GPU install onnxruntime-gpu, add
--provider CUDAExecutionProvider and choose the GPU with CUDA_VISIBLE_DEVICES. Several machines: disjoint --rows ranges, same --out."""
import argparse
import hashlib
import json
import multiprocessing
import os
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import requests

from remote import add_options, limit, open_file, temporary

URL = "https://gitlab.cern.ch/atlas/open-data/jetset2-open-data/-/raw/b49a3f5d/models/TN25-86M.onnx"
SHA256 = "2cf3f4ad5b03c479526f13fd550d199b6f51125ba95d9b1606d01f2cf7727d00"
BLOCK = 1000
# Input variables in the order of training/TN25-86M.yaml in the ATLAS repository, commit b49a3f5d.
VARS = {
    "jets": "pt_btagJes eta_btagJes".split(),
    "tracks": """d0 z0SinTheta dphi deta qOverP lifetimeSignedD0Significance lifetimeSignedZ0SinThetaSignificance phiUncertainty thetaUncertainty
        qOverPUncertainty numberOfPixelHits numberOfSCTHits numberOfInnermostPixelLayerHits numberOfNextToInnermostPixelLayerHits
        numberOfInnermostPixelLayerSharedHits numberOfInnermostPixelLayerSplitHits numberOfPixelSharedHits numberOfPixelSplitHits
        numberOfSCTSharedHits leptonID muon_quality muon_qOverPratio muon_momentumBalanceSignificance
        muon_scatteringNeighbourSignificance""".split(),
    "flows": "pt energy deta dphi isCharged".split(),
    "electrons": """pt ptfrac ptrel dr abs_eta eta phi ftag_et qOverP d0RelativeToBeamspot d0RelativeToBeamspotSignificance ftag_ptVarCone30OverPt
        numberOfPixelHits numberOfSCTHitsInclDead ftag_deltaPOverP eProbabilityHT deltaEta1 deltaPhiRescaled2 ftag_energyOverP Rhad Rhad1
        Eratio weta2 Rphi Reta wtots1 f1 f3""".split()}
COLS = ("pb", "pc", "pu", "ptau")


def get(path):
    if not os.path.exists(path):
        with requests.get(URL, stream=True, timeout=60) as r:
            r.raise_for_status()
            with open(path + ".part", "wb") as f:
                for b in r.iter_content(1 << 20):
                    f.write(b)
        os.replace(path + ".part", path)
    with open(path, "rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != SHA256:
            raise SystemExit(f"{path}: SHA-256 differs from the value of the ATLAS repository; delete it and repeat")
    print("model complete, SHA-256 matches")


def constituents(a, names):
    a = a[a["valid"].astype(bool)]
    x = np.stack([a[v].astype(np.float32) for v in names], 1) if len(a) else np.zeros((0, len(names)), np.float32)
    return np.nan_to_num(x, nan=0.0, posinf=0.0, neginf=0.0)


def init(model, provider, threads, source, name):
    global SESS, READ, OUT
    import onnxruntime as ort
    o = ort.SessionOptions()
    o.intra_op_num_threads, o.inter_op_num_threads = threads, 1
    SESS = ort.InferenceSession(model, o, providers=[provider])
    if SESS.get_providers()[0] != provider:
        raise SystemExit(f"{provider} is not available in this onnxruntime")
    names = [x.name for x in SESS.get_outputs()]
    OUT = [next(n for n in names if n.endswith("_" + c)) for c in COLS]
    READ = open_file(source, name)


def work(job):
    a, b, dst, rel = job
    f, reader = READ
    t0 = time.time()
    x = {k: reader(k)(a, b, v + (["valid"] if k != "jets" else ["eventNumber", "flavour_label", "absEta_btagJes"])) for k, v in VARS.items()}
    out, t = np.zeros((b - a, 4), np.float32), time.time()
    for i in range(b - a):
        j = np.array([[x["jets"][v][i] for v in VARS["jets"]]], np.float32)
        r = SESS.run(OUT, {
            "jet_features": j, "track_features": constituents(x["tracks"][i], VARS["tracks"]),
            "flow_features": constituents(x["flows"][i], VARS["flows"]), "electron_features": constituents(x["electrons"][i], VARS["electrons"])})
        out[i] = [v.ravel()[0] for v in r]
    dt = time.time() - t
    j = x["jets"]
    tmp = temporary(dst, ".npz")
    np.savez(tmp, rerun=out, released=rel, flav=j["flavour_label"], pt=j["pt_btagJes"], abseta=j["absEta_btagJes"],
             electrons=x["electrons"]["valid"].sum(1), seconds=dt)
    os.replace(tmp, dst)
    return dst, dt, t - t0


def run(a):
    lo, hi = map(int, a.rows.split(":"))
    if lo % BLOCK or hi <= lo:
        raise SystemExit(f"--rows A:B needs A < B and A a multiple of {BLOCK}")
    os.makedirs(a.out, exist_ok=True)
    settings = {"file": a.file, "provider": a.provider, "model_sha256": SHA256}
    note = os.path.join(a.out, "settings.json")
    if os.path.exists(note) and json.load(open(note)) != settings:
        raise SystemExit(f"{a.out} belongs to a run with other settings; choose another --out")
    get(a.model)
    json.dump(settings, open(note, "w"))
    tag = os.path.basename(a.file)[:-3]
    jobs = [(s, min(s + BLOCK, hi), os.path.join(a.out, f"{tag}_{s:09d}_{min(s + BLOCK, hi):09d}.npz")) for s in range(lo, hi, BLOCK)]
    jobs = [j for j in jobs if not os.path.exists(j[2])]
    print(f"{len(jobs)} blocks to do", flush=True)
    if jobs:                                                   # the score columns have very large chunks: read them once
        a0, b0 = jobs[0][0], jobs[-1][1]
        _, reader = open_file(a.source, a.file)
        rel = np.stack([reader(f"TN25-86M_{c}")(a0, b0) for c in COLS], 1).astype(np.float32)
        jobs = [j + (rel[j[0] - a0:j[1] - a0],) for j in jobs]
    context = multiprocessing.get_context("spawn") if a.source.startswith("root://") else None      # an XRootD client does not survive a fork
    with ProcessPoolExecutor(a.workers, mp_context=context, initializer=init, initargs=(a.model, a.provider, a.threads, a.source, a.file)) as ex:
        for dst, dt, rd in ex.map(work, jobs):
            print(f"{os.path.basename(dst)}: inference {dt:.1f} s, reading {rd:.1f} s", flush=True)


def report(a):
    import scoring as S
    names = sorted(n for n in os.listdir(a.out) if n.endswith(".npz") and not n.endswith(".tmp.npz"))
    if not names:
        raise SystemExit("no finished blocks")
    last = 0
    for n in names:
        lo, hi = map(int, n[:-4].split("_")[-2:])
        if lo < last:
            raise SystemExit(f"{n} overlaps with the block before it; delete one of them")
        last = hi
    z = [np.load(os.path.join(a.out, n)) for n in names]
    c = {k: np.concatenate([x[k] for x in z]) for k in ("rerun", "released", "flav", "pt", "abseta", "electrons")}

    def disc(p):
        p = p.astype(np.float64)
        return np.log(p[:, 0]) - np.log(0.2 * p[:, 1] + 0.1 * p[:, 3] + 0.7 * p[:, 2])
    d = disc(c["rerun"]) - disc(c["released"])

    def stat(x):
        return {"jets": len(x), "mean": float(x.mean()), "std": float(x.std()), "median_abs": float(np.median(abs(x))), "p99_abs": float(np.quantile(abs(x), 0.99))} if len(x) else {"jets": 0}
    out = {"jets": len(d), "blocks": len(names), "all": stat(d), "no_electron": stat(d[c["electrons"] == 0]), "with_electron": stat(d[c["electrons"] > 0]),
           "b": stat(d[c["flav"] == 0]), "seconds_per_jet": float(sum(x["seconds"] for x in z) / len(d))}
    m = (c["pt"] >= 20000) & (c["pt"] < 250000) & (c["abseta"] < 2.5)
    b, cj, li = m & (c["flav"] == 0), m & (c["flav"] == 1), m & np.isin(c["flav"], S.LIGHT)

    def eff_at(p, tc, tl):
        """Largest b efficiency with at most tc tagged c-jets in the c cut and tl tagged light jets in the light cut."""
        r = []
        for s, bg, t in ((S.score_b(p), cj, tc), (S.score_b(p), li, tl)):
            v = np.sort(s[bg])[::-1]
            r.append((s[b] > v[t]).sum() / b.sum() if t < len(v) else 1.0)
        return float(min(r))
    if b.sum() >= 1000:
        s = S.score_b(c["released"])
        cut = np.sort(s[b])[::-1][int(np.ceil(0.77 * b.sum())) - 1]
        tc, tl = int((s[cj] >= cut).sum()), int((s[li] >= cut).sum())
        out["region_M_natural"] = {"b": int(b.sum()), "c_tagged": tc, "light_tagged": tl, "E_released": eff_at(c["released"], tc, tl), "E_rerun": eff_at(c["rerun"], tc, tl)}
    json.dump(out, open(os.path.join(a.out, "report.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
    print(f"standard deviation of the D_b difference: {out['all']['std']:.4f}; for comparison, 1 million jets on an A100: 0.138 with float32, 0.0225 with bfloat16 autocast (task.md, section 10)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["get", "run", "report"])
    ap.add_argument("--model", default="TN25-86M.onnx")
    add_options(ap)
    ap.add_argument("--file", default="test/ttbar/pp_output_test_ttbar_0.h5")
    ap.add_argument("--rows", default="0:1000")
    ap.add_argument("--out", default="rerun")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--provider", default="CPUExecutionProvider")
    a = ap.parse_args()
    limit(a.connections)
    get(a.model) if a.step == "get" else run(a) if a.step == "run" else report(a)
