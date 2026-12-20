"""Map legend entries to colours: for each legend text span, report the colour of the nearest short coloured line to its left."""
import fitz, sys
pg = fitz.open(sys.argv[1])[0]
spans = [(s["text"].strip(), s["bbox"]) for b in pg.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["text"].strip()]
segs = []
for d in pg.get_drawings():
    col = d.get("color")
    if not col or tuple(col) == (0, 0, 0): continue
    for it in d["items"]:
        if it[0] == "l": segs.append((tuple(round(c, 2) for c in col), it[1], it[2]))
for t, bb in spans:
    if any(k in t for k in ("selection", "optimization")):
        cy = (bb[1] + bb[3]) / 2
        cand = [(abs((a.y + b.y) / 2 - cy) + abs(bb[0] - max(a.x, b.x)) / 10, c) for c, a, b in segs if max(a.x, b.x) <= bb[0] + 1 and abs(a.y - b.y) < 1]
        print(t, "->", min(cand)[1] if cand else None)
