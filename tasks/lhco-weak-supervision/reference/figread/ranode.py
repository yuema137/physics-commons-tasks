"""Read R-ANODE (arXiv:2312.11629v1) figures from their vector PDFs.

y calibration: linear fit to the y tick-label centres. Series colours from the legend (nearest short line left
of each legend label). For SIC_at_fpr_0.001.pdf, x positions are matched to the categorical N_sig tick labels.
For SIC_curves_learned_*.pdf, prints the maximum of each curve (max SIC) and the signal efficiency where it occurs.
"""
import fitz, sys, re, numpy as np
LEG = ("supervised", "IAD-BDT", "ANODE", "R-ANODE (ideal)", "R-ANODE (learned)")
for path in sys.argv[1:]:
    pg = fitz.open(path)[0]
    sp = [(s["text"].strip(), s["bbox"]) for b in pg.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["text"].strip()]
    num = [(float(t), (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, b) for t, b in sp if re.fullmatch(r"[0-9.]+", t)]
    ylab = [n for n in num if n[3][2] < 60]                      # y tick labels sit at the left edge
    ay, by = np.polyfit([n[2] for n in ylab], [n[0] for n in ylab], 1)
    xrow = max(n[2] for n in num)                                 # bottom row = x tick labels
    xlab = [n for n in num if abs(n[2] - xrow) < 2]
    draws = pg.get_drawings()
    lines = []
    for d in draws:
        col = d.get("color")
        pts = [q for it in d["items"] if it[0] == "l" for q in (it[1], it[2])]
        if col and tuple(col) != (0, 0, 0) and pts: lines.append((tuple(round(c, 2) for c in col), pts, d))
    names = {}
    for t, bb in sp:
        if t in LEG:
            cy = (bb[1] + bb[3]) / 2
            c = [(abs((p[0].y + p[-1].y) / 2 - cy) + abs(bb[0] - p[-1].x) / 10, col) for col, p, d in lines
                 if len(p) <= 4 and max(q.x for q in p) <= bb[0] + 1 and abs(p[0].y - p[-1].y) < 1]
            if c: names[min(c)[1]] = t
    print("\n##", path.split("/")[-1], "legend:", names)
    cat = "fpr" in path
    for col, pts, d in lines:
        if col not in names or len(pts) <= 4: continue
        y = np.array([ay * q.y + by for q in pts]); x = np.array([q.x for q in pts])
        if cat:
            out = []
            for n in sorted(xlab, key=lambda n: n[1]):
                m = np.abs(x - n[1]) < 3
                if m.any(): out.append("N=%d: %.2f" % (n[0], y[m].mean()))
            print("  %-18s %s" % (names[col], "; ".join(out)))
        else:
            ax, bx = np.polyfit([n[1] for n in xlab], [n[0] for n in xlab], 1)
            i = int(np.argmax(y)); print("  %-18s max SIC %.2f at eff %.2f" % (names[col], y[i], ax * x[i] + bx))
