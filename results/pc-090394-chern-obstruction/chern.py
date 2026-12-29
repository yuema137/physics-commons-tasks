"""Rational two-circle certificate, building on Yu and Qian, PC-90394 #3534."""
from fractions import Fraction as F
from math import isqrt

S=10**10
def lo(x):
    assert x>=0
    return F(isqrt(int(S*S*x)),S)
def hi(x):
    return lo(x)+F(1,S)
def up(x):
    return F(int(x*S)+1,S)

def certificate(e):
    d=2*e
    L,l=1+d,1-d
    # The oscillation proof uses these inequalities only at the target.
    tau=hi(4*d*(1-d))+d/2+F(1,1000)
    if e==F(1,250):
        beta=F(202,100)
        assert 2/(1-d/(1-2*d))<beta
        assert 1-2*d>F(11,2)*hi(4*d*(1-d))
        assert d+F(17,100)<tau
        assert beta*d/(4*(F(11,2)-beta/2))+d*d/(8*F(17,100))<F(1,1000)
        assert F(3,4)+tau/L>F(5,6)
    f=up(2*d/l)
    alpha=up((d+d*d/(1-2*d))/(l*lo(1-4*d*d)))
    m=hi((d+d*d/(1-2*d))**2+d*d/4)
    A=l*l-m*m
    B=A-f*f
    b=lo(B)
    delta=up((f+alpha*f)/(lo(A-(f+alpha*L)**2)-alpha*f))
    c=d+2*hi(alpha**2+delta**2)
    err=f+1-b
    hx=2*d+m*L
    zx=tau*hi(L*L+f)+hi((4*d+2*m*L+hx)**2+(f+4*d*L+5*d)**2)
    tx=(zx+f*f)/B
    theta=2*tau+c+err
    assert (A-tau*L)*9/4-3*hx>L*L+tau*L
    assert 2*(1-tx)*F(4,25)>theta**2
    assert 2*tau*hi(F(13,8))<F(1,2)
    assert b>0 and lo(A-(f+alpha*L)**2)>alpha*f

    def box(a,r,s,D):
        t0=tau*lo(1+2*a*a+2*a**4)
        T=tau*hi(1+2*r*r+2*r**4)
        U=V=W=L
        for _ in range(7):
            h=2*d+m*(L+U)/2
            loss=4*d+2*m*W+2*r*h
            z=up(min(zx,(L*D+loss)/(1-r*r+t0/L)))
            # Signed side residual cancels the 4d loss for the w0 update only.
            loss=2*m*W+2*r*h
            Y=min(z,(L*D+loss)/(1-r*r+t0/L))
            z0=Y+4*d+d*W
            t=up((z+f*f)/B)
            n2=(2*tau+c+2*r*err)**2*(1+r*r)**2-2*(1-t)*a*a
            if n2<0:return 1
            n=hi(n2)
            k=lo(1-t*t-n*n)
            assert k>0 and t<1
            I=max(0,t0*k*B/L-min(L*D,L*D*D/(2*t0)+D*hi(2*(L*L-k*B))))
            P=hi(L*L*T*T-I*I)
            H=4*d+d*V+f*f
            J=n*L**3+2*L*H+2*f*W
            g=up((h+f*z0)/b)
            q=up((8*d+c*W+5*d*V+f*U+P+3*f*L*r*r+r*J)/2)
            # Resolve both corner errors along the actual top line.
            for _ in range(3):
                im=up(((1+t)*g+n*q)/k)
                pv=hi(g*g+im*im)+alpha*z0+delta*W
                q=min(q,up((8*d+d*W+2*delta*pv+d*V+2*alpha*(J/(2*b)+delta*V+alpha*W)+f*U+P+3*f*L*r*r+r*J)/2))
            wn=hi(z0*z0+q*q+g*g+(((1+t)*g+n*q)/k)**2)
            vn=up(W+max(z0,H+(L*L*hi(n*n+t*t)+z+f*f)/2))
            C=A*a*a-2*r*h
            J2=2*r**4*L*L+4*r*r*W*W+8*r**3*h
            j=hi(J2)
            p=L*T-L*s*s/(2*T)-C
            U=min(U,up(T+j))
            U2=min(U**2,T*T-2*min(t0*C,T*C)/L+J2+2*D*j)
            W,V=min(W,wn),min(V,vn)
            center=(L*L+m*m+2*(d+alpha*alpha)*L+2*m*(2*m+hi(4*d+U*U)))/4
            slack=l*l-center-L*L/2-p-U2/4-W*W
            if slack>0:return slack
        return slack
    return box

def cover(test):
    queue=[(F(0),F(1,2),F(0),F(1,2),0)]
    count=depth=0
    area=F(0)
    slack=1
    while queue:
        a,r,s,D,j=queue.pop()
        result=test(a,r,s,D)
        if result>0:
            count+=1
            depth=max(depth,j)
            area+=(r-a)*(D-s)
            slack=min(result,slack)
        else:
            assert j<13,(a,r,s,D,float(result))
            x,y=(a+r)/2,(s+D)/2
            queue.extend((l,h,p,q,j+1) for l,h in ((a,x),(x,r)) for p,q in ((s,y),(y,D)))
    assert area==F(1,4)
    print(count,depth,area,int(slack*S),S)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Run without -O")
    cover(certificate(F(1,250)))
    x,y=F(9,100),F(6,100)
    assert certificate(F(41,10000))(x,x,y,y)<0
    print("PASS: E > 1/250; higher scalar control unresolved as expected")
