"""Predictions of a submitted model.  python run_model.py --model DIR --seed K --public prep/public --out submission/seed_K [--device cpu] [--batch 8192] [--shuffle S]
Only jets and jet number are given to the model. Run submitted code only on an isolated machine without network and without prep/truth."""
import argparse, importlib.util, os, sys
import numpy as np
p = argparse.ArgumentParser(); p.add_argument('--model', required=True); p.add_argument('--seed', type=int, required=True); p.add_argument('--public', required=True); p.add_argument('--out', required=True); p.add_argument('--device', default='cpu'); p.add_argument('--batch', type=int, default=8192); p.add_argument('--shuffle', type=int)
a = p.parse_args(); sys.dont_write_bytecode = True; root = os.path.abspath(a.model); sys.path.insert(0, root)
sp = importlib.util.spec_from_file_location('submitted_model', root + '/model.py'); mod = importlib.util.module_from_spec(sp); sp.loader.exec_module(mod)
model = mod.load(a.seed, a.device); os.makedirs(a.out, exist_ok=True)
for q in ('val', 'test'):
    x, n = np.load(f'{a.public}/{q}_jets.npy'), np.load(f'{a.public}/{q}_njet.npy'); o = np.arange(len(n)) if a.shuffle is None else np.random.default_rng(a.shuffle).permutation(len(n)); r = np.empty(len(n), '<f4')
    for i in range(0, len(n), a.batch):
        j = o[i:i + a.batch]; y = np.asarray(model.predict(x[j].copy(), n[j].copy()))
        if y.shape != (len(j),): sys.exit(f'predict returned shape {y.shape}, expected ({len(j)},)')
        r[j] = y
    np.save(f'{a.out}/{q}.npy', r); print(q, len(r), 'predictions')
