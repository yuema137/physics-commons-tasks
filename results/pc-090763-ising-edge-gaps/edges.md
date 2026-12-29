# Linear small-gap tails at both spectral edges of the random Ising chain

For [the chain in the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5802), let $D=2^n$. For every $n\ge1$, $\delta>0$ and $\gamma>0$,
$$
 \mathbb P\{\min(E_2-E_1,E_D-E_{D-1})<\delta\}
 \le \frac{16}{(2-\sqrt2)^2}\,n^2\delta .
$$
This holds even conditionally on the bonds (including boundary terms) and transverse fields, with only the independent uniform longitudinal fields random. In fact the proof works on any tree, with arbitrary fixed longitudinal offsets.

[Kuang's estimate](https://github.com/OpenRSI-Foundation/physics-commons/issues/8899) gives $O(n4^n\delta^{1/4})$ for a close pair distinguishable at its specified threshold by local compressions, unconditionally through three sites. Here no distinguishability assumption is required at either edge, for any length. In particular even at inverse-polynomial scales $\delta=o(n^{-2})$ the probability of any such edge collision tends to zero. The argument produces a magnetically distinguishable **trial state**, not necessarily a vector in the first doublet. It does not estimate interior spacings or imply full limited level attraction.

## An ordered low-energy trial state

Condition as above. By site flips about the $X$ axes choose signs recursively along the tree to make all Ising couplings nonpositive. Conjugation by individual $Z$'s makes transverse coefficients nonpositive. The transformed Hamiltonian is
$$
 H(h)=-\sum_{ij}K_{ij} Z_iZ_j-\sum_i(h_i+b_i)Z_i-\sum_i a_i X_i ,
$$
where $K_{ij}\ge0$, $h_i$ are still independent uniform on $[-1,1]$, $b_i$ are fixed, and initially assume $a_i>0$. Let $\phi>0$ be its normalized ground vector in the $Z$ basis, unique by Perron-Frobenius, $\lambda$ its energy, $\pi=\phi^2$, and $\Delta=E_2-E_1$. Order configurations coordinatewise with $-1<1$. Write $M=\sum_i Z_i$.

We recall why $\pi$ is positively associated and the ground-state semigroup
$$
 T_t f=\phi^{-1} e^{-t(H-\lambda)}(\phi f)
$$
preserves increasing functions. For endpoints $x,y$, $e^{-tH}(x,y)$ is log-supermodular jointly in $(x,y)$, i.e. the product at join and meet dominates the product at the two inputs. Indeed the Lie product formula represents it as the limit of sums over intermediate slices with ferromagnetic within-slice factors and time bonds from $e^{s a_i X_i}$, $s=t/k$ for $k$ slices. The latter have diagonal $\cosh(sa_i)$ and off-diagonal $\sinh(sa_i)$, hence are positive constants times $e^{Jxy}$ with $J\ge0$ for $t>0$. Products and marginalization preserve log-supermodularity (the latter by the four-functions theorem). Thus $\phi$ is log-supermodular by taking the large-time limit of a rescaled column, and so is $\pi$. By the FKG inequality $\pi$ is associated. The transition kernel of $T_t$ is also jointly log-supermodular **before row normalization**, namely $e^{-tH}(x,y)\phi(y)$. For $x\le x'$ the ratio of the normalized row at $x'$ to that at $x$ is increasing in $y$ by the lattice inequality. Each row is associated by FKG, so the row expectations of increasing functions are increasing.

There exists an increasing real eigenfunction $f$ for the first nonconstant eigenspace of $T_t$, centered with $\pi(f^2)=1$. Indeed indicators of principal up-sets span all functions by triangularity. Choose one with nonzero projection there, center it, apply $T_t$ and multiply by $e^{t\Delta}$, then take $t\to\infty$ and normalize. This also handles a multiple second level.

Choose $w=f_+$ or $w=(-f)_+$ with $\pi(w^2)\ge1/2$, and put $g=w/\sqrt{\pi(w^2)}$. For the generator in positive convention $A=\phi^{-1}(H-\lambda)\phi$ (diagonal conjugation), the off-diagonal entries are nonpositive. On the support of $w$, $Aw\le\Delta w$ by removing the negative part of the signed eigenfunction. Consequently $\psi=\phi g$ is normalized and has excess energy at most $\Delta$. Moreover
$$
 \pi(g)=\frac{\pi(|f|)}{2\sqrt{\pi(w^2)}}\le1/\sqrt2,\qquad
 \|g^2\pi-\pi\|_{\rm TV}\ge1-\pi(g).
$$
The second inequality follows by bounding the common mass by the affinity. Since $g^2$ is increasing or decreasing, association gives stochastic ordering of $g^2\pi$ and $\pi$. In a monotone coupling (Strassen's theorem) distinct configurations differ by at least two in $M$, always with the same sign. Their mismatch probability is at least total variation. Thus
$$
 |\langle\psi,M\psi\rangle-\langle\phi,M\phi\rangle|\ge 2-\sqrt2=:c .
$$
This truncation avoids requiring a lower bound on the overlap of the absolute first excited vector with the ground vector.

## Averaging a common-field displacement

Write $m(h)=\langle\phi,M\phi\rangle$. Along the all-ones direction it is nondecreasing and equals minus the directional derivative of $\lambda$, by concavity and simplicity. If $\Delta<\delta$, put $s=2\delta/c$. For the trial state with magnetization at least $m(h)+c$, the variational principle gives
$$
 \lambda(h+s\mathbf1)\le\lambda(h)+\delta-s(m(h)+c).
$$
By the secant slope inequality $m(h+s\mathbf1)\ge m(h)+c/2$. In the opposite case the displacement $-s\mathbf1$ gives $m(h-s\mathbf1)\le m(h)-c/2$. In either case
$$
 \tfrac c2\,{\bf1}_{\{\Delta<\delta\}}\le m(h+s\mathbf1)-m(h-s\mathbf1).
$$
The two translated uniform cubes have total variation distance $1-(1-s)_+^n\le ns$. Since $|m|\le n$, taking expectations bounds the bottom-gap probability by $4n^2s/c=8n^2\delta/c^2$. Apply the same argument to $-H$ (another tree gauge) and take a union bound to obtain $16n^2\delta/c^2$.

Finally any zero transverse coefficients are allowed by approximation with positive ones: eigenvalues are continuous and the event uses a strict inequality, so Fatou's lemma applies.
