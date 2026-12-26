"""Reference values from the public score columns (SCORING.md, sections 3, 4 and 8). The published values are in reference/reference.json.

  python reference.py scan   --index files.json --source URL_OR_DIR --work WORK    # streaming, resumable, block by block
  python reference.py histograms --work WORK                                        # spectrum histograms and weights only
  python reference.py finish --work WORK                                            # writes WORK/reference.json
  python reference.py show                                                          # published values and limits of the levels; reads no data
  python reference.py export --work WORK --tagger TN25 --out DIR                    # released scores in submission format

`scan` keeps five bytes of codes per jet and the scores of the three public taggers. Finished blocks are never read again."""
import argparse
import hashlib
import json
import os
import time

import h5py
import numpy as np

import evaluate as E
import scoring as S
from remote import COUNTER, add_options, limit, open_file, part, temporary

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX, PUBLISHED = os.path.join(HERE, "files.json"), os.path.join(HERE, "reference", "reference.json")
PUBLISHED_SHA256 = "b77ff7b64f4ab55a86e0e8c44e1a4dc76150207d636bf6da8d8b108d462f33a4"
BLOCK = 2_000_000
TAGGERS = {"TN25": "TN25-86M", "GN3": "GN3EPCLV01", "GN2": "GN2v01"}
COLS = ("pb", "pc", "pu", "ptau")
CODES = ("bin", "spec", "flav", "group", "flags")
FIELDS = ["pt_btagJes", "absEta_btagJes", "DSID", "eventNumber", "flavour_label"] + [f"{TAGGERS[t]}_{c}" for t in ("GN3", "GN2") for c in COLS]


def block_list(index):
    return [(e, a, min(a + BLOCK, e["rows"])) for e in index["test"] for a in range(0, e["rows"], BLOCK)]


def path(work, e, a):
    return os.path.join(work, "blocks", f"{os.path.basename(e['name'])[:-3]}_{a:09d}.npz")


def codes(work, index, process):
    """Yields ((file entry, first row, last row), codes) in file order."""
    for e, a, b in block_list(index):
        if e["process"] == process:
            with np.load(path(work, e, a)) as z:
                yield (e, a, b), {k: z[k] for k in CODES}


def released(work, tagger):
    def load(key):
        with np.load(path(work, key[0], key[1])) as z:
            return z[tagger].astype(np.float32)
    return load


class Mismatch(ValueError):
    """The data at hand do not belong to the published reference values."""


def published():
    """The published reference values, after a check of their SHA-256."""
    with open(PUBLISHED, "rb") as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != PUBLISHED_SHA256:
        raise Mismatch(f"{PUBLISHED} is not the published file: its SHA-256 differs")
    return json.loads(raw)


def differences(a, b, path=""):
    """Places where two sets of reference values differ. Integers must be equal; the fitted NLL may differ by 1e-9 and the constants by 1e-6.
    The ECE is not compared: it has no guaranteed tolerance and decides nothing (SCORING.md)."""
    if "/calibration/ece_" in path:
        return []
    if isinstance(a, dict) and isinstance(b, dict):
        keys = [k for k in {**a, **b} if path or k != "version"]
        return [x for k in keys for x in (differences(a[k], b[k], f"{path}/{k}") if k in a and k in b else [f"{path}/{k}"])]
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [x for i, (p, q) in enumerate(zip(a, b)) for x in differences(p, q, f"{path}/{i}")]
    if "/calibration/" in path and isinstance(a, float) and isinstance(b, float):
        return [] if abs(a - b) <= (1e-6 if "/constants/" in path else 1e-9) * max(1.0, abs(b)) else [path]
    return [] if type(a) is type(b) and a == b else [path]


def is_full(index):
    """Is this the index of the full test set? A sample is recognised without files.json, so a checker for the sample does not need that file."""
    return not (index.get("sample") or index.get("partial")) and index == json.load(open(INDEX))


def load(work):
    """(reference values, index) for the checker. For the full test set these are always the published values; WORK then supplies only the codes of the
    jets from `scan`, which must be the ones that the published values belong to. For other data, such as the sample, WORK/reference.json is used."""
    index = json.load(open(os.path.join(work, "files.json")))
    own = os.path.join(work, "reference.json")
    if not is_full(index):
        return json.load(open(own)), index
    ref = published()
    if os.path.exists(own):
        bad = differences(json.load(open(own)), ref)
        if bad:
            raise Mismatch(f"{own} differs from the published reference values in {len(bad)} places, first {bad[0]}")
        return ref, index
    missing = [x for x in block_list(index) if not os.path.exists(path(work, x[0], x[1]))]
    if missing:
        raise Mismatch(f"{len(missing)} blocks are missing; run scan again")
    print("comparing the codes of all jets with the published reference", flush=True)
    if histograms(work, index)[1] != ref["codes_sha256"]:
        raise Mismatch("the codes of the jets differ from those of the published reference values; delete the directory and run scan again")
    return ref, index


def scan(a):
    index = json.load(open(a.index))
    os.makedirs(os.path.join(a.work, "blocks"), exist_ok=True)
    copy = os.path.join(a.work, "files.json")
    if os.path.exists(copy) and json.load(open(copy)) != index:
        raise SystemExit("WORK belongs to another index")
    if not os.path.exists(copy):
        tmp = temporary(copy)
        with open(tmp, "w") as f:
            json.dump(index, f, indent=1)
        os.replace(tmp, copy)
    share = part(block_list(index), getattr(a, "part", None))
    todo = [x for x in share if not os.path.exists(path(a.work, x[0], x[1]))]
    print(f"{len(todo)} of {len(share)} blocks to do" + (f" in part {a.part}" if getattr(a, "part", None) else ""))
    name = None
    for e, lo, hi in todo[: a.max_blocks]:
        t, n0 = time.time(), COUNTER["bytes"]
        if e["name"] != name:
            name = e["name"]
            f, reader = open_file(a.source, name, None if index.get("partial") else e.get("size"))
            if f["jets"].shape[0] != e["rows"] and not index.get("partial"):       # partial: first rows of a file, for tests
                raise SystemExit(f"{name}: {f['jets'].shape[0]} rows, expected {e['rows']}")
            read = {k: reader(k) for k in ["jets"] + [f"TN25-86M_{c}" for c in COLS]}
        j = read["jets"](lo, hi, FIELDS)
        if (j["eventNumber"] % 10 != 9).any():
            raise SystemExit(f"{name}: an event number does not end in 9")
        out = S.jet_codes(e["process"], j["pt_btagJes"], j["absEta_btagJes"], j["DSID"], j["eventNumber"], j["flavour_label"])
        out["TN25"] = np.stack([read[f"TN25-86M_{c}"](lo, hi) for c in COLS], 1)
        for g in ("GN3", "GN2"):
            p = np.stack([j[f"{TAGGERS[g]}_{c}"] for c in COLS], 1)
            half = p.astype(np.float16)
            out[g] = half if np.array_equal(half.astype(np.float32), p) else p
        tmp = temporary(path(a.work, e, lo), ".npz")
        np.savez_compressed(tmp, **out)
        os.replace(tmp, path(a.work, e, lo))
        print(f"{name} rows {lo}-{hi}: {time.time() - t:.0f} s, {(COUNTER['bytes'] - n0) / 1e6:.0f} MB", flush=True)


def histograms(work, index):
    h = {r: np.zeros((6, S.NSPEC), np.int64) for r in S.REGIONS}
    dig, count = hashlib.sha256(), {}
    for proc in S.PROCESSES:
        for key, m in codes(work, index, proc):
            for k in CODES:
                dig.update(m[k].tobytes())
            count[proc] = count.get(proc, 0) + len(m["bin"])
            for r, bins in S.REGION_BINS.items():
                if S.REGIONS[r][0] == proc:
                    i = np.isin(m["bin"], bins)
                    np.add.at(h[r], (m["flav"][i], m["spec"][i]), 1)
    return h, dig.hexdigest(), count


def histogram_step(a):
    """Spectrum histograms and integer weights alone; `finish` repeats them."""
    index = json.load(open(os.path.join(a.work, "files.json")))
    missing = [x for x in block_list(index) if not os.path.exists(path(a.work, x[0], x[1]))]
    if missing:
        raise SystemExit(f"{len(missing)} blocks are missing; run scan again")
    h, digest, count = histograms(a.work, index)
    out = {"codes_sha256": digest, "rows": count, "histograms": {r: x.tolist() for r, x in h.items()},
           "weights": {r: S.integer_weights(x).tolist() for r, x in h.items()}}
    with open(os.path.join(a.work, "histograms.json"), "w") as f:
        json.dump(out, f)
    for r, x in h.items():
        print(f"{r}: {x.sum()} jets, by flavour {x.sum(1).tolist()}")
    print(f"{sum(count.values())} rows, codes_sha256 {digest}")


def finish(a):
    work, index = a.work, json.load(open(os.path.join(a.work, "files.json")))
    missing = [x for x in block_list(index) if not os.path.exists(path(work, x[0], x[1]))]
    if missing:
        raise SystemExit(f"{len(missing)} blocks are missing; run scan again")
    start = time.time()
    say = lambda text: print(f"[{time.time() - start:6.0f} s] {text}", flush=True)
    say("spectrum histograms")
    h, digest, count = histograms(work, index)
    weights = {r: S.integer_weights(x) for r, x in h.items()}
    get = lambda proc: codes(work, index, proc)
    res = {t: {"E": {}, "R": {}, "fixed": {}} for t in TAGGERS}
    targets, cuts, guards = {}, {}, []
    for proc in S.PROCESSES:
        if proc not in count:
            continue
        kept = {}
        for t in TAGGERS:
            say(f"{proc}, {count[proc]} jets: scores of {t}")
            o = E.evaluate(get, released(work, t), weights, a.scratch, None if t == "TN25" else targets, processes=[proc],
                           fixed_cuts=cuts.get(t), on_counters=lambda p, b, c, t=t: kept.__setitem__(t, (b, c)))
            if t == "TN25":
                targets.update(o["targets"])
            cuts[t] = o["cuts"]
            for k in ("E", "R", "fixed"):
                res[t][k].update(o[k])
        say(f"{proc}: guards")
        for q, k in S.BIN_GUARDS:                                    # merge pT bins, SCORING.md section 8
            bins = kept["TN25"][0]

            def good(bs):
                for t in ("TN25", "GN3"):
                    x = E.k_at(kept[t][1], "b", k, [bins.index(b) for b in bs], q, L=1)
                    if x is None or x["S"][0] < S.MIN_SIG or x["K"][0] < S.MIN_BG:
                        return False
                return True
            for bs in S.merge_bins(S.GUARD_BINS[proc], good):
                g = {"id": f"guard:{proc}:{'+'.join(map(str, bs))}:b{q}:{k}", "process": proc, "bins": bs, "percent": q, "bg": k}
                guards.append(g)
                for t in ("TN25", "GN3"):
                    res[t]["R"][g["id"]] = E.k_at(kept[t][1], "b", k, [bins.index(b) for b in bs], q)
        for b, c in kept.values():
            c.close()
        print("done:", proc, flush=True)
    for sig, q, k in S.REGION_GUARDS:
        i = f"M:{sig}{q}:{k}"
        x = [res[t]["R"].get(i) for t in ("TN25", "GN3")]
        if all(y and y["S"][0] >= S.MIN_SIG and y["K"][0] >= S.MIN_BG for y in x):
            guards.append({"id": i, "process": "ttbar"})
    for g in guards:
        g["better"] = "GN3" if res["GN3"]["R"][g["id"]]["K"][0] < res["TN25"]["R"][g["id"]]["K"][0] else "TN25"
    for t in TAGGERS:
        say(f"calibration of {t}")
        res[t]["calibration"] = E.calibration(get, released(work, t))
    out = {"task": "jetset2-heavy-flavour", "version": S.VERSION, "sample": bool(index["sample"] or index.get("partial")), "rows": count, "codes_sha256": digest,
           "min_signal": S.MIN_SIG, "min_background": S.MIN_BG, "histograms": {r: x.tolist() for r, x in h.items()},
           "weights": {r: x.tolist() for r, x in weights.items()}, "targets": targets, "guards": guards, "taggers": res}
    with open(os.path.join(work, "reference.json"), "w") as f:
        json.dump(out, f)
    summary(out)
    if is_full(index):
        bad = differences(json.loads(json.dumps(out)), published())
        if bad:
            raise SystemExit(f"DIFFERENT from the published reference values in {len(bad)} places, first {bad[0]}")
        print("same reference values as published")


def summary(ref):
    for r in S.REGIONS:
        for t in TAGGERS:
            for sp in ("nat", "com"):
                e = (ref["taggers"][t]["E"].get(r) or {}).get(sp)
                if e:
                    x = [min(p) / w if w else 0.0 for p, w in zip(e["A"], e["W"])]
                    print(f"{r} {sp} {t}: E = {100 * x[0]:.3f} +- {100 * S.jackknife(x):.3f} %  (c cut {100 * e['A'][0][0] / e['W'][0]:.3f}, "
                          f"light cut {100 * e['A'][0][1] / e['W'][0]:.3f})")
    for t in TAGGERS:
        for i in ("M:b70:c", "M:b70:light", "M:b70:tau", "M:b77:c", "M:b77:light", "M:b77:tau", "Mcom:b77:c", "Mcom:b77:light"):
            x = ref["taggers"][t]["R"].get(i)
            if x and x["K"][0]:
                print(f"{t} R {i} = {x['N'][0] / x['K'][0]:.1f}   (tagged {x['K'][0]})")
    print(f"{len(ref['guards'])} guards plus calibration")


def limits(ref):
    """Limits of the levels on E that follow from the reference values. Limits of L4 at high pT: SCORING.md, section 9."""
    e = lambda t, r, sp: min(ref["taggers"][t]["E"][r][sp]["A"][0]) / ref["taggers"][t]["E"][r][sp]["W"][0]
    out = {"L1 natural": e("GN2", "M", "nat"), "L2": 0.765, "L3": S.F3, "L4": S.F4}
    for r in ("Z1", "Z2"):
        for sp, name in (("nat", "natural"), ("com", "common")):
            if all((ref["taggers"][t]["E"].get(r) or {}).get(sp) for t in ("TN25", "GN3")):
                out[f"L4 {r} {name}"] = S.H4 * max(e("TN25", r, sp), e("GN3", r, sp))
    return out


def show(a):
    ref = published()
    print(f"{PUBLISHED}: SHA-256 as published, {sum(ref['rows'].values())} jets")
    summary(ref)
    m = len(ref["guards"]) + 1
    print(f"m = {m}, z = {S.z_bonferroni(m):.4f}")
    for k, x in limits(ref).items():
        print(f"limit {k}: {x:.10f}")


def export(a):
    index = json.load(open(os.path.join(a.work, "files.json")))
    load = released(a.work, a.tagger)
    os.makedirs(a.out, exist_ok=True)
    for e in index["test"]:
        p = np.concatenate([load((e, lo, hi)) for x, lo, hi in block_list(index) if x is e])
        with h5py.File(os.path.join(a.out, os.path.basename(e["name"])), "w") as f:
            for i, n in enumerate(("p_b", "p_c", "p_light", "p_tau")):
                f.create_dataset(n, data=p[:, i])


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step", choices=["scan", "histograms", "finish", "export", "show"])
    ap.add_argument("--index", default=INDEX)
    add_options(ap)
    ap.add_argument("--work", help="directory of the scan; needed by all steps except show")
    ap.add_argument("--scratch", help="directory for temporary files (default: system temporary directory)")
    ap.add_argument("--part", help="scan: only share I of N of the blocks, written I/N, to use several machines")
    ap.add_argument("--max-blocks", type=int)
    ap.add_argument("--tagger", choices=list(TAGGERS), default="TN25")
    ap.add_argument("--out")
    args = ap.parse_args()
    limit(args.connections)
    if args.step != "show" and not args.work:
        ap.error("--work is needed")
    if args.step not in ("scan", "show") and not os.path.exists(os.path.join(args.work, "files.json")):
        raise SystemExit(f"{args.work} holds no finished scan; run 'reference.py scan --work {args.work}' first")
    try:
        {"scan": scan, "histograms": histogram_step, "finish": finish, "export": export, "show": show}[args.step](args)
    except (S.FitError, Mismatch) as e:
        raise SystemExit(str(e)) from None
