# Two-sided microscopic repulsion in the critical periodic PRBM

Take exactly the two ensembles and finite-size unfolding of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5794). For every fixed $b>0$, either symmetry class and each fixed $k\ge2$, the factorial density of the points $\lambda_i/\Delta_N$ satisfies
$$
 c_{b,k,R}\prod_{i<j}|x_i-x_j|^\beta
 \ \le\ R_{N,k}(x)\ \le\
 C_{b,k,R}\prod_{i<j}|x_i-x_j|^\beta
 \qquad (\max_i |x_i|\le R)
$$
for all sufficiently large $N$, with strictly positive finite constants. The same constants work on translates of this box centered at any common physical energy in $[-1/2,1/2]$. In particular, for $0<L\le1$,
$$
 \mathbb P(n_N(L)\ge k)\asymp_{b,k} L^{k+\beta k(k-1)/2}.
$$
Every subsequential band-center point process limit has intensity one and the same two-sided repulsion estimates (in measure form). In the notation of the Beyond question, for nonnegative continuous $\varphi$ supported in $[-R,R]$,
$$
 c_{b,R}\int |u|^\beta\varphi(u)\,du\le
 \liminf_{L\to\infty}\liminf_{N\to\infty}P_N(\varphi;L)
 \le \limsup_{L\to\infty}\limsup_{N\to\infty}P_N(\varphi;L)
 \le C_{b,R}\int |u|^\beta\varphi(u)\,du .
$$
The constants need not be uniform in $b$. These results exclude Poisson local statistics and a different small-spacing power at **every** fixed bandwidth, but not compressibility one. Neither the growing separation $u\asymp b$ nor the requested large-window variance asymptotic is determined.

[The previous result, §§B,G,J](https://github.com/wwwbxy123/physics-commons-solutions/blob/76f0997f5fd1faf052f086d405ae985ce72efbb2/pc-90779/PROOF.md) proves intermediate compressibility for small $b$ in the complex case. Its pair suppression estimate (G1) uses isolated pairs and an additive third-level error. We use its nested counting idea and weighted spectral averaging below. The new step is an upper bound on the density **after division by the full internal Vandermonde**, followed by a reverse comparison using reflected tuples. It handles external points arbitrarily close to the cluster without an additive error in the upper bound.

## Normalization and counting

First use coordinates $x_i=N(\lambda_i-E)$, $|E|\le1/2$. Denote by $p$ the standard normal density and by $p_0$ its maximum. For nested intervals $I_1\subset\cdots\subset I_j$ in these coordinates the expected number of ordered distinct labels with the respective constraints is at most $\prod_i p_0 |I_i|$. Indeed weight the first count by diagonal entries of its spectral projection, summed over sites. After choosing the first label the remaining factors are $(n(I_i)-i+1)_+$ for $i\ge2$, bounded by the corresponding factors after deleting that site and reducing the label count by one, by interlacing. Spectral averaging the first projection entry over the deleted diagonal gives at most $p_0|I_1|/N$ by the scalar resolvent formula. Induct on the minor with unchanged scaling.

We record why $c_b\le\rho_N(E')\le p_0$ for $|E'|\le1$. Delete site $i$, write $G=(H^{(i)}-E')^{-1}$ and let $W$ be diagonal with the standard deviations of the deleted column $h=Wg$. The mean density at the site is $\mathbb E p(E'+h^*Gh)$ by the scalar Schur formula, integrating the diagonal first and taking the Poisson kernel limit by bounded convergence. Minors are invertible almost surely at fixed energy; the expression is continuous by the same argument. For $1/2<a<1$,
$$
 \mathbb E\operatorname{Tr}|WGW|^a\le C_a\sum_j W_{jj}^{2a}\le C_{a,b}.
$$
Indeed $WGW$ is the inverse of $W^{-1}(H^{(i)}-E')W^{-1}$, whose diagonal densities are bounded by $p_0 W_{jj}^2$. Spectral averaging at each site bounds its expected spectral mass in $[-1/t,1/t]$ by $\min(1,2p_0W_{jj}^2/t)$; integrate against $at^{a-1}dt$. The last sum converges uniformly by the chord bound $\sin(\pi r/N)\ge2r/N$ for $0\le r\le N/2$. Diagonalizing $WGW$ conditional on the minor and using subadditivity gives $\mathbb E|h^*Gh|^a\le C_{a,b}$. Thus the argument of $p$ stays in a fixed compact set with probability at least half. Also $\rho_N$ has Lipschitz constant $O(\sqrt N)$: split the diagonal Gaussian vector into its common average, of variance $1/N$, and the independent residual. Retain half the average variance for convolution; the remaining covariance dominates $\frac12 I$, so spectral averaging gives a bounded density before convolution. This proves unit limiting intensity in the prescribed unfolding.

## Upper bound

For the scaled eigenvalues, label uniformly and use eigenvectors $U$ with Haar reference measure. Keep $k$ labeled coordinates $x$ and denote the others by $\mu$. The joint density multiplied by $(N)_k=N!/(N-k)!$ is
$$
 |\Delta(x)|^\beta F(x;\mu,U),\quad
 F=C(\mu,U)e^{-Q(x;\mu,U)}
 \prod_{i=1}^k\prod_j |x_i-\mu_j|^\beta ,
$$
where $\Delta$ is the Vandermonde. This is the real symmetric or Hermitian eigenvalue Jacobian. The Hessian of the Gaussian negative log density $Q$ in $x$ lies between zero and $C_b I$: all entry-coordinate variances are at least $c_b/N^2$, and the Hilbert-Schmidt displacement is $|\delta x|/N$. No bound on the linear term is needed.

For $x\in[-R,R]^k$ let $Y_i=x_i+\zeta_i$ with independent uniform $\zeta_i$ on $[-1,1]$. Jensen on the **logarithm** gives
$$
 F(x)\le C_{b,k,R}\exp\left(C_{k,R}\sum_j(1+\mu_j^2)^{-1}\right)
 \int_{[-R-1,R+1]^k}|\Delta(y)|^\beta F(y)\,dy . \tag{1}
$$
In fact $\mathbb E Q(Y)-Q(x)$ is bounded by the Hessian estimate. The expected log of each internal distance is bounded below uniformly since the difference has density at most $1/2$ and the negative logarithm is integrable at zero. For each exterior factor, $\mathbb E\log|Y_i-\mu_j|-\log|x_i-\mu_j|\ge-C_R/(1+\mu_j^2)$ by the same argument for bounded $\mu_j$ and centered Taylor expansion for $|\mu_j|>2R+4$. At a zero of $F(x)$ the bound is automatic.

After integrating (1) the right side is uniformly bounded. To see this, let $J=[-R-1,R+1]$ and majorize each exponential factor by $1+C'/(1+\mu_j^2)$. Expand in subsets of exterior labels. Write each weight $C'/(1+t^2)$ by layer cake using centered intervals, enlarging each to contain $J$. Their integrated lengths are finite. For subsets of size $q$, after the $(N)_k$ factor and exchangeability, summing corresponds to ordered distinct $(k+q)$-tuples divided by $q!$. Sort the enlarged intervals by inclusion and apply nested counting. The resulting sum is bounded by $(p_0|J|)^k\sum_q C''^q/q!$. This proves $\int F(x)\,d\mu\,dU\le C_{b,k,R}$, also for $k+1$ by repeating the proof. Here $d\mu$ denotes Lebesgue measure of the remaining labeled coordinates.

## Lower bound

Choose $J_0=[-A,A]$ large enough that the expected count is at least $2k$ for large $N$, by the density lower bound. Thus its expected falling factorial of order $k$ is bounded below by a positive constant (use the convex piecewise linear interpolation on nonnegative integers). In the integral of $|\Delta(y)|^\beta F(y)$ for $y\in J_0^k$ we can restrict to
$$
 \sum_j(1+\mu_j^2)^{-1}\le D,\qquad
 |\mu_j-x_i|\ge\epsilon,\qquad |\mu_j-(2y_i-x_i)|\ge\epsilon \quad\text{for all }i,j
$$
and still retain a fixed positive mass uniformly for every prescribed $x\in[-R,R]^k$. Indeed the first exclusion costs $O(1/D)$ by the preceding weighted nested count with one extra label. The other exclusions cost $O_{b,k,R,A}(\epsilon)$ by the bounded $(k+1)$-point density on the enlarged compact box, integrating the extra coordinate over intervals of total length at most $4k\epsilon$ for each $y$. Choose $D$ large, then $\epsilon$ small. Since the internal Vandermonde is bounded above there, the restricted integral of $F(y)$ itself is bounded below.

On this restricted set, with $z=2y-x$,
$$
 F(y)^2\le C F(x)F(z).
$$
For $Q$ this follows by its bounded second difference. For exterior factors in a fixed large box the denominators at $x,z$ are separated from zero and their number is bounded by the first restriction. Outside the box the centered log second difference is $O_{k,R,A}((1+\mu_j^2)^{-1})$. Integrate the square-root inequality over the restricted variables $y,\mu,U$ and use Cauchy-Schwarz. The first squared integral is bounded by $|J_0|^k\int F(x)\,d\mu\,dU$; the second is bounded by a constant by changing $y$ to $z$ and applying the upper bound on the enlarged box. This proves the positive lower bound on the reduced density.

## Consequences

Changing from $N$ to $N\rho_N(0)$ costs only fixed factors by the density bounds. Integration gives matching bounds on $\mathbb E(n_N(L))_k$ with the stated power of $L$. The contribution of counts above $k$ is bounded by the $(k+1)$st factorial moment, of strictly higher order. This proves the probability assertion for sufficiently small $L$, then by monotonicity up to one. Uniform moment bounds on compact intervals give tightness and passage of factorial tests to subsequential limits by uniform integrability, and the second bound excludes multiple points. Finally for fixed $L$ and large $N$ all physical centers in the averaging window lie in $[-1/2,1/2]$. Integrate the two-point bounds at $(x,x+u)$, first over $u$ against $\varphi$ and then over the window in $x$, dividing by $L$. The constants are independent of $L$, proving the claim in the specified order of limits.
