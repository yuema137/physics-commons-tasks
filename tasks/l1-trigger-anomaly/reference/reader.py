"""Reference reader for the ADC2021 files used by the l1-trigger-anomaly task.

Each pinned file holds a dataset `Particles` of shape (N, 19, 4):
19 objects per event = [MET, 4 electrons, 4 muons, 10 jets], each (pT [GeV], eta, phi, type id).
The type id column (0 = empty slot, 1 = MET, 2 = electron, 3 = muon, 4 = jet) is redundant with the slot
position and is dropped. The model input is the flattened (N, 57) float32 array (pT, eta, phi per slot).

Run with `python -I`; it only reads the HDF5 arrays (no pickled objects).
"""
import hashlib
import os

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")

FILES = {
    "background": "background_for_training.h5",
    "Ato4l": "Ato4l_lepFilter_13TeV_filtered.h5",
    "leptoquark": "leptoquark_LOWMASS_lepFilter_13TeV_filtered.h5",
    "hToTauTau": "hToTauTau_13TeV_PU20_filtered.h5",
    "hChToTauNu": "hChToTauNu_13TeV_PU20_filtered.h5",
}
SIGNALS = ["Ato4l", "leptoquark", "hToTauTau", "hChToTauNu"]


def load_particles(name, data_dir=DATA):
    with h5py.File(os.path.join(data_dir, FILES[name]), "r") as f:
        return f["Particles"][...]


def load_flat(name, data_dir=DATA, chunk=1_000_000):
    """(N, 57) float32 model input: (pT, eta, phi) for the 19 object slots (read in chunks; file is float64)."""
    with h5py.File(os.path.join(data_dir, FILES[name]), "r") as f:
        d = f["Particles"]
        out = np.empty((d.shape[0], 57), np.float32)
        for i in range(0, d.shape[0], chunk):
            p = d[i:i + chunk]
            out[i:i + len(p)] = p[:, :, :3].reshape(len(p), 57)
    return out


def event_keys(x57):
    """Content key of each event: first 16 hex chars of SHA-256 of its 57 float32 values.

    Used as the event id, and as the split unit so that exact duplicate events always land in the same set.
    """
    x = np.ascontiguousarray(x57.astype(np.float32))
    return np.array([hashlib.sha256(r.tobytes()).hexdigest()[:16] for r in x])
