from math import comb,prod,lcm
from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
def D(S,x):
    return prod(x-y for y in S if x!=y)
def forms(N,S,h,X=None):
    if X is None:X=[x for x in S if x+h in S]
    w=[F(comb(x+h,h)*comb(N-x,h)*D(X,x),D(S,x)*D(S,x+h)) for x in X]
    L=lcm(*(a.denominator for a in w))
    for j in range(17-2*h-len(X)):
        a,b,c,d,e=[sum(int(L*v)*x**(i+j) for x,v in zip(X,w)) for i in range(5)]
        yield (2*a,2*b+h*a,2*c+2*h*b+h*h*a,2*c+2*h*b,2*d+3*h*c+h*h*b,2*e+4*h*d+2*h*h*c)
def det(M):
    a,b,c,d,e,f=M
    return a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b
def definite(M):
    a,b,c,d,e,f=M
    return a*d>b*b and a*det(M)>0
def square_test(N,S,h,M):
    import sympy as s
    a,b,c,d,e,f=M
    z,t=s.symbols('z t')
    mat=s.Matrix([[a,b,c],[b,d,e],[c,e,f]])
    assert mat.rank()==2
    w=s.Matrix(s.symbols('u v w'))
    factors=s.factor_list((w.T*mat*w)[0])[1]
    assert len(factors)==2
    X=[x for x in S if x+h in S]
    for lin,_ in factors:
        basis=s.Matrix([[lin.coeff(i) for i in w]]).nullspace()
        p,q=[sum(v[i]*z**i for i in range(3)) for v in basis]
        pol=0
        for x in X:
            r=F(comb(x+h,h)*comb(N-x,h)*D(X,x),D(S,x)*D(S,x+h))
            L=p+t*q
            pol+=s.Rational(r)*prod(z-y for y in X if y!=x)*L.subs(z,x)*L.subs(z,x+h)
        P=s.Poly(pol.expand(),t)
        k=len(X)+h-9
        if s.degree(s.gcd(p,q),z)==1:
            if len(X)>2*k+2:continue
            assert len(X)>2*(k-1)+2
        else:
            assert s.gcd_list(P.all_coeffs())==1,(S,p,q,s.gcd_list(P.all_coeffs()))
        coeff=s.Poly(pol.expand(),z).as_dict()
        assert max(coeff)[0]<=2*k
        A=s.Matrix(3*k,k+1,lambda i,j:(3*j-i-1)*coeff.get((i+1-j,),0))
        g=0
        for rows in combinations(range(3*k),k+1):
            g=s.gcd(g,A[list(rows),:].det(method='domain-ge'))
            if g==1:break
        assert g==1,(N,S,h,p,q,g)
def test(N,S,h):
    mats=list(forms(N,S,h))
    if any(det(M) and not definite(M) for M in mats):return 'nonsing'
    square_test(N,S,h,mats[0])
    return 'square'
def scan():
    for N in [47,48]:
        for h,k in [(2,0),(3,0),(3,1),(3,2),(4,2),(4,3),(4,4)]:
            count=Counter()
            for spots in combinations(range(10),k):
                for gaps in product(range(h+1,N-9*h+1),repeat=k):
                    if sum(gaps)+(10-k)*h>N:continue
                    if any(0<gaps.count(i)<9-i for i in range(h+1,8) if i<2*h or i==7):continue
                    S=[0]
                    for j in range(10):
                        S.append(S[-1]+(gaps[spots.index(j)] if j in spots else h))
                    for a in range(N-S[-1]+1):
                        X=[x+a for x in S]
                        t=test(N,X,h)
                        count[t]+=1
            print(N,h,k,count)
def collinear():
    import sympy as s
    for N in [47,48]:
        count=Counter()
        for h in [3,4]:
            for rep in [None]+list(range(10)):
                axes=[0]
                for i in range(10):axes.append(axes[-1]^(i!=rep))
                for n in ([10] if h==3 else [5,10]):
                    for spots in combinations(range(10),n):
                        if rep in spots:continue
                        if n==5 and len({axes[i] for i in spots})!=1:continue
                        gaps=[h if i in spots else 8 if i==rep else 5 for i in range(10)]
                        def visit(i,remaining):
                            if remaining<0:return
                            if i==10:
                                yield gaps[:]
                            elif i in spots:
                                yield from visit(i+1,remaining)
                            else:
                                for extra in range(remaining+1):
                                    gaps[i]+=extra
                                    yield from visit(i+1,remaining-extra)
                                    gaps[i]-=extra
                        for G in visit(0,N-sum(gaps)):
                            groups={}
                            for i,g in enumerate(G):
                                if g<=7:groups.setdefault((g,axes[i]),[]).append(i)
                            if any(len(I)<9-g for (g,_),I in groups.items()):continue
                            for a in range(N-sum(G)+1):
                                S=[a+sum(G[:i]) for i in range(11)]
                                rows=[v for (g,_),I in groups.items()
                                      for v in forms(N,S,g,[S[i] for i in I])]
                                cols=s.Matrix(rows).nullspace()
                                count[len(cols)]+=1
                                if cols:
                                    assert len(cols)==1,(N,S,len(cols))
                                    A,B,C,F0,E,H=cols[0]
                                    assert s.Matrix([[2*A,B,C],[B,2*F0,E],[C,E,2*H]]).rank()>1
        print(N,'collinear',count)
if __name__=='__main__':
    collinear()
    scan()
