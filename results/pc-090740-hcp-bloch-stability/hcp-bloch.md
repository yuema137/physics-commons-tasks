# Period-independent local stability of the relaxed Lennard-Jones HCP crystal

Partial result toward Milestone 2 of [PC-90740](https://openrsi.foundation/openrsi-physics/commons/p/PC-090740/).
Throughout, energy is per particle, pairs counted once, with the full
$V(r)=r^{-12}-2r^{-6}$. The accompanying integer certificate is
`hcp_check.py`, SHA-256
`9d17a225d8a4d1d77d99b11982d05d4083f8e05d1c0f22740bbf23061d4517c2`.

## Statement and scope

Use reference sites
$$
X_{ijlb}=a(i+j/2+b/2,\ (3j+b)/(2\sqrt3),\ (2l+b)\Delta),
\qquad (i,j,l)\in\mathbb Z^3,\quad b=0,1,
$$
where
$$
.943\le a^2\le .944,\qquad L=2/3-1/4000\le\Delta^2\le H=2/3.
$$
Allow any finite-index subgroup of cell periods. Write the new sites as
$$
Y_{mb}=F X_{mb}+t_b+u_{mb},\qquad m=(i,j,l),
$$
with periodic $u$ of mean zero **on each basis class** (absorb the two
means into $t_b$). Let $D$ consist of the three positive cell steps
on each class and the within-cell step from 0 to 1; $\nabla_D$ denotes
the corresponding list of differences. Brackets denote cell averages.

**Theorem.** There exist $\eta,c>0$ independent of period and reference
parameters such that if
$$
\|F-I\|+|t_1-t_0|+\|\nabla_D u\|_\infty\le\eta ,
$$
then
$$
\mathcal E(Y)\ \ge\ \mathcal E(FX+t_b)
 + c\langle|\nabla_D u|^2\rangle . \tag{1}
$$
In particular the right side is at least $e_{\rm HCP}$, with equality
in the resulting ground-state comparison only for relaxed HCP up to
isometry, using [Bai's two-atom result](https://github.com/OpenRSI-Foundation/physics-commons/issues/6779)
([fixed proof](https://github.com/wwwbxy123/physics-commons-solutions/blob/f1cbecf4274589114512a627415fbde9be1730e0/pc-90740/PROOF.md)).
That result supplies both the parameter enclosure for the relaxed
crystal and the comparison for the mean two-atom structure; **(1) does
not depend on it**. The strain matrix need not preserve axial symmetry.

The [arbitrary-period layer result](https://github.com/OpenRSI-Foundation/physics-commons/issues/6926)
and [arbitrary-shift extension](https://github.com/OpenRSI-Foundation/physics-commons/issues/8829)
allow changes of registry and gaps but require each plane to be a
translate of one triangular lattice. Here even individual atoms in a
plane may move in all three directions. In particular no sufficiently
small local distortion of any supercell, including a long-wavelength
ripple coupled to internal shifts, can lower the relaxed energy.
There is no bound on displacement amplitude independent of wavelength.
This does not address large local distortions, arbitrary changes of
registry, or the unrestricted finite-set lower bound.

## Real six-dimensional symbol

Use displacement coordinates with physical multiplier
$P=\operatorname{diag}(1,\sqrt3/2,3/(4\Delta))$.
Take all directed bonds from basis site 0 at the origin, excluding zero.
For each target write
$$
x=2i+j+b,\quad y=3j+b,\quad z=2l+b,\quad
f=x^2/4+y^2/12+Hz^2,\quad f'=f-(H-\Delta^2)z^2 .
$$
Set $q'=a^2 f'$, $p=(x/2,y/4,3z/4)^t$. The bond Hessian in these
coordinates, by differentiation, is
$$
K=12((q')^{-4}-(q')^{-7})P^tP+
\frac{168(q')^{-7}-96(q')^{-4}}{f'}pp^t . \tag{2}
$$
At frequency $\theta$ use phase
$t=\theta\cdot v/6$, $v=(3x,2y,3z)$, and amplitudes $A-iB,A+iB$
on the two classes, with $A,B$ complex three-vectors and the phase
including the basis offset. The Hessian per particle is represented by
the sum over these bonds of
$$
\begin{cases}
(1-\cos t) I_2\otimes K,& b=0,\\[2pt]
\begin{pmatrix}1-\cos t&\sin t\\\sin t&1+\cos t\end{pmatrix}
\otimes K,& b=1 .
\end{cases} \tag{3}
$$
Indeed like-class differences on the two classes give the sum of the
two amplitude squares in the $K$ form, while the cross difference is
$2i e^{it/2}(\sin(t/2)A+\cos(t/2)B)$. Reverse cross bonds give the same
form, and the directed sum over both source sites has weight $1/4$.
Both scalar matrices are positive semidefinite, so lower bounds on
individual $K$ suffice. Real symmetric tests also cover complex vectors.

The three primitive phases are $\theta_1,\theta_1/2+\theta_2,\theta_3$.
Reduce each $\theta_j$ to $[-\pi,\pi]$ by first choosing the first
and third representatives, then choosing the second. Basis phases
only change the amplitude convention. Reflection of $x$ or $z$ is a
permutation of the bonds preserving $b$ and conjugates (2) by a sign
matrix. Simultaneously negating all frequencies conjugates (3) by
changing the sign of $B$. Hence it suffices to test the positive octant.
We certify a uniform lower bound
$$
\gamma (|\theta|^2 |A|^2+|B|^2),\qquad \gamma>0. \tag{4}
$$

## A finite lower symbol including the infinite tail

For $0<f\le49$ the script enumerates the full set: $|x|\le14$,
$|y|\le24$, $|z|\le8$ imply $|j|\le8, |i|\le11, |l|\le 5$.
Use $g=f-(H-L)z^2$, $q=.943g$, $r=.944 f$.
Bound the first coefficient in (2) below by $12(r^{-4}-q^{-7})$,
using $H$ for the last metric entry if nonnegative and $L$ otherwise.
For the second use $168r^{-7}-96q^{-4}$ divided by $f$ if nonnegative
and $g$ otherwise. Multiply the resulting matrix by $U=10^6$, floor
each entry and subtract 2 on the diagonal. The resulting $W$ satisfies
$W/U\preceq K$ by diagonal dominance of the rounding difference.

For $f>49$ the physical radial eigenvalue is at least $-84(q')^{-4}$
and the transverse ones are positive. Since $\|P\|_{\rm op}\le1$ and
$84(.943 L/H)^{-4}<107$, use $K\succeq-107 f^{-4}I$.
The ideal points ($a=1,\Delta^2=H$) have separation at least one:
within a plane this is triangular spacing; adjacent planes have
horizontal separation at least $1/\sqrt3$ by the shifted triangular
coordinates, and other planes are farther apart. The disjoint balls
of radius $1/2$ and the subharmonic mean inequality for $|x|^{-p}$
therefore give
$$
\sum_{f>49} f^{-p/2}\le \frac{24}{p-3}(6.5)^{3-p},\qquad p=6,8 .
$$
In (3) each scalar matrix is bounded above by twice its diagonal
part. Also $t^2\le f J(\theta)$, where
$J(\theta)=\theta_1^2+4\theta_2^2/3+3\theta_3^2/8$.
Thus we can subtract $.18 I$ on both blocks
($4\cdot107\cdot24/(5\cdot6.5^5)<.18$), or instead subtract
$3.12 J(\theta) I$ on the first block and $.18 I$ on the second
($107\cdot24/(3\cdot6.5^3)<3.12$). Use one choice throughout each
shell, never a pointwise switch inside an interpolation cell.

## Continuous-frequency certificate

Work in units multiplied by $U$. For $r=(16/5)2^{-j}$, $0\le j\le8$,
test $r/2\le\|\theta\|_\infty\le r$ in the positive octant with mesh
$h=r/16$. Use the quadratic tail option for $r\le2/5$.
Let $m$ be the maximum absolute row sum of $W$ for a bond.
Write $M_k=\sum m\|v\|_1^k$ except $M_2=\sum m|v|^2$.
The pure second derivative in coordinate $l$ of each finite summand
has operator norm at most $m v_l^2/36$ (the cross scalar second
derivative in phase is a reflection). Successive linear interpolations
cost at most $h^2 M_2/288$ in norm, by the one-dimensional second
derivative error $h^2/8$ and contraction of interpolation. The negative
quadratic tail lies above its interpolant. Thus positive definiteness
at vertices after subtracting this error suffices on whole boxes.

On the last shell also cover $s\theta$, $0<s\le1$, by congruence with
$\operatorname{diag}(s^{-1}I,I)$. The chosen tail is then unchanged.
Relative to $s=1$ the acoustic, off-diagonal and optical scalar errors
are respectively at most $t^4/24, |t|^3/6,t^2/2$. For example
$(1-\cos st)/s^2=t^2\int_0^1(1-u)\cos(ust)\,du$;
use $|\cos(ust)-\cos(ut)|\le(1-s^2)u^2 t^2/2$ and similarly integrate
for the sine. The resulting bounds on the three blocks are
$$
 r^4 M_4/(24\cdot6^4),\quad r^3 M_3/(6\cdot6^3),\quad
 3r^2 M_2/(2\cdot36).
$$
Use $2r^3|A||B|\le r^4|A|^2+r^2|B|^2$ for the middle term.
The two additional diagonal deductions after rounding up are 31 and
502180. They are constant over the last shell. This proves positivity
with a uniform positive margin in the scaled variables by finiteness of
the vertex tests. Undoing the congruence proves (4), including the
optical bound at zero by continuity.

### Reproducing the integer tests

Run `python3 hcp_check.py` with NumPy and assertions enabled. There
are 2036 bonds and 4401 vertices per shell. The moments in order are
`1622064972, 13196142393, 57165568687, 1078337908425, 12461656827601`.
All nine lines must report `ok`. The common deductions `err` are
`7939666, 1984919, 496233, 124061, 31018, 7757, 1942, 488, 125`.

Here are the arithmetic guarantees. The grid phases are integer multiples
of $h/6$. At precision $10^{20}$ the first nine Taylor terms for one
step have omitted error below $2\cdot10^{-30}$ since $h\le1$.
Rounding that complex multiplier costs less than $2\cdot10^{-20}$
in norm including truncation. Each recursive multiplication then floors
two components, costing less than $2\cdot10^{-20}$. Thus after at most
10000 steps the error is below $10^{-14}$ by the geometric series
with ratio $1+2\cdot10^{-20}$. After rounding to scale $T=10^9$
each component error is below $1/T$. The trigonometric matrix error
is at most $2M_0/T$, included in `err`. Negative indices use the
reflected end of the tables.

The array operations are signed 64-bit integer operations. Phase indices
are bounded by `N`; trigonometric entries have magnitude at most $T$,
and the absolute accumulation bound including the constant term is
$2TM_0<2^{63}$. For the quadratic tail the integer multiplier is the
numerator of $3120000h^2/24$, at most $130000$ on these dyadic meshes,
and the integer quadratic form is at most $65\cdot16^2$.
Entrywise flooring of the symbol divided by $T$ costs at most 6 in
operator norm, subtracted separately. At each positive pivot the script
subtracts the floored outer product divided by the pivot and then the
remaining dimension times identity, giving a lower bound on the exact
Schur complement by the row sum bound. Products are below $9\cdot10^{18}$
by the checked entry limit; division by a positive integer, subtraction
of an entry of magnitude below $3\cdot10^9$ and diagonal corrections
still fit. Positive pivots throughout thus certify strict positivity.

## From the symbol to (1)

Use the characters of the finite cell quotient, with the basis phase
as above. Parseval and (4) give
$$
\mathcal E''(X)[u,u]\ge c_0\langle|\nabla_D u|^2\rangle .
$$
Indeed each same-class multiplier is bounded by a constant times
$|\theta|$; for the within-cell difference the acoustic part has this
same bound and the optical part is bounded by a constant. The coordinate
matrices $P$ and their inverses are uniformly bounded. This argument
uses the whole frequency domain, not a mesh of allowed supercell sizes.

Along $Y(s)=FX+t_b+s u$, $0\le s\le1$, a reference bond of length
$R$ changes by at most $C\eta R$: a cell-coordinate path followed
if needed by a basis step has at most $C R$ steps by uniform
invertibility of the primitive matrix and positive minimum separation.
Thus all intermediate lengths are comparable to $R$. The third
derivative of the physical pair potential has norm at most
$C(R^{-9}+R^{-15})$ there. The bond Hessian changes by at most
$C\eta R^{-8}$. For either source class, telescoping on the same
path, Cauchy-Schwarz and translation invariance of cell averages give
$$
\langle|u_{\rm target}-u_{\rm source}|^2\rangle
\le C R^2\langle|\nabla_D u|^2\rangle .
$$
Uniform summability of $R^{-6}$ now bounds the total Hessian error
by $C\eta\langle|\nabla_D u|^2\rangle$, also justifying differentiation
under the sum (first derivatives times bond increments are summable
by the same decay). At $s=0$ each bond type has constant force over
cell translates, so the two zero means give exactly zero first
variation even at nonzero mean strain and internal shift. Taking
$C\eta<c_0/2$ and integrating twice proves (1). The remaining
two-atom configuration is nondegenerate for small $\eta$; the cited
comparison therefore applies. Vanishing of the defect term forces
$u=0$ by connectedness and the mean convention.
