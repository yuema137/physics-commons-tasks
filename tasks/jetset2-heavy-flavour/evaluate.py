"""Counts of one set of predictions over the whole test set (SCORING.md, sections 5 to 7). Used by reference.py and check.py."""
import numpy as np

import scoring as S

M_PCT = (65, 70, 77, 85, 90)
C_PCT = (10, 20, 30, 40, 50)


def k_at(cnt, sig, bg, bins, pct, L=None, cut=None):
    """Tagged background, all background, all signal: integer lists, row 0 = all jets."""
    cut = S.efficiency_cut(cnt, S.BG[sig], bins, [pct], False, L) if cut is None else cut
    if cut is None:
        return None
    f = S.BG[bg]
    return {"K": cnt.loo(f, bins, cut)[:, 0].tolist(), "N": cnt.total(f, bins, L=L).tolist(), "S": cnt.total(S.BG[sig], bins, L=L).tolist()}


def fill(blocks, load, weights, process, scratch):
    """Counters for one process. blocks: iterable of (key, codes); load(key) -> float32 (n, 4) in the order b, c, light, tau."""
    bins = [i for i, b in enumerate(S.BINS) if b[0] == process]
    local = np.full(256, S.NONE, np.uint8)
    local[bins] = np.arange(len(bins))
    c = {"pt": S.Counter(len(bins), scratch=scratch)}
    region = {"ttbar": ["M"], "Zprime": ["Z1", "Z2"]}.get(process, [])
    for r in region:
        c[r] = S.Counter(1, weighted=True, scratch=scratch)
    if process == "ttbar":
        c["ctag"] = S.Counter(1, scratch=scratch)
        c["run"] = S.Counter(3, groups=1, scratch=scratch)
    for key, m in blocks:
        p = load(key)
        s = S.score_b(p)
        c["pt"].add(s, m["flav"], local[m["bin"]], m["group"])
        for r in region:
            inside = np.isin(m["bin"], S.REGION_BINS[r])
            b = np.where(inside, 0, S.NONE).astype(np.uint8)
            w = np.zeros(len(s), np.int64)
            w[inside] = weights[r][m["flav"][inside], m["spec"][inside]]
            c[r].add(s, m["flav"], b, m["group"], w)
            if r == "M":
                c["ctag"].add(S.score_c(p), m["flav"], b, m["group"])
                c["run"].add(s, m["flav"], np.where(inside, m["flags"] >> 1, S.NONE).astype(np.uint8), m["group"])
    for x in c.values():
        x.finish()
    return bins, c


def evaluate(get_blocks, load, weights, scratch=None, targets=None, guards=None, processes=None, on_counters=None,
             fixed_cuts=None):
    """get_blocks(process) -> iterable of (key, codes). targets: {region: {spectrum: [101, 2]}} of the reference; None computes and
    returns them (reference run). guards: the guard list of reference.json. Returns a JSON-ready dict."""
    out = {"E": {}, "R": {}, "targets": {}, "fixed": {}}
    own = targets is None
    cuts = None if fixed_cuts is None else np.asarray(fixed_cuts, np.int64)      # region-M cuts at 70 and 77%
    for proc in processes or S.PROCESSES:
        bins, c = fill(get_blocks(proc), load, weights, proc, scratch)
        for r in ("M", "Z1", "Z2"):
            if r not in c:
                continue
            out["E"][r], out["targets"][r] = {}, {}
            for sp, wt in (("nat", False), ("com", True)):
                t = S.e_targets(c[r], [0], wt) if own else targets[r][sp]
                if t is None:
                    out["E"][r][sp] = out["targets"][r][sp] = None
                    continue
                t = np.asarray(t, np.int64)
                a, w = S.e_counts(c[r], [0], t, wt)
                out["targets"][r][sp] = t.tolist()
                out["E"][r][sp] = None if (w == 0).any() else {"A": a.tolist(), "W": w.tolist()}
        if proc == "ttbar":
            R = out["R"]
            for q in M_PCT:
                cut = S.efficiency_cut(c["M"], S.B, [0], [q])
                for k in ("c", "light", "tau") + (("s", "ud", "g") if q in (70, 77) else ()):
                    R[f"M:b{q}:{k}"] = None if cut is None else k_at(c["M"], "b", k, [0], q, cut=cut)
                wcut = S.efficiency_cut(c["M"], S.B, [0], [q], True)
                for k in ("c", "light", "tau"):
                    R[f"Mcom:b{q}:{k}"] = None if wcut is None else {
                        "K": c["M"].loo(S.BG[k], [0], wcut, True)[:, 0].tolist(), "N": c["M"].total(S.BG[k], [0], True).tolist()}
                if q == 70:
                    c70 = cut
                if q == 77 and cut is not None:
                    cuts = np.concatenate([c70, cut], 1)
            for q in C_PCT:
                cut = S.efficiency_cut(c["ctag"], S.C, [0], [q])
                for k in ("b", "light", "tau"):
                    R[f"M:c{q}:{k}"] = None if cut is None else k_at(c["ctag"], "c", k, [0], q, cut=cut)
            for r, name in ((1, "run2"), (2, "run3")):
                for k in ("c", "light"):
                    R[f"{name}:b77:{k}"] = k_at(c["run"], "b", k, [r], 77, L=1)
        for i, b in enumerate(bins):
            for q, k in S.BIN_GUARDS:
                out["R"][f"{S.bin_name(b)}:b{q}:{k}"] = k_at(c["pt"], "b", k, [i], q)
            if cuts is not None:
                out["fixed"][S.bin_name(b)] = {k: {"tagged": c["pt"].tagged(S.BG[k], [i], cuts[0]).sum(0).tolist(),
                                                   "all": int(c["pt"].total(S.BG[k], [i])[0])} for k in ("b", "c", "light", "tau")}
        if guards is not None:
            for g in guards:
                if g["process"] == proc and "bins" in g:
                    out["R"][g["id"]] = k_at(c["pt"], "b", g["bg"], [bins.index(b) for b in g["bins"]], g["percent"])
        for k, x in c.items():
            if k != "pt" or on_counters is None:
                x.close()
        if on_counters is not None:
            on_counters(proc, bins, c["pt"])
    out["cuts"] = None if cuts is None else cuts.tolist()
    return out


def calibration(get_blocks, load):
    def blocks():
        for key, m in get_blocks("ttbar"):
            i = np.isin(m["bin"], S.REGION_BINS["M"])
            p = load(key)[i]
            for a in range(0, len(p), 200_000):
                q = slice(a, a + 200_000)
                yield p[q], m["flav"][i][q], m["group"][i][q], m["flags"][i][q] & 1
    return S.calibrate(blocks)
