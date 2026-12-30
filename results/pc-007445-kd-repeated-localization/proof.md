# PC-7445: partial result for revised (b)

Verbatim mathematical text of r1. For the quantifiers and normalization see [README](README.md); for prior work see [sources](SOURCES.md).

```text
Strict KD advantage in repeated three- and four-path localization

Theorem. For the uniform pure probe in d=3 or 4 and every 0<t<1,
a fixed orthonormal readout with positive total negativity and no
empty-device dark output beats EVERY zero-negativity readout,
including complex ones with arbitrary dark outputs, in the worst
pair Chernoff exponent of revised (b). No collective measurement or
randomization of bases between trials is used.

Write r=sqrt(t), delta=1-r, g=delta²/d, k=1-2 delta/d, n=k+g.
For a pair define its deficit as 1 minus its Chernoff coefficient,
i.e. sup over 0<s<1 of the sum over outcomes of
 D_s(p,q)=s p+(1-s)q-p^s q^(1-s).
Use one-sided limits at endpoints (not 0^0=1). The worst deficit
G is the MINIMUM of these pair deficits. E=-log(1-G). The
absorption outcome has the same probability (1-t)/d under every
hypothesis and contributes zero to the deficit; normalization here
is per incident trial, NOT conditional on survival. We prove

 Ntot=0: G/g <= 9/8 (d=3), <= 5/4 (d=4);
 constructed: G/g >= 1+k/[g+(d-1)k] > 4/3 (d=3), > 9/7 (d=4).

1. Bright-real and residual decomposition. Absorb input phases
into the path basis so the probe is the all-ones vector divided
by sqrt(d). Write U_ma=<m|a>, rephase rows so b_m=sum_a U_ma
is real nonnegative. Let x_ma=Re U_ma on bright rows, zero on
dark rows, and y_ma=U_ma-x_ma on all rows. KD real parts equal
b_m x_ma/d, hence zero negativity gives x>=0, sum_a x_ma=b_m.
The entire dark row goes into y. The click probability for a is

 [(b_m-delta x_ma)² + delta² |y_ma|²]/d.

Splitting these two summands into distinguishable suboutcomes
can only increase D_s by Holder's inequality. The real part of
the column Gram identity gives Re<y_a,y_b>=I_ab-<x_a,x_b>.
Here and below x_a denotes a column, b as a subscript a path.
Put l_a=||y_a||²=1-||x_a||². Since sum_m b_m x_ma=1 and
sum_m b_m²=d, l_a<=1-1/d. Moreover
 l_a=sum_{j!=a}<x_a,x_j>.
Choose ONE pair a,b maximizing m=<x_a,x_b> among distinct paths.
Then m<=l_a,l_b<1 and l_a,l_b<=(d-1)m. This choice precedes
the Chernoff optimization. Interchange a,b if necessary for each
s to use 1/2<=s<1; all preceding bounds hold in either order.

2. Real-suboutcome bound. Set z=2s-1, A=2s(1-s)<=s. For
0<=v<=1, D_s(v²,1)<=A(1-v)²: at v=1 the value and slope vanish,
and the second derivative 2s-2s z v^(2s-2) is <=4s(1-s) on
(0,1]. Conversely D_s(1,v²)<=s(1-v)² because
v^(1-z)>=v[1+z(1-v)] by the tangent inequality for v^(-z).
Use continuity at zero. By homogeneity, since b_m-delta x_ma
is nonnegative, the real contribution divided by g is at most
 A ||(x_a-x_b)_+||² + s ||(x_b-x_a)_+||²
 <= A(1-l_a)+s(1-l_b)-2A m.
Indeed the sum of both squared norms is ||x_a-x_b||², and
the second alone is <=||x_b||² by nonnegativity.

3. Residual bound. For P_i=|y_ia|², Q_i=|y_ib|²,
 sum P_i^s Q_i^(1-s) >= (sum sqrt(P_i Q_i))² / B >= m²/B,
 B=(1-s)l_a+s l_b.
This is Cauchy applied to the two complementary powers followed
by weighted AM-GM and the real Gram identity. When B=0 take
m²/B=0 since both columns of y vanish. Thus the residual
contribution divided by g is <=s l_a+(1-s)l_b-m²/B.
Adding gives
 A+s+z(s l_a-l_b)-2A m-m²/B
 <= A+s+z C l_a-(2A+2 sqrt(z/s))m,  C=s+(1-s)/s,
using l_b=(B-(1-s)l_a)/s and AM-GM on zB/s+m²/B.
The z=0 and B=0 cases obey the same inequality.

4. Envelope. Since m>=l_a/(d-1) and l_a<=(d-1)/d, the
upper bound is at most the larger of
 A+s,  A+s+[(d-1)z C-2A-2 sqrt(z/s)]/d.
The former is <=9/8 by completing the square. In the latter
use sqrt(z/s)>=z and C=1+(1-s)²/s. For d=3 the correction
is <=[2z(1-s)²/s-2A]/3<=0. For d=4 the latter is at most
 s+A/2+z/4+3z(1-s)²/(4s)
 <=1-(1-s)²+1/4+3(1-s)²/4<=5/4.
All inequalities hold up to the one-sided support limits. This
bounds the chosen pair's supremum, hence the worst pair. For d=5
the unrounded second expression tends to 7/5 at s=1, already
above the construction's weak-attenuation limit 5/4. This is
a failure of the envelope, not a counterexample to advantage.

5. Construction. The unnormalized surviving states v_a are the
columns of (11^T-delta I)/sqrt(d), with Gram g I+k 11^T.
Gram-Schmidt them in path order and measure in that basis. They
are independent since g>0. Column i has no support after row i.
For i<j the coefficient as s tends to zero from above includes
only the mass of hypothesis j on the support of i (including
absorption). Thus the deficit is at least the squared norm of
the component of v_j orthogonal to the first i columns:
 n-i k²/(g+i k) = g[1+k/(g+i k)].
This follows by inverting the Gram matrix on its all-ones
eigenvector. The smallest bound occurs at i=d-1. Since
g/k=delta²/(d-2delta)<1/(d-2), the stated strict constants
follow. In row i of this triangular matrix the diagonal is the
positive residual norm and each later entry is positive (the
residual cross inner product is kg/[g+(i-1)k]). Earlier entries
vanish. The sum of the surviving states is (d-delta)psi, so
every row is bright in the empty device. For row i>1 a zero
under an earlier hypothesis forces x_ia=b_i/delta>b_i; hence
some other real KD entry is negative. These hypothesis-specific
zeros are not empty-device dark ports.

Scope. Not a sharp optimum. No necessity statement for dark
outputs at the absolute maximum, no d>=5 decision, no free-probe
comparison (absorption then need not cancel), no part (a).
```
