"""Small artificial public files with the layout that prepare.py reads. They hold random numbers, no physics."""
import json, os
import h5py, numpy as np


def write(path, sample, runs, seed, n=60, hits=300):
    r = np.random.default_rng(seed); C = 262144
    with h5py.File(path, 'w') as h:
        def col(name, v, wide=False): v = np.asarray(v); v = v.reshape(len(v), -1); h.create_dataset(name, data=v, chunks=(128, 3) if wide else (C, 1), maxshape=(None, v.shape[1]), compression='gzip')
        def table(name, c): col(f'{name}/event_id.seq_cnt', np.c_[np.where(c)[0], c[c > 0]].astype('i8')) if False else h.create_dataset(f'{name}/event_id.seq_cnt', data=np.c_[np.where(c)[0], c[c > 0]].astype('i8'))
        ids = np.array([[runs[i % len(runs)], seed, i] for i in range(n)], 'i4'); nue = sample == 'nue'; pdg = np.where(r.random(n) < (1 if nue else .1), 12, 14); q = 1 + 1. * (pdg == 12)
        col('event_table/event_id', ids, 1); col('event_table/is_cc', (r.random(n) < .9).astype('i4')); col('event_table/nu_pdg', pdg.astype('i4')); col('event_table/nu_energy', (.2 + 2 * r.random(n)).astype('f4')); col('event_table/nu_vtx', np.c_[r.uniform(-20, 280, n), r.uniform(-110, 110, n), r.uniform(0, 1030, n)].astype('f4'), 1)
        nh = r.integers(hits // 2, hits, n); table('hit_table', nh); table('pandoraHit_table', nh); N = nh.sum(); ev = np.repeat(np.arange(n), nh)
        col('hit_table/local_plane', r.integers(0, 3, N).astype('i4')); col('hit_table/local_wire', r.integers(480, 520, N).astype('i4')); col('hit_table/local_time', r.uniform(980, 1100, N).astype('f4')); col('hit_table/integral', (r.gamma(2, 60, N) * q[ev]).astype('f4')); col('hit_table/rms', r.uniform(2, 9, N).astype('f4'))
        sl = r.integers(-1, 3, N); col('pandoraHit_table/slice_id', sl.astype('i4')); col('pandoraHit_table/pfp_id', np.where(sl == 1, r.integers(0, 2, N), -1).astype('i4'))
        dep = np.where(r.random(n) < (0 if nue else .4), 0, 5); table('edep_table', dep)
        c = np.full(n, 3); table('pandoraPrimary_table', c); m = 3 * n; one = np.tile([0, 1, 0], n); col('pandoraPrimary_table/slice_id', np.tile([0, 1, 2], n).astype('i4')); col('pandoraPrimary_table/slice_pdg', np.where(one, 12, 13).astype('i4')); col('pandoraPrimary_table/nu_score', r.random(m).astype('f4')); col('pandoraPrimary_table/flashmatch_score', r.random(m).astype('f4'))
        col('pandoraPrimary_table/vtx', np.tile([[100., 0, 500.]], (m, 1)).astype('f4'), 1); col('pandoraPrimary_table/vtx_wire_pos', np.tile([[500, 500, 500]], (m, 1)).astype('i4'), 1); col('pandoraPrimary_table/vtx_wire_time', np.full(m, 1000, 'f4'))
        table('pandoraPfp_table', np.full(n, 2)); m = 2 * n; col('pandoraPfp_table/pfp_id', np.tile([0, 1], n).astype('i4')); col('pandoraPfp_table/pfp_pdg', np.full(m, 11, 'i4')); col('pandoraPfp_table/trkshr_score', r.random(m).astype('f4')); col('pandoraPfp_table/vtx', np.tile([[100., 0, 500.]], (m, 1)).astype('f4'), 1)
        col('pandoraPfp_table/vtx_wire_pos', np.tile([[500, 500, 500]], (m, 1)).astype('i4'), 1); col('pandoraPfp_table/vtx_wire_time', np.full(m, 1000, 'f4'))
        fl = r.integers(0, 3, n); table('opflash_table', fl); m = fl.sum()
        for k in ('time', 'time_width', 'totalpe', 'y_center', 'y_width', 'z_center', 'z_width'): col(f'opflash_table/{k}', (r.random(m) * 200).astype('f4'))
        col('opflash_table/flash_id', np.concatenate([np.arange(x) for x in fl]).astype('i4')); table('opflashsumpe_table', 2 * fl); col('opflashsumpe_table/flash_id', np.repeat(np.concatenate([np.arange(x) for x in fl]), 2).astype('i4')); col('opflashsumpe_table/pmt_channel', np.tile([3, 4], m).astype('i4')); col('opflashsumpe_table/sumpe', r.random(2 * m).astype('f4'))


def dataset(folder, package, per=2, n=200):
    """a few artificial files under the names of public files, and a files.json that describes them"""
    os.makedirs(folder, exist_ok=True); F = json.load(open(f'{package}/files.json')); keep = [f for s in ('inclusive', 'nue') for f in [x for x in F['files'] if x['sample'] == s][:per]]; runs = list(range(5000, 5100))
    for i, f in enumerate(keep): write(f'{folder}/{f["name"]}', f['sample'], runs, i + 1, n); f['size'] = os.path.getsize(f'{folder}/{f["name"]}')
    F['files'] = keep; return F
