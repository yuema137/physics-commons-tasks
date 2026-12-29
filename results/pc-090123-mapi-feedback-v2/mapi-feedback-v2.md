# A cross-density ambiguity of the carrier-resolved bottleneck test

Partial result for [PC-90123](https://github.com/OpenRSI-Foundation/physics-commons/issues/1354).
I address the **Verkamp temperature subtest** at 3.10 eV, not the Fu or
Hedley forward spectra. The [pinned checker, VERKAMP_CHECKS](https://github.com/xiaruizhan/mapi-hot-carrier-cooling/blob/2c77cca1bd32b388825731be11787fe6ff9c3e75/checker/check.py#L60-L79)
specifies 18 tests, including eight at the held-out density.
[Verkamp et al.](https://doi.org/10.1021/jacs.1c07817) report carrier-specific
cooling; fitted phonon lifetimes are not additional measured traces in
this test. [Submission 1800](https://github.com/OpenRSI-Foundation/physics-commons/issues/1800)
constrains the Fu spectral differences within one condition. Here even
the measured **cross-condition** hole onset and simultaneous electron
constraints cannot distinguish two positive energy-flow mechanisms in
a reduced kinetic class. One has phonon backflow responsible for the
plateau; the other has **zero** backflow. This is an observational
ambiguity, not evidence that either is the actual material kinetics.

## Two conservative realizations

Use excess energies in temperature units with a constant positive
effective heat capacity for each species at each density. This is a
linear thermometer closure for the reported carrier temperatures, not
a claim about Fermi-Dirac kinetic energy. Take an impulse depositing
$H_0$ at zero, all other excesses initially zero. For $k>b>0$ and
$0<w<1$ put
$$
 a=(1-w)k+wb,\qquad d=kb/a,\qquad
 c=k+b-a-d=(k-a)(a-b)/a.
$$
All rates are in inverse ps. A hot-phonon model with carrier energy
$H$, phonon energy $P$ and downstream heat $D$ is
$$
 \dot H=-aH+cP,\quad \dot P=aH-(c+d)P,\quad \dot D=dP .
$$
This is ordinary reciprocal heat exchange: the phonon/carrier capacity
ratio can be taken to be $a/c$. The measured excess is $H$. The
competing model has a fast carrier energy $X$, a protected carrier
energy $Z$ (transfer into a weakly cooling population), and heat $D$:
$$
 \dot X=-kX,\quad \dot Z=(k-a)X-bZ,\quad \dot D=aX+bZ .
$$
Here $X(0)=H_0$, and the thermometer measures total carrier excess
$X+Z$. There is no return from the lattice. Both systems preserve
nonnegativity and conserve deposited energy including $D$. In particular,
the second does not require heat to be created by an adjustable pump
tail. The closure assumes the probe counts energy in both carrier
populations with the same weight; a population-selective probe need not.

The two responses have exactly the same Laplace transform divided by
$H_0$, namely $(s+k+b-a)/[(s+k)(s+b)]$. Thus at **all** times
$$
 H=X+Z=H_0[(1-w)e^{-kt}+we^{-bt}].
$$
At $w=0$ or $1$ the response is a single exponential with $c=0$;
there is no positive return in this degenerate realization.
The equivalence holds for
arbitrary common deposition histories with fixed coefficients and after
any common linear instrument response. It is not merely a relabeling
of measured populations: in the first case substantial energy leaves
and returns across the carrier/lattice boundary, in the second the
corresponding slow energy never leaves the carriers until dissipated.
For example the integrated gross return divided by deposited energy is
$c/d$ versus zero. Splitting the excitation between independent copies
of the two mechanisms in proportions $\theta,1-\theta$ preserves every
prediction while continuously varying this return from zero to $c/d$.

More generally **every finite exponential mixture with at least two
distinct positive rates of positive weight** admits
both a parallel independent carrier-pool interpretation and a reciprocal
star with no direct carrier loss. Combine equal rates, discard zero
weights and normalize the remaining $p_j>0$ to sum to one. Let
$F(s)=\sum p_j/(s+\lambda_j)$.
Between successive negative poles it decreases from positive to negative
infinity; these exhaust its zeros $-r_i$. Hence
$$
 1/F=s+a-\sum_i R_i/(s+r_i),\qquad
 a=\sum p_j\lambda_j,\quad R_i=-1/F'(-r_i)>0 .
$$
For at least two rates, $0<\sum R_i/r_i<a$ by evaluation at zero.
Choose positive $a_i>R_i/r_i$ summing to $a$ (distribute the slack
equally), $c_i=R_i/a_i$, $d_i=r_i-c_i$. The star
$\dot H=-aH+\sum c_i P_i$, $\dot P_i=a_i H-r_iP_i$,
$\dot D=\sum d_iP_i$ realizes $F$ by elimination. Thus resolving
additional positive decay components alone need not fix the origin
of slow cooling.

The restriction is necessary. With $H(0)=1$ and all $P_i(0)=0$,
the star gives $H''(0)-H'(0)^2=\sum_i a_i c_i>0$ for any nonempty
positive reciprocal star. A single exponential gives zero instead
and can be realized by $\dot H=-\lambda H,\ \dot D=\lambda H$
without backflow.

## Endpoint-only fit and full intermediate-density score

The public bands were visible; this is a retrospective feasibility
test, not a blind forecast. Use the same two trial rates $k=5,b=0.1$
for both species and all three densities, a phenomenological fast and
slow scale, not imported LO lifetimes. Use 300 K as a model offset,
not an experimental lattice-temperature assignment. With
$\sigma=0.100/\sqrt{8\log 2}$ ps the causal unit exponential convolved
with the 100 fs FWHM Gaussian is
$$
 g_l(t)=\tfrac12\exp(\sigma^2 l^2/2-lt)
 \operatorname{erfc}[(\sigma^2l-t)/(\sqrt2\sigma)] .
$$
The forward temperature is $300+A g_k+B g_b$ with $H_0=A+B$,
$w=B/H_0$. All delays are used exactly, without alignment adjustments.
Fit **only** at 4.2 and 14 in units of $10^{19}\,\mathrm{cm}^{-3}$.
For each uncensored endpoint curve take ordinary least squares on
the three band midpoints minus 300 at 0.1, 1, 3 ps. For the sole
low-density hole censor use 650 K, the midpoint between the assumed
offset and the 1000 K ceiling, as a design value, not an observation.
Keep the **entire** nonnegative least-squares solution segment for
that convention. Interpolate $A,B$ affinely in density. No fitting
row from 9.1 enters; both carriers there are evaluated by the same
arithmetic mean rule. These reduced parameters are not independently
determined material constants.

| End density, species | A (K) | B (K) |
|---|---:|---:|
| 4.2 electron | 943.8644 | 636.3097 |
| 14 electron | 1491.4282 | 754.2333 |
| 4.2 hole | $2528.5241(1-u)$ | $364.2805u$ |
| 14 hole | 5305.9082 | 3528.8449 |

Here $0\le u\le1$. Endpoint electron predictions at 0.1, 1, 3 ps
are respectively (1500.2, 882.3, 771.4) and (1950.1, 992.7, 858.8) K.
The high hole predictions are (6999.7, 3529.6, 2914.3) K. All ten
endpoint tests pass. The withheld predictions are:

| Species | ps | K at $u=0$ | K at $u=1$ | allowed K |
|---|---:|---:|---:|---:|
| hole | 0.1 | 4421.52 | 3828.47 | 3500–6000 |
| hole | 1 | 1923.53 | 2079.62 | 1200–2000 |
| hole | 1.5 | 1820.88 | 1976.94 | 1200–2200 |
| hole | 2 | 1744.78 | 1893.85 | 1200–2200 |
| hole | 3 | 1607.13 | 1742.06 | 1200–2200 |
| electron | 0.1 | 1725.14 | 1725.14 | 1000–2000 |
| electron | 1 | 937.50 | 937.50 | 600–1200 |
| electron | 3 | 815.07 | 815.07 | 500–1100 |

Because each prediction is affine in $u$, only the 1 ps hole ceiling
cuts the family: the retained interval is $[0,0.48991885\ldots]$,
with upper endpoint $(2000-T_h(1;0))/(T_h(1;1)-T_h(1;0))$.
Thus the holdout is informative about amplitude allocation but leaves
the full $\theta\in[0,1]$ unidentified for **every** surviving member.
At $u=0$ the low-density hole curve alone is a single exponential
before convolution, with no positive return claimed. The distinction
between mechanisms then rests on the other curves, including the
held-out holes, for which both amplitudes remain strictly positive.
For $0\le u\le1/4$ all 18 predictions even admit arbitrary additive
errors up to 35 K each without changing acceptance. This is deterministic
band sensitivity, not a confidence probability. No statistical significance
is attributed to the length of the surviving interval.

At $u=1/4$ for the held-out holes one finds
$(a,c,d)=(3.36100,1.59023,0.14877)$, hence gross return about 10.69
times the input (repeated cycling) versus zero. Switch off return
($c=0$, keeping $a,d$ fixed) in the first model: the 1 ps temperature
falls to 489.7 K. In the second, removing return has no effect;
redirecting the transfer $(k-a)X$ to heat instead gives 337.3 K.
Both intact models give 1962.5 K. These are different causal
ablations despite identical measured predictions. A selective small
phonon-energy impulse into $P$ would add a carrier response per unit
impulse $c(e^{-bt}-e^{-kt})/(k-b)$ in the first model, zero for a
downstream heat impulse in the second.

### Reproduction (Python with NumPy)

```python
from math import exp, erfc, sqrt, log
import numpy as np
sigma = .100/sqrt(8*log(2))
def g(t,l):
    return .5*exp(.5*(sigma*l)**2-l*t)*erfc((sigma*sigma*l-t)/(sqrt(2)*sigma))
def row(t):
    return np.array([g(t,5),g(t,.1)])
X = np.array([row(t) for t in (.1,1,3)])
def fit(y):
    return np.linalg.lstsq(X,np.array(y)-300,rcond=None)[0]
el,eh,hh = map(fit, ([1500,900,750],[1950,1000,850],[7000,3500,2950]))
def low(u):
    return 350*np.array([1-u,u])/row(.4)
def test(u):
    h = (low(u)+hh)/2
    return np.r_[300+np.array([row(t) for t in (.1,1,1.5,2,3)])@h,
                 300+X@((el+eh)/2)]
print(300+X@el,300+X@eh,300+X@hh,300+row(.4)@low(.25))
print(test(0), test(1), (2000-test(0)[1])/(test(1)[1]-test(0)[1]))
A,B = (low(.25)+hh)/2
a = (5*A+.1*B)/(A+B)
d = .5/a
c = 5.1-a-d
print(a,c,d,c/d,test(.25)[1],*[300+(A+B)*g(1,l) for l in (a,5)])
```

This does not prove indistinguishability under a microscopic XUV or
optical lineshape model sensitive to nonthermal subpopulations. It
does not supply an SOC dispersion, the 21 intrinsic trajectories,
the 244 fs Hedley PL comparison or the Fu TA spectrum, nor does it
claim a complete benchmark pass. It isolates what the specified
carrier-temperature comparison can and cannot decide on its own.
