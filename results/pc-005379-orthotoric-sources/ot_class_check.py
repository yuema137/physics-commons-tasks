from ot_jets import *
def check(label,value):
    assert Z(value)==0,label
    print(label,'OK')
P=x*y-a*a
A=j*(R*m+P*n)/t
B0=k*(S*n+P*m)/t
W=6*F*G/t**3*(m+n-C*t*P/(R*S))
check('split mix X',X(W)-G*(-Y(u)+2*B/t))
check('split mix Y',Y(W)-F*(X(v)-2*B/t))
check('split x',-u*t**2/6-t*X(A)+A+B0)
check('split y',-v*t**2/6-t*Y(B0)-A-B0)
check('split det',64*s.prod(sum(p)/2-i for i in p)-(A**2/F+B0**2/G)/t+a*a*(j*n*n/R+k*m*m/S)/t)
f,h,c,g=s.symbols('f h c g')
def U(q0):
    return q0.diff(x)+q0.diff(j)*c/x
def V(q0):
    return q0.diff(y)-q0.diff(k)*c/y
L=f*x+j
N=h*y+k
fx=x*x*L-g*x
gy=y*y*N+g*y
ax=[f*x*x,(U(fx)-f*x*x)/2,(U(fx)-f*x*x)/2]
by=[h*y*y,(V(gy)-h*y*y)/2,(V(gy)-h*y*y)/2]
phi=[Z((U(i)+V(o))/(4*t)) for i,o in zip(ax,by)]
theta=[Z((i+o)/(2*t*t)-(U(i)-V(o))/(4*t)) for i,o in zip(ax,by)]
ric=-4*sum(phi)
lam=Z((U(fx*U(ric))+V(gy*V(ric)))/(2*t)+4*(sum(theta)**2-sum(phi)**2-sum(o*o for o in theta)+sum(o*o for o in phi)))
S0=Z(12*sum(phi)*sum(theta)-24*sum(i*o for i,o in zip(phi,theta)))
A=(f+h)*fx/t-h*x*L
B0=(f+h)*gy/t+f*y*N+(f+h)*g/2
check('double x',-(lam+S0)*t*t/6-t*U(A)+A+B0)
check('double y',-(lam-S0)*t*t/6-t*V(B0)-A-B0)
check('double det', (64*s.prod(sum(phi)/2-i for i in phi)-(A**2/fx+B0**2/gy)/t).subs(g,0))
q=s.Symbol('q')
gy=y*y*(-f*y+k)+(g+2*q)*y
ax=[f*x*x,(U(fx)-f*x*x)/2+q,(U(fx)-f*x*x)/2-q]
by=[-f*y*y,(V(gy)+f*y*y)/2,(V(gy)+f*y*y)/2]
phi=[Z((U(i)+V(o))/(4*t)) for i,o in zip(ax,by)]
theta=[Z((i+o)/(2*t*t)-(U(i)-V(o))/(4*t)) for i,o in zip(ax,by)]
ric=-4*sum(phi)
lam=Z((U(fx*U(ric))+V(gy*V(ric)))/(2*t)+4*(sum(theta)**2-sum(phi)**2-sum(o*o for o in theta)+sum(o*o for o in phi)))
S0=Z(12*sum(phi)*sum(theta)-24*sum(i*o for i,o in zip(phi,theta)))
A=f*x*L+f*q
B0=f*y*(-f*y+k)
check('unequal x',-(lam+S0)*t*t/6-t*U(A)+A+B0)
check('unequal y',-(lam-S0)*t*t/6-t*V(B0)-A-B0)
z,b=s.symbols('z b')
g=b*(c*z-1)
d1=1-c+g
d2=-b*b+b*c-g
r=b*c*((b+1)*z-2)/(c*(b+1-2*b*z)-(b-1)**2)
d0=r*r+c*r+g
index=2+(b-1)**2/(c*(b+1-2*b*z)-(b-1)**2)
check('rod ratio',(r+1)*d2-(r+b)*d1)
check('lens',(b-1)*d0-index*(r+b)*d1)
check('flux',b*b/d2-1/d1+index*r*r/d0-index+2)
