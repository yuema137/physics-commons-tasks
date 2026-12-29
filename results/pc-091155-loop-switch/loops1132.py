from itertools import product
from collections import Counter

# Four rows, two columns. Directions: north, east, south, west.
pair = [(2,3,0,1),(3,2,1,0),(1,0,3,2)]

def step(i,d):
    return ((i+1)%4+4*(i//4),i+4,(i-1)%4+4*(i//4),i-4)[d]

def trace(env,left):
    seen=set()
    def walk(i,d):
        path=[]
        while (i,d) not in seen:
            path.append(i)
            e=pair[env[i]][d]
            seen.update([(i,d),(i,e)])
            i=step(i,e)
            d=e^2
            if i<0 and i+4 in left:
                i,d=left[i+4],3
            if not 0<=i<8:
                return path,i
        return path,None
    paths={}
    for i,d in [(j,3) for j in range(4) if j not in left]+[(j,1) for j in range(4,8)]:
        if (i,d) not in seen:
            paths[step(i,d)]=walk(i,d)
    cycles=[]
    for i,d in product(range(8),range(4)):
        if (i,d) not in seen:
            cycles.append(walk(i,d)[0])
    return paths,cycles

def first(path,targets):
    last={x:i for i,x in enumerate(path)}
    j=0
    while j<len(path):
        if path[j] in targets:return path[j]
        j=last[path[j]]+1
    return None

def run(k):
    left={1:k,k:1}
    counts=Counter()
    for env in product(range(3),repeat=8):
        paths,cycles=trace(env,left)
        if paths[-4][1]<0:continue
        A,B=[path for j,(path,end) in paths.items() if j<0]
        exits={end for j,(path,end) in paths.items() if j<0}
        for W in cycles+[[]]:
            u=first(A,set(B+W))
            v=first(B,set(A+W))
            if u in B:sites=[u];side=0
            elif v in A:sites=[v];side=1
            elif u is not None and v is not None:sites=[u,v];side=2
            else:continue
            deaths=0
            for repl in product([1,2],repeat=len(sites)):
                new=list(env)
                for x,d in zip(sites,repl):new[x]=(new[x]+d)%3
                out,_=trace(new,left)
                P,end=out[-4]
                if end>=0:continue
                Q,end=out[min(exits)]
                assert end==max(exits)
                hits=[first(P,set(Q)),first(P[::-1],set(Q))]
                assert (hits if side==2 else [hits[side]])==sites
                deaths+=1
            assert deaths==len(sites)
            counts[side]+=1
    print(k,counts)

for k in (2,3):run(k)
