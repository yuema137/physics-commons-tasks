# Part I. Interferometric precision with a unique orthogonal invariant pair: the optimal exponent from two Jordan chains

PC-6934 | Combined English review draft | [Overview](PREVIEW.md)

## 1. Problem, criterion and quantifiers

Fix a physical jump operator \(L\) on a finite-dimensional complex Hilbert space, with inner product linear in the second variable. Two independent identical emitters have the same locally integrable Hermitian drive \(H(t)\) and initial state. Each radiates into one vacuum channel with full collection. The jumps have the same phase, with no added phase shift between arms. For emission time \(T\) consider the optical quantum Fisher information \(F_Q(0)\) at zero for the real rotation with generator
\[
 G=i\int_0^T(a^\dagger(t)b(t)-b^\dagger(t)a(t))\,dt .
\]
Both sources use the same final projection. Initial and final states and drive are independent of the unknown rotation angle. Let \(q_L(T,p_0)\) be the supremum over initial states, projections and drives with joint success probability at least \(p_0\). The drive may be chosen anew for each \(T\), without a common amplitude bound. The upper bound needs no lower bound on photon number; for the constructions we separately prove that the conditional single-arm mean is \(\Theta(T)\). As in PCR-8861 (hereafter P) §0.4, \(p_0\) is a **joint** threshold; square a per-arm guarantee first.

**Strong uniqueness.** Up to interchange, \(L\) has exactly one pair of mutually orthogonal nonzero invariant subspaces, and they are eigenlines for distinct eigenvalues. Each of the two eigenvalues has a single Jordan block, with chain lengths \(m\ge n\ge1\). Other spectrum, including nonreal eigenvalues and higher-order blocks, is allowed, but the entire operator must satisfy strong uniqueness. Invariance means only \(LV\subset V\), not reduction.

If no common phase makes the two eigenvalues real, the numerical ranges of the two heads already give P's condition (N): one numerical-range value from each orthogonal invariant space has a conjugate product with nonzero imaginary part. By P, Theorem 2, this branch has quadratic growth for some positive success threshold. We neither use \(d\) below for it nor transfer our thresholds to it. Henceforth consider only the **common-phase real** branch. A common field phase commutes with the real rotation. One eigenvalue may be zero. We do not add a scalar to \(L\), which would change the output displacement.

Take real eigenvalues \(a,b\) and corresponding unit chain heads \(h_0,g_0\), with
\[
 (L-a)h_i=h_{i-1},\quad (L-b)g_j=g_{j-1},\quad h_{-1}=g_{-1}=0.
\]
Chain coordinates are used only for algebraic recurrences. Orthogonality, residuals and adjoints use the physical inner product. Define
\[
 C_{ij}=\langle h_i,g_j\rangle,\qquad
 \mathcal G(z,y)=\sum_{i<m,j<n}C_{ij}z^iy^j .
\]
When \(n=1\) or \(a=0\), put \(d=1\). Otherwise set
\[
 R(z)=\sum_{i<m,j<n} C_{ij}z^i(-bz)^j(a+z)^{n-1-j},
 \qquad d=\min(n,\operatorname{ord}_0 R),
\]
The order of the zero polynomial is infinite. Since \(C_{00}=0\), we have \(1\le d\le n\).

**Theorem.** For each fixed \(L\) as above write \(\nu=2-d/n\). Then
\[
 q_L(T,p_0)\le C_L(T+T^\nu)/p_0\qquad(0<p_0\le1).
\]
If \(d=n\), linear order is attained with joint success 1. If \(d<n\), the equal-weight construction of §6 gives, for **\(0<p_0\le0.16\)** and all sufficiently large \(T\), the lower bound \(c_LT^\nu\). Thus superlinear growth for some fixed positive success guarantee is equivalent to \(d<n\) in this branch. Section 7 further proves that, choosing the boundary state once for the prescribed threshold, reweighting matches the exponent for each fixed \(0<p_0<1\), excluding 1. In both constructions the preparation and final state of both devices can be the same fixed vector, with a common bounded, time-constant \(H_T\) in each experiment, not a single drive for all time horizons. Constants and onset times are not asserted uniform in \(L\), chain lengths or varying thresholds.

## 2. Checking the hypothesis and invariance under conventions

By Bézout for the relatively prime primary factors, the primary projections are polynomials in \(L\), so invariant spaces split into primary components. In a single block the only invariant subspaces are prefixes: take the largest index occurring with nonzero coordinate and repeatedly apply the nilpotent part to span the corresponding prefix. Orthogonal spaces cannot contain the same head. With just two blocks and orthogonal heads, strong uniqueness is equivalent to nonvanishing of each of \(C_{10},C_{01}\) that exists; otherwise a two-vector prefix is already orthogonal to the opposite head. If that opposite head is not dark, the restriction to the prefix is triangular in an orthonormal basis with equal diagonal entries and nonzero off-diagonal entry. Its numerical range is a disk of positive radius, giving (N). This implication fails for a dark opposite head. With additional spectrum all other orthogonal eigenline pairs must also be excluded; the two coefficients alone do not suffice. Conversely, an extra primary component would supply another eigenline orthogonal to the opposite head. For example, \(J_2(1)\oplus[2]\) has only one orthogonal eigenline pair but also a plane-line pair and satisfies (N). The dark line in Part II is also orthogonal to the entire bright plane and **falls outside this theorem**.

Changing chains at the same eigenvalue gives \(h'_i=\sum_{r\le i}u_r h_{i-r}\) and analogously on the other side with \(v_r\), with nonzero leading coefficients, by the chain recurrence term by term. Denoting the generating polynomials by \(U,V\), we get
\[
 \mathcal G'\equiv\overline U(z)V(y)\mathcal G(z,y)\pmod{(z^m,y^n)}
\]
where the bar conjugates coefficients only. For \(a\ne0\) let \(w(z)=-bz/(a+z)\). After substituting \(y=w(z)\), since \(m\ge n,\ w(0)=0\), all discarded terms lie in \((z^n)\); the multiplier and \((a+z)^{n-1}\) are units. Thus the **truncated order** is invariant; we claim no invariance of higher orders or identical vanishing. Under \(L\mapsto qL\) the chain term of index \(i\) is multiplied by \(q^{-i}\). Two real conventions differ at most by simultaneous sign reversal, corresponding to negating both variables. Interchanging equal-length labels conjugate-transposes the coefficients. If \(ab\ne0\), the substitution \(w\) has real-coefficient local inverse \(-ay/(b+y)\) with nonzero linear term, preserving order. If \(b=0,a\ne0,n\ge2\), the leading term of \(R\) is \(a^{n-1}C_{10}z\), agreeing with the definition after putting the dark head first. For \(n=1\) no reparametrization is needed; always sort unequal lengths first.

## 3. From approximate eigenvector residuals to the actual readout

For orthogonal unit vectors \(v,u\) write the actual Rayleigh quotients \(\alpha=\langle v,Lv\rangle,\ \beta=\langle u,Lu\rangle\) and the sum of residuals
\(\rho=\|(L-\alpha)v\|+\|(L-\beta)u\|\). We prove
\[
 |\operatorname{Im}(\bar\alpha\beta)|\le C_L\rho^{d/n}.                 \tag{1}
\]
By compactness any limit as the residual tends to zero consists of the two heads up to order and phase. Write \(\alpha=a+x,\ \beta=b+y,\ z=\bar x\). In the algebraic direct sum, the inverse of \(L-\alpha\) or \(L-\beta\) on the other blocks is uniformly bounded, and the respective leading coordinates have moduli bounded away from zero. Divide by the leading coordinate. Starting at 1 the first chain coordinates satisfy \(s_{i+1}=x s_i+O(\rho)\), with final row \(xs_{m-1}=O(\rho)\). Similarly for the other chain. Thus after division the vectors are respectively
\[
 V(x)=\sum_{i<m}x^ih_i,\quad U(y)=\sum_{j<n}y^jg_j
\]
up to \(O(\rho)\), with
\[
 |x|^m+|y|^n\le C\rho,\qquad |\mathcal G(z,y)|\le C\rho .
\]
If \(m\ge2\), write \(\mathcal G=zA(z,y)+yB(y)\), where \(A(0,0)=C_{10}\ne0\). Thus \(|z|\le C(|y|+\rho)\) and in particular \(|z|^n\le C\rho\): the shorter side constrains the longer too. For \(m=1\) the residual directly gives this bound. This proves (1) for \(n=1\).

Now take \(n\ge2\). Since \(C_{01}\ne0\), the complex implicit function theorem gives \(\mathcal G(z,\psi(z))=0,\ \psi(0)=0,\ \psi'(0)=-C_{10}/C_{01}\ne0\). Write
\(W=(a+z)(b+y)-ab\). If \(a=0\) then \(W=z(b+y)\), of order one along the zero branch. Otherwise we have the identity without singular division
\[
 S W(a+z)^{n-1}=(a+z)\big[(a+z)^{n-1}\mathcal G(z,y)-R(z)\big],
\quad
 S=\sum_{i,j} C_{ij}z^i\sum_{\ell<j}y^\ell w^{j-1-\ell}.
\]
This factors \(y^j-w^j\) by \(y-w\) and remains valid at \(y=w\). Since \(S\to C_{01}\), along the zero branch the order of \(W\) is exactly that of \(R\). Near solutions satisfy \(|W|\le C(\rho+|z|^d)\). As \(ab\) is real, this gives (1), using boundedness for large residuals.

For \(d<n\) write \(W=c z^d+O(z^{d+1})\) on the zero branch and take a unit complex number \(\xi\) with \(\operatorname{Im}(c\xi^d)=|c|\). Put \(z=\xi t,\ x=\bar z,\ y=\psi(z)\), where \(t>0\) is a small parameter, not physical time. The vectors \(V(x),U(y)\) are exactly orthogonal. The trial-eigenvalue residuals are respectively \(-x^mh_{m-1},-y^ng_{n-1}\); after normalization, replacing trial values by actual quotients costs only \(O(t^m),O(t^n)\). Still denoting the unit vectors by \(v,u\), we obtain
\[
 \rho=O(t^n),\qquad h:=|\operatorname{Im}(\bar\alpha\beta)|\sim |c|t^d.       \tag{2}
\]
This is a free choice of complex direction, not a port phase shift. For \(d=n\) one cannot infer a lower area bound from the trial roots. For example take \(m=5,n=3,a=1,b=2\) with each chain internally orthonormal and only \(C_{10}=1/2,C_{01}=1/4,C_{20}=-1/2\) nonzero across chains. The cross block has Frobenius norm \(3/4<1\), so the Gram matrix is positive definite. The zero branch \(y=-2z+2z^2\) gives \(W=2z^3\), hence linear growth. Dropping \(C_{20}\) gives \(W=-2z^2\) and exponent \(4/3\). Restricting to the real axis would miss the latter example.

## 4. From the physical two-time kernel to a buffered area bound

### 4.1. Projected and unprojected quantities

Let the single-emitter propagator \(E(t,s)\) solve
\[
 \dot\rho_t=-i[H(t),\rho_t]+L\rho_t L^\dagger-\tfrac12\{L^\dagger L,\rho_t\}.
\]
The no-jump fundamental solution generated by \(-iH-L^\dagger L/2\) is invertible and norm-nonincreasing. Ordered emission amplitudes alternate this solution with insertions of \(L\). Summing over common records gives the completely positive trace-preserving evolution above, hence trace-norm contraction on Hermitian matrices. The probability of exactly \(j\) photons in one arm is at most \((T\|L\|^2)^j/j!\), so the total number has finite second moment, also after successful projection. The restriction of \(G\) to the sector of total number \(j\) is a sum of \(j\) single-particle generators of norm one, justifying the second moment.

Retain the emitters and independent purifying references and write \(\Omega\) for the unfiltered joint pure state. The joint final projection \(\Pi\) commutes with \(G\), so \(P=\|\Pi\Omega\|^2\) is angle-independent. Centering at the original mean \(g_0\),
\[
 \operatorname{Var}_{\Pi\Omega/\sqrt P}G
 \le P^{-1}\|\Pi(G-g_0)\Omega\|^2\le P^{-1}\operatorname{Var}_\Omega G .
\]
Pure-state QFI is four times the variance and partial trace cannot increase QFI. It suffices to bound the joint quantity and divide once by the joint success probability. Interchanging arms negates \(G\), so its mean vanishes. Upon expanding \(G^2\), normal ordering gives the single-arm mean \(\bar n=\int_0^T\operatorname{Tr}L^\dagger L\rho_t\,dt\le T\|L\|^2\) from each of the two mixed terms. As the arms are independent and identically prepared, the remaining mixed terms each give the squared modulus of the normal correlation, while the two same-direction terms each subtract the squared modulus of the anomalous correlation. Time ordering gives
\[
 F_{\rm joint}=8\left[\bar n+2\int_{0<s<t<T}(|C^g|^2-|C^\chi|^2)\,ds\,dt\right],
\quad C^{g,\chi}=\operatorname{Tr}(L^\dagger\ \text{or}\ L)E(t,s)(L\rho_s).
\]
The early annihilation acts on the ket only, leaving the bra unchanged, hence the one-sided \(L\rho_s\). Common records between times give the propagator; the late action is on the bra or ket respectively, and trace preservation removes subsequent evolution.

Write \(f(X)=\operatorname{Tr}LX\) and choose a unit phase \(\zeta_s\) with \(\zeta_s f(\rho_s)=\alpha_s=|f(\rho_s)|\), taking 1 at zero. Let \(\zeta_s L\rho_s=A_s+iB_s\) be the decomposition into Hermitian real and imaginary parts, with \(A_s^0=A_s-\alpha_s\rho_s\) and \(B_s\) traceless. The phase only multiplies both correlations together. Using \(|\bar x+i\bar y|^2-|x+iy|^2=4\operatorname{Im}(\bar x y)\), define the real alternating form and the following integrals:
\[
 K(X,Y)=4\operatorname{Im}(\overline{f(X)}f(Y)),\quad
 \Xi_t=\int_0^t\alpha_s E(t,s)B_s\,ds,\quad
 Z^\wedge_t=\int_0^t E(t,s)A_s^0\wedge E(t,s)B_s\,ds .
\]
Extend \(K(X\wedge Y)=K(X,Y)\) linearly. The triangular integral above is
\(\int_0^T [K(\rho_t,\Xi_t)+K(Z^\wedge_t)]dt\). When the mean readout vanishes set the first source to zero without division.

### 4.2. Compactness and two contractions

Only in compactness arguments by contradiction remove the drive unitary, replacing the jump by \(M=U^\dagger LU\). On a fixed interval with time marginal \(dt\) take an orbit measure \(dt\,\mu_t(dM)\), using the average of the entire dissipator against \(\mu_t\) as generator. Measures on the compact product are weakly sequentially compact, the marginal persists and uniform boundedness of generators gives equicontinuity of propagators in both time variables. Pass to a uniformly convergent subsequence. In the integral equation first replace the propagators by their uniform limit, then take the weak limit against the continuous integrand; time cutoffs have null endpoints. Uniqueness identifies the limit, and adjoints converge too. Do not insert an averaged jump into a nonlinear kernel.

The relaxed no-jump drift is \(-\int M^\dagger M\,d\mu_t/2\). Positive images include an invertible no-jump contribution, so rank cannot decrease. If a traceless Hermitian difference loses no trace norm, the positive images of its initial positive and negative parts remain orthogonal throughout, since the terminal sign test attains the respective trace extrema on both. They are the current positive and negative parts. Finitely many positive trajectories share a terminal interval of constant ranks: lower semicontinuity excludes a jump only at the endpoint. Almost everywhere there the kernel projection \(Q\) satisfies \(Q\dot\sigma Q=0\) by minimizing the nonnegative expectation on fixed kernel vectors. Thus \(\int QM\sigma M^\dagger Q\,d\mu_t=0\), so almost every \(M\) preserves the support. For finitely many supports choose one common good time and conjugated jump.

On the exterior square of the real space of traceless Hermitian matrices use the norm
\[
 \|z\|_\wedge=\inf_{z=\sum X_i\wedge Y_i}\sum_i\|X_i\|_1\|Y_i\|_1,
\]
where \(\|\cdot\|_1\) is the trace norm. A fixed tensor norm is bounded by a constant times the right side, and conversely by basis expansion. For two unit input differences, if either loses norm the wedge norm is below 1 after one unit. If both are lossless, at a common good time the two pairs of positive and negative supports must consist of the same two lines. The differences are proportional and remain so by linear propagation to the endpoint. No freezing of eigenvectors at that time is needed. Compactness gives a uniform upper bound \(\theta_*<1\) on unit simple wedges. Taking the infimum over decompositions yields contraction on the entire exterior square. Remaining partial intervals are nonexpansive and the source norm is bounded, so geometric summation gives \(\|Z^\wedge_t\|_\wedge\le C_L\) and integrated contribution \(O_L(T)\).

There also exist a fixed integer window length \(m_0\ge1\) and \(0<\Lambda_0\le1/8\) depending only on \(L\). Suppose a terminal self-adjoint contraction pulls back to \(S\) at the window start and the two initial states satisfy
\(\operatorname{Tr}(I-S)\sigma_1+\operatorname{Tr}(I+S)\sigma_2\le2\Lambda_0\).
Then under the constraints \(\operatorname{Tr}F=\operatorname{Tr}SF=0\) on a Hermitian matrix \(F\), its terminal trace norm is at most \(1/16\) of its initial value. Otherwise take length \(j\), threshold \(1/j\) and unit \(F\) with terminal norm above \(1/16\). Select a unit interval with norm loss at most \(1/j\), translate and take a compact limit. Dual propagation preserves sign moments. In the limit the two states are perfectly distinguishable and \(F\) is nonzero and lossless. At a common good time they share the two heads. The pulled-back sign takes values plus and minus one on the states, so its pairing with \(F\) is \(\pm\|F\|_1\ne0\), a contradiction. This is transverse contraction, not contraction of every difference.

### 4.3. New input to the window estimate

Take any two orthogonal initial states. Let \(\sigma_i(t)\) be their actual forward evolutions and put \(Z=(\sigma_1(t)-\sigma_2(t))/2\),
\(\lambda=1-\|Z(2m_0)\|_1,\ p=2n/d\ge2\). We show
\[
 \Gamma=\int_0^{m_0}|K(\sigma_1(t),\sigma_2(t))|dt\le C_L\lambda^{1/p}. \tag{3}
\]
In dimension at least three take any orthogonal projections of ranks \((2,1)\) normalized by their ranks as inputs. After one time unit the sum of the two error probabilities of any binary POVM has a uniform positive lower bound. Otherwise a compact limit gives perfect discrimination. Nondecreasing ranks yield orthogonal invariant supports of ranks **at least** \((2,1)\) at a common good time, contradicting strong uniqueness.

First take small \(\lambda\). Every point of the first window, including its endpoint, has a future unit interval. Pull the sign at \(t+1\) back to \(t\) to obtain \(S\), with test effects \((I\pm S)/2\). Summing with the spectral weights of the current \(Z^\pm\) gives error exactly
\[
 \operatorname{Tr}[(I-S)Z^++(I+S)Z^-]/2
 =(\|Z(t)\|_1-\|Z(t+1)\|_1)/2\le\lambda/2 .
\]
Take the first two weights \(p_1,q\) on one side and the head weight \(r\) on the other. The weighted error is at least a constant times \(\min(q,r)\). Both head weights are at least \((1-\lambda)/(2\dim\mathcal H)\), hence \(q=O_L(\lambda)\). Likewise on the other side; take missing second weights as zero, with no tail in dimension two. Total tail weight on both sides is \(O_L(\lambda)\) and the head weights are \(1/2+O_L(\lambda)\), hence simple with a uniform gap.

In the laboratory frame the ordered eigenvalues are absolutely continuous. For head vector \(v\) the head-weight derivative is \(\langle v,\dot Z v\rangle\) almost everywhere, with no commutator contribution. In the jump term same-sign tail inflow is \(O_L(\lambda)\), opposite-sign inflow is nonpositive, and the self-term and anticommutator combine to \(-p_1\|(L-\langle v,Lv\rangle)v\|^2\). Repeat for \(-Z\). The endpoint weight difference \(O_L(\lambda)\) gives the residual sum of the heads the bound \(\int_0^{m_0}\rho^2\le C_L\lambda\), without differentiating degenerate tail vectors.

Discriminating the states by the current positive and negative sign projections gives total error \(1-\|Z(t)\|_1\le\lambda\). For state \(\tau\) and projection \(P\) split the difference as \((I-P)\tau+P\tau(I-P)\) and apply the Hilbert–Schmidt inequality to \(\sqrt\tau\) to get
\(\|\tau-P\tau P\|_1\le2\sqrt{\operatorname{Tr}(I-P)\tau}\).
After compression, subtracting the other state's misclassified block gives \(2Z^\pm\). Removing the tails leaves the actual states within \(O_L(\sqrt\lambda)\) of the corresponding head projections. By (1), bounded bilinearity and Hölder, \(\Gamma\le C_L(\lambda^{d/(2n)}+\sqrt\lambda)\). This includes zero loss. For large loss use boundedness directly, proving (3).

## 5. Applying the source-free estimate to the actual field

Insert (3) into the window method of P §§5.3–5.5. Summation for real exponents \(p\) is also due to P. We must verify here that the input indeed gives \(p=2n/d\).

### 5.1. Two sign tests

Put \(t_k=km_0,\ \Xi_k=\Xi_{t_k},\ N_k=\|\Xi_k\|_1\) and in this window write \(N=N_k,\ M=N_{k+1}\). For \(N>0\) normalize the positive and negative parts to obtain orthogonal states such that \(\Xi_k=N(\sigma_1-\sigma_2)/2\); at zero take any two orthogonal states. Write their propagation with no additive source as \(\sigma_i(s)=E(s,t_k)\sigma_i\) and set
\[
 D=N(\sigma_1(t_{k+1})-\sigma_2(t_{k+1}))/2,\quad
 J=\int_{t_k}^{t_{k+1}}\alpha_s E(t_{k+1},s)B_s\,ds,\qquad \Xi_{k+1}=D+J.
\]
The new source on every prefix of every window has trace norm at most a fixed \(K_0\ge1\), so \(N_0=0,\ M\le N+K_0\). We assume no bounded decrement. Let \(S^k=\operatorname{sgn}\Xi_{k+1}\) with sign \(+1\) on zero eigenvalues, and \(S_s^k=E(t_{k+1},s)^*S^k\). Only the terminal sign squares to the identity; for its pullback we use only self-adjoint contractivity. Define
\[
\begin{aligned}
 l_k&=N-\operatorname{Tr}S^kD,& I_k&=\operatorname{Tr}S^kJ,\\
 l'_k&=N-\operatorname{Tr}S^{k+1}_{t_k}\Xi_k,& I'_k&=\operatorname{Tr}S^{k+1}_{t_{k+1}}J,\\
 r_k&=N-\|E(t_{k+2},t_k)\Xi_k\|_1,&
 u_k&=l_k+l_{k+1}+|I_k|+|I'_k|.
\end{aligned}
\]
By duality and substitution of \(D=\Xi_{k+1}-J\),
\[
 0\le l_k\le2N,\quad M=N-l_k+I_k,\quad
 0\le r_k\le l'_k=N-M+l_{k+1}+I'_k\le u_k.                 \tag{4}
\]
Let \(\Gamma_k\) denote the left side of (3) for this window. Only when \(N>0\) use \(\lambda=r_k/N\) to get \(\Gamma_k\le C(u_k/N)^{1/p}\); for ratios above one use boundedness directly.

At the window start take a best real linear approximation with error
\(\phi_k=\|\rho_{t_k}-a_1\sigma_1-a_2\sigma_2\|_1\le1\). Orthogonality gives \(|a_1|+|a_2|\le2\). After propagation the remainder still has trace norm at most \(\phi_k\). Also \(\Xi_s=N(\sigma_1(s)-\sigma_2(s))/2+O_1(1)\), where subscript 1 denotes trace norm. Antisymmetry gives
\[
 \int_{t_k}^{t_{k+1}} |K(\rho_s,\Xi_s)|\,ds\le C(1+N\phi_k+N\Gamma_k). \tag{5}
\]
For \(N>0\) take \(S=S_s^k,S_s^{k+1}\) respectively and write \(\ell=l_k,l'_k\). Then
\(\operatorname{Tr}[(I-S)\sigma_1(s)+(I+S)\sigma_2(s)]=2\ell/N\).
From \((I\mp S)^2\le2(I\mp S)\), applying the Hilbert–Schmidt inequality to \((S\mp I)\sqrt{\sigma_i(s)}\) and \(L\sqrt{\sigma_i(s)}\) gives
\(|\operatorname{Tr}(S\mp I)L\sigma_i(s)|\le2\|L\|\sqrt{\ell/N}\).
Put \(f_i=f(\sigma_i(s))\). Since \(\alpha_s\zeta_s=\overline{f(\rho_s)}\),
\[
 \alpha_s\operatorname{Tr}SB_s
 =\operatorname{Im}\big(\overline{f(\rho_s)}\operatorname{Tr}SL\rho_s\big)
 =2a_1a_2\operatorname{Im}(\bar f_2 f_1)+O(\phi_k+\sqrt{\ell/N}).
\]
Hence
\[
 N(|I_k|+|I'_k|)\le C(\sqrt{Nu_k}+N\phi_k+N\Gamma_k).        \tag{6}
\]
When \(N=0\) both sides of (6) vanish, but (5) retains its constant and the next window need not vanish.

### 5.2. Changing spectral branches

Put \(\Lambda_k=l_k/N,\ b_k=\min(1,1/N)\), setting both quantities to 1 at zero. We prove
\[
 \phi_{k+1}\le\phi_k/4+C\sqrt{\Lambda_k}+Cb_k.                \tag{7}
\]
If \(N\le1\) or \(\Lambda_k\ge\Lambda_0\) use the crude bound 1. Otherwise \(M>0\) (if it vanished then \(S^k=I,\ l_k=N\)). Write \(S_0=S^k_{t_k}\) and \(s_i=\operatorname{Tr}S_0\sigma_i\), so \(s_1\ge3/4,\ s_2\le-3/4\). Let \(F\) be the initial remainder and solve
\[
 c_1+c_2=\operatorname{Tr}F,\qquad s_1c_1+s_2c_2=\operatorname{Tr}S_0F .
\]
We have \(|c_i|\le4\phi_k/3\) for each coefficient. From \(F\) subtract \(c_1\sigma_1+c_2\sigma_2\) to obtain a traceless remainder with zero sign moment and norm at most \(4\phi_k\). By §4.2 the terminal distance to the real span of the propagated states is at most \(\phi_k/4\) with bounded coefficients.

Take the full projections \(D_\pm=(I\pm S^k)/2\), not just the two heads. The propagated states have total error \(\Lambda_k\) in this test. By the compression estimate of §4.3,
\[
 M\sigma_1^{k+1}=2D_+\Xi_{k+1}D_+
 =N\sigma_1(t_{k+1})+O_1(N\sqrt{\Lambda_k}+1),
\]
where the left side is the new window's positive spectral branch times its scale. Similarly for the negative branch using \(-\Xi_{k+1}\). First take traces to control \(|M-N|\), then change the scale on the left to \(N\) and divide by \(N\) to get (7). After iteration use only \(N_k\le N_i+K_0(k-i)\) and \(\Lambda_i\le2,\ N_i b_i\le1\) to obtain
\[
 N_k\phi_k\le C+C\sum_{i<k}4^{-(k-1-i)}(\sqrt{N_i l_i}+1+k-i).
\]
Bound the initial term using \(K_0 k4^{-k}\). By geometric summation and completing squares, for any \(\epsilon>0\),
\(\sum_{k<j}N_k\phi_k\le\epsilon\sum_{k<j}N_k l_k+C_\epsilon j\).

### 5.3. Prefix energy and the actual final time

Put \(\theta=(p-2)/(p-1)\) and \(D_j^*=\sum_{k<j}(1+N_k^\theta)\), and when \(p=2\) define \(D_j^*=2j\) directly. For each prefix take
\[
 X=\sum_{k<j}N_k l_k+2N_j^2,\quad U=\sum_{k<j}N_k u_k,\quad
 Y=\sum_{k<j}N_k(|I_k|+|I'_k|+\Gamma_k).
\]
At nonzero scale \(N\Gamma_k\le C N^{1-2/p}(Nu_k)^{1/p}\). The conjugate Young exponents \(p,p/(p-1)\) turn the first factor into \(N^\theta\), a constant at \(p=2\). Combining (6), completion of squares for the square root and the sum from (7) gives
\[
 Y\le\epsilon(U+X)+C_\epsilon D_j^* .                           \tag{8}
\]
When \(l_k\le N\), \((N-l_k)^2\le N^2-Nl_k\); otherwise \(M\le K_0\) and \(l_k\le2N\). Expanding (4) gives
\[
 Nl_k+2M^2\le2N^2+4N|I_k|+2K_0^2,\qquad X\le4Y+2K_0^2j .
\]
Also \(Nl_{k+1}\le(M+l_k+K_0)l_{k+1}\le Nl_k+3Ml_{k+1}+K_0^2/2\) by completing squares twice and using \(l_i^2\le2N_i l_i\). The shifted terminal term \(N_j l_j\le2N_j^2\) has been retained, so \(U\le5X+Y+K_0^2j/2\). Fix these coefficients before choosing small \(\epsilon\) in (8), giving \(X+U+Y\le C D_j^*\).

Let \(M_*=\max_{k\le j}N_k\). Apply the same estimate to the prefix first attaining the peak. If \(M_*\ge1\) then \(M_*^{2-\theta}\le Cj\); otherwise the bound is directly linear. Hence
\[
 D_j^*=O(j^{2/(2-\theta)})=O(j^{2-2/p})=O(j^{2-d/n}).
\]
For \(T\ge m_0\) put \(j=\lceil T/m_0\rceil\) and extend the drive by zero through \((j+1)m_0\) to define the last window's second test. Pad only the nonnegative integral in (5) through \(jm_0\), without using success at the padded time or assuming QFI monotonicity. For short times the bounded kernel gives \(O_L(T+T^2)\) directly. Combining the exterior-square term, flux and joint projection inequality at the actual \(T\) proves the upper bound.

## 6. Common drive and equal-weight lower bound

### 6.1. Phase control on each branch

First let \(d<n\) and take the two branches of (2). Write \(P_*=vv^\dagger+uu^\dagger,\ Q_*=I-P_*\). Set \(H\) to zero on both diagonal blocks and prescribe the two columns of the same cross block by
\[
 Q_*Hs=iQ_*(L^\dagger L/2-\bar\gamma L)s,\quad
 (s,\gamma)=(v,\alpha),(u,\beta),
\]
taking the opposite block to be its adjoint. This gives a uniformly bounded constant Hermitian drive without prescribing two potentially incompatible matrix entries between the heads.

Let \(V_T\) denote the joint isometry for vacuum input and \(|\gamma\rangle\) the normalized coherent state of constant amplitude on the interval. Pairing the record expansion of §4.1 with this coherent state inserts \(\bar\gamma L\) at each emission and contributes a factor \(e^{-T|\gamma|^2/2}\). Dyson summation gives
\[
 (I\otimes\langle\gamma|)V_T=e^{TK_\gamma},\quad
 K_\gamma=-iH-L^\dagger L/2+\bar\gamma L-|\gamma|^2 I/2,\quad
 K_\gamma+K_\gamma^\dagger=-(L-\gamma)^\dagger(L-\gamma).
\]
For each branch separately write the blocks on \(\mathbb Cs\oplus s^\perp\) as \(\left(\begin{smallmatrix}a_*&b_*\\c_*&D_*\end{smallmatrix}\right)\).
The actual quotient gives \(a_*=-\|(L-\gamma)s\|^2/2=O(t^{2n})\). The \(Q_*\) component of the first column vanishes. On the other head \(s'\) we have \(\langle Ls',Ls\rangle=O(t^n)\) and \(\langle s',Ls\rangle=O(t^n)\) because the two branches are orthogonal with residuals \(O(t^n)\) each. Thus \(c_*=O(t^n)\) and by the Hermitian-part identity \(b_*=O(t^n)\).

For \(w\perp s\) we have \(\|(L-\gamma)w\|\ge c_0\|w\|\) uniformly; otherwise a limit gives a unit eigenvector of the same eigenvalue orthogonal to this head, contradicting geometric simplicity. Thus \(-\operatorname{Re}\langle w,D_*w\rangle\ge c_0^2\|w\|^2/2\) and the inverse norm is at most \(2/c_0^2\). Take \(w'=-D_*^{-1}c_*\) for estimation only, without changing the initial state. Then \(K_\gamma(s+w')=O(t^{2n})\) and integration of the contraction semigroup gives
\[
 \|e^{TK_\gamma}s-s\|\le2\|w'\|+T\|K_\gamma(s+w')\|
 \le C(t^n+Tt^{2n}).
\]
The squared distance of two unit vectors is two minus twice the real part of their inner product, so branch by branch
\[
 \|V_Ts-s\otimes|\gamma\rangle\|\le C\sqrt{t^n+Tt^{2n}}.        \tag{9}
\]
There is no freedom to rephase the branches separately.

### 6.2. Equal weights, angular distance and photon count

Take \(t=\kappa T^{-1/(2n)}\). Both emitters are prepared and finally projected onto the same fixed state \(x=(h_0+g_0)/\sqrt2\). The actual unnormalized optical vector in one arm is \(z_x=(\langle x|\otimes I)V_Tx\). Replacing the initial and final states by \(y=(v+u)/\sqrt2\) costs \(\|x-y\|=O(t)\) each time. Then (9) gives
\[
 \|z_x-\chi\|\le C(t+\sqrt{t^n+Tt^{2n}}),\qquad
 \chi=(|\alpha\rangle+|\beta\rangle)/2 .
\]
Since the amplitude separation stays bounded away from zero, \(\|\chi\|^2\to1/2\). Both norms are at most 1. The two-arm vector error \(e=\|z_x^{\otimes2}-\chi^{\otimes2}\|\le2\|z_x-\chi\|\) satisfies, for fixed \(\kappa\), \(\limsup e\le C\kappa^n\).

Choose the small-angle branch \(\sin\varphi=\pi/(2Th)\). Then \(Th\to\infty,\ T\varphi^2=O_\kappa(T^{d/n-1})\to0\). Let \(R_\varphi=e^{-i\varphi G}\) act on amplitude pairs by the real rotation \(r_\varphi\). For coherent amplitude pairs \(a',b'\in\mathbb C^2\) the rotated inner product is
\[
 \exp\{T[-(\|a'\|^2+\|b'\|^2)/2+\langle a',r_\varphi b'\rangle]\}.
\]
The four amplitude pairs have minimum separation bounded below by \(\rho_*>0\) and rotation displacement \(O(\varphi)\). Thus each of the twelve differently labeled terms has modulus at most \(e^{-T\rho_*^2/8}\). The two mixed same-label terms have phases \(\pm2Th\sin\varphi=\pm\pi\) up to order. Writing \(X_\gamma=e^{-T|\gamma|^2(1-\cos\varphi)}\to1\), the four terms sum to \((X_\alpha-X_\beta)^2/16\to0\).

Let \(P_\chi=\|\chi^{\otimes2}\|^2\to1/4\). First fix sufficiently small \(\kappa\), then take \(T\) large so that single-arm success \(\|z_x\|^2\ge0.4\), \(e\le P_\chi/16\) and the ideal rotated overlap has modulus at most \(P_\chi/4\). Errors in the inner product and squared norm are each at most \(2e\). Thus joint success \(P=\|z_x\|^4\ge0.16\) and the normalized overlap has modulus at most \((1/4+2/16)/(1-2/16)=3/7<1/2\). Rank-one projection gives pure conditional light. The pure-state angle is bounded by the unitary orbit length \(|\varphi|\sqrt{\operatorname{Var}G}\), so
\[
 F_Q(0)\ge4\pi^2/(9\varphi^2)=\Omega_L(T^{2-d/n}).
\]
This equal-weight argument is stated only for \(0<p_0\le0.16\). It does not directly infer an error in unbounded variance from a vector error.

Take \(\delta>0\) less than half the squared modulus of each nonzero limiting eigenvalue. The projection onto single-arm photon number \(>\delta T\) retains probability \(1-o(1)\) on a bright branch (Poisson mean and variance both \(T|\gamma|^2\)), and by Markov only \(o(1)\) on a branch with dark limit. With two bright branches the original overlap is exponentially small and the discarded norms vanish, so the truncated cross term is \(o(1)\). The ideal truncated norm is at least \(1/2-o(1)\). The above error can be made small enough in advance, leaving positive mass after normalization of the actual light. The upper mean bound follows from commutation of projection with photon number, flux and the success guarantee, hence the mean is \(\Theta(T)\).

For \(d=n\) take any nondark head \(s\) and its eigenvalue \(\gamma\). Use the same single-column drive with \(P_*=ss^\dagger\) to get \(K_\gamma s=0\). Thus the joint state is exactly \(s\otimes|\gamma\rangle\). Using the same head initially and finally gives joint success 1, mean \(T|\gamma|^2\) and rotated overlap \(e^{-2T|\gamma|^2(1-\cos\varphi)}\) for two coherent copies, hence \(F_Q=8T|\gamma|^2\).

## 7. Reweighted corollary: one prescribed joint success threshold at a time

Consider only common-phase \(d<n\). First prescribe \(0<p_0<1\), then take \(B=(1-p_0)/8,\ A=1-B\). Label the bright branch with nonzero limiting amplitude first, interchanging the labels of both heads, vectors and amplitudes together if needed, without changing the chain criterion or drive. For both devices use the following notation for the common fixed boundary state and its comparison vector:
\[
 x=\sqrt A\,h_0+\sqrt B\,g_0,\qquad y=\sqrt A\,v+\sqrt B\,u
\]
Only \(x\) is the physical boundary state; \(y\) is used for estimation. Substitute once each at the initial and final ends, then apply (9) separately to \(v,u\). The final inner products \(\langle y,v\rangle=\sqrt A,\ \langle y,u\rangle=\sqrt B\) supply another square root each. Thus
\[
 \chi=A|\alpha\rangle+B|\beta\rangle,\quad
 \|z_x-\chi\|\le2\|x-y\|+C(\sqrt A+\sqrt B)\sqrt{t^n+Tt^{2n}} .
\]
We do not infer branchwise errors from an error in the equal-weight sum. Both norms remain at most 1, and for fixed \(\kappa\) we have \(\limsup e\le C'\kappa^n\), not convergence to zero.

Write \(s=A^2+B^2,\ \Delta=4A^2B^2>0\). Then \(s^2\ge1-4B>p_0\). With the same angle as in §6.2, \(P_\chi\to s^2\) and the twelve off-label terms remain exponentially small. The four same-label terms are respectively
\(A^4X_\alpha^2,-A^2B^2X_\alpha X_\beta,-A^2B^2X_\alpha X_\beta,B^4X_\beta^2\),
with sum tending to \((A^2-B^2)^2=s^2-\Delta\). A positive gap suffices; full cancellation is unnecessary.

Put \(\eta=\min\{(s^2-p_0)/4,\Delta/8\}\). First choose \(\kappa>0\) so the limsup of the two-arm vector error is strictly below \(\eta/4\) and that of the single-arm error below \((A-B)/4\). Then take \(T\) large so the actual two-arm error is below \(\eta/4\), both ideal scalar deviations are below \(\eta/2\) and the single-arm error is below \((A-B)/3\). Then \(P>s^2-\eta>p_0\) and
\[
 \frac{|\langle z_x^{\otimes2},R_\varphi z_x^{\otimes2}\rangle|}{P}
 \le\frac{s^2-\Delta+\eta}{s^2-\eta}\le1-\Delta/2 .
\]
The denominator is the joint probability \(P\), not \(\sqrt P\). Angular distance gives
\(F_Q\ge4\arccos(1-\Delta/2)^2/\varphi^2=\Omega_{L,p_0}(T^{2-d/n})\).
Take \(0<\delta<\lim|\alpha|^2\). After the high-photon-number projection the ideal norm is at least \(A(1-o(1))-B\), remaining uniformly positive after subtracting the single-arm error. Normalization does not decrease it. The flux upper bound is as before, so the conditional mean is \(\Theta_{L,p_0}(T)\). This reweights the method of P, Theorem 3; it is not a new interference mechanism. Constants and onset times are not uniform as \(p_0\uparrow1\), the endpoint 1 is excluded, and one state need not work for all thresholds.

## 8. Comparison at each fixed chain length and limits of the result

For each fixed integer \(k\ge2\), P, Theorem 3, takes dimension \(2k\) with eigenvalues \(0,1\) each having a single chain of length \(k\). Each chain is internally orthonormal, with only \(C_{10}=C_{01}=1/2\) across chains. The Gram matrix has two order-two blocks of spectrum \(1\pm1/2\) and is otherwise the identity. By §2 only the heads form an orthogonal invariant pair, with no (N). Putting the dark head first gives \(d=1,\ p=2k\), invariant under relabeling. P uses trial roots \(i\varepsilon,1+i\varepsilon\) and actual area at least \(3\varepsilon/4\). Column compatibility in its (3.3) follows for \(k=2\) by cancellation of two terms and zero residual inner product, and for \(k\ge3\) by all three terms vanishing individually. Section 6 assumes no such compatibility.

P already gives an unprojected joint lower bound and, for sufficiently large \(T\), the projected optical lower bound \((4/\pi^2)(2^{15}T)^{-1/k}T^2\), the latter with success at least 0.4 per arm and mean at least \(c_kT\). Here we supply the upper bound \(O_{L_k}((T+T^{2-1/k})/p_0)\) for arbitrary allowed drives. For \(0<p_0\le0.16\) this matches the projected **exponent**, not the prefactor, at each fixed chain length. Section 7 separately extends matching to each fixed positive threshold \(p_0<1\). There is no uniformity across \(k\), nor do we treat an unfiltered joint lower bound as an optical lower bound after partial trace.

[Problem PC-6934](https://openrsi.foundation/openrsi-physics/commons/p/PC-006934/). For the physical normalization see Abbasgholinejad et al., [2504.05111v2](https://arxiv.org/abs/2504.05111v2), p. 3, (3) and (7); p. 4, (8); p. 5, (12a,b). Equation (17) is only an example. The all-drive contraction criterion of Wolff et al., [2602.16067v2](https://arxiv.org/abs/2602.16067v2), Corollary 23, excludes the case of orthogonal eigenvectors; it does not rule out transverse contraction here.

P is Y. Sultan Abylkairov, [PCR-8861](https://openrsi.foundation/openrsi-physics/commons/r/PCR-8861/), [fixed proof](https://github.com/sultan11th/physics-commons-research/blob/b2efb504c09fd3a5c2dc1cd4ef0b2716fb252276/pc-6934/proof.md). Sections 0, 2, 3, 5 and 6 already give the vacuum reduction, quadratic criterion and subquadratic power gap, coherent-branch angular distance, relaxation and transverse contraction, exterior square and real-\(p\) energy conversion (especially fixed lines 556, 590–596, 632 and 712–715). Testing a third direction also has precedent; the spectral-window interface is not claimed as the first discrimination method. The rank-one, no-orthogonal-pair or phase-Hermitian, and at-most-three-dimensional results already covered by Theorems 1, 4 and 5 are not counted as contributions. The orthogonal direct sum of an invertible bright block and a dark line in Theorem 6 is outside strong uniqueness when the bright block has dimension at least two.

The contributions to check here are the truncated Gram order constrained by the shorter chain, the actual quotients and complementary-block correction for a common drive, and the resulting sharp exponent for this fixed family. With multiple orthogonal support pairs the lossless differences in §4.2 need not be proportional. Part II separately treats a dark line orthogonal to a bright plane. We claim no classification for arbitrary \(L\), worldwide priority or complete formalization.
