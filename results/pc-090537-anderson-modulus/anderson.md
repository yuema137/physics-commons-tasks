# A dimension-independent logarithmic loss in the Bernoulli IDS modulus under fixed-energy decay

**Partial result.** In [the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/3862)
let \(H=-\Delta+\lambda V\) on \(\mathbb Z^d\), \(d\ge2\), with
nearest-neighbor Laplacian, fixed \(\lambda>0\) and independent
Bernoulli variables of mean \(0<p<1\). Let \(Q_r(z)\) be the closed
lattice sup-norm cube of radius \(r\); omit \(z\) at zero. A solution on
a cube satisfies \((H-E)u=0\) one layer inside, without boundary conditions.
Assume on a compact interval \(J\) the following input (G): for every
fixed \(E\in J\) and all sufficiently large dyadic \(s\), with probability
at least \(1-s^{-\kappa}\), every real solution on \(Q_{4s}(z)\) satisfies
\[
 \max_{Q_s(z)}|u|\le e^{-gs}\max_{Q_{4s}(z)}|u|.
\]
Constants \(g,\kappa>0\) and the threshold are uniform in \(E\).
Then for every \(\epsilon>0\), \(T=\log(1/h)>e\),
\[
 \sup_{E\in J}\mathbb E\langle\delta_0,1_{[E-h,E+h]}(H)\delta_0\rangle
 \le C\exp\{-cT/(\log T)^{1+\epsilon}\}.
\]
Only the exponent of the logarithm is independent of dimension.
This improves the \(d-1+\epsilon\) loss of Xinyi Bai
([accepted result](https://github.com/OpenRSI-Foundation/physics-commons/issues/6874),
[fixed proof](https://github.com/wwwbxy123/physics-commons-solutions/blob/792a1f1c504653844d72ad4eb9975b2df8742775/pc-90537/PROOF.md))
for \(d\ge3\). It gives no improvement in dimension two, does not
establish (G), and is not a power of \(h\). In particular no
unconditional higher-dimensional localization theorem is asserted.

## Inputs from Bai and choice of scales

We use the fixed proof above, with its equation numbering. By §§6–7
(first polylogarithmic pass and centered-to-core union bound), (G)
implies the same cube estimate with failure probability at most
\(\exp(-s^b)\) for any fixed \(0<b<1\), with a possibly smaller
fixed \(g>0\). This is a statement about solutions, not inferred from
an IDS estimate. Fix \(A>1/b\) and \(0<\eta<1\) with
\(A(1+\eta)<1+\epsilon\), choosing \(b\) sufficiently close to one.
At large radius \(L\) choose dyadic
\[
 s\asymp(\log L)^A,\qquad t\asymp(\log s)^A .
\]
Thus \(t\mid s\), \(s^b\gg\log L\), \(t^b\gg\log s\) (ratios
tend to infinity), and \(\log L=o(s)\).

Use Bai's §§3–5 process with the improved \(g\). For clarity,
\(A_r=[r-8s,r]\), \(B_r=[r-40s,r-32s]\) denote radial collars.
On the real solution space on \(Q_r\), let \(k_r\) be the nonpositive
index of \(\|A_ru\|_2^2-e^{-2as}\|B_ru\|_2^2\), \(a=g/4\), and
\(S_r\) a nonpositive spectral subspace of that dimension. The radii
are \(r_j=100s+jMs\), \(0\le j\le n=\lfloor(L-100s)/(Ms)\rfloor\),
with \(M\) the sufficiently large fixed integer from Bai §4.
In a step \(r\to R=r+Ms\), test every aligned side-\(s\) grid cell
meeting the radial region
\[
 D_r\setminus(B_r\cup A_R),\qquad D_r=[r-40s,R],
\]
using the cube estimate at its lower corner. A step is regular if all
pass. Let \(F\) count distinct failed cells tested over the steps.
Each cell occurs in at most two steps. No subcell tests enter the
definition of regularity or Bai's clean event.

Write \(P\) for the number of steps with \(k_r>0\), \(Z\) for the
number of these not clean or changing dimension, and \(U\) for the
number of failed auxiliary support tests (counted by step as in Bai §5).
The facts used unchanged are:

* By Bai §5, existence of a solution on \(Q_L\) with
  \(|u(0)|>e^{-g_0L}\|u\|_\infty\) implies \(P+2F\ge c_1 n\)
  for fixed \(g_0,c_1>0\).
* By Bai (7), (10), (12), for some \(c_2,\gamma>0\),
  \(\mathbb E\exp(c_2s^{-\eta}P-Z)\le1\) and
  \(\Pr(U\ge j)\le {n\choose j}\exp(-js^\gamma)\), \(1\le j\le n\).

These inputs concern only the original process. In particular we never
condition its fresh-bit estimate on descendant tests.

## Charging dimension to failed descendants

Subdivide each failed side-\(s\) cell into aligned side-\(t\) cells
and test these at scale \(t\). Let \(Y_r\) count failed descendants
of failed cells of this step, and \(Y\) count them without repetition
over the process. Then \(\sum_rY_r\le2Y\). We claim
\[
                         k_R\le k_r+t^dY_r.                 \tag{*}
\]
Indeed impose vanishing on every site of these failed descendants
on vectors of \(S_R\), at most \(t^dY_r\) linear conditions. All
these sites lie in \(D_r\) since the tested region has buffers of
width \(8s\). At each nonzero site of the tested region either the
parent passes or its corresponding child passes. For the respective
scale \(v=s\) or \(t\), there is a site of \(D_r\) at distance at most
\(5v\) with value in modulus at least \(e^{gv}\) times as large.
Indeed the testing cube lies within that distance of the original
site and inside \(D_r\). Repeating must terminate in one of the two
collars by strict increase on a finite set. A chain traversing distance
\(D\) gains at least \(e^{gD/5}\), regardless of its mix of scales.
In particular there is no conversion to an \(\ell^2\) norm at scale \(t\).

Write \(B=\|B_ru\|_\infty\), \(X=\|A_Ru\|_\infty\). Starting from
\(B_R\), the distance to \(B_r\) is at least \((M-8)s\); hence
\[
 \|B_Ru\|_\infty\le\max(e^{-g(M-8)s/5}B,X),\qquad
 X\le e^{-as}|Q_L|^{1/2}\|B_Ru\|_\infty .
\]
The last factor multiplying the norm is less than one, so
\(X\le e^{-g(M-8)s/5}B\). From \(A_r\) the distance to \(B_r\)
is at least \(24s\). Thus
\(\|A_ru\|_2\le |Q_L|^{1/2} e^{-24gs/5} B\le e^{-as}\|B_ru\|_2\).
Restriction to \(Q_r\) is injective on the constrained subspace:
if it vanishes, both end collars vanish and the same increasing-chain
argument gives vanishing on \(D_r\). Its image is nonpositive, proving
(*). Counting decreases by the initial index plus all increases gives
\[
 Z\le U+2F+|Q_{100s}|+2t^dY.                              \tag{**}
\]
Indeed irregular steps are already charged to \(2F\); all regular
steps have nonincreasing index.

## Paying for both levels without conditional independence

For \(m\ge1\) specified distinct parents and \(k\ge0\) specified
distinct children in them, the probability all these tests fail is at most
\[
                   \exp[-c(ms^b+kt^b)] .
\]
At either scale use the largest color class modulo 12 in grid indices:
its test cubes are disjoint. Take the geometric mean of the two
separate probability bounds, not their product. For exact counts
\((F,Y)=(m,k)\), a union bound over witnesses costs at most
\[
                  (C L^d)^m 2^{m+k}(s^d)^k .
\]
Indeed order the chosen parents, encode the child counts by a weak
composition of \(k\) into \(m\) parts (at most \(2^{m+k}\) choices),
then specify each child by its index within its own parent. Both
logarithmic entropies are absorbed for large \(L\).
Consequently \(\Pr(F=m,Y=k)\le\exp[-c'(ms^b+kt^b)]\).
If \(F=0\) then \(Y=0\).

Put \(q=ns^{-\eta}\). For any small fixed \(\rho>0\), summing geometric
tails shows
\[
 \Pr(F>\rho q\ \text{or}\ t^dY>\rho q)
 \le C\exp(-c_\rho q/t^{d-b}).
\]
Also \(\Pr(U>\rho q)\le C e^{-c_\rho q}\) by the stated support-test
bound since \(\log(n/q)=\eta\log s=o(s^\gamma)\).
Outside these exceptions a centered violation forces \(P\ge c_1n/2\)
and, by (**), \(Z\le c_1c_2 q/4\) for small enough \(\rho\), since
\(s^d=o(q)\). The exponential moment bounds this joint event by
\(e^{-c_1c_2q/4}\). Finally
\[
 q/t^{d-b}\asymp
 \frac{L}{(\log L)^{A(1+\eta)}(\log\log L)^{A(d-b)}}
 \ \gtrsim\ \frac{L}{(\log L)^{1+\epsilon}} .
\]

## Infinite-volume transfer

As in Bai §8 take \(u=1_{[E-h,E+h]}(H)\delta_0\), so
\(\|u\|_\infty\le1\) and \(\|(H-E)u\|_\infty\le h\).
On \(Q_L\) the forward recurrence of Bai §3 corrects this to an exact
solution with sup error at most \(he^{CL}\): use zero correction data
on the two back planes and lateral boundary and iterate the bounded
coefficient recurrence through at most \(2L\) planes.
For \(L=\lfloor c' T\rfloor\) with \(c'\) small the error is at most
\(e^{-T/2}\). Outside the centered violation event,
\(u(0)\le 2e^{-g_0L}+e^{-T/2}\); on it use \(u(0)\le1\).
Taking expectations proves the claim, adjusting constants for bounded
\(T\). No finite-box spectral averaging or simultaneous energy event
is needed.
