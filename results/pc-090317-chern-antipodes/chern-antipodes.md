# A sharp matrix approximation barrier for the clipped polynomial construction of Chern bands

Partial result for [PC-90317](https://github.com/OpenRSI-Foundation/physics-commons/issues/2935). Put $A=8G/\pi$ with $G$ Catalan's constant. The proposal's [cosine construction](https://github.com/DelicateNorman/chern-flatness-rate/tree/6586ae98a08d26022b16b94c369c04852578feeb/cosine) attains rate $A$; its [matching corner](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/corner.md) concerns one particular choice of coefficients. The proposal's more general scalar bound $\pi$ concerns a sufficient absolute ambiguity tail, not a necessary matrix approximation error. We determine the exact rate for **best matrix approximation** over the full critically bandlimited clipped polynomial family below. In particular neither changing all the polynomial coefficients nor exploiting cancellations on the actual discrete sampling grid can improve the exponential rate of this approximation step.

## The family and result

For integer $m\ge2$ take any unit $L^2(\mathbb R)$ window
\[
 w(x)=1_{[-m,m)}(x)\,W(x),\qquad
 W(x)=\sum_{j=-m^2}^{m^2}a_j e^{\pi i jx/m}.
\]
Complex coefficients are arbitrary; no symmetry, signs, endpoint matching or decay profile are required. Use the proposal's [twisted column](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/transfer.md)
\[
 v_{jl}(x,y)=m^{-1} e^{2\pi i l x/m}\sum_{s\in\mathbb Z}
 w(x-j/m-s)e^{2\pi is(y-l/m)},\quad 0\le j,l<m,\qquad M=vv^* .
\]
This outer product is periodic on the unit torus. Write $\mathcal H_m$ for **all** matrix trigonometric polynomials supported on $[-m,m]^2$, even without Hermiticity. Then
\[
 \lim_{m\to\infty}-\frac1{m^2}\log
 \inf_{w}\inf_{H\in\mathcal H_m}
 \|M-H\|_{L^2(\mathbb T^2;\mathrm{HS})}=A,                       \tag{1}
\]
where $w$ ranges over the windows just specified. The same limit holds with essential supremum operator norm: the lower bound costs only a factor $m$ by norm comparison. For attainability in both norms, the proposal's [product](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/product.md) has harmonics $-m^2,\ldots,m^2$ after scaling to period $2m$; endpoint subtraction preserves this. Its [pair estimate](https://github.com/DelicateNorman/chern-flatness-rate/blob/6586ae98a08d26022b16b94c369c04852578feeb/cosine/tail.md) and the linked column estimate give a Hermitian truncation of uniform operator error at most $\operatorname{poly}(m)e^{-Am^2}$.

Both rate statements also hold for the folded target with **arbitrary range-one approximants in the supercell**, not necessarily respecting the original translations. Use ordinary $m$ by $m$ cell grouping in the periodic site basis. At each folded momentum grouping gives a unitary conjugate of a direct sum over inverse images (diagonalize the two commuting original translations by the finite Fourier transform with the folded boundary phases). Thus folding the above approximants preserves essential supremum operator error and costs at most a polynomial factor in Hilbert-Schmidt norm. They have range one since a displacement of at most $m$ in each coordinate crosses at most one supercell per coordinate. The folded target has rank $k=m^2$ almost everywhere: an entry of the original column is a nonzero Laurent polynomial in $e^{2\pi iy}$ for almost every $x$, by the finite zero set of $W$ per period.

## Extracting one missing row

Set $d=m+1/m$ and
\[
 I=[-m,-1/m],\qquad b^2=\int_I |W(x)W(x+d)|^2\,dx .
\]
For every $H\in\mathcal H_m$,
\[
                  \|M-H\|_{L^2(\mathrm{HS})}^2\ge m^{-3}b^2.       \tag{2}
\]
Indeed take the missing vertical Fourier index $q=m+1$, and entries $j=0,j'=m-1$. In the column product the summation indices are $s,s-q$; unfolding $x-s$ at integer horizontal mode $p$ shows that the absolute coefficient is
\[
 m^{-2}\left|\int_I W(u)\overline{W(u+d)}
                 e^{-2\pi i(p-(l-l')/m)u}\,du\right|.
\]
Taking $l'=0$ and varying $l,p$ gives each multiple of $1/m$ once. The overlap interval has length less than $m$, so Parseval on a length-$m$ interval gives (2), with no aliasing or pointwise tail hypothesis.

For the folded version, label internal sites by $r\in\{0,\ldots,m-1\}^2$. In a convention where displacement $a$ sends $r$ to $r+a$, the original Fourier coefficient at $a$ occurs in the block from $r$ to $(r+a)\bmod m$ at supercell Fourier index $\lfloor(r+a)/m\rfloor$, componentwise. This is just regrouping Fourier coefficients; the block and index together recover $a$ uniquely. Fix $r=(0,m-1)$. For every $a=(p,m+1)$ the vertical supercell index is **two**, so even an arbitrary range-one supercell matrix misses every coefficient used in (2). Parseval therefore gives the same lower bound there, and the folded norm comparison costs only $m^2$.

## A weighted form of the antipodal factor bound

We use the idea behind the Boyd two-factor inequality (see [Pritsker and Ruscheweyh, (1.8)–(1.9)](https://arxiv.org/abs/1307.5455)). The weighted version is useful because (2) sees slightly displaced antipodes on only part of a period. Write $d\mu=d\theta/(2\pi)$ on the circle. For any nonzero polynomial $P$ of degree at most $n$, there is a probability density $h$ relative to $\mu$, with $\|h\|_2\le C$ universally, such that
\[
 2\log\|P\|_\infty\le \frac{4G}{\pi}n+
 \int h(\theta)\log|P(e^{i\theta})P(-e^{i\theta})|\,d\mu.         \tag{3}
\]
Rotate so a maximum occurs at $1$. For $d\rho(t)=dt/(\pi(1+t^2))$,
\[
 \int\log|a-it|\,d\rho(t)=\log\max(|a-1|,|a+1|).
\]
Indeed $it=(z-1)/(z+1)$ for uniform $z$ on the circle gives this by the logarithmic mean of a linear polynomial. Factoring $P$ and using symmetry of $\rho$ thus bounds the left side of (3) by $\int\log|F(it)|\,d\rho(t)$ for $F(z)=P(z)P(-z)$. For $|t|<1$ use the Poisson majorant of $\log|F|$ in the disk. For $|t|>1$ apply it to $z^{2n}\overline{F(1/\bar z)}$ at $i/t$, adding $2n\log|t|$. The majorant follows also by reflecting interior roots across the circle, with boundary roots handled by radial limits. The added integral is $4nG/\pi$ by inversion and $\int_0^1(-\log t)/(1+t^2)\,dt=G$. The mixture of Poisson kernels is the desired density, rotated back. Its $L^2$ norm is bounded by integrating $\sqrt{(1+r^2)/(1-r^2)}$ for $r=\min(|t|,1/|t|)$ against $\rho$, finite even at the two boundary crossings.

Two further elementary estimates for $L(\theta)=\log|P(e^{i\theta})|$ are
\[
 \|L\|_2\le |\log\|P\|_\infty|+Cn,\qquad
 \|L(\cdot+\alpha)-L\|_2\le Cn\sqrt{|\alpha|}\quad (|\alpha|\le1).
\]
For each root subtract $\log^+|a|$ from $\log|e^{i\theta}-a|$. The resulting function has mean zero and Fourier coefficients of modulus at most $1/(2|j|)$ for $j\ne0$, by expanding the logarithm inside the disk and taking the $L^2$ limit at radius one. Its supremum is at most $\log 2$. Parseval and $\sum_{j\ge1}j^{-2}\min(4,j^2\alpha^2)\le C|\alpha|$ give both estimates after summing roots and bounding the mean between $\log\|P\|_\infty-n\log2$ and $\log\|P\|_\infty$.

## Returning to the sampled displacement

Take $\theta=\pi x/m$ and $P(e^{i\theta})=e^{im^2\theta}W(x)$, so $n=2m^2$. Normalization and Cauchy-Schwarz give $(2m)^{-1/2}\le\|P\|_\infty\le\sqrt{(2m^2+1)/(2m)}$. In (3) restrict attention to the two intervals $I$ and $I+m$ in $[-m,m)$, using the corresponding angles. Their complement has normalized measure $m^{-2}$, so its $h$-mass is $O(1/m)$ and its contribution from above is at most $O(\log(m)/m)$ by the supremum bound.

On $I$ replace $\log|W(x+m)|$ by $\log|W(x+d)|$. On $I+m$ write $u=x-m\in I$ and replace $\log|W(u+m)|$ by $\log|W(u+d)|$. The total weighted error is $O(n/m)$ by the translation estimate with $\alpha=\pi/m^2$ and Cauchy-Schwarz. Both pieces now integrate the same logarithm $\log|W(u)W(u+d)|$ against a combined nonnegative density on $I$ of norm at most $2C$ relative to $du/(2m)$ and mass $s=1-O(1/m)$. Jensen followed by Cauchy-Schwarz bounds this integral above by
\[
                     s\log\left(\frac{2C b}{s\sqrt{2m}}\right).
\]
Consequently $\log b\ge -(4G/\pi)n-O(m+\log m)=-Am^2-O(m)$ for large $m$. Together with (2) this proves (1). The proof still gives the same limiting barrier if the harmonic cutoff is increased by $o(m^2)$.

This is a restriction on approximating the specified **unnormalized outer products**, not a converse from spectral error to approximation error. A different target, or a matrix whose spectral clusters are much flatter than its distance to this target suggests, is not excluded. In particular the unrestricted bounds $A$ and $2\sqrt2\,\pi$ (the latter from [3366](https://github.com/OpenRSI-Foundation/physics-commons/issues/3366)) and the question of equality of the two rates remain open as to sharpness and convergence.
