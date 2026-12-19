"""Reference reader: convert the pinned JetNet and JetClass files into one common array format.

Common format per jet (both domains), using ONLY the allowed inputs of task.md section 4:
  part[N, 30, 3]  = (delta eta, delta phi, pT / jet pT) of the 30 highest-pT constituents, zero padded
  mask[N, 30]     = 1 for a real constituent
  jet[N, 3]       = (jet pT [GeV], jet eta, constituent multiplicity before truncation)
Labels are written to a separate file and are never read by the training code for JetClass.

JetNet (Zenodo 6975118 v2): particle_features = (eta_rel, phi_rel, pt_rel, mask), jet_features = (pT, eta, mass, n).
JetClass (Zenodo 6619768 v1.0.0): part_deta, part_dphi, part_px, part_py; jet_pt, jet_eta, jet_nparticles.

Usage:
  python -I prepare.py jetnet  <data/jetnet dir> <out dir>
  python -I prepare.py jetclass <out dir> <file1.root> [file2.root ...]
"""
import os
import sys

import numpy as np

NP = 30


def jetnet(src, out):
    import h5py
    parts, masks, jets, labels, uid = [], [], [], [], []
    for cls, lab in (("g", 0), ("q", 0), ("t", 1)):
        with h5py.File(os.path.join(src, f"{cls}.hdf5"), "r") as f:
            pf = f["particle_features"][:].astype(np.float32)
            jf = f["jet_features"][:].astype(np.float32)
        parts.append(pf[:, :, :3] * pf[:, :, 3:4])
        masks.append(pf[:, :, 3])
        jets.append(np.stack([jf[:, 0], jf[:, 1], jf[:, 3]], 1))
        labels.append(np.full(len(pf), lab, np.int8))
        uid.append(np.array([f"jetnet:{cls}:{i}" for i in range(len(pf))]))
    os.makedirs(out, exist_ok=True)
    np.savez(os.path.join(out, "jetnet.npz"), part=np.concatenate(parts), mask=np.concatenate(masks),
             jet=np.concatenate(jets), label=np.concatenate(labels), event_id=np.concatenate(uid))


def jetclass(out, files):
    import awkward as ak
    import uproot
    os.makedirs(out, exist_ok=True)
    for fn in files:
        stem = os.path.basename(fn).replace(".root", "")
        dst = os.path.join(out, stem + ".npz")
        if os.path.exists(dst):
            continue
        t = uproot.open(fn)["tree"]
        a = t.arrays(["part_px", "part_py", "part_deta", "part_dphi", "jet_pt", "jet_eta", "jet_nparticles"])
        lab = t.arrays(["label_QCD", "label_Tbqq"], library="np")
        pt = np.hypot(a["part_px"], a["part_py"])
        order = ak.argsort(pt, ascending=False)
        pt, de, dp = pt[order], a["part_deta"][order], a["part_dphi"][order]
        jpt = ak.to_numpy(a["jet_pt"]).astype(np.float32)

        def pad(x):
            return ak.to_numpy(ak.fill_none(ak.pad_none(x[:, :NP], NP, clip=True), 0.0)).astype(np.float32)

        ptr = pad(pt) / jpt[:, None]
        part = np.stack([pad(de), pad(dp), ptr], -1)
        mask = (ptr > 0).astype(np.float32)
        jet = np.stack([jpt, ak.to_numpy(a["jet_eta"]).astype(np.float32),
                        ak.to_numpy(a["jet_nparticles"]).astype(np.float32)], 1)
        n = len(jpt)
        eid = np.array([f"{stem}:{i}" for i in range(n)])
        np.savez(dst, part=part, mask=mask, jet=jet, event_id=eid)
        # labels kept apart: 1 = hadronic top (Tbqq), 0 = QCD
        np.savez(os.path.join(out, stem + ".labels.npz"), event_id=eid,
                 label=lab["label_Tbqq"].astype(np.int8), qcd=lab["label_QCD"].astype(np.int8))
        print(stem, n, flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "jetnet":
        jetnet(sys.argv[2], sys.argv[3])
    else:
        jetclass(sys.argv[2], sys.argv[3:])
