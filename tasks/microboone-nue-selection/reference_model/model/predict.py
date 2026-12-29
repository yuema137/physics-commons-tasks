"""predict.py PACK LABELS MODEL.pt OUT.csv [train2|val] [S1|S2|S3]   val: all validation events. train2: true electron neutrinos of the inclusive sample in the training runs; they are never trained on. part2: signal and background of the training events in subrun groups 75 to 99, which the first stage does not use."""
import sys, numpy as np, torch
from net import Net, raster
from data import Events, loader
d, lab, mod, out = sys.argv[1:5]; what = sys.argv[5] if len(sys.argv) > 5 else 'val'; sh = sys.argv[6] if len(sys.argv) > 6 else ''; dev = 'cuda' if torch.cuda.is_available() else 'cpu'
E = Events(d, 'train' if what in ('train2', 'part2') else what, lab, en=False); K = E.s.shape[1]; net = Net(K).to(dev).eval(); net.load_state_dict(torch.load(mod, map_location=dev, weights_only=True)); ii = np.where(E.kind == 2)[0] if what == 'train2' else np.where((E.kind < 2) & (E.group >= 75))[0] if what == 'part2' else np.arange(len(E.key)); S = []
q, r = {'S1': (.95, 1), 'S2': (1.05, 1), 'S3': (1, 1.05)}.get(sh, (1, 1))
with torch.no_grad(), torch.autocast(dev, dtype=torch.bfloat16, enabled=dev == 'cuda'):
    for b in loader(E, ii, 96, 12, dev == 'cuda'): b = {k: v.to(dev, non_blocking=True) for k, v in b.items()}; b['q'] = b['q'] * q; b['rms'] = b['rms'].float() * r; x, _ = raster(b, K); o = net(x, b['s'], b['g']); S.append(torch.stack([o[0].float(), o[1].float().exp() * 1000], 1).cpu().numpy())
S = np.concatenate(S)
with open(out, 'w') as f: f.write('key,score,energy\n'); f.writelines('%016x,%r,%r\n' % (k, float(a), float(np.clip(b, 1, 1e5))) for k, (a, b) in zip(E.key[ii].tolist(), S))
print(out, len(S), 'different scores', len(np.unique(S[:, 0])))
