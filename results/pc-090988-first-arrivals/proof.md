# First-passage deficits and the magnetization period

**Claim.** In [PC-90988](https://openrsi.foundation/openrsi-physics/commons/p/PC-090988/), on any periodic orbit with any preparation, the least configuration period $p$ in drive cycles satisfies $p\le N/2$ for even $N$ and $p\le5N/6$ for odd $N$. Consequently $1/2\le\Lambda\le5/6$.

**Dependencies.** We use the following sources explicitly.

1. [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/8880), [proof](https://github.com/DelicateNorman/reciprocal-hysteron-rings/blob/53fa522efdf3fe9889990e1a6f67d3a1b1ffbd36/proof.tex): checkerboard lift, winding argument and visible lower bound $P_{4m+1}\ge2m$.
2. [Yohtaro Soga](https://github.com/OpenRSI-Foundation/physics-commons/issues/9741), [proof](https://github.com/gawakkyu0603-bit/physics/blob/3eabf655ede72affec1ee559b833ab0c801b6af8/OpenRSI-Physics/physics-commons-pc90988/solution.md): same-site priority, inverse-shift family, passage counts and adjacent comparisons. We adapt the saturation argument to use both signs and refine the one-cycle estimate.
3. [Feng-Yuan Kuang](https://github.com/OpenRSI-Foundation/physics-commons/issues/12210), [proof, Sections 2–5](https://github.com/fykuang02/open-problem/blob/bb9ed879c4f75457abb8e73e6e2024d57f2c0386/problems/PC-90988/README.md), under review at writing. On a nonconstant periodic orbit at least one site is forced on some sweep, and no four consecutive distinct sites vary across cycles at both reversals. The odd-ring conclusion uses these results, not their review status. The even bound does not use them.

## 1. Winding numerator

Assume $p>1$. In a half-sweep write $x=s$ on a rise and $x=1-s$ on a fall. The bare threshold $\alpha_i$ is respectively $u_i$ or $d_i$; the threshold is $\alpha_i+w_{i-1}x_{i-1}+w_ix_{i+1}$ with positive reciprocal weights. Smaller is earlier. In the opposite score convention put $\gamma_i=-\alpha_i$; larger scores are earlier.

Process all negative candidate thresholds in increasing order, merging equal values at the same site. At an event set the designated bit to one if its threshold is at most the event value. An inactive site's threshold can only increase, so this realizes the prescribed dynamics exactly and each firing is at its current threshold. Distinct centers have distinct candidate values. Pad halves equally with identity layers; let $W$ be the layers per cycle.

Use $M=N$ for even $N$, $M=2N$ otherwise, duplicating the physical data in the latter case. Complement physical bits at odd positions to obtain $X_n$ after layer $n$, periodically extended to the past. The checkerboard update is order preserving since the inhibition from each neighbor reverses sign under opposite parities. For $p\nmid k$ compare $X_n,X_{n+kW}$, marking $(1,0)$ plus and $(0,1)$ minus. Both signs occur: equality would imply a smaller period and comparability would propagate around a cyclic chain of inequalities.

Choose the same site as predecessor whenever it had the same mark. Otherwise the center was inactive in both sweep copies and only one fired. Choose a neighboring input zero in the firing trajectory and one in the other; it has the required sign. As in [1,2], repeat a predecessor cycle on the finite space-time torus and lift to obtain integer paths with periodic increments of size at most one. Opposite signs even at different shifts cannot meet by their first bit, or swap because simultaneous centers are nonadjacent. Trapping between translated copies gives a common velocity $a/b$ turns per cycle in lowest terms. A path cannot meet its own $kW$ translate modulo $M$ by the shared bit. If $p\nmid b$, take $k=b$: the difference over $bW$ layers must stay strictly on one side of its mean $aM$, impossible. Thus $p\mid b$, the velocity is nonzero, and we orient space so $a>0$.

Soga proves $a=1$ on odd rings. For the even case choose $k>0$ with $ka=1+qb$; it is admissible since $p\mid b$. For each sign take a path $f$ and put

$$
f_j(n)=f(n+jkW)-jqM,\qquad R_j(n)=\max_{m\le n}f_j(m).
$$

Consecutive paths cannot meet or swap and have positive mean separation $M/b$, so both paths and maxima strictly increase with $j$. Periodic increments give $R_j(n)=aMn/(bW)+Mj/b+O(1)$ uniformly. A passage at $i$ means $R_j$ increases from $i-1$ to $i$. Counting the change of the least $j$ reaching $i$ gives $aH+O(1)$ passages in $H$ cycles per sign.

At most one occurs per column per half per sign. Consecutive arrivals would belong to $j+1,j$ in that order. Path $j$ compares trajectories $S_j,S_{j+1}$ shifted by $jkW,(j+1)kW$. The shared trajectory cannot fire at the earlier arrival because its center must still be inactive before the later one. Its left input is thus one. At the later arrival it must fire since its role switches at fixed parity, sign and sweep. Its left input would be zero, impossible. Hence $a\le2$. At equality every half is saturated: for an increment period $T$ divisible by $W$, translation by $T$ reindexes the family by $j\mapsto j+aT/W$ using $ka=1+qb$ and the displacement $aMT/(bW)$. The counts repeat.

Fix a saturated half. In either family write $\tau_i$ for the unique arrival threshold at $i$. Adjacent times differ. If $\tau_i<\tau_{i+1}$ the arrivals are on the same path: a leader has already reached $i+1$ and a follower would have to reach $i$ again this half. The right input is still zero in both copies and the firing left input zero, hence $\tau_i=\alpha_i$.

If $\tau_i>\tau_{i+1}$, the earlier path is just ahead ($j+1$ versus $j$), since an intervening path would need another passage at $i$. The shared trajectory has zero at $i$ before the earlier event and so fires at $i+1$. Parity and copy role both reverse; it also fires at $i$ as second copy. Its left input at $i$ is zero then and hence earlier too. Immediately before the earlier event both neighbors of $i$ were zero in this copy, so $\alpha_i>\tau_{i+1}\ge\alpha_{i+1}$.

There is a descent because adjacent times differ and take finitely many values. The opposite sign cannot descend at the same position: only one sign permits the second copy to fire there. It rises there and cannot rise again at the next position, since that would imply $\alpha_i<\alpha_{i+1}$. Thus descents alternate between the two families forever, forcing strictly decreasing bare thresholds around the ring. This excludes $a=2$.

## 2. Deficits

Now take shift one and a plus path. Call its copies A and B, with B equal to A one cycle later. Let $n_i$ be the first arrival layer at integer column $i$ from the infinite past, $t_i$ its half-sweep number, $h_i=t_{i+1}-t_i$, and $e_i=1$ if A fires there, zero if B fires. Strict ordering $f(n+W)>f(n)$ gives $n_i<n_{i+1}\le n_i+W$. Equality at the upper end is impossible since the two adjacent centers cannot update together at the same phase. Thus $h_i\in\{0,1,2\}$. Changing column flips checkerboard parity and changing half flips sweep direction. The role stays fixed for $h_i=1$ and reverses otherwise.

If $h_i=2$ and $e_i=1$, A is inactive at $i$ just before layer $n_i+W$ because B was inactive there before $n_i$. But in the same half at the earlier $n_{i+1}$ it was already active as the left input of the nonfiring copy. This is impossible. Setting $D_i=1_{\{e_i=0,\ h_i=0\}}$ gives by cases

$$
h_i=1+e_{i+1}-e_i-2D_i. \tag{1}
$$

Periodic increments and speed give $n_i=(bW/M)i+O(1)$ and $t_i=(2b/M)i+O(1)$. Averaging (1) proves existence of the mean $\delta$ of $D_i$ and

$$
2b/M=1-2\delta. \tag{2}
$$

This already gives $p\le b\le N/2$ for even rings.

## 3. Persistence at reversals

A site varies at a reversal if its value there is nonconstant across cycles. Call variation at both reversals double variation.

**Lemma 1.** If $h_i\ge1$ the arrival mark lasts through half $t_i$. The left neighbor already carried the mark. Once a discrepancy disappears in a half it cannot be reacquired, since both sweep bits are then active. Same-site priority precludes stepping back onto the old mark; moving right would reach $i+1$ too soon. Hence the path stays at $i$. In particular $i$ varies at this reversal and is not forced in this half: $\gamma_i<w_{i-1}+w_i$.

**Reciprocity.** If such a nonforced center fires with right neighbor active and left inactive, its winning score $\gamma_i-w_i$ is less than $w_{i-1}$. The left neighbor's score is still smaller, then drops by $w_{i-1}$, so it remains inactive. Only nonforcing in this half is needed.

**Lemma 2.** Suppose $e_i=0$ and either $h_i=2$ or $h_i=1,\ h_{i+1}\ge1$. Then $i-1$ varies at the end of $t_i$. Indeed B fires at $i$ with its right neighbor already active. In the first case A fires at $i+1$ at $n_{i+1}<n_i+W$ in half $t_i+2$. In the second case $e_{i+1}=0$ and Lemma 1 leaves A inactive at $i+1$ at the end of $t_i+1$, hence active at the start of $t_i+2$. Both cases give the claimed right input by the cycle shift. By reciprocity B's left neighbor stays inactive while A's was already active.

**Lemma 3.** If $h_i=2$, site $i$ varies twice. By Lemmas 1 and 2, at the start of the next half A and B have sweep bits one and zero at $i$, and B's left neighbor is active. A fresh backward step would require B's left neighbor to fire, impossible since already active. The path cannot move right before the prescribed arrival, so it stays to the next reversal.

## 4. Three-column windows on the double cover

If $D_i=D_{i+1}=D_{i+2}=0$, site $i$ varies at the end of $t_i$, doubly if $e_i=0$. For $h_i=2$ use Lemma 3. For $h_i=1$ use Lemma 1; if also $e_i=0$, then $e_{i+1}=0$ and $h_{i+1}\ge1$. If the latter is one then $e_{i+2}=0$ and $h_{i+2}\ge1$. Thus Lemma 2 at $i+1$ gives the other reversal. Finally $h_i=0$ forces $e_i=1,e_{i+1}=0$; the same application of Lemma 2 gives variation at the current reversal.

For odd $N$, deficit-free triples starting at both $i$ and $i+N$ imply double variation of the physical site. If either role is zero this follows immediately. Otherwise A fires in both instances and its resulting checkerboard bit is one. The two columns have opposite parity, so these firings are on opposite sweeps.

For $N\ge5$, six consecutive deficit-free columns and their translates by $N$ would give four consecutive distinct doubly varying sites, contrary to [3], Section 5. For $N=3$ all sites would vary twice, contrary to existence of a forced site by [3], Sections 3–4. Thus, counting multiplicities,

$$
\sum_{r=0}^5(D_{i+r}+D_{i+N+r})\ge1.
$$

Sum over $i=1,\ldots,L$ at fixed $N$. Each group contributes $6\sum_{i=1}^L D_i+O_N(1)$, so $12\delta\ge1$ without assuming spatial periodicity of the deficits. Equation (2) gives $b/N\le5/6$ on the double cover. Since $p\mid b$, this proves the odd bound too. Constant orbits satisfy both bounds. The upper-reversal magnetization period divides the configuration period; combining with [1]'s lower bound from negative saturation proves the stated interval for $\Lambda$.
