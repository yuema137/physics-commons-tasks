# A noise-stable logarithmic disorder component at low positive temperature

Consider the exact Dirichlet model of [PC-90704](https://github.com/OpenRSI-Foundation/physics-commons/issues/5702). Let $m_x=\langle\psi_x\rangle_r$, $A$ be the unnormalized Dirichlet Laplacian, $G=A^{-1}$, $g=Ge_o$. For each internal unoriented edge choose one orientation $e=ij$ and write $u_e=(r_i-r_j)\bmod 1\in[0,1)$. Let $\Pi$ project in disorder $L^2$ onto the sum of the mean-zero one-variable spaces of these $u_e$. They are mutually orthogonal by independence of the site phases (integrate a leaf).

For absolute $c,C>0$ and all sufficiently large finite $\beta$ and $L$,
$$
 c\log L\le\|\Pi m_o\|_2^2\le C\log L .
$$
In particular the **disorder variance alone** dominates the thermal term by a factor at least $c'\beta$. Even if each site phase is independently refreshed with probability $1-p$, the two resulting quenched means (original and refreshed) have covariance at least $cp^2\log L$. Conversely, *all* bounded-diameter neutral phase modes together, for any fixed diameter, contribute only $O(\log L)$. Thus the predicted super-logarithmic growth cannot arise from any fixed-range sum of local shift-invariant disorder functions, even allowing arbitrary nonlinear functions and position-dependent coefficients.

[Submission 9097, revised §§1–3](https://github.com/fykuang02/open-problem/blob/11a15752ef8e48693ed67bf1964774563350af4c/problems/PC-90704/README.md) gives the exact thermal term $G_{oo}/(2\beta)$, the uniform $O(L+1)$ disorder upper bound and a tree lower bound $G_{oo}/48$ at **zero** temperature. The thermal lower bound of [Garban and Sepúlveda, Appendix B](https://arxiv.org/abs/2002.12284) is not a lower bound on the quenched mean's variance. Here the positive-temperature lower bound persists in an explicit projection onto local disorder, despite the vanishing prefactor of the thermal logarithm as $\beta$ grows. We do not prove super-logarithmic growth or a polylogarithmic upper bound on the full variance.

## A strict local improvement over independent representatives

Write $Y_{ij}=\psi_i-\psi_j$. We first prove that for a square $Q$ of side $R$ in the central half of the box, $L^{2/3}\le R\le L^{5/6}$, and its internal edges $E_Q$,
$$
 \sum_{e\in E_Q}\mathbb E\langle Y_e^2\rangle
 \le (1/6-\gamma)|E_Q| \tag{1}
$$
with some absolute $\gamma>0$. The threshold $1/6$ is the energy of independent representatives $r_i$ and will be exactly the threshold for a disorder correlation.

We use the uniform estimate $\mathbb E\langle\psi_i^2\rangle\le CL$ for $\beta\ge1$ throughout the box. For clarity, the argument of 9097 §2 applies at every $i$: for $f$ supported on $n$ sites, $a=f^TAf$, its bounded-difference estimate gives $\|m^TAf\|_2\le C n^{1/4}\sqrt a$. Apply it to unit-level slices of $Ge_i$. Each has energy at most one by monotone contraction, and slice $j\ge0$ has support at most $CL^2e^{-4\pi j}$ by Green function domination by a box of radius $2L+1$ centered at $i$ and the potential-kernel estimate in 9097. Sum the norms and add the thermal variance.

Here are details ensuring that the boundary of a replacement region does not impose an extensive error. Write $B(Q)$ for the left side of (1). Enlarge $Q$ by a collar of width $w\le R$, keeping it inside the domain with one extra layer. Choose a cutoff $t_i$ equal to one on $Q$, zero outside the collar and with $\sqrt{t_i}$ Lipschitz of constant $1/w$ in graph distance. Replace $\psi_i$ by unbiased rounding of
$$
 (1-t_i)\psi_i+t_i z_i
$$
to its two enclosing points in $r_i+\mathbb Z$, independently at different sites. The target $z$ is bounded by 2 and belongs to the prescribed coset. Rounding has variance at most $1/4$ and is exact where $t=0,1$.

On a collar edge (including crossing edges), take $t_i=t\ge t_j$. The unrounded difference is
$$
 (1-t)Y_{ij}+t(z_i-z_j)+(t-t_j)(z_j-\psi_j).
$$
Convexity with weights $1-t,t$ and $|t-t_j|\le2\sqrt t/w$ bounds the expected new squared difference by the old one plus $C(1+L/w^2)$, including rounding; $t=0$ needs no estimate. There are $O(Rw)$ such edges.

The finite-temperature cost of changing the conditional law inside the enlarged square is at most the original conditional entropy divided by $\beta$, since the new conditional entropy is nonnegative. This is the Gibbs variational inequality at fixed disorder, retaining the outside marginal. The old conditional entropy is at most $C R^2+B(Q^+)$ after disorder averaging, where $Q^+$ includes the extra layer. Indeed encode the interior heights by oriented differences along a tree rooted at one unchanged exterior neighbor. Subadditivity and comparison of each difference to weights proportional to $e^{-y^2}$ on its shifted integers give entropy at most a constant plus its second moment. This also works for any interior exceeding the support of the cutoff. Consequently
$$
 B(Q)\le\mathbb E\sum_{E_Q}(z_i-z_j)^2+
 C Rw(1+L/w^2)+\beta^{-1}(C R^2+B(Q^+)). \tag{2}
$$

First obtain $B(Q)\le C R^2$ for central squares on these scales, including enlargements by bounded factors. Use $w=R$, $z=r$ in (2) and iterate on concentric squares of side at most $4R$ at each step until the next enlargement would approach the boundary. More explicitly stop at the first side at least $L/32$ for centers in the central half. The final bound $O(L^2)$ follows by the global Gibbs comparison with $r$: encode all heights by tree differences rooted at the boundary as above and absorb $\beta^{-1}$ times the total energy for $\beta\ge2$. Since $R^2\ge L$ and $16/\beta\le1/2$ for $\beta\ge32$, the iteration gives the asserted bound uniformly.

Next start from $z=r$ and at each even checkerboard site with $r_i>0.4$ and all four neighbors below $-0.4$, subtract one. Use only sites with all neighbors in $Q$. No changed sites are adjacent. Each such event has probability $10^{-5}$ and saves at least $0.6$ on each incident edge. Thus the first term in (2) is at most $|E_Q|/6-c_0R^2$ for an absolute $c_0>0$. Set $w=\lfloor\eta R\rfloor$ with $\eta>0$ small enough, then take $\beta$ large enough and $L$ large enough. Since $L/R^2=o(1)$ uniformly, (2) and the coarse bound give (1).

## Turning saved energy into a height projection

Put $b(u)=u-1/2$. For every $y=u+n$, $n\in\mathbb Z$,
$$
 y^2-2b(u)y=u(1-u)+n(n+1)\ge u(1-u).
$$
Hence for $a_e=\mathbb E[(m_i-m_j)b(u_e)]$ we have $\sum_{E_Q}a_e\le-\gamma |E_Q|/2$ by (1), and $\sum_{E_Q}a_e^2\ge cR^2$.

By periodicity of $F=-\beta^{-1}\log Z$ and $\nabla F=2Am$ (9097 §1), $\mathbb E[m b(u_e)]$ is proportional to $G(e_i-e_j)$: each nonconstant Fourier frequency of $b(u_e)$ is parallel to $e_i-e_j$. This uses only $L^2$ Fourier approximation. Thus
$$
 \mathbb E[m_o b(u_e)]=
 \frac{g_i-g_j}{(e_i-e_j)^TG(e_i-e_j)}\,a_e .
$$
The denominator is at most one by the direct edge resistance bound.

Use disjoint squares $[R,2R)^2$ at dyadic $R$ in the indicated range. On their internal edges $|g_i-g_j|\ge c/R$. To detail the estimate, in the potential-kernel representation of 9097 the harmonic boundary correction has oscillation $O(1)$ and gradient $O(1/L)$ in the central half by the interior discrete harmonic gradient estimate. The full-plane potential kernel has forward difference in the first coordinate at $(x,y)$, $x>0$,
$$
 \int_{-\pi}^{\pi} e^{iky}\,
 \frac{e^{-\alpha x}(1-e^{-\alpha})}{2\sinh\alpha}\,\frac{dk}{2\pi},
 \qquad \cosh\alpha=2-\cos k,\quad \alpha\ge0 .
$$
This follows by solving the one-dimensional Fourier recurrence in $x$. Scaling $k=v/R$, using $\alpha\sim |k|$ and exponential domination, gives $x/[2\pi(x^2+y^2)]+o(1/R)$ uniformly on the square; interchange coordinates for the other direction. The harmonic gradient estimate can also be seen by representing a bounded harmonic function on a centered square of side $M\asymp L$ by its four side data: for one side the sine modes $\sin(\pi j x/M)$ have coefficients bounded by twice the data bound and extend by $\sinh(\alpha_j y)/\sinh(\alpha_j M)$, $\cosh\alpha_j=2-\cos(\pi j/M)$. At the center the differences are bounded by $C(j/M)e^{-cj}$ per mode after subtracting a constant.

Each square therefore contributes a positive constant to the sum of squared correlations with the orthogonal $b(u_e)$, proving the lower bound. For the noise statement expand $m_o$ in site-phase Fourier modes. Under independent refresh their covariance weights are $p^{|\operatorname{supp} q|}$ for frequency vector $q$, and every mode in $\Pi$ has support two.

## No fixed-range neutral component can be super-rough

For a nonzero integer frequency $q$ with $\sum q_i=0$ and support diameter at most fixed $D$, the Fourier coefficient of $m_o$ is $\pi i(g\cdot q)\widehat F(q)$. Choose one support point as anchor. By telescoping along paths of bounded length to the anchor,
$$
 |g\cdot q|^2\le C_D \|q\|_2^2
 \sum_{e\ {\rm near\ anchor}}|\nabla_e g|^2 ,
$$
where the neighborhood has radius $2D+2$. For each anchor the sum of $\|q\|_2^2|\widehat F(q)|^2$ over its frequencies is bounded by $C_D$ by Parseval applied to the nearby derivatives of $F$: each derivative is bounded by 4 by periodicity and the unit-shift variational inequality of 9097. Sum over anchors using bounded overlap and $\sum_e|\nabla_e g|^2=G_{oo}=O(\log L)$. This includes the entire range of $\Pi$. It leaves nonneutral modes and neutral modes of growing diameter uncontrolled.
