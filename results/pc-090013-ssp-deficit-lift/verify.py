import gzip,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from model import Model,vertices

def check(test):
    if not test:raise ValueError("invalid certificate")

def replay(m,t):
    check(type(t) is list and len(t)>0 and len(t)%2==0)
    if len(t)==4 and type(t[2]) is list:
        i,s,left,right=t
        check(type(i) is int and type(s) is int and 1<=i<=16 and m.L[i]<s<m.U[i])
        counts=[replay(m,t[2+j]) for j,_ in enumerate(m.children(i,s))]
        check(len(counts)==2)
        result=tuple(map(sum,zip(*counts)))
    else:
        m.update()
        residual=[0]*len(m.box)
        for index,k in zip(t[::2],t[1::2]):
            check(type(index) is int and 0<=index<len(m.rows) and type(k) is int and k>0)
            for j,a in m.rows[index].items():residual[j]+=a*k
        check(residual[0]+sum(min(0,a)*b for a,b in zip(residual[1:],m.box[1:]))>0)
        result=(1,len(t)//2)
    del m.rows[m.base:]
    return result

if __name__=="__main__":
    check(__debug__)
    with gzip.open(sys.argv[1],"rt") as f:R,t=json.load(f)
    check(type(R) is int and R==11874)
    vs=vertices(R)
    check(all(sum(v)<=4*v[0] for v in vs))
    m=Model(R)
    check(m.B[1]<7000)
    print("radius:",f"{R//1000}.{R%1000:03d}","vertices:",len(vs),"leaves, terms:",replay(m,t))
