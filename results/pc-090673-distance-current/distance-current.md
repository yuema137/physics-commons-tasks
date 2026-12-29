# A distance-weighted transport bound uniform through small next-neighbor coupling

Use the Hamiltonian, current, thermodynamic-first order of limits and tracial normalization of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5279). Set
$$
M=\min(|V|,|V-W|,|V-2W|)\ge1.
$$
Then, with an absolute constant in the first estimate,
$$
D_{\rm tr}\le C/M,\qquad
|D_\beta|/\beta\le C_b/M
\quad\text{at }\mu=V+W,\quad \beta(1+|V|+|W|)\le b. \tag{1}
$$
Here $b$ is any fixed finite positive number. The thermal bound also holds for the sequential upper limit of the absolute averages. In particular there is no loss as $W$ goes through zero with large $|V|$. This is a partial bound, not vanishing at any finite coupling.

[The ordered-label construction](https://github.com/QingyunQian/OpenProblemHunter/blob/686698180b5c638c45fdb0d853829292dfb7257d/problems/PC-090673-result/proof.md) gives $CM^{-1/3}$ at trace. [The fixed-cut bound](https://github.com/JD-AI-Research-Labs/physics-commons-pc90673/blob/4f93a775c8177b44ff1db171f085bab80d272d37/barriers.md) gives the stronger inverse square in $\min(M,|W|)$ when that minimum is large. The gain here is for $|W|\ll\sqrt M$, not on the benchmark ray. Nor does this improve the certified benchmark numbers of [Kuang](https://github.com/OpenRSI-Foundation/physics-commons/issues/5607) or [the subsequent calculation](https://github.com/OpenRSI-Foundation/physics-commons/issues/5986). We keep the good/bad split of the ordered-label argument but pair labels by **physical distance**, so a second, distant hop changes the first difference by only a bounded amount. A block comparison transfers the resulting orthogonal flip count to the thermal problem.

## Static reduction

Work on each full spin ring with either closing sign, $K=D+T$ including chemical potential, where $D$ is diagonal and $T_e$ is minus the signed exchange on bond $e$. A right hop has current entry $i$ times the bond sign. It suffices to bound
$$
L^{-1}\langle R^2\rangle,\qquad R=J-i[K,B],
$$
by $C_b/M$ in both systems for a number-preserving Hermitian sum $B$ of bounded local terms at fixed parameters. Here the brackets denote the full Gibbs state, or normalized trace with $b=0$. We use the [response reduction, §§1–2](https://github.com/JD-AI-Research-Labs/physics-commons-pc90673/blob/4f93a775c8177b44ff1db171f085bab80d272d37/response.md): the two physical parity sectors have asymptotic probability $1/2$ in their respective spin spaces. On frequencies $|\omega|\le\delta$ the commutator costs at most $\delta$ times the centered fluctuation norm of $B$, finite at fixed range by clustering. Outside that window the time-average kernel is bounded by $2/(T_{\rm time}\delta)$ and the current has bounded mass per site. The Kubo mass divided by $\beta$ is bounded by the equal-time second moment by the logarithmic-mean inequality; trace uses the ordinary spectral mass. Take volume, time, then shrinking frequency window in that order. We also use the static estimates there: interval clustering $C_b e^{-c_b\sqrt d}$ at separation $d$ for unit-norm operators and uniformly bounded imaginary-time evolution of a fixed local term up to time $\beta$. Both hold for bounded dimensionless interaction strengths, also with bonds deleted.

Let $\nu$ be the classical ring law proportional to $e^{-\beta D}$, uniform for trace. Under $\nu$ write
$$
s_i=n_i+n_{i+1}-1,\qquad m_i=s_i^2,\qquad p=\nu(m_i).
$$
By half-filling spin reversal $\nu(s_i)=0$. Use the infinite classical value of $p$ in the construction below. It is bounded below by $c_b>0$ by conditioning on the two sites. Finite ring means converge to it as $L\to\infty$ by the primitive transfer matrix on consecutive pairs (its square is strictly positive). All estimates on fixed windows below are taken in that limit. By the same clustering estimate applied to the diagonal Hamiltonian, any sum of $O(k)$ centered $s_i$ or $m_i-p$ with bounded coefficients has second moment $O_b(k)$.

We will use, for any operator $Y$ supported on an interval $I$ of length $O(k)$ with $k=\lceil M\rceil+10$,
$$
\langle Y^\dagger Y\rangle\le C_b\,\nu(Y^\dagger Y), \tag{2}
$$
where the right side takes the diagonal expectation. Indeed remove all hopping touching $I$ to get $K_0$. The norm of $e^{-\beta K/2}e^{\beta K_0/2}$ is at most $\exp(C_b\beta(|I|+1))$: differentiate the product at intermediate times, factoring it on the left and conjugating the removed hopping terms by $K_0$ on the right. Each conjugated bond has norm bounded by $C_b$. This gives the positive operator comparison for the unnormalized Gibbs matrices by squaring, and the partition-function ratio is bounded by $e^{\beta\|K-K_0\|}$. Both factors are bounded since $\beta k=O_b(1)$. In $K_0$ the interval is classical. Conditional on its word the exterior Hamiltonian differs from the isolated exterior only by diagonal cross-boundary terms of dimensionless norm $O_b(1)$. Its partition function is therefore within constant factors of the isolated one, uniformly in the word. The same holds for the classical exterior, proving (2) after normalization. No comparison on the full volume is needed.

## The distance corrector

Take $w_d=(1-d/k)_+$ for integers $d\ge1$ and form the diagonal sum
$$
B_0=(2p)^{-1}\sum_i\sum_{d=1}^k w_d s_i m_{i+d}.
$$
For a right hop $10\to01$ at $e$ write $\partial_e$ for final minus initial. It changes only the labels on $e-1,e+1$, with changes $-1,+1$ in $s$ respectively. A good hop has $n_{e-1}=n_{e+2}$. Then a single nonzero label of color $\sigma=\pm1$ moves by $2\sigma$ without crossing another label. In particular
$$
\nu({\bf1}_{\rm good\ right}|1-\partial_e B_0|^2)\le C_b/k,\qquad
\nu({\bf1}_{\rm right}|1-\partial_e B_0|^2)\le C_b k. \tag{3}
$$
To verify the first bound, write $l=e-1$, $h=e+1$. For either color the change from the moving **first** factor, before the prefactor, is
$$
\sum_{j>h}(w_{j-h}-w_{j-l})m_j
$$
in local unwrapped coordinates. The coefficients are at most $2/k$ and sum to $w_1+w_2=2-3/k$. From the moving **second** factor the change is
$$
\sigma\sum_{i<l}(w_{h-i}-w_{l-i})s_i .
$$
There is no internal pair on these three bonds. The centered bounds above prove the claim even after restriction to either event, by bounding each squared centered sum unconditionally. For arbitrary right hops the first-factor change outside the three bonds is still bounded, since the two color changes cancel. The second-factor change is now a sum of at most two bounded-coefficient sums of $s_i$ over length $k$. Internal terms cost $O_b(1)$. This proves the second bound. Reverse hops satisfy the same estimates by the bounded classical weight ratio under one swap. Pointwise the good residual is bounded by $C_b$, the arbitrary residual by $C_b k$.

On a bad right hop the diagonal change
$$
(V-W)(n_{e+2}-n_{e-1})+W(n_{e+3}-n_{e-2})
$$
has magnitude at least $M$. Put $Y=J-i[T,B_0]$ and split it by good and bad bonds. On each bad transition $x\to y$ at $e$ set $(X_e)_{yx}=Y_{yx}/[i(D_y-D_x)]$, zero elsewhere. This is real symmetric, supported within $k+O(1)$ of $e$. With $B=B_0+\sum_e X_e$ we get
$$
R=Y_{\rm good}-i\sum_{e,f}[T_f,X_e]. \tag{4}
$$
For $f=e$ the commutator vanishes: on each two-word exchange block both matrices are scalar multiples of the same swap. For $0<|f-e|\le 6$ its classical squared norm is $O_b(k/M^2)$ by (3), using the bounded change of measure under a swap for the other ordering. For larger separation the denominator and bad-hop test are unchanged under the second swap. The two bare exchanges commute, so the remaining difference is a mixed difference of $B_0$ divided by the gap. Only pairs with one factor changed by each swap survive, at most a constant number with bounded coefficients. Thus the operator norm is $O_b(1/M)$, zero beyond $k+O(1)$. These estimates include signed boundary bonds.

## Summing in blocks

Group (4) by the first bond $e$ into consecutive blocks of $k$ bonds (one shorter block allowed), calling their sums $R_I$. Each is imaginary Hermitian, hence centered in the real Gibbs matrix, supported on an interval of length $O(k)$, and has norm at most $C_b k$ by the pointwise estimates. In the classical squared norm distinct single flips and unordered double flips are orthogonal: the changed site set is the mod-two boundary of the edge set, injective on sets of size at most two for $L>4$ since only the full ring is a nonempty cycle. Each double class occurs at most twice. Thus (2)–(4) give
$$
\langle R_I^2\rangle\le C_b\,\nu(R_I^2)
\le C_b k(1/k+k/M^2)=O_b(1).
$$
There are only constantly many nearby blocks per block, so use Cauchy–Schwarz there. For cyclic block distance $j$ above a fixed constant the supports are at least $jk/2$ apart, after allowing for the short block. Clustering gives $C_b k^2 e^{-c_b\sqrt{jk/2}}$, summable in $j$ uniformly in $k$. Consequently the total second moment is $O_b(L/k)$ in the thermodynamic limit. This proves (1).
