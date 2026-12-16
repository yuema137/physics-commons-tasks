"""Extract filled rectangles and text labels from P-Z figure PDFs (untrusted data, parsed only)."""
import json, re, sys, zlib

def streams(path):
    data = open(path, 'rb').read()
    for m in re.finditer(rb'stream\r?\n', data):
        start = m.end(); end = data.find(b'endstream', start)
        try:
            yield zlib.decompress(data[start:end]).decode('latin-1')
        except Exception:
            pass

def parse(path):
    rects, texts = [], []
    for s in streams(path):
        if ' re' not in s and 'Tj' not in s:
            continue
        texts += re.findall(r'\(([^)]*)\)\s*Tj', s)
        toks = s.split()
        gray = None
        for i, t in enumerate(toks):
            if t == 'sc' and i >= 1:
                try: gray = float(toks[i-1])
                except ValueError: pass
            if t == 're' and i >= 4 and i + 1 < len(toks) and toks[i+1] == 'f':
                try:
                    x, y, w, h = map(float, toks[i-4:i])
                except ValueError:
                    continue
                rects.append((x, y, w, h, gray))
    return rects, texts

if __name__ == '__main__':
    for p in sys.argv[1:]:
        r, t = parse(p)
        print(p, 'texts=', t, 'nrect=', len(r))
        for x in r: print('   ', x)
