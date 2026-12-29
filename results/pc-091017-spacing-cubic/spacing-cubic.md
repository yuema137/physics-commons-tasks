# Two slow bonds: a cubic cancellation and a uniform inverse-four-thirds window

Partial result for [PC-91017](https://github.com/OpenRSI-Foundation/physics-commons/issues/9112). With the half-filled periodic TASEP, current and spacing of that question, **all the strict concavity inequalities hold simultaneously for**
$$
                  0<r\le 10^{-6}n^{-4/3}.
$$
This improves the asymptotic exponent, not the constant, of the $10^{-4}n^{-3/2}$ window of [Kuang](https://github.com/OpenRSI-Foundation/physics-commons/issues/10256). Take the union with previous windows. The main point is that the two exceptional long trips at adjacent starting counts have cancelling leading integrals. Merely estimating both absolutely loses a power of the spacing.

## Inputs

Use $1\le d\le n$ by symmetry. Write $A,B$ for the segments of lengths $d,2n-d$, $k$ for the number in $A$, $\xi_k$ for the configuration sorted holes first in both segments, $D$ for half its Hamming distance from the current state, $\pi$ for stationarity, and $x=nr$. The generator is $L_0+rL_1$ with fast and unit-rate slow parts. A plus jump enters $A$ and a minus jump exits it. Let $f_+,f_-$ indicate unavailable jumps **only** when $k<d,k>0$, respectively (zero otherwise).

Here are the inputs from [Zhang and Cui, §§2–6](https://github.com/DelicateNorman/slow-bond-spacing/blob/93bc25773634f386a58cd24ec451ee2512190a51/proof.tex). Fast sorting takes mean time at most $11n$ from any state; $D$ cannot increase under fast motion, increases by at most two per attempt, and $\mathbb E_\pi D\le43x$. Put $M(i,j)=\mathbb E\max(S_i,S'_j)$ for independent sums of unit exponentials. Define $G$ as the sum of

* $(d-k)M(i,j)/(d+1)$ for occupied prefix length $i$ of $A$ and vacant suffix length $j$ of $B$;
* $kM(i,j)/(d+1)$ with the segments exchanged.

Write $m=d-1$, $M_*=M(m,m)$ if $n=d$ and $m$ otherwise, $\alpha=(3/2+M_*)/(d+1)\le2$. Then
$$
 J_{n,d}/r=A_d-r\mathbb E_\pi L_1G,\quad A_d=d/(d+1),\quad
 g(k)=L_1G(\xi_k)=\text{constant}+\alpha\,1_{\{0,d\}}(k),
 \quad |L_1G-g(k)|\le40D .
$$
The uniform mean of $g$ is
$$
 C_{n,d}=\frac32-\frac5{2(d+1)}-\frac1{(d+1)^2}
 +1_{\{d=n\}}\frac{2(d-1)}{(d+1)^2}\binom{2d-2}{d-1}4^{1-d}.
$$

## A second fast potential

The cut at $j$ gives $\pi_j-\pi_{j+1}=\mathbb E_\pi[1_{k=j} f_+-1_{k=j+1}f_-]$, where $\pi_j=\Pr(k=j)$. Multiplying by $(d-2j-1)/(d+1)$ and summing gives $\pi_0+\pi_d-2/(d+1)$. Hence put
$$
 H=L_1G-g(k)+\frac{\alpha}{d+1}
 [(d-2k-1)f_+ +(2k-d-1)f_-],\qquad
 U(\eta)=\mathbb E_\eta^0\int_0^\infty H(\eta_t)\,dt .
$$
Here superscript zero means fast only. We have $|H|\le44D$, $|U|\le484nD$, $L_0U=-H$ and exactly
$$
 J_{n,d}/r=A_d-rC_{n,d}-r^2\mathbb E_\pi L_1U . \tag{1}
$$
In what follows $d\ge6$. Set $I_l=U(\xi_l^+)$ for the state immediately after a plus jump from $\xi_l$, $0\le l<d$. Particle-hole reversal in each segment gives the uniform mean of $L_1U(\xi_k)$ as $2\sum_l I_l/(d+1)$.

## Single-attempt calculation

After the plus jump, the entering particle and the newly created hole move independently from their respective ends, with rate-one Poisson step counts stopped at $d-l-1,n-l-1$. There are no other fast moves. Their step counts below refer to independent unstopped processes, capped at those distances when interpreting positions.

For $2\le l\le d-3$, set $k=l+1$. We claim
$$
 I_l=\frac{-\frac{19}{16}(d-k-1)+\frac32\alpha(d-2k-1)+7/4}{d+1}. \tag{2}
$$
Indeed the reverse jump is available. Let $i,j$ indicate zero steps of the two travelers. While either is one the forward jump is blocked. The reverse jump opens its own one-step pair of clearances, leaving the forward lengths unchanged but increasing their weight by $1/(d+1)$. Thus $(d+1)H$ then equals
$$
 -\tfrac32(d-k-1)+M(i,j)+\alpha(d-2k-1).
$$
Once both have moved, let $u,v$ indicate exactly one step. Now $(d+1)H=(d-k-1)[M(1+u,1+v)-3/2]$. These descriptions use only the first three sites at the entering ends and two intact sites at the opposite ends. In particular they also hold after a plus jump from **any** state with three holes at the start and three particles at the end of each segment: fast moves cannot introduce particles into an empty prefix or holes into a filled suffix except via the two travelers. Thus the post-jump integral is identical there.

The blocked probability integrates to $3/2$, and $\mathbb E M(i,j)=2e^{-t}-e^{-2t}/2$ integrates to $7/4$. Using $M(2,1)=9/4$, $M(2,2)=11/4$, the unblocked excess averaged with its indicator is $\frac32 te^{-t}(1-e^{-t})-\frac14t^2e^{-2t}$, integrating to $17/16$. This gives (2).

## The long trips

We detail the cancellations, including when the opposite segment has exactly the same length. For $l=0,1$ first discard the time before both travelers have taken two steps. This has mean at most four and costs at most $352$ per integral since $D\le2$. In the formulas below use
$$
 R_i(t)=(m-N_i(t))_+,\quad
 W(t)=
 \begin{cases}M(R_1(t),R_2(t))&n=d,\\ R_1(t)&n>d,\end{cases}
$$
where $N_i$ are the unstopped Poisson counts. Write $T$ for the time of the $m$th step of the first traveler, or the maximum of both such times if $n=d$. Thus $W$ is the conditional expected remaining time $(T-t)_+$ given the paths up to $t$.

* At $l=0$ after the discarded part, the plus jump has its normal one-step clearances. The minus jump at $k=1$ is blocked until $T$. While blocked its contribution to $G$ is $W/(d+1)$; another plus jump doubles its weight without changing the lengths. The sorted minus contribution to $g(1)$ is zero. After clearance the usual lengths give $H=0$. Thus the integrand is $[W-\alpha(d-1)1_{T>t}]/(d+1)$. For $n>d$ the first site of $B$ was already empty.
* At $l=1$ the minus jump at $k=2$ is available. After this jump the new vacant suffix in $A$ has length $\max(1,R_1)$: removing the last particle exposes the traveler, which stops at the penultimate site. The occupied prefix of $B$ has length $\max(1,R_2)$ when $n=d$, and one otherwise because two holes were initially present. Denote the resulting maximum expectation by $W'$. All other contributions are the sorted ones, so $H=(W'-3/2)/(d+1)$. For $t\ge T$ this vanishes; before $T$, $|W'-W|\le2$ by adding at most two exponential waits.

Both surrogate integrands, the first displayed in the first bullet and $W/(d+1)$ in the second, have magnitude at most four even in the discarded part. The second replacement additionally costs at most $4\mathbb E T/(d+1)\le8$. Consequently
$$
 \left|I_0+I_1-\frac{\mathbb E T^2-\alpha(d-1)\mathbb E T}{d+1}\right|\le744 .
$$
Here $\mathbb E T=M_*$, $\operatorname{Var}T\le\mathbb E(T-m)^2\le2m$ by comparison with the sum of squared deviations of the two gamma times. Also $|M_*-\alpha(d-1)|\le6$. Hence $|I_0+I_1|\le760$.

For $l=d-2,d-1$ wait until each traveler has taken two steps or reached its stop, again costing at most $352$. The short segment is then sorted, and the long segment agrees with its sorted state at its first two and last two sites. More explicitly its traveling hole, if still moving, is behind at least two terminal particles and has not reached the initial block of $n-d+l\ge4$ holes. A minus jump therefore gives the ordinary reverse clearances; for $k=d$ the forward clearance after that jump uses the full short length $d-1$ and long length zero if $n>d$ (at $n=d$ both segments are sorted). For $k=d-1$ a plus jump has zero next forward weight. Thus $H=0$ thereafter.

Summing (2) over $k=3,\ldots,d-2$ gives $\sum(d-k-1)=(d-4)(d-3)/2$ and $\sum(d-2k-1)=-2(d-4)$. With the four endpoint bounds this gives
$$
 \left|\frac2{d+1}\sum_l I_l+\frac{19}{16}\right|\le 4000/d . \tag{3}
$$

## Uniform error

Following [Kuang's buffer argument](https://github.com/fykuang02/open-problem/blob/11d973c9649c08559271ccb1d6b40acf7d7a0541/problems/PC-91017/README.md), let $B_j$ be the stationary mean of $D$ on states lacking size-$j$ buffers (each segment must begin with $j$ holes and end with $j$ particles). The cut identity gives $|\pi_k-1/(d+1)|\le2B_3$. For $j=3,4,5$ and $x\le10^{-6}$,
$$
 B_j\le60r+66xB_{j+1}+528x/(d+1)+1056xB_3 .
$$
Indeed sample before successive rate-$2r$ attempts; the pre-attempt law is stationary by the independent clock, as in Kuang. With size $j+1$ buffers, size $j$ returns within two strings of $j$ exponential waits, so the contribution is at most $4jr(43x+2)$. Otherwise the probability of another attempt before sorting is at most $22x$. For unsorted starts use $D+2\le3D$; for sorted starts use $D+2=2$ and at most twelve possible counts, contributing at most $44x\cdot12(1/(d+1)+2B_3)$.

With $B_6\le43x$ three substitutions give $B_3\le1000x/d$ for $x\le10^{-6}n^{-1/3}$: the geometric sum is below $1.001$, the terminal term is $43\cdot66^3 x^4$ and $dx^3\le10^{-18}$.

On size-three buffers $H=0$ throughout fast motion until a jump, and the calculation following (2) applies to either jump. Hence $L_1U=L_1U(\xi_k)$ there. Elsewhere for $D\ge1$ the difference is bounded by $6000nD$ by $|U|\le484nD$ and $D'\le D+2$ after a jump. Also $\sum_k|L_1U(\xi_k)|\le 10000n$ by (2) and $|I_l|\le968n$ on the four exceptional counts. Using the count probability bound and (3) in (1) yields
$$
 \left|J_{n,d}/r-A_d+rC_{n,d}-19r^2/16\right|
 \le r^2(4000/d+3\cdot10^7 n^2r/d). \tag{4}
$$

## Signs

For $7\le d<n$ the central difference $2A_d-A_{d-1}-A_{d+1}=2/[d(d+1)(d+2)]$ is at least $2/(3d^3)$; the corresponding difference of $C$ is at most four times this by direct subtraction (the antipodal term helps). At $d=n\ge7$ use the first difference instead: $A_n-A_{n-1}=1/[n(n+1)]$ and $C_{n,n}-C_{n,n-1}\le4/[n(n+1)]+2/(n+1)$. In both cases the leading margin exceeds $1/(2d^3)$. The common cubic term cancels. Multiplying the total error by $d^3$ gives at most $8(4000 n^2r^2+3\cdot10^7 n^4r^3)<10^{-6}$. For $d\le6$ use the spacing bounds of Zhang and Cui, $1/[3d(d+1)(d+2)]$ in the interior and $1/[3n(n+1)]$ at the antipode. Reflection finishes the proof.

The accompanying `check-spacing.py` computes the single-attempt integrals by exact fast-state recursion; with `--compare` it reads the original `current.json` on standard input and checks the cubic coefficients for $2\le d\le n\le6$. No finite extrapolation is used.
