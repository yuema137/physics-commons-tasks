# Averaging the minor barrier for the rate-five homodyne problem

Partial result for [PC-90919](https://openrsi.foundation/openrsi-physics/commons/p/PC-090919/):
$$
 C_->0.0002806 .
$$
This improves the $1/4000$ bound and the more precise $0.000257175$
rounded-down certificate in [Zhang and Cui, submission 9473](https://github.com/OpenRSI-Foundation/physics-commons/issues/9473).
It does not determine either endpoint or their equality. The upper
construction of [Damböck, submission 10483](https://github.com/OpenRSI-Foundation/physics-commons/issues/10483)
is unchanged. The argument below uses the exterior-power comparison
of 9473, not a new construction. It retains the limiting discrete
Green-function average and integrates the logarithmic barrier against
the actual exit distribution rather than taking a tangent at the mean.

## Reduction and parameter checks

We reference the [fixed proof of 9473, from “Opposite shifts and a lower bound” through “Simultaneous comparison”](https://github.com/DelicateNorman/pc-90919/blob/2be0b6cfb665286e795cdf3820d4a98d6f41bee5/submission/proof.md).
Here are the precise inputs and changes to its parameters. Let
$c=\pi m^2$, $\lambda=5/(2\pi)$, and take any sequence of real
$m\to\infty$ with normalized feasible inputs of ranks $r=O(c)$.
After the dilation $m\Psi(mv,mw)$, the position and frequency
difference-band exterior norms are each at most $e^{-\lambda c}$
in the Fourier convention of 9473. Use
$$
 a=1.004,\quad b=1.000001,\quad \alpha=1/200000,\quad K=420000,
 \quad\varepsilon=0.000051,\quad \sigma=0.0029,\quad H=24100,
 \quad n=\lceil\sigma c\rceil .
$$
For clarity we detail why the earlier estimates apply:

* In the finite-kernel reduction the frequency intervals of width
  $b-1$ now need $2000001$ residue classes for disjoint enlargements.
  This is fixed, so the rank $R\le2000001r$ is still $O(c)$ and
  the Hilbert–Schmidt approximation error still $O(e^{-\lambda c})$.
  The inverse transform after Gaussian smoothing about the selected
  frequency cell gives an entire restriction $f(z)=B(u+z/2,u-z/2)$
  with $|f(t)|\ge c^{-C}$ at some real $|t|\le(1+a)/2$, and
  $|f(x+iy)|\le C\sqrt c\,e^{cb|y|}$. Only fixed positive smoothing
  and a fixed gap $a-1>0$ are required for this selection.
* In the real-axis Fock estimate allocate $0.49K$ instead of $0.45K$
  to real decay, leaving $0.01K$ for integration. The required tests are
  $((a-1)^2/2)/(\alpha+1/(0.49K))>\lambda$ and
  $K>2/\alpha$, $b^2/(K-2/\alpha)<\varepsilon$.
  Hence equation (11) of that proof holds: the norm at real shifts
  has exponent at most $c(-\lambda+\varepsilon)$, the global norm at
  shift height $Y$ at most $c(2b|Y|+\varepsilon)$, and the product of
  the top $n$ singular values has log at most
  $cn(-\lambda+2b|Y|+\varepsilon)+\lambda cr$.
  The exterior estimate still absorbs $O(R+n)=o(cn)$ because the
  previous strict inequalities leave exponential slack.
* The local lower-support curvature estimate (12) is used unchanged.
  The simultaneous barrier works since $H^2\sigma>4K$: at a positive
  interior maximum for size $k$ the consecutive singular ratio is at
  most $(n-k)/(n(2+H|Y|)^2)$ and the lower support minus the barrier
  has positive Laplacian. Thus evaluation at size one, with $Y=y/2$,
  gives on both sides of the scalar strip
$$
 \frac1c\log|f(\pm a+iy)|\le
 -\lambda+\varepsilon+\frac{\lambda r}{n}
 +b|y|+\frac{n-1}{c}\log(2+H|y|/2)+\frac{d_1}{c}.
$$
Here we stop before the two relaxations in the cited proof. In fact
$$
 \frac{d_1}{n}=\frac1n\sum_{j=1}^{n-1}
 \frac{n-j}{n}\log\frac{n}{n-j}\longrightarrow
 \int_0^1 -s\log s\,ds=\frac14 .
$$

## Exact averaging at an unknown interior point

For identical data on both vertical sides, the combined exit density
from $t$ at height zero in $|\Re z|<a$ is
$$
 \frac{\cos(\pi t/(2a))\cosh(\pi y/(2a))}
 {2a[\sinh^2(\pi y/(2a))+\cos^2(\pi t/(2a))]} .
$$
Indeed map the strip to the right half-plane by
$z\mapsto\exp(i\pi z/(2a))$ and add the two Poisson densities with
their Jacobians. Thus the probability of absolute height at most $u$
is $(2/\pi)\arctan(\sinh(\pi u/(2a))/\cos(\pi t/(2a)))$ for $u\ge0$.
It is smallest at the center. Both increasing height costs are
therefore bounded above in expectation by their central averages.

The Poisson comparison applies despite linear growth: extend the
right-hand side harmonically using the exit law translated in height.
This extension is at least the constant part plus $b|y|$ by symmetry
and convexity of absolute value (the log term is nonnegative).
Subtract the extension from $c^{-1}\log|f|$; the result is bounded
above for each fixed $c$. Subtract also
$\delta\cos(\pi x/(4a))\cosh(\pi y/(4a))$ for $\delta>0$,
apply the maximum principle on tall rectangles and send $\delta$
to zero. Continuity of the boundary extension follows from the
displayed distribution and its uniform exponential tails.

Writing $G$ for Catalan's constant, the central means are
$$
 v_*=\frac{8aG}{\pi^2},\qquad
 J=\int_0^\infty \frac{\log(2+Ha u/2)}{\cosh(\pi u/2)}\,du .
$$
The first follows by expanding the hyperbolic secant in exponentials.
Using the inverse-polynomial lower value at $t$ gives
$$
 C_-\ \ge\
 \frac{\pi\sigma}{\lambda}
 \left[\lambda-\varepsilon-bv_*-\sigma(J+1/4)\right].
$$
Indeed $r/m^2=\pi r/c$; take a sequence approaching any finite
liminf and use actual witnesses at the least feasible integer rank.
The argument has no grid restriction on $m$ and does not assume
attainment of a rank-constrained tail infimum.

## Rational check

`check.py` verifies $J<8.64$ by upper sums at mesh $1/512$ to 10,
using the increasing log at the right endpoint and the decreasing
sech at the left. Beyond 10 the logarithm is at most $2u$ by value
and derivative, and the sech at most $2e^{-3u/2}$. All elementary
function bounds use rational series with one-sided remainders.
The check covers the new constants, not the prior analytic lemmas.
