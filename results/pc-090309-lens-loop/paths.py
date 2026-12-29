"""Exact check of a loop and its obstruction. Python 3.12, python-flint 0.9.0."""
from flint import fmpz_mpoly_ctx,fmpz_poly,fmpq_poly
from math import comb
from math import factorial
R=fmpz_mpoly_ctx.get(('u','v','t'))
u,v,t=R.gens()

def equations(P,Q):
    # P,Q encode 10^5 times (average outer mass, inner split, outer split)
    N=100000
    h,r,s=[a+(b-a)*t for a,b in zip(P,Q)]
    m,n,p,q=8620000+r,h+s,8620000-r,h-s
    def add(X,Y):return tuple(a+b for a,b in zip(X,Y))
    def scale(c,X):return tuple(c*a for a in X)
    def mul(X,Y):
        a,b=X;c,d=Y
        return a*c*u+a*d+b*c,b*d-a*c*v
    z=(1,0);w=(-1,u)
    def D(X):return mul(add(scale(2,X),(0,-5)),add(scale(2,X),(0,-25)))
    def U(X):return scale(2,add(scale(m,add(scale(2,X),(0,-25))),scale(n,add(scale(2,X),(0,-5)))))
    def J(i):return add(scale(N,mul(add(w,(0,-i)),D(z))),scale(-1,U(z)))
    K=add(scale(21*N,mul(z,D(w))),scale(-25,U(w)))
    return add(mul(K,mul(J(1),J(5))),scale(-4*N,mul(mul(D(z),D(w)),add(scale(p,J(5)),scale(q,J(1))))))

def uni(F):
    d=F.to_dict()
    assert all(i==j==0 for i,j,k in d)
    return fmpz_poly([d.get((0,0,k),0) for k in range(F.degrees()[2]+1)])

def disc(F):
    d=F.degrees()[2]*22
    a=[]
    for k in range(d+1):
        c=F.subs({'t':k}).to_dict()
        f=fmpz_poly([c.get((i,0,0),0) for i in range(13)])
        assert f.degree()==12
        a.append(f.discriminant())
    out=fmpz_poly()
    base=fmpz_poly([1])
    for k in range(d+1):
        assert a[0]%factorial(k)==0
        out+=base*(a[0]//factorial(k))
        a=[y-x for x,y in zip(a,a[1:])]
        base*=fmpz_poly([-k,1])
    return out

def height(A,B):
    def diag(F):
        return sum(int(c)*4**(4-j)*u**(i+2*j)*t**k for (i,j,k),c in F.to_dict().items())
    return uni(diag(A).resultant(diag(B),'u'))

def projection(A,B):
    F=A.resultant(B,'v')
    assert F.degrees()[0]==12
    L=uni(sum(int(c)*t**k for (i,j,k),c in F.to_dict().items() if i==12))
    assert clean(L)
    return F

def variations(c):
    nz=[x for x in c if x]
    return sum(x*y<0 for x,y in zip(nz,nz[1:]))

def count(F):
    n=F.degree()
    assert n>=0
    coeff=[sum(F[i]*comb(n-i,k-i) for i in range(k+1)) for k in range(n+1)]
    coeff=[x*factorial(i)*factorial(n-i) for i,x in enumerate(coeff)]
    def ok(c,depth):
        assert c[0] and c[-1]
        v=variations(c)
        if v<=1:return v
        assert depth>0
        l=[];r=[]
        while c:
            l.append(c[0]<<(len(c)-1));r.append(c[-1]<<(len(c)-1))
            c=[a+b for a,b in zip(c,c[1:])]
        return ok(l,depth-1)+ok(r[::-1],depth-1)
    return ok(coeff,20)

def clean(F):
    return count(F)==0

def real_count(f):
    a=fmpq_poly(f)
    b=a.derivative()
    pos=[];neg=[]
    while a:
        c=a.leading_coefficient()
        pos.append(c)
        neg.append(c*(-1)**a.degree())
        if not b:break
        a,b=b,-(a%b)
    assert a.degree()==0
    return variations(neg)-variations(pos)

def check(path):
    for P,Q in zip(path,path[1:]):
        print(P,Q,flush=True)
        A,B=equations(P,Q)
        H=height(A,B)
        D=disc(projection(A,B))
        assert clean(H) and clean(D)
        print("zero-free: height degree",H.degree(),"discriminant degree",D.degree())

def barrier():
    A,B=equations((751000,0,0),(751000,0,751000))
    D=disc(projection(A,B))
    assert count(D)==4
    assert clean(height(*equations((751000,0,0),(751000,0,3000))))
    signs=[];counts=[]
    for s in [0,3000,100000,150000,200000,751000]:
        signs.append(sum(
            D[i]*s**i*751000**(D.degree()-i) for i in range(D.degree()+1)))
        if s<751000:
            P=(751000,0,s)
            g=projection(*equations(P,P)).to_dict()
            counts.append(real_count(fmpz_poly([g.get((i,0,0),0) for i in range(13)])))
    assert all(signs) and variations(signs)==4 and signs[-1]*signs[-2]>0
    assert counts==[12,10,8,6,4]
    print("barrier: four simple cuts; real projection counts",counts)

if __name__=='__main__':
    if not __debug__:raise RuntimeError("run without -O")
    check([(737000,0,0),(737000,26000,-4000),(766000,26000,-4000),(766000,0,0)])
    barrier()
