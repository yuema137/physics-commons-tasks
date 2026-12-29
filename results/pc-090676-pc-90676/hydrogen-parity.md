# Closing the two-proton row of the hydrogen stability inequality

For [PC-90676](https://github.com/OpenRSI-Foundation/physics-commons/issues/5287), write $n$ for the electron number. For **every** $n\ge1$ and two protons,
\[
 E_{n,2}\ \ge\ -\frac{4991}{10000}(n+1).
\]
This coefficient is strictly below $1836.15/(2\cdot1837.15)$. The new bound, uniform in the clamped separation $R>0$, is
\[
 H_{n,2}^{\rm clamped}(R)\ \ge\ -\frac{n+1}{2}+\frac1{100}
 \qquad(n\ge 3). \tag{1}
\]
It closes all seven missing two-proton sectors $4\le n\le10$ without new numerical certificates. This is partial: we do not resolve the remaining sectors with at least three protons and at least two electrons at total sizes 6 through 12.

## Inputs and distinction from previous bounds

Use [5944, pinned two-centre proof](https://github.com/JD-AI-Research-Labs/physics-commons-pc90676/blob/0993f9b0befa1150e4086b24faffad5926c04916/proof.md), Sections 1–4, including its rational certificate. Its [six-particle extension](https://github.com/JD-AI-Research-Labs/physics-commons-pc90676/blob/0993f9b0befa1150e4086b24faffad5926c04916/six.md) uses a convex combination of two pair projections and bounds the four-electron two-proton cost by $16/5$. The stronger general [6374](https://github.com/OpenRSI-Foundation/physics-commons/issues/6374) gives $0.92101|E_a|(n+2)$ here, still insufficient for $4\le n\le10$. We instead retain the **entire** even-ground-pair repulsion while charging a second term to the mixed orbital pairs. This removes the fourth electron's excess binding over $1/2$; all subsequent electrons cost at most $1/2$ by exclusion.

Place the nuclei at $\pm(R/2)e_3$. Let $h=-\Delta/2-1/r_1-1/r_2$ be the one-electron operator, $-G$ its bottom, $g$ the normalized spatial ground orbital, and $F$ the larger of $1/2$ and the binding of the lowest orbital odd under $x_3\mapsto-x_3$ (use the negative of the odd spectral infimum). Put
\[
 c_g=(2\langle g,|x|^2g\rangle)^{-1/2},\qquad T=199/100+1/R.
\]
The precise input from 5944 is
\[
 3F\le T,\qquad G+2F\le T,\qquad 2G+F-c_g\le T. \tag{2}
\]
These are the intermediate bounds in its (3), **not** inferred from a three-electron energy inequality. To clarify the use of the certificate: $1/2\le F\le G$; on intervals passing by the threefold ground test all three follow immediately. Otherwise the tested upper bounds on $G,F$ pass the second inequality and imply the first. For the third, either no moment is needed, the true ground binding is below the conditional threshold in Section 4, or the moment test gives the required lower bound on $c_g$. The two exterior ranges use the threefold ground test as well. Our $F$ can only be smaller than the certified complementary bound.

Below $-1/2$ there is at most one spatial eigenvalue in each reflection parity, counting multiplicity. Indeed $h$ is the average of the charge-two hydrogen operators at the two nuclei. In each parity impose orthogonality to the corresponding sum or difference of their ground orbitals. This enforces orthogonality to both, so each operator costs at most $1/2$ in binding there. The min-max principle gives the assertion. Denote the odd orbital by $o$ only when $F>1/2$. Both orbital projections $P_g,P_o$ act trivially on spin; use $P_o=0$ when absent.

## A simultaneous repulsion bound

Set $D=R+17/2$. For every pair of electrons we claim
\[
 |x_i-x_j|^{-1}\ge c_g P_{g,i}P_{g,j}
 +D^{-1}(P_{g,i}P_{o,j}+P_{o,i}P_{g,j}). \tag{3}
\]
For either retained normalized orbital $u$ of binding $B\ge1/2$, let $\rho=\min(r_1,r_2)$, $f=\min(\rho,b)$ with $b>0$. The eigenfunction form identity obtained by testing with $f^2u$ gives
\[
 B\|fu\|^2\le \int (1/r_1+1/r_2)f^2|u|^2+\tfrac12\int|\nabla f|^2|u|^2
 \le 2\|fu\|+\tfrac12 .
\]
Thus $\|\rho u\|\le2+\sqrt5<17/4$ by monotone convergence. In particular $\||x|u\|\le D/2$. On the mixed spatial subspace spanned by $g\otimes o,o\otimes g$, each coordinate's squared radius has diagonal compression in this basis by orthogonality in the other coordinate. Every normalized vector there, also with spin, has mean separation at most $D$ by the triangle and Cauchy-Schwarz inequalities. On $g\otimes g$ the bound is $1/c_g$ by the mean square separation (the mean position is zero).

For a subspace with mean distance bounded by $C$ on unit vectors, weighted Cauchy-Schwarz against such vectors gives the form bound $|x_i-x_j|^{-1}\ge P/C$ with $P$ its projection. Crucially the two subspaces above belong to **different simultaneous reflection parities** of the pair. The distance multiplier commutes with simultaneous reflection, so apply the respective bound to each parity component and add without splitting the coefficient. This proves (3) on the unsymmetrized pair space before restriction to fermions.

## The fourth occupation

We need only
\[
                         F-1/2\le 4/D. \tag{4}
\]
For $R\ge17/2$ restrict odd functions to the upper half-space with zero boundary values. The farther nucleus costs at most $2/R$ and the nearer hydrogen operator is bounded below by $-1/2$ by zero extension. Thus $F-1/2\le2/R\le4/D$.

For $8/5\le R\le17/2$, (2) gives $F-1/2\le49/300+1/(3R)$. Multiplying by $D$ gives a convex function of $R$, below 4 at both endpoints.

For $0<R\le8/5$, use the prolate form (4) and radial test (5) of the pinned two-centre proof at the actual separation with $s=5R/8$, $\gamma=3/5$, $\beta=1/2$. The radial lower bound is
\[
 s^2-\max(3R/4+4/5,\ 3R/8+24/25)\ge s^2-2 .
\]
The odd angular derivative has lower bound 2 by the Legendre spectrum, and its potential is at least $-s^2$. The azimuthal term is nonnegative. Hence the odd binding is at most $2s^2/R^2=25/32$, and $9/32<4/(8/5+17/2)$ suffices. This finishes (4).

## Counting

Write $i,j$ for the occupations of $g,o$. Both are at most two, with $i+j\le n$. Summing (3) and using the one-electron spectral lower bound gives a binding cost before nuclear repulsion of at most
\[
 iG+jF+(n-i-j)/2-c_g\binom i2-ij/D.
\]
This comparison is a polynomial in commuting occupation operators; the state need not have definite occupations. If $i+j\le3$, fill the remaining slots up to three at cost $F\ge1/2$ and drop the mixed repulsion. By (2) this costs at most $T+(n-3)/2$ in total. Otherwise $i=j=2$, giving
\[
 (2G+F-c_g)+(F-4/D)+(n-4)/2\le T+(n-3)/2
\]
by (4). Subtracting $1/R$ proves (1). Integrating over proton positions and restoring the nonnegative proton kinetic energy preserves the bound.

For $3\le n\le10$ the ratio is therefore at most $1/2-1/110<4991/10000$. For $n=1,2$ use 5944's $199/400$ coefficient. For $n\ge11$ use 6374's $0.99777|E_a|$ coefficient with the subtracted particle, less than $0.99777/2<4991/10000$. This proves the stated uniform conclusion.
