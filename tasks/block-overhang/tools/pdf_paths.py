"""Extract filled closed paths (m/l ... f*) from a figure PDF as bounding boxes. Data only."""
import re, sys, zlib
sys.path.insert(0, __import__('os').path.dirname(__file__))
from pdf_blocks import streams

def boxes(path):
    out = []
    for s in streams(path):
        toks = s.split(); gray = None; pts = []
        for i, t in enumerate(toks):
            if t == 'sc':
                try: gray = float(toks[i-1])
                except ValueError: pass
            elif t in ('m', 'l'):
                try: pts.append((float(toks[i-2]), float(toks[i-1])))
                except ValueError: pass
                if t == 'm': pts = [pts[-1]]
            elif t in ('f*', 'f'):
                if pts:
                    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
                    out.append((min(xs), min(ys), max(xs), max(ys), gray))
                pts = []
            elif t in ('S', 'h', 'n'):
                if t != 'h': pts = []
    return out

if __name__ == '__main__':
    b = boxes(sys.argv[1])
    print(len(b))
    for x in b: print(x)
