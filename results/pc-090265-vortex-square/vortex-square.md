# Radial time averages at superpolynomial density near the four-vortex square

**Partial result for [PC-90265](https://github.com/OpenRSI-Foundation/physics-commons/issues/2580).**
Let $\mathcal S$ be the rotation orbit of the labeled square
$(1,i,-1,-i)$ on $\Gamma_4$, and $U_r$ its Euclidean $r$-tube on
that sphere. Let $B$ be the set where the empirical time averages
fail to converge to a rotation-invariant measure. For every $m>0$,
$$
 \frac{\sigma(B\cap U_r)}{\sigma(U_r)}=O_m(r^m)
 \qquad (r\downarrow0)
$$
for normalized surface area $\sigma$. Relabeling gives the same result
for any labeled square. This concerns fixed $N=4$, not a large-$N$
limit. It does not prove zero exceptional measure in any fixed tube
or on the full sphere.

The question comes from [Caglioti and Cecchini](https://arxiv.org/abs/2607.00721v2).
Zhang and Cui's [full-torus criterion](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/ab2389311c710eef382716a386c67290ce818707/vortices/clock.md)
is used below; their [2705](https://github.com/OpenRSI-Foundation/physics-commons/issues/2705)
gives fluctuation estimates with increasing population. See also
[Celletti and Falcolini](https://doi.org/10.1007/BF01016428) on
two-dimensional tori in the four-vortex problem. Here we compute
the three-action twist including the rotation, and apply the measure
estimate of [Biasco and Chierchia](https://arxiv.org/abs/1612.01903)
in the **unreduced** centered space.

## Local normal form

Index the four vortices from zero. In the centered space use
$$ z_j=i^j A+(-1)^j B_0+(-i)^j C_0,\quad
 J=\tfrac14\sum |z_j|^2=|A|^2+|B_0|^2+|C_0|^2.$$
Write $A=e^{i\phi}a$, $(B_0,C_0)=e^{i\phi}(b,c)$,
$a=(J-|b|^2-|c|^2)^{1/2}>0$. The primitive
$\operatorname{Im}\sum\bar z_j\,dz_j/4$ becomes
$J\,d\phi+\operatorname{Im}(\bar b\,db+\bar c\,dc)$.
Use $\{\phi,J\}=1$, $\{b,\bar b\}=\{c,\bar c\}=i$ and Hamiltonian
$H=\log|\prod_{j<k}(z_j-z_k)|$. This gives the stated vortex flow
up to positive constant time scaling: in centered coordinates the
bracket with conjugates is $4i$ times the centering projector and
$\partial_{\bar z_j}H=\tfrac12\sum_{k\ne j}(\bar z_j-\bar z_k)^{-1}$.

Dividing the Vandermonde by its value at the unit square and removing
the phase $e^{6i\phi}$ gives, by multiplying the differences,
$$ (a^2-c^2)\big((a^2+c^2)^2-8acb^2+4b^4\big). $$
With $D=|b|^2+|c|^2$, the logarithm of its modulus has expansion
$3\log J+H_2/J+H_3/J^{3/2}+H_4/J^2+O(5)$, where degrees refer to
the two complex shape variables,
$$
 H_2=-3D+\operatorname{Re}c^2,\quad H_3=-8\operatorname{Re}(cb^2),
 \quad H_4=-\tfrac32D^2+
 \operatorname{Re}(Dc^2-\tfrac32c^4+4b^4).
$$
Put $s=\sqrt8$ and $c=u d+v\bar d$, where $u,v>0$,
$u^2-v^2=1$, $u^2+v^2=3/s$, $2uv=1/s$. This preserves the bracket
and $H_2=-3I-sL$ for $I=|b|^2,L=|d|^2$.

The angle average of $H_4$ is
$-3I^2/2-sIL-3L^2/2$. For instance the averages of
$|c|^4,|c|^2c^2,c^4$ divided by $L^2$ are
$(3/s)^2+2u^2v^2,3uv(3/s),6u^2v^2$, respectively.
Eliminating the cubic adds to this average
$$
 16\left[\frac{u^2(4IL+I^2)}{6+s}
         +\frac{v^2(4IL-I^2)}{6-s}\right].
$$
Indeed at $J=1$ each cubic pair is $h(M+\bar M)$ with
$(M,h)=(b^2d,-4u),(b^2\bar d,-4v)$, respectively.
Since $\{H_2,M\}=i(6\pm s)M$, take the Lie generator
$ih(M-\bar M)/(6\pm s)$ with pullback bracket $\{H,\cdot\}$.
Half the bracket of the cubic with this generator gives the displayed
terms by $\{M,\bar M\}=i(4IL\pm I^2)$; mixed terms average to zero.
The factors of $J$ give the common multiplier $J^{-2}$ because
the generators are independent of $\phi$.

Hence through fourth degree the normalized Hamiltonian is
$$
 3\log J-\frac{3I+sL}{J}
 +\frac{(3/14)I^2+(13s/7)IL-(3/2)L^2}{J^2}.
$$
At $(1,0,0)$ its Hessian in $(J,I,L)$ is
$$
 \begin{pmatrix}-3&3&s\\3&3/7&13s/7\\s&13s/7&-3\end{pmatrix},
 \qquad \det=9768/49 .
$$
At $(J,0,0)$ the Hessian scales by $J^{-2}$. Although the linear
rotation frequency and one shape frequency are opposite, no homological
equation uses the rotation angle. For any fixed integer $P\ge4$ we
can normalize through shape degree $P$: at each step the non-action
monomials have divisors $i(3k+s l)/J$ with integers $(k,l)\ne(0,0)$,
never zero. The finitely many real analytic Lie changes preserve $J$
and the zero shape, uniformly near $1\le J\le2$. This yields
$h_P(J,I,L)+O((|b|+|d|)^{P+1})$ in the new coordinates, with the
same Hessian at zero shape. No convergence of the formal series is
needed.

## Measure and the prescribed sphere

Fix $m>0$ and then an integer $P>4m+12$. In these coordinates
the dilation cone of $U_r$ over $1\le J\le2$ is contained in
$0\le I,L\le C_P r^2$ with unrestricted angles, by the uniform
local diffeomorphism fixing zero shape. The cone means the images
$\sqrt J\,z$ with $z\in U_r$. Its six-dimensional centered volume
is comparable to $r^4$ by the tubular coordinates of the square
circle in the five-sphere and ordinary polar integration. Canonical
volume here is a constant multiple of centered Euclidean volume.
Discard $I<2r_0$ or $L<2r_0$, $r_0=r^{m+2}$, at volume cost
$O_P(r^{m+4})$ by action-angle integration.

Use the Biasco–Chierchia primary-torus measure theorem (cited above,
pp. 3–4 and main theorem) on the action box
$[1,2]\times[2r_0,C_P r^2]^2$ and all three angles. On its complex
$r_0$-neighborhood and a fixed small angular strip the substitutions
$b=\sqrt I e^{i\theta_1}$, $d=\sqrt L e^{i\theta_2}$ and their
conjugate-coordinate counterparts are analytic and $O_P(r)$.
Thus the perturbation sup norm is $O_P(r^{P+1})$.
The integrable Hessian norm is bounded above and away from zero,
its determinant uniformly separated from zero, and local inverse
frequency Lipschitz constants bounded by the same uniform twist
and bounded third derivatives. With fixed Diophantine exponent
$\tau>2$, the theorem's dimensionless perturbation is therefore
$O_P(r^{P+1}/r_0^2)$, tending to zero. Its complement volume bound
is a constant times the square root of this quantity: the diameter
of the box is bounded, the angular width fixed, and normalized
torsion bounded below. This is $O_P(r^{(P+1)/2-m-2})=O_P(r^{m+4})$.
In particular no uniform Diophantine condition at the square itself
is used.

Every point covered by these tori has radial time average. Indeed
on each Lagrangian three-torus the irrational orbit is dense and
the conserved $J$ is constant. Its Hamiltonian rotation field is
therefore tangent, so rotation preserves the torus and, by commutation
and unique ergodicity, its invariant probability. This implies the
conclusion for all continuous readouts by pushing this probability
forward under each vortex coordinate, as in the full-torus criterion.

Finally failure of radial convergence is invariant under dilation:
the trajectory from $\rho z$ is $\rho z(t/\rho^2)$, and dilation
commutes with rotations. The failure set is measurable by using a
countable dense family of continuous tests on a common compact disk.
Hence its relative volume in the cone equals its relative surface
measure in $U_r$ exactly, not just on almost every radius. The volume
costs just proved give the claimed estimate.
