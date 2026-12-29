from itertools import combinations

def check(L):
    V=range(L*L)
    adj=[sum(1<<j for j in V if abs(i//L-j//L)+abs(i%L-j%L)==1) for i in V]
    def rank(S):
        m=sum(1<<i for i in S)
        piv={}
        for i in S:
            v=adj[i]&~m
            while v and v.bit_length() in piv:
                v^=piv[v.bit_length()]
            if v:piv[v.bit_length()]=v
        return len(piv)
    def weight(i):
        a,b=sorted(min(t,L-1-t) for t in divmod(i,L))
        if a:return 2
        if L==6:return [0,2,1][b]
        return 0 if b==2 else 2
    corners={0,L-1,L*(L-1),L*L-1}
    assert sum(map(weight,V))=={6:56,8:112}[L]
    for k in [2,3]:
        assert all(rank(S)>=2 for S in combinations(V,k))
    current=set()
    for S in combinations(V,4):
        r=rank(S)
        assert r>=3
        if r==3:current.add(S)
    high=[]
    for k in range(4,8):
        print(L,k,len(current))
        if k==7:
            assert not current
            break
        for S in current:
            w=sum(map(weight,S))
            if w>6:
                assert w<=8 and corners.intersection(S)
                high.append((set(S),w-6))
        current={tuple(sorted(S+(i,))) for S in current for i in V
                 if i not in S and rank(S+(i,))<=3}
    if L==6:
        for A,a in high:
            for B,b in high:
                if a+b>2 and A&B&corners:
                    assert len(A&B)>3 and rank(A|B)>2
    print('overweight',len(high))

for side in [6,8]:check(side)
