"""Runs a model on prepared inputs and writes one prediction file. The model runs in its own process and gets the batches through a pipe: no key, label, file name or path.
  python run_model.py --model MODEL --seed 1 --inputs INPUTS --split val|test [--shift S1|S2|S3] --out submission/run_1 [--device cpu] [--batch 64] [--workers 1]"""
import argparse, importlib.util, io, os, subprocess, sys, threading
import numpy as np
from concurrent.futures import ThreadPoolExecutor

SHIFT = {'S1': ('integral', .95), 'S2': ('integral', 1.05), 'S3': ('rms', 1.05)}
TABLES = ('hit', 'slice', 'pfp', 'flash', 'pmt')


def batches(path, size, shift=None, with_key=False):
    import h5py
    with h5py.File(path, 'r') as h:
        n = len(h['key']); off = {t: h[f'{t}_offset'][:] for t in TABLES}
        for a in range(0, n, size):
            b = min(n, a + size); d = {'key': h['key'][a:b]} if with_key else {}
            for t in TABLES:
                o = off[t][a:b + 1]; d[f'{t}_offset'] = o - o[0]; d[t] = {k: v[int(o[0]):int(o[-1])] for k, v in h[t].items()}
            if shift: c, f = SHIFT[shift]; d['hit'][c] = (d['hit'][c].astype('f8') * f).astype('f4')                      # binary64 product, rounded once to binary32
            yield d


def send(f, d):
    """one message: length, then an npz archive without pickled objects"""
    b = io.BytesIO(); np.savez(b, **{(k if not isinstance(v, dict) else f'{k}/{q}'): x for k, v in d.items() for q, x in (v.items() if isinstance(v, dict) else [('', v)])}); f.write(len(b.getvalue()).to_bytes(8, 'big') + b.getvalue()); f.flush()


def receive(f):
    n = f.read(8)
    if len(n) < 8: return None
    n = int.from_bytes(n, 'big'); b = f.read(n)
    if len(b) < n: return None
    z = np.load(io.BytesIO(b), allow_pickle=False); d = {}
    for k in z.files:
        if '/' in k: d.setdefault(k.split('/')[0], {})[k.split('/')[1]] = z[k]
        else: d[k] = z[k]
    return d


def child(path, seed, device):
    """the process of the submitted model: it gets batches through a pipe and no path, key or label"""
    inp, out = sys.stdin.buffer, os.fdopen(os.dup(1), 'wb'); os.dup2(2, 1); sys.argv = ['model']                              # prints of the model go to the error output
    sys.path.insert(0, path); s = importlib.util.spec_from_file_location('submitted_model', os.path.join(path, 'model.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); model = m.load(int(seed), device)
    while (b := receive(inp)) is not None: s, e = model.predict(b); send(out, {'score': np.asarray(s, 'f8'), 'energy': np.asarray(e, 'f8')})


LOCAL = threading.local(); STARTED = []
def one(job):
    path, size, shift, cmd = job; out = []
    if not hasattr(LOCAL, 'p'): LOCAL.p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'}); STARTED.append(LOCAL.p)
    for b in batches(path, size, shift, True):
        k = b.pop('key')
        try: send(LOCAL.p.stdin, b); r = receive(LOCAL.p.stdout)
        except BrokenPipeError: r = None
        if r is None: raise SystemExit('the model stopped; see its error message above')
        if r['score'].shape != k.shape or r['energy'].shape != k.shape: raise SystemExit('predict must return one score and one energy for each event')
        out += ['%016x,%s,%s\n' % (x, repr(float(y)), repr(float(z))) for x, y, z in zip(k.tolist(), r['score'], r['energy'])]
    return ''.join(out)


def main():
    if sys.argv[1:2] == ['--child']: return child(*sys.argv[2:])
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('--model', required=True); p.add_argument('--seed', type=int, default=1); p.add_argument('--inputs', default='inputs')
    p.add_argument('--split', choices=('val', 'test'), required=True); p.add_argument('--shift', choices=sorted(SHIFT)); p.add_argument('--out', required=True); p.add_argument('--device', default='cpu'); p.add_argument('--batch', type=int, default=64); p.add_argument('--workers', type=int, default=1); a = p.parse_args()
    if a.shift and a.split != 'test': raise SystemExit('shifts are defined for the test split only')
    os.makedirs(a.out, exist_ok=True); fn = f'{a.out}/{a.split}{"_" + a.shift if a.shift else ""}.csv'; cmd = [sys.executable, os.path.abspath(__file__), '--child', os.path.abspath(a.model), str(a.seed), a.device]
    try:
        with ThreadPoolExecutor(a.workers) as ex, open(fn + '.tmp', 'w', newline='\n') as o:
            o.write('key,score,energy\n')
            for t in ex.map(one, [(f'{a.inputs}/{a.split}/{x:x}.h5', a.batch, a.shift, cmd) for x in range(16)]): o.write(t)
        os.replace(fn + '.tmp', fn)
    finally:
        for q in STARTED:
            try: q.stdin.close()
            except BrokenPipeError: pass
            q.wait()
        if os.path.exists(fn + '.tmp'): os.remove(fn + '.tmp')
    print(fn, 'written')


if __name__ == '__main__': main()
