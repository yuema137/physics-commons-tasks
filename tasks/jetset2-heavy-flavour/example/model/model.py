"""Example of the model interface: boosted trees on a few track quantities. A simple method that shows the pipeline, not a competitive tagger."""
import os
import pickle

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
N_TRACKS = 6


def features(batch):
    """All inputs are on the whitelist. Tracks are ordered by |signed d0 significance|; missing tracks are NaN."""
    j, t = batch["jets"], batch["tracks"]
    v = t["valid"]
    f = lambda n: np.where(v, t[n].astype(np.float32), np.nan)
    d0, z0 = f("lifetimeSignedD0Significance"), f("lifetimeSignedZ0SinThetaSignificance")
    order = np.argsort(np.where(v, -np.abs(np.nan_to_num(d0)), np.inf), axis=1, kind="stable")[:, :N_TRACKS]
    cols = [np.log(np.maximum(j["pt_btagJes"], 1.0)), j["absEta_btagJes"], v.sum(1)]
    for n in (2, 4):
        cols += [(np.nan_to_num(d0) > n).sum(1), (np.nan_to_num(z0) > n).sum(1), (np.nan_to_num(d0) < -n).sum(1)]
    cols.append((np.where(v, t["leptonID"], 0) != 0).sum(1))
    for x in (d0, z0, f("ptfrac"), f("deta"), f("dphi")):
        cols += list(np.take_along_axis(x, order, 1).T)
    return np.stack([np.asarray(c, np.float32) for c in cols], 1)


class Model:
    def __init__(self, seed):
        with open(os.path.join(HERE, f"weights_{seed}.pkl"), "rb") as f:
            self.trees = pickle.load(f)

    def predict(self, batch):
        p = self.trees.predict_proba(features(batch)).astype(np.float32)
        return p


def load(seed, device):
    return Model(seed)
