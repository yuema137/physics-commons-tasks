# An oscillation inequality for degree-six cosine slices and reversing JFO bearings

**PC-90025, part (b), incremental result.** For every weak solution in
the primary $K=6$ class of the [problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090025/),
$$
 W_{\rm net}<1.53174,\qquad W_{\rm net}-\tfrac83 F<-0.02082 .
$$
Consequently, for positive load,
$$
 \mu_{\rm eff}>\tfrac38(1+0.02082/1.53174)
 =19407/51058>0.38009.
$$
These pass the explicit targets $1.645$ and $0.206$ of
[Lehn's proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/617).
Relative to the [latest accepted bounds](https://github.com/OpenRSI-Foundation/physics-commons/issues/1692)
$1.547946$ and $1555267/4127856$, the improvements are about 1.05%
and 0.88%, **not** another 10%. This is not a texture score, a proof
for arbitrary measurable textures, or a determination of either optimum.

### A finite-dimensional inequality

Write $\langle\cdot\rangle$ for the horizontal period average.
For any real cosine polynomial $u(x)$ of degree at most six with
$|u|\le1$ we prove
$$
 1-\langle u^2\rangle\ \ge\ \frac{33}{400}
 (\max u-\min u). \tag{1}
$$
In particular, if a cosine slice $v$ ranges from zero to one, apply
(1) to $2v-1$ to get $\langle4v(1-v)\rangle\ge33/200$.
The two-point method of Zhang and Cui gives $1/8$ for general
trigonometric slices; here evenness is essential to the verification.

Put $R=10000$ and $u(x)=p(R\cos(2\pi x))$ for a polynomial of
degree at most six. Enlarge the feasible set by requiring $|p(s)|\le1$
only at zero and both signs of
$$
 10000,9914,9659,9239,8660,7934,7071,6088,5000,3827,2588,1305.
$$
The resulting seven-dimensional polytope has interior (zero) and is
bounded by interpolation at any seven nodes. The left side of (1)
minus the right side is concave in the coefficients: the oscillation
over the **whole** interval is a supremum of linear differences.
Thus verifying all vertices suffices. The constant vertices $\pm1$
give equality.

`vertices.py` visits 11,896 vertices including those two. Here are
details of the exact certificate.

1. Distinct evaluation rows up to seven are independent by Vandermonde.
   Each vertex has at least seven active nodes. An edge incident at a
   vertex has six independent tight rows on its relative interior,
   so its direction is proportional to the monic product of the six
   corresponding linear factors. Enumerate every such subset of the
   active nodes. At all remaining active nodes the product is nonzero;
   retain a direction exactly when one sign points inward at all of
   them. Travel to the first new face by the minimum positive slack
   divided by absolute speed. This is the other endpoint because the
   six fixed rows and new row have rank seven. This also works at
   nonsimple vertices. The graph of a bounded polytope is connected
   (a generic linear objective admits an improving incident edge at
   every nonmaximal vertex). Closing this traversal under neighbors,
   deduplicating by primitive integer coefficients with positive
   denominator, is exhaustive; no floating-point hull is assumed.
2. For $p(s)=\sum p_i s^i/d$, put $q_i=R^ip_i$. The integer `sq` is
   $2^{12}d^2\langle u^2\rangle$: for even $m$ the mean of $\cos^m$
   is $2^{-m}\binom m{m/2}$ and odd moments vanish.
3. Bound the full range by converting $d\,p(R(2t-1))$ to degree-six
   Bernstein form. The coefficient of $t^j$ contributes to control
   point $i\ge j$ with factor $\binom ij/\binom6j$; multiply by 60
   to clear denominators. Six rounds of midpoint de Casteljau
   subdivision multiply the common scale by $2^{36}$ (six additions
   levels per split, compensating shorter rows by shifts). The largest
   minus smallest control value over all subintervals, including zero
   as an extra value, divided by $60d\,2^{36}$ bounds oscillation
   from above by positivity and partition of unity. The last integer
   comparison in `certify` is precisely (1) with that upper bound.

### Inserting the inequality into the continuum proof

We use [Zhang and Cui, §§2–5, pinned proof](https://github.com/DelicateNorman/pc-90025/blob/405a5d1b31dd20d952fca216844e39ca2ac3256f/proof.md)
as a lemma, including the mass floor, the three identities from
[Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/671),
and the transition estimate from [李文韬](https://github.com/OpenRSI-Foundation/physics-commons/issues/739).
The only change is the second inequality in their (3). In particular
there is no assumption on the pressure trace on the reflection lines;
only the odd pressure has zero trace there.

For each charged type write $\ell\le\min h\le m_0<M_0\le\max h\le H$
and $z=(h-\ell)/(H-\ell)$. Their table gives
$a=\min z\le1/3$, $b=\max z\ge2/3$ (check
$3(m_0-\ell)\le H-\ell$ and $3(H-M_0)\le H-\ell$).
Set $\rho=b-a$, $v=(z-a)/\rho$, $f(s)=4s(1-s)$.
Both $v$ and $1-v$ have mean at least $1/7$: the seven equally
spaced samples starting at a maximum average exactly to the mean,
and one equals one. Since $f(a)\ge8a/3$, $f(b)\ge8(1-b)/3$,
$$
 \langle f(z)\rangle
 =\rho^2\langle f(v)\rangle+(1-\langle v\rangle)f(a)+\langle v\rangle f(b)
 \ge \tfrac{33}{200}\rho^2+\tfrac8{21}(1-\rho)\ge\tfrac{33}{200},
$$
where $8/21>2(33/200)$. This step is needed because the extrema
are not generally equal to the bin edges.

In their notation the five local branches are increased by
$P_0 f(z)+R_0(1-z)$ before taking maxima. The guaranteed deduction
therefore increases by $(33/200-1/8)P_0=P_0/25$; $P_0\ge0$ and it is
zero for uncharged types. The branch bounds, residual transition
deductions and interpolation are unchanged. Since $P_0$ interpolates
affinely within a slab for each type, if $B_{ji}$ is their old
endpoint bound (5) for endpoint $j$ and type $i$, the new bound is
$$
 \frac1{100}\sum_{j=1}^{100}\max_{1\le i\le13}
       (B_{ji}-P_{0,ji}/25).
$$
The correction precedes maximization; the active type can change.

### Reproduction

Run `python3 -I vertices.py` and `python3 -I replay.py --audit`
(Python 3.9+ standard library), or also `python3 replay.py` with
NumPy. Do not disable assertions. `replay.py` uses the unmodified
`audit.py`, `verify.py`, `load.json` and `friction.json` from the
[pinned Zhang–Cui archive](https://github.com/DelicateNorman/pc-90025/tree/405a5d1b31dd20d952fca216844e39ca2ac3256f)
(code Apache-2.0; data CC BY 4.0, including Titov's global and slope
parameters). No search or numerical PDE run is needed.

| Exact upper certificate | $W_{\rm net}$ | $W_{\rm net}-8F/3$ |
|---|---:|---:|
| Direct coefficients | $32166514444133767133/21000000000000000000$ | $-437302069157399863/21000000000000000000$ |
| Integer interpolation | $10052028587192065471223/6562500000000000000000$ | $-291551657474211876681/14000000000000000000000$ |

As a non-proof cross-check, floating half-space intersection gave
the same vertex count; locating extrema by the derivative roots
gave minimum $2(1-\langle u^2\rangle)/\operatorname{osc}(u)$ about
0.167849 over nonconstant vertices. Only the integer check is used.
