# A mixed residue obstruction for triple-lens caustic cusps

PC-91170, v1, partial result. In the convention of [the problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/10513) I obtain
$$
20\le K_{\max}\le 58.
$$
The upper bound applies also to collinear sites and unequal positive masses. It does not prove sharpness. The lower example is due to Zhang and Cui, not new here.

## Setup

Use total mass one and level one. Write $R=\sum m_j/(z-p_j)^2$, $S=-R'/2$, and $F^*(w)=\overline{F(\bar w)}$. I use the cusp criterion and normalized complex curve of Zhang and Cui ([pinned note](https://github.com/DelicateNorman/triple-lens-cusps/blob/9f45ec43d3cca1e5c884101540002c29d274dd75/proof.md), sections 2-6; see also [Danek and Heyrovsky](https://arxiv.org/abs/1501.02722) and the [Petters-Witt bound](https://doi.org/10.1063/1.531630)). The new ingredient is to test the logarithmic differential against mixed rational functions. A seven-dimensional space of tests forces at least seven pairs of nonphysical zeros.

First suppose the four finite zeros of $R$ are simple. Work on the disjoint union of the compact normalizations of
$$
R(z)R^*(w)=1,\qquad \Phi=S(z)-R(z)^3 S^*(w).
$$
Both projections on each component are nonconstant since the two sphere maps have finite fibers. Write $\iota(z,w)=(\bar w,\bar z)$, lifting to the normalization. Then $\overline{\Phi\circ\iota}=-R^{-3}\Phi$. Away from the ends over $R=0,\infty$ the zero divisor $D_0$ of $\Phi$ is invariant under $\iota$.

At a fixed point $w=\bar z$, $R=e^{i\theta}$ is a regular parameter in phase by hypothesis. The caustic velocity is $e^{-i\theta/2}h$ with $h=\operatorname{Im}(e^{3i\theta/2}/S)$. Thus $\Phi=0$ exactly at cusps; $h$ is a nowhere-zero real factor times the imaginary part of $S e^{-3i\theta/2}$. Ordinariness is $h'\ne0$ by twice differentiating the velocity. In particular these zeros are simple on the complex curve. All fixed points in $D_0$ arise this way, with no identification by source position.

## End coordinates and degree

Near $z=p_i$ choose $t$ by $R(z)=t^{-2}$, $z=z_i(t)=p_i+\sqrt{m_i}t+O(t^3)$. The absence of the quadratic term follows from the absence of a simple pole in $R$. Put
$$
L_i(t)=t^3 S(z_i(t))=1/z_i'(t)=\ell_i+\beta_i t^2+O(t^3),\quad \ell_i=1/\sqrt{m_i}.
$$
Above each such site the other coordinate is either:

* $w=w_\alpha(t^2)$, one branch for each finite zero $\alpha$ of $R^*$, with $R^*(w_\alpha(s))=s$ and $S^*(\alpha)\ne0$. Here $\Phi$ has order $-6$.
* $w=W(\epsilon t)$, $\epsilon=\pm1$, where $R^*(W(q))=q^2$ and $W(q)=q^{-1}+O(1)$. Put $N(q)=S^*(W(q))/q^3=1+O(q^2)$; indeed $N=-1/(q^2 W')$. Here $\Phi=t^{-3}(L_i(t)-\epsilon N(\epsilon t))$ has order $-3$ because $m_i<1$.

These are all branches over $R=\infty$, each with parameter $t$. The conjugate-swapped ends over $R=0$ have orders 0 and 3 respectively by the involution identity. Every component meets a pole, so none has identically zero $\Phi$. Counting divisors gives $\deg D_0=3(4\cdot6+2\cdot3)-3\cdot2\cdot3=72$.

## Constructing the tests

Let $V$ consist of rational $f(z)$ with poles only at the three sites of order at most five and $f(\infty)=0$. Partial fractions give dimension 15 over $\mathbb C$. Write $f_i(t)=f(z_i(t))$, $f_{ij}=[t^j]f_i(t)$. Impose five homogeneous complex linear conditions:
$$
\sum_i f_{ij}=0\quad(j=0,-2,-4),\qquad
\sum_i\ell_i f_{i,-5}=0,\qquad
\sum_i(3\ell_i f_{i,-3}+5\beta_i f_{i,-5})=0. \tag{1}
$$
At the infinite-$w$ ends define the analytic one-forms
$$
\omega_{i\epsilon}=d\log(L_i(t)-\epsilon N(\epsilon t))=O(t)\,dt .
$$
Add just three linear conditions
$$
\sum_{i,\epsilon}\operatorname{Res}_{t=0} f_i(t)(\epsilon t)^j\omega_{i\epsilon}=0,\qquad j=1,2,3. \tag{2}
$$
Call the resulting space $U$. Independence is unnecessary: $\dim U\ge7$.

**Claim.** For $f,g\in U$,
$$
\sum_{P\in D_0} n_P f(z(P))\overline{g(z(\iota P))}=0,\qquad n_P=\operatorname{ord}_P\Phi, \tag{3}
$$
where the sum is over distinct points. Apply the residue theorem to $f(z)g^*(w)\,d\log\Phi$. The residues away from the ends give exactly the left hand side. We verify the end cancellations explicitly.

At a finite-$w$ branch over $p_i$ let $B(t^2)=S^*(w_\alpha(t^2))$, $C(t^2)=g^*(w_\alpha(t^2))$. Then
$$
d\log\Phi=-6\,dt/t+d\log B+d\log(1-t^3L_i/B).
$$
For fixed $\alpha$, the first two terms after multiplication by $f_i C$ sum to zero in residue by the three even-index conditions. For the last term replace the logarithm by $-t^3L_i/B$: the discarded derivative is $O(t^5)dt$, too high for any residue. With $1/B=b_0+b_2t^2+O(t^4)$, $C=c_0+c_2t^2+O(t^4)$, the residue up to sign is
$$
3b_0c_0\ell_i f_{i,-3}+
[5b_0c_0\beta_i+(5b_2c_0+3b_0c_2)\ell_i]f_{i,-5}.
$$
This sums to zero by (1). At the conjugate-swapped ends where $z$ is finite and $w$ a site, the computation interchanges $f,g$ and conjugates coefficients. The only change to the logarithmic differential after conjugate swap is $-3d\log R=6dt/t$ in the original end chart. Its additional residues vanish by the same even-index conditions.

At the infinite-$w$ ends we have $d\log\Phi=-3dt/t+\omega_{i\epsilon}$. Expand $g^*(W(q))=\sum_{j\ge1}c_jq^j$, independently of $i$. For the first term, summing over both signs kills odd $j$, and the only possible even terms $j=2,4$ cancel by (1). For the second term only $j\le3$ can contribute by order, exactly (2). The conjugate-swapped ends again differ only by the additional $6dt/t$ after interchange and conjugation, already handled. This proves (3).

## Counting real zeros

Let $K$ be the number of physical cusps. If $K\le14$ there is nothing to prove. Otherwise choose one point of each nonfixed pair in the support of $D_0$. If there were fewer than seven pairs, some nonzero $f\in U$ would vanish at the $z$ coordinates of all chosen points. Apply (3) with $g=f$: both terms of each nonfixed pair vanish, leaving the sum of positive multiples of $|f|^2$ at all physical cusps equal to zero. These are distinct finite $z$'s. But multiplying $f$ by $\prod(z-p_i)^5$ gives a nonzero polynomial of degree at most 14. This contradiction forces at least seven pairs, consuming at least 14 of the 72 zeros even allowing multiplicities and singularities off the physical locus. Hence $K\le58$.

The simple finite-zero assumption can be removed. The discriminant is not identically zero (equal masses at $-1,0,1$ give numerator proportional to $3z^4+1$). Perturb within the positive distinct-site parameter space. The regular critical set stays in a common compact region off the poles by uniform pole dominance and decay at infinity. Regularity persists by compactness, and the simple phase zeros persist with no new nonordinary zeros by local phase charts and compactness. Thus every admissible count persists for nearby generic data, even starting from a collinear triple.

## Lower endpoint replay

For the Zhang-Cui example use unnormalized masses $(45,704,50)$, sites $(-20,1+3i,20)$, level one; divide masses by 799 and sites by $\sqrt{799}$ in total Einstein units. The included `lens.py` uses their component-resultant principle with a different projection $t=x+y$ and component (sum of the two physical velocity components). Put $B=\prod(z-p_i)$, $A=B^2R$, $D=|B|^4$, $U+iV=A\bar B^2$, $F=|A|^2-D$. On $F=0$ applying the real lens differential to $(F_y,-F_x)$ gives component sum times $D$ equal to
$$
(D+U-V)F_y+(V-D+U)F_x .
$$
The leading coefficient of $F$ in $y$ at fixed $t$ is the nonzero constant $-64$. The resultant is squarefree of degree 108 with 26 real roots by exact SymPy real-root isolation (`python3 -I lens.py`). Each simple root gives one transverse intersection by the resultant multiplicity formula (equivalently the determinant of multiplication modulo monic-scaled $F$); a real root therefore gives a real point. This excludes singular critical points and nonordinary cusps. The extra factor $\cos(\theta/2)-\sin(\theta/2)$ gives exactly the six preimages of $R=i$, disjoint from the cusps by transversality. Thus the known example has 20 cusps. The upper proof needs no computational enumeration.
