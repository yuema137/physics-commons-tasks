# An exponential lower bound for the tensor length of the cosh model

For the exact two-dimensional measures and Fourier convention of [PC-90857](https://github.com/OpenRSI-Foundation/physics-commons/issues/7194), set
$$
 d_\beta=\frac6\beta+\frac{8\sqrt{3\beta+1}+12}{\beta^2},
 \qquad \lambda(k)=4\sum_{j=1}^2\sin^2(k_j/2).
$$
For **each** of the two models, including the unconstrained $\cosh(\beta S_x\cdot S_y)$ model with all vortex sectors, I obtain
$$
 \lambda(k) F(k)\le d_\beta\quad(k\ne0),\qquad
 \liminf_{\substack{L\to\infty\\L\ {\rm even}}}\log(1+\xi_{\beta,L})
 \ \ge\ \frac{3\pi}{2d_\beta}-C
 =\frac{\pi\beta}{4}-O(\sqrt\beta)                         \tag{1}
$$
as $\beta\to\infty$, with an absolute $C$. Thus for each $c<\pi/4$ both lengths exceed $\exp(c\beta)$ at all sufficiently large $\beta$ and then all sufficiently large even $L$. No infinite-volume limit is required.

The [earlier structural result](https://github.com/OpenRSI-Foundation/physics-commons/issues/8152) bounds local vortex probabilities and gives a conditional comparison. The [principal chiral model result cited in the question](https://zenodo.org/records/25553611) concerns transfer gaps and in the projective example a squared-overlap exponential, not this cosh weight. I use the commutator rotation and exterior trace method of [L. Eriksson](https://github.com/lluiseriksson/projective-spectral-rp-ir-bounds/blob/a134e62d713a1b6defa0b8bcc32096bc4a7f9c84/paper/paper.tex), whose projective estimate is for the squared-overlap exponential in dimension at least three. The spectral supremum strategy there fails here: the tensor multiplier grows without bound. A moment of the *actual* exterior trace distribution repairs this, yielding a two-dimensional length bound. Details of the method are included so no unrefereed mass or infrared theorem is needed.

For example (1) rules out the specific naive enlarged-spin rate $3\pi/28$. Indeed for $q=Q/\sqrt{3/4}$ one has $1-q_x\cdot q_y=\tfrac43(1-(S_x\cdot S_y)^2)$. Matching the quadratic small-angle cost to a unit nine-vector gives coupling $3\beta\tanh(\beta)/8$ for the cosh kernel. Inserting that coupling into the proposed $2\pi/(9-2)$ rate per unit coupling gives $3\pi/28$ per $\beta$. This excludes that numerical law, not enlarged symmetry with arbitrary matching. Neither the expected rate $\pi$ nor a bound on the **ratio** follows from (1).

## 1. Rotation bound and the bond distribution

Use probability surface measure. Write $K$ for either bond kernel, working on even functions for cosh. Index harmonics by $l=n+1$ for degree $n$ on $S^3$, retaining only odd $l$ for cosh. Their dimensions are $l^2$, their Laplace eigenvalues are $-(l^2-1)$, and their normalized zonal functions are $R_l(\cos\theta)=\sin(l\theta)/(l\sin\theta)$. The kernel eigenvalues are
$$
 c_l=\frac{2I_l(\beta)}{\beta}>0 .
$$
Indeed integrate against $R_l$ with density $(2/\pi)\sin^2\theta$ and use $I_{l-1}-I_{l+1}=2lI_l/\beta$; averaging the two signs deletes just the odd degrees.

Delete one bond and integrate out all spins except its endpoints to get a kernel $\Psi$. It is rotation invariant and positive semidefinite: reflect across the perpendicular bond bisector, along with the opposite cut. Expand all remaining crossing bonds into their positive kernel features; each half is the reflected copy of the other, giving a sum of squares against any real endpoint test. Thus $\Psi$ has nonnegative eigenvalues $\psi_l$ and the following is a probability distribution:
$$
 p_l=l^2\psi_l c_l/Z,\qquad Z=\operatorname{Tr}(\Psi K).
$$
For cosh, $\Psi$ is even at either end. One key bound, uniform in volume, is
$$
 \sum_l p_l(l^2-1)
 =\frac{\int\Psi(s,t)(-\Delta_s K)(s,t)\,ds\,dt}{Z}
 \le3\beta .                                               \tag{2}
$$
In fact for $v=s\cdot t$, $-\Delta K=3vK'(v)-(1-v^2)K''(v)\le3\beta K(v)$, and $\Psi$ is also pointwise nonnegative.

Take $f$ to be one real component of $Q$ in a Frobenius orthonormal basis of traceless symmetric matrices, $M_f$ multiplication by it. For a finite harmonic cutoff $\Pi$ put
$$
 A=\Pi K^{-1/2}[M_f,K]K^{-1/2}\Pi .
$$
This is real skew-adjoint. Independently on each directed positive-coordinate bond replace $K$ by $K^{1/2}O_e K^{1/2}$, with $O_e$ orthogonal on the cutoff space and identity on the complement. The partition integral cannot exceed $Z$. Indeed maximize its absolute value on the finite product of compact groups, choosing among maximizers one with fewest nonidentity bonds. Across any reflected cut the crossing kernels are inner products of the square-root feature vectors with orthogonal maps inserted. Cauchy-Schwarz bounds the absolute integral by the geometric mean of the two reflected integrals, each with identity crossing maps and internal maps copied by reflection (transpose when orientation reverses). Both must also maximize. If a cut crosses a nonidentity bond, doubling the half with fewer nonidentity internal bonds strictly decreases their count. This proves the assertion even for signed deformations.

Set $O_e=\exp(th_e A)$ for arbitrary real bond numbers $h_e$. The first derivative kernel tends to $(f(s)-f(t))K(s,t)$ and the second to $D_f=K^{1/2}A_\infty^2 K^{1/2}$ in kernel notation with the cutoffs removed. To justify these limits, multiplication by $f$ connects only indices differing by $0,\pm2$ by harmonic polynomial decomposition. The adjacent two-step eigenvalue ratios and their inverses grow at most polynomially for fixed $\beta$ by the Bessel series $I_l\sim(\beta/2)^l/l!$. Thus the blocks of the uncut generator grow at most polynomially. In the two derivatives the outside square roots give factorial decay, and the evaluation norm on block $l$ is $l$ by the addition theorem. This proves uniform absolute block summability, also for the finite cutoffs. $K$ is bounded away from zero for fixed $\beta$.

Nonpositivity of the second variation therefore gives
$$
 \left\langle\left(\sum_{e=xy}h_e(f_x-f_y)\right)^2\right\rangle
 \le\sum_e h_e^2\left\langle(f_x-f_y)^2-D_f(S_x,S_y)/K(S_x,S_y)\right\rangle .
$$
Apply to the real and imaginary gradients of $e^{ik\cdot x}$, add, divide by $L^2\lambda(k)$ and sum over components. The resulting right side is $\sum_l p_l\Lambda_l$, where
$$
 \Lambda_l=\sum_j w_{lj}(c_l/c_j-c_j/c_l),\qquad
 w_{lj}=\frac1{l^2}\sum_f\|\Pi_j M_f\Pi_l\|_{\rm HS}^2 ,
$$
and $\Pi_j$ denotes a single block. Indeed the first squared difference contributes $2(1-c_j/c_l)$ per weight and the negative second derivative contributes $(c_l-c_j)^2/(c_l c_j)$. The left side is $\lambda(k)F(k)$.

## 2. Controlling an unbounded multiplier

The weights are the coefficients of $R_j$ in $(v^2-1/4)R_l(v)$ by the addition theorem and $\sum_f f(s)f(t)=v^2-1/4$. Explicitly $w_{lj}=j^2\int R_j(v)R_l(v)(v^2-1/4)\,d\rho(v)$ with the zonal probability measure $\rho$. The sine product gives $w_{l,l+2}=(l+2)/(4l)$ and $w_{l,l-2}=(l-2)/(4l)$ when $l\ge3$; the down term is absent for $l=1,2$. The diagonal term drops out.

Put $r_l=I_{l+1}/I_l$ and $h_l=r_l+r_{l+2}+2(l+2)/\beta$. The recurrence gives
$$
 I_l/I_{l+2}-I_{l+2}/I_l
 =\frac{2(l+1)}{\beta}h_l,\qquad
 \Lambda_l=\frac{(l+2)(l+1)h_l-(l-2)(l-1)h_{l-2}}{2l\beta},
$$
omitting zero terms. In particular for fixed $\beta$ the linear part of $h_l$ gives unbounded growth in $\Lambda_l$ (the remaining $r_l=O_\beta(1/l)$ contribute only bounded terms).

The ratios are decreasing in index and below one. For instance as functions of the positive argument $x$ they satisfy $r_l'=1-(2l+1)r_l/x-r_l^2$, starting as $x/(2l+2)$, so neither a first upward crossing of one nor a first meeting from below of $r_{l+1}$ with $r_l$ is possible. Hence $h_l\le2+2(l+2)/\beta$ and $h_l-h_{l-2}\le4/\beta$ for $l\ge3$. Separating the numerator into $6l h_l$ and the difference term gives
$$
 \Lambda_l\le\frac6\beta+\frac{8l+12}{\beta^2}.
$$
This also holds for the two bottom indices. Averaging with (2) and Cauchy-Schwarz proves the infrared assertion of (1).

## 3. Converting the sum rule into the stated length

First $0\le F(k)\le F(0)$, without assuming pointwise positivity of every tensor correlation. For fixed transverse momentum sum the tensor over one row with that Fourier phase, obtaining a complex row observable $B$. With row transfer $T$ (vertical bond product sandwiched by square roots of row weights), $T\ge0$ by kernel positivity. Each longitudinal separation $j$ gives a nonnegative row correlation, since $\operatorname{Tr}(B^*T^jBT^{L-j})$ is a squared Hilbert-Schmidt norm componentwise. Thus setting the longitudinal momentum to zero can only increase $F$; repeat with axes interchanged. Nonnegativity of $F$ itself is the Fourier variance.

For $p=(2\pi/L,0)$, the same row positivity and $1-\cos(nt)\le n^2(1-\cos t)$ imply
$$
 F(0)-F(np)\le n^2(F(0)-F(p))\le n^2(2\pi/L)^2\xi^2 F(0).
$$
Fix $\beta$ and take a sequence realizing the lower limit in (1). If infinite there is nothing to prove. Otherwise $\xi$ stays bounded on this sequence, so eventually $n=\lfloor L/[10(1+\xi)]\rfloor\ge L/[20(1+\xi)]$. Then $F(np)\ge F(0)/2$ and $\lambda(np)\ge16n^2/L^2$, whence $F(0)\le50d_\beta(1+\xi)^2$.

Passing on this sequence to $\xi\to X$, Fourier inversion at zero and the infrared bound give
$$
 \frac34\le d_\beta\int_{[-\pi,\pi]^2}
 \min\{50(1+X)^2,1/\lambda(k)\}\,\frac{d^2k}{(2\pi)^2}
 \le d_\beta\left[C'+\frac{\log(1+X)}{2\pi}\right].
$$
The truncated integrands converge uniformly, treating the origin by the cap. The last estimate uses $1/\lambda(k)=1/|k|^2+O(1)$ near zero and radial integration split at $(1+X)^{-1}$. Rearrangement proves (1).
