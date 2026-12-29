"""Ball computations for PC-90048; see proof for dependencies."""
import sys
from flint import arb as R, ctx

if not __debug__:
    raise RuntimeError("enable assertions")

ctx.prec=130
pi=R.pi()
if sys.argv[1:]==['nodes']:
    for i in range(1025):
        if i%512==0:
            print(*[(10**9,0),(0,10**9),(-10**9,0)][i//512])
        else:
            s,c=(pi*i/1024).sin_cos()
            print(*(int((v*10**9).floor().unique_fmpz()) for v in (c,s)))
    sys.exit()

from bound.local import Model,modes
ctx.prec=130
ref=Model(False)
h,L,G,alpha,sigma=map(R,['.000020','1.2','33','24.024','1.001'])
tau=R('6.3e-8')
target=R('65.739399')
gap=R('65.73974')+tau-target+tau/8
Dmax=pi*(R('65.739737')-target)/3200
assert R('65.73939')+tau<target and Dmax<R('3.4e-7')
assert R('3.141592653')<pi<R('3.141592654')


def certify(a,b,test,depth=0):
    if test(a.union(b)):
        return 1
    if depth>=36:
        raise ArithmeticError((a,b))
    c=(a+b)/2
    return certify(a,c,test,depth+1)+certify(c,b,test,depth+1)


def negative(x):
    k=ref.amplitudes(modes(x*x,False)[0])
    return k[0]+sum(map(abs,k[1:]))-ref.level+R('.0027') < (x-R('.895') if x<R('.92') else R('.973')-x)


def center(s):
    k=ref.amplitudes(modes(s,False)[0])
    return k[0]-sum(map(abs,k[1:]))-ref.level>R('.008')


def patch(x):
    k=ref.amplitudes(modes(x*x,False)[0])
    cap=sum(i*i*z.max(R(0)) for i,z in enumerate(k[1:],1))
    return (k[1]>R('.015') and cap<R('.021') and
            sum(k)-ref.level+16*(x-R('.934'))**2>R('.02052'))


print('center and patch',certify(R(0),R('.18'),center),certify(R('.899'),R('.969'),patch))
print('negative bands',certify(R('.887'),R('.895'),negative),certify(R('.973'),R('.981'),negative))
assert R('.07')+Dmax/(pi*(R('.008')-R('.0027')))<R('.071')
assert R('.899')-R('.047')>R('.85')
assert R('.899')-2*R('.047')>R('.18').sqrt()
rat=R('.047')/(R('.85')-R('.047'))
assert sigma-sigma**3*rat**2/6>1 and sigma*rat+R('1.4')<R('1.5')
assert 1/R(24)-R('1.4')**2/720>1/R(26)
assert 32+R('.028')/R('.899')**2<G and L/R('.899')+R('.02')/R('.899')**2+R('.028')/R('.899')**2<G


for depth,limit,rmax in [('.008','.005',None),('.0015','.001','.0415'),('.0025','.002','.047')]:
    t,z=R(depth),R(limit)
    assert R('.075')/(2*R('.887'))<R('.05')
    assert 2*z<R('.004')+t and R('.081')-z>R('.075')
    neg=2*R('.075').sqrt()*z*z.sqrt()*(2*t/3-2*R('1.05')*z/5)
    if rmax is None:
        loss=Dmax
    else:
        r=R(rmax)
        loss=h*(16*(h*(r+h)).sqrt()*(R('.0193')+L*h)+pi*L*h*(r+2*h/3)
                +(alpha*r-1).max(R(0))*2*pi*r*R('.0193'))
    print('cap',depth,neg,loss)
    assert neg>loss


def tiny(q):
    r=q*h
    t=(R('.3')*(q-2)).max(R(0)).min(R(1))
    J=4*(2*(q+t)*(1+t)**3).sqrt()
    z=2*q*t+t*t-2*alpha*q*r
    return ((J-pi*z).max(R(0))+(pi**3/6*z.max(R(0))*(L+G*r)*r+
            L*h*(J+pi*t*t*(q+2*t/3)))/R('.0176'))<R('9.6')


def medium(r):
    u=1-alpha*r
    B=16*(h*(r+h)).sqrt()
    if not (u>0 and 2*pi*r*u>B):
        return False
    bound=R(512)/3*h.sqrt()*(r+h)*(r+h).sqrt()*(G+L/r)/(u*u)+pi*L*(r+2*h/3)+L*B
    return bound<R('9.6')*R('.0176')+3200*r*r


assert pi*(1+2*alpha*h)<R('9.6')
print('small and intermediate',certify(R(1),R(8),tiny),certify(8*h,R('.027'),medium))
delta=2*(8*gap/1600).sqrt()+R('.00004')
epsilon=R('.01')*(2*sigma*R('.047'))**2/(6*R('.899')**2)*pi*R('.071')
for a in map(R,['.0176','.0187','.0193']):
    assert delta<R('.0027')
    assert R('.02052')-a-R('.0005')**2*26/(4*R('.015'))>delta
    assert (a/16).sqrt()+h<R('.035') and a<R('.01')*R('1.4')**2
    assert 4*a*(16+R('.01')/R('.899')**2)<L*L
    mass=pi*R('.934')*a*a/R('.8')
    charge=24*h*(mass-Dmax-epsilon)-h*h*(3000*R('9.6')*a+3200*R('.071'))
    print('height, pad, charge, budget',a,delta,charge,Dmax)
    if a<R('.019'):
        delta=2*(9*(gap-3200*charge/pi)/1600).sqrt()+R('.00004')
    else:
        assert charge>Dmax
