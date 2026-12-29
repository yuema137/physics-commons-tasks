"""Read-only file object over HTTPS byte ranges, for the public Zenodo files. Used by prepare.py when --source is 'zenodo'."""
import io, threading, time, urllib.request

AGENT = {'User-Agent': 'python-client'}


class Remote(io.RawIOBase):
    def __init__(self, url, block=1 << 20):
        self.url, self.pos, self.cache, self.block, self.read_bytes, self.lock = url, 0, {}, block, 0, threading.Lock()
        for k in range(12):
            try:
                with self._open(0, 1) as r:
                    self.size = int(r.headers['Content-Range'].split('/')[1])
                return
            except Exception as e:
                last = e; time.sleep(min(10 * (k + 1), 60))
        raise OSError(f'cannot open {url}: {last}')

    def _open(self, a, b, timeout=60):
        return urllib.request.urlopen(urllib.request.Request(self.url, headers={'Range': f'bytes={a}-{b - 1}', **AGENT}), timeout=timeout)

    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos

    def seek(self, o, w=0):
        self.pos = o if w == 0 else (self.pos + o if w == 1 else self.size + o); return self.pos

    def get(self, a, b, piece=1 << 23):
        """bytes a..b-1; every answer must be a partial answer of the expected range; dead connections are cut after 90 s"""
        out, fails = bytearray(), 0
        while a + len(out) < b:
            x = a + len(out); y = min(x + piece, b); got = b''
            try:
                with self._open(x, y, 30) as r:
                    if r.status != 206 or not r.headers['Content-Range'].startswith(f'bytes {x}-'): raise OSError('no range')
                    t, buf = time.time(), []
                    try:
                        while time.time() - t < 90:
                            c = r.read1(1 << 18)
                            if not c: break
                            buf.append(c)
                    except Exception: pass
                    got = b''.join(buf)[:y - x]
            except Exception: pass
            if got: out += got; fails = 0
            else:
                fails += 1
                if fails > 15: raise OSError('download failed')
                time.sleep(min(5 * fails, 60))
        with self.lock: self.read_bytes += b - a
        return bytes(out)

    def readinto(self, b):
        n = min(len(b), self.size - self.pos)
        if n <= 0: return 0
        if n > self.block: d = self.get(self.pos, self.pos + n)
        else:
            i, o, d = self.pos // self.block, self.pos % self.block, b''
            while len(d) < o + n:
                if i not in self.cache: self.cache[i] = self.get(i * self.block, min((i + 1) * self.block, self.size))
                d += self.cache[i]; i += 1
            d = d[o:o + n]
        b[:n] = d; self.pos += n; return n
