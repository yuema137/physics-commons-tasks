"""Exact checks for the negative-eta logarithmic OT family; SymPy 1.14."""
import sympy as s
x,y,L,N,c,g=s.symbols('x y L N c gamma')
def dx(v):
    return v.diff(x)+c/x*v.diff(L)
def dy(v):
    return v.diff(y)-c/y*v.diff(N)
def zero(name,v):
    r=s.cancel(v)
    assert r==0,(name,s.factor(r))
    print(name,'OK')
t=x-y
F=4*x*(x*x+x*L-g)
G=4*y*(-y*y+y*N+g)
h=1+(L+N)/t
U=F/(2*x*t)
V=G/(2*y*t)
zero('warp',h-(F/x**2+G/y**2)/(4*t)+g/(x*y))
zero('Ricci',-2*x**2-2*U*t+dx(F)/2-2*c*x-2*g)
zero('Ricci y',2*y**2-2*V*t+dy(G)/2+2*c*y+2*g)
zero('omega cross x',dx(V)+V/t)
zero('omega cross y',dy(U)-U/t)
alpha=dx(U)-V/t
beta=dy(V)+U/t
zero('omega trace',alpha+beta-2*(h+1))
zero('J primitive x',dx(x**2/t)+y**2/t**2-1)
zero('J primitive y',dy(-y**2/t)+x**2/t**2-1)
zero('potential psi',(U+V)/h-2*(x+y)+2*(y*L+x*N)/(t*h))
zero('potential phi',(y*U+x*V)/h-2*x*y-2*g/h)
zero('Maxwell difference',dx(F*dx(h))+dy(G*dy(h))+2*t*(h*h-1-(alpha-beta)**2/4))
# Independent Maxwell equation in 5D. Covectors are components along (time,psi,phi).
Hinv=s.Matrix([[0,0,0],[0,x*x/F+y*y/G,-x/F-y/G],[0,-x/F-y/G,1/F+1/G]])/t
shift=s.Matrix([1,0,0])
omega=s.Matrix([0,U+V,y*U+x*V])
dual=s.Matrix([0,0,1/(2*x*y)])
for i in [1,2]:
    zero('omega dual '+str(i),(Hinv*omega-dual)[i])
inv=Hinv-dual*shift.T-shift*dual.T+g/(x*y)*shift*shift.T
pot=s.Matrix([1/h,-2*(y*L+x*N)/(t*h),2*g/h])
fx=(h*F*inv*pot.applyfunc(dx).applyfunc(s.factor)).applyfunc(s.factor)
fy=(h*G*inv*pot.applyfunc(dy).applyfunc(s.factor)).applyfunc(s.factor)
for i in range(3):
    zero('Maxwell '+str(i),dx(fx[i])+dy(fy[i]))
z,p=s.symbols('log2 p')
k=(p-1)/((p-2)*(3-4*z))
a=2*(k*z-1)
r=2*k*(3*z-2)/(k*(3-4*z)-1)
d1=1-k+a
d2=-(4-2*k+a)
d0=r*r+k*r+a
zero('rods',(r+1)*d2-(r+2)*d1)
zero('index',d0-p*d1*(r+2))
zero('flux',4/d2-1/d1+p*r*r/d0-(p-2))
zero('G second endpoint',1+a/2-k*z)
zero('boundary determinant',16*(-g*y*(N-y)-g*g)+4*g*G/y)
