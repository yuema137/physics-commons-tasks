from flint import arb, ctx
from fractions import Fraction as F
import importlib
import sys
import time

base = importlib.import_module("2737_diag")
power = importlib.import_module("2737_sign").cheb_power
ctx.prec = 288
pi = arb.pi()
rows = [[v*3**j for j,v in enumerate(power(row))] for row in base.data]


def bounds():
    a = [F(sum(map(abs,col)),2**46*48**(k+1)) for k,col in enumerate(zip(*rows))]
    if sum(a) >= F(45,1000) or sum((i+1)*v/48 for i,v in enumerate(a)) >= F(12,10000):
        raise ArithmeticError("disk")


def gauss(n, log=False):
    for i in range(n):
        x,w = arb.legendre_p_root(n,i,weight=True)
        l = arb(0)
        if log:
            l = -1+sum((-1)**(k+1)*(2*k+1)*x.legendre_p(k)/(k*(k+1)) for k in range(1,n))
        yield (1+x)/2,w/2,w*l/2


def quadrature():
    for lo,hi,n in [(0,1,72),(1,4,60),(4,12,40),(12,24,40),(24,48,40)]:
        for q,w,l in gauss(n,lo==0):
            a = lo+(hi-lo)*q
            for sign in (1,-1):
                d = a*sign
                x = d.exp()
                h = 4*d-2*abs((2*d).expm1()).log()
                if not lo:
                    h += 2*a.log()
                yield d,x,1/(x-1),1/(x+1),h,w*(hi-lo),l


def horner(c,y):
    t = c[-1]
    for a in c[-2::-1]:
        t = t*y+a
    return t


def phi(x):
    return (1+x*x).log()-2+2*x.atan()/x


def local(c,y,rule):
    p = horner(c,y)
    r = 1+y*p
    ans = arb(0)
    for d,x,inv,plus,h,w,l in rule:
        t = y/(1-d*y)
        b = 1+t*horner(c,t)
        z = x*b-r
        a = b.atan()/b
        j = h+2*((1+b*b).log()-2+2*a)-phi(z*inv)-phi(z*plus)
        k = x*(z*j-4*r*(1-a))
        if d>0:
            k += (r*r-1)*2*b/(1+b*b)
        ans += w*k-2*l*x*z
    return ans


def anchor(p,lam,rule):
    end = arb(125)+arb(2).log()
    ans = arb(0)
    for i in range(252):
        for t,w,_ in rule:
            h = 1/((i+t)*end/252).cosh()
            q = 3/(3-h.log())
            b = 2*h*(1+q*base.clenshaw(p,2*q-1)/3)
            sh,ch = (b/2).sinh_cosh()
            ans += w*2*h*(-lam*b).exp()*(1+sh*ch/(h*h+sh*sh))
    return ans*end/252


def test(index,rule,arule,mrule,n):
    x = (arb(index)/480).cos_pi()
    s = (1+x)/2
    c = [base.clenshaw(row,x)/2**46 for row in zip(*rows)]
    p = [base.clenshaw(row,x)/2**46 for row in zip(*base.data)]
    a = anchor(p,5*s/(1+4*s),arule)
    worst = arb(0)
    for i in range(n+1):
        y = (1+(arb(i)/n).cos_pi())/256
        dy = arb(1)/128-y
        corr = arb(0)
        for t,w,_ in mrule:
            q = y+t*dy
            z = horner(c,q)
            corr -= w*z*z/(1+(1+q*z)**2)
        z = horner(c,y)
        rem = local(c,y,rule)-pi/2+2*c[0]-z*(2+y*z)*(1+y*(a-128+dy*corr))
        if not abs(rem/(4*pi)) < arb(54)/10**12:
            raise ArithmeticError((index,i,rem/(4*pi)))
        worst = worst.max(abs(rem/(4*pi)))
    print(index,worst,time.strftime("%H:%M:%S",time.gmtime()),flush=True)


if __name__ == "__main__":
    bounds()
    rule = list(quadrature())
    arule = list(gauss(56))
    mrule = list(gauss(32))
    n = int(sys.argv[1])
    for j in map(int,sys.argv[2:]):
        test(j,rule,arule,mrule,n)
