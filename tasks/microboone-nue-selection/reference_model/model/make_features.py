"""make_features.py INPUTS CACHE [WORKERS]   the 170 features of the training events, one file per shard"""
import os, sys
sys.path[:0] = [os.environ['PACKAGE'], os.path.dirname(os.path.abspath(__file__))]
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from run_model import batches
from features import features


def shard(a):
    path, out = a
    if not os.path.exists(out): r = [(b.pop('key'), features(b)) for b in batches(path, 64, with_key=True)]; np.savez(out + '.tmp.npz', key=np.concatenate([x for x, _ in r]) if r else np.zeros(0, 'u8'), F=np.concatenate([x for _, x in r]) if r else np.zeros((0, 170), 'f4')); os.replace(out + '.tmp.npz', out)


if __name__ == '__main__':
    inp, cache = sys.argv[1:3]; os.makedirs(cache, exist_ok=True)
    with ProcessPoolExecutor(int(sys.argv[3]) if len(sys.argv) > 3 else 8) as ex: list(ex.map(shard, [(f'{inp}/train/{x:x}.h5', f'{cache}/train_{x:x}.npz') for x in range(16)]))
