# PC-90048: recycling the packing loss in the optical estimate (v1)

For every admissible file of at most 65536 bytes, **S = 400 E < 65.739399**.
Thus the four-decimal floor is at most 65.7393. This is a partial result;
the achieved 65.7236 of [1243](https://github.com/OpenRSI-Foundation/physics-commons/issues/1243)
is unchanged. [Problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/862).

This is a dependent proof. Write [N](https://github.com/DelicateNorman/pc-90048/blob/2b29351cbe8d7998c43433676b9f6decb363527c/proof.md)
for the proof accompanying [1670](https://github.com/OpenRSI-Foundation/physics-commons/issues/1670).
Use its notation, Zhang's case A optical and quantile estimates cited in N §1,
N §3's byte count, §§4–5 and the scalar reductions of §6. The changes are
a two-mask feedback estimate, charging large disks against their own
negative mass rather than excluding them all, and new interval bounds.

## Optical feedback

Assume $S\ge s=65.739399$. Set $\tau=6.3\,10^{-8}$,
$B=65.73974+9\tau/8-s$, $D_*=\pi(65.739737-s)/3200$.
For ANY mask of area $\pi/4$ and moment $V$ with $1600\|V\|^2\ge s$,
write $d(V)$ for the distance to the rotation orbit of the case A
reference $C$. Rerun PACKING with far threshold 65.739390; adding
$\tau$ still leaves it below $s$. The remaining boxes and the omitted
tail give
$$1600(\|V\|^2+d(V)^2/8)\le s+B.$$
Indeed the distance in the cover's orientation dominates the orbit minimum.
In a minimizing orientation use N §1's cut $\lambda$, $g=H_W-\lambda$,
$g_0=H_C-.12564902$; then $\|g-g_0\|_\infty\le 2d(W)+.00004$.
Initially $d(W)^2\le 8B/1600$.

Let $W'$ be the moment of a top-quarter mask for $H_W$. With ordinary area
$$\mathcal L=\int_{A^c}g_++\int_A(-g)_+
=\frac\pi2(\|W'\|^2-\|W\|^2-\|W'-W\|^2)<D_*$$
by the continuum bound of N §1. In particular $W'$ also qualifies for
PACKING, without needing to be a file. Whenever $\mathcal L\ge T$,
$$1600(\|W'-W\|^2+d(W')^2/8)\le B-3200T/\pi.$$
By the triangle inequality to the orbit and weighted Cauchy,
$$d(W)^2\le 9(B-3200T/\pi)/1600.$$
This does not assume that the two covering orientations agree.

## Lower bound for the full loss

Use N §2's $p=[a-.01\theta^2-16(\rho-.934)^2]_+$,
$a=.0176,.0187,.0193$ successively. Set $h=.000020$, $L=1.2$,
$G=33$, $\sigma=1.001$, $\alpha=24\sigma$, $C_0=9.6a$, $C_2=3200$.
Throughout, the current bound $\delta$ on $\|g-g_0\|_\infty$ is below
.0027. `verify.py` checks N §2's center and positive-band inequalities
with the same .008, .015, .021, .02052, extending the cosine argument
to $|\theta|\le1.4$. At each step
$.02052-a-.0005^2\,26/(4\cdot.015)>\delta$, so $g\ge p$ where $p>0$.
The support with its $h$ padding lies strictly between .899 and .969;
the Lipschitz and lower Hessian estimates follow by the row bounds in N §2.
In addition the new all-angle bounds are
$$-g\ge .895-\rho\quad(.887\le\rho\le.895),\qquad
-g\ge\rho-.973\quad(.973\le\rho\le.981).$$

Retain disks as in N §3. For a retained disk of radius
$r>(.078+2t_0)/2$, its radial diameter has $d-r<.895-t_0$ or
$d+r>.973+t_0$ (here $d$ is center radius). Use the following triples
$(t_0,z_0,r_{\rm threshold})$:
$$ (.008,.005,.047),\quad(.0015,.001,.0405),\quad(.0025,.002,.0415).$$
In axes along the center the disk contains
$x=.895-t_0+z$ or respectively $x=.973+t_0-z$,
$0\le z\le z_0,\ |y|\le\sqrt{.075z}$.
Indeed both endpoint distances are at least $z$ since the disk reaches
the padded band and $2z_0<.004+t_0$; their product is at least
$z(2r-z)\ge .075z$. Also $0\le\rho-x\le .05z$, so the cap lies in
the indicated negative band. Thus $N_i=\int_{D_i}(-g)_+$ is at least
$$2\sqrt{.075}\,z_0^{3/2}(2t_0/3-2.1z_0/5).$$
The first cap exceeds $D_*$, hence $r\le.047$. Consequently $d>.85$
and retained disks miss $\rho^2\le.18$. As in N §3,
$\sum r_i^2\le .07+D_*/(\pi(.008-.0027))<.071$ and the identical
byte argument gives at most 3000 retained disks.

Use N (2) with .047 replacing .044 (the arcsine bound is rechecked),
and N (3) unchanged with the new parameters. Put $D=\int_{A^c}p$.
Since $\mathcal L\ge D+\sum N_i$, it suffices to show
$$F_i+N_i\ge h\alpha r_i Q_i-h^2(C_0+C_2r_i^2).$$

* Through $r=.027$ discard $N_i$ and apply N §6's set-aside,
  small and intermediate tests. `verify.py` bounds the small expression
  divided by $a$ using the smallest $a$ in the denominator of the
  additive errors; the intermediate test also uses the smallest $C_0$.
* From .027 through .0405 discard $N_i$ and check N (6) by `caps.cpp`.
  Here $\alpha r<1$. As in N §6 reflect to center angle $[0,1.5]$
  (larger angles give zero weights just as at 1.5). On each closed
  angular subinterval enclose cosine by endpoint bounds, sine likewise
  since the midpoint of the semicircle is a grid node. Enclose
  $X=d+r\cos\phi>0$, $Y=r\sin\phi$, $\rho$, then
  $Y/\rho\le\Delta\le\sigma Y/\rho$. Bound both weights below using
  the largest radial and angular deviations; bound $M$ above using
  the nearest radial deviation and $[\theta_{\min}-\Delta_{\max}]_+$.
  Use $v\le\min(1,d_{\max}\sin_{\max}/\rho_{\min})$ in the nonnegative
  coefficient. Integer units are $10^{-9}$, roots corrected by exact
  comparisons, nodes floored by Arb. `sum/m` rounds down before
  multiplying by $\pi r$. All subdivisions cover their common endpoints.
* For $.0405<r\le.0415$ and $.0415<r\le.047$ use respectively the
  second and third caps. By N (3),(5), $Q\le P\le 2\pi r a$,
  $$h\alpha rQ-F\le h[16\sqrt{h(r+h)}(a+Lh)+
  \pi Lh(r+2h/3)+(\alpha r-1)_+2\pi r a].$$
  This increasing bound at the right endpoints and $a=.0193$ is
  below $5.70\,10^{-9}$ and $2.08\,10^{-8}$ respectively, whereas
  the caps exceed $1.00\,10^{-8}$ and $4.04\,10^{-8}$. This is where
  the negative loss is used, once per disjoint disk.

Summing and using $D<D_*$ in N (2) gives
$$\mathcal L\ge T=24h(\pi(.934)a^2/.8-D_*-\epsilon)
-h^2(3000 C_0+.071 C_2),\quad
\epsilon=.01(2\sigma\cdot.047)^2\pi(.071)/(6\cdot.899^2).$$
The successive upper pads $\delta$ are .002652, .001438, .000836
(rounded up); the corresponding lower $10^7T$ are 2.4960, 3.0722,
3.4045 (rounded down). Use each unrounded bound in the feedback,
not a sum of different passes. The last exceeds $10^7D_*<3.3184$,
a contradiction.

## Reproduction

Use `bound/` from N's pinned tree above with only PACKING `far_target`
changed from 657394800 to 657393900 in `bound/verify.cpp`. Use GCC
with OpenMP and Python with python-flint 0.9.0, assertions enabled:

```sh
set -eo pipefail
g++ -std=c++20 -O3 -fopenmp -fsanitize=undefined -fsanitize-undefined-trap-on-error -DPACKING bound/verify.cpp -o packing
OMP_NUM_THREADS=4 ./packing
g++ -std=c++20 -O3 -fsanitize=undefined -fsanitize-undefined-trap-on-error caps.cpp -o caps
python -B verify.py nodes | ./caps
python -B verify.py
```

PACKING: 1795 vertices, 961 terminal boxes including 777 far.
Arc leaves 1147, 1238, 1272, maximum depth 17 each.
Center/patch 9/1093, negative bands 12/12, small/intermediate 80/21.
These are upper-bound certificates, not a new design or checker verdict.
