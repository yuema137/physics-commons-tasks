# Fourteen intervals are necessary and sufficient for third-order Pauli decoupling

**Partial result for [the universal qubit decoupling problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/11416).** For Pauli toggling frames, allowing arbitrary positive durations and arbitrary order of the frames, the exact minimum is 14. In fact this excludes every sequence of at most 13 intervals using at most four distinct projective qubit frames, even if chosen freely. The bath is arbitrary and need not commute. The minimum with more than four frames remains open.

The [proposal's evidence](https://github.com/hmyuuu/OP/blob/147fb451fe530ea63f2f38ca88e26f1e7e964d4b/proposals/op-0055-third-order-dynamical-decoupling-intervals/sources.md) gives a general lower bound 10 from single-coupling moments, and a numerical search over 43,474 inequivalent 13-interval Pauli words, not an exclusion. The [14-interval construction and exact verifier](https://github.com/hmyuuu/OP/blob/147fb451fe530ea63f2f38ca88e26f1e7e964d4b/proposals/op-0055-third-order-dynamical-decoupling-intervals/verify_proposal.py) give the upper bound used here. The new lower bound uses multi-coupling words to force a common covariance matrix and a rigid grouping of the intervals; it does not depend on a numerical residual.

## Reduction and translation invariance

First-order cancellation makes the weighted average of the frame conjugations the completely depolarizing map. Its normalized Choi matrix is $I_4/4$, while each frame contributes a rank-one projector onto its normalized vectorization. Hence at least four frames are needed. With exactly four, the square matrix of weighted vectors times two is unitary, so the frames are Hilbert–Schmidt orthogonal with total time $1/4$ each. Common left multiplication makes one the identity, and the other three traceless unitaries are Pauli matrices along orthogonal axes up to phases. A common basis change gives the standard Pauli frames. These transformations preserve universal cancellation by relabeling the arbitrary Hamiltonian or conjugating the answer.

Label the four frames by the Klein group $G$, with time normalized to one. The four Hamiltonian letters in the toggling frame have system factors $\chi_i(g)P_i$, where $P_i=I,X,Y,Z$ and $\chi_i$ are their conjugation signs, the four characters of $G$. Each ordered Dyson integral of at most three characters must vanish if their character product is nontrivial: the Pauli product is then traceless and invertible. To isolate any ordered word of length $r$, take a bath path on vertices $0,\ldots,r$ with each Hermitian bath letter the sum of the undirected edges labeled by that letter in the desired chronological word. At degree $r$ the matrix element from $0$ to $r$ has only the forward path. Thus no assumption of independence of formal words in a fixed small bath is needed.

Consequently all ordered integrals through degree three of frame indicators are invariant under simultaneous translation of their labels: expand each indicator in characters, so the only terms surviving acquire factor one. This includes products of cumulative integrals against a last indicator by splitting the earlier times into their possible orders.

Write $C_a(t)=4\int_0^t 1_{\{g(s)=a\}}ds$. Each coordinate runs from zero to one. For distinct $a,b$, translation swaps them, so
$$
\int C_b\,dC_a=\int C_a\,dC_b=1/2 .
$$
Under probability measure $dC_a$ the vector $(C_{a+x})_{x\ne0}$ has mean $(1/2,1/2,1/2)$ and a covariance matrix independent of $a$, by the degree-three invariance.

## A short word forces two balanced groups

Assume at most 13 intervals. Some label occurs at most three times. The vector above is constant on each of that label's intervals; its covariance therefore has rank at most two. Take a common nonzero null vector $v$. On **every** interval of **every** label $a$,
$$
\sum_{x\ne0}v_x(C_{a+x}-1/2)=0 ,
$$
since each interval has positive mass. The first interval gives $\sum v_x=0$. On the second interval just the first label has accrued positive time among the other coordinates, so $v_h=0$ for the nonzero difference $h$ of the first two labels. The remaining coefficients are opposite and nonzero.

Split the labels into the two cosets of $\{0,h\}$, called groups A and B. Throughout each A interval the two B coordinates coincide, and conversely. Hence **each maximal run of a group** has equal positive increments of its two coordinates, by equality before and after the run (also at times zero and one). Call this common increment its mass. Each run costs at least two intervals. The masses within either group sum to one.

For one group write $U,V$ for its two coordinates, $P=(U+V)/2$, $D=U-V$ and $X$ for the other group's average coordinate. Translation by $h$ interchanges $U,V$ and fixes $P,X$. Thus
$$
\int D\,dP=\int XD\,dP=\int PD\,dP=0. \tag{1}
$$
Translation between groups also gives
$$
\int X\,dP=\int P\,dX=1/2,\qquad
\int (X-1/2)^2dP=\int(P-1/2)^2dX . \tag{2}
$$
In particular each group needs at least two runs. If one has just one, $X$ is constant during its run, necessarily $1/2$, while $P$ takes values zero and one during the other group's motion, contradicting (2). There are therefore four, five or six alternating runs.

## Local integrals

For a run of mass $a$ starting at $P=p$, set
$$
L=\int_{\rm run}D\,dP,\qquad
M=\int_{\rm run}(P-p-a/2)D\,dP .
$$
In two intervals $L=\pm a^2/2$, $M=0$. In three intervals, with $U$ advancing by $fa$, then $V$ by $a$, then $U$ by $(1-f)a$, where $0<f<1$,
$$
L=a^2(2f-1)/2,\qquad M=-a^3 f(1-f)/4 .
$$
Both signs reverse if $V$ starts. These follow by integrating the piecewise linear $D$ with slopes $+2,-2,+2$ in $P$, and breakpoints at $p+fa/2,p+(f+1)a/2$. In particular a genuine three-interval run has strictly smaller $|L|$ than a two-interval run of equal mass, and nonzero $M$.

For each group, letting $X_i$ denote the constant other-group coordinate on run $i$, (1) says
$$
\sum L_i=\sum X_iL_i=\sum[(p_i+a_i/2)L_i+M_i]=0. \tag{3}
$$
If there are two runs, their $X_i$ are distinct. Hence both $L_i$ vanish, so at least six intervals are needed. With exactly six both runs have three intervals and $f=1/2$; cancellation of the two $M_i$ requires equal masses.

## Excluding all remaining patterns

*Four runs.* In order ABAB, if the first A and B masses are $a,b$, (2) requires $(1-a)b=1/2$. Neither group's masses can be equal since $0<a,b<1$. Thus each costs at least seven intervals.

*Three two-interval runs of one group.* We record a consequence used below. Denote the masses by $a,b,c$. The $X_i$ are strictly increasing, so the first two equations of (3) force alternating signs of $L_i$, giving $b^2=a^2+c^2$. Since all $M_i=0$, subtracting the middle midpoint times $\sum L_i$ from the last equation yields
$$
a^2(a+b)=c^2(b+c).
$$
Thus $a=c$, $b=\sqrt2 a$, and $X_2=(X_1+X_3)/2$. By (2) their mass-weighted average is $1/2$, so $X_2=1/2$ and $X_1+X_3=1$.

*Six runs.* At most 13 intervals force one group to have three two-interval runs. It either starts first but ends before the other group ($X_1=0,X_3<1$), or starts second and ends last ($X_1>0,X_3=1$). Both are impossible.

*Five runs.* Write ABABA. If A costs six intervals, the preceding three-run calculation gives masses $a,\sqrt2 a,a$ with $a=1/(2+\sqrt2)$ and B masses $1/2,1/2$. Taking $P$ for A, the two variances in (2) are $a/2$ and $(1/2-a)^2$, unequal.

Otherwise A costs seven intervals and B exactly six. Thus B has equal masses. By (2) A's two outer masses coincide, and $X_i=0,1/2,1$ gives $L_1=L_3$, $L_2=-2L_1$ by (3). A consists of two two-interval runs and one three-interval run. The latter cannot be outer because then the outer $|L|$ would differ. If it is central, the symmetric outer midpoints and $L_1=L_3$ make the midpoint terms of (3) cancel. This leaves the nonzero central $M_2$ alone, a contradiction.

This exhausts the possible words and proves the result. For five or more distinct projective frames the indicator expansion in four characters is unavailable; the proof does not turn the general lower bound 10 into 14.

## Reproducing the known upper bound

For completeness one can check the proposal's word `IXIYZYZIXIXZYZ` without any matrix arithmetic. Put $r=\sqrt2$, $s=\sqrt{214-140r}$. Use lengths in units of $1/32$ given by
$$
(4-2r,8-4r,4-2r,10-3r-s,10-7r+s,-10+7r+s,-10+11r-s)
$$
followed by their reverse. They sum to 32 and are positive by $1.4142<r<1.4143$ and $4<s<4.01$.
Initialize $A(\emptyset)=1$ and all other word entries through length three to zero. For each frame $g$ of length $w$ in these units replace simultaneously
$$
A(i_1\cdots i_k)\gets \sum_{h=0}^k A(i_1\cdots i_{k-h})\frac{w^h}{h!}\prod_{j=k-h+1}^k\chi_{i_j}(g).
$$
Reducing by $s^2=214-140r$, $r^2=2$ gives zero for all $3,12,48$ nontrivial-character words of degrees $1,2,3$, respectively. The rest have scalar Pauli products. The recurrence partitions the ordered simplex by the number of letters in the latest interval.
