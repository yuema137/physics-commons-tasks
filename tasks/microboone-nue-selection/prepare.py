"""Builds everything from the 38 public files (SCORING.md, sections 2 to 4). Steps, in this order:

  python prepare.py truth  --source DATA|zenodo --work WORK            truth table of the evaluator (truth.csv); reads tables only, about 0.5 GB
  python prepare.py inputs --source DATA|zenodo --work WORK            one part file per public file, without ids, truth or file names inside
  python prepare.py merge  --work WORK --out INPUTS                    shards for the solver: both samples mixed, sorted by key
  python prepare.py labels --work WORK --out INPUTS                    labels of training and validation events only (labels.csv)
  python prepare.py download --source DATA                             fetches the public files into DATA; resumes, then checks size and MD5
  python prepare.py verify --source DATA                               MD5 of the downloaded files

--files TEXT keeps the public files whose name contains TEXT (repeatable); everything made this way is marked 'partial' and gives no level.
"""
import argparse, csv, hashlib, json, os, shutil, struct, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import h5py, numpy as np
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = json.load(open(os.path.join(HERE, 'files.json')))
SPLITS = ('train', 'val', 'test')
SHARDS = 16
CHUNK = 262144
HIT = (('plane', 'hit_table/local_plane', 'u1'), ('wire', 'hit_table/local_wire', '<u2'), ('time', 'hit_table/local_time', '<f4'), ('integral', 'hit_table/integral', '<f4'),
       ('rms', 'hit_table/rms', '<f4'), ('slice', 'pandoraHit_table/slice_id', '<i2'), ('pfp', 'pandoraHit_table/pfp_id', '<i2'))
TABLE = {'slice': ('pandoraPrimary_table', (('id', 'slice_id', '<i4'), ('pdg', 'slice_pdg', '<i4'), ('nu_score', 'nu_score', '<f4'), ('flash_score', 'flashmatch_score', '<f4'), ('vtx', 'vtx', '<f4'),
                   ('vtx_wire', 'vtx_wire_pos', '<i4'), ('vtx_time', 'vtx_wire_time', '<f4'))),
         'pfp': ('pandoraPfp_table', (('id', 'pfp_id', '<i4'), ('pdg', 'pfp_pdg', '<i4'), ('trkshr_score', 'trkshr_score', '<f4'), ('vtx', 'vtx', '<f4'), ('vtx_wire', 'vtx_wire_pos', '<i4'),
                 ('vtx_time', 'vtx_wire_time', '<f4'))),
         'flash': ('opflash_table', (('id', 'flash_id', '<i4'), ('time', 'time', '<f4'), ('time_width', 'time_width', '<f4'), ('pe', 'totalpe', '<f4'), ('y', 'y_center', '<f4'), ('y_width', 'y_width', '<f4'),
                   ('z', 'z_center', '<f4'), ('z_width', 'z_width', '<f4'))),
         'pmt': ('opflashsumpe_table', (('flash', 'flash_id', '<i4'), ('channel', 'pmt_channel', '<i4'), ('pe', 'sumpe', '<f4')))}


def h64(text):
    """first 8 bytes of SHA-256 of an ASCII text, big-endian"""
    return struct.unpack('>Q', hashlib.sha256(text.encode('ascii')).digest()[:8])[0]


def split_of_run(run):
    m = h64(f'mbnue-split-v1|{run}') % 20
    return 0 if m < 9 else 1 if m < 12 else 2


def key_of(run, subrun, event): return h64(f'mbnue-key-v1|{run}|{subrun}|{event}')
def group_of(run, subrun): return h64(f'mbnue-group-v1|{run}|{subrun}') % 100


def ids(h):
    e = h['event_table/event_id'][:].astype('i8')
    return np.array([key_of(*x) for x in e.tolist()], 'u8'), np.array([split_of_run(x) for x in e[:, 0].tolist()], 'i8'), np.array([group_of(*x) for x in e[:, :2].tolist()], 'i8')


def source(f, where):
    if where == 'zenodo':
        from remote import Remote
        return Remote(FILES['url'].format(**f))
    p = os.path.join(where, f['name'])
    if not os.path.exists(p): raise SystemExit(f'{p} is missing')
    if os.path.getsize(p) != f['size']: raise SystemExit(f'{p}: size differs from files.json; download it again')
    return p


def seqcnt(h, table, n):
    """number of rows of a table for each event; rows of one event are consecutive and events come in order"""
    s = h[table + '/event_id.seq_cnt'][:]
    if len(s) and (np.diff(s[:, 0]) <= 0).any(): raise SystemExit(f'{table}: events are not in order')
    c = np.zeros(n, 'i8'); c[s[:, 0]] = s[:, 1]; return c


def chosen(a): return [f for f in FILES['files'] if not a.files or any(t in f['name'] for t in a.files)]


# ---------------------------------------------------------------- truth
def in_fv(v):
    v = v.astype('f8'); return (v[:, 0] > 3) & (v[:, 0] < 253.35) & (abs(v[:, 1]) < 113.5) & (v[:, 2] > 3) & (v[:, 2] < 1033.8)


def truth_rows(h, sample):
    key, split, group = ids(h); n = len(key); g = lambda k: h['event_table/' + k][:]
    cc = g('is_cc').ravel() == 1; pdg = abs(g('nu_pdg').ravel()); fv = in_fv(g('nu_vtx')); E = g('nu_energy').ravel().astype('f8')
    if not (np.isfinite(E).all() and (E > 0).all()): raise SystemExit('a true neutrino energy is not positive')
    ebin = np.minimum(np.floor(20 * E), 80).astype('i8')                               # 50 MeV bins; 80 = from 4 GeV
    sig = cc & (pdg == 12) & fv; dep = seqcnt(h, 'edep_table', n)
    c = seqcnt(h, 'opflash_table', n); pe = np.zeros(n); np.maximum.at(pe, np.repeat(np.arange(n), c), h['opflash_table/totalpe'][:].ravel().astype('f8'))
    if sample == 'nue': kind = np.where(sig, 1, 3)
    else: kind = np.where(sig, 2, 0)
    cosmic = ((sample == 'inclusive') & (dep == 0) & (pe > 50)).astype('i8')
    cat = np.select([kind != 0, dep == 0, ~fv, ~cc, pdg == 14], [0, 1, 2, 3, 4], 5)      # reporting only
    return np.c_[key.astype('O'), split, kind, cosmic, group, ebin, cat]


def cmd_truth(a):
    os.makedirs(f'{a.work}/truth', exist_ok=True); todo = chosen(a)
    for f in todo:
        out = f'{a.work}/truth/{f["name"][:-3]}.csv'
        if os.path.exists(out): continue
        with h5py.File(source(f, a.source), 'r') as h: rows = truth_rows(h, f['sample'])
        with open(out + '.tmp', 'w') as o:
            for r in rows: o.write('%016x,%d,%d,%d,%d,%d,%d\n' % tuple(r))
        os.replace(out + '.tmp', out); print(f['name'], len(rows), 'events', flush=True)
    have = [f for f in FILES['files'] if os.path.exists(f'{a.work}/truth/{f["name"][:-3]}.csv')]
    lines = sorted(l for f in have for l in open(f'{a.work}/truth/{f["name"][:-3]}.csv'))
    keys = [l[:16] for l in lines]
    if len(set(keys)) != len(keys): raise SystemExit('two events have the same key')
    text = 'key,split,kind,cosmic,group,ebin,category\n' + ''.join(lines); open(f'{a.work}/truth.csv', 'w').write(text)
    sha = hashlib.sha256(text.encode()).hexdigest(); print(len(lines), 'events; SHA-256 of truth.csv', sha)
    ref = f'{HERE}/reference/reference.json'
    if len(have) < len(FILES['files']): print(f'partial: {len(have)} of {len(FILES["files"])} files; no level can be given')
    elif os.path.exists(ref):
        ok = json.load(open(ref))['truth_sha256'] == sha; print('truth table', 'matches the published one' if ok else 'DIFFERS from the published one')
        if not ok: raise SystemExit(1)


# ---------------------------------------------------------------- solver input
class Column:
    """one (n,1) column, read chunk by chunk with merged byte ranges"""
    def __init__(self, h, name, read):
        d = h[name]; assert d.chunks == (CHUNK, 1) and not d.shuffle and d.compression in ('gzip', None), name
        self.n, self.dt, self.read, self.gz = d.shape[0], d.dtype, read, d.compression == 'gzip'
        self.info = [d.id.get_chunk_info_by_coord((i * CHUNK, 0)) for i in range((self.n + CHUNK - 1) // CHUNK)]

    def rows(self, a, b):
        i0, i1 = a // CHUNK, (b + CHUNK - 1) // CHUNK; got, k = [], i0
        while k < i1:
            j = k
            while j + 1 < i1 and j - k < 31 and 0 <= self.info[j + 1].byte_offset - (self.info[j].byte_offset + self.info[j].size) < 200000: j += 1
            o = self.info[k].byte_offset; buf = self.read(o, self.info[j].byte_offset + self.info[j].size)
            for m in range(k, j + 1):
                c = buf[self.info[m].byte_offset - o:][:self.info[m].size]
                got.append(np.frombuffer(zlib.decompress(c) if self.gz and self.info[m].filter_mask == 0 else c, self.dt))
            k = j + 1
        return np.concatenate(got)[a - i0 * CHUNK:b - i0 * CHUNK] if got else np.zeros(0, self.dt)


def exact(x, dt, name):
    y = x.astype(dt)
    if not np.array_equal(y.astype(x.dtype), x): raise SystemExit(f'{name}: a value does not fit the type {dt}')
    return y


def offsets(c): return np.r_[0, np.cumsum(c)].astype('<i8')


def pack(x): return zlib.compress(x.view('u1').reshape(len(x), -1).T.tobytes(), 1)                       # byte planes, as the HDF5 shuffle filter
def unpack(b, n, dt): return np.frombuffer(zlib.decompress(b), 'u1').reshape(np.dtype(dt).itemsize, n).T.copy().view(dt).ravel()


def cmd_inputs(a):
    """for each public file, split and shard: events sorted by key, hits of an event sorted by (plane, wire, time, integral, rms, slice, pfp)"""
    from remote import Remote
    if complete(a.out): print(f'{a.out} is complete already; nothing to do'); return
    for f in chosen(a):
        base = f['name'][:-3]; done = f'{a.work}/parts/{base}/done'
        if os.path.exists(done): continue
        shutil.rmtree(f'{a.work}/parts/{base}', ignore_errors=True); os.makedirs(f'{a.work}/parts/{base}'); src = source(f, a.source)
        if isinstance(src, Remote): read = src.get
        else: fd = os.open(src, os.O_RDONLY); read = lambda x, y, fd=fd: os.pread(fd, y - x, x)
        with h5py.File(src, 'r') as h:
            key, split, _ = ids(h); n = len(key); nh = seqcnt(h, 'hit_table', n); st = offsets(nh)
            if not np.array_equal(nh, seqcnt(h, 'pandoraHit_table', n)): raise SystemExit('hit tables do not agree')
            tab = {}
            for t, (name, cols) in TABLE.items():
                c = seqcnt(h, name, n); tab[t] = (offsets(c), {k: h[f'{name}/{s}'][:].reshape((-1, 3) if k in ('vtx', 'vtx_wire') else (-1,)).astype(d) for k, s, d in cols})
            C = {k: Column(h, s, read) for k, s, _ in HIT}; bucket = split * SHARDS + (key >> np.uint64(60)).astype('i8'); ahead = 4 if isinstance(src, Remote) else 1; ex = ThreadPoolExecutor(7 * ahead)
            blocks = [open(f'{a.work}/parts/{base}/{b}.tmp', 'wb') for b in range(3 * SHARDS)]; toc = [[] for _ in blocks]
            plan = [0]                                                                  # batches of about 8 million hits, spread over 48 scratch files
            while plan[-1] < n: plan.append(max(plan[-1] + 1, int(np.searchsorted(st, st[plan[-1]] + 8_000_000, 'right')) - 1))
            jobs = []
            for i, (e0, e1) in enumerate(zip(plan, plan[1:])):
                r0, r1 = int(st[e0]), int(st[e1])
                while len(jobs) < min(i + ahead, len(plan) - 1): x, y = int(st[plan[len(jobs)]]), int(st[plan[len(jobs) + 1]]); jobs.append([ex.submit(C[k].rows, x, y) for k, _, _ in HIT])
                d = {k: exact(v.result(), t, k) for (k, _, t), v in zip(HIT, jobs[i])}; jobs[i] = None; ev = np.repeat(np.arange(e0, e1), nh[e0:e1])
                o = np.lexsort([d[k] for k in ('pfp', 'slice', 'rms', 'integral', 'time', 'wire', 'plane')] + [ev])
                for b in np.unique(bucket[e0:e1]):
                    m = o[bucket[ev[o]] == b]; p = [pack(d[k][m]) for k, _, _ in HIT]; toc[b].append((e0, e1, len(m), [len(x) for x in p])); blocks[b].write(b''.join(p))
                print(f'\r{f["name"]} {e1}/{n} events', end='', flush=True)
        ex.shutdown()
        for b, bf in enumerate(blocks):
            bf.close(); scratch = bf.name; parts = {k: [np.zeros(0, d)] for k, _, d in HIT}; seen = []
            with open(scratch, 'rb') as r:
                for x0, x1, m, sizes in toc[b]:
                    seen.append(np.arange(x0, x1)[bucket[x0:x1] == b])
                    for (k, _, d), z in zip(HIT, sizes): parts[k].append(unpack(r.read(z), m, d))
            seen = np.concatenate(seen) if seen else np.zeros(0, 'i8'); o = seen[np.argsort(key[seen])]; at = np.zeros(n + 1, 'i8'); at[seen] = offsets(nh[seen])[:-1]
            with h5py.File(f'{a.work}/parts/{base}/{SPLITS[b // SHARDS]}.{b % SHARDS:x}.h5', 'w') as w:
                w['key'] = key[o].astype('<u8'); off = offsets(nh[o]); w['hit_offset'] = off; idx = np.repeat(at[o] - off[:-1], nh[o]) + np.arange(off[-1])
                for k in parts: put(w, 'hit/' + k, np.concatenate(parts[k])[idx], 1)
                for t, (to, cols) in tab.items():
                    c = np.diff(to)[o]; q = offsets(c); idx = np.repeat(to[:-1][o] - q[:-1], c) + np.arange(q[-1]); w[f'{t}_offset'] = q
                    for k, v in cols.items(): put(w, f'{t}/{k}', v[idx], 1)
            os.remove(scratch)
        open(done, 'w').write('ok'); print(' done', flush=True)


def put(w, name, v, level):
    if len(v): w.create_dataset(name, data=v, compression='gzip', compression_opts=level, shuffle=True, chunks=(min(len(v), CHUNK),) + v.shape[1:])
    else: w.create_dataset(name, data=v)


def value_hash(w):
    """SHA-256 over the values: every dataset in alphabetical order of its path, as name, a zero byte and the little-endian values"""
    names = []; w.visititems(lambda n, o: names.append(n) if hasattr(o, 'shape') else None); s = hashlib.sha256()
    for n in sorted(names):
        s.update(n.encode() + b'\0'); d = w[n]
        for i in range(0, len(d), 1 << 22): s.update(np.ascontiguousarray(d[i:i + (1 << 22)]).tobytes())
    return s.hexdigest()


class Writer:
    """appends to one dataset in whole chunks, so that memory stays small"""
    def __init__(self, w, name, like, n):
        shape = (n,) + like.shape[1:]; self.at, self.buf, self.held = 0, [], 0
        self.d = w.create_dataset(name, shape, like.dtype, compression='gzip', compression_opts=4, shuffle=True, chunks=(min(n, CHUNK),) + shape[1:]) if n else w.create_dataset(name, shape, like.dtype)

    def add(self, x, last=False):
        self.buf.append(x); self.held += len(x)
        if last or self.held >= 16 * CHUNK:
            x = np.concatenate(self.buf); m = len(x) if last else len(x) // CHUNK * CHUNK
            if m: self.d[self.at:self.at + m] = x[:m]
            self.at += m; self.buf, self.held = [x[m:]], len(x) - m


def complete(out):
    """true if a merge of all public files has been finished here; an index of partial data does not count"""
    return os.path.exists(f'{out}/index.json') and not json.load(open(f'{out}/index.json'))['partial']


def cmd_merge(a):
    """the parts are sorted by key, so blocks of keys are merged one after the other; needs little memory"""
    names = [f['name'][:-3] for f in FILES['files']]; have = [b for b in names if os.path.exists(f'{a.work}/parts/{b}/done')]
    def clean(): [shutil.rmtree(f'{a.work}/parts/{b}', ignore_errors=True) for b in names]           # with the marks "done"
    if complete(a.out):
        if a.delete_parts: clean()
        print('this input is complete already'); return
    if not have: raise SystemExit('run "inputs" first')
    if a.delete_parts and len(have) < len(names): raise SystemExit(f'only {len(have)} of {len(names)} files are prepared, so no part is deleted and nothing is merged. Run "inputs" again until all files are done. Missing: ' + ' '.join(b for b in names if b not in have))
    if os.path.exists(f'{a.out}/index.json'): os.remove(f'{a.out}/index.json')                       # partial data: merge again
    index = {'partial': len(have) < len(FILES['files']), 'files': len(have), 'shards': {}}
    for s in SPLITS:
        os.makedirs(f'{a.out}/{s}', exist_ok=True)
        for x in range(SHARDS):
            fn = f'{a.out}/{s}/{x:x}.h5'; note = fn + '.json'                                       # the note makes an interrupted merge go on after the last finished shard
            if not (os.path.exists(note) and json.load(open(note))['from'] == have):                    # a shard made from fewer files is made again
                lost = [b for b in have if not os.path.exists(f'{a.work}/parts/{b}/{s}.{x:x}.h5')]
                if lost: [os.remove(f'{a.work}/parts/{b}/done') for b in lost]; raise SystemExit('parts are missing; run "inputs" again, it makes these files anew: ' + ' '.join(lost))
                P = [h5py.File(f'{a.work}/parts/{b}/{s}.{x:x}.h5', 'r') for b in have]; K = [p['key'][:] for p in P]; key = np.sort(np.concatenate(K))
                with h5py.File(fn + '.tmp', 'w', rdcc_nbytes=1 << 26) as w:
                    w['key'] = key
                    for t in ('hit', *TABLE):
                        off = [p[f'{t}_offset'][:] for p in P]; cnt = np.concatenate([np.diff(o) for o in off])[np.argsort(np.concatenate(K))]; w[f'{t}_offset'] = offsets(cnt); out = {k: Writer(w, f'{t}/{k}', P[0][f'{t}/{k}'], int(cnt.sum())) for k in P[0][t]}
                        for i in range(0, max(len(key), 1), 512):                                       # 512 events at a time
                            if not len(key): break
                            last = key[min(i + 512, len(key)) - 1]; r = [(np.searchsorted(k, key[i]), np.searchsorted(k, last, 'right')) for k in K]
                            c = np.concatenate([np.diff(o[u:v + 1]) for o, (u, v) in zip(off, r)]); o = np.argsort(np.concatenate([k[u:v] for k, (u, v) in zip(K, r)])); q = offsets(c[o]); idx = np.repeat(offsets(c)[:-1][o] - q[:-1], c[o]) + np.arange(q[-1])
                            for k in out: out[k].add(np.concatenate([p[f'{t}/{k}'][oo[u]:oo[v]] for p, oo, (u, v) in zip(P, off, r)])[idx], i + 512 >= len(key))
                    v = {'events': len(key), 'values_sha256': value_hash(w), 'from': have}
                for p in P: p.close()
                os.replace(fn + '.tmp', fn); json.dump(v, open(note + '.tmp', 'w')); os.replace(note + '.tmp', note); print(fn, len(key), 'events', flush=True)
            index['shards'][f'{s}/{x:x}.h5'] = {k: v for k, v in json.load(open(note)).items() if k != 'from'}
            if a.delete_parts: [os.remove(q) for b in have if os.path.exists(q := f'{a.work}/parts/{b}/{s}.{x:x}.h5')]
    json.dump(index, open(f'{a.out}/index.json', 'w'), indent=1); [os.remove(f'{a.out}/{s}/{x:x}.h5.json') for s in SPLITS for x in range(SHARDS)]
    if a.delete_parts: clean()
    print('partial data: pipeline test only' if index['partial'] else 'all files merged')


def cmd_labels(a):
    """labels for the solver: training and validation events only. Nothing about test events is written."""
    os.makedirs(a.out, exist_ok=True); n = 0
    with open(f'{a.out}/labels.csv', 'w') as o:
        o.write('key,split,kind,cosmic,group,ebin,category\n')
        for r in csv.reader(open(f'{a.work}/truth.csv')):
            if r[1] in ('0', '1'): o.write(','.join(r) + '\n'); n += 1
    print(n, 'labels of training and validation events')


def cmd_download(a):
    from remote import Remote
    os.makedirs(a.source, exist_ok=True)
    for f in chosen(a):
        p = os.path.join(a.source, f['name']); have = os.path.getsize(p) if os.path.exists(p) else 0
        if have > f['size']: raise SystemExit(f'{p} is longer than the public file; delete it')
        if have < f['size']:
            r = Remote(FILES['url'].format(**f))
            if r.size != f['size']: raise SystemExit(f'{f["name"]}: the public file has changed')
            with open(p, 'ab') as o:
                while have < f['size']: b = r.get(have, min(have + (1 << 26), f['size']), 1 << 26); o.write(b); have += len(b); print(f'\r{f["name"]} {have / 1e9:.2f} of {f["size"] / 1e9:.2f} GB', end='', flush=True)
            print()
    cmd_verify(a)


def cmd_verify(a):
    bad = 0
    for f in chosen(a):
        p = os.path.join(a.source, f['name']); m = hashlib.md5()
        if os.path.exists(p):
            with open(p, 'rb') as x:
                while b := x.read(1 << 24): m.update(b)
        ok = os.path.exists(p) and m.hexdigest() == f['md5']; bad += not ok; print(f['name'], 'ok' if ok else 'MISSING OR DAMAGED', flush=True)
    raise SystemExit(bad > 0)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument('step', choices=['truth', 'inputs', 'merge', 'labels', 'download', 'verify'])
    p.add_argument('--source', default='zenodo'); p.add_argument('--work', default='work'); p.add_argument('--out', default='inputs'); p.add_argument('--files', action='append')
    p.add_argument('--delete-parts', action='store_true', help='merge: delete each part after use, to save disk space; refused while files are missing'); a = p.parse_args()
    globals()['cmd_' + a.step](a)
