# A uniform transverse escape barrier with unrestricted axial relaxation

Partial result for [PC-91299](https://github.com/OpenRSI-Foundation/physics-commons/issues/11850). Write $a=\min_i(q_{i+1}-q_i)$ in the units of the question. There are absolute $\delta,c>0$ and $N_0$ such that for every $N\ge N_0$, at the exact finite-chain threshold,
$$
\max_i |y_i|\le\delta a\quad\Longrightarrow\quad
V_{b_N}(x,y)-E_0\ \ge\ c\,a^{-5}\sum_i y_i^4 . \tag{1}
$$
There is **no restriction on $x$**, even for tied axial projections. One can also center $y$ before testing the hypothesis and use the centered fourth powers, since removing a transverse translation only lowers the energy.

[Zhang and Cui, Sections 2, 3 and 5](https://github.com/DelicateNorman/ion-chain-escape/blob/9adea2ea7440351cfd4631133430c65842bb3ed8/proof.md) give the general global comparison at $(64/27)b_N$, an indefinite relaxed fourth-order expression, and a neighborhood argument for four and five ions with axial strain and transverse norm restrictions. [Fishman et al.](https://arxiv.org/abs/0710.1831) treat the zigzag instability by Landau theory. Here even an increasingly extended, nonperiodic perturbation with arbitrary axial rearrangement cannot preempt softening at vanishing relative transverse amplitude. This is a finite-amplitude statement uniform in size, not a fourth-order test along a prescribed mode. A remote competitor with transverse spread comparable to a spacing or larger is not excluded.

## Normalization and the spectral edge

Divide all coordinates by $a$ and multiply energies by $a$. Reuse $x,y,q$ for these coordinates; the trap coefficients are now $k=a^3$ and $b=a^3b_N$. Write $d_{ij}=q_j-q_i$ for $j>i$, $d_i=d_{i,i+1}\ge1$, and $L$ for the rescaled Laplacian. Thus $Lq=kq$, $b=\lambda_{\max}(L)$. We show
$$
b\longrightarrow B=4\sum_{m\ge1,\ m\ {\rm odd}}m^{-3}.
$$
Extend vectors by zero to $\mathbb Z$. The infinite unit chain has symbol $\ell(t)=2\sum_{m\ge1}(1-\cos mt)/m^3$. It has maximum $B$ at $\pi$ and
$$
B-\ell(t)\ge c_0 |1+e^{it}|^2 .
$$
Indeed on $(0,\pi)$ its derivative is positive: represent $m^{-2}=\int_0^\infty s e^{-ms}\,ds$ in the sine series and sum the geometric series, whose imaginary part is positive. Near $\pi$, $\ell''(t)=-2\log(2\sin(t/2))$ by the Fourier series of the logarithm. The finite form is dominated by the infinite one termwise. Thus $B I-L$ controls both the squared adjacent sums of the zero extension and the nonnegative missing interaction
$$
\sum_{i<j}\big((j-i)^{-3}-d_{ij}^{-3}\big)(v_i-v_j)^2 . \tag{2}
$$

At the right endpoint $kq_N\le\sum m^{-2}$ and $q_N\ge(N-1)/2$ by symmetry, so $k\to0$. Across a unit gap the force difference is $k=2-\sum h(r)$, where $h(r)=r^{-2}-(r+1)^{-2}$ and $r$ runs over distances from each exterior ion to the nearer endpoint of the gap. On either side the $m$-th distance is at least $m$, and $\sum_{m\ge1}h(m)=1$. Since $h$ strictly decreases, every fixed number of neighbors on both sides must eventually exist and their distances tend to the unit-chain values. Alternating signs on a fixed long block there, zero elsewhere, give the matching lower bound: keep just internal pairs, take $N\to\infty$ and then the block length to infinity.

## A global strain bound

Sort by $x$, carrying $y$ along. Set $u=x-q$, $s_{ij}=(u_j-u_i)/d_{ij}\ge-1$, $s_i=s_{i,i+1}$, $t_{ij}=(y_j-y_i)^2/d_{ij}^2$. Put $\Phi(s)=\min(s^2,|s|)$. For all $s\ge-1$ and sufficiently small $t\ge0$,
$$
((1+s)^2+t)^{-1/2}-1+s+t/2
\ge c_1\Phi(s)+\tfrac32 st+\tfrac14 t^2. \tag{3}
$$
Near zero this follows from the quadratic part $s^2+3st/2+3t^2/8$ with cubic remainder. Away from zero at $t=0$ the left side is $s^2/(1+s)$; near $-1$ it diverges as $(s,t)\to(-1,0)$, and as $s\to+\infty$ the left side divided by $s$ tends uniformly to one for bounded $t$. Compactness gives the claim with a sufficiently small absolute $c_1$.

Use $W=\sum y_i^4$, $T=\sum_{i<j} t_{ij}^2/d_{ij}\le C W$, $P=\sum_{i<j}\Phi(s_{ij})/d_{ij}$, $M=bI-L\ge0$. Cancel the linear axial terms by equilibrium and drop $k\|u\|^2/2$. The scaled energy excess satisfies
$$
\Delta\ge\tfrac12 y^\top My+c_1P+\tfrac14 T+
\tfrac32\sum_i H_i s_i,\qquad
H_i=\sum_{l\le i<j}\frac{d_i(y_j-y_l)^2}{d_{lj}^4}. \tag{4}
$$
Here $\sum H_i s_i=\sum s_{lj}t_{lj}/d_{lj}$. Young's inequality applied pairwise absorbs the mixed term at cost $c_1 P/2+C T$: for $|s|>1$ use smallness of $t$ directly.

If (1) fails we can therefore take $N\to\infty$, $0<\|y\|_\infty\to0$, $\Delta\le o(W)$ with $W>0$, and
$$
P+y^\top My=O(W). \tag{5}
$$
Zero transverse vectors cannot violate the claim. We work on this sequence. Constants in what follows need not depend on the sizes or on $W$.

## Rigidity as seen by the fourth powers

Choose a random root $I$ with probability $y_i^4/W$. On every fixed block around $I$, in probability,
$$
y_{I+j}/y_I\to(-1)^j,\qquad d_{I+j}\to1, \tag{6}
$$
and the block lies inside the chain with probability tending to one. This is not a consequence of an unweighted mean-square mode approximation alone.

Here is a proof. Set $w_j=y_{I+j}/y_I$ using the zero extension, and mark present sites and gaps, compactifying lengths by allowing infinity. We have $\mathbb E|w_j|^4\le1$ for each $j$, hence tightness in the countable product. Also
$$
\mathbb E\left|\frac{(My)_{I+j}}{y_I}\right|^2
\le \|y\|_\infty^2\|My\|_2^2/W=o(1)
$$
with zero extension, by (5) and $\|M\|\le B$. Every distributional subsequential limit thus solves $L_*w=B w$ on the limiting interval of present sites, with infinite distances giving weight zero. Indeed finite sums pass by continuity for fixed marks and the tails in first mean are bounded by $C\sum_{m>K}m^{-3}$ using the moment bounds. Absent sites have value zero. In the limit $w_0=1$ and $\mathbb E|w_j|^4\le1$.

Take a cutoff $\chi_j$ equal to one on $[-R,R]$, zero outside $[-2R,2R]$, with Lipschitz constant $1/R$. The equation gives
$$
(\chi w)^\top(BI-L_*)(\chi w)
=-\sum_{i<j\ {\rm present}}\frac{w_i w_j(\chi_i-\chi_j)^2}{d_{ij}^3}.
$$
The absolute expectation of the right side is bounded by $C R\sum_{m\ge1}m^{-3}\min(1,m^2/R^2)=O(\log(2R)/R)$, counting pairs with at least one endpoint in the support. The left side controls the adjacent sums on the full zero extension and (2), just as before. Letting $R\to\infty$ yields $w_{j+1}=-w_j$ everywhere almost surely. Thus no sites are absent and (2) forces all adjacent lengths to be one. This proves (6) for every subsequence.

In fact the ratio convergence holds in fourth mean: the limiting fourth moment is one and the prelimit moments are at most one, giving uniform integrability of the fourth powers along the sequence. Consequently each fixed shift satisfies
$$
\sum_{i\in\mathbb Z}|y_{i+j}-(-1)^j y_i|^4=o(W).
$$
For clarity, at roots with $y_i=0$ the omitted shifted fourth mass is $W(1-\mathbb E|w_j|^4)=o(W)$. In particular $\|y_{\cdot+j}^2-y^2\|_2=o(\sqrt W)$, and by the nearest pairs alone $T\ge(16-o(1))W$.

## Long-range axial stiffness kills the mixed term

We prove $\sum H_i s_i=o(W)$, **without** an upper bound on the strains. For any edge coefficients $e_i$,
$$
\left|\sum e_i s_i\right|\le
\left(\sum d_i e_i^2\right)^{1/2}\sqrt P+
\sup_i d_i|e_i|\,P , \tag{7}
$$
by splitting at $|s_i|=1$. Write $H_i^{(m)}$ for the part with $j-l=m$. Uniformly,
$$
\|\sqrt{d_i} H_i^{(m)}\|_2\le C m^{-3/2}\sqrt W,\qquad
\sup_i d_i H_i^{(m)}\le C m^{-1}\|y\|_\infty^2 .
$$
Indeed $d_i\le d_{lj}$, $d_{lj}\ge m$, and there are $m$ possible offsets, each squared difference vector having norm at most $4\sqrt W$. For the supremum over the **sum** we need a summable estimate: $d_{lj}\ge\max(m,d_i)$ gives $\sum_{m\ge1}m d_i^2/\max(m,d_i)^4\le C$. Hence $\sup d_i H_i=o(1)$.

Fix an integer $K\ge2$. Mark a root $i$ good if all sites from $i$ through $i+K$ exist with the intervening gaps at most two. Put $h_i=y_i^2$ on good roots and zero otherwise, extended by zero. By (6), $\|h-y^2\|_2=o(\sqrt W)$. For this fixed $K$,
$$
\left\|\sqrt{d_i}\left(H_i-B h_i\right)\right\|_2=o(\sqrt W). \tag{8}
$$
Indeed at each fixed $m$ and each of its $m$ offsets, $\sqrt{d_i}d_i/d_{lj}^4$ is bounded, with missing terms set to zero, and tends to $m^{-4}$ at fourth-power roots. The squared difference can be replaced in $\ell^2$ by $4y_i^2$ for odd $m$ and zero for even $m$, with $o(\sqrt W)$ error by the shift estimate. Also $\sqrt{d_i}h_i$ differs from $y_i^2$ by $o(\sqrt W)$ in $\ell^2$ on the edges. Sum finitely many terms then use the summable norm tail. This yields exactly $4\sum_{m\ {\rm odd}}m^{-3}=B$. By (7)–(8) it suffices to bound $S=\sum_i h_i s_i$.

For each $1\le m\le K$ form
$$
S_m=\sum_{i\ {\rm good}}h_i (u_{i+m}-u_i)/m.
$$
On expanding into adjacent strains its coefficient at edge $j$ is $d_j m^{-1}\sum_{r=0}^{m-1}h_{j-r}$. It differs from $h_j$ by $o(\sqrt W)$ in the weighted norm in (8): all nonzero terms lie on gaps at most two, fixed shifts of $h$ differ by $o(\sqrt W)$, and $(d_j-1)h_j$ has that same bound by (6). The weighted supremum of the difference tends to zero. Thus $S_m=S+o(W)$ for fixed $K$ by (7).

Put $P_m=\sum_i\Phi(s_{i,i+m})/d_{i,i+m}$ over available pairs. On good roots $m\le d_{i,i+m}\le2m$. Splitting again at unit strain gives
$$
|S_m|\le C\sqrt{m W P_m}+C m\|y\|_\infty^2 P_m .
$$
Average with weights $1/m$, use $\sum P_m=P=O(W)$ and Cauchy–Schwarz. Writing $A_K=\sum_{m=1}^K 1/m$ gives
$$
\limsup |S|/W\le C/\sqrt{A_K}.
$$
The constant is independent of $K$. Although $h$ depends on $K$, (8) and (7) identify $B S$ with the **same** mixed term up to $o(W)$ for each fixed $K$. Sending $K\to\infty$ proves the claimed cancellation.

Finally (4) now gives $\Delta\ge(4-o(1))W$ on the putative violating sequence, a contradiction. Undoing the normalization proves (1). The constants here are existential; this neither certifies a particular small size nor controls finite relative transverse escape outside the strip.
