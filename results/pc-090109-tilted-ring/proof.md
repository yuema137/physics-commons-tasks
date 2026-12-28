# PC-90109 — Fourier ring with an arbitrarily tilted auxiliary ray

Partial exclusion, not a determination of the threshold.

[Question](https://openrsi.foundation/openrsi-physics/commons/p/PC-090109/).
[Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/1294)
treated two qubit bases and a ray or three bases, with extensions.
[Chen](https://github.com/OpenRSI-Foundation/physics-commons/issues/1362)
treated a Fourier ring with an axial auxiliary, including diagonal extensions;
see [Section 6](https://github.com/Yuteng-Chen/openrsi-physics-solutions/blob/c8952490660ae3d1b5b0e75c6caca3e7d3578753/PC-90109/paper.tex).
We use the same fixed-internal-label compression and nonnegative polynomial
interpolation principles. [Qian](https://github.com/OpenRSI-Foundation/physics-commons/issues/1391)
checks individual rational witnesses, not exclusions.

## Statement

Let $q=4,5,\ \zeta=\exp(2\pi i/q)$. Use the $q+1$ spatial columns
$$
 u_j=(1,x\zeta^j)^T,\quad 0\le j<q,\qquad
 u_A=(a,b e^{i\theta})^T,\quad x,a,b\ge0 .
$$
For their Gram matrix $H$, and **every** finite-dimensional internal correlation
matrix $S$,
$$
 \operatorname{per}(H\circ S)\le p=\operatorname{per}H
 =q!\left[(q+1+x^{2q})a^2+(1+(q+1)x^{2q})b^2\right].
$$
In fact this holds for any internal state separable across the auxiliary/ring
cut, allowing entanglement within the ring. When $x>0$ and $a+b>0$,
equality for product states requires identical rays, and these suffice.
Nonsingular diagonal congruences preserve this result; scaling makes $H$
a contraction. We do not require that these columns already form an isometry.
The formula for $p$ follows from multiplying $X^q-(-xY)^q$ by
$aX+b e^{i\theta}Y$, weighting squared coefficients by occupation factorials.
Swapping the two spatial coordinates, reversing the ring and rescaling
reduces $x>1$ to $1/x$. Take $a+b=1$ by homogeneity; the zero column is trivial.

The extension here is the **entire complex projective auxiliary direction**
at every ring latitude. For instance take $x=1/2,\ u_A=u_0$.
All spatial overlaps are nonzero, so the exact orthogonal-pair families do
not apply. There is a repeated ray, impossible for a nondegenerate axial
ring with one pole (the collapsed ring has $q$ identical rays).
No positive diagonal addition can produce this example: if $H\ge c e_i e_i^*$
with $c>0$, then $e_i\in\operatorname{ran}H$, whereas deleting any one
column still leaves two independent columns. This separates the exact families,
not necessarily all perturbation neighborhoods.

## Reduction of the internal dimension

Take a pure auxiliary state with label 0 by unitary invariance. In the
orthonormal ring word basis, let $T$ be the map multiplying the linear
forms for the assigned spatial columns and internal letters, including
the auxiliary. Use commuting variables $X_c,Y_c$ per letter $c$;
distinct monomials are orthogonal with squared norm the product of all
exponent factorials. This is the bosonic creation map: the inner product
of two such products sums the pairwise overlaps over all matchings, by
expanding monomials. In particular $T^*T$ is a compressed sum of permutation
operators with spatial weights, and its expectation on a product is the
required permanent. Separability follows by convexity.

It suffices to use two letters besides 0. Indeed $T^*T$ intertwines the
tensor powers of **any linear map** of the internal space fixing 0 and
mapping the orthogonal complement into a new complement, since the
permutations commute with the common map and the auxiliary projection
commutes across it. The same is true of $T$ with the induced substitution
of output variables. If an eigenvector in a sector with $k>0$ nonzero
letters has eigenvalue at least $p>0$, its output polynomial is nonzero.
Choose an evaluation where it does not vanish. For each nonzero letter
$c$, send it to the two-component vector of the evaluation values of
$X_c,Y_c$ in the new complement. Evaluating the new variable pairs for
letters 1 and 2 at $(1,0),(0,1)$, respectively, recovers that nonzero
value, keeping the label-0 variables unchanged. Thus the mapped input is
nonzero with the same eigenvalue. The complement map preserves the total
number $k$ of nonzero letters but can mix their finer histograms.
The target compressed operator preserves each histogram separately, so
any nonzero histogram component is still an eigenvector. Test every histogram
$m=(q-k,k-h,h),\ 1\le k\le q,\ 0\le h\le\lfloor k/2\rfloor$
by label exchange. The omitted all-zero input attains $p$.

## A small real Gram matrix and only two phase tests

Index columns by words $w$ of histogram $m$, rows by $0\le r_c\le m_c$.
Put $d=|r|$. Define the ring coefficient matrix at $x=1$ by
$$
 F_{r,w}=\sum_{B:\ \#\{j\in B:w_j=c\}=r_c\ \forall c}
                 \zeta^{\sum_{j\in B} j}.
$$
At $x$ the row acquires $x^d$. The matrix $G=FF^*$ is real integral:
permuting all sites by multiplication by a unit modulo $q$ leaves the sum
invariant, so each cyclotomic conjugate agrees. `gram` counts residues
directly and checks the equalities needed to reduce the sums to integers.
Rotating sites by one also shows $G_{rs}=0$ unless
$|r|\equiv |s|\pmod q$. The two extreme rows of $F$ are proportional
constant rows. Hence the residue-zero block has rank **one**.

Choose independent rows by positive pivots of $G$, starting at row zero;
write their indices as $I$, set $K=G[:,I], J=G[I,I]$.
On inputs $F[I,:]^*z$, squared norm is $z^*Jz$, ring coefficients are
$x^d K_r z$; the orthogonal complement is killed by $T$.
With $f_r=\prod_c r_c!(m_c-r_c)!$, the slack $pJ-T^*T$ in these coordinates
(i.e. subtracting the pulled-back squared output norm) has diagonal-block part
$$
 pJ-\sum_r f_r x^{2d}\big[(1+m_0-r_0)a^2+(1+r_0)b^2\big]K_r^* K_r.
$$
For each $r_0<m_0$, also subtract
$$
 ab\, f_r(1+r_0)x^{2d+1}
 \big[e^{i\theta}K_{r+e_0}^*K_r+e^{-i\theta}K_r^*K_{r+e_0}\big].
$$
These are the only collisions: auxiliary $Y_0$ on row $r$ and $X_0$
on row $r+e_0$ give the same monomial.

For each pivot row $i\in I$ put $d_i=|i|$ and substitute
$$
z_{\rm original}=\operatorname{diag}_{i\in I}
  (e^{i(d_i\bmod q)\theta})z_{\rm real}.
$$
The new coordinates can still be complex. All phases cancel except at $d=q-1$, where
the two factors are $e^{\pm iq\theta}$. Every such entry touches the
single residue-zero coordinate. Deleting it gives a real symmetric
phase-independent block $D$. If the two real endpoint matrices with
wrap signs $+1,-1$ are positive definite then $D>0$; the remaining
scalar Schur complement is affine in $\cos(q\theta)$, since its coupling
vector is $v+e^{iq\theta}w$ with real $v,w$. Hence both endpoint tests
suffice. This is not interpolation of the original auxiliary state.

## Integer certificate

Run `python3 -B ring.py` from this directory, without optimization. No
external package or downloaded certificate is needed. For each sign
`coefficients` forms the real symmetric lower triangle in powers of $x$
and $b^2,ab,a^2$. On $0\le x\le1/2$ the zero-residue diagonal is
$q!J_{00}k(a^2+x^{2q}b^2)$; first remove its second summand, then scale its
row and column by $(a+b)/a$. This divides out exactly since its off-block
entries are multiples of $ab$. Proving the resulting polynomial positive
definite suffices by undoing the congruence for $a>0$. At $a=0,x>0$
the original coupling vanishes and the removed term is strictly positive,
while the complementary block remains positive. At $x=0$ continuity
gives only the non-strict inequality; no strictness is claimed there.
On $1/2\le x\le1$ no change is needed.

For an interval $[l/d,r/d]$ substitute $x=(l+ru)/(d+du)$, clearing
the denominator to power $2q$; independently for $a$ use the analogous
substitution with variable $v$, $b=1-a$, clearing to power 2.
`weights` expands by the binomial theorem. If all coefficient matrices
are positive definite, the polynomial is positive definite throughout,
including upper endpoints by the leading coefficients. `verify` otherwise
bisects alternating axes and requires both children to pass. `positive`
uses fraction-free elimination with exact divisions and positive pivots.
The recursion depth guard raises on failure, never accepts an unresolved box.

Expected totals: $q=4$: 210 leaf boxes, 5,670 matrix tests;
$q=5$: 436 leaf boxes, 14,388 matrix tests. The 20,058 tests count
only coefficient matrices of accepted leaves, excluding all trials on
parent boxes that required subdivision. The dimensions after
compression are at most 13. This covers a continuum of tilted devices,
not arbitrary spatial configurations. In particular neither existence
nor nonexistence of a general five- or six-photon witness follows.
