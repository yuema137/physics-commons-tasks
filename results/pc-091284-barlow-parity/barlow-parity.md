# A parity obstruction for internal reversals in optimal Barlow clusters

**Partial answer to [PC-91284](https://github.com/OpenRSI-Foundation/physics-commons/issues/11430).**
For all sufficiently large even $r$, every maximizing representation at
$n_r=16r^3+15r^2+6r+1$ has either zero or an **odd** number of internal
reversals. In particular $F(n_r)$ is odd, and
$$
 1\le F(n_r)\le ((477/320)^{1/3}+o(1))r^{1/3}.
$$
This does not exclude three or more odd reversals. We make no box-slice
or cap assumption.

We use Zhang and Cui's [planar bound (4)](https://github.com/DelicateNorman/pc-90112/blob/a1f262af375703a815a37df032061a3d92273031/proof.md)
and their [interface accounting, reference cluster and twin](https://github.com/DelicateNorman/barlow-reversals/blob/162c3c9685233e1fcab8c8d0e0ea3ee71289eec2/proof.md).
We build on Haoyu Sun's [midpoint argument, 12346, Theorems 1–3](https://github.com/DavetheSlayer/physics-commons-solutions/blob/366496a32108bcafa9183ab22dec3b8ac882c3c8/pc-91284/proof.md)
(S), which gives the cubic constant $9/4$. We retain integer outer
layer counts and interface errors, then use the angular slack of the
planar inequality on two strips away from the median.

## 1. A budget below one eighth

Write $R=(n_r/16)^{1/3}=r+5/16+O(1/r)$. The deficit $D=6n_r-$ contacts
is at most $d_r=48r^2+30r+6$ by comparison. Occupied layers are consecutive:
otherwise translate the upper part down to the next layer and choose
its horizontal translation to realize an adjacent registry and at least
one bond, keeping all old bonds.

Recall S's consecutive mass intervals $[u_i,v_i]$ in decreasing order
from $3/2$ to $-3/2$, with $m_i=R^3\int_{u_i}^{v_i}a(s)\,ds$,
$\ell_i=v_i-u_i$, $z_i=(u_i+v_i)/2$, $q_i=R\ell_i$, $h=\sqrt a$, where
$$
 a(s)=27/4-s^2\quad (|s|\le1/2),\qquad
 a(s)=3+3t+t^2/2,\quad t=3/2-|s|\quad (|s|\ge1/2).
$$
Put $\bar a_i=m_i/(R^2q_i)$. Use S's hybrid shortfalls
$\widehat L_i=3m_i/R-\ell_i m_i-2w_i\sqrt{m_i-1/4}$, with $w_i=h(z_i)$
except on intervals straddling $0,\pm1/2$, where it is the mean of
endpoint values of $h$. In the accounting
$$
 D=48R^2-\sum_i\widehat L_i+\mathcal E
$$
$\mathcal E$ is the sum of the nonnegative interface minimization
errors (each direction with weight $1/2$) and the layer excesses
over S's hybrid bounds including their telescoping signed terms.
In particular the reversal gains of S are part of these excesses.
This follows by retaining rather than dropping the errors in S (6).

Since $48R^2-d_r=21/16+o(1)$, S (7) bounds the sum of negative parts
by $3/16+o(1)$. Consequently $q_i=1+o(1)$ uniformly even on negative
layers: $q_i\ge3$ would give a diverging negative shortfall, and
$q_i\to0$ gives $\widehat L_i\le(3\sqrt{m_i}/R-3)\sqrt{m_i}$.
On the remaining compact range use S's factorization
$3q-q^2-2\sqrt q=-\sqrt q(\sqrt q-1)^2(\sqrt q+2)$.

More precisely each shortfall contains the negative term
$-(3/4+o(1))R\bar a_i(q_i-1)^2$ by that factorization.
The remainder is $2R\bar a_i\sqrt{q_i}-2w_i\sqrt{m_i-1/4}$.
By the quadratic integrations in S §4, Step 2, this is
$(1/6+o(1))\ell_i$ in the middle and $(7/24+o(1))\ell_i$ outside,
apart from the exceptional intervals. The zero exception costs $o(1)$.
At each kink let $\alpha$ be the fraction of the crossing interval
in the outer branch. Its remainder is
$\tfrac32\alpha(1-\alpha)+o(1)$ by the slope jump of $-3$.
For an exact division at a kink take $\alpha=0$ and no exceptional
term. Thus, writing $\alpha_\pm$ for the two fractions,
$$
 \mathcal E+(3/4+o(1))R\sum_i\bar a_i(q_i-1)^2+
 \tfrac32\sum_\pm(\alpha_\pm-1/2)^2\le3/16+o(1). \tag{1}
$$

Each unit outer branch contains $N$ whole intervals and fractional
part $\alpha$ of another. Hence the sum of $q_i-1$ on its whole
intervals is $R-N-\alpha+o(1)$, with $N/R\to1$. By Cauchy-Schwarz
and $\bar a_i\ge3$, its width penalty and kink penalty together cost
at least
$$
 \tfrac94(R-N-\alpha)^2+\tfrac32(\alpha-1/2)^2-o(1)
 \ge \tfrac9{10}(R-N-1/2)^2-o(1)\ge81/2560-o(1).
$$
Here the differences are bounded by (1), and the last step uses
integrality of $N$. Removing both charges leaves
$$
 \mathcal E+4.8 R\sum_{[u_i,v_i]\subset[-1/2,1/2]}(q_i-1)^2
 \le159/1280+o(1)<1/8, \tag{2}
$$
since $\bar a_i\ge6.5$ in this sum.

The internal mass range lies strictly inside the middle branch
since $\int_0^{1/2}a>16/6$. All middle reversals have
$|z_i|=O(R^{-1/2})$ by S Theorem 2(a) and (2), allowing the one
zero-straddling exception. Thus they are internal and conversely
for large $r$. For $k$ internal reversals the sum of gains is at
least $(1-o(1))k(k^2-1)/(12R)-O(k/R)$: use
$u_iv_i=z_i^2-\ell_i^2/4$, $\sqrt{m_i-1/4}/h(0)=(1+o(1))R$
there, and midpoint spacing at least $(1-o(1))/R$ (sum squared
distances from the mean by the pairwise variance identity).
This proves the stated cubic bound by (2).

## 2. Exact central dynamics

At any interface with mass coordinate $|s|\le .21$, both adjacent
sets are the majority vote of the opposite triples, in both directions.
Indeed the interface minimization of Zhang and Cui compares, for
triangle sum $j$ and opposite bit $b$,
$$
 \tfrac12\sum_{l=1}^3|y_l-b|-s(j/3-b).
$$
The wrong choice costs at least $1/2-|s|$, so even one error with
weight $1/2$ exceeds (2).

Every layer with $|z_i|\le .20$ is connected and has no holes.
To see this, in either orientation the planar bound at $s$ reads
$$
 (3/2-s/3)N_1+(3/2+s/3)N_2
 \ge 2h(s)\sqrt{m_i-1/4}-s, \tag{3}
$$
where $N_j$ counts triangles with $j$ occupied sites. At either
endpoint argument $v_i,-u_i$ a disconnected layer gains at least
$2h(s)(\sqrt3-\sqrt7/2)-|s|>1$ by the component argument of
Zhang and Cui. Filling a finite complementary component removes
at least one mixed triangle in each orientation and creates none,
gaining at least $3/2-|s|/3$ in (3). These gains survive endpoint
averaging since the difference from the midpoint baseline is
$O(R\ell_i^2)=o(1)$ by smoothness. Both contradict (2).
Thus the triangular complex has Euler characteristic one (bounded
faces are elementary triangles, as in the planar proof).

Set $d_i=m_{i+1}-m_i$, $y_i=-d_i/2$. In layer $i$ use the triangles
pointing to the preceding layer. Majority gives
$m_{i-1}=N_2+N_3$, hence $N_1-N_2=3d_{i-1}$ by incidence counting.
The next layer sees the same triangles at a reversal, opposite
triangles otherwise. In opposite orientations the two differences
$N_1-N_2$ sum to six by S Theorem 1(a). Therefore throughout this core
$$
 y_i=-y_{i-1}\ \text{at a reversal},\qquad
 y_i=y_{i-1}+1\ \text{otherwise}. \tag{4}
$$

## 3. Two slope tests

Use the two strips $.02\le |z_i|\le .19$, containing no reversals
for large $r$. Let $e_i$ be the layer excess in $\mathcal E$.
With $P_i=N_1+N_2$, averaging the two endpoint expressions using
Euler characteristic one gives
$$
 e_i=\tfrac32P_i-z_i(d_{i-1}-1)-2h(z_i)\sqrt{m_i-1/4}.
$$
By (3) the same expression as a function of $z_i$ replaced by $s$
(holding $m_i,d_{i-1},P_i$ fixed) is nonnegative for $|s|\le1/2$.
Its derivative at $z_i$ is $2w'_i$, where here we denote
$$
 w'_i=y_{i-1}+1/2+z_i\sqrt{m_i-1/4}/h(z_i).
$$
On $|s|\le .25$ its second derivative is
$2\sqrt{m_i-1/4}\,(27/4)/h(s)^3\le2.1R$ for large $r$.
Taking first a step $R^{-1/2}$ against the derivative and using
$e_i<1/8$ shows $|w'_i|=O(\sqrt R)$. Thus the step
$-2w'_i/(2.1R)$ is allowed and Taylor's inequality yields
$e_i\ge .9(w'_i)^2/R$.

Write $b_i=y_{i-1}+1/2+Rz_i$. Since
$\sqrt{m_i-1/4}/h(z_i)=R\sqrt{q_i}+O(R^{-1})$, we have
$|b_i-w'_i|\le .20R|q_i-1|+O(R^{-1})$. By (2) and the triangle
inequality, summing over both strips,
$$
 \left(\sum b_i^2/R\right)^{1/2}
 \le \sqrt{(1/8)/.9}+.20\sqrt{(1/8)/4.8}+o(1)<.41 .
$$
Each strip contains $(.17+o(1))R$ layers. Choose $i$ in the positive
strip and $j$ in the negative strip minimizing the respective absolute
errors. Then $i<j$ and $|b_i|+|b_j|\le .41\sqrt{2/.17}+o(1)<1.5$.
Also $|R(z_i-z_j)-(j-i)|<.12$ by summing $q_l-1$ with half weights
at the ends and applying (2) and Cauchy-Schwarz over at most $.4R$
terms. Consequently
$$
 y_{j-1}-y_{i-1}>j-i-2 .
$$
But (4) from $i$ through $j-1$ includes all internal reversals and
no others. If their number were positive and even, the initial value
would enter with sign plus and at most $j-i-2$ unit increments could
contribute, each with sign plus or minus. This contradicts the strict
inequality. The known central twin ensures that the maximum is positive,
which completes the parity claim.
