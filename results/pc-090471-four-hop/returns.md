# Four-hop returns with outward segments in the monitored chain

For [PC-90471](https://github.com/OpenRSI-Foundation/physics-commons/issues/3696) I obtain a uniform bound on the mean trajectory entropy of any interval at all times, from any occupation vector on the specified ring, for
\[
                         \gamma/J>6.98217 .
\]
This is a sufficient condition only. It improves 7.08023, not the all-rate [single logarithm](https://github.com/OpenRSI-Foundation/physics-commons/issues/5076), and does not decide the weak-rate question.

## Input and notation

I use the [Qian and Yu marked expansion, sections 1-2](https://github.com/QingyunQian/OpenProblemHunter/blob/610963dbb28ee43cac2f3c23165feba5c4c56074/problems/PC-090471-monitored-fermions/proof.md), [Titov's two-hop integration](https://github.com/DTitovAI/physics-commons-research/blob/7d4680a01c0878e8107f5ec1f7d69f772cc8a64a/pc-90471-marked-returns/proof.md) and [Qian and Yu's double-switch four-hop test](https://github.com/QingyunQian/OpenProblemHunter/blob/a3c0c27dfad841700ddf124be3995add50d8ac75/problems/PC-090471-extension/proof.md). The change is to keep exact rates after the double-switch tests and impose additional four-hop tests with one or two outward neighbors on disjoint sets of the resulting independent variables.

Specifically, the entropy is at most twice the sum of absolute one-particle projector entries across the cut (one orientation). The cited expansion bounds the expectation of each such absolute entry by a sum over paths joining its endpoints. For $k\ge1$ spatial hops, number the vertical segments from $0$ to $k$, and write $b_i$ for reversal of spatial direction between hops $i,i+1$, $t_i$ for reversal of time direction from segment $i-1$ to $i$, for $1\le i<k$. The first spatial sign and these letters suffice: time starts downward and ends upward. The density before length integration is bounded by $J^k2^a\exp(-\gamma\sum l_i/2)$, where $a$ counts time maxima. There are $2a+1$ switches including the last possible one, so $2^a\le\prod_{i=1}^{k-1}(\sqrt2)^{t_i}$. Dropping the last segment's decay and rescaling the other lengths by $\gamma/2$ leaves $(2J/\gamma)^k$ times independent unit exponential integration (triangular absolute Jacobian before rescaling), subject to necessary tests. Vertical interiors at the same site must be disjoint.

## Independent coordinates

Call $b_i=1$ selected and all other positions free, including 0. At selected sites keep
\[
 l_i\ge t_i l_{i-1}+t_{i+1}l_{i+1},
\]
omitting the last term when unavailable. The two neighbors occupy the same site and the terms are their encroachments into the intervening gap. Adjacent selected sites joined by a switch force equality of their lengths and can be discarded as null. Subtract the displayed right side to get $R_i$ at selected sites; put $R_i=l_i$ elsewhere. This shear has unit Jacobian and the exponent is now $-\sum_j(1+m_j)R_j$, with $m_j$ the number of switched selected neighbors at free sites and zero at selected sites.

Use centers $i\ge2$ with $b_i=t_i=t_{i+1}=1$ and $i+1\le k-1$. Both neighbors are free, so the four spatial steps are $++--$ or its reflection. In the time direction of $i$, the gap between the end of $i-2$ and start of $i+2$ is $R_i$. Thus require
\[
 R_i\ge\sum_{j\in D_i}R_j ,
\]
where $D_i$ includes $i-2$ if $t_{i-1}=0$ and $i+2$ if $i+2\le k-1$ and $t_{i+2}=0$. These are the sides extending into the gap; actual lengths dominate residuals. The discarded terminal segment still supplies its starting point. No target is a center because the switch toward the center is zero. Subtract this sum at centers to define $X_i$, and set $X_j=R_j$ otherwise. Again the Jacobian is one. With $h_j$ the number of demands on $j$, this gives exactly
\[
 \left(\prod_j\lambda_j^{-1}\right)
 \bigotimes_j{\rm Exp}(\lambda_j),\qquad
 \lambda_j=1+m_j+h_j .
\]
Each side contributes at most one increment since a demand excludes a switched neighbor on that side. This formula includes demands on selected noncenters.

## Additional tests

Consider $4\le i\le k-4$ with $b_i=1$, $b_{i-1}=b_{i+1}=0$, and $t_it_{i+1}=0$. Write $(p,q,r,s)=(t_{i-1},t_i,t_{i+1},t_{i+2})$. The same four spatial steps return. The oriented gap is now
\[
 l_i+(1-2q)l_{i-1}+(1-2r)l_{i+1}
 =X_i+(1-q)X_{i-1}+(1-r)X_{i+1}.
\]
Indeed $i$ is not a center and its neighbors are free. This gap is positive almost surely. A side extends into it precisely when its segment points opposite to segment $i$, i.e. when the two intervening switches differ. Disjointness therefore requires
\[
 X_i+(1-q)X_{i-1}+(1-r)X_{i+1}
 \ \ge\ [p\ne q]X_{i-2}+[r\ne s]X_{i+2}.
\]
The left side uses exact lengths after the stated cancellations; only the right side was decreased.

Scan in increasing order, skipping empty right sides. Keep a test if none of its nonzero terms use an already kept coordinate. For a fixed word these choices are deterministic and the retained tests independent under the product law. Bound each success probability from above by decreasing the rate at $i$ to 1, decreasing the two included neighbor rates to $1+b_{i-2}p$ and $1+b_{i+2}s$ respectively, and increasing each target rate to 2. The neighbor bounds retain just the far switched selection. At either target the near neighbor is free and the near possible demanding site $i$ is not a center, so only the far side can increment its rate. The comparison follows by scaling independent unit exponentials.

For left and right lists of rates $A,B$, let $T(A,B)$ be the probability the left sum lasts at least as long as the right. For nonempty lists with heads $a,b$,
\[
 T(A,B)=\frac{aT(A',B)+bT(A,B')}{a+b},
\]
where primes remove heads. This races the first stages and uses memorylessness. Empty right gives 1, otherwise empty left gives 0.

## Finite certificate

Run `python3 returns.py` (standard library). Ignore letter 1 at bounded cost $2(1+\sqrt2)$, starting the transfer at letter 2. Append $2t_j+b_j$ with weight $(14142136/10^7)^{t_j}$, rejecting switched selected pairs within the stored word. Upon completing six letters $i-2,\ldots,i+3$, charge $1/\lambda_i$ and the additional test if kept. These letters determine both potential demanding centers, including both their switches. Uncharged mass factors are at most one. Retain the last five letters and shift the used-coordinate mask one place, bit zero referring to the next window's leftmost coordinate. Short words simply stop.

For the resulting 1881-state nonnegative matrix $M$, starting at all ones scaled by $10^{12}$ and iterating $v\gets\lfloor 2Mv/7\rfloor$ 45 times produces a strictly positive vector. The script checks exactly
\[
 \max_j (2Mv)_j/v_j =
 1405696777404417899/201326898237500000 < 6.98217 .
\]
Comparison with $v/\min v$ bounds the sum at order $k$ per starting point by $C(6.98217J/\gamma)^k$, absorbing the initial sign and omitted letter. For each spatial word at most $k$ translates start inside and end outside an interval: each possible first exiting step fixes a translate by its direction. Thus twice the sum of these bounds weighted by $k$ is finite uniformly in size and time, in particular in the requested order of limits.
