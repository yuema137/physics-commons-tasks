"""train_net.py --data PACK --labels labels.csv --out DIR --seed 1 [--epochs 16] [--frac 1] [--shuffle] [--overfit] [--time-limit H]
Validation events are looked at for monitoring only: the number of epochs is fixed in advance and the averaged weights of the end are used."""
import argparse, json, math, os, time, csv
import numpy as np, torch, torch.nn.functional as F
from net import Net, raster
from data import Events, loader
p = argparse.ArgumentParser(); A = p.add_argument; A('--data', required=True); A('--labels', required=True); A('--out', required=True); A('--seed', type=int, default=1); A('--epochs', type=int, default=16); A('--frac', type=float, default=1.); A('--shuffle', action='store_true'); A('--overfit', action='store_true'); A('--bs', type=int, default=48); A('--lr', type=float, default=1e-3); A('--shards', type=int, default=16); A('--max-steps', type=int, default=0); A('--workers', type=int, default=12); A('--time-limit', type=float, default=47.); A('--val-every', type=int, default=1); A('--score-at', default='1,5,9'); a = p.parse_args()
os.makedirs(a.out, exist_ok=True)
if os.path.exists(f'{a.out}/val.csv') and not a.overfit: print('already finished'); raise SystemExit
torch.manual_seed(a.seed); np.random.seed(a.seed); rng = np.random.default_rng(a.seed); dev = 'cuda' if torch.cuda.is_available() else 'mps' if torch.backends.mps.is_available() else 'cpu'; cuda = dev == 'cuda'; t00 = time.time(); log = open(f'{a.out}/log.txt', 'a')
def say(*x): m = ' '.join(str(y) for y in x); print(m, flush=True); log.write(m + '\n'); log.flush()
torch.backends.cudnn.benchmark = True
Tr = Events(a.data, 'train', a.labels, range(a.shards)); Va = Events(a.data, 'val', a.labels, range(a.shards), en=False); K = Tr.s.shape[1]; say('train', len(Tr.key), 'val', len(Va.key), 'loaded %.0f s' % (time.time() - t00), dev)
TK = np.array([float(x) for x in json.load(open(os.path.join(os.environ['PKG'], 'reference/constants.json')))['true_nue_per_bin']]); BIN = np.array([0 if j < 4 else 39 if j == 80 else j // 2 - 1 for j in range(81)])
use = np.where((Tr.kind == 1) | (Tr.kind == 0))[0]
if a.frac < 1: use = use[Tr.group[use] < round(100 * a.frac)]                                                                      # a part of the subrun groups
y = (Tr.kind == 1).copy()
if a.shuffle: y[use] = y[rng.permutation(use)]
sig, bkg = use[y[use]], use[~y[use]]; w = np.ones(len(y), 'f4'); m = np.bincount(BIN[Tr.ebin[sig]], minlength=40); ws = (TK / np.maximum(m, 1))[BIN[Tr.ebin]]; ws = np.clip(ws / np.average(ws[sig]), .2, 4) * np.where(Tr.ebin < 12, 2, 1); ws /= ws[sig].mean()
if not a.shuffle: w[sig] = ws[sig]
say('signal', len(sig), 'background', len(bkg), 'of them cosmic only', int(Tr.cosmic[bkg].sum()))
net = Net(K).to(dev).to(memory_format=torch.channels_last); say('parameters', sum(x.numel() for x in net.parameters())); ema = Net(K).to(dev); ema.load_state_dict(net.state_dict())
dec = [x for x in net.parameters() if x.ndim > 1]; op = torch.optim.AdamW([{'params': dec, 'weight_decay': .03}, {'params': [x for x in net.parameters() if x.ndim <= 1], 'weight_decay': 0}], a.lr, betas=(.9, .98)); SF = 4
def order(score):
    """all signal twice; the harder half of the background (after epoch 2) always, the rest with probability 1/4 and weight 4"""
    if a.shuffle or score is None: q = np.where(rng.random(len(bkg)) < .5, bkg, -1); q = q[q >= 0]; W = np.full(len(q), 2., 'f4')
    else: r = np.argsort(np.argsort(-score[bkg])); hard = r < .3 * len(bkg); t = hard | (rng.random(len(bkg)) < .25); q = bkg[t]; W = np.where(hard[t], 1., 4.).astype('f4')
    ii = np.r_[sig, sig, q]; ww = np.r_[w[sig], w[sig], W]; o = rng.permutation(len(ii)); return ii[o], ww[o]
neff = int(1.0 * len(bkg) * .5 + 2 * len(sig)); total = a.max_steps or a.epochs * (neff // a.bs)
def lr(i): return min(1, (i + 1) / max(1, .05 * total)) * (.5 + .5 * math.cos(math.pi * min(1, i / total))) + 1e-3
def put(b): return {k: v.to(dev, non_blocking=True) for k, v in b.items()}
def augment(b):
    B = len(b['g']); e = b['ev'].long(); r = lambda *s: torch.randn(*s, device=dev); pl = b['plane'].long()
    b['q'] = b['q'] * (1 + .06 * r(B, 1) + .03 * r(B, 3))[e, pl].clamp(.7, 1.3) * (1 + .03 * r(len(e))); b['rms'] = b['rms'].float() * (1 + .05 * r(B))[e]
    sh = b['vx'].clone(); sh[:, :, :3] += .7 * r(B, K, 3); sh[:, :, 3] += 4 * r(B, K); b['vx'] = torch.where(b['vx'][:, :, 3:] > 0, sh, b['vx'])
    f = (torch.rand(B, device=dev) < .5); T = 9600.; t = b['time'].float() / 4; b['time'] = torch.where(f[e], (T - t) * 4, t * 4); b['vx'][:, :, 3] = torch.where(f[:, None] & (b['vx'][:, :, 3] > 0), T - b['vx'][:, :, 3], b['vx'][:, :, 3])
    b['s'] = b['s'].clone(); keep = torch.rand(len(e), device=dev) > .03; b.update({k: b[k][keep] for k in ('ev', 'plane', 'wire', 'time', 'q', 'rms', 'cand', 'trk', 'cls')}); return b
def predict(model, E, ii, bs=96):
    model.eval(); S, En = [], []
    with torch.no_grad(), torch.autocast(dev, dtype=torch.bfloat16, enabled=cuda):
        for b in loader(E, ii, bs, a.workers, cuda): b = put(b); x, _ = raster(b, K); o = model(x, b['s'], b['g']); S.append(o[0].float().cpu().numpy()); En.append(o[1].float().cpu().numpy())
    model.train(); return np.concatenate(S), np.exp(np.concatenate(En)) * 1000
def quick(s, E):
    """area above the background quantile and signal efficiency at 1e-3 background, weighted by nothing"""
    v = (E.kind == 1), (E.kind == 0); from numpy import quantile as Q; t = Q(s[v[1]], 1 - 1e-3); lo = v[0] & (E.ebin >= 4) & (E.ebin < 12); return 'signal kept at background 1e-3: all %.3f, 200-600 MeV %.3f; at 1e-2: %.3f' % ((s[v[0]] > t).mean(), (s[lo] > t).mean(), (s[v[0]] > Q(s[v[1]], .99)).mean())
def save(step, ep, score): torch.save(dict(net=net.state_dict(), ema=ema.state_dict(), op=op.state_dict(), step=step, ep=ep, score=score, hist=hist), f'{a.out}/last.tmp'); os.replace(f'{a.out}/last.tmp', f'{a.out}/last.pt')
step, ep0, score, hist = 0, 0, None, []
if os.path.exists(f'{a.out}/last.pt') and not a.overfit: z = torch.load(f'{a.out}/last.pt', map_location=dev, weights_only=False); net.load_state_dict(z['net']); ema.load_state_dict(z['ema']); op.load_state_dict(z['op']); step, ep0, score = z['step'], z['ep'] + 1, z['score']; hist = z.get('hist', []); say('resumed after epoch', z['ep'])
if not a.overfit: json.dump(vars(a), open(f'{a.out}/args.json', 'w'))
def losses(b, ww):
    x, lab = raster(b, K, True)
    with torch.autocast(dev, dtype=torch.bfloat16, enabled=cuda): s, e, k, so, has, sg, u = net(x.contiguous(), b['s'], b['g'], True)
    s, e, k, so, sg = [z.float() for z in (s, e, k, so, sg)]; Y = b['yy'].float(); l = (F.binary_cross_entropy_with_logits(s, Y * .995 + .0025, reduction='none') * ww).mean(); E = (b['ebin'].float() * .05 + .025).log(); le = (F.smooth_l1_loss(e, E, reduction='none', beta=.2) * b['y']).sum() / b['y'].sum().clamp(min=1)
    if a.shuffle: return l, l, le * 0
    la = F.cross_entropy(k, b['aux']); ls = F.binary_cross_entropy_with_logits(so[:, :, 0][has], b['sl'][:, :, 0][has].clamp(0, 1)) + F.binary_cross_entropy_with_logits(so[:, :, 1][has], b['sl'][:, :, 1][has].clamp(0, 1)); cw = torch.tensor([.3, 3, 2, 1, 1.5, 1.5], device=dev); lg = F.cross_entropy(sg, lab[u].flatten(0, 2).view(-1, 64, 64), weight=cw, ignore_index=-1)
    return l + .3 * la + .3 * ls + .4 * lg + .3 * le, l, lg
if a.overfit:
    ii = np.r_[rng.choice(sig, 24, False), rng.choice(bkg, 24, False)]; t0 = time.time()
    for i in range(200):
        b = put(Tr.batch(ii)); b['yy'] = torch.from_numpy(y[ii].astype('i8')).to(dev); l, l0, lg = losses(b, torch.ones(48, device=dev)); op.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(), 1.); [g.__setitem__('lr', 5e-4) for g in op.param_groups]; op.step()
        if i % 20 == 0 or i == 199: say('overfit', i, 'loss %.4f classification %.4f segmentation %.4f' % (l.item(), l0.item(), lg.item()), '%.1f s' % (time.time() - t0))
    raise SystemExit
for ep in range(ep0, a.epochs):
    ii, ww = order(score); t0 = time.time(); acc = np.zeros(3); n = 0; net.train(); full = (score.copy() if score is not None else np.full(len(y), np.nan, 'f4')); W = dict(zip(range(0), ()))
    pos = 0
    for b in loader(Tr, ii[:len(ii) // a.bs * a.bs], a.bs, a.workers, cuda):
        j = b['i'].numpy(); wb = torch.from_numpy(ww[pos:pos + len(j)]).to(dev); pos += len(j); b = put(b); b['yy'] = torch.from_numpy(y[j].astype('i8')).to(dev); b = augment(b); [g.__setitem__('lr', a.lr * lr(step)) for g in op.param_groups]; l, l0, lg = losses(b, wb)
        op.zero_grad(set_to_none=True); l.backward(); gn = torch.nn.utils.clip_grad_norm_(net.parameters(), 1.); op.step(); step += 1; d = min(.999, (step + 1) / (step + 10))
        with torch.no_grad():
            for u, v in zip(ema.state_dict().values(), net.state_dict().values()): u.lerp_(v, 1 - d) if u.dtype.is_floating_point else u.copy_(v)
        if step % 50 == 0: acc += [l.item(), l0.item(), lg.item()]; n += 1
        if step % 500 == 0: say(' step', step, 'of', total, 'gradient %.2f' % gn.item(), 'loss %.4f class %.4f seg %.4f' % tuple(acc / n), '%.2f ms per event' % (1e3 * (time.time() - t0) / pos), 'memory %.1f GB' % (torch.cuda.max_memory_allocated() / 1e9 if cuda else 0))
        if a.max_steps and step >= a.max_steps: break
    t1 = time.time(); look = (ep + 1) % a.val_every == 0 or ep == a.epochs - 1; r = predict(ema, Va, np.arange(len(Va.key))) if look else None; say('epoch', ep, 'train %.0f s for %d events, validation %.0f s for %d;' % (t1 - t0, pos, time.time() - t1, len(Va.key)), 'loss %.4f class %.4f seg %.4f |' % tuple(acc / max(n, 1)), quick(r[0], Va) if look else 'not looked at', '| total %.2f h' % ((time.time() - t00) / 3600))
    if look and not a.shuffle:                                                                                     # stop rule: half of the earlier best, twice in a row
        hist.append(float((r[0][Va.kind == 1] > np.quantile(r[0][Va.kind == 0], 1 - 1e-3)).mean()))
        if len(hist) > 2 and max(hist[-2:]) < .5 * max(hist[:-2]): say('stopped by the rule: signal at background 1e-3', [round(q, 3) for q in hist]); raise SystemExit(4)
    if a.max_steps and step >= a.max_steps: break
    if ep in [int(q) for q in a.score_at.split(',')] and not a.shuffle: t1 = time.time(); score = np.full(len(y), -99., 'f4'); score[bkg] = predict(ema, Tr, bkg)[0]; say(' background scored for the choice of hard events, %.0f s' % (time.time() - t1))
    save(step, ep, score)
    if (time.time() - t00) / 3600 > a.time_limit: say('time limit; start again to go on'); raise SystemExit(3)
torch.save(ema.state_dict(), f'{a.out}/model.pt'); s, e = predict(ema, Va, np.arange(len(Va.key)))
with open(f'{a.out}/val.csv', 'w') as f: f.write('key,score,energy\n'); f.writelines('%016x,%r,%r\n' % (k, float(x), float(z)) for k, x, z in zip(Va.key.tolist(), s, np.clip(e, 1, 1e5)))
say('done %.2f h' % ((time.time() - t00) / 3600))
