"""Alternating laminate certificate. Run python3 -B hall.py without -O."""
from fractions import Fraction as Q

# (low weight, first x,z, transverse low weight, join weight, join x,z)
DATA = [
    (4218,-9227,3856,2483,8606,-9507,-3102),
    (619,-8307,5567,2678,8896,-9667,-2558),
    (641,-7192,6948,2876,9067,-9822,-1879),
    (670,-5956,8033,3072,9178,-9941,-1086),
    (704,-4651,8853,3259,9258,-9998,-202),
    (742,-3316,9434,3433,9319,-9972,753),
    (784,-1979,9802,3587,9370,-9844,1758),
    (832,-661,9978,3717,9415,-9602,2793),
    (888,620,9981,3817,9458,-9235,3837),
    (955,1854,9827,3881,9499,-8736,4867),
    (1032,3032,9529,3906,9539,-8104,5859),
    (1116,4153,9097,3895,9573,-7353,6777),
    (1181,5228,8524,3860,9591,-6525,7578),
    (1173,6294,7771,3822,9573,-5708,8211),
    (1015,7424,6700,3799,9460,-5030,8643),
    (678,8730,4878,3794,8890,-4617,8871),
]

R = range(3)
def mat(fn):
    return tuple(tuple(fn(i,j) for j in R) for i in R)

I = mat(lambda i,j: Q(i==j))
O = mat(lambda i,j: Q(0))
def scale(t,A):
    return mat(lambda i,j: t*A[i][j])
def add(*args):
    return mat(lambda i,j: sum(A[i][j] for A in args))
def sub(A,B):
    return add(A,scale(-1,B))
def tr(A):
    return sum(A[i][i] for i in R)
def mul(A,B):
    return mat(lambda i,j: sum(A[i][k]*B[k][j] for k in R))
def tp(A):
    return mat(lambda i,j: A[j][i])
def cof(A):
    def minor(i,j):
        a,b=(i+1)%3,(i+2)%3
        c,d=(j+1)%3,(j+2)%3
        return A[a][c]*A[b][d]-A[a][d]*A[b][c]
    return mat(minor)
def cross(v):
    return mat(lambda i,j: 0 if i==j else v[3-i-j]*(1 if (i-j)%3==1 else -1))

def layer(left,right,p,n):
    A,S=left
    B,T=right
    q=1-p
    N=mat(lambda i,j: n[i]*n[j])
    den=tr(mul(N,add(scale(q,A),scale(p,B))))
    assert den>0 and 0<p<1
    Z=scale(1/den,mul(N,sub(B,A)))
    F,G=add(I,scale(q,Z)),sub(I,scale(p,Z))
    assert add(scale(p,F),scale(q,G))==I
    assert mul(N,sub(mul(A,F),mul(B,G)))==O
    M=add(scale(p,mul(A,F)),scale(q,mul(B,G)))
    H=add(scale(p,mul(tp(cof(F)),S)),scale(q,mul(tp(cof(G)),T)))
    assert M==tp(M)
    # Differentiate the general nonsymmetric rank-one laminate formula.
    D=sub(A,B)
    W=mul(mul(D,N),D)
    assert M==sub(add(scale(p,A),scale(q,B)),scale(p*q/den,W))
    for e in R:
        X,Y=cross(tp(S)[e]),cross(tp(T)[e])
        dD=sub(X,Y)
        dW=add(mul(mul(dD,N),D),mul(mul(D,N),dD))
        # Denominator derivative vanishes by skew symmetry.
        assert cross(tp(H)[e])==sub(add(scale(p,X),scale(q,Y)),scale(p*q/den,dW))
    return M,H

def ladder(k,p):
    low=(I,O)
    high=(scale(k,I),I)
    core=high
    f=Q(1)
    for a,x,z,b,c,u,v in DATA:
        a,b,c=(Q(i,10000) for i in (a,b,c))
        branch=layer(low,core,a,(x,0,z))
        transverse=layer(low,high,b,(0,1,0))
        core=layer(branch,transverse,c,(u,0,v))
        f=c*(1-a)*f+(1-c)*(1-b)
    A,S=layer(core,low,p,(-9989,0,-466))
    return p*f,tr(A)/3,tr(S)/3

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Use assertion-enabled Python")
    for k in (Q(351142,10000),Q(351141,10000)):
        f,s,h=ladder(k,Q(1,10**8))
        assert 0<f<1 and 1<s<k
        if k==Q(351142,10000):
            assert Q(-5,10**17)<h<Q(-4,10**17)
        else:
            assert h>0
        print(k,float(f),float(s),float(h),float(h/f))
