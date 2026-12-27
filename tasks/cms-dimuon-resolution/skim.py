"""Build the task's dimuon skim from the pinned NanoAOD files.

Usage:  python -I skim.py [data_dir] [out_file]

Selection (fixed by the task, see task.md section 6):
  * luminosity section in the 2016 legacy validated-runs list (CERN Open Data record 14220,
    Cert_271036-284044_13TeV_Legacy2016_Collisions16_JSON.txt);
  * HLT_Mu17_TrkIsoVVL_Mu8_TrkIsoVVL(_DZ) or HLT_Mu17_TrkIsoVVL_TkMu8_TrkIsoVVL(_DZ) fired;
  * muons with Muon_tightId, |eta| < 2.4, pt > 5 GeV, |dxy| < 0.2 cm, |dz| < 0.5 cm;
  * the two highest-pt such muons form the pair; they must have opposite charge;
  * leading muon pt > 20 GeV, subleading > 10 GeV (above the Mu17/Mu8 trigger plateau);
  * pair mass (uncorrected) in [2.5, 4.5] or [8.0, 12.0] or [60, 120] GeV.
Every stored muon field is an allowed input (task.md section 4) except run/luminosityBlock/event,
which are kept only as keys.

Portability (v1.2.1): the pair mass is computed in float32, with sinh computed in float64 and rounded, so that the
selection does not depend on the system math library. The float32 sin and cos are numpy's own vector code, which is the
same on arm64 and on x86-64 with AVX2 and FMA3. Without FMA3 one pair at a window edge differs and the digest of
check.py does not match.
"""
import json
import sys
import os
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import uproot
import awkward as ak

HERE = os.path.dirname(os.path.abspath(__file__))
TRIG = ["HLT_Mu17_TrkIsoVVL_Mu8_TrkIsoVVL", "HLT_Mu17_TrkIsoVVL_Mu8_TrkIsoVVL_DZ",
        "HLT_Mu17_TrkIsoVVL_TkMu8_TrkIsoVVL", "HLT_Mu17_TrkIsoVVL_TkMu8_TrkIsoVVL_DZ"]
MUF = ["pt", "eta", "phi", "charge", "ptErr", "nTrackerLayers", "nStations", "tunepRelPt",
       "dxy", "dxyErr", "dxybs", "dz", "dzErr", "tightId", "pfRelIso04_all", "tkRelIso"]
OUT_MUF = ["pt", "eta", "phi", "charge", "ptErr", "nTrackerLayers", "nStations", "tunepRelPt",
           "dxy", "dxyErr", "dxybs", "dz", "dzErr", "pfRelIso04_all", "tkRelIso"]
MMU = 0.1056583755


def load_golden(path):
    g = json.load(open(path))
    return {int(r): np.array(v, dtype=np.int64) for r, v in g.items()}


def in_golden(run, lumi, golden):
    ok = np.zeros(len(run), dtype=bool)
    for r in np.unique(run):
        sel = run == r
        rng = golden.get(int(r))
        if rng is None:
            continue
        l = lumi[sel][:, None]
        ok[sel] = ((l >= rng[None, :, 0]) & (l <= rng[None, :, 1])).any(axis=1)
    return ok


def sinh(x):
    """sinh computed in float64 and rounded to the dtype of x. The float32 sinh of the system math library differs
    between platforms in the last bit, which moved two pairs across the mass window edges on x86 Linux (v1.2.1)."""
    x = np.asarray(x)
    return np.sinh(x.astype(np.float64)).astype(x.dtype)


def mass(pt1, eta1, phi1, pt2, eta2, phi2):
    def p4(pt, eta, phi):
        px, py, pz = pt * np.cos(phi), pt * np.sin(phi), pt * sinh(eta)
        e = np.sqrt(px**2 + py**2 + pz**2 + MMU**2)
        return e, px, py, pz
    e1, x1, y1, z1 = p4(pt1, eta1, phi1)
    e2, x2, y2, z2 = p4(pt2, eta2, phi2)
    m2 = (e1 + e2) ** 2 - (x1 + x2) ** 2 - (y1 + y2) ** 2 - (z1 + z2) ** 2
    return np.sqrt(np.maximum(m2, 0))


def process(args):
    path, golden_path = args
    golden = load_golden(golden_path)
    out = []
    branches = ["run", "luminosityBlock", "event"] + TRIG + ["Muon_" + f for f in MUF]
    with uproot.open(path) as f:
        for a in f["Events"].iterate(branches, step_size="200 MB"):
            trig = np.zeros(len(a), dtype=bool)
            for t in TRIG:
                trig |= ak.to_numpy(a[t])
            a = a[trig]
            run = ak.to_numpy(a["run"]).astype(np.int64)
            lumi = ak.to_numpy(a["luminosityBlock"]).astype(np.int64)
            a = a[in_golden(run, lumi, golden)]
            good = (a["Muon_tightId"] & (abs(a["Muon_eta"]) < 2.4) & (a["Muon_pt"] > 5)
                    & (abs(a["Muon_dxy"]) < 0.2) & (abs(a["Muon_dz"]) < 0.5))
            mu = {f: a["Muon_" + f][good] for f in MUF}
            order = ak.argsort(mu["pt"], ascending=False)
            mu = {f: v[order] for f, v in mu.items()}
            has2 = ak.num(mu["pt"]) >= 2
            mu = {f: v[has2] for f, v in mu.items()}
            keys = {k: ak.to_numpy(a[k][has2]) for k in ["run", "luminosityBlock", "event"]}
            m1 = {f: ak.to_numpy(v[:, 0]) for f, v in mu.items()}
            m2 = {f: ak.to_numpy(v[:, 1]) for f, v in mu.items()}
            m = mass(m1["pt"], m1["eta"], m1["phi"], m2["pt"], m2["eta"], m2["phi"])
            sel = ((m1["charge"] * m2["charge"] < 0) & (m1["pt"] > 20) & (m2["pt"] > 10)
                   & (((m > 2.5) & (m < 4.5)) | ((m > 8) & (m < 12)) | ((m > 60) & (m < 120))))
            rec = {"run": keys["run"][sel].astype(np.int32),
                   "lumi": keys["luminosityBlock"][sel].astype(np.int32),
                   "event": keys["event"][sel].astype(np.uint64)}
            for i, mm in ((1, m1), (2, m2)):
                for fld in OUT_MUF:
                    rec[f"mu{i}_{fld}"] = mm[fld][sel]
            out.append(rec)
    keys = out[0].keys()
    res = {k: np.concatenate([o[k] for o in out]) for k in keys}
    print(f"{os.path.basename(path)}: {len(res['run'])} pairs", flush=True)
    return res


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "data")
    outf = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "work", "skim.npz")
    manifest = json.load(open(os.path.join(HERE, "data_manifest.json")))
    files = [os.path.join(data, f["name"]) for f in manifest["files"] if f["name"].endswith(".root")]
    golden = os.path.join(data, manifest["validated_runs"]["name"])
    with ProcessPoolExecutor(max_workers=min(len(files), 6)) as ex:
        res = list(ex.map(process, [(p, golden) for p in files]))
    allr = {k: np.concatenate([r[k] for r in res]) for k in res[0]}
    # deterministic order
    o = np.lexsort((allr["event"], allr["lumi"], allr["run"]))
    allr = {k: v[o] for k, v in allr.items()}
    os.makedirs(os.path.dirname(outf), exist_ok=True)
    np.savez_compressed(outf, **allr)
    print(f"total pairs {len(allr['run'])} -> {outf}")


if __name__ == "__main__":
    main()
