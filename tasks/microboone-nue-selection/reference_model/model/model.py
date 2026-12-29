"""Reference model: network on hit pictures and boosted trees, combined by a second set of trees. Interface: load(seed, device) -> object with predict(batch) -> (score, energy in MeV)."""
import os, sys
import numpy as np, lightgbm as lgb, torch
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from arrays import arrays, K
from features import features
from net import Net, raster
HITS = ('plane', 'wire', 'time', 'q', 'rms', 'cand', 'trk')


class Reference:
    def __init__(self, seed, device):
        self.dev = device; self.net = Net(K).to(device).eval(); self.net.load_state_dict(torch.load(f'{HERE}/net_{seed}.pt', map_location=device, weights_only=True)); self.t1 = lgb.Booster(model_file=f'{HERE}/trees1_{seed}.txt'); self.t2 = [lgb.Booster(model_file=f'{HERE}/trees2_{seed}_{j}.txt') for j in range(3)]

    def network(self, batch):
        T = ('hit', 'slice', 'pfp', 'flash', 'pmt'); O = {t: batch[f'{t}_offset'] for t in T}; n = len(O['hit']) - 1; d = arrays(*[batch[t] for t in T], O, n); b = {k: torch.from_numpy(d[k].astype('i4') if d[k].dtype == np.uint16 else d[k]).to(self.dev) for k in HITS}
        b['q'] = b['q'].float(); b['ev'] = torch.from_numpy(np.repeat(np.arange(n, dtype='i4'), np.diff(d['off']))).to(self.dev); b.update({k: torch.from_numpy(d[k]).to(self.dev) for k in ('s', 'vx', 'g')})
        with torch.no_grad(), torch.autocast(torch.device(self.dev).type, dtype=torch.bfloat16, enabled='cuda' in self.dev): x, _ = raster(b, K); o = self.net(x, b['s'], b['g'])
        return o[0].float().cpu().numpy(), np.clip(o[1].float().exp().cpu().numpy() * 1000., 1, 1e5)

    def predict(self, batch):
        F = features(batch); s, e = self.network(batch); t = np.where(F[:, 0] == 1, self.t1.predict(F, raw_score=True), -50.); X = np.c_[F, s, t]; return sum(m.predict(X, raw_score=True) for m in self.t2) / 3, e


def load(seed, device): return Reference(seed, device)
