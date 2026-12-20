"""Reference solution: centre power series (Picard on truncated series, mpmath) + RK4 with Richardson."""
import sys, mpmath as mp
sys.path.insert(0, "/Users/yuema137/openphysics-bench/research/vlasov/oscillation-threshold/rigorous")
from steady import SteadyState
from flint import arb
mp.mp.dps = 40
kstr = sys.argv[1]; from fractions import Fraction as _F; _q = _F(sys.argv[2]); k = mp.mpf(_q.numerator)/_q.denominator
n = k + mp.mpf(3)/2
c = 4*mp.sqrt(2)*mp.pi*mp.gamma(k+1)*mp.gamma(mp.mpf(3)/2)/mp.gamma(k+mp.mpf(5)/2)
NT = 30
# y = sum Y[j] s^j, s = r^2;  y^n via series power;  Lane-Emden: (1/r^2)(r^2 y')' = -4 pi c y^n
def powser(Y, e, N):
    # P = Y^e, Y[0]=1: P' Y = e Y' P  (J.C.P. Miller)
    P = [mp.mpf(1)] + [mp.mpf(0)]*(N-1)
    for j in range(1, N):
        s = mp.mpf(0)
        for i in range(1, j+1):
            s += (e*i - (j-i))*Y[i]*P[j-i]
        P[j] = s/j
    return P
Y = [mp.mpf(1)] + [mp.mpf(0)]*(NT-1)
for it in range(NT):
    P = powser(Y, n, NT)
    # Delta(s^j) = (2j)(2j+1) s^{j-1}  => Y[j] (2j)(2j+1) = -4 pi c P[j-1]
    Y = [mp.mpf(1)] + [-4*mp.pi*c*P[j-1]/((2*j)*(2*j+1)) for j in range(1, NT)]
P = powser(Y, n, NT)
def centre(r):
    s = r*r
    y = sum(Y[j]*s**j for j in range(NT))
    # m = 4 pi c int t^2 y^n = 4 pi c sum P[j] r^{2j+3}/(2j+3)
    m = 4*mp.pi*c*sum(P[j]*r**(2*j+3)/(2*j+3) for j in range(NT))
    return y, m
r1 = mp.mpf('0.05')
print("series tail |Y[NT-1] r^(2NT-2)| =", mp.nstr(abs(Y[-1])*r1**(2*NT-2), 5))
def rk(N, rend):
    y, m = centre(r1); h = (rend - r1)/N; r = r1
    F = lambda r, y, m: (-m/r**2, 4*mp.pi*r**2*c*y**n)
    for i in range(N):
        k1 = F(r, y, m); k2 = F(r+h/2, y+h/2*k1[0], m+h/2*k1[1]); k3 = F(r+h/2, y+h/2*k2[0], m+h/2*k2[1]); k4 = F(r+h, y+h*k3[0], m+h*k3[1])
        y += h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); m += h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); r += h
    return y, m
ss = SteadyState(kstr)
for rv in ['0.001', '0.01', '0.05']:
    y, m = centre(mp.mpf(rv)); yr, mr = ss.eval_point(arb(rv))
    print(rv, "series y", mp.nstr(y, 18), yr.str(16), yr.contains(arb(mp.nstr(y, 35))), "| m", mp.nstr(m, 18), mr.str(16), mr.contains(arb(mp.nstr(m, 35))))
for rv in sys.argv[3].split(","):
    rend = mp.mpf(rv)
    a1 = rk(1000, rend); a2 = rk(2000, rend)
    y = a2[0] + (a2[0]-a1[0])/15; m = a2[1] + (a2[1]-a1[1])/15
    yr, mr = ss.eval_point(arb(rv))
    print(rv, "RK y", mp.nstr(y, 18), "(diff12 %s)" % mp.nstr(a2[0]-a1[0], 3), yr.str(16), yr.contains(arb(mp.nstr(y, 35))),
          "| m", mp.nstr(m, 18), mr.str(16), mr.contains(arb(mp.nstr(m, 35))))
