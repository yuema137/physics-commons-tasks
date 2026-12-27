"""Test vectors and comparison for the bit-exact check.

  python -I vectors.py make RAW_DIR OUT_DIR          released.hex, canonical.hex, shuffled.hex, public.hex and order.npy from test.tar
  python -I vectors.py draw OUT_DIR SCORE_DIR DATA_DIR LOG_DIR [DRAW_SEED]
      for the evaluator, after the submission: LOG_DIR/drawn.hex and drawn.json with 5,000 events drawn at random (SCORING.md, section 7).
      Without DRAW_SEED a new one is taken from the operating system and recorded
  python -I vectors.py compare OUT_DIR SCORE_DIR LOG_DIR
      LOG_DIR/core holds the simulated source files;
      reads the scores LOG_DIR/{released,canonical,shuffled,icarus}.out and the RESULT line of tb.v in LOG_DIR/{...}.log, compares
      with the score files in SCORE_DIR and writes LOG_DIR/simulation.json. icarus: the events of LOG_DIR/drawn.hex if it exists, else public.hex
  python -I vectors.py netlist SCORE_DIR LOG_DIR
      the same for the routed netlist: netlist.out, netlist.log, l1_top_funcsim.v -> netlist.json
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import numpy as np
from l1data import Archive, COLS, COUNTED, N_BITS, RUNS, SIM, canonical, file_sha256, read_array, read_blocks
from check import ALPHAS, MAIN, allowed, tails, threshold
from parse_reports import NETLIST, NETLIST_EVENTS, core_fault, core_hashes, read_core

ORDER = RUNS + [SIM] + COUNTED


def pack(X):
    """Rows of codes -> strings of 321 hex digits, most significant first; column 0 is in the lowest bits."""
    bits = np.zeros((len(X), N_BITS), np.uint8)
    lo = 0
    for c, (_, b, _) in enumerate(COLS):
        v = np.asarray(X[:, c]).astype(np.int64) & ((1 << b) - 1)
        for k in range(b):
            bits[:, lo + k] = v >> k & 1
        lo += b
    nib = bits.reshape(len(X), -1, 4) @ np.array([1, 2, 4, 8], np.uint8)
    return np.frombuffer(b"0123456789abcdef", np.uint8)[nib[:, ::-1]]


def lines(X):
    h = pack(X)
    return np.hstack([h, np.full((len(h), 1), 10, np.uint8)])


def make(raw, out):
    os.makedirs(out, exist_ok=True)
    if any(os.path.exists(os.path.join(out, f + ".hex")) for f in ("released", "canonical", "shuffled")):
        sys.exit("remove the old vectors first")
    arc = Archive(os.path.join(raw, "test.tar"))
    with open(os.path.join(out, "released.hex"), "wb") as f, open(os.path.join(out, "canonical.hex"), "wb") as g:
        for s in ORDER:
            for X, _ in read_blocks(arc, s, "test"):
                f.write(lines(X).tobytes())
                g.write(lines(canonical(X)).tobytes())
    a = np.memmap(os.path.join(out, "released.hex"), np.uint8, "r").reshape(-1, N_BITS // 4 + 1)
    order = np.random.default_rng(20261223).permutation(len(a))
    np.save(os.path.join(out, "order.npy"), order)
    with open(os.path.join(out, "shuffled.hex"), "wb") as f:
        for i in range(0, len(order), 500000):
            k = order[i:i + 500000]
            s = np.argsort(k)                      # read in file order, which is much faster than random reads
            b = np.empty((len(k), a.shape[1]), np.uint8)
            b[s] = a[k[s]]
            f.write(b.tobytes())
    with open(os.path.join(out, "public.hex"), "wb") as f:
        f.write(a[netlist_rows(len(a))].tobytes())


DRAW = (("above", 1500), ("near", 3000), ("all", NETLIST_EVENTS))      # pool, number of rows drawn when it is finished
NEAR_ROWS = 20000


def drawn_rows(scores, thresholds, seed):
    """Rows that the evaluator simulates with Icarus and with the routed netlist, and the half width of the pool `near`."""
    z = np.asarray(scores).astype(np.int64)
    distance = np.min([np.abs(z - t) for t in thresholds], axis=0)
    width = int(np.sort(distance)[min(len(z), NEAR_ROWS) - 1])
    pools = {"above": np.flatnonzero(z > min(thresholds)), "near": np.flatnonzero(distance <= width), "all": np.arange(len(z))}
    drawn = set()
    for name, until in DRAW:
        pool, k = pools[name], 0
        left = len(pool) - sum(1 for r in pool.tolist() if r in drawn) if drawn else len(pool)
        while len(drawn) < until and left:
            r = int(pool[int.from_bytes(hashlib.sha256(b"%d %s %d" % (seed, name.encode(), k)).digest()[:8], "big") % len(pool)])
            k += 1
            if r not in drawn:
                drawn.add(r)
                left -= 1
    return sorted(drawn), width


def draw(vec, scores, data, log, seed=None):
    if os.path.exists(os.path.join(log, "drawn.json")):
        sys.exit("drawn.json exists: the events are drawn once for a submission")
    seed = int.from_bytes(os.urandom(4), "big") >> 1 if seed is None else int(seed)
    if not 0 <= seed <= 2147483647:
        sys.exit("DRAW_SEED must be 0 to 2147483647")
    every = submitted(scores)
    V = [read_array(os.path.join(data, "test", s + ".v.npy"), np.uint8) for s in RUNS + [SIM]]
    n = len(V[0]) + len(V[1])
    t = []
    for z, v in ((every[:n], np.concatenate(V[:2])), (every[n:n + len(V[2])], V[2])):
        q = tails(z, v)
        t.append(threshold(q[2][-1], allowed(q[0][-1], ALPHAS[MAIN])))
    rows, width = drawn_rows(every, t, seed)
    a = np.memmap(os.path.join(vec, "released.hex"), np.uint8, "r").reshape(-1, N_BITS // 4 + 1)
    if len(a) != len(every):
        sys.exit("released.hex and the score files have different numbers of events")
    with open(os.path.join(log, "drawn.hex"), "wb") as f:
        f.write(a[rows].tobytes())
    with open(os.path.join(log, "drawn.json"), "w") as h:
        json.dump({"draw_seed": seed, "thresholds": t, "near_width": width, "scores_sha256": sha(every), "rows": rows}, h)
    print("drawn %d events, draw_seed %d, thresholds %s, near: within %d" % (len(rows), seed, t, width))


def chosen(log, every):
    """Rows and draw_seed of the events for Icarus and for the netlist: the drawn ones if there are any, else the public ones."""
    if not os.path.exists(os.path.join(log, "drawn.json")):
        return netlist_rows(len(every)), None
    with open(os.path.join(log, "drawn.json")) as h:
        d = json.load(h)
    if d["scores_sha256"] != sha(every):
        sys.exit("drawn.json was made for other score files")
    return d["rows"], d["draw_seed"]


def sha(scores):
    return hashlib.sha256(scores.astype("<u2").tobytes()).hexdigest()


def netlist_rows(n):
    """The public rows of the joined test events, in the order of ORDER, for the participant's own check."""
    m = min(n, NETLIST_EVENTS)
    return [i * n // m for i in range(m)]


def submitted(scores):
    return np.concatenate([read_array(os.path.join(scores, "test_%s.npy" % s), "<u2") for s in ORDER])


def result(log, name):
    """Numbers of the RESULT line and the simulated scores."""
    with open(os.path.join(log, name + ".log")) as h:
        line = re.search(r"RESULT .*", h.read())
    if not line:
        sys.exit("no line RESULT in %s.log" % name)
    with open(os.path.join(log, name + ".out")) as h:
        got = [int(x, 16) if re.fullmatch("[0-9a-f]{4}", x.strip()) else -1 for x in h]      # x or z is a mismatch
    return {k: int(v) for k, v in re.findall(r"(\w+)=(-?\d+)", line.group(0))}, np.array(got, np.int64)


def differences(got, want):
    return int((got != want).sum()) if len(got) == len(want) else max(len(got), len(want))


def netlist(scores, log):
    every = submitted(scores)
    rows, seed = chosen(log, every)
    want = every[rows]
    r, got = result(log, "netlist")
    res = {"events": r["events"], "mismatches": differences(got, want), "latency_edges": r["latency_edges"], "ii": r["ii"], "latency_errors": r["latency_errors"],
           "draw_seed": seed, "scores_sha256": sha(every), "netlist_sha256": file_sha256(os.path.join(log, NETLIST))}
    with open(os.path.join(log, "netlist.json"), "w") as h:
        json.dump(res, h)
    print(res)
    return res


def compare(vec, scores, log):
    want = submitted(scores)
    order = np.load(os.path.join(vec, "order.npy"))
    res = {"events": len(want), "latency_errors": 0, "scores_sha256": sha(want)}
    res["core"] = core_hashes(os.path.join(log, "core"))
    if not res["core"]:
        sys.exit("%s must hold the simulated source files and nothing else" % os.path.join(log, "core"))
    fault = core_fault(read_core(os.path.join(log, "core")))
    if fault:
        sys.exit("core: " + fault)
    seen = set()
    for f in ("released", "canonical", "shuffled"):
        r, got = result(log, f)
        seen.add((r["latency_edges"], r["ii"]))
        res["latency_errors"] += r["latency_errors"]
        ref = want[order] if f == "shuffled" else want
        res["mismatches_" + f] = differences(got, ref)
    rows, seed = chosen(log, want)
    r, got = result(log, "icarus")
    seen.add((r["latency_edges"], r["ii"]))
    res["latency_errors"] += r["latency_errors"]
    res["icarus_events"], res["mismatches_icarus"], res["draw_seed"] = r["events"], differences(got, want[rows]), seed
    if len(seen) != 1:
        res["latency_errors"] += 1
    res["latency_edges"], res["ii"] = max(seen)
    with open(os.path.join(log, "simulation.json"), "w") as h:
        json.dump(res, h)
    print(res)
    return res


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "make":
        make(*sys.argv[2:])
    elif len(sys.argv) in (6, 7) and sys.argv[1] == "draw":
        draw(*sys.argv[2:])
    elif len(sys.argv) == 4 and sys.argv[1] == "netlist":
        netlist(*sys.argv[2:])
    elif len(sys.argv) == 5 and sys.argv[1] == "compare":
        compare(*sys.argv[2:])
    else:
        sys.exit(__doc__)
