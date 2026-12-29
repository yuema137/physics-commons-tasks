"""Example model: boosted trees on hit features. Interface: load(seed, device) -> object with predict(batch) -> (score, energy in MeV)."""
import json, os, sys
import numpy as np, lightgbm as lgb
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from features import features


class Trees:
    def __init__(self, seed):
        self.t = lgb.Booster(model_file=f'{HERE}/trees_{seed}.txt'); self.c = json.load(open(f'{HERE}/energy_{seed}.json'))

    def predict(self, batch):
        F = features(batch); s = self.t.predict(F, raw_score=True); s = np.where(F[:, 0] == 1, s, -50.)
        with np.errstate(all='ignore'): e = np.nanmedian(np.c_[F[:, [101, 106, 111]] * self.c, np.full(len(F), np.nan)], 1)
        return s, np.where(np.isfinite(e) & (e > 1), e, 1e4)


def load(seed, device): return Trees(seed)
