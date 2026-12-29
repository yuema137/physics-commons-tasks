# A gap excludes all nonzero local ordering momenta in the half-filled Landau level

Use [PC-90865](https://github.com/OpenRSI-Foundation/physics-commons/issues/7210), including its entire admissible **pair** class, and assume (G). Write $P$ for the rank-$D$ low band and $\tau_x$ for conjugation by magnetic translations, indexed by the grid $\Gamma=(2\pi/L)(\mathbb Z/N)^2$ on the square torus (choose axes so densities acquire the usual Fourier phases). The adjoint action is abelian. For any fixed local product $A$ in the question or finite linear combination put
$$
 A_\chi=N^{-2}\sum_{x\in\Gamma}\overline{\chi(x)}\,\tau_x A,
 \qquad \bar A=A_1,\qquad b_N=(\log(2N)/N)^{1/4}.
$$
Then, uniformly in the translation characters,
$$
 \sup_{\chi\ne1}\|A_\chi P\|=O_A(b_N),\qquad
 \|P(A-\bar A)P\|=O_A(b_N),\qquad
 \|[PAP,PBP]\|=O_{A,B}(b_N)
$$
for any second such $B$. Constants can depend on the potential, gap and $D$. This includes characters whose physical wave number tends to zero. Thus a nonvanishing nonzero-momentum Bragg weight for **any** fixed density product, even along drifting momenta or in superpositions in the band, rules out (G). No assumption on which sectors minimize is needed.

In particular (S) is equivalent under (G) to
$$
 D^{-1}\operatorname{Tr}P(\overline{B_X})^2\longrightarrow0
 \quad\text{for every } B_X=i^{k-1}(X-(-1)^k X^\dagger)/2 .
$$
This is a static zero-momentum variance in just the normalized band mixture, with no intermediate spectral projection. These Hermitian observables have mean zero in that mixture by particle-hole symmetry.

**Baseline.** Remark 2 of the question describes the crystal obstruction heuristically. [Submission 8026, Theorem 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/8026) gives the compressed odd-operator criterion and exponential suppression for the minimal non-$\Gamma$ TRIM pattern, using large momentum separation. The conclusion here excludes even arbitrarily close distinct translation characters for **all** fixed multiplicities and controls leakage out of the band for each Fourier average. It also forces the compressed local algebra to become commutative. It does not exclude uniform particle-hole breaking inside a multiplicity space or between conjugate sectors, or decide whether a symmetric gap occurs, including at Milestone 1.

## Local bounds without a decay assumption on the potential in position space

Let $h=2\pi/L$, $W(q)$ be the one-body Weyl matrix in the question, and extend $\rho=d\Gamma(W)$ to all reciprocal vectors. Put
$$
 F(r)=N^{-1}\sum_{m,n\in\mathbb Z}e^{-|h(m,n)|^2/4}
 e^{ih(mr_1+nr_2)}W(h(m,n)),\qquad n(r)=d\Gamma(F(r)).
$$
This is a rank-one packet $F(r)=|v_r\rangle\langle v_r|$ with
$$
 v_r(j)=(2/N)^{1/4}\sum_{\ell\equiv j\bmod N}
 e^{-\pi(\ell+r_1/h)^2/N}e^{ih\ell r_2}.
$$
Indeed in the entry $(j+n,j)$ Poisson summation over $m$ gives $\sqrt{2N}\sum_l e^{-2\pi(j+n/2+r_1/h-Nl)^2/N}$ before the prefactor and the $n$ Gaussian. Combining squares gives the two independent lifts of row and column above. The vectors have uniformly bounded norm and
$$
 |\langle v_r,v_s\rangle|\le C\sum_{l\in\mathbb Z^2}e^{-|r-s+Ll|^2/4}.
$$
For this last estimate group the two lifts by their difference $Nl_1$, complete the square in the common lift and Poisson sum it with frequency $h(s_2-r_2)$, taking absolute values. In particular the overlap summed over one grid translate is $O(N)$ uniformly in the other center. Weyl matrices send packets to packets up to phase by shifting the lift and modulation. The density $\delta n(f)$ is $\int f(r)n(r)\,d^2r/(2\pi)$ minus the scalar from omitted central modes in the fixed-number space; this scalar is uniformly bounded by the Gaussian series. Thus the local operators are bounded uniformly. Parseval and the CAR bound $\|n(r)\|\le\|v_r\|^2$ also give
$$
 \sum_q e^{-|q|^2/2}\|\rho(q)\psi\|^2\le C N^2
$$
for every unit vector, integrating over the torus with normalized measure.

For any two character averages $M=A_\chi$, $K=B_\eta$ (also allowing adjoints), we have
$$
 \|[M,K]\|\le C/N,\quad \|[\rho(q),M]\|\le C,\quad
 \|[K,[\rho(q),M]]\|\le C/N .
$$
Indeed expand products in packet creation and annihilation fields. Commuting $\rho(q)$ through replaces a single vector by $W(q)v$ or $-W(q)^\dagger v$ without increasing the number of fields. Commuting two even products requires at least one cross anticommutator, hence an overlap. Even after the replacement its center has only been shifted by a fixed amount independent of the averaging point. Averaging one grid variable costs $O(1/N)$ by the overlap estimate; absolute integration of the fixed smearings costs only constants. Central scalars may be removed before computing commutators.

## Gap and leakage

Write $H=\sum_q a_q\rho(q)\rho(-q)$ with the given coefficients and zero on omitted modes. Then
$$
 \sum|a_q|=O(1),\qquad
 \sum |a_q|^2 e^{|q|^2/2}=O(\log(2N)/N).
$$
These follow by annuli of mesh $h$; only the squared Coulomb pole gives a logarithm. By Parseval above and Cauchy–Schwarz,
$\sum |a_q|\|\rho(\pm q)\psi\|\le C\sqrt{N\log(2N)}$.
Expanding $[M^\dagger,[H,M]]$, terms with a double commutator on one density therefore contribute $O(\sqrt{\log(2N)/N})$ in expectation. For terms with two single commutators the crude estimate alone gives only $O(1)$. The following additional cancellation is needed.

Write $\tau_x\rho(q)=\chi_q(x)\rho(q)$. Then
$$
 [\rho(q),M]=([\rho(q),A])_{\chi\chi_q}.
$$
The **unaveraged** seed $[\rho(q),A]$ admits an interpolation $D(p)$ to real $p$ whose derivatives through order two have norms at most $C_A(1+|p|)^2$. Indeed in the field replacement formula interpolate $W(q)v_r$ by
$$
 (2/N)^{1/4}\sum_{\ell\equiv j\bmod N}
 e^{ip_1(h\ell-p_2/2)} e^{-(h\ell-p_2+r_1)^2/2}
 e^{i(h\ell-p_2)r_2}
$$
and use $-p$ for the adjoint matrix. This agrees at $p=h(m,n)$ by shifting the lift. Derivatives bring at most quadratic factors in $h\ell,p,r$, with $r$ in a fixed compact set. The Gaussian times any fixed power of its centered argument has bounded normalized vector norm: apply weighted Cauchy–Schwarz within each residue class using a half Gaussian (spacing $L$), then sum over all lifts (spacing $h$). The CAR and product rule give the stated bound.

For a unit square $Q$ with integer corner $z$, Sobolev embedding $H^2(Q)\subset C^0(\bar Q)$ and finite group Parseval imply
$$
 \sum_{q\in Q}\|[\rho(q),M]\psi\|^2
 \le C\sum_{|\alpha|\le2}\int_Q\sum_\eta
 \|(\partial^\alpha D(p))_\eta\psi\|^2\,dp
 \le C_A(1+|z|)^4 .
$$
Here the $q$ are reciprocal lattice points; their characters in one square are distinct because aliases are spaced by $L$. Apply Sobolev componentwise, then use that the sum over characters is the grid mean of squared norms of translates. Since $\sup_{q\in Q}|a_q|\le C N^{-1/2}e^{-c|z|^2}$, summing proves a weighted square bound $O(N^{-1/2})$. The same holds with either sign of $q$ and for $M^\dagger$. Cauchy–Schwarz now bounds both single-commutator products by $O(N^{-1/2})$ in expectation.

Take the trace on $P$ of the double commutator. In an energy eigenbasis the terms internal to the band cancel in pairs, and the external terms have weights at least $\Delta/2$ for large $N$. Thus with $P^\perp=1-P$,
$$
 \|P^\perp M P\|_{\rm HS}^2+\|P^\perp M^\dagger P\|_{\rm HS}^2
 \le (2/\Delta)\operatorname{Tr}P[M^\dagger,[H,M]]
 \le C_D b_N^2 .
$$
In particular no rate of collapse of the band width is required.

## Why only the trivial character survives

Set $Z=PMP$ acting on the band. The local commutator and leakage bounds give $\|[Z,Z^\dagger]\|\le C b_N^2$. If the order of $\chi$ exceeds $D^2$, $Z$ is nilpotent: its nonzero powers have distinct characters up to that order, whereas the band operator space has dimension $D^2$. In a strictly upper triangular Schur basis the trace of the first $j$ diagonal entries of $[Z,Z^\dagger]$ is the sum of squared entries crossing the cut at $j$. Summing the cuts shows $\|Z\|^2\le C_D b_N^2$.

Any nontrivial character of order at most $D^2$ requires a Fourier index of magnitude at least $N/D^2$ in some coordinate modulo $N$. In a product of $k$ densities at least one factor therefore has physical momentum at least $L/(kD^2)$. The Gaussian and $\|\rho(q)\|\le N$ give an exponentially small operator norm after summation, as in the separated-sector argument of 8026. This proves the first bound. At most $D^2$ characters occur in the band operator space, giving the second by summation. For the third replace both compressed observables by their zero modes and use the local commutator and leakage bounds once more.

Finally $D^{-1}\operatorname{Tr}P(\overline{B_X})^2=D^{-1}\|\overline{B_X}P\|_{\rm HS}^2$. The leakage and second bounds identify its vanishing with $\|PB_XP\|\to0$ because $D$ is fixed, exactly the criterion of 8026. This last step needs no assumption of a distinguished ground vector.
