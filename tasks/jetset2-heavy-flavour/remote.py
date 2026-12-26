"""Read-only file objects over HTTPS or XRootD byte ranges, with retries, for h5py. Memory use is bounded by `cache_blocks`."""
import collections
import concurrent.futures as cf
import os
import socket
import threading
import time
import uuid
import zlib

import numpy as np
import requests

BASE = "https://opendata.cern.ch/eos/opendata/atlas/datascience/ATL-SOFT-PUB-2026-002/"
XROOTD = "root://eospublic.cern.ch:1094//eos/opendata/atlas/datascience/ATL-SOFT-PUB-2026-002/"      # the same files, as listed in the record
COUNTER = {"bytes": 0, "requests": 0}
_lock = threading.Lock()
_local = threading.local()
_open = {}                                                     # open XRootD files of this process


def is_remote(source):
    return source.startswith(("http://", "https://", "root://"))


def source(text):
    """Value of --source: `xrootd`, a URL or a directory."""
    if text == "xrootd":
        return XROOTD
    return text.rstrip("/") + "/" if is_remote(text) else text


def add_options(ap):
    ap.add_argument("--source", type=source, default=BASE, help="directory with the layout of the record, a URL, or `xrootd` for CERN Open Data by XRootD (default: by HTTPS)")
    ap.add_argument("--connections", type=int, help="largest number of simultaneous requests of one process (default: 32)")


def limit(connections):
    """Bound for all later reads. Kept in the environment, so that worker processes have it too."""
    if connections is not None:
        if connections < 1:
            raise SystemExit("--connections must be at least 1")
        os.environ["JS2_CONNECTIONS"] = str(connections)


def workers(n):
    return min(n, int(os.environ.get("JS2_CONNECTIONS", n)))


def temporary(path, ending=""):
    """Name for a file in progress. Containers that share a directory can have equal process ids and host names, so it has a random part."""
    return f"{path}.{socket.gethostname()}-{os.getpid()}-{uuid.uuid4().hex[:12]}.tmp{ending}"


def xrootd_file(url):
    """Open file of this process. The package `xrootd` (requirements-xrootd.txt) is needed only here."""
    os.environ.setdefault("XRD_REQUESTTIMEOUT", "120")
    os.environ.setdefault("XRD_STREAMTIMEOUT", "60")
    try:
        from XRootD import client
    except ImportError:
        raise SystemExit("reading by XRootD needs one more package: pip install -r requirements-xrootd.txt") from None
    key = os.getpid(), url
    with _lock:
        if key not in _open:
            for old in list(_open)[:-3]:                       # keep few files open
                del _open[old]
            f = client.File()
            status, _ = f.open(url)
            if not status.ok:
                raise OSError(f"open: {status.message}")
            _open[key] = f
        return _open[key]


def read_xrootd(url, start, end):
    try:
        status, data = xrootd_file(url).read(start, end - start)
        if not status.ok:
            raise OSError(status.message)
        return bytes(data)
    except OSError:
        with _lock:
            _open.pop((os.getpid(), url), None)                # the next attempt opens the file again
        raise


def read_https(url, start, end):
    if not hasattr(_local, "s"):
        _local.s = requests.Session()
    r = _local.s.get(url, headers={"Range": f"bytes={start}-{end - 1}"}, timeout=60)
    if r.status_code != 206:
        raise OSError(f"HTTP {r.status_code}, {len(r.content)} bytes instead of {end - start}")
    return r.content


def size_of(url, tries=8):
    """Size of a remote file in bytes."""
    if not url.startswith("root://"):
        r = requests.head(url, allow_redirects=True, timeout=60)
        r.raise_for_status()
        return int(r.headers["Content-Length"])
    for k in range(tries):
        try:
            status, info = xrootd_file(url).stat()
            if not status.ok:
                raise OSError(status.message)
            return int(info.size)
        except OSError as e:
            err = e
            with _lock:
                _open.pop((os.getpid(), url), None)
            time.sleep(min(2 ** k, 30))
    raise OSError(f"could not open {url}: {err}")


def fetch(url, start, end, tries=8):
    """Bytes [start, end) of url. The same checks for both ways of reading: the length here, the checksum of every compressed chunk when it is unpacked."""
    err, read = None, read_xrootd if url.startswith("root://") else read_https
    for k in range(tries):
        try:
            data = read(url, start, end)
            if len(data) != end - start:
                raise OSError(f"{len(data)} bytes instead of {end - start}")
            with _lock:
                COUNTER["bytes"] += end - start
                COUNTER["requests"] += 1
            return data
        except (requests.RequestException, OSError) as e:
            err = e
            time.sleep(min(2 ** k, 30))
    raise OSError(f"could not read {url}: {err}")


class HttpFile:
    """Seekable file. Reads go through aligned blocks; `prefetch` loads known byte ranges in parallel."""

    def __init__(self, url, block=1 << 18, cache_blocks=2048, threads=8):
        self.url, self.block, self.cap, self.threads = url, block, cache_blocks, threads
        self.pos, self.cache = 0, collections.OrderedDict()
        self.size = size_of(url)

    def _load(self, idx):
        miss = [i for i in dict.fromkeys(idx) if i not in self.cache]
        if miss:
            runs = [[miss[0], miss[0]]]                      # join neighbours, at most 8 MB per request
            for i in miss[1:]:
                if i == runs[-1][1] + 1 and (i - runs[-1][0]) * self.block < 1 << 23:
                    runs[-1][1] = i
                else:
                    runs.append([i, i])

            def one(ab):
                a, b = ab
                return a, fetch(self.url, a * self.block, min((b + 1) * self.block, self.size))
            if len(runs) == 1:
                got = [one(runs[0])]
            else:
                with cf.ThreadPoolExecutor(workers(self.threads)) as ex:
                    got = list(ex.map(one, runs))
            for a, data in got:
                for k in range(0, len(data), self.block):
                    self.cache[a + k // self.block] = data[k:k + self.block]

    def _trim(self):
        while len(self.cache) > self.cap:
            self.cache.popitem(last=False)

    def prefetch(self, ranges):
        idx = set()
        for off, n in ranges:
            idx.update(range(off // self.block, (off + n - 1) // self.block + 1))
        self._trim()
        self._load(sorted(idx))

    def seek(self, off, whence=0):
        self.pos = off if whence == 0 else self.pos + off if whence == 1 else self.size + off
        return self.pos

    def tell(self):
        return self.pos

    def read(self, n=-1):
        n = self.size - self.pos if n < 0 else min(n, self.size - self.pos)
        if n <= 0:
            return b""
        a, e = self.pos, self.pos + n
        first, last = a // self.block, (e - 1) // self.block
        self._load(range(first, last + 1))
        out = b"".join(self.cache[i] for i in range(first, last + 1))
        self.pos = e
        out = out[a - first * self.block: e - first * self.block]
        self._trim()
        return out

    def readinto(self, buf):
        d = self.read(len(buf))
        buf[: len(d)] = d
        return len(d)

    def flush(self):
        pass


class ChunkedDataset:
    """Fast parallel reader for a gzip-compressed HDF5 dataset (version-1 B-tree index), remote or local.

    h5py visits one index node at a time, which is very slow over the network because the files use chunks of 64 to 100 rows.
    This class reads the index level by level and the chunks in parallel."""

    def __init__(self, src, dset, threads=32):
        import h5py
        self.src, self.threads = src, threads                 # src: HttpFile or a local path
        self.shape, self.dtype, self.chunks = dset.shape, dset.dtype, dset.chunks
        if dset.compression != "gzip" or dset.shuffle or dset.fletcher32:
            raise ValueError("unexpected filters")
        # get_objinfo reads only the object header; h5o.get_info would walk the whole chunk index
        low, high = h5py.h5g.get_objinfo(dset.file.id, dset.name.encode()).objno
        self.root = self._layout(low | high << 32)
        self.nd = len(self.shape)
        self.ksize = 8 + 8 * (self.nd + 1)

    def raw(self, ranges):
        """Bytes of (offset, length) pairs. Close neighbours share a request."""
        order = sorted(range(len(ranges)), key=lambda i: ranges[i])
        runs = []
        for i in order:
            a, n = ranges[i]
            if runs and a - runs[-1][1] < 1 << 15 and a + n - runs[-1][0] < 1 << 22:
                runs[-1][1] = max(runs[-1][1], a + n)
                runs[-1][2].append(i)
            else:
                runs.append([a, a + n, [i]])
        out = [None] * len(ranges)

        def one(r):
            if isinstance(self.src, HttpFile):
                buf = fetch(self.src.url, r[0], min(r[1], self.src.size))
            else:
                with open(self.src, "rb") as f:
                    f.seek(r[0])
                    buf = f.read(r[1] - r[0])
            for i in r[2]:
                out[i] = buf[ranges[i][0] - r[0]: ranges[i][0] - r[0] + ranges[i][1]]
        with cf.ThreadPoolExecutor(workers(self.threads)) as ex:
            list(ex.map(one, runs))
        return out

    def _layout(self, addr):
        """Address of the chunk index from the object header (header versions 1 and 2, layout version 3)."""
        u = lambda b, a, n: int.from_bytes(b[a:a + n], "little")
        head = self.raw([(addr, 1 << 14)])[0]
        blocks, v2 = [], head[:4] == b"OHDR"
        if v2:
            flags, p = head[5], 6
            p += (16 if flags & 32 else 0) + (4 if flags & 16 else 0)
            n = 1 << (flags & 3)
            blocks.append((head[p + n:], u(head, p, n)))
            mh = 4 + (2 if flags & 4 else 0)
        else:
            blocks.append((head[16:], u(head, 8, 4)))
            mh = 8
        while blocks:
            b, size = blocks.pop(0)
            if len(b) < size:
                raise ValueError("object header too long")
            p = 0
            while p + mh <= size:
                typ, n = (b[p], u(b, p + 1, 2)) if v2 else (u(b, p, 2), u(b, p + 2, 2))
                body = b[p + mh:p + mh + n]
                if typ == 8:
                    if body[0] != 3 or body[1] != 2:
                        raise ValueError("unsupported dataset layout")
                    return u(body, 3, 8)
                if typ == 16:
                    a, m = u(body, 0, 8), u(body, 8, 8)
                    c = self.raw([(a, m)])[0]
                    blocks.append((c[4:], m - 8) if v2 else (c, m))
                p += mh + n
        raise ValueError("no layout message")

    def index(self, start, stop):
        """{chunk offsets: (file offset, size)} of all chunks with rows in [start, stop)."""
        nodes, found = [self.root], {}
        size = 24 + 65 * self.ksize + 64 * 8                  # node with the default rank K = 32
        while nodes:
            nxt = []
            for b in self.raw([(a, size) for a in nodes]):
                if b[:4] != b"TREE" or b[4] != 1:
                    raise ValueError("bad index node")
                level, used = b[5], int.from_bytes(b[6:8], "little")
                step = self.ksize + 8
                if 24 + used * step + self.ksize > len(b):
                    raise ValueError("index node larger than expected")
                keys = []
                for i in range(used + 1):
                    k = b[24 + i * step: 24 + i * step + self.ksize]
                    keys.append((int.from_bytes(k[:4], "little"), tuple(int.from_bytes(k[8 + 8 * d:16 + 8 * d], "little") for d in range(self.nd))))
                for i in range(used):
                    child = int.from_bytes(b[24 + i * step + self.ksize: 24 + (i + 1) * step], "little")
                    lo, hi = keys[i][1][0], keys[i + 1][1][0]
                    if level:
                        if lo < stop and hi + self.chunks[0] > start:
                            nxt.append(child)
                    elif lo < stop and lo + self.chunks[0] > start:
                        found[keys[i][1]] = (child, keys[i][0])
            nodes = nxt
        return found

    def read(self, start, stop, fields=None):
        stop = min(stop, self.shape[0])
        idx = self.index(start, stop)
        dt = self.dtype if fields is None else np.dtype([(n, self.dtype[n]) for n in fields])
        out = np.zeros((stop - start,) + self.shape[1:], dt)
        keys, done = list(idx), 0

        def put(kv):
            k, buf = kv
            a = np.frombuffer(zlib.decompress(buf), self.dtype).reshape(self.chunks)
            src, dst = [], []
            for d, (o, c) in enumerate(zip(k, self.chunks)):
                lo, hi = (max(o, start), min(o + c, stop)) if d == 0 else (o, min(o + c, self.shape[d]))
                src.append(slice(lo - o, hi - o))
                dst.append(slice(lo - (start if d == 0 else 0), hi - (start if d == 0 else 0)))
            a = a[tuple(src)]
            if fields is None:
                out[tuple(dst)] = a
            else:
                for n in fields:
                    out[n][tuple(dst)] = a[n]
            return a.size
        for i in range(0, len(keys), 1 << 13):
            part = keys[i:i + (1 << 13)]
            for k, buf in zip(part, self.raw([idx[k] for k in part])):
                done += put((k, buf))
        if done != out.size:
            raise ValueError(f"read {done} instead of {out.size} entries")
        return out


def part(items, text):
    """Share I of N of a list, for text = "I/N" with I from 1 to N; contiguous, so that a machine opens few files. None: everything."""
    if text is None:
        return items
    try:
        i, n = map(int, text.split("/"))
    except ValueError:
        i, n = 0, 0
    if not 1 <= i <= n:
        raise SystemExit("--part must be I/N with I from 1 to N, for example 2/8")
    return items[len(items) * (i - 1) // n:len(items) * i // n]


def open_file(source, name, size=None):
    """source: a directory with the released layout, or a URL that ends with '/'. size: expected bytes of a remote file. Returns (h5py.File, reader(dset name))."""
    import h5py
    if is_remote(source):
        src = HttpFile(source + name)
        if size is not None and src.size != size:
            raise SystemExit(f"{name}: {src.size} bytes, expected {size}")
        f = h5py.File(src, "r")
    else:
        src = f"{source.rstrip('/')}/{name}"
        if not os.path.isfile(src):
            raise SystemExit(f"{src} does not exist. The directory given with --source needs the layout of the record: train/<file> and test/<process>/<file>")
        f = h5py.File(src, "r")

    def reader(dset):
        try:
            return ChunkedDataset(src, f[dset]).read
        except ValueError:                                     # other layouts (for example sample files): plain h5py
            def slow(start, stop, fields=None):
                return f[dset][start:stop] if fields is None else f[dset].fields(fields)[start:stop]
            return slow
    return f, reader
