"""Recomputes scores from the submitted model and compares them with the score files (SCORING.md section 3.1). Used by check.py.

Either every seed folder has model.json (network of section 8; read as data, no submitted code runs), or the submission has
model/predict.py, which is started as a program:   python -I predict.py SEED INPUT.npy OUTPUT.npy
"""
import hashlib
import os
import shutil
import signal
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "example"))
import numpy as np
from l1data import load, read_column, strict_json
import net

FIXED = 2000               # rows of each file that every run of the checker recomputes
BLOCK = (20000, 500000)    # smallest and largest number of rows given to the model at a time when all are recomputed


class Mismatch(Exception):
    pass


def fixed_rows(n):
    """Row numbers of the fixed set in a file of n rows."""
    m = min(n, FIXED)
    return [i * n // m for i in range(m)]


def read_model(raw):
    """model.json as a dict of arrays; ValueError if it is not a network of section 8."""
    m = strict_json(raw)
    if type(m) is not dict:
        raise ValueError("not an object")
    out, size = {}, 46
    for k, rows in (("1", 32), ("2", 16), ("3", 1)):
        W, b, s = m.get("W" + k), m.get("b" + k), m.get("s" + k)
        if type(W) is not list or type(b) is not list or len(W) != rows or len(b) != rows or any(type(r) is not list or len(r) != size for r in W):
            raise ValueError("wrong shape of layer " + k)
        if any(type(x) is not int or abs(x) >= 1 << 31 for r in W + [b] for x in r) or type(s) is not int or not 0 <= s <= 31:
            raise ValueError("layer %s: weights and biases must be integers below 2^31 in size, shifts 0 to 31" % k)
        out["W" + k], out["b" + k], out["s" + k] = np.array(W, np.int64), np.array(b, np.int64), s
        size = rows
    return out


def kind(sub, seeds):
    """'model.json', 'predict.py' or None."""
    have = [os.path.isfile(os.path.join(sub, "seed%d" % k, "model.json")) for k in seeds]
    prog = os.path.isfile(os.path.join(sub, "model", "predict.py"))
    if any(have) and prog:
        raise Mismatch("both model.json and model/predict.py are present; supply one of them")
    if any(have) and not all(have):
        raise Mismatch("model.json is missing for some seeds")
    return "model.json" if any(have) else "predict.py" if prog else None


def program(sub, tmp, timeout, user=None):
    """The submitted program works on copies in a temporary folder and is told neither file names nor row numbers.
    What it starts is stopped with it. This is no jail: SCORING.md, section 3.1, says how the evaluator shuts it in."""
    shutil.copytree(os.path.join(sub, "model"), os.path.join(tmp, "model"))
    other = {} if user is None else {"user": user, "group": user, "extra_groups": []}

    def give(*paths):
        for p in paths if other else ():
            os.chown(p, user, user)
    give(tmp)
    env = {k: os.environ[k] for k in ("PATH", "LD_LIBRARY_PATH", "LANG", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS") if k in os.environ}

    def run(k, X):
        work = tempfile.mkdtemp(dir=tmp)
        a, b = os.path.join(work, "input.npy"), os.path.join(work, "output.npy")
        np.save(a, X)
        give(work, a)
        with tempfile.TemporaryFile() as err:
            p = subprocess.Popen([sys.executable, "-I", "-B", os.path.join(tmp, "model", "predict.py"), str(k), a, b], cwd=work, env=dict(env, HOME=work), stdin=subprocess.DEVNULL,
                                 stdout=subprocess.DEVNULL, stderr=err, start_new_session=True, **other)
            try:
                p.wait(timeout)
            except subprocess.TimeoutExpired:
                raise Mismatch("model/predict.py needed more than %d s" % timeout)
            finally:
                try:
                    os.killpg(p.pid, signal.SIGKILL)
                except (ProcessLookupError, PermissionError):      # nothing is left of the group
                    pass
                p.wait()
            err.seek(max(err.seek(0, 2) - 300, 0))
            if p.returncode:
                raise Mismatch("model/predict.py ended with code %d: %s" % (p.returncode, err.read().decode("utf-8", "replace").strip()))
        try:
            with open(b, "rb") as f:
                y = read_column(f.read(), len(X))
        except (OSError, ValueError) as e:
            raise Mismatch("output of model/predict.py: %s" % e)
        shutil.rmtree(work)
        return y
    return run


def runner(sub, seeds, tmp, timeout, user=None):
    """run(k, X) -> scores of the submitted model of seed k for canonical rows X."""
    how = kind(sub, seeds)
    if how is None:
        raise Mismatch("the submission has no model")
    if how == "predict.py":
        return program(sub, tmp, timeout, user)
    models = {}
    for k in seeds:
        try:
            with open(os.path.join(sub, "seed%d" % k, "model.json"), "rb") as f:
                models[k] = read_model(f.read())
        except (OSError, ValueError, RecursionError) as e:
            raise Mismatch("seed%d/model.json: %s" % (k, e))
    return lambda k, X: net.score(models[k], X)


def compare(sub, seeds, wanted, root, files, everything=False, timeout=3600, progress=lambda text: None, user=None):
    """wanted[k][name] -> submitted scores of seed k; files: [(name, part, sample)]. Returns (kind, rows for each seed); Mismatch if a score differs."""
    how = kind(sub, seeds)
    if how is None:
        return None, 0
    rng = np.random.default_rng(int.from_bytes(os.urandom(8), "little"))
    tmp = tempfile.mkdtemp(prefix="l1rerun_")
    try:
        run = runner(sub, seeds, tmp, timeout, user)
        X = {name: load(root, part, s)[0] for name, part, s in files}
        n = {name: len(x) for name, x in X.items()}
        total = sum(n.values())
        blocks, cut = [None], 0                       # None: the fixed set; (a, b): from a / total to b / total of every file
        while everything and cut < total:
            end = min(cut + int(rng.integers(BLOCK[0], BLOCK[1] + 1)), total)
            blocks.append((cut, end))
            cut = end

        def block(j):
            """(where, rows) of block j: the row numbers for each file, and the canonical rows."""
            every = blocks[j] is not None
            rows = {f: np.arange(blocks[j][0] * n[f] // total, blocks[j][1] * n[f] // total) if every else np.array(fixed_rows(n[f])) for f in n}
            where = [(f, r) for f in n for r in (rows[f],) if len(r)]
            return where, np.concatenate([np.array(X[f][r[0]:r[-1] + 1] if every else X[f][r]) for f, r in where])
        digest = lambda data: hashlib.sha256(np.ascontiguousarray(data)).digest()
        before = {j: digest(block(j)[1]) for j in range(len(blocks))} if how == "predict.py" else {}       # taken before the program runs
        done = 0
        for j in rng.permutation(len(blocks)):        # a program cannot tell the fixed set from a small block
            where, data = block(j)
            if before and digest(data) != before[j]:
                raise Mismatch("the input arrays were changed while model/predict.py ran")
            mix = rng.permutation(len(data))              # events of all files in random order: the score may depend on nothing but the 150 columns
            for k in seeds:
                want = np.concatenate([wanted[k][f][r] for f, r in where])
                got = np.zeros(len(data), np.int64)
                got[mix] = run(k, data[mix])
                bad = np.flatnonzero(got != want)
                if len(bad):
                    i, f = int(bad[0]), 0
                    while i >= len(where[f][1]):
                        i, f = i - len(where[f][1]), f + 1
                    raise Mismatch("seed %d: %d of %d recomputed scores differ from the score files; first: %s row %d, file %d, model %d"
                                   % (k, len(bad), len(data), where[f][0], where[f][1][i], want[bad[0]], got[bad[0]]))
            done += len(data) if blocks[j] is not None or not everything else 0
            if everything:
                progress("recomputed %d of %d events" % (done, total))
        return how, done
    finally:
        shutil.rmtree(tmp)
