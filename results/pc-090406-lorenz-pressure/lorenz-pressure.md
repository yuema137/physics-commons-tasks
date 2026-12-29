# A short-clock upper bound for the Hausdorff dimension of Tucker's Lorenz attractor

For [PC-90406](https://github.com/OpenRSI-Foundation/physics-commons/issues/3457) I obtain the partial enclosure
$$
 2\le\dim_H\Lambda\le 2093/1000.
$$
The new side is the upper bound. This addresses milestones 2 and 3, not 5. The key is to use inverse-time pressure on the **flow** attractor, not a nonsingular approximation to the return map. The only additional numerical claim required here is that from Tucker's section one cannot return downwards for half a unit of time. The included integer check does not need to integrate any orbit through the equilibrium neighborhood to its next return.

**Baseline and dependencies.** The Lyapunov-dimension upper bound of [Leonov et al.](https://arxiv.org/abs/1508.07498) is about 2.40131. The [official records](https://openrsi.foundation/openrsi-physics/commons/p/PC-090406/) distinguish the narrower computed enclosure of PCR-3799 from a certified theorem and flag a counterexample to (4c) of PCR-3756. Neither graph, horseshoe inclusion nor interval solver is used here. The half-time check has a precedent in PCR-3756 on its coarsened section; our contribution is the entropy-to-dimension argument and its application on the original section, not priority for that time scale.

I use W. Tucker, *A rigorous ODE solver and Smale's 14th problem*, Found. Comput. Math. 2 (2002), 53–117, [author's paper, code and ResultFile](https://pi.math.cornell.edu/~warwick/main/rodes.html), for the geometric Lorenz description, including the original trapping section and stable-leaf quotient. See also [Araújo and Melbourne, §4.1](https://arxiv.org/abs/1504.04316) for the application of the geometric Lorenz and singular-hyperbolicity results to this flow. As usual we use the entropy variational principle, Abramov's suspension formula, Ruelle's inequality and the variational principle for continuous topological pressure. All logarithms are natural.

## 1. Entropy in flow time

Here are the precise geometric inputs. The return section $N$ in Tucker's construction consists of two symmetry-related bands at $z=27$ (Tucker §5.2), cut by the local stable manifold of the origin. The contracting stable leaves give the expanding one-dimensional quotient described in the paper (the paragraph beginning “The singular map f induced by taking quotients”). It has two monotone branches separated by the singular leaf, with uniform exponential expansion of iterates on continuity intervals. Equivalently, retaining both bands, from each band there are two choices across the cut, each with a fixed destination band. Retaining the initial symmetry label does not add one bit at every step. This uses the **original** geometric return, not a new partition by numerical rectangles.

For clarity, in that description nonsingular recurrent dynamics is represented by return trajectories: successive section points and the elapsed time since the last hit specify a flow point. The excluded stable and unstable separatrices carry no recurrent probability off the equilibrium. In the geometric construction regular passages outside the local equilibrium block take bounded time on compact pieces away from the cut; the two infinite ends of a singular passage are asymptotic to the equilibrium. Equivalently one can take the closure of the regular suspension: a limit with unbounded time to or from the section lies on a separatrix or at the equilibrium, by the local saddle passage. Thus an ergodic flow probability other than the equilibrium is represented by suspension of a return probability with finite mean roof (induce on a positive-measure small flow box over the section). No bounded **upper** roof is assumed.

The return entropy is at most $\log 2$. Indeed the first $n$ branch choices, plus at most the initial band, give at most $2^{n+1}$ intervals in the quotient. Their diameters tend uniformly to zero by expansion, so the itinerary partition generates there. Stable fibers add zero entropy: for instance in the natural extension the entire past of the quotient specifies the present point, since the possible images from $n$ steps back on one leaf have diameters tending to zero by uniform contraction of bounded local fibers. This applies on the full-measure domain of bi-infinite returns; preimages of the cut do not support such returns.

Section 3 proves the roof is at least $1/2$. Abramov's formula now gives
$$
 h_{\rm top}(\Phi_1|\Lambda)\le 2\log 2<7/5 . \tag{1}
$$
For the passage from flow probabilities to time-one entropy, average any time-one invariant probability under the flow over $[0,1]$: entropy is unchanged by conjugacy and affinity under invariant mixtures. Then use flow ergodic decomposition. The equilibrium contributes zero.

## 2. Inverse Bowen balls and stable pressure

Write $D=41/3$, the negative divergence. Let $E^s\oplus E^{cu}$ be the singular-hyperbolic dominated splitting, with one uniformly contracting direction and uniform area expansion on the two-plane. Fix a sufficiently large integer $m$ and set $g=\Phi_{-m}$, $a(x)=\log\|Dg_x|E^s_x\|$. This continuous function is strictly positive. By domination we may take
$$
 \|Dg_x|E^{cu}_x\|< e^{a(x)}/4 .
$$
The inverse maps need only be defined near the compact invariant set.

We claim that negative pressure $P_g(-s a)<0$ implies $\mathcal H^{2+s}(\Lambda)=0$ for $s>0$. Fix a sufficiently small $\eta>0$ so the pressure remains negative after adding $s\eta$, and $\min a>\eta$. In an inverse Bowen ball centered at $x$ with orbit distances below $\epsilon$ at steps $0,\ldots,n$, decompose differences of two points at step $j$ in the splitting at $g^j x$, using the maximum of the two component norms. The projections are uniformly bounded. If the stable component dominates, it continues to dominate at the next step and grows by at least $e^{a(g^j x)-\eta}$. Indeed the difference of images equals the derivative at the center applied to the difference plus an error at most $o_\epsilon(1)$ times its norm, by uniform continuity of the derivative on a neighborhood. Domination gives the cone assertion. It follows that for every pair in this ball, either its initial stable component is no larger than its two-plane component or its initial norm is at most
$$
 C\epsilon r_n(x),\qquad r_n(x)=\exp[-S_n a(x)+n\eta].
$$
Partition the initial two-plane projection into squares of side $\epsilon r_n$. Over each square all the points have diameter $O(\epsilon r_n)$ by the alternative. There are at most $C r_n^{-2}$ squares. A maximal separated set for times $0,\ldots,n$ covers by these Bowen balls, and its total $(2+s)$-cost is at most
$$
 C_\epsilon\sum_x\exp[S_n(-s a+s\eta)(x)] .
$$
For sufficiently small fixed $\epsilon$ this tends exponentially to zero by the separated-set definition of pressure (one extra time step changes the potential sum by a bounded amount). Diameters vanish uniformly. This proof covers the equilibrium and all orbits approaching it without any bounded distortion assumption at the cut.

For every ergodic $g$-invariant probability $\mu$,
$$
 \int a\,d\mu \ \ge\ mD+h_\mu(g).
$$
Indeed the left side is minus the stable exponent of $g^{-1}$. By the determinant identity it equals $mD$ plus the sum of the two forward center-unstable exponents. Off the equilibrium one exponent is zero: the vector field is transported to itself along the orbit and returns to comparable nonzero magnitude along a recurrent subsequence; its exponent exists by Oseledets. The other is positive by sectional expansion, hence bounds forward entropy by Ruelle's inequality. At the equilibrium only positivity of the sum is needed. Therefore
$$
 P_g(-s a)\le m[(1-s)h_{\rm top}(\Phi_1|\Lambda)-sD]\qquad(0<s<1).
$$
At $s=93/1000$ this is strictly negative since $907\cdot7/5<93\cdot41/3$. The lower bound 2 is the standard one: a regular local unstable curve of a hyperbolic periodic orbit in the attractor lies in the trapping attractor by backward confinement, and flowing it for a short interval gives a smooth two-dimensional patch. Such an orbit also follows from the expanding locally eventually onto quotient with contracting return fibers (or the regular horseshoe in [Rego and Varandas](https://arxiv.org/abs/2610.13160)).

## 3. Half-time certificate

Run with Python 3 and the unmodified output of Tucker's published computation:

```
curl -fsSL https://pi.math.cornell.edu/~warwick/main/rodes/ResultFile | python3 lorenz_clock.py
```

Expected output: `7859` (accepted subrectangles). The companion `lorenz_clock.py` has SHA-256 `d94146312d3127477e15048e30252219b7ab3da9d3b60ee016bf8a72e200069c`. The script checks the input digest. Only the first three integer fields of each of 7259 lines are used, not the computed images or floating-point estimates. As in `grid_to_box` and `iterate_to_parcel` in Tucker's `programs.tar`, the grid coordinates $(u,v,P)$ designate closed intervals $(u\pm1)/2^P,(v\pm1)/2^P$ at height 27. The other band follows by symmetry. With these coordinates denoted by $a,b$, the ordinary Lorenz coordinates are
$$
 x=a+b,\qquad y=(9x+\sqrt{1201}(a-b))/20 .
$$
This follows by diagonalizing the first two linear equations at zero in Tucker's normalization. The initial center uses the midpoint and $34.6554469$ in place of the radical; squaring bounds the latter between this decimal and $34.6554470$. For $|a|,|b|\le5$ the radius allowance $10^4/10^{10}$ covers this and integer truncations. The two matrix columns have norms less than 4 and 3, respectively. Failed enclosures are bisected with both closed halves retained; exceeding the depth limit is an error.

For completeness the following explains all time-step rounding. Work in units $1/S$, $S=10^{10}$, and normalized step variable $0\le u\le1$ representing time $u/N$, $N=200$. The three integer coefficient arrays divided by $S$ give a degree-four polynomial $P(u)$, starting at the current center. For each coefficient through degree three in $P'-F(P)/N$ the component error is at most $(i+1)/S$ by integer floor division in the Taylor recurrence. The total contribution in units $1/S$ is at most 30. For degrees four and above the omitted quadratic products are bounded by the absolute convolution tail in `err`, and the linear terms by $(38|X_4|+11|Y_4|+3|Z_4|)/N$ in integer units. Each floor plus one rounds upwards. Thus $\mathrm{err}/S$ bounds the Euclidean defect throughout.

For an error vector $e$, the quadratic part of $F(P+e)-F(P)$ dotted with $e$ vanishes identically. The symmetric Jacobian at $P$ has diagonal $(-10,-1,-8/3)$ and only off-diagonals $(38-P_z)/2,P_y/2$ in the first row and column. The Schur complement shows that `L` in the script bounds its largest eigenvalue: the test uses coefficient sums bounding both off-diagonals over the entire step. Consequently the maximum error in integer units satisfies $E\le r+\mathrm{err}+(L/N)E$, where $r$ is the input radius. The ceiling `R` therefore bounds the whole step and its endpoint, whose center is exactly the coefficient sum. No floating-point operation is used.

If the resulting tube can meet $z=27$, the code bounds $xy$ there by its center product plus or minus $|x|f+|y|e+ef$ in scaled units, where $e,f$ bound horizontal coordinate changes. It requires strict separation from 72, the zero of $\dot z$ on that plane. The first step must allow only negative crossing direction. During the initial run of negative-only steps the orbit cannot return to the plane from below. After that run the code permits only no intersection or positive-only direction, excluding every downward return. One hundred steps cover $[0,1/2]$. This is a finite-time exclusion, not a numerical extrapolation of an unbounded return time.

### Reproducible source: `lorenz_clock.py`

```python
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
```
