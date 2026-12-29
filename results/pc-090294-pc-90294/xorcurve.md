# Sharp XOR information at equal entropies for two mixed symmetric qubit channels

Partial answer to [Liang Yan's proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/2867), also posed by [Qingyun Qian](https://github.com/OpenRSI-Foundation/physics-commons/issues/2884).

**Theorem.** Suppose each binary channel has two isospectral qubit outputs. The two channels can be different, with no relation between their spectra. If their input conditional entropies agree at $s$, the [Hirche–Reeb conjecture VII.1](https://arxiv.org/abs/1706.09752) holds pointwise:
$$
H(X_1\oplus X_2|B_1B_2)\ge
\begin{cases} F(s,s)&s\le1/2,\\
2s-1+F(1-s,1-s)&s\ge1/2 .
\end{cases}
$$
Here $F$ is the binary convolution entropy in the question. This is sharp for each $s$. For $0<s<1$ it is strict if either channel is genuinely noncommuting with mixed outputs. The non-strict result extends to independent input-independent flagged mixtures of such channels in any finite dimension provided **every** flag component has the same $s$.

**Scope.** [Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/3048) give sharp endpoint asymptotics for general dimensions, not the exact pointwise inequality. [Anand's abstract](https://doi.org/10.5281/zenodo.24581227) reports classical or pure partners. Here neither partner needs to be classical or pure. In particular this covers the full first identical-channel combining step for binary symmetric qubit outputs, including the branch transition. It does not prove the conjecture for unequal entropies, general qubit pairs of unequal internal spectra or arbitrary quantum memories.

## 1. Reduction to identical partners

Use natural units until the final comparison. By rotating the sum and difference of the two equal-length Bloch vectors, which are orthogonal, write the conditional states as
$$
\tfrac12(I+\sqrt a\,Z\pm\sqrt b\,X),\qquad
0\le a,\quad 0\le b,\quad a+b\le1.
$$
Here $Z,X$ denote Pauli matrices. Write $d=1-a,\ q=b/d,\ \sqrt a=\tanh u$. The case $d=0$ has no information. Let $J(U,V)$ be the mutual information of the XOR with both memories for channels $U,V$.

We first show that $J$ is a positive semidefinite kernel on this family. Put $A=(\rho_0+\rho_1)/2,\ D=(\rho_0-\rho_1)/2$. The information of one channel is
$$
\int_0^\infty \log\frac{\det(t+A)}{\sqrt{\det(t+A+D)\det(t+A-D)}}\,dt .
$$
This follows by integrating each log eigenvalue shift; the upper endpoint cancels by equal traces. See also [Zhang and Cui, Section 3](https://github.com/DelicateNorman/pc-90294/blob/9e2c358f7e419e35025f7dfe61ec32e341516613/submission/proof.md). Scaling $t$ by $1/(2\cosh u)$ and expanding the negative logarithm gives
$$
\frac1{2\cosh u}\sum_{k\ge1}\frac{q^k}{k}K_k(u),\qquad
K_k(u)=\int_0^\infty [(1+te^u)(1+te^{-u})]^{-k}\,dt .
$$
All terms are nonnegative, including by limits at $q=1$.

For the XOR use $A_1\otimes A_2$ and $D_1\otimes D_2$. The even and odd computational parity blocks have parameters $(u_1\pm u_2,q_1q_2)$ and weights $\cosh(u_1\pm u_2)/(2\cosh u_1\cosh u_2)$, by the diagonal entries and the common off-diagonal magnitude. Thus the kernel uses the sum $K_k(u_1+u_2)+K_k(u_1-u_2)$ multiplied by $q_1^k q_2^k/(4k\cosh u_1\cosh u_2)$. With $f(t)=e^{t/2}(1+e^t)^{-k}$, substitution gives $K_k(u)=\int f(t+u)f(t-u)\,dt$. The sum is half the Gram kernel of $f(\cdot+2u)+f(\cdot-2u)$ in real $L^2$. Therefore
$$
J(U,V)\le\sqrt{J(U,U)J(V,V)}.
$$
It suffices to maximize the diagonal at fixed input information. Flagged cases follow by averaging the pairwise result.

## 2. Stationarity test

Put $H(z)=h_2((1-z)/2)$ in bits, $L(t)=(1-H(\sqrt t))\ln2$ and
$$
A(t)=\operatorname{atanh}(\sqrt{1-t})/\sqrt{1-t},\quad A(1)=1 .
$$
From now on $A$ denotes this scalar function. Since $2L'(t)=A(1-t)$, the fixed information $L(a+b)-L(a)$ gives
$$
\frac{db}{da}=\frac{A(d)}{A(d(1-q))}-1 .
$$
For a fixed information strictly between zero and $\ln2$, the curve runs from $a=0$ (classical symmetric) to $a+b=1$ (pure). Indeed $L$ is strictly increasing. Only its open interior needs a stationarity check.

Set $n=2-d,\ T=(d/n)^2,\ e=1-q$ and abbreviate
$$
A=A(d),\ C=A(de),\quad W=(C-A)/q,\quad
V=[A(T(1-q^2))-A(T)]/q^2,\quad R=V/n .
$$
Define
$$
K=dA+\operatorname{atanh}(q)/q-(2-dq)qR,\qquad S=2AR-WK .
$$
Then along the fixed-information curve
$$
\frac{dJ(U,U)}{da}=\frac{q^2 S}{2C},\qquad
\frac{dq}{d(-\ln d)}=\frac{q(A-eW)}{C}>0 .
$$
For verification the XOR conditional spectrum is $(1+a\pm\sqrt{4a+b^2})/4,(1-a\pm b)/4$. In the sum of eigenvalue times log eigenvalue the two block determinant terms cancel on differentiation in $a$ at fixed $b$. Its partial derivatives in $a,b$ are $P$ and $(bP+\operatorname{atanh}q)/2$, where $P=A(T(1-q^2))/n=A+q^2R$ by the double-angle identity. The unconditional entropy contributes $-A$ to the first derivative. This yields the formulas. Positivity follows from $eW\le1/2$, shown below.

We certify that **at every interior zero of $S$ its derivative along the curve is positive**. This excludes all interior maxima. The proof combines two analytic tails with a compact interval check.

## 3. Bounds and tails

For $j\ge1$ put $B_j(t)=(-t)^j A^{(j)}(t)/j!$. Using $A(t)=\int_0^1(1-(1-t)x^2)^{-1}dx$ and $v=tx^2/(1-(1-t)x^2)$ gives
$$
B_j(t)=\tfrac12\int_0^1 v^{j-1}\sqrt{\frac{v}{t+(1-t)v}}\,dv .
$$
Thus $B_j$ decreases in $t$, with $1/(2j+1)\le B_j\le1/(2j)$. In particular $W\le-\ln e/(2q)$, so $eW\le1/2$. Write $H_0(t)=A(t)+\tfrac12\ln t$, increasing from $\ln2$ to 1, since $tH_0'=1/2-B_1(t)$. Set
$$
Z=-\ln(1-q^2),\quad U=H_0(T)-H_0(T(1-q^2)),\quad
Y=H_0(d)-H_0(de).
$$
The cancellation-free expressions are
$$
R=\frac{Z/2-U}{nq^2},\quad W=\frac{Z/2+\ln(1+q)/2-Y}{q},\quad
K=dA+\frac{\ln(1+q)+U-deq^2 R}{q}.
$$
Both differences of $H_0$ are nonnegative and at most $1-\ln2$.

**Small $d$.** If $d\le2^{-28}$, $A>9$, $dA\le1$, $R\ge Z/(6q^2)$ by $B_1\ge1/3$, and $W\le Z/q^2$ since $q\ln(1+q)\le q^2\le Z$. Also $U\le Z/6$ by $B_1\ge1/3$, so $U/q<0.62$ (use $Z\le q^2/(1-q^2)$ for $q\le1/2$ and $1-\ln2$ for larger $q$). Hence $K<2.62$ and $S>0$.

**Nearly pure outputs.** Suppose $d\ge2^{-28}$ and $0<e\le2^{-48}$. Use a dot for the derivative along the curve in $-\ln e$. Here $Z>32$, $e\le\exp(-Z)$, $q>0.999$, $A<12$, $C\le A+(Z+\ln2)/2<Z$, and
$$
\dot q=e,\quad \dot Z=2q/(1+q)>0.99,\quad
\nu=-\dot d/d=eC/[q(A-eW)]\le3eZ,\quad -\dot T/T=4\nu/n .
$$
Write $S=ZM-N$ with
$$
M=\frac A{nq^2}-\frac K{2q},\qquad
N=\frac{2AU}{nq^2}+\frac{K}{q}\left(\tfrac12\ln(1+q)-Y\right).
$$
Then $0.68<K<3$ by the displayed cancellation-free expression and $0\le R\le Z$, so $N>0.02$.

For clarity, loose derivative bounds sufficient here are
$$
|\dot A|\le2eZ,\quad |\dot U|,|\dot Y|\le 12eZ,\quad
|\dot R|\le 2,\quad |\dot K|\le100eZ,\quad
|\dot M|,|\dot N|\le 3000eZ .
$$
Indeed $|\dot A|=B_1(d)\nu$. In the differences defining $U,Y$, the moving base contributes at most $2\nu$ each. The shrinking argument contributes at most $1/2-B_1(t)\le t A(t)/2$ at $t=T(1-q^2)$ or $de$, using $B_1=(1-tA(t))/(2(1-t))$ and $tA(t)\le1$. Both arguments are at most $2e$ and $A(t)\le1-\tfrac12\ln t<2Z$ since $T\ge2^{-58}$. The remaining bounds follow by the product rule in the expressions above, using $|\dot n|\le\nu$, $|\dot e|=e$ and $eZ^2<10^{-9}$. At a zero of $S$ we get
$$
\dot S=\dot Z\,N/Z+Z\dot M-\dot N
>0.019/Z-3000eZ(Z+1)>0
$$
since $\exp(-Z)Z^3$ decreases for $Z>32$.

## 4. Reproducing the compact certificate

Run `python -I xorcurve.py` with python-flint 0.9.0. The script uses 320-bit Arb balls. It covers $2^{-28}\le d\le1,\ 0\le q\le1-2^{-48}$ by closed dyadic rectangles, initially split at powers of two in $d$ and $1-q$. A split reuses the identical floating-point endpoint on both children; only bisecting and scheduling use floats, and all function evaluations convert the endpoints to Arb first. An unresolved rectangle at the depth limit raises an error. The output after the ordering check is `[35127, 23269, 13202]`: splits, leaves excluding zero, leaves certifying positive derivative. Thus 36,471 leaves cover the 1,344 initial boxes.

Here are details for checking the interval extensions:

* `raw` gives $A,B_1,B_2,H_0$ by the derivative formulas, with $B_2=(1-3t B_1)/(4(1-t))$. In `point`, the first eleven entries are $A,B_1(d),B_2(d),B_1(T),B_2(T),W,W_q,V,V_{q^2},\ell,\ell_{q^2}$, partials at fixed $d$, $\ell=\operatorname{atanh}(q)/q$. All are decreasing in $d$ and increasing in $q$ in the weak sense: the series for $W,V$ have coefficients $B_j(d),B_j(T)$ multiplying $q^{j-1},(q^2)^{j-1}$ respectively, and $\ell$ has positive coefficients. Hence two opposite corners suffice. For $U$ use the other diagonal because $1/2-B_1(t)$ increases in $t$, so its integral over a fixed logarithmic interval increases with the base.
* On $q\ge1/2$ differentiate the cancellation-free $K$ in $-\ln e$ as in Section 3. On $q\le1/2$ differentiate the original $K$ in $-\ln d$. For the latter, the fixed-$q$ derivative of $W$ is $[B_1(de)-B_1(d)]/q$, and that of $V$ is $4[B_1(T(1-q^2))-B_1(T)]/(nq^2)$. Near zero the script bounds each divided difference by integrating $(2B_2(t)-B_1(t))/(1-z)$ where $t$ is the base times $1-z$, averaging from $z=0$ to $q$ or $q^2$. This includes the limiting derivative. No sign at an isolated sample is used to infer an interior sign.

## 5. Which endpoint wins?

For conditional entropy $s$, the classical endpoint has XOR entropy $F(s,s)$ and the pure endpoint $2s-1+F(1-s,1-s)$ by direct diagonalization. For $0<s<1/2$ the latter exceeds the former. Here are details to avoid assuming the ordering. Write the difference as
$$
[2s-F(s,s)]-[1-F(1-s,1-s)] .
$$
For $s\le1/64$ put $p=h_2^{-1}(s)\le1/128$. The first bracket is at least $2p(1-p)$ by conditioning two independent Bernoulli bits on their parity. The second is at most $(2\ln2\,s)^2$: for $H(y)=1-s$ use $y^2/(2\ln2)\le1-H(y)\le y^2$ from its positive power series and apply the upper bound to $y^2$. Now $s^2\le p^2\log_2^2(\mathrm e/p)<0.56p$ by monotonicity of $p\log_2^2(\mathrm e/p)$ on this interval.

For the rest `ordering` bisects $H^{-1}$ at dyadic endpoints of mesh $1/2048$. Up to $800/2048$ it bounds both $F$ terms separately by monotonicity. From there to $1/2$ it verifies negative derivative of the difference, using $dF(s,s)/ds=2x\operatorname{atanh}(x^2)/\operatorname{atanh}(x)$ for $H(x)=s$. The difference vanishes at $1/2$ and is antisymmetric under reflection. This gives both branches, with the extreme entropies immediate by continuity.
