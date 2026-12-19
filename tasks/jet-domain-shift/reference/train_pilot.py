"""Internal pilot: small particle-level networks trained on JetNet labels only.

Models
  pfn : Particle Flow Network (Komiske, Metodiev, Thaler 2019), per-particle MLP, sum pooling, MLP head
  efn : Energy Flow Network, IRC-safe pooling sum_i z_i Phi(angles_i); only angular inputs to Phi
Option --boost rescales constituent angles by pT/1 TeV (approximate boost invariance), a training-free
domain-adaptation trick that maps the lower-pT JetClass jets onto the ~1 TeV JetNet kinematics.

Selection of epochs uses the JetNet validation split only. No JetClass jets or labels are used in training.

Usage: python -I train_pilot.py <work dir> <out dir> <pfn|efn> <boost 0|1> <seed> [epochs]
"""
import os
import sys
import time

import numpy as np
import torch
import torch.nn as nn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import jetnet_split, write_predictions  # noqa: E402
from features import load_jetclass, particle_inputs  # noqa: E402

torch.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "4")))
work, out, kind, boost, seed = sys.argv[1], sys.argv[2], sys.argv[3], bool(int(sys.argv[4])), int(sys.argv[5])
epochs = int(sys.argv[6]) if len(sys.argv) > 6 else 15
torch.manual_seed(seed)
np.random.seed(seed)


class Net(nn.Module):
    def __init__(self, kind, h=96, latent=64):
        super().__init__()
        self.kind = kind
        nin = 4 if kind == "pfn" else 3  # efn: angles only (deta', dphi', dR')
        self.phi = nn.Sequential(nn.Linear(nin, h), nn.ReLU(), nn.Linear(h, h), nn.ReLU(), nn.Linear(h, latent), nn.ReLU())
        self.f = nn.Sequential(nn.Linear(latent, h), nn.ReLU(), nn.Dropout(0.1), nn.Linear(h, h), nn.ReLU(), nn.Linear(h, 1))

    def forward(self, x, m):
        if self.kind == "pfn":
            z = (self.phi(x) * m[..., None]).sum(1) / 10.0
        else:
            w = torch.exp(x[..., 2] * 2 - 4) * m  # back to pT fraction from the scaled log ptrel
            z = (self.phi(x[..., [0, 1, 3]]) * w[..., None]).sum(1)
        return self.f(z).squeeze(-1)


d = dict(np.load(os.path.join(work, "jetnet.npz")))
X, M = particle_inputs(d, boost)
y = d["label"].astype(np.float32)
tr, va = jetnet_split(len(y))
Xt, Mt, yt = map(torch.from_numpy, (X[tr], M[tr], y[tr]))
Xv, Mv, yv = map(torch.from_numpy, (X[va], M[va], y[va]))
net = Net(kind)
opt = torch.optim.AdamW(net.parameters(), lr=1e-3, weight_decay=1e-4)
sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, epochs)
lossf = nn.BCEWithLogitsLoss(pos_weight=torch.tensor(2.0))  # JetNet QCD:top = 2:1, as in RINO
bs = 512
best, best_state = 1e9, None
name = f"{kind}{'_boost' if boost else ''}_s{seed}"
mpath = os.path.join(out, name, "model.pt")
t0 = time.time()
if os.path.exists(mpath):  # trained already: only run inference
    best_state = torch.load(mpath)
    epochs_run = 0
    import json
    old = json.load(open(os.path.join(out, name, "train_log.json")))
    best_acc, train_time_old = old["jetnet_val_acc"], old["train_seconds"]
for ep in range(epochs if best_state is None else 0):
    net.train()
    perm = torch.randperm(len(yt))
    for i in range(0, len(perm), bs):
        idx = perm[i:i + bs]
        opt.zero_grad()
        loss = lossf(net(Xt[idx], Mt[idx]), yt[idx])
        loss.backward()
        opt.step()
    sched.step()
    net.eval()
    with torch.no_grad():
        lv = torch.cat([net(Xv[i:i + 8192], Mv[i:i + 8192]) for i in range(0, len(yv), 8192)])
        vl = lossf(lv, yv).item()
        acc = ((lv > 0).float() == yv).float().mean().item()
    print(f"epoch {ep} val loss {vl:.4f} acc {acc:.4f} t {time.time() - t0:.0f}s", flush=True)
    if vl < best:
        best, best_acc = vl, acc
        best_state = {k: v.clone() for k, v in net.state_dict().items()}
train_time = time.time() - t0
if os.path.exists(mpath):
    train_time = train_time_old
net.load_state_dict(best_state)
net.eval()
os.makedirs(os.path.join(out, name), exist_ok=True)
torch.save(best_state, mpath)
import json
json.dump({"jetnet_val_acc": best_acc, "train_seconds": train_time}, open(os.path.join(out, name, "train_log.json"), "w"))
if len(sys.argv) > 7 and sys.argv[7] == "train_only":
    sys.exit(0)

t1 = time.time()
c = load_jetclass(os.path.join(work, "jetclass"), "*_1[01][0-9].npz")
Xc, Mc = particle_inputs(c, boost)
with torch.no_grad():
    s = torch.cat([torch.sigmoid(net(torch.from_numpy(Xc[i:i + 16384]), torch.from_numpy(Mc[i:i + 16384])))
                   for i in range(0, len(Xc), 16384)]).numpy()
write_predictions(os.path.join(out, name), c["event_id"], s,
                  {"method": f"{kind} boost={boost}", "seed": seed, "epochs": epochs, "jetnet_val_acc": best_acc,
                   "train_seconds": train_time, "inference_seconds": time.time() - t1,
                   "n_params": sum(p.numel() for p in net.parameters())})
print("done", name, "train s", train_time, "infer s", time.time() - t1)
