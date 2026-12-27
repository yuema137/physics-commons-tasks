"""Download the input files of the task and check size and Adler-32.  python download.py --out raw [--jobs 8]
Only the Python standard library is used. A repeated command keeps finished files and resumes the others."""
import argparse, concurrent.futures as cf, hashlib, json, os, sys, time, urllib.request, zlib
HERE = os.path.dirname(os.path.abspath(__file__))


def digest(path):
    a, h = 1, hashlib.sha256()
    with open(path, 'rb') as f:
        while c := f.read(1 << 20):
            a = zlib.adler32(c, a); h.update(c)
    return f'{a & 0xffffffff:08x}', h.hexdigest()


def fetch(base, rec, out, tries=8):
    dst = os.path.join(out, rec['path']); part = dst + '.part'
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(dst) and os.path.getsize(dst) == rec['size']:
        a, h = digest(dst)
        if a == rec['adler32']: return rec['path'], h
    err = None
    for k in range(tries):
        try:
            have = os.path.getsize(part) if os.path.exists(part) else 0
            if have > rec['size']: os.remove(part); have = 0
            if have < rec['size']:
                q = urllib.request.Request(base + rec['path'], headers={'User-Agent': 'research-client/1.0'})
                if have: q.add_header('Range', f'bytes={have}-')
                with urllib.request.urlopen(q, timeout=120) as r, open(part, 'ab' if have and r.status == 206 else 'wb') as f:
                    while c := r.read(1 << 18): f.write(c)
            if os.path.getsize(part) == rec['size']:
                a, h = digest(part)
                if a == rec['adler32']: os.replace(part, dst); return rec['path'], h
                os.remove(part); err = 'wrong Adler-32'
        except Exception as e: err = repr(e)
        time.sleep(min(60, 2 ** k))
    raise RuntimeError(f"{rec['path']}: {err}")


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--out', required=True); p.add_argument('--jobs', type=int, default=8); a = p.parse_args()
    m = json.load(open(os.path.join(HERE, 'files.json'))); bad = 0
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        fut = [ex.submit(fetch, m['base_url'], r, a.out) for r in m['files']]
        for i, f in enumerate(cf.as_completed(fut), 1):
            try: print(f'{i}/{len(fut)}', f.result()[0], flush=True)
            except Exception as e: bad += 1; print('FAILED', e, flush=True)
    print('download complete, checksums match' if not bad else f'{bad} files failed; repeat the command'); sys.exit(bool(bad))
