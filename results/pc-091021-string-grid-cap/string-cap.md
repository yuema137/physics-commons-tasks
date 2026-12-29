# The grid optimum is finitely determined: exclusion of the adjacent-block endpoint

This is a partial result for [PC-91021](https://github.com/OpenRSI-Foundation/physics-commons/issues/8965). I use the limiting formulations of [Zhang and Cui, sections 2, 7–10 and 14](https://github.com/DelicateNorman/string-damping-band/blob/197e8313c6a1ef9a0762639709bc808eb4655e63/proof.tex). Their tail bound applies **below** the proper-block cap, with a cutoff diverging at the cap. The [finite-height result](https://github.com/OpenRSI-Foundation/physics-commons/issues/10589) treats bounded forbidden sets and excludes one nonconvex design; the [planar certificate](https://github.com/OpenRSI-Foundation/physics-commons/pull/12182) supplies a lower bound, not a cutoff for the optimization.

**Result.** For every allowed length triple and every area-one planar lattice with $V_2\ge 6\pi/5$, there is a **uniform** $\eta>0$ such that
$$
 A V_2\le p(\ell)-\eta .
$$
In particular the grid optimum, which exceeds this threshold by section 11 of the fixed note, is attained away from the endpoint. In reduced bases finitely many integer pairs suffice for the entire high-score grid optimization. There is a terminating exact algorithm for $C_{\rm grid}/\pi$, which is real algebraic. This is a finiteness result, not a practical complexity bound or a computation of that number. It does not prove the corresponding endpoint exclusion in three dimensions or decide equality.

## The two unequal sides of a resonance

Reflect so $x\ge z$, where $x+y+z=1$ and all lengths are at least $1/5$. Write $h=\pi A$, and use the matrix multiplied by $A$:
$$
 H+i\operatorname{diag}(d_1,d_2,d_3),\quad
 d=h(u/x,-(u+v)/y,v/z),\qquad
 H=\begin{pmatrix}a&-1/\sqrt{xy}&0\\-1/\sqrt{xy}&b&-\sqrt D\\0&-\sqrt D&c\end{pmatrix},
$$
where $a=1/x,b=2/y,c=1/z,D=1/(yz)$. Let $m(u,v)$ be its smallest eigenvalue real part. Then $A V_2=\min(p,\inf_{\Gamma\setminus0}m)$, where the lower eigenvalue of the first two coordinates is
$$
 p=2/(2x+y+\sqrt{4x^2+y^2}).
$$
Put $T=a+b-2p$, $w=(b-p)/T$; the normalized lower eigenvector has squared entries $w,1-w$.

The linear coordinates $X=d_1-d_2,\ R=d_3-d_2$ give a lattice of area $J=h^2/(xyz)$. Consider bounded $s=XR$ as $|R|\to\infty$. Subtract $i d_2 I$ and eliminate coordinate three at spectral parameter $\lambda$ near $p$. The two-by-two matrix before subtracting $\lambda I$ is the first principal block plus
$$
 \operatorname{diag}\left(i s/R,-D/(c+iR-\lambda)\right)
 =i\operatorname{diag}(s,D)/R-
 \operatorname{diag}(0,D(c-\lambda))/R^2+O(|R|^{-3}).
$$
At $1/R=0$ the reduced characteristic equation has a simple root $p$, hence a branch $\lambda=p+O(1/R)$, uniformly for $s$ in a compact interval by the implicit function theorem. Its real part is
$$
 p+\frac{1-w}{R^2}\left[\frac{w(s-D)^2}{T}-D(c-p)\right]+O(|R|^{-3}).
$$
Indeed the first diagonal correction in the eigenbasis is imaginary at first order; the squared off-diagonal term $-w(1-w)(s-D)^2/R^2$ is divided by the signed gap $-T$. Replacing $\lambda$ by $p$ in the second-order term costs only third order.

Consequently at cap attainment no sequence with $|R|\to\infty$ can have $XR/J$ converging into
$$
 (-U,V),\qquad
 U=\frac{x}{h^2}(r-1),\quad V=\frac{x}{h^2}(r+1),\quad
 r=\sqrt{(1-pz)yT^2/(b-p)} .
$$
Here $Dr=\sqrt{D(c-p)T/w}$. This restriction concerns only limiting products; it does not assume a hyperbola is contained in the finite-offset forbidden set.

## A planar obstruction

For a planar lattice of area $J$ such avoidance is impossible if
$$
 U>0,\qquad V>\frac{1+U}{1+3U}. \tag{1}
$$
A vertical vector gives product zero by multiples. Otherwise write a basis as $(f,g),(f\alpha,k)$ with $\alpha$ irrational and $|f(k-\alpha g)|=J$. For the regular continued fraction convergents $p_n/q_n$ take $q_n$ times the second vector minus $p_n$ times the first. Then $|R|\to\infty$ and
$$
 XR/J=\pm q_n(q_n\alpha-p_n)+o(1)
$$
with fixed orientation sign. The signs alternate and the absolute main terms are
$$
 \theta_n=\frac1{a_{n+1}+[0;a_{n+2},\ldots]+[0;a_n,\ldots,a_1]},
$$
by substituting the complete quotient in the convergent formula and using the consecutive determinant of absolute value one. Thus on the negative parity $\liminf\theta_n\ge U$ and on the positive parity $\liminf\theta_n\ge V$, by boundedness and subsequence extraction. On the positive parity both neighboring indices are negative parity, so for any $0<e<U$ eventually $a_n,a_{n+2}\le 1/(U-e)$. Each fractional tail in the denominator is then at least $(U-e)/(1+U-e)$. Since $a_{n+1}\ge1$, sending $e$ to zero contradicts (1).

## Uniform check over the length simplex

At the stipulated score $h\le 5p/6$. It suffices to check (1) replacing $x/h^2$ by $36x/(25p^2)$, since the right side decreases with $U$. Here is the full rational certificate (Python 3.9+, assertions enabled). Lowercase letters in `check` are lower endpoints, uppercase upper endpoints; `p` bounds $p$ above and `low` below. The square-root truncation error is less than $10^{-8}$. The initial rectangle covers the ordered simplex since $z\le(1-y)/2$. The only discarded boxes have incompatible bounds on $x$. On every accepted box `T` is a positive lower bound and `r` is rounded down, so `u,v` bound the two widths below once `u` is positive.

```python
from fractions import Fraction as F
from math import isqrt

def root(v):
    return F(isqrt((v * 10**16).__floor__()), 10**8)

def check(y,Y,z,Z,n):
    x,X = max(z,1-Y-Z), 1-y-z
    if x > X:
        return 0
    p = 2/(2*x+y+root(4*x*x+y*y))
    T = 1/X+2/Y-2*p
    if p*Z < 1 and T > 0:
        low = 2/(2*X+Y+root(4*X*X+Y*Y)+F(1,10**8))
        r = root((1-p*Z)*y*T*T/(2/y-low))
        k = F(36,25)*x/(p*p)
        u,v = k*(r-1),k*(r+1)
        if u > 0 and v > (1+u)/(1+3*u):
            return 1
    assert n > 0, (x,y,z)
    m,h = (y+Y)/2,(z+Z)/2
    return sum(check(a,b,c,d,n-1) for a,b in ((y,m),(m,Y))
               for c,d in ((z,h),(h,Z)))

print(check(F(1,5),F(3,5),F(1,5),F(2,5),16))
```

This proves strict nonattainment of the cap at every high-score planar design.

## Why a finite algorithm follows

Use a positively oriented reduced basis $B=(b_1,b_2)$ with determinant one, $|b_1|\le |b_2|$ and $2|b_1\cdot b_2|\le |b_1|^2$. Then $|b_1|^2\le2/\sqrt3<2$. We give explicit coarse compact bounds to make the termination argument effective. Write $t=A V_2\ge6h/5$. The section 9 ellipse inequality, by passage from below, gives
$$
 t\le h^2 b_1^\top (I-tJ_0)^{-1}b_1,\qquad
 J_0=\begin{pmatrix}x(1-x)&-xz\\-xz&z(1-z)\end{pmatrix}.
$$
Here $p\le 2/(1+1/\sqrt2)<6/5$ by $x\ge z$, and $J_0$ is positive with trace at most $1/2$. Hence $6h/5\le (5/2)h^2|b_1|^2$, so $1/5\le h\le1$, $|b_1|\ge1/2$ and $|b_2|\le3$ by the angle bound. These closed restrictions give a compact semialgebraic parameter box with the length and reduction constraints.

On this box every high-score design has some nonzero integer pair $j$ with $m(Bj)<p$ by the obstruction above. Every lower-score design has either $p<6h/5$ or some $m(Bj)<6h/5$. Thus the following **open** tests cover the box as $N$ runs through positive integers:
$$
 p<6h/5\quad\text{or}\quad
 \exists\,0<\|j\|_\infty\le N:\quad
 m(Bj)<6h/5\ \text{ or }\ m(Bj)<p-1/N .
$$
They increase with $N$, so one finite $N$ covers. Find it by testing coverage in real closed fields: use positive algebraic square roots and split the complex characteristic equation into real and imaginary parts. On high-score designs this gives the asserted common gap $\eta=1/N$.

For clarity, even a design passing just the finite high-score tests through this $N$ has truncated minimum below $p-1/N$. No distant point can lower it: section 8 applied to $H+i\operatorname{diag}d$ gives, for $m\le p-1/N$, detuning range at most $2\sqrt{500N}$ since $\max H_{ii}\le10$ and $H_{12}^2+H_{23}^2\le50$. The weighted mean is zero and $h\ge1/5$, so $|u|,|v|\le10\sqrt{500N}$. Since the entries of $B^{-1}$ have modulus at most three, include all pairs through $\max(N,\lceil60\sqrt{500N}\rceil)$. Maximizing the finite minimum divided by $h$ subject to the high-score threshold now gives exactly $C_{\rm grid}/\pi$ by compactness and real quantifier elimination.

The planar argument uses consecutive approximants in a full area-one lattice. A general unit slab need not project to such a lattice, and the finite cutoff just proved cannot be imposed on that side of the comparison.
