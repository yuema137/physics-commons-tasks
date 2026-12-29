from datetime import datetime, timezone
from flint import arb, acb, ctx
import importlib
import sys

base = importlib.import_module("2737_diag")
ctx.prec = 512
i = acb(0,1)


def derivative(p):
    a = [arb(0)]*len(p)
    for k in range(1,len(p)):
        for j in range(k-1,-1,-2):
            a[j] += (2*k if j else k)*p[k]
    return a


def geometry(t,p,dp):
    ch = t.cosh()
    q = 3/(3+ch.log())
    r = base.clenshaw(p,2*q-1)
    h = 1+q*r/3
    dh = (r+2*q*base.clenshaw(dp,2*q-1))/3
    a = 2/ch
    v = 4*(-t).exp().atan()
    return v,a*h,t.tanh()*(h+q*q*dh/3),a


def certify(index,points):
    x = (arb(index)/480).cos_pi()
    s = (1+x)/2
    lam = 5*s/(1+4*s)
    p = [base.clenshaw(row,x)/2**46 for row in zip(*base.data)]
    dp = derivative(p)
    targets = []
    for t in points:
        u,z,_,_ = geometry(t,p,dp)
        U = u+i*z
        q = z if index==480 else -(-lam*z).expm1()/lam
        targets.append((u,U,i*U/2,i*u-q,-(lam*z).exp()/(128*arb.pi()*u*u)))
    sums = [arb(0)]*len(targets)
    n = 64*(60+int(max(points).ceil().unique_fmpz()))
    for j in range(-n,n+1):
        y = acb(arb(j)/64,arb(11)/50)
        v,w,d,a = geometry(y,p,dp)
        V = v+i*w
        zeta = (i*V).expm1()
        lg = (V/2).sin().log()
        weight = a*(1+i*d)*(w if index==480 else -(-lam*w).expm1()/lam)
        for k,(u,U,h,b,f) in enumerate(targets):
            delta = V-U
            logdiff = ((v-u)/2).log()+(delta/(v-u)).log()+(delta/2).sinc().log()
            sums[k] += (weight*(logdiff-lg+h+b/zeta)).real
    for t,val,target in zip(points,sums,targets):
        result = val*target[-1]+arb(0,"4e-18")
        print(datetime.now(timezone.utc).isoformat(),index,t.str(8),result.str(15),flush=True)
        if not abs(result)<arb(64)/10**12:
            raise ArithmeticError((index,t,result))


if __name__ == "__main__":
    certify(int(sys.argv[1]),list(map(arb,sys.argv[2:])))
