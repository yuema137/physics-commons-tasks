"""Certify images of a collinear multiplane lens with exact rational parameters. cert.py file denom
Independent of lens.cpp: works with real pairs (x,y), ball arithmetic (flint arb), Krawczyk test per root, exact disjointness and Jacobian sign."""
import sys
from fractions import Fraction as Fr
from flint import arb,acb,ctx,fmpq
ctx.prec=300
D=int(sys.argv[2]);L=[];roots=[]
for l in open(sys.argv[1]).read().split("\n")[1:]:
    t=l.split()
    if not t:continue
    if t[0]=="e":L.append([Fr(round(float(t[1])*D),D),[]])
    elif t[0]=="a":L[-1][1].append((Fr(round(float(t[1])*D),D),Fr(round(float(t[3])*D),D)))
    elif t[0]=="r":roots.append((float(t[1]),float(t[2])))
for e,p in L:
    assert all(m>0 for a,m in p) and len({a for a,m in p})==len(p)
assert L[0][0]==0 and all(e>0 for e,_ in L[1:])
q=lambda f:arb(fmpq(f.numerator,f.denominator))
P=[(q(e),[(q(a),q(m)) for a,m in p]) for e,p in L]
def F(x,y):
    """value (X,Y) and real Jacobian of the ray map; raises if a denominator may vanish"""
    o,z=arb(1),arb(0)
    X,Y=x,y;Xx,Xy,Yx,Yy=o,z,z,o;pv=(z,)*6
    for e,ps in P:
        sx=sy=z;a11=a12=a22=z
        for a,m in ps:
            u=X-a;r=u*u+Y*Y
            if r.contains(0):raise ZeroDivisionError
            # 1/conj(w)=w/|w|^2 , w=u+iY
            sx+=m*u/r;sy+=m*Y/r;c=m/(r*r);a11+=c*(Y*Y-u*u);a12+=-2*c*u*Y
        a22=-a11
        # d(sx)=a11 dX+a12 dY ; d(sy)=a12 dX+a22 dY
        n=((1+e)*X-e*pv[0]-sx,(1+e)*Y-e*pv[1]-sy,(1+e)*Xx-e*pv[2]-a11*Xx-a12*Yx,(1+e)*Xy-e*pv[3]-a11*Xy-a12*Yy,(1+e)*Yx-e*pv[4]-a12*Xx-a22*Yx,(1+e)*Yy-e*pv[5]-a12*Xy-a22*Yy)
        pv=(X,Y,Xx,Xy,Yx,Yy);X,Y,Xx,Xy,Yx,Yy=n
    return X,Y,Xx,Xy,Yx,Yy
mid=lambda v:arb(v.mid())
boxes=[];tot=0;signs=0
for x0,y0 in roots:
    real=y0==0;x,y=arb(x0),arb(y0)
    for k in range(40):
        X,Y,a,b,c,d=map(mid,F(x,y));J=a*d-b*c
        dx,dy=(d*X-b*Y)/J,(a*Y-c*X)/J;x,y=mid(x-dx),(arb(0) if real else mid(y-dy))
        if abs(dx)+abs(dy)<arb(10)**-70:break
    ok=False
    for ex in (12,16,20,26,32,40):
        r=arb(10)**-ex;R=arb(0,r)
        try:X,Y,a,b,c,d=F(x,y);J=a*d-b*c;i=[mid(v) for v in(d/J,-b/J,-c/J,a/J)];_,_,A,B,C,E=F(x+R,y+R)
        except ZeroDivisionError:continue
        # Krawczyk K = c - Y f(c) + (I - Y J(box))(box - c)
        kx=-(i[0]*X+i[1]*Y)+(1-i[0]*A-i[1]*C)*R-(i[0]*B+i[1]*E)*R
        ky=-(i[2]*X+i[3]*Y)-(i[2]*A+i[3]*C)*R+(1-i[2]*B-i[3]*E)*R
        det=A*E-B*C
        if abs(kx)<r and abs(ky)<r and not det.contains(0):ok=True;break
    if not ok:print("FAILED",x0,y0);continue
    # real roots: F maps the axis to itself (sy=0 for y=0), unique root in a box symmetric in y is real
    if not real and not y-r>0:print("not off axis",x0,y0);continue
    boxes.append((x,y,r));w=1 if real else 2;tot+=w;signs+=w*(1 if det>0 else -1)
for i in range(len(boxes)):
    for j in range(i):
        (x,y,r),(u,v,s)=boxes[i],boxes[j];assert abs(x-u)>r+s or abs(y-v)>r+s
print("params",[(str(e),[(str(a),str(m)) for a,m in p]) for e,p in L]);print("listed roots",sum(1 if y==0 else 2 for x,y in roots),"certified distinct regular images",tot,"(real",sum(1 for x,y in roots if y==0),") signed count",signs)
