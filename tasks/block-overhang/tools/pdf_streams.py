"""Dump decompressed content streams of a (untrusted) PDF file. Data only; nothing executed."""
import re, sys, zlib
data = open(sys.argv[1], 'rb').read()
for m in re.finditer(rb'stream\r?\n', data):
    start = m.end()
    end = data.find(b'endstream', start)
    raw = data[start:end]
    try:
        out = zlib.decompress(raw)
    except Exception:
        try:
            out = zlib.decompressobj().decompress(raw)
        except Exception:
            continue
    sys.stdout.write('=== stream at %d, %d bytes\n' % (start, len(out)))
    sys.stdout.write(out.decode('latin-1'))
    sys.stdout.write('\n')
