import fitz,sys,collections
doc=fitz.open(sys.argv[1]); pg=doc[0]
print('page',pg.rect)
# text with positions (tick labels)
for b in pg.get_text("dict")["blocks"]:
    for l in b.get("lines",[]):
        for s in l["spans"]:
            t=s["text"].strip()
            if t: print('TXT %-30s x=%.1f y=%.1f'%(t[:30],s["bbox"][0],s["bbox"][1]))
dr=pg.get_drawings()
c=collections.Counter((tuple(round(x,2) for x in (d.get('color') or ())),d.get('type'),len(d['items'])) for d in dr)
print('n drawings',len(dr))
for k,v in c.most_common(40): print(v,k)
