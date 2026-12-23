# The least forbidden period of the classical Lorenz return map is 26

## 1. Result

Setting and notation of [PC-90598](https://github.com/OpenRSI-Foundation/physics-commons/issues/4192): $R$ is the return map to $\{z=27,\dot z<0\}$ at $(\sigma,\rho,\beta)=(10,28,8/3)$ on
Tucker's set $N=N_R\cup N_L$, with $N_R\subset\{y<x\}$, $N_L\subset\{y>x\}$, and $S(x,y,z)=(-x,-y,z)$. Words record the branch at each return and are taken up to cyclic shift.
I write `R`, `L` for the two branches.

**Theorem.** Every non-constant primitive word of principal period $2\le p\le25$ is realized by a periodic orbit of $R$. Of the non-constant primitive words of period $26$, exactly two are not realized:
$L^{25}R$ and $R^{25}L$. Hence $p^*=26$.

The proof uses two inputs:

* **(T)** Tucker's theorem and the resulting one-dimensional map, as published (Section 2). I did not re-verify it.
* **(C)** a validated computation of the first 28 returns of the unstable manifold of the origin (Section 3).

## 2. Input from the literature

Sources: Tucker, Found. Comput. Math. 2 (2002) 53–117, Sections 2.3, 2.4 and 5.4.1; Luzzatto, Melbourne and Paccaut (LMP), Commun. Math. Phys. 260 (2005) 393–401, Section 2 and Definition 1.

1. $R$ has an invariant stable foliation on $N$. The quotient is a map $f$ of $I=[-1,1]$, undefined at $0$, where $\{0\}$ is the leaf $\Gamma=W^s(0)\cap\Sigma$. It is $C^1$ and increasing on each side of $0$,
   $f(0+)=-1$, $f(0-)=+1$, and $(f^n)'\ge c\tau^n$ wherever defined, with $c>0$, $\tau>1$. $R$ is the natural extension of $f$. So periodic orbits of $R$ correspond one to one to periodic orbits of $f$
   that avoid $0$, with the same period. By symmetry $f(-x)=-f(x)$.
2. $\Gamma$ cuts each of the two branches of $N$ in two. Points on the right of $\Gamma$ return to one branch and points on the left return to the other (Tucker, Section 5.4.1 and Figure 11).

Call $x>0$ and $x<0$ the two sides. Orient them so that the side $x>0$ returns to $N_R$, and write the side also as R or L. By item 2, **the branch at return $k+1$ is the side at return $k$**. So the branch word
and the side word of a periodic orbit are cyclic shifts of each other, and it suffices to work with sides.

The point $-1=f(0+)$ is the leaf of $c_1$, the first point where the right branch of $W^u(0)$ meets the section. Its side itinerary is therefore the branch word of $c_1,c_2,\dots$ with the first symbol removed.

## 3. The validated computation

The right branch of $W^u(0)$ meets the section successively in the branches
$$R\;L^{25}\;R\;R\;L\cdots$$
so the side itinerary of $-1$ begins
$$k=L^{25}RR\cdots .\tag{1}$$
By $S$, that of $+1=f(0-)$ begins $R^{25}LL\cdots$.

`wu28.py` proves this in ball arithmetic (Arb). The local manifold is a power series with a proved geometric tail (at most $10^{-104}$). Each time step uses a Picard a priori box, a Taylor polynomial with
Lagrange remainder, and a parallelepiped error set. On every step the program verifies that $z-27$ or $\dot z$ has a fixed sign, so no crossing is missed or counted twice. It reads the branch from the sign of $x-y$
over the whole crossing step. The radius at return 28 is far below $10^{-30}$. Two parameter sets agree. `wu28_naive.py` is a second validated implementation without variational equations, with its own bound for the tail of the series.
`check_independent.py` is a separate non-validated 70-digit integration with the same result.

## 4. Order

Order itineraries lexicographically with $L<R$. If $x<y$ avoid $0$ up to time $n-1$ and their first $n$ sides agree, then $f^n$ is continuous and increasing on $[x,y]$, because no intermediate image of the interval contains $0$.
Hence at the first difference the point with side L is the smaller one. So $x<y$ implies $\mathrm{it}(x)\le\mathrm{it}(y)$. The same applies with $x=-1$.

## 5. The two forbidden words

Suppose a periodic orbit has side word $L^{25}R$. One of its points $x$ has itinerary $L^{25}R\,L\cdots$. By (1) the first 26 sides of $x$ and $-1$ agree, so $f^{26}$ is increasing on $[-1,x]$ and
$f^{26}(x)\ge f^{26}(-1)>0$. But the next side of $x$ is L, so $f^{26}(x)<0$, a contradiction. Applying $S$ excludes $R^{25}L$.

## 6. All other words are realized

Let $w$ be a non-constant primitive word of period $p\le26$, not one of the two above. Runs in $w^\infty$ have length at most $p-1$, and a run of length 25 occurs only in the two excluded words. So all runs in $w^\infty$ have length at most $24$.
Let $s$ be any shift of $w^\infty$. If $s$ starts with $L^jR$, $0\le j\le24$, it exceeds every sequence that starts with $L^{25}$. With the symmetric statement,
$$(\text{sequences starting }L^{25}RR)\;<\;s\;<\;(\text{sequences starting }R^{25}LL)\qquad\text{for every shift } s \text{ of } w^\infty.\tag{2}$$

Fix one shift $t$. Let $D\subset I$ be the points whose orbits avoid $0$; its complement is countable. Let $E=\{y\in D:\mathrm{it}(y)<t\}$. By Section 4, $E$ is an initial segment of $D$. Points of $D$ close to $-1$ have itineraries
starting $L^{25}RR$ and lie in $E$; points close to $+1$ do not. Let $x=\sup E$, so $-1<x<1$.

**The orbit of $x$ avoids $0$.** Otherwise let $j\ge0$ be the first time with $f^j(x)=0$, and let $u$ be the first $j$ sides of $x$. Points of $D$ just left of $x$ have itineraries starting $u\,L\,R^{25}LL$, and points just
right of $x$ have itineraries starting $u\,R\,L^{25}RR$. The former lie in $E$ and the latter do not, so $t$ starts with $u$.
If the next symbol of $t$ is L, the remaining shift $s$ of $w^\infty$ satisfies $s\ge$ some sequence starting $R^{25}LL$. If it is R, then $s\le$ some sequence starting $L^{25}RR$. Both contradict (2).

**$\mathrm{it}(x)=t$.** For every $n$, points of $D$ close enough to $x$ have the same first $n$ sides as $x$. Some of them are in $E$ or equal $x$, and some to the right of $x$ are not in $E$. So the first $n$ symbols of $\mathrm{it}(x)$ are both $\le$ and $\ge$ those of $t$.

**$x$ is periodic.** $x$ and $f^p(x)$ have the same itinerary $t$. So every $f^n$ is monotone and continuous on the interval between them, and the length of its image is at least $c\tau^n|f^p(x)-x|$. Lengths in $I$ are at most $2$, hence $f^p(x)=x$.
Since $w$ is primitive, the least period is $p$. The corresponding periodic orbit of $R$ has word $w$. $\square$

## 7. Scope and earlier work

* The theorem depends on (T) as published. The computation (C) is validated in ball arithmetic but is not a formal proof object.
* Before this: $17\le p^*$ (Galias and Tucker 2011) and $p^*\le28$ ([#5140](https://github.com/OpenRSI-Foundation/physics-commons/issues/5140), Polikarpova), as stated in the problem and in that issue. The method here is different: it uses one orbit and the order of the line instead of a cover of $N$.
* The problem statement predicted $p^*=26$ and these two words from a non-rigorous computation, and pointed out that 28 returns are needed. It also cites a preprint of J. Chandler that reports the first 27 returns. I did not use that preprint.
