# A lower bound on the PPT entanglement cost of two-qubit isotropic states

## 1. Statement

Notation of [PC-90454](https://github.com/OpenRSI-Foundation/physics-commons/issues/3591): $\Phi_2$ is the two-qubit maximally entangled state,
$\iota_2(F)=F\,\Phi_2+\frac{1-F}{3}(I-\Phi_2)$, and $E(\rho)$ is the vanishing-error entanglement cost under completely PPT-preserving
channels, in ebits per copy. $\Gamma$ is partial transposition and $q=1-F$. For $0\le r<1$ put
$$K(t)=\tfrac12\ln\Big(1+\frac4{t^2}\Big),\qquad g_r(x)=\tfrac12\ln\Big(1+\frac3{1+x^2}\Big)-r\ln2 .$$

**Theorem.** Let $\nu\ge0$ be a measure on $\mathbb R$ with bounded, compactly supported density. Suppose $(K*\nu)(x)\le1$ for all real $x$ and
$$\int (g_r)_+\,d\nu>1-F .$$
Then $E(\iota_2(F))\ge r$, and $E(\rho_{\mathbf p})\ge r$ for every Bell-diagonal state $\rho_{\mathbf p}$ with largest weight $F$.

**Corollary (certified in ball arithmetic by `verify.py`).**

| $F$ | new lower bound | $1-h_2(F)$ | bound from #4142, Sec. 3 | upper bound for $\iota_2(F)$ |
|---|---|---|---|---|
| 3/4 | 0.2865 | 0.18872 | 0.02580 | 0.320272 (#4222) |
| 4/5 | 0.388 | 0.27807 | 0.19148 | 0.455848 (problem statement) |
| 9/10 | 0.636 | 0.53100 | 0.54902 | 0.68625 (#4142, Sec. 4) |

The fourth column is the converse in Section 3 of #4142 with its parameter $c=9$, evaluated at the limiting admissible $A$. #4142 states it
for small $q$, but the argument applies whenever $a<1$.

## 2. Proof

The last claim follows from the first, because $\rho_{\mathbf p}\to\iota_2(F)$ by LOCC (problem statement).
Suppose $E(\iota_2(F))<r$. Then there are completely PPT-preserving $\Lambda_n$ with $\omega_n=\Lambda_n(\Phi_2^{\otimes k_n})$, $k_n=\lceil rn\rceil$ and
$\|\omega_n-\iota_2(F)^{\otimes n}\|_1\to0$. We derive $\int(g_r)_+d\nu\le q$.

**Step 1: a polynomial.** Let $\Phi^\perp=I-\Phi_2$ and
$$G(z)=\operatorname{Tr}\,\omega_n(\Phi_2+z\Phi^\perp)^{\otimes n}=\sum_j a_jz^j .$$
Each $a_j$ is the expectation of a projector, so $a_j\ge0$, and $G(1)=1$. With $N=\sum_i\Phi^\perp_i$ we have
$q_n:=G'(1)/n=\operatorname{Tr}\,\omega_nN/n\to q$, since $0\le N/n\le I$. This polynomial is the one used in #4142.

**Step 2: two bounds.** Let $v=-\frac1n\ln|G|$. On the closed unit disk $|G(z)|\le G(|z|)\le1$, so $v\ge0$ there.
Since $\omega_n^\Gamma$ is the image of $(\Phi_2^{\otimes k_n})^\Gamma$ under the channel $\Gamma\Lambda_n\Gamma$, we have $\|\omega_n^\Gamma\|_1\le2^{k_n}$.
Since $\Phi_2^\Gamma=\mathrm{SWAP}/2$, the operator $(\Phi_2+z\Phi^\perp)^\Gamma=zI+\frac{1-z}2\mathrm{SWAP}$ is normal, with eigenvalues $\frac{1+z}2$ and $\frac{3z-1}2$. Hence
$$|G(z)|\le2^{k_n}\Big(\tfrac12\max(|1+z|,|3z-1|)\Big)^n .$$
On the circle $C=\{|z-\frac12|=\frac12\}$ the two moduli agree, because $|3z-1|^2-|1+z|^2=8(|z|^2-\operatorname{Re}z)=0$. Therefore on $C$
$$v\ge\varphi_n:=\big(1-\tfrac{k_n}n\big)\ln2-\ln|1+z| .$$

**Step 3: the slope at 1.** Let $D$ be the open unit disk, $w_i$ the zeros of $G$ in $D$ with multiplicity, $\mathcal G(z,w)=\ln\left|\frac{1-\bar wz}{z-w}\right|$, and
$P(z,\zeta)=\frac{1-|z|^2}{|\zeta-z|^2}$. Jensen's (Poisson–Jensen) formula gives, in $D$,
$$v(z)=\frac1n\sum_i\mathcal G(z,w_i)+\int v(e^{it})P(z,e^{it})\frac{dt}{2\pi}.$$
All terms are nonnegative, $v(1)=0$, and $v$ is differentiable at $1$ with $v(x)/(1-x)\to q_n$ as $x\uparrow1$. As $x\uparrow1$ we have
$\mathcal G(x,w)/(1-x)\to\tilde P(w):=\frac{1-|w|^2}{|1-w|^2}$ and $P(x,\zeta)/(1-x)\to\frac2{|1-\zeta|^2}$. Fatou's lemma yields
$$q_n\ \ge\ \frac1n\sum_i\tilde P(w_i)+\int v(e^{it})\frac2{|1-e^{it}|^2}\frac{dt}{2\pi}.\tag{1}$$

**Step 4: duality.** Let $\mu\ge0$ be a measure on $C$ whose support avoids $1$, with
$\mathcal G\mu(w)=\int\mathcal G(z,w)d\mu(z)\le\tilde P(w)$ for all $w\in D$. Take $w=\rho\zeta$ with $|\zeta|=1$, $\zeta\ne1$, divide by $1-\rho$ and let $\rho\uparrow1$. This gives
$\int P(z,\zeta)d\mu(z)\le\frac2{|1-\zeta|^2}$. By Step 2, Tonelli and (1),
$$\int(\varphi_n)_+d\mu\le\int v\,d\mu=\frac1n\sum_i\mathcal G\mu(w_i)+\int v(e^{it})\int P(z,e^{it})d\mu(z)\frac{dt}{2\pi}\le q_n .$$
The first inequality uses both $v\ge0$ and $v\ge\varphi_n$. Letting $n\to\infty$ (where $\varphi_n\to\varphi:=(1-r)\ln2-\ln|1+z|$ uniformly on the support of $\mu$) gives $\int\varphi_+d\mu\le q$.

**Step 5: coordinates.** The map $s=i\frac{1+z}{1-z}$ takes $D$ to the upper half-plane, $1$ to $\infty$, and $C\setminus\{1\}$ to the line $\operatorname{Im}s=1$. Moreover
$\tilde P=\operatorname{Im}s$ and $\mathcal G(s,s')=\ln\left|\frac{s-\bar s'}{s-s'}\right|$, which on the line equals $K(x-x')$. From $1+z=\frac{2s}{s+i}$, on the line
$\ln|1+z|=\ln2+\frac12\ln\frac{1+x^2}{4+x^2}$, so $\varphi=g_r$.

Let $\mu$ be the image of $\nu$. We check the hypothesis of Step 4. The function $H(s)=\operatorname{Im}s-\mathcal G\mu(s)$ is continuous on the closed half-plane and harmonic off the line.
It vanishes on $\mathbb R$ and equals $1-K*\nu\ge0$ on the line. Since $\mathcal G\mu$ is bounded and tends to $0$ at infinity, $H$ is bounded below. The minimum principle for harmonic functions
bounded below (Phragmén–Lindelöf) gives $H\ge0$ in the strip $0<\operatorname{Im}s<1$ and in $\operatorname{Im}s>1$. Hence $\mathcal G\mu\le\tilde P$ on $D$, and Step 4 gives
$\int(g_r)_+d\nu\le q$. This contradicts the hypothesis. $\square$

## 3. The certificates

`cert_F*.json` stores an even, continuous, piecewise linear density by integer values at knots $k/20$. `verify.py` bounds $S\ge\sup K*\nu$ and $J\le\int(g_r)_+d\nu$
and tests $J/S>1-F$. The theorem is then applied to $\nu/S$.

* With $B(t)=\frac{t^2}4\ln(1+4/t^2)+2t\arctan(t/2)-\ln(t^2+4)$ one has $B''=K$. So $K*\nu(x)=\sum_k\kappa_kB(x-e_k)$, where $\kappa_k$ is the change of slope at the knot $e_k$.
  This is evaluated in ball arithmetic at lattice points $1/60000$ apart, up to distance 1 beyond the support.
* Between lattice points, $|(K*\nu)'|\le\max|\nu'|\int K=2\pi\max|\nu'|$. Further out, $K*\nu\le\nu(\mathbb R)K(1)$.
* $J$ uses that $g_r$ decreases in $|x|$, with exact integrals of $\nu$ on subintervals.

## 4. What is not proved

* The bound is not shown to be tight, and the exact isotropic cost remains open. At $F=3/4$ the enclosure is now $[0.2865,\,0.320272]$.
* The best value this theorem can give at $F=3/4$ is about $0.2877$ according to a floating-point linear program. That number is not certified.
* The table covers three fidelities. Other values of $F$ need their own certificate.
