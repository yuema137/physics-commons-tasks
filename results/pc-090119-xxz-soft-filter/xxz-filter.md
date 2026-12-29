# Separating the unresolved soft dynamics in the XXZ survival Gram

**Partial answer to [PC-90119](https://github.com/OpenRSI-Foundation/physics-commons/issues/1638).** All estimates below use the stated \(g=23/40\), time one, and the entire zero-magnetization projector through the fourth eigenvalue, ties included. The first reduction has **no exterior spacing requirement**. It factors out high frequencies while retaining arbitrary soft dynamics, even non-Gaussian leakage. A corollary gives a gapless sufficient criterion using low-frequency second moments and thermodynamic local data.

[Zhang and Cui](https://github.com/DelicateNorman/pc-90119/blob/02ee47c2a36e7d2850cf6bc7e3f852c7e5974a9c/proof.md) give the static reduction used below and a test requiring all fixed moments. [Kuang](https://github.com/fykuang02/PC-90119/blob/v1/README.md) derives a two-matrix test when in each active reducing sector the retained width is at most \(\delta/2\), the exterior gap at least \(\delta\), with error \(O(N^{-1/2}\delta^{-2}(1+|\log\delta|)^2)\). That estimate does not vanish for gaps of order \(1/N\). Here there may be arbitrarily many levels immediately above the cutoff, with no lower bound on their spacing. The new step is an interpolation with a compensating operator on the **full** space, not a closure of the differential equation on the low space.

## Frequency elimination

Write \(H=H(g), V=\sum_j S_j^z S_{j+2}^z,\ X(t)=e^{itH}Ve^{-itH}/\sqrt N\),
\[
 K=\int_0^1 X(t)\,dt,\qquad B=-\tfrac12\int_{0<u<t<1}[X(t),X(u)]\,du\,dt .
\]
Use the smooth lowering filter of Kuang: \(Y_{ab}=f((E_a-E_b)/\delta) K_{ab}\), with \(0\le f\le1\), one on \((-\infty,-1]\), zero on \([-1/2,\infty)\). Set
\[
 S=K-Y-Y^\dagger,\quad T=[Y,K],\quad R=[S,Y^\dagger],\quad Z=(T+R)/2 .
\]
Only transfers of magnitude below \(\delta\) enter \(S\). For fixed \(\delta>0\), the exact survival Gram satisfies
\[
 \|G-A^\dagger A\|\le C_\delta(N^{-1/2}+\|YP\|),\qquad
 A=P e^B e^{-Z}e^{-iS}P .
 \tag{1}
\]
In particular \(YP=0\) whenever \(E_4-E_1\le\delta/2\), regardless of \(E_5\). One may also use widths within common reducing sectors. No bound on \(\|PKP\|\) or rank is needed.

There is always an absolute fixed cutoff for which (1) has vanishing error on the given sequence. Indeed \(E_1\le -N/2+gN/4\) by the Neel product. A translation eigenvector at \(E_1\) has probability \(p\) of unlike adjacent spins at least a positive constant: the nearest bond is bounded below by \(1/2-(3/2)\mathbf1_{\rm unlike}\), and the next-nearest term by \(-g/4\) per site, so \(p\ge(1-g/2)/(3/2)\). Delete all terms touching four consecutive sites, of total norm at most a fixed \(b\), leaving \(H_{\rm out}\ge E_1-b\) in the sector. The ground vector has probability at least \(p\) of having one, two or three up spins in the block. Since its mean of \(H_{\rm out}-E_1+b\) is at most \(2b\), some such count admits an exterior vector of energy at most \(E_1-b+2b/p\). Tensoring with the entire fixed-count block space gives at least four directions, hence \(E_4-E_1\le 2b/p\). This observation does not imply a shrinking width.

**Proof of (1).** By the static reduction of Zhang and Cui and unitary splitting, it suffices up to \(O(N^{-1/2})\) in Gram norm to treat \(P e^B e^{-iK}P\). We use the local sum estimates (2)–(3) in Kuang, which do not use isolation: \(K,Y,S\) are \(N^{-1/2}\) sums of uniformly quasi-local densities for fixed cutoff, and \(B,T,R\) are \(N^{-1}\) sums. Thus the latter have bounded norm, their commutators with the former are \(O_\delta(N^{-1/2})\), and with each other \(O_\delta(N^{-1})\). Indeed overlapping translates of radii \(r,s\) cost only \(2(r+s)+1\) choices per center, absorbed by the summable radius moments. These estimates also justify the splitting via \([B,K]\). All operators preserve magnetization.

Put \(U_s=e^{-i(1-s)S}, W_s=e^{-isK}\), and
\[
 C_s=\exp[-(1-s^2)T/2-(1-s)^2R/2].
\]
Differentiate \(P e^B C_s U_s W_s P\). Uniformly for \(0\le s\le1\), \(C_s'=C_s(sT+(1-s)R)+O_\delta(N^{-1})\) by the integral derivative formula. The other derivative is \(-i U_s(Y+Y^\dagger)W_s\) inside the prefactors. Commute \(Y\) to the right, using
\[
 [Y,W_s]=-is T W_s+O_\delta(N^{-1/2}),
\]
and \(Y^\dagger\) to the left using
\[
 [U_s,Y^\dagger]=-i(1-s)R U_s+O_\delta(N^{-1/2}).
\]
These follow by one Duhamel integration and commuting the bounded commutator through the evolution. Moving \(T\) past \(U_s\) and \(Y^\dagger\) past \(e^B C_s\) costs the same order. The endpoint terms cost \(O_\delta(\|YP\|)\); the two negative terms cancel the derivative of \(C_s\). Integration proves the amplitude comparison, hence (1) by boundedness. In particular no smallness of \(PT(1-P)\) was used.

## A thermodynamic criterion with no isolation

Here are sufficient additional assumptions, **not** asserted for the specified coupling:

1. \(E_4-E_1=o(1)\).
2. All translation-invariant local limits of translation-averaged zero-sector states of energy \(E_1+o(N)\) agree on magnetization-preserving local observables. Only agreement on the quasi-local densities of \(B,T,R\) for fixed cutoffs tending to zero is needed.
3. With \(Q=1-P\), the soft exterior weight obeys
\[
 \lim_{\delta\downarrow0}\limsup_N
 \|\mathbf1_{(E_4,E_4+\delta]}(H) K P\|=0 .
 \tag{2}
\]

Then \(PKQKP\to c I_P\) in the sense of norm difference for a finite \(c\ge0\), and \(\|G-e^{-c}I_P\|\to0\). Positivity of \(c\) follows if a normalized ground vector has nonvanishing liminf integrated weight \(\|\mathbf1_{[E_1+a,E_1+b]}(H)K\psi\|^2\) on some fixed \(0<a<b\). Thus a positive-frequency band can certify interiority; neither all moments nor control of the growing internal phase is required.

To prove this, a fixed-cutoff average \(J=B,T,R\) acts on \(P\) as a scalar \(j\) up to \(o(1)\) **without a left projection**. Its densities have volume-independent local approximants by finite-range dynamics and the integrable large-time filter tails (truncate the time integrals, then the light cones). For either Hermitian part \(D\), assumption 2 gives a common limiting expectation \(d\). If \(\|(D-d)\psi_N\|\) stays bounded below for unit \(\psi_N\in P\), the normalized vectors proportional to \((D-d)\psi_N\) still have excess energy \(o(N)\), since \([H,D]=O(1)\) by locality. The same holds for fixed linear combinations with \(\psi_N\) whose norms stay bounded below. Applying assumption 2 to \(\psi_N+\lambda(D-d)\psi_N\) for small fixed opposite real \(\lambda\) and subtracting the unnormalized expectations of \(D-d\) forces \(\|(D-d)\psi_N\|^2\to0\), a contradiction. The argument also applies to adjoints.

Fix \(\delta\) first. Eventually \(YP=0\), so \(PSP=PKP\) and
\[
 2P\,{\rm Re}(Z)P=PKQKP-PSQSP .
 \tag{3}
\]
Indeed \(T+R=[Y,Y^\dagger]+[Y,S]+[S,Y^\dagger]\) is Hermitian and expanding the squares gives (3). The soft multiplier \(1-f(x)-f(-x)\) is smooth compactly supported, so its Fourier \(L^1\) norm gives a scale-independent operator multiplier bound by unitary conjugation. In \(QSP\) only exterior rows through \(E_4+\delta\) occur. Thus (2) implies \(\lim_{\delta\downarrow0}\limsup_N\|QSP\|=0\). By (3) the scalar limits \(2z_\delta\) of \(2PZP\) are Cauchy as \(\delta\downarrow0\), and \(PKQKP\) converges to their common limiting scalar \(c\) in the stated sense. The fixed band in the positivity test is eventually exterior.

Finally \(P e^B e^{-Z}=e^{b_\infty-z_\delta}P+o(1)\) at fixed cutoff by the adjoint estimates, with \(b_\infty\) imaginary. Dropping the off-diagonal blocks of \(S\) costs at most \(\|QSP\|\) in the unitary by Duhamel. Consequently (1) gives the asserted Gram limit after sending the cutoff to zero. These steps do not show local uniqueness, soft-weight decay, band positivity or the collapsing width for this ring; a state-independent interior survival at \(23/40\) remains open.
