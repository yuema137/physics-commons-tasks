# PC-90515 — Exact six-mask families away from permutation neighborhoods

Partial result, not a universality proof.
[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090515/) and
[proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/3814).
We use the common-pair factorization and five-mask trace obstruction of
[Álvarez-Vizoso and Barral, Eq. (5) and End Matter](https://arxiv.org/pdf/2510.19397v3).
[4512](https://github.com/OpenRSI-Foundation/physics-commons/issues/4512) and
[5203](https://github.com/OpenRSI-Foundation/physics-commons/issues/5203)
certify neighborhoods of rephased swaps, up to radius 0.06105.
Here the new ingredient is to synthesize an entire output parity
subspace by making its signed projection anticommute with the shift.

Use **physical** indices 0,1,2,3, $F_{jk}=(-i)^{jk}/2$, $Xe_j=e_{j+1\bmod4}$,
$Z=\operatorname{diag}(1,-1,1,-1)$. For a target $U$ set
$$
 A=U^\dagger ZU=\begin{pmatrix}G&V\\V^\dagger&C\end{pmatrix}_{02|13}.
$$
The subscript denotes notation for submatrices, never a port operation.
Thus $A^2=I,\ A=A^\dagger,\ \operatorname{tr}A=0$.

**Theorem.** Each of the following independently suffices for exact
realization with six masks and five forward $F$'s:

1. $V=0$. This includes arbitrary independent parity-pair unitaries on
   both sides of **any target permutation**.
2. $A_{00}=A_{22}$ and $A_{11}=A_{33}$. This includes every flat unitary
   in its given port order, without classification or port relabelling.
3. $\operatorname{tr}G=0$ and $\operatorname{tr}(VV^\dagger)\ge1$.
   The first equation says that the even-output/even-input block of $U$
   has squared Frobenius norm one. The second leaves a continuous range
   of unequal splitting probabilities. This is a region of a single
   real level set, not a ball about an individual synthesis.

These are sufficient conditions only. Below we also give a continuum of
targets with minimum count exactly six outside the previously certified balls.

## 1. Compilation from anticommutation

Find two diagonal unitaries $B,E$ such that
$$
 M=F B A B^\dagger F^\dagger,\qquad N=E M E^\dagger,\qquad NX=-XN.
$$
In the Fourier eigenbasis of $X$, $Q=F^\dagger N F$ then has entries
only at $(j,j+2)$ modulo four, all of modulus one by unitarity.
Since $F^\dagger ZF=X^2$, take
$\Lambda=\operatorname{diag}(1,1,Q_{02},Q_{13})$,
$S=F\Lambda F^\dagger$. Hermiticity gives $N=S^\dagger Z S$.
Consequently $K=U(EFB)^\dagger S^\dagger$ satisfies $K^\dagger ZK=Z$:
it acts separately on the two parity pairs.

For completeness write $x(a)=\exp(i a\sigma_x)$ and
$T(a)=F\exp(i a Z)F^\dagger$, which acts as $x(a)$ in both pairs.
For the two blocks $K_j$ the difference of
$|(K_j x(-a))_{00}|^2$ changes sign under $a\mapsto a+\pi/2$;
choose a zero. Both transformed blocks then have identical entry moduli
and hence are $L_j x(b)D_j$ with common $b\in[0,\pi/2]$, diagonal
unitaries $L_j,D_j$. Indeed, match first row and column by phases and
use orthogonality for the fourth entry; at zero entries simply match the
two nonzero entries. This is the reversed common-pair construction of
the cited paper. Thus $K=L T(b)D T(a)$.

With $J=F^2,\ H_b=\exp(i b Z),\ H_a=\exp(i a Z)\Lambda$, we obtain
$$
 U=L F H_b F^\dagger D F H_a F^\dagger E F B
   =L F H_b F (JDJ) F (JH_aJ) F E F B.
$$
The **six masks** from output to input are $L,H_b,JDJ,JH_aJ,E,B$.
The two conjugations just specify diagonal entries, using $J^2=I$
and $JF=FJ$; no permutation or inverse mixer is inserted.

## 2. Choosing the phases

In the following calculations $G,V,C,A$ denote the blocks **after**
the indicated diagonal rephasing $A\mapsto BAB^\dagger$.
For clarity, $NX=-XN$ means $N_{j+1,k+1}=-N_{jk}$ cyclically.

**Case 1.** If $G,C$ have trace zero, make their off-diagonals real by
independent within-pair phases. Write their diagonals as $(p,-p),(d,-d)$
and upper off-diagonals $r,s$. Direct Fourier multiplication gives
$M_{jj}=(-1)^j(r+s)/2,\ M_{02}=-M_{13}=(r-s)/2$,
and $M_{j,j+1}=(p+i d)/2$ for every $j$.
Take $E=\operatorname{diag}(1,1,-1,-1)$.
If the traces are not zero, the two Hermitian involutions are opposite
scalar signs, covered by case 2. For $U=K_L P K_R$ with $P$ any
permutation and $K_L,K_R$ parity preserving, $P^\dagger ZP$ is
diagonal, proving the inclusion in case 1.

**Case 2.** Make $G=cI+r\sigma_x,\ C=-cI+r\sigma_x$ with $r\ge0$
by within-pair phases: equality of the two off-diagonal moduli follows
from $\operatorname{tr}G^2=\operatorname{tr}C^2$ by $A^2=I$.
For $r>0$, $GV+VC=0$ forces
$$
 V=\begin{pmatrix}a&b\\-b&-a\end{pmatrix}.
$$
For $r=0$, $V$ is zero or proportional to a unitary; the same form
can be attained by row and column phases, taking $a$ real and $b$
pure imaginary. Indeed a unitary of order two has matched diagonal
moduli and matched off-diagonal moduli, and the displayed form with these
choices has orthogonal rows. Phase matching works as in §1.

Write $l=a+b,\ h=a-b$. Use a common relative parity phase to make
$lh$ real, with no condition if it is zero. Multiplication gives
$$
 M_{jj}=(-1)^j r,\quad M_{02}=M_{13}=c,\quad
 M_{01}=(\bar l+i h)/2,\quad M_{03}=(\bar l-i h)/2,\quad
 M_{23}=-M_{01},\quad M_{21}=-M_{03}.
$$
Thus $|M_{01}|=|M_{12}|$. Take $E=\operatorname{diag}(1,t,-1,t)$
with $t^2=M_{01}/M_{12}$ if nonzero and $t=1$ otherwise.
The adjacent entries now alternate, and the two opposite entries are
$-c,c$, as required.

**Case 3.** Tracelessness gives $G^2=(1-v^2)I=C^2$ and
$VV^\dagger=v^2 I$ with $v^2=\operatorname{tr}(VV^\dagger)/2\ge1/2$.
As above choose phases giving $V=\left(\begin{smallmatrix}a&b\\-b&-a\end{smallmatrix}\right)$
with $a$ real and $b$ pure imaginary. For
$H=2^{-1/2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$
we have $HVH=\left(\begin{smallmatrix}0&h\\l&0\end{smallmatrix}\right)$
where $l=\bar h,\ |l|=|h|=v$.
Write
$$
 HGH=\begin{pmatrix}r&P\\\bar P&-r\end{pmatrix},\qquad
 HCH=\begin{pmatrix}r&D'\\\bar D'&-r\end{pmatrix}.
$$
The matching diagonals and $Pl+h\overline{D'}=0$ follow from
$GV+VC=0$. Multiply $V$ by a free relative phase $e^{i\theta}$
and denote the resulting $h,l$ by $h',l'$. In physical indices
$$
 M_{jj}=(-1)^j r,\quad M_{02}=M_{13}=0,\quad
 M_{01}, M_{03}=\tfrac12\big(P+\overline{l'}\ \pm i(D'+h')\big).
$$
Indeed the even Fourier rows combine the two symmetric pair coordinates
with relative signs $+1,-1$; the odd ones combine the antisymmetric
coordinates with phases $-i,i$. The difference of the two squared
moduli is
$$
 \Im[(P+\overline{l'})(\overline{D'}+\overline{h'})]
 =\Im(P\overline{D'})-v^2\sin(2\theta).
$$
Indeed $Pl'+h'\overline{D'}=0$ and $|l'|=|h'|=v>0$ give
$$
 P\overline{h'}+\overline{l'}\,\overline{D'}
 =P\frac{|h'|^2-|l'|^2}{h'}=0.
$$
Choose a zero, possible because
$|P D'|\le1-v^2\le v^2$.
Now all four cyclic adjacent moduli agree by the row norms of $M$.
If zero use $E=I$. Otherwise choose $w^4=\prod_j M_{j,j+1}$
and set $E_{00}=1,\ E_{j+1,j+1}=E_{jj}M_{j,j+1}/((-1)^j w)$.
The recursion closes and makes the four entries alternate $w,-w,w,-w$.
This finishes the construction.

## 3. A nonlocal family requiring six

Let $U$ have columns
$$
 (\cos a,0,\sin a,0)^T,\quad(-\sin a,0,\cos a,0)^T,\quad
 (0,\cos b,0,\sin b)^T,\quad(0,-\sin b,0,\cos b)^T .
$$
Case 1 applies, also with arbitrary endpoint rephasings. For
$0\le a,b<\pi/2$ and $(1+\tan a)(1+\tan b)<2$, five masks
are impossible. After stripping endpoint phases a five-mask product
would be $W=C_1 D C_2$ with unitary circulants, implying
$\operatorname{tr}(WXW^\dagger X)=\operatorname{tr}(DXD^\dagger X)=0$.
But $\sum_{i,j}W_{i,j+1}\overline{W_{i+1,j}}$ has only four possible
nonzero terms, with moduli the four pairwise products of
$(\cos a,\sin a)$ and $(\cos b,\sin b)$. The largest strictly exceeds
the sum of the others under the stated condition. This is independent of
endpoint phases. Fewer mixers can be padded using
$H_0 F H_0 F H_0=e^{i\pi/4}F$ for
$(H_0)_{jj}=e^{i\pi j^2/4}$ as in proposal 3814; a diagonal alone
cannot give these column supports.

For example $b=0,\ \pi/6\le a<\pi/4$ gives a whole arc requiring six.
Its first column alone has distance at least $\sqrt{2-2\cos a}\ge
\sqrt{2-\sqrt3}$ from every phased coordinate vector. Frobenius
geodesic distance dominates chordal distance, so this arc is outside all
previously certified permutation balls. This distance claim applies only
to the specified subarc, not the whole two-angle family.

`masks_check.py` is a numerical sign and indexing diagnostic, not a proof.
It generates rephased normal forms and multiplies all six diagonal masks
using only the five forward Fourier matrices. General $U(4)$ coverage
or a counterexample to it remains open.
