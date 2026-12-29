from fractions import Fraction as F
import hashlib
import sys

S = 10**10
N = 200

def step(x,y,z,r):
    X,Y,Z = [x],[y],[z]
    for i in range(4):
        d = N*(i+1)
        X.append(10*(Y[i]-X[i])//d)
        Y.append(((28*X[i]-Y[i])*S-sum(X[j]*Z[i-j] for j in range(i+1)))//(S*d))
        Z.append((3*sum(X[j]*Y[i-j] for j in range(i+1))-8*Z[i]*S)//(3*S*d))
    err = 30 + sum(abs(X[i])*(abs(Y[j])+abs(Z[j])) for i in range(5)
                   for j in range(5) if i+j>=4)//(N*S)+1
    err += (38*abs(X[4])+11*abs(Y[4])+3*abs(Z[4]))//N+1
    u,v,w = [sum(map(abs,P[1:])) for P in (X,Y,Z)]
    a,b = abs(38*S-z)+w,abs(y)+v
    L = 1
    while a*a+b*b > 4*(10+L)*(1+L)*S*S:
        L+=1
    if L>=N:
        return None
    R = ((r+err)*N+N-L-1)//(N-L)
    if R>S:
        return None
    if abs(z-27*S)<=w+R:
        e,f=u+R,v+R
        if x*y+abs(x)*f+abs(y)*e+e*f>=72*S*S:
            if x*y-abs(x)*f-abs(y)*e-e*f<=72*S*S:
                return None
            sign=1
        else:
            sign=-1
    else:
        sign=0
    return sum(X),sum(Y),sum(Z),R,sign

def check(a,b,c,d,depth=0):
    if depth>26:
        raise ValueError((a,b,c,d))
    x=int(S*(a+b+c+d)/2)
    y=int((9*x+F(346554469,10000000)*S*(a+b-c-d)/2)/20)
    r=int(S*(4*(b-a)+3*(d-c))/2)+10000
    z=27*S
    clear=False
    for i in range(100):
        out=step(x,y,z,r)
        if out is None:
            break
        x,y,z,r,sign=out
        if i==0 and sign!=-1:
            break
        if sign==-1 and clear:
            break
        if sign!=-1:
            clear=True
    else:
        return 1
    if 4*(b-a)>3*(d-c):
        m=(a+b)/2
        return check(a,m,c,d,depth+1)+check(m,b,c,d,depth+1)
    m=(c+d)/2
    return check(a,b,c,m,depth+1)+check(a,b,m,d,depth+1)

data=sys.stdin.buffer.read()
if hashlib.sha256(data).hexdigest()!='1761265eb566d74cf1118af426538d57c5389011ca73b635f956d13ceea50046':
    raise ValueError('wrong input')
rows=[]
for row in data.splitlines():
    u,v,power=map(int,row.split()[:3])
    if power!=8:
        raise ValueError('unexpected power')
    rows.append((F(u-1,256),F(u+1,256),F(v-1,256),F(v+1,256)))
if len(rows)!=7259 or not all(-5<=a<=b<=5 and -5<=c<=d<=5 for a,b,c,d in rows):
    raise ValueError('invalid partition')
print(sum(check(*row) for row in rows))
