"""Floating-point diagnostics only; the inequalities in proof.md are analytic."""
from math import cos, e, exp, expm1, fsum, log, pi, sin, sqrt


def agm(x):
    y = 1.0
    for _ in range(10):
        x, y = (x+y)/2, sqrt(x*y)
    return x


def mass(length):
    return -expm1(-length)*exp(-length/expm1(length))


def gamma(length):
    return pi*agm(exp(-length/2))/agm(sqrt(-expm1(-length)))


lo, hi = 1.0, 2.0
for _ in range(55):
    L = (lo+hi)/2
    if mass(L) < .5:
        lo = L
    else:
        hi = L
B = sqrt(expm1(L)/L)
A = B*exp(-L/2)
C = 2*B*agm(A/B)/pi
gap = B*B-A*A


def integrand(x):
    t = sqrt(A*A+gap*sin(x)**2)
    # Subtract the endpoint weights of log(sin(2x)) and integrate them exactly.
    return (C/t*log(gap*exp(-1/t**2)/(C*t**3))
            + C*(1/t-cos(x)**2/A-sin(x)**2/B)*log(sin(2*x)))


for n, step in [(1000, 1e-4), (10000, 1e-5)]:
    log_mean = pi/2*(fsum(integrand(pi*(j+.5)/(2*n)) for j in range(n))/n
                     - C*(1/A+1/B)*log(2)/2)
    G = exp(log_mean)
    previous = (mass(L+step)-mass(L-step))/(pi*e*(gamma(L-step)-gamma(L+step)))
    print(f"n={n} L={L:.10f} G={G:.10f} previous={previous:.10f} new={previous/(2*G):.10f}")
