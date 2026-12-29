import sympy as s
x,y,a,C,j,k,m,n=s.symbols('x y a C J K M N')
t=x-y
R=x*x-a*a
S=y*y-a*a
F=R*j
G=S*k
def X(f):
    return f.diff(x)+f.diff(j)*m+f.diff(m)*C/R
def Y(f):
    return f.diff(y)+f.diff(k)*n-f.diff(n)*C/S
def Z(f):
    return s.factor(s.cancel(f))
ax=[R*m,(x-a)*j,(x+a)*j]
by=[S*n,(y-a)*k,(y+a)*k]
p=[Z((X(i)+Y(l))/(4*t)) for i,l in zip(ax,by)]
q=[Z((i+l)/(2*t**2)-(X(i)-Y(l))/(4*t)) for i,l in zip(ax,by)]
Ric=-4*sum(p)
lam=Z((X(F*X(Ric))+Y(G*Y(Ric)))/(2*t)+4*(sum(q)**2-sum(p)**2-sum(i*i for i in q)+sum(i*i for i in p)))
B=Z(12*sum(p)*sum(q)-24*sum(i*l for i,l in zip(p,q)))
u=Z(lam+B)
v=Z(lam-B)
print('h',[Z(sum(p)/2-i) for i in p])
print('lx',Z((-Y(u)+2*B/t-X(6*(m+n)*F/t**3))/F))
print('ly',Z((X(v)-2*B/t-Y(6*(m+n)*G/t**3))/G))
print('u',Z(u))
