# Exact deterministic GHZ-to-W error for every output length at least the input length

Partial result for [PC-90322](https://github.com/OpenRSI-Foundation/physics-commons/issues/2936). For all integers $0\le n\le m$, with $n$ standard tripartite GHZ inputs, the maximum full-output overlap with $W^{\otimes m}$ and the minimum trace-norm error are respectively
$$
F_{n,m}=2^n(4/9)^m,\qquad
\epsilon_{n,m}=2\bigl(1-2^n(4/9)^m\bigr).
$$
These optima hold both for trace-preserving LOCC and for separable channels, and a single finite LOCC protocol realizes both. Thus at every fixed output rate $R\ge1$ the fidelity exponent per input is $R\log_2(9/4)-1$.

[The previous Commons result](https://github.com/OpenRSI-Foundation/physics-commons/issues/3128) gives the unrestricted exponent for $R\ge1/h_2(1/3)$ and asymptotic relative sharpness for $\limsup n/m<h_2(1/3)$. At $n=m$ its silent-party optimum is $[(3+\sqrt5)/6]^m$, strictly exponentially smaller than $(8/9)^m$. The new ingredient is simultaneous saturation of the product bound by a coherent pair with purely imaginary interference. We use the familiar deterministic imaginary-phase GHZ-class transformation mechanism (compare [Spedalieri](https://arxiv.org/abs/quant-ph/0110179)); the choice of the pair to optimize W fidelity is essential. No rare branch is selected.

## Converse

Write $D=2^n$. The GHZ projector is bounded in positive semidefinite order by $D$ times the fully separable mixture of its $D$ diagonal strings $|j,j,j\rangle$ with uniform weights. Any separability-preserving channel therefore gives overlap at most $D(4/9)^m$, by the grouped product overlap of W powers ([Zhu, Chen and Hayashi](https://arxiv.org/abs/1002.2511)).

For a direct check, contract the first qubit at each site, bounding each remaining product contraction by the previous maximum amplitude times the three corresponding norms. The recursion factor is at most the single-copy maximum on nonnegative unit pairs. Writing the ratios of their second to first entries as $x,y,z$, the amplitude is $(x+y+z)/\sqrt{3(1+x^2)(1+y^2)(1+z^2)}$. Boundary values are at most $1/\sqrt3$ by Cauchy–Schwarz. At an interior maximum $x+1/x=y+1/y=z+1/z=x+y+z$; distinct reciprocal roots cannot both occur since the third entry is positive. Thus all ratios are $1/\sqrt2$, giving $2/3$. Measuring the target projector and its complement gives trace-norm error at least $2(1-F_{n,m})$.

## One copy: aligning the W amplitudes without real interference

Choose $z=e^{i\theta}$ with $0<\theta<\pi$ and $\cos\theta=(-7+3\sqrt3)/2$. Put
$$
u=(\sqrt2,1)^t/\sqrt3,\quad v=(\sqrt2,z)^t/\sqrt3,\quad
\alpha=\arg(2+z),\qquad w=e^{-i\alpha}v.
$$
Then $\langle u,w\rangle$ is real and positive. Moreover $(2+z)^3/z$ is negative imaginary: its real part is $11+14\cos\theta+2\cos^2\theta=0$ and its imaginary part is $(2\cos\theta-2)\sin\theta<0$. Hence $-i e^{-3i\alpha}=z^{-1}$. The normalized state
$$
\eta=(u^{\otimes3}-i w^{\otimes3})/\sqrt2
     =(u^{\otimes3}+z^{-1}v^{\otimes3})/\sqrt2
$$
has squared W overlap $8/9$ because the two W amplitudes add in phase, each contributing $2/3$ before division by $\sqrt2$.

Alice and Bob independently apply binary instruments with matrices $[u,a w]/\sqrt2$ and $[u,b w]/\sqrt2$, where brackets denote columns and $a,b\in\{\pm1\}$ are sent to Charlie. Charlie uses $[u,abci w]/\sqrt2$ with outcome $c\in\{\pm1\}$ and broadcasts $c$. Each instrument is complete by cancellation of its two off-diagonal terms. Every branch has probability $1/8$ and normalized vector $(u^{\otimes3}+ciw^{\otimes3})/\sqrt2$. For $c=+1$ all parties exchange $u,w$ by the same unitary reflection
$$
S=I-\frac{(u-w)(u-w)^\dagger}{1-\langle u,w\rangle}.
$$
This produces $i\eta$; for $c=-1$ no correction is needed.

## Exact trace error

Prepare $n$ copies of $\eta$ and $m-n$ copies of $u^{\otimes3}$ locally for the unused output positions. On each triple independently apply a shared uniform phase $\operatorname{diag}(1,i^j)$ at all three sites, $j=0,1,2,3$. This LOCC twirl removes coherence between different total excitation numbers. Each pre-twirl triple is permutation symmetric, so its one-excitation component lies entirely on W. The full output therefore has the target as an eigenvector with eigenvalue $(8/9)^n(4/9)^{m-n}$, attaining the trace lower bound as well.

This settles the finite-error region $n\le m$, not the vanishing-error rate. In particular the interval between the coherent-ensemble preparation benchmark of [Gu, Wang and Qiu](https://arxiv.org/abs/2612.22293) and the geometric converse remains open.
