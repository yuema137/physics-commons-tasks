# PC-90382 — A frequency-resolved lower certificate for MINFLUX

**Partial result.** For the common dark,
phase-only pupil, background $1/4$, and seven exposures in
[3403](https://github.com/OpenRSI-Foundation/physics-commons/issues/3403),
the only maximizers through radius **1.12** are the two optimal pupils
in characters $1,5$, up to constant phase. Thus
$$
                   1.12\le a_*<1.461593 .
$$
Only the lower endpoint is new. This does not reach width 0.01.

## Dependencies and scope

We extend [Zhang and Cui, 3593, pinned proof §§2–8](https://github.com/DelicateNorman/pc-90382-smooth/blob/d05f0f33bb6bd1daf4d8c6aa918dfc1ab0e7904c/submission/proof.md)
(below, ZC). Use their result through 1.05 and their upper endpoint.
We retain the support method and two comparison tests from
[3541](https://github.com/OpenRSI-Foundation/physics-commons/issues/3541)
with the [3567 correction](https://github.com/OpenRSI-Foundation/physics-commons/issues/3567):
the field ratio $X/Y$ is **not** the tangential ratio $\rho=Z/Y$.
[3563](https://github.com/OpenRSI-Foundation/physics-commons/issues/3563)
and [3571](https://github.com/OpenRSI-Foundation/physics-commons/issues/3571)
provide a strict competitor, not a global transition theorem. Nothing here
assumes monotonicity, a winding class, or threefold symmetry of a competitor.

This note is a delta proof relative to the pinned equations. The changes
are: separate the two signed even harmonics before taking operator norms;
bound the odd/even cross term by a three-row convolution; split the odd
squares and exploit a small $y-z$ functional; keep a pointwise lower
bound on the rate. `scan.py` computes all new interval tables and covers.

## Setup and scalar tests

Use ZC (1)–(9) and their notation. Briefly $x,y,z$ are the field,
radial and tangential six-sample arrays normalized by $X,Y,Y$;
$\mathbb E$ averages the vertices and $e$ is the unit radial vector in
complex notation. The main projection has
$x_M=y_M=\alpha e+\beta\bar e,\ z_M=\rho(\alpha e-\beta\bar e)$,
$\alpha\ge\beta\ge0$ in the rotated frame. Put
$$
 d=\alpha^2+\beta^2=1-t^2,\ p=\alpha\beta,\quad
 w=\alpha+\beta,\ n_0=\alpha-\beta,\ s_0=\sqrt d .
$$
In the support weight $\nu$, odd residual $O$ and even part $L$
have norms $th,tk$, $h^2+k^2=1$. The main and residual decomposition
and sector optimality from ZC §§2–3 use support estimates through 1.471.
The smaller-radius restriction in their global comparison is dealt with
by replacing the numerical bounds below.

Let $U,V_b,R$ bound $u,v,\rho$ above, and $\eta,\nu_0,1+\gamma$
bound them below. Use $\kappa=\sqrt{\eta\nu_0}$.
For $C$ as in ZC §8 the residual is
$$
 R_C=e\{\Re(\bar x y)-i\Im(\bar x z)-CW\},\quad W=1-u+u|x|^2.
$$
Use the same mean modification as ZC (5)–(6), taking the upper endpoint
of the maximum in (5) for $\lambda^2$. Put
$$
 W_0=1-U+\eta[n_0-t(X_Oh+X_L k)]_+^2 .
$$
Indeed the field errors have sup norm at most $t(X_Oh+X_L k)$
by the same coefficient Cauchy–Schwarz estimate as ZC §6.
Thus $W\ge W_0\ge1-U$. To use $W_0$ in (6) one needs
$1-\lambda^2\le W_0/(\mathbb EW+(1-u)/6)$.
Here $W_0$ need not exceed $1-u$. **Instead**, in the square
completion first use the true floor
$1-u+u[n_0-t(X_Oh+X_L k)]_+^2$, which is both at least $1-u$
and at least $W_0$; then weaken the final denominator to $W_0$.

Retain ZC (9), $Q_b,D_o,H_O$ and the linear parts of (10),(11).
The monotonicity needed in (9) holds since $\kappa<.4$ and $y_j>x_j$
for $j=0,2,3$. We specify the replacement squared residuals next.

## Odd frequencies

In this section $x_j,y_j,z_j$ denote norm ceilings, not actual
coefficients. Put $y'=y-Cu x$. The table additionally bounds

* $Y_-=\sup_{0\le b\le.4}\|y-z-bx\|_{+2}$,
  $Y_+=y_2+z_2$, and $Z_e=\|z-2(X/Y)x\|_{+2}$;
* $S_3=\|y+z\|_3$ and $S'_3=\sup_{0\le b\le.4}\|y+z-bx\|_3$.

Here the norm is that of the indicated linear functional on a unit
sector component. Reflection reverses $z$, and both endpoint checks
suffice for each supremum by convexity. The original $y_j$ also bound
$y-bx$ for $j=0,2$ throughout this range.

For the even self-product define
$$
 a(A)=[x_0 A+x_2(y_0+z_0)]/\sqrt2,\quad b(B)=x_2 B/2,\qquad
 H(A,B)=[b(B)+\sqrt{b(B)^2+a(A)^2}]/2 .
$$
Per unit squared even norm, use at frequencies $-1,3,1$ respectively
$$
 B_c=H(Y_+,Y_-),\quad B_3=H(Y_-,Y_+),\quad
 B_1=\max\{x_0(y_0+z_0),x_2(y_2+Z_e)\}.
$$
To verify, write the ordered contribution from $j,l$ to $1+j-l$ as
$$
 \tfrac12\{\bar x_l(y'_j-z_j)+\overline{(y'_l+z_l)}x_j\},
$$
where symbols in this display are actual coefficients. Offset phases
have unit modulus. At $-1$, pairs $(-2,0),(0,2)$ use $Y_+$
and $(2,-2)$ uses $Y_-$. At 3 reverse all pairs and interchange
the two bounds. With even norms $v_0,v_+,v_-$, $v_2^2=v_+^2+v_-^2$,
the result is bounded by $a(A)v_0v_2+b(B)v_2^2$, giving $H$.
At 1 only equal indices occur and the imaginary product can discard
the real multiple $\pm 2(X/Y)x$ from $z$. These arguments also
work with $C/2$ in place of $C$.

Use $B_L=\sqrt{B_1^2+B_c^2+B_3^2}$ in $M$, and the new $B_c$
in $M_c$. In ZC (8) replace $y_3+z_3$ by $S_3$ since only
$y\pm z$ is needed there. For trace use the sharper split
$$
 M_1=wh\sqrt{((U+V_b)x_1)^2+\epsilon^2}
       +t(B_1k^2+H_Oh^2),\qquad
 M_s=whD_o+t(\sqrt{B_c^2+B_3^2}k^2+H_Oh^2).
$$
The main/odd cross term at 1 comes only from same-index pairs in
ZC (7); the other two frequencies use $D_o$. Hence the corresponding
odd-error norms are at most $tM_1,tM_s$. Also $tM$ bounds the
combined odd error by the original argument with the new $B_L$.

## Even frequencies

In ZC §7 use **three** input norms $v_0,v_+,v_-$, not two.
Set $r=(1,0,0),\ l=(0,\alpha,\beta),\ l'=(0,\beta,\alpha)$.
Use the same $A_j,L_j$ at the arguments specified there; for $J_4$
take the larger of the linearly interpolated sums of the two ceilings
at $C_0$ and 1. This bounds the sum throughout $[C_0,1]$.
Our trace matrix has rows
$$
 (\lambda w A_0 r+\lambda A_2 l)/2,\quad
 (w L_0 r+ L_2 l)/2,\quad J_4 l'/2 .
$$
The directional matrix has rows
$$
 \lambda[(n_0 A_0+w z_0)r+A_2 l]/\sqrt2,\qquad
 (wL_0 r+L_2 l+J_4 l')/2 .
$$
Indeed for $j=+2,\sigma=+1$, (7) gives frequencies 2 and 0,
as it does in the opposite order for $j=-2,\sigma=-1$.
These give $\alpha v_++\beta v_-$. With opposite signs both
frequencies reduce to 4 and the weights are interchanged. The sector
zero and projection factors are unchanged. In the row Gram matrix
$\|l\|^2=\|l'\|^2=d,\ l\cdot l'=2p$, not $d$.

For the odd/even residual interaction define $Y(j,s)$ bounding
$\|y-Cu x+s z\|_j$ for $s=\pm1$. Use $y_0+z_0$ at 0 and
$S'_3$ at 3. At $|j|=2$ use $Y_+$ for $js>0$, else $Y_-$.
At $|j|=1$ use
$$
 \epsilon+x_1\begin{cases}
 R-1+U+V_b&js>0,\\
 R+1-\nu_0&js<0.
 \end{cases}
$$
This follows from $y=-\tau x,\ \tau=1-u-v$ and the tangential
residual bound in ZC §4.

Build a nonnegative matrix with three output rows $0,2,4$ and nine
columns $(j,l)\in\{1,-1,3\}\times\{0,2,-2\}$. For each sign $s$
add to row $1+s(j-l)\bmod6$
$$
 b=[x_{|l|}Y(j,-s)+x_{|j|}Y(l,s)]/2,
$$
except that a mean contribution is instead
$\lambda b+\bar C U(1/\lambda-\lambda)x_{|j|}x_{|l|}$, where
$\bar C=d/(1-Ut^2)\le1$.
These are the two ordered products displayed above. At most one sign
per column gives the mean. In `scan.py`, the `a>0` branch identifies
these columns because all contributing tabulated bounds are strictly
positive; the other columns have a structural zero in the mean row.
The correction is the extra field product
in the modified mean of (6). The vector of products of the two sets
of sector norms has length $t^2hk$. Therefore use the operator norm
of this matrix for $Z_b$ in ZC §7. The final bounds are still
$tN_i=tk(\|\mathcal N_i\|+\delta_i Z_b th)$, with the new matrices
and $\delta_T=1,\delta_D=\sqrt2$.

## Tests and reproducibility

In (10) replace the whole subtracted residual fraction by
$$
 \frac{t^2 M_1^2+
 (p\sqrt{2[(1-C_0\eta)^2+R^2]}+tM_s)^2+t^2N_T^2}{W_0}.
$$
The main residual vanishes at 1 and has the displayed two-frequency
bound since $Cu\ge C_0\eta$. In (11) use the new $M,M_c,N_D$
and denominator $W_0$. All remaining terms are as in ZC. A strictly
positive test excludes a competitor. The omitted $p=t=0$ gives
precisely the rephased sector optimizers by norm exhaustion.

The kernel checks in `scan.py` use ZC (1) through order 18. For
$a\le1.2$ the tail is at most $4(1.2)^{18}/18!<10^{-12}$;
the alias checks factor out $(ar)^4$ before summation.
Before computing any moment table, on the actual band the principal
radial kernel is at least $1-3(1.12)^2/8$ by alternating truncation
and the principal field is positive. The support slope is in $[0,2]$
by ZC §2. Subtracting the alias bound $.0049(1.12)^4$ still leaves
more than .5 along the segment from the principal part to $K$.
Integrating the derivative of normalization on that segment gives
$|p_*-1|\le .0049(1.12)^4 r^4/.5<.02 r^4$ for positive $r$.
The integrated principal terms for $X,Y,Z$ are widened by .00012:
the alias has zero angular mean and
$(.02^2/2+.02\cdot.0035\cdot1.2^4)3/11+10^{-12}<.00012$.
In `scan.py` the interval named `X` encloses both $X$ and $Z$,
so `r0` encloses both $X/Y$ and $\rho=Z/Y$ without equating them.
The analogous bound for $|\rho-X/Y|$ is
$.02\cdot.0042\cdot1.2^4(3/11)/.55+10^{-11}<.0001$.
Use the same darkness shifts and radial upper sums as ZC §5 with
weight below 9, individual coefficient sums squared after orthogonality,
and norm pad $10^{-7}$ (tail below $10^{-12}$, inverse normalizers
below 2, combination coefficients of total magnitude below 16).
`mu,nu,mr` are ceilings on $-u,-v,-\rho$; all table entries use
units $10^{-4}$. Endpoints for $A_j,L_j$ are decreasing as required.

The two charts are ZC §8, using trace divided by $b^2$ on chart 0,
direction divided by $b$ on either chart, before interval evaluation.
All intervals are closed. For the nonnegative three-by-three Gram
upper matrices $G$, `spectral` uses positive trial vectors $v$
and $\lambda_{\max}\le\max_i(Gv)_i/v_i$ by diagonal scaling and row
sums. The five preparatory iterations need not converge. The two-row
case uses the quadratic formula. Inconclusive boxes are subdivided
or abort; there is no acceptance by tolerance.

Run with python-flint 0.9.0, 110-bit Arb, assertions enabled:

```
python -B scan.py 1050 1110 360
python -B scan.py 1110 1120 480
```

Arguments are endpoints in thousandths (cells of width .001) and radial
subdivision count. The counts (infeasible, trace, direction) are respectively
`(462,955,5921); (2,0,26)` and `(1392,1476,22733); (2,0,29)` for
charts 0 and 1. This is a continuum cover, not sampling in radius.
