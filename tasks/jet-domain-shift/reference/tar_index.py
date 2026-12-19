"""List the members of a remote (uncompressed) JetClass tar archive using HTTP range requests.

Zenodo serves the JetClass tarballs with byte-range support, so individual ROOT files can be fetched
without downloading the whole 30 GB archive. This script only reads 512-byte tar headers.

Usage: python -I tar_index.py <zenodo file content URL> <out.json>
"""
import json
import sys
import urllib.request


def get_range(url, start, length):
    import time
    import urllib.error
    for attempt in range(8):
        try:
            return _get_range(url, start, length)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(10 * (attempt + 1))
    raise RuntimeError("rate limited")


def _get_range(url, start, length):
    req = urllib.request.Request(url, headers={"Range": f"bytes={start}-{start + length - 1}",
                                               "User-Agent": "data-track-pilot"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main(url, out):
    off = 0
    members = []
    while True:
        h = get_range(url, off, 512)
        if len(h) < 512 or h == b"\0" * 512:
            break
        name = h[0:100].rstrip(b"\0").decode()
        prefix = h[345:500].rstrip(b"\0").decode() if h[257:262] == b"ustar" else ""
        size_field = h[124:136]
        if size_field[0] & 0x80:  # base-256 encoding
            size = int.from_bytes(size_field[1:], "big")
        else:
            size = int(size_field.rstrip(b"\0 ").decode() or "0", 8)
        typ = h[156:157]
        full = (prefix + "/" + name) if prefix and h[257:263] == b"ustar\0" else name
        members.append({"name": full, "type": typ.decode(errors="replace"), "data_offset": off + 512, "bytes": size})
        off += 512 + ((size + 511) // 512) * 512
        print(full, size, file=sys.stderr)
    json.dump(members, open(out, "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
