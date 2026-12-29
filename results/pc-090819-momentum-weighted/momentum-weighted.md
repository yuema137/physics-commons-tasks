# Exponential local memory forces finite transition weight for a fixed local Pauli probe

Here is a necessary condition for a counterexample to Milestone 1 of [the mixed-field Ising question](https://github.com/OpenRSI-Foundation/physics-commons/issues/6407). It uses the infinite chain first. No finite-volume simplicity or level-statistics assumption is made.

Use the periodic Hamiltonian $H_L=\sum_x(Z_x Z_{x+1}+gX_x+hZ_x)$ at the same fixed nonzero fields as on the infinite chain. Suppose a nonzero centered invariant tracial $L^2$ vector satisfies the interval bound in Milestone 1 with exponent $\mu>0$. By taking a nonzero Hermitian part we can use a Hermitian vector $A$. Choose simultaneous energy and translation eigenbases, with sector $p\in(2\pi/L)\mathbb Z\bmod 2\pi$ of dimension $d_p$.

**Local weight theorem.** Choose any fixed Pauli word $W$ with $\omega(WA)\ne0$. Such a word exists by completeness, and is nonempty. For $i$ in sector $p$ put
$$
w_i(W,q,c)=L\sum_{\substack{j\in p+q\\ |E_j-E_i|\le e^{-cL}}}
|\langle j|W|i\rangle|^2 .
$$
The exceptional transfers are the finitely many zeros on the circle of
$$
G_W(q)=\sum_{r\in\mathbb Z}e^{-iqr}\omega(W\theta_r A),
$$
where $\theta$ denotes spatial translation. For each compact set avoiding these zeros there exist $a,b>0$ such that for every fixed $0<c<\mu$, all sufficiently large $L$, every input sector $p$ and every grid transfer $q$ in the set,
$$
\#\{i\in p:w_i(W,q,c)\ge a\}\ \ge b\,d_p .
$$
The statement holds in every simultaneous eigenbasis. The sector mean with the energy restriction removed is $1+o(1)$. Thus the assertion concerns a positive fraction of the natural transition strength, not just the presence of levels. Summing over a fixed good arc containing order $L$ transfers gives a positive lower bound for the input-sector mean of the **unscaled** local spectral weight in the window, even omitting the input and reflection-partner sectors.

**Companion pairing theorem.** Let $\mathcal E_p$ be the multiset of energies in sector $p$. For every $0<c<\mu$, uniformly in **all pairs** $p,p'$, there is a one-to-one partial matching between $\mathcal E_p$ and $\mathcal E_{p'}$ of size
$$
(1-o(1))\,2^L/L
$$
with every matched energy difference at most $e^{-cL}$. Each sector has dimension $(1+o(1))2^L/L$. The matchings are pairwise, not asserted to be simultaneous.

Thus for a given $c$, even one sequence of sector pairs with a positive fraction necessarily unmatched at this tolerance excludes every such invariant with $\mu>c$. To exclude all rates by this test would require obstructions for arbitrarily small $c$. The conclusion alone need not be anomalous for windows wider than the mean spacing. It neither proves relaxation nor rules out any rate without further spectral input.

[Bai](https://github.com/OpenRSI-Foundation/physics-commons/issues/6847) excludes interval rates at least $\log(3/2)$ at $|g|=|h|=1$. [Damböck](https://github.com/OpenRSI-Foundation/physics-commons/issues/6885) reaches arbitrarily small prescribed rates by varying the fields near the free critical point, not all positive rates at a fixed pair. [The distant-flip result](https://github.com/OpenRSI-Foundation/physics-commons/issues/12209) constrains Pauli content. The local weight theorem instead tests matrix elements even for $0<c<\mu<\log(3/2)$ at the benchmark. The final section separates it from level counting. We do **not** unconditionally exclude any new rate.

## Folding with the full decay exponent

Write $d(I)=|I|+\operatorname{dist}(I,0)$, the length of the hull with the origin. The hypothesis is $\|A_I\|_2\le C_0 e^{-\mu d(I)}$ for the sum of words with smallest containing interval $I$. There are $O(j^2)$ intervals with $d=j$. For $N=L-2$ fold every term $A_I$ with $d(I)\le N$ onto the ring by reducing site labels modulo $L$ and sum, obtaining $B_L$. Folding is isometric on each such interval in normalized Hilbert–Schmidt norm $\|\cdot\|_2$. We do not assume isometry on their sum.

In fact
$$
\|[H_L,B_L]\|_2\le {\rm poly}(L)e^{-\mu L}. \tag{1}
$$
On the line the commutator series converges absolutely in $L^2$, since a summand costs at most $C(1+|I|)\|A_I\|_2$. Its sum is zero by testing against local words and differentiating invariance on the test side. Every output hull length differs from the input by at most one: a field changes a letter, and a nonzero bond action toggles $I_{\rm site}\leftrightarrow Z$ beside a surviving transverse letter. Thus in the truncated commutator all outputs of hull length below $N$ cancel, and only inputs of lengths $N-1,N$ can contribute to the surviving lengths $N,N+1$. Each input interval enlarged on both sides still embeds injectively on the ring, with the same incident interactions. Folding the output words is independent of which input produced them. Projecting each boundary input's commutator to the surviving words before folding is a contraction on that enlarged interval. The triangle inequality proves (1). Using a centered window of radius $L/2$ instead would lose half the exponent.

Let $U$ translate by one site, $\theta_x=\operatorname{Ad}U^x$, and put
$$
B(q)=L^{-1/2}\sum_{x=0}^{L-1}e^{-iqx}\theta_x B_L .
$$
It maps sector $p$ to $p+q$ and satisfies (1) with another polynomial. Write $P_p$ for the sector projection, $d_p=\operatorname{Tr}P_p$, and $\omega_p(Y)=\operatorname{Tr}(P_pY)/d_p$. For a Pauli word $W$ and $0<j<L$,
$$
|\operatorname{Tr}(U^j W)|\le 2^{\gcd(j,L)}\le 2^{L/2}.
$$
Indeed each permutation cycle gives the trace of a product of single-site unitaries. Fourier projection gives the dimension assertion and shows that on every Pauli word $\omega_p$ differs from normalized ring trace by $O(L2^{-L/2})$, uniformly. For arbitrary positive operators we also have $\omega_p(Y)\le 2L\,\omega_L(Y)$ for large $L$, with $\omega_L$ normalized ring trace.

## A sector small-singular-value estimate

Define the real nonnegative structure factor
$$
f(q)=\sum_{x\in\mathbb Z}e^{-iqx}\omega(A\,\theta_x A).
$$
It is analytic in a strip: two centered interval terms have zero correlation on disjoint supports, and overlap implies $d(I)+d(J)\ge |x|$ for the unshifted intervals in the two factors. Absolute convergence follows from the interval bounds. Nonnegativity follows from the squared norm of normalized finite Fourier sums in the limit. The mean is $\|A\|_2^2>0$, so the zero set on the circle is finite. Choose a closed set $G$ of length greater than $3\pi/2$ by deleting small open arcs around these zeros and $0,\pi$. Then $f$ is bounded below on $G$.

We claim that for any sequence $\epsilon_L\downarrow0$,
$$
\sup_{p,\ q\in G\ {\rm on\ grid}}
\omega_p\!\left({\bf1}_{[0,\epsilon_L^2]}(B(q)^*B(q))\right)\longrightarrow0 . \tag{2}
$$
Here $p$ ranges over the whole grid. First replace $A$ by the fixed truncation $A^{(m)}$ at $d\le m$, and write $B_m(q)$ for its ring Fourier sum. Along any sequence $q\to q_*\in G$ the moments of $B_m(q)^*B_m(q)$ in any input sector tend to
$$
k!\, f_m(q_*)^k,\qquad k=1,2,\ldots,
$$
where $f_m$ is the corresponding structure factor. Indeed for fixed $k,m$ the Pauli coefficient one-norm of the expanded product is at most $C_{k,m}L^k$, so sector and ring moments have the same limit. In ring trace join the $2k$ translates in the expansion when their supporting windows intersect. A singleton component gives zero by centering. With $a$ components there are $O_{k,m}(L^a)$ tuples by fixing one origin per component; only $k$ disjoint pairs survive the $L^{-k}$ normalization. For each pairing the constraint that distinct pairs be disjoint can be removed in the product of pair expectations at cost $O_{k,m}(1/L)$, since overlapping pairs lose a free origin. A same-sign pair vanishes on summing its origin because $2q\ne0\bmod 2\pi$; an opposite-sign pair gives $f_m(q)$ by translation and traciality. There are $k!$ surviving pairings. These are the moments of an exponential law of mean $f_m(q_*)$, determinate by its moment generating function. For all large $m$ this mean is uniformly positive by uniform convergence $f_m\to f$.

To pass to $A$ we need no higher moments of its tails. Uniformly in $p,q$,
$$
\lim_{m\to\infty}\limsup_{L\to\infty}
\|(B(q)-B_m(q))P_p\|_{\rm HS}/\sqrt{d_p}=0. \tag{3}
$$
For a single interval of hull length $j\le K\log L$, its normalized Fourier sum has ring squared norm at most $2j\|A_I\|_2^2$ by disjointness and centering. The same bound with $2j+1$ holds in the sector for large $L$: the Pauli coefficient one-norm of its squared modulus is at most $L4^j\|A_I\|_2^2$ by Cauchy–Schwarz, so the sector error is exponentially small relative to $\|A_I\|_2^2$. For $j>K\log L$ use the crude sector norm bound $\sqrt{2}L\|A_I\|_2$ by the triangle inequality and positive-operator comparison. Taking $K>3/\mu$ and summing proves (3).

Include zero singular values up to the input dimension. By the Hilbert–Schmidt singular-value perturbation inequality, for fixed $a>0$ and $\epsilon_L<a$, the fraction below $\epsilon_L$ is at most the fraction for $B_m(q)$ at most $2a$, plus the squared error in (3) divided by $a^2$. Along a converging subsequence of transfers the first fraction has limsup $O(a^2)$ uniformly for large fixed $m$ by the exponential law. Take $m\to\infty$ then $a\downarrow0$. Compactness gives (2) uniformly.

## Fixed local transition strength

Write $W(q)=L^{-1/2}\sum_x e^{-iqx}\theta_x W$. For maps out of sector $p$ use $\langle C,D\rangle_p=\omega_p(C^*D)$ with norm $\|\cdot\|_p$. Let $\Pi$ be the orthogonal entrywise projection onto the energy window in the block from $p$ to $p+q$. Equation (1) gives
$$
\|(1-\Pi)B(q)\|_p\le e^{cL}\sqrt{2L}\,\|[H_L,B(q)]\|_2
\le {\rm poly}(L)e^{-(\mu-c)L}.
$$
Uniformly on the grid, $\langle W(q),B(q)\rangle_p=G_W(q)+o(1)$. Indeed at fixed cutoff $m$ this is the finite translation sum in ring trace, with no wrap ambiguity for large $L$. The permutation cycle estimate costs $O_{W,m}(L^2 2^{-L/2})$ to pass to sector trace. Distinct translates of the fixed nonempty word are orthogonal in ring trace for large $L$, giving $\|W(q)\|_p^2=1+o(1)$ by the same estimate. Now (3) removes the cutoff uniformly and also bounds $\|B(q)\|_p$ by a constant $C$. The infinite series for $G_W$ is analytic in a strip: its coefficients are single Pauli coefficients at translated positions, exponentially small by the interval hypothesis. Its constant coefficient is nonzero, proving finiteness of the exceptional set. Unlike the singular-value argument this step requires no exclusion of $0,\pi$ unless they are zeros.

On a compact good set put $g_*=\min|G_W|>0$. Cauchy–Schwarz against $\Pi B(q)$ and the exponentially small discarded norm give eventually
$$
\frac1{d_p}\sum_{i\in p} w_i=\|\Pi W(q)\|_p^2\ge \eta=(g_*/(2C))^2 ,
$$
since $P_{p+q}W(q)P_p=\sqrt L P_{p+q}WP_p$. The uncut column norms control the second moment:
$$
\frac1{d_p}\sum_i w_i^2\le \omega_p((W(q)^*W(q))^2)\le C_W .
$$
The first step is Cauchy–Schwarz on each column. For the second replace sector by ring trace at cost $O(L^3 2^{-L/2})$. Among four translates an isolated support contributes zero. Only $O_W(L^2)$ tuples remain (at most two connected components), against normalization $L^{-2}$. Splitting at $\eta/2$ and applying Cauchy–Schwarz on the upper part proves the local weight theorem with $a=\eta/2$, $b=\eta^2/(4C_W)$.

## From rank to matching

For $q\in G$ write the sector map in energy eigenbases and set to zero each entry whose energy difference exceeds $e^{-cL}/2$ in magnitude. The discarded Hilbert–Schmidt norm divided by $\sqrt{d_p}$ is bounded by
$$
2e^{cL}\sqrt{2L}\,\|[H_L,B(q)]\|_2
\le {\rm poly}(L)e^{-(\mu-c)L}.
$$
By (2) and singular-value perturbation, the retained matrix has rank $(1-o(1))d_p$ (use threshold $e^{-(\mu-c)L/2}$). A nonzero minor of that size has a nonzero permutation term, which supplies a matching of distinct eigenbasis labels, including at degeneracies.

Finally, for any two momenta choose an intermediate grid momentum $s$ with $s-p,p'-s\in G$. Each constraint permits more than half the grid for all large $L$ since only finitely many arcs were removed. Use the same intermediate eigenbasis for both matches. Their intermediate label sets intersect in $(1-o(1))2^L/L$ entries, and composition at those entries adds the two tolerances. This proves the theorem.

## Why dense levels do not suffice

Suppose on an open arc of transfers the mean number of eligible outputs per input in some input sector is at most $L^r 2^L e^{-cL}$ and the squared off-diagonal elements of each fixed local Pauli word there are at most $C_W L^s 2^{-L}$, with fixed polynomial exponents. These bounds even along a subsequence would give mean weight at most $C_W L^{1+r+s}e^{-cL}$, impossible for $\mu>c$: choose a closed subarc of positive length avoiding the finitely many zeros, omitting $q=0,-2p$ if necessary. Conversely, given that counting bound, some squared matrix element of the fixed word must reach $\eta e^{cL}2^{-L}/L^{1+r}$ on each such transfer. For $c<\log 2$ the count allowed per input is still exponential. Neither auxiliary bound is asserted for this chain.

One can separate the diagnostics even without either hypothesis. On the same translation-sector spaces assign each sector a common equally spaced list of $d_{\min}=\min_p d_p$ energies on $[0,1]$, filling its $o(d_p)$ extras with another evenly spaced list in that interval. Use independent uniform random permutations of the energies on fixed orthonormal bases in each sector. Every pair of spectra matches exactly on at least $d_{\min}$ labels. Yet for any $p$ and $q\ne0$, conditional on the input assignment, the probability for a particular output label to lie in the window is $O(e^{-cL}+1/d_{\min})$ by the two grids. Hence the expected sector mean weight for a fixed nonempty word is $O_W(e^{-cL}+1/d_{\min})$ by the uncut normalization. Markov's inequality, summability and a union bound over $O(L^2)$ sector pairs give almost sure convergence of these means uniformly to zero for each fixed $c>0$, simultaneously for all fixed words by countability. This is a separation of spectral diagnostics, not a local Ising Hamiltonian or a counterexample to the question.
