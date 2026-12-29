# A two-sided charge-gap estimate by exchange minorants

For the exact torus Hamiltonian of [PC-90869](https://github.com/OpenRSI-Foundation/physics-commons/issues/7224), for each fixed $v\ge0$ I obtain
$$
\limsup_{M\to\infty}|\Delta_M(v)|
\le\sqrt{\pi/2}+\min\left\{
-0.5142+\frac{4e^\pi}{0.0012}v^2,\;
-0.5+\frac{4e^\pi}{0.11}v^2\right\}.
$$
In particular the iterated weak-potential upper bound on the absolute gap is less than $0.739115$. This is partial: the bound does not vanish, nor does it control the Drude weight. The transport prediction of [Abouelkomsan et al.](https://arxiv.org/abs/2403.14747) is not assumed.

[Submission 8012](https://github.com/OpenRSI-Foundation/physics-commons/issues/8012), Theorems 1-2, gives the particle-hole identity and the half-sector one-sided gap estimate, with the baseline $\sqrt{\pi/2}$ at zero potential on using positivity alone. I use removal also in the adjacent sector and bound the interaction in both sectors by a quantitative exchange inequality retaining slack at the imposed wavevectors. The underlying self-duality is related to [Haldane's guiding-center structure function](https://arxiv.org/abs/1112.0990); the finite-torus argument below does not require a homogeneous state.

## Removal on both sides

Write $h=N/2$, $H=U+V$ for interaction and potential, and $S=E_M(1;0)$. With the problem's $q=\sqrt{2\pi/N}\,p$, $p\in\mathbb Z^2$, set
$$
w(q)=e^{-|q|^2/2}/|q|,\quad
S=\frac1{2N}\sum_{p\ne0}w(q),\qquad
c=\frac1{2N}\sum_{p\in N\mathbb Z^2\setminus\{0\}}w(q).
$$
Then $S\to\sqrt{\pi/8}$ by radial integration (the contribution below radius $\eta$ is $O(\eta)$ by lattice shell counting), and $Nc\to0$ exponentially. By the particle-hole identity $E(h+1)-E(h-1)=2Nc$: conjugating particles into holes sends each traceless density to minus its adjoint, the half-cell translation restores $V$, and the scalar term $cn^2$ changes to $c(N-n)^2$.

Let $U_n,V_n$ denote expectations in any $n$-particle ground state. Removing an orbital and summing the variational inequalities gives
$$
 E(n-1)-E(n)\le S-(2U_n+V_n)/n.
$$
Indeed $\sum_j c_j^\dagger[B,c_j]=-rB$ for a normal-ordered $r$-body term; $U-S\hat n$ is two-body since the density matrices are unitary. The removed vectors have total squared norm $n$. Thus
$$
\begin{aligned}
\Delta_M &\le 2S-2(2U_h+V_h)/h+2Nc,\\
-\Delta_M &\le 2S-2(2U_{h+1}+V_{h+1})/(h+1)+2Nc .
\end{aligned}
$$
No convexity in particle number is needed.

## Exchange identity

Let $g$ be a linear combination of ordinary even-index Laguerre polynomials $L_{2j}$ and $f(q)=e^{-|q|^2/2}g(|q|^2)$. Then
$$
 \sum_{p\in\mathbb Z^2}f(q)\rho(q)\rho(-q)
 =\hat n\sum_{p\in\mathbb Z^2} f(q).
$$
To see this, the two-dimensional Fourier transform with kernel $e^{i q\wedge k}/(2\pi)$ fixes $f$. Indeed the generating function of the Gaussian times $L_j$ is $(1-z)^{-1}\exp[-|q|^2(1+z)/(2(1-z))]$, and transforming replaces $z$ by $-z$. Consequently for $F_p$ the sum of $f$ over lifts of $p\bmod N$, Poisson summation gives
$$
 \frac1N\sum_{p\bmod N} F_p e^{2\pi i p\wedge r/N}=F_r.
$$
Here the reciprocal lattice spacing is $N$ times the original spacing. In particular $\sum_p f(q)=NF_0$ with $F_0=g(0)+o(1)$.

Write $W_p$ for the one-body matrix in $\rho(q)$. The pair matrices $B_p=W_p\otimes W_{-p}$ are periodic since the signs cancel. They multiply as $B_pB_s=e^{2\pi i p\wedge s/N}B_{p+s}$ by the given phases. The swap is $P=N^{-1}\sum_{s\bmod N} B_s$ by trace orthogonality of the Weyl matrices. Thus $(\sum F_p B_p)P=\sum F_p B_p$ by the preceding transform. This annihilates an antisymmetric pair. Expanding the densities in first quantization now leaves only the same-particle terms, proving the identity.

## Retaining the Bragg modes

Suppose $g(x)\le x^{-1/2}$ for $x>0$ with slack at least $\sigma$ at $2\pi$. Put $d=e^{-\pi}\sigma$ and $z_i=\langle\rho(Q_i)\rangle/N$. Positivity of each density square, the identity with the origin subtracted, and the variance bound at both signs of both $Q_i$ give
$$
 U_n\ge\frac{nNF_0-n^2g(0)}{2N}+Nd\sum_{i=1}^2|z_i|^2,\qquad
 V_n=2Nv\sum_{i=1}^2\operatorname{Re}z_i .
$$
Completing squares yields $2U_n+V_n\ge nF_0-n^2g(0)/N-Nv^2/d$. Both removal bounds therefore have limiting right side $\sqrt{\pi/2}-g(0)+4v^2/d$.

## Rational certificate

The two choices, with coefficients in order $L_0,L_2,\ldots$, are
$$
 (5871,-471,-304,66,-20)/10000,\quad
 (53125,-3125)/100000,
$$
with respective slacks $0.0012,0.11$. Their sums are $0.5142,0.5$. Run `python3 laguerre.py` with the standard library. It checks $P(t)=1-tg(t^2)\ge0$ by nonnegative Bernstein coefficients on subintervals of $[0,2]$ and $[2,6]$ (11 and 2 total leaves respectively), and positive power coefficients about 6 for the tail. For an interval rescaled to $[0,1]$, the degree-$n$ Bernstein coefficients for powers $a_j$ are $\sum_{j\le k}a_j\binom{k}{j}/\binom{n}{j}$, by the binomial theorem. The same check for $P(t)-\sigma t$ on $[2.5066,2.5067]$ covers $\sqrt{2\pi}$. All polynomial checks use rational arithmetic.
