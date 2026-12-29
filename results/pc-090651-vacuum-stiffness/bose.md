# Double-exponential suppression of canonical stiffness at the vacuum edge

Consider the full Fock model, disorder, selected sector and twist normalization of [PC-90651](https://github.com/OpenRSI-Foundation/physics-commons/issues/5016). Fix any finite $t,U,W>0$, put $\epsilon=\mu+W+4t$ and $F=\epsilon^{-1}\log(1/\epsilon)$ in fixed energy units. For all sufficiently small $\epsilon>0$ there are constants $c,C>0$ independent of $\epsilon$ such that
$$
 e^{-CF}\le n(\mu)\le e^{-cF},\qquad
 \limsup_{L\to\infty}D_L\le \exp[-\exp(cF)]\quad\text{almost surely}.
$$
The stiffness estimate holds also for $\limsup_L\mathbb E D_L$. Thus after the volume limit even an arbitrarily high fixed power of the positive density dominates the stiffness on approach to the edge. In particular a power-law onset of stiffness in density is excluded. The probability-one statement is for each fixed parameter point, without requiring independence across sizes.

**Baseline.** [Submission 5599, §§1, 3–5](https://github.com/fykuang02/PC-90651/blob/v1/README.md) proves positive strictly increasing density, almost sure density convergence and gap closure for $0<\epsilon<2W$, with $0\le D_L\le2tM$. Its removal inequality is an input below. A uniform phase trial even gives $2tN_L/L^2$. We use the inhomogeneous phase variational method of [Paramekanti, Trivedi and Randeria](https://arxiv.org/abs/cond-mat/9801053), but with a disorder-dependent construction on exponentially large cells. The result concerns the actual interacting ground state, not an effective island Hamiltonian. It does **not** imply vanishing stiffness at any fixed $\epsilon>0$, exponential decay of the one-body matrix in distance, or the required $C^2$ compressibility statement.

## Rare cells

Write $v_x=\eta_x+W$, uniform on $[0,2W]$, and $u_x=\sqrt{\langle n_x\rangle}$. With $\mathcal L=4I-\mathrm{Adj}$ the removal bound is
$$
 (t\mathcal L+v-\epsilon)u\le0,\qquad 0\le u\le\sqrt M,\quad M=1+\epsilon/U .
$$
Indeed $b_x$ applied to the selected state has nonnegative grand energy excess; expanding the commutator, discarding the nonnegative $U\langle n_x(n_x-1)\rangle$ and bounding the hopping by $u_xu_y$ gives the first inequality. Retaining the term and using Jensen at a maximum gives the second. This includes the vacuum.

Choose $l=\lfloor c_0\sqrt{t/\epsilon}\rfloor$ with $c_0$ a small absolute constant. On any rectangle of side lengths between $l$ and $2l$ the first nonconstant eigenvalue of the internal-edge graph Laplacian times $t$ is at least $100\epsilon$ by the path eigenvalues $2-2\cos(\pi j/m)$. Call the rectangle exceptional if at least half its sites have $v_x<16\epsilon$. Otherwise its Neumann operator $t\mathcal L_{\rm int}+v$ is at least $2\epsilon$. Indeed a normalized vector with smaller energy has distance at most $\sqrt{2/100}$ from its constant projection. Its norm on the high sites is at least $\sqrt{0.98/2}-\sqrt{0.02}>1/2$, which alone costs at least $4\epsilon$. A union bound over subsets gives for volume $m$
$$
 \Pr(\text{exceptional})\le 2^m(8\epsilon/W)^{m/2}\le e^{-c_1 F}.
$$

Let $R=\lfloor e^{c_1 F/8}\rfloor$. For all sufficiently large $L$, divide each periodic axis into intervals of lengths between $R$ and $2R$, and each interval further into lengths between $l$ and $2l$, by distributing remainders. Use these Cartesian partitions throughout. Mark a coarse cell if it contains any exceptional fine rectangle. Marks are independent with probabilities at most $4R^2e^{-c_1 F}\le e^{-c_2 F}$. Call a coarse cell active if it or any of its eight surrounding cells is marked.

## Exponential depletion outside the active cells

For $x$ in an inactive cell take the union $I$ of its three-by-three neighborhood, including its own cell. Its Dirichlet restriction $B_I$ of $t\mathcal L+v-\epsilon$ is at least $\epsilon I_{\rm op}$ by dropping all edges except those inside the fine rectangles. Furthermore $B_Iu_I\le f$ with $0\le f\le4t\sqrt M$ supported on the inner boundary, at distance at least $R$ from $x$. Choose a constant $K>8t+2W+1$. The matrix $P=I_{\rm op}-B_I/K$ has nonnegative entries and norm at most $1-\epsilon/K$. Its $j$th power cannot reach the boundary from $x$ when $j<R$. The positive Neumann series therefore gives
$$
 u_x\le (B_I^{-1} f)_x\le C R\,\epsilon^{-1} e^{-\epsilon R/K}=:\alpha .
$$
In particular the density upper bound follows by taking expected site averages, using bounded convergence and the active probability at most $9e^{-c_2F}$.

For the lower bound pack disjoint squares of side $m=\lceil C_0\sqrt{t/\epsilon}\rceil$ with $C_0$ large. On each square where every $v_x\le\epsilon/4$, put one boson in the lowest Dirichlet mode. Its kinetic cost above the band bottom is $4t(1-\cos(\pi/(m+1)))\le\epsilon/4$. All other squares are empty. The product trial has zero hopping expectation between squares and gains at least $\epsilon/2$ per success. The true grand energy is at least $-\epsilon N_L$. Taking expectations and the volume limit gives $n\ge (2m^2)^{-1}(\epsilon/(8W))^{m^2}\ge e^{-CF}$.

## Carrying the twist only on depleted bonds

Join active cells by side adjacency. Let $s_z$ be the size of the active component of coarse cell $z$ (zero if inactive). Uniformly in the tiling and all small $\epsilon$,
$$
 \Pr(s_z\ge k)\le C e^{-k}.
$$
Indeed a rooted connected set of $k$ cells can be encoded by a tree traversal of length $2(k-1)$ with four step choices. Among its cells choose greedily at least $k/25$ with disjoint three-by-three neighborhoods, excluding at most 25 centers per choice. Their activation events are independent; $16^k(9e^{-c_2F})^{k/25}$ suffices.

For fixed $\epsilon$, almost surely for all sufficiently large $L$, every component has size at most $m_L=\lceil 10\log L\rceil$ and the coarse average of $s_z^2$ is bounded by an absolute constant. For the first assertion use a union bound and summability. For the second truncate sizes at $m_L$. Each truncated square is determined by marks within graph distance $m_L+2$, since discovering $m_L$ connected sites suffices. Changing a single independent mark changes the sum by at most $C m_L^4$. With $B$ coarse cells the expectation is at most $CB$ by the tail estimate, and bounded differences give probability at most $\exp(-cB/m_L^8)$ of exceeding this by $B$. This is summable since $B\ge L^2/(4R^2)$ at fixed $\epsilon$.

For any real site phases $\phi_x$, a number-preserving phase rotation of the zero-twist state gives
$$
 0\le D_L\le \frac{2t}{L^2}\sum_{x,j}
 u_xu_{x+e_j}(\delta_{j1}+\phi_x-\phi_{x+e_j})^2 .
$$
Indeed use angles $\theta\phi_x/L$ in the trial, expand at zero and use the real nonnegative hopping expectations and Cauchy–Schwarz. Diamagnetism and simplicity at zero follow by taking coefficient moduli and Perron–Frobenius in the selected finite number sector, as in 5599. No sector is reselected.

Put $\phi=0$ on inactive cells. On each active component lift the horizontal coordinate and subtract the lifted coordinate of a base site in that component. This is consistent since the component has fewer cells than either coarse circumference for large $L$: unused rows and columns give cuts avoiding the component. Thus $|\phi_x|\le 2R s_z$ in cell $z$, and the twist factor vanishes on every bond with both endpoints active. Every remaining bond has at least one endpoint with $u\le\alpha$. Summing the displayed bound using at most $4R^2$ sites per cell gives
$$
 D_L\le C\alpha\left(1+R^2 B^{-1}\sum_z s_z^2\right)
 \le C R^3\epsilon^{-1}e^{-\epsilon R/K}
 \le \exp[-\exp(cF)]
$$
eventually almost surely, decreasing $c>0$ if needed. The uniform bound $2tM$ gives the expectation version by reverse Fatou. The construction takes $L$ large at fixed $\epsilon$ before sending $\epsilon$ to zero.
