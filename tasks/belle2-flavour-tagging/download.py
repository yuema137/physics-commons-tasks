"""Download the public FlavorClass files from Zenodo (record 19632131, CC BY 4.0).

  python download.py --sample     about 0.25 GB: the last row group of each file, written to data/sample/
  python download.py              all three files, 11.6 GB, to data/full/
  python download.py --only test  one file (test, validation or training)

An interrupted download continues when the command is run again. Full files are checked against their MD5 and SHA-256; sample
files against a SHA-256 of their values. The sample has the file names of the full data, so all other programs accept it.
"""
import argparse
import hashlib
import io
import os
import shutil
import sys
import time
import urllib.error
import urllib.request

URL = "https://zenodo.org/api/records/19632131/files/{}/content"
# name: bytes, MD5 (from Zenodo), SHA-256 (ours), rows of the last row group, SHA-256 of its values
FILES = {
    "TFlaT_test_samples.parquet": (982118185, "a3f5861c37a5192e61d60264a88346bf",
                                   "4cc663c5c9db1380450587b3b77eb3d5bbc4d55dd5f8d1534cf46ede5220f36a", 78400, "b332cf75f58f19dcb9762cfe81611e8fdec4b2c5019088381322e7badb404aec"),
    "TFlaT_validation_samples.parquet": (982550473, "db8bdd1ec40b8d17256e581c053dd57d", "97e978e22fa8098b60f8ed7b0b8e764d97887aa36dbb0aa89ee3fd4e67622e2a", 78401, "b80ffde85a5201959442df9cf3c9be33b686ae36cb3c213de80894e2fa4fa782"),
    "TFlaT_training_samples.parquet": (9621846497, "4664d637946cdc7d39292d22f82db405", "208d36a75f515a6e9c1a3b864b0fa5b0bcbdc79813c00e27984ce2099898e1bf", 67199, "f493f01d80868bd8faeceddc6fd11c956739f16530c8e8fb78dad8409259af8f"),
}
PIECE = 8 << 20


def request(name, first, last):
    r = urllib.request.Request(URL.format(name), headers={"Range": f"bytes={first}-{last}", "User-Agent": "python-urllib"})
    return urllib.request.urlopen(r, timeout=60)


def retry(action, what, tries=8):
    for k in range(tries):
        try:
            return action()
        except (OSError, EOFError, urllib.error.URLError, ValueError) as e:
            if k == tries - 1:
                sys.exit(f"{what}: {e}. Run the same command again to continue.")
            time.sleep(min(60, 2 ** k))


def full(name, folder):
    size, md5, sha, _, _ = FILES[name]
    path = os.path.join(folder, name)
    part = path + ".part"
    if not os.path.exists(path):
        have = os.path.getsize(part) if os.path.exists(part) else 0
        free = shutil.disk_usage(folder).free
        if free < size - have + (1 << 30):
            sys.exit(f"{name}: needs {(size - have) / 1e9:.1f} GB plus 1 GB spare, {free / 1e9:.1f} GB free")

        def go():
            have = os.path.getsize(part) if os.path.exists(part) else 0
            if have > size:
                os.remove(part)
                have = 0
            if have == size:
                return
            with request(name, have, size - 1) as r, open(part, "ab") as f:
                if r.status != 206:
                    raise ValueError("the server ignored the range request")
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    f.write(b)
                    have += len(b)
                    if have % (100 << 20) < len(b):
                        print(f"  {name}: {have / 1e9:.1f} of {size / 1e9:.1f} GB", flush=True)
            if have < size:
                raise EOFError("connection closed early")
        retry(go, name, 50)
    m, s = hashlib.md5(), hashlib.sha256()
    source = path if os.path.exists(path) else part
    with open(source, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            m.update(b)
            s.update(b)
    if m.hexdigest() != md5 or s.hexdigest() != sha:
        sys.exit(f"{name}: wrong checksum (MD5 {m.hexdigest()}, SHA-256 {s.hexdigest()}). Delete {source} and run again.")
    if source == part:
        os.replace(part, path)
    print(f"{name}: ok, SHA-256 {s.hexdigest()}")


class Remote(io.RawIOBase):
    """Read-only view of a remote file. Pieces are kept on disk, so that an interrupted run continues."""

    def __init__(self, name, cache):
        self.name, self.size, self.pos, self.cache = name, FILES[name][0], 0, cache
        os.makedirs(cache, exist_ok=True)

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off + (0, self.pos, self.size)[whence]
        return self.pos

    def piece(self, k):
        path = os.path.join(self.cache, f"{self.name}.{k}")
        first, last = k * PIECE, min((k + 1) * PIECE, self.size) - 1
        if not (os.path.exists(path) and os.path.getsize(path) == last - first + 1):
            def go():
                with request(self.name, first, last) as r:
                    if r.status != 206:
                        raise ValueError("the server ignored the range request")
                    b = r.read()
                if len(b) != last - first + 1:
                    raise EOFError("connection closed early")
                with open(path, "wb") as f:
                    f.write(b)
            retry(go, self.name)
            print(f"  {self.name}: bytes {first} to {last}", flush=True)
        with open(path, "rb") as f:
            return f.read()

    def readinto(self, buf):
        n = min(len(buf), self.size - self.pos)
        if n <= 0:
            return 0
        k, off = divmod(self.pos, PIECE)
        b = self.piece(k)[off:off + n]
        buf[:len(b)] = b
        self.pos += len(b)
        return len(b)

    def read(self, n=-1):
        n = self.size - self.pos if n is None or n < 0 else min(n, self.size - self.pos)
        out = bytearray(n)
        view, done = memoryview(out), 0
        while done < n:
            done += self.readinto(view[done:])
        return bytes(out)


def values_sha256(table):
    """SHA-256 over the columns in file order: name in UTF-8, one zero byte, then the values as little-endian 8- or 4-byte words."""
    import numpy as np
    h = hashlib.sha256()
    for c in table.column_names:
        a = table[c].to_numpy()
        h.update(c.encode() + b"\0" + np.ascontiguousarray(a, a.dtype.newbyteorder("<")).tobytes())
    return h.hexdigest()


def sample(name, folder):
    import pyarrow.parquet as pq
    rows, want = FILES[name][3:]
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        cache = os.path.join(folder, "pieces")
        f = pq.ParquetFile(Remote(name, cache))
        pq.write_table(f.read_row_group(f.num_row_groups - 1).replace_schema_metadata(None), path + ".part")
        os.replace(path + ".part", path)
    table = pq.read_table(path)
    got = values_sha256(table)
    if table.num_rows != rows or got != want:
        sys.exit(f"{name}: wrong sample ({table.num_rows} rows, values SHA-256 {got}). Delete {path} and run again.")
    print(f"{name}: sample ok, {rows} rows, values SHA-256 {got}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", action="store_true", help="only the last row group of each file")
    ap.add_argument("--only", choices=["test", "validation", "training"])
    ap.add_argument("--data", default="data", help="data folder (default: data)")
    a = ap.parse_args()
    folder = os.path.join(a.data, "sample" if a.sample else "full")
    os.makedirs(folder, exist_ok=True)
    for name in FILES:
        if a.only is None or a.only in name:
            (sample if a.sample else full)(name, folder)
    if a.sample:
        shutil.rmtree(os.path.join(folder, "pieces"), ignore_errors=True)


if __name__ == "__main__":
    main()
