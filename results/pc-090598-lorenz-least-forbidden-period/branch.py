"""Connectivity of Tucker's cell set and how it meets the stable manifold leaf; python branch.py ResultFile"""
import sys,re
C=set()
for l in open(sys.argv[1]):
    m=re.match(r"\s*([+-]\s*\d+)\s*([+-]\s*\d+)\s",l)
    if m:C.add((int(m[1].replace(" ","")),int(m[2].replace(" ",""))))
print(len(C),"cells; u range",min(a for a,b in C),max(a for a,b in C),"v",min(b for a,b in C),max(b for a,b in C))
print("sign of u-v:",{(a>b)-(a<b) for a,b in C}, "parities",{(a%2,b%2) for a,b in C})
seen=set();comps=[]
for c in C:
    if c in seen:continue
    st=[c];seen.add(c);n=[]
    while st:
        a,b=st.pop();n.append((a,b))
        for da in(-2,0,2):
            for db in(-2,0,2):
                q=(a+da,b+db)
                if q in C and q not in seen:seen.add(q);st.append(q)
    comps.append(n)
print("components",[(len(n),min(n),max(n)) for n in comps])
A=C|{(-a,-b) for a,b in C}
seen=set();comps=[]
for c in A:
    if c in seen:continue
    st=[c];seen.add(c);k=0;lo=hi=c
    while st:
        a,b=st.pop();k+=1;lo=min(lo,(a,b));hi=max(hi,(a,b))
        for da in(-2,0,2):
            for db in(-2,0,2):
                q=(a+da,b+db)
                if q in A and q not in seen:seen.add(q);st.append(q)
    comps.append((k,lo,hi))
print("N = C u -C:",len(A),"cells, components",comps)
