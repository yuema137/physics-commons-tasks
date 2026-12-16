#!/usr/bin/env python3
"""Read approximate SQ-TR densities off Jin et al. (2017) Supplementary Figure 1.

Provenance tool only (needs Pillow; not used by the checker, tests or trials).
The figure is not redistributed. Re-download the arXiv PDF and extract the
raster as described in data/SOURCES.md (untrusted data; only pixel colours
are read), then run:  python3 -E baselines/digitize_jin_fig.py $DL/fig-000.jpg
The recorded output is baselines/jin-supp-fig1-digitized.json. It explains why
no beta != 1/2 instance uses Jin et al.'s curves (docs/literature.md).

Calibration from the image itself: plot frame rows 20.5 (phi=0.760) and 620.5
(phi=0.740); y ticks every 120 px = 0.004; x ticks at alpha=1.35 (x=172) and
every 171.25 px per 0.05. Data points lie at alpha = k/64. Each marker's
vertical bounding-box centre is converted to phi. Check: the beta=1/2 marker at
alpha=93/64 reads within 1e-4 of the paper's tabulated 0.75806.
"""
import json
import statistics
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
X = lambda a: 172 + (a - 1.35) * 3425.0          # noqa: E731
Y = lambda y: 0.760 - (y - 20.5) / 30000.0        # noqa: E731
COLOURS = {
    'beta=1/2 (red circles)': lambda p: p[0] > 170 and p[1] < 100 and p[2] < 100,
    'beta=0.5546 (blue up-triangles)': lambda p: p[2] > 140 and p[0] < 110 and p[1] < 110,
    'beta=0.6081 (green down-triangles)': lambda p: p[1] > 110 and p[0] < 90 and p[2] < 90,
    'beta=0.4723 (orange squares)': lambda p: p[0] > 200 and 120 < p[1] < 200 and p[2] < 90,
}


def main(path):
    im = Image.open(path).convert('RGB')
    px = im.load()
    out = {}
    for name, f in COLOURS.items():
        series = {}
        for k in range(86, 102):
            x0 = X(k / 64)
            pts = [(x, y) for x in range(max(139, int(x0) - 9), min(958, int(x0) + 10))
                   for y in range(22, 618) if f(px[x, y])]
            edge = [y for x, y in pts if abs(x - x0) >= 5]
            if not edge:
                continue          # marker hidden behind another series
            m = statistics.median(edge)
            ys = [y for x, y in pts if abs(y - m) < 12]
            series['%d/64' % k] = round(Y((min(ys) + max(ys)) / 2), 5)
        out[name] = series
    return out


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('usage: digitize_jin_fig.py PATH_TO_EXTRACTED_FIGURE_JPG (see data/SOURCES.md)')
    p = sys.argv[1]
    print(json.dumps(main(p), indent=1))
