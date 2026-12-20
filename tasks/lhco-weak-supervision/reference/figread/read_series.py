"""Read plotted series from a vector (matplotlib) PDF figure.

For each panel, the axis calibration is fitted from the tick-label centres (text positions), and each coloured
polyline is converted to data coordinates. Prints every polyline point and the error-band polygons' extent
at each x. Usage: python -I read_series.py fig.pdf
"""
import fitz, sys, re, numpy as np

doc = fitz.open(sys.argv[1]); pg = doc[0]
spans = []
for b in pg.get_text("dict")["blocks"]:
    for l in b.get("lines", []):
        for s in l["spans"]:
            t = s["text"].strip()
            if t:
                x0, y0, x1, y1 = s["bbox"]; spans.append((t, (x0 + x1) / 2, (y0 + y1) / 2, x0, y0, x1, y1))
for t in spans:
    if not re.fullmatch(r"[-0-9.]+", t[0]): print("LABEL", t[0], "at x=%.1f y=%.1f" % (t[1], t[2]))
# numeric labels: y-axis labels are right-aligned at left of each panel; x labels share a common y
num = [t for t in spans if re.fullmatch(r"[-0-9.]+", t[0])]
ys = sorted(set(round(t[2], 0) for t in num))
xrow_y = max(set(round(t[2]) for t in num), key=lambda v: sum(1 for t in num if round(t[2]) == v))
xlab = [t for t in num if round(t[2]) == xrow_y]
ylab = [t for t in num if round(t[2]) != xrow_y]
# split panels by x of y-labels
ycols = sorted(set(round(t[3]) for t in ylab))
groups = []
for t in sorted(ylab, key=lambda t: t[3]):
    if groups and abs(t[5] - groups[-1][-1][5]) < 15: groups[-1].append(t)
    else: groups.append([t])
panels = []
for g in groups:
    yv = np.array([float(t[0]) for t in g]); yp = np.array([t[2] for t in g])
    ay, by = np.polyfit(yp, yv, 1)
    left = max(t[5] for t in g)
    panels.append(dict(left=left, ay=ay, by=by))
panels.sort(key=lambda p: p["left"])
for i, p in enumerate(panels):
    right = panels[i + 1]["left"] - 40 if i + 1 < len(panels) else 1e9
    xs = [t for t in xlab if p["left"] - 20 < t[1] < right]
    xv = np.array([float(t[0]) for t in xs]); xp = np.array([t[1] for t in xs])
    p["ax"], p["bx"] = np.polyfit(xp, xv, 1); p["right"] = right
    p["yres"] = float(np.std([float(t[0]) - (p["ay"] * t[2] + p["by"]) for t in groups[i]]))
for i, p in enumerate(panels):
    print("\n=== panel %d (y-fit residual %.3f data units)" % (i, p["yres"]))
    for d in pg.get_drawings():
        col = d.get("color") or d.get("fill")
        pts = []
        for it in d["items"]:
            if it[0] == "l": pts += [it[1], it[2]]
        if not pts or col is None: continue
        if not all(p["left"] - 5 < q.x < p["right"] for q in pts): continue
        if d["type"] == "s" and len(d["items"]) > 3 and tuple(col) != (0, 0, 0):
            xy = [(p["ax"] * q.x + p["bx"], p["ay"] * q.y + p["by"]) for q in pts[::2] + [pts[-1]]]
            print("LINE color", tuple(round(c, 2) for c in col), " ".join("(%.0f, %.2f)" % v for v in xy))
        if d["type"] == "f" and d.get("fill_opacity", 1) < 1 and len(d["items"]) > 6:
            xy = np.array([(p["ax"] * q.x + p["bx"], p["ay"] * q.y + p["by"]) for q in pts])
            out = []
            for xv_ in sorted(set(np.round(xy[:, 0]))):
                m = np.abs(xy[:, 0] - xv_) < 1
                out.append("(%.0f: %.2f..%.2f)" % (xv_, xy[m, 1].min(), xy[m, 1].max()))
            print("BAND fill", tuple(round(c, 2) for c in d["fill"]), " ".join(out))
