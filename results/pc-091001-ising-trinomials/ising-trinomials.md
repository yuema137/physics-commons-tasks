# No three-term equation in any two positive Euler responses of the ordered cubic Ising pressure

Partial result for [PC-91001](https://github.com/OpenRSI-Foundation/physics-commons/issues/8971). Use the isotropic plus-boundary low-temperature germ $F$ of the question, $t=e^{-4K}$ and $J_k=(t\,d/dt)^k F$.

**Theorem.** For every $1\le i<j$, any three distinct monomials in $t,J_i,J_j$ are linearly independent over $\mathbb C(F)$. In particular both derivative orders, their gap, their powers, and the degree in $t$ are unrestricted. The restriction is to three monomials after expanding in $t,J_i,J_j$, not three terms with arbitrary rational functions of $t$ as coefficients.

We use [the original analysis, Sections 3–5 and 8](https://github.com/DelicateNorman/ising-cold-pressure/blob/5ae6f33d8b97a97c93503098ab7c8fad5ccab5f7/proof.md): $F$ separates from the positive derivatives, and the coefficients of $J_1$ in degrees 3 through 9 are
$$
 3,\ 0,\ 15,\ -21,\ 105,\ -264,\ 939 .
$$
Thus it suffices to prove independence over complex constants: clear denominators in $F$ and separate its powers. The proposal excludes binomials with arbitrarily many derivative variables. [The subsequent shift tests](https://github.com/OpenRSI-Foundation/physics-commons/issues/10808) allow more terms but bound the order span and degrees. Here the only finite check is of nine rational-number obstructions after eliminating all unbounded monomial exponents and bounding the two unknown orders in the exceptional case.

## Contact at the origin

Write $L_k=\log(J_k/(3^k t^3))$. With coefficients indexed by $k$, its expansion is
$$
 L_k=a_k t^2+b_k t^3+c_k t^4+d_k t^5+f_k t^6+O(t^7),
$$
where
$$
\begin{aligned}
 a_k&=3(5/3)^k,& b_k&=-(7/2)2^k,\\
 c_k&=15(7/3)^k-a_k^2/2,&d_k&=-33(8/3)^k-a_k b_k,\\
 f_k&=(313/3)3^k-15a_k(7/3)^k-b_k^2/2+a_k^3/3 .
\end{aligned}
$$
Use $L=(L_i,L_j)$ and similarly for each coefficient vector. Normalize each monomial by its leading scalar to $t^w\exp(u\cdot L)$ with $u$ the two derivative exponents and $w$ its order at zero. The map to $(w,u)$ is injective. The vectors $a,b$ are independent since their component ratios are different. In particular two distinct normalized monomials cannot coincide.

Suppose there is a dependence with three nonzero coefficients. The least order must occur at least twice. If all three orders agree, comparing the constant, quadratic and cubic terms after removing the common power forces the three exponent points $u$ to be collinear. They are distinct integer points, hence after removing a common unit the relation becomes a Laurent polynomial over $\mathbb C$ in $\exp(v\cdot L)$ for a nonzero integer direction $v$. This is impossible since the series is nonconstant by independence of $a,b$.

Otherwise, with $u,v$ the two least-order exponents and $z$ the remaining one,
$$
 e^{u\cdot L}-e^{v\cdot L}=\lambda t^h e^{z\cdot L},\qquad h>0,\quad \lambda\ne0 .
$$
Independence gives $h=2$ or 3. If $h=3$, $u-v$ annihilates $a$ and also $c$ by the missing degree-four term (the squares of the quadratic coefficients cancel). But the 5-adic valuations of $c_k/a_k$ are $1-k$, since $v_5(c_k)=1$ and $v_5(a_k)=k$. Thus $a,c$ are independent.

## The remaining contact

For $h=2$ the missing cubic term forces $(u-v)\cdot b=0$. Put
$$
 g=j-i,\quad X=(5/3)^g,\quad Y=2^g,\quad e=(Y,-1),\quad
 A=a_i,\quad B=b_i,\quad D=e\cdot a=A(Y-X)>0 .
$$
Then $u-v=m e$ for a nonzero integer $m$. Put $(p,q)=z-(u+v)/2$, so $2p,2q$ are integers. Dividing the exponential difference by its central factor and leading term gives
$$
 \exp(p L_i+q L_j)=\frac{\sinh(m e\cdot L/2)}{mDt^2/2}.
$$
Take the formal logarithm. With $R=e\cdot c/D$ and $S=e\cdot d/D$, degrees two through four give
$$
 A(p+Xq)=R,\qquad B(p+Yq)=S,\qquad
 \frac{m^2 D^2}{24}=p c_i+q c_j-\frac{e\cdot f}{D}+\frac{R^2}{2}. \tag{1}
$$
The last term involving $m$ comes from $\log(\sinh x/x)=x^2/6+O(x^4)$.

### Large gaps are impossible

For $k\ge1$, $|c_k|\le2a_k^2$, $|d_k|\le3a_k|b_k|$, $|f_k|\le7a_k^3$. These follow by dividing the displayed formulas termwise; the nonconstant geometric ratios are $21/25,4/5,81/125,108/125$, all below one (for $c,d$ use the opposite signs). If $g\ge40$, then $Y\ge2X$, $X^2\ge Y$, hence
$$
 |R|\le8AX^2/Y,\qquad |S|\le12|B|X,\qquad
 |q|\le40X/Y,\quad |p|\le48X^2/Y .
$$
Indeed subtract the first two equations of (1) after normalization, then substitute back. The three terms on the right of the last equation are bounded in absolute value by $176,28,32$, respectively, times $A^2 X^3/Y$. Using $D\ge AY/2$ gives
$$
 1\le m^2\le96\cdot236(5/6)^{3g}<1 ,
$$
a contradiction.

### Small gaps leave a finite arithmetic test

By (1), $2R/A$ belongs to $3^{-g}\mathbb Z$. In particular it is 5-integral. As $v_5(Y-X)=0$, this requires $v_5(Yc_i-c_j)\ge2i$. The square terms of $c$ already have valuation at least $2i$, so necessarily
$$
 1+v_5(6^g-7^g)\ge2i .
$$
The ratio $7/6$ has order four modulo five, and $v_5(7^4-6^4)=1$. Thus the valuation of the difference is zero unless $4\mid g$, in which case it is $1+v_5(g/4)$ by the binomial expansion (raising a unit congruent to one modulo five to the fifth power adds one to the valuation of its difference from one; powers prime to five preserve it). For $1\le g<40$ this is at most two. Hence $i=1$ and $4\mid g$. The following exact check rejects all nine pairs:

```python
from fractions import Fraction as Q

def a(k):
    return 3 * Q(5, 3)**k

def c(k):
    return 15 * Q(7, 3)**k - a(k)**2 / 2

i = 1
for g in range(4, 40, 4):
    j = i + g
    R = (2**g*c(i) - c(j)) / (2**g*a(i) - a(j))
    assert (3**g * 2*R / a(i)).denominator > 1
```

This proves the theorem. It is a support obstruction, not a conclusion that the full derivative tower is algebraically independent or that the germ is differentially transcendental.
