"""Network on all scored slices of an event. Pictures are made on the GPU from the hits: for each candidate slice, plane and scale one 128 x 128 picture around the slice's vertex."""
import torch, torch.nn as nn, torch.nn.functional as F
PITCH, TICK, N = .3, .0556, 128
SCALES = (.3, 1.5)                                                # cm per pixel: 38 cm and 192 cm wide


def raster(b, K, labels=False):
    """b: ev, plane, wire, time (quarter ticks), q, rms, cand, trk, cls per hit; vx (B,K,4). -> pictures (B*K,3,2,C,N,N) and, if asked, the class of the charge per 2x2 pixel block"""
    B = b['vx'].shape[0]; ev, p, c = b['ev'].long(), b['plane'].long(), b['cand'].long(); q = b['q'].float(); dev = q.device; out, lab = [], []
    pic = q.new_zeros(B * K * 3 * len(SCALES) * 5, N * N).view(-1); lp = q.new_zeros(B * K * 3 * len(SCALES) * 6 * (N // 2) ** 2) if labels else None
    for k in range(K):
        v = b['vx'][ev, k]; has = v[:, 3] > 0; x = (b['wire'].float() - v.gather(1, p[:, None])[:, 0]) * PITCH; y = (b['time'].float() / 4 - v[:, 3]) * TICK
        for s, px in enumerate(SCALES):
            i = torch.floor(x / px + N / 2).long(); j = torch.floor(y / px + N / 2).long(); m = has & (i >= 0) & (i < N) & (j >= 0) & (j < N); own = (c == k)[m]; e, i, j, Q = ev[m], i[m], j[m], q[m]
            base = ((e * K + k) * 3 + p[m]) * len(SCALES) + s; at = lambda ch: ((base * 5 + ch) * N + i) * N + j
            pic.index_add_(0, at(torch.where(own, 0, 1)), Q); pic.index_add_(0, at(torch.full_like(e, 2)), Q * b['rms'].float()[m] / 50); t = b['trk'].float()[m]; pic.index_add_(0, at(torch.where(t > 100, 4, 3)), Q * (own & (t > 0)))
            if labels: lp.index_add_(0, ((base * 6 + b['cls'].long()[m]) * (N // 2) + i // 2) * (N // 2) + j // 2, Q)
    pic = pic.view(B * K, 3, len(SCALES), 5, N, N); rms = pic[:, :, :, 2] / (pic[:, :, :, 0] + pic[:, :, :, 1]).clamp(min=1); tr = pic[:, :, :, 4] / (pic[:, :, :, 3] + pic[:, :, :, 4]).clamp(min=1) - pic[:, :, :, 3] / (pic[:, :, :, 3] + pic[:, :, :, 4]).clamp(min=1)
    gain = torch.tensor([1., .6], device=dev).view(1, 1, 2, 1, 1); f = lambda z: torch.sqrt(z.clamp(min=0) / 50) * gain * .5
    x = torch.stack([f(pic[:, :, :, 0]), f(pic[:, :, :, 1]), rms, tr], 3)
    if labels: lp = lp.view(B * K, 3, len(SCALES), 6, N // 2, N // 2); w = lp.sum(3); return x, torch.where(w > 0, lp.argmax(3), -1)
    return x, None


class Block(nn.Module):
    def __init__(s, i, o, st=1):
        super().__init__(); s.a = nn.Conv2d(i, o, 3, st, 1, bias=False); s.n1 = nn.BatchNorm2d(o); s.b = nn.Conv2d(o, o, 3, 1, 1, bias=False); s.n2 = nn.BatchNorm2d(o); s.sk = nn.Sequential(nn.Conv2d(i, o, 1, st, bias=False), nn.BatchNorm2d(o)) if st > 1 or i != o else nn.Identity()
    def forward(s, x): return F.relu(s.sk(x) + s.n2(s.b(F.relu(s.n1(s.a(x))))), inplace=True)


class Net(nn.Module):
    """kinds for the extra output: 0 cosmic only, 1 vertex outside, 2 neutral current, 3 muon neutrino, 4 other, 5 signal"""
    def __init__(s, K=6, ns=22, ng=48, w=(48, 64, 128, 256), d=256):
        super().__init__(); s.K = K; s.stem = nn.ModuleList([nn.Sequential(nn.Conv2d(4, w[0], 5, 2, 2, bias=False), nn.BatchNorm2d(w[0]), nn.ReLU(inplace=True)) for _ in range(6)])       # plane x scale
        s.l1 = nn.Sequential(Block(w[0], w[1]), Block(w[1], w[1])); s.l2 = nn.Sequential(Block(w[1], w[2], 2), Block(w[2], w[2])); s.l3 = nn.Sequential(Block(w[2], w[3], 2), Block(w[3], w[3])); s.l4 = nn.Sequential(Block(w[3], w[3], 2), Block(w[3], w[3]))
        s.seg = nn.Sequential(nn.Conv2d(w[1] + 64, 64, 3, 1, 1, bias=False), nn.BatchNorm2d(64), nn.ReLU(inplace=True), nn.Conv2d(64, 6, 1)); s.up = nn.Conv2d(w[3], 64, 1)
        s.tok = nn.Linear(w[3], d); s.pos = nn.Parameter(torch.randn(6 * 5, d) * .02); s.sl = nn.Sequential(nn.Linear(ns, d), nn.ReLU(), nn.Linear(d, d)); s.ge = nn.Sequential(nn.Linear(ng, d), nn.ReLU(), nn.Linear(d, d)); s.rk = nn.Parameter(torch.randn(K, d) * .02)
        T = lambda n: nn.TransformerEncoder(nn.TransformerEncoderLayer(d, 8, 2 * d, .1, batch_first=True, norm_first=True), n, enable_nested_tensor=False); s.t1, s.t2 = T(2), T(2)
        s.out = nn.Sequential(nn.LayerNorm(d), nn.Dropout(.2), nn.Linear(d, 128), nn.ReLU(), nn.Linear(128, 1 + 1 + 6)); s.so = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, 3))       # event: score, log energy, kind; slice: from the neutrino, holds the electron, score
    def forward(s, x, sl, g, seg=False):
        B = g.shape[0]; K = s.K; has = sl[:, :, 0] > 0; has = has | (~has.any(1, keepdim=True) & (torch.arange(K, device=g.device) == 0)); u = has.view(-1).nonzero()[:, 0]; x = x[u]; n = len(u); d = s.pos.shape[1]
        z = torch.stack([s.stem[p * 2 + c](x[:, p, c]) for p in range(3) for c in range(2)], 1).flatten(0, 1); a = s.l1(z); h = s.l4(s.l3(s.l2(a)))
        t = torch.cat([F.adaptive_max_pool2d(h, 1).flatten(2), F.adaptive_avg_pool2d(h, 2).flatten(2)], 2).transpose(1, 2).reshape(n, 30, -1); sf = sl.view(B * K, -1)[u]
        t = s.t1(torch.cat([s.sl(sf)[:, None], s.tok(t) + s.pos], 1))[:, 0]; T = t.new_zeros(B * K, d).index_copy(0, u, t).view(B, K, d) + s.rk; pad = torch.cat([has.new_zeros(B, 1), ~has], 1)
        T = s.t2(torch.cat([s.ge(g)[:, None], T], 1), src_key_padding_mask=pad)
        with torch.autocast(x.device.type, enabled=False): so = s.so(T[:, 1:].float()); o = s.out(T[:, 0].float()); ev = o[:, 0] + so[:, :, 2].masked_fill(~has, -20).amax(1)                       # full precision: 16 bits would make ties among the best scores
        sg = s.seg(torch.cat([a, F.interpolate(s.up(h), size=a.shape[2:], mode='nearest')], 1)) if seg else None
        return ev, o[:, 1], o[:, 2:], so, has, sg, u
