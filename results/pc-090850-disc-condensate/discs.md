# A quadratic kinematic condensate bound, sharp among hard-disc states

In [PC-90850](https://github.com/OpenRSI-Foundation/physics-commons/issues/7043) write $V=|T_n|$, $b=\sqrt3/2$, so $Nb=(1-\varepsilon)V$. I obtain for **every** normalized symmetric hard-disc wave function, even without a kinetic assumption,
$$
 f_0(\Psi)\le C\,\frac{\varepsilon}{1-\varepsilon}
 \left(\varepsilon+\frac{1-\varepsilon}{N}\right).
$$
In particular $c(\varepsilon)=O(\varepsilon^2)$. Conversely for every sufficiently small fixed $\varepsilon>0$ and all sufficiently large $n$ there are symmetric smooth Dirichlet trial states with $f_0\ge c_*\varepsilon^2$ and kinetic energy per particle $O(\varepsilon^{-2})$, with absolute $c_*>0$.

This reaches power two, not every power of the milestone and not exact zero. The lower construction is **not** a ground-state lower bound. The linear insertion-area estimate in [8212, Theorem 2](https://github.com/DavetheSlayer/physics-commons-solutions/blob/0b316d4faa5c7a158d19a94d7e854ffc771f4dfc/pc-90850/proof.md) uses the local Voronoi bound. Here we retain the *excess* in that bound as a weight. The two uses of packing slack are different: one counts possible insertion neighborhoods, the other controls the occupied particle by permutation symmetry.

## Small excess forces two transverse near contacts

For a center in a unit-separated periodic packing, use the lifted Voronoi cell cut off at radius $R=1/\sqrt3$ around the center. Write $w$ for this truncated area minus $b$. Recall the cap argument of 8212. Each neighboring lift at distance $d<2R$ removes a circular cap of full angle $\theta=2\arccos(d/(2R))\le\theta_*=\pi/3$ and area $F(\theta)=R^2(\theta-\sin\theta)/2$. Open caps are disjoint: a point in two would have three centers at distances strictly below $R$, impossible since two of their directions are at angle at most $2\pi/3$ and hence their distance is less than $\sqrt3 R$. The angular arcs on the circumference thus have disjoint interiors as well.

Set $q(\theta)=F(\theta)/\theta$, with $q(0)=0$. It has strictly positive derivative for $0<\theta\le\theta_*$ since $\sin\theta-\theta\cos\theta>0$. Six maximal caps leave area $b$, so
$$
 w=q(\theta_*)\left(2\pi-\sum\theta\right)
   +\sum\theta\,[q(\theta_*)-q(\theta)]\ge0. \tag{1}
$$
In a strict packing $w>0$. Truncated cells have disjoint interiors modulo periods, so in an $N$-particle configuration
$$
 \sum_i w_i\le V-Nb=\varepsilon V. \tag{2}
$$

There are absolute $s_0,C_0>0$ such that $w\le s\le s_0$ forces two neighbors at distances in $[1,1+C_0s]$ whose directions make an angle in $[\pi/4,2\pi/3]$. Indeed (1) bounds the missing angle and the total angle from caps smaller than $\pi/4$ by $O(s)$, using $q(\theta_*)-q(\pi/4)>0$. Thus for small $s_0$ at least three caps have angle at least $\pi/4$. Each has $\theta_*-\theta=O(s)$ by the positive minimum of $q'$ on that compact range, hence $d-1=O(s)$. The closest consecutive directions among these caps are at most $2\pi/3$ apart and at least $\pi/4$ apart by disjointness.

## Integrability in the insertion variable

Fix the other $N-1$ centers $X$ and let $A=A(X)$ be the allowed insertion set. For $x\in A$ compute $w(x;X)$ at the inserted center. Uniformly in every unit ball $B$ on the torus,
$$
 |\{x\in A\cap B:w(x;X)\le s\}|\le C_1 s^2\quad(0<s\le s_0).
$$
Lift the ball to the plane. Only a bounded number of lifts of $X$ occur within radius $1+2R$ of its center by unit separation. For each possible pair $u,v$ in the preceding observation, the map $x\mapsto(|x-u|,|x-v|)$ has absolute Jacobian at least $1/\sqrt2$ on the indicated angular range and multiplicity at most two by circle intersection. Its image there under the near-contact restrictions is in a square of side $C_0s$. Summing proves the estimate. Consequently
$$
 \int_{A\cap B}\frac{dx}{w(x;X)}\le C_2
$$
by summing over dyadic sublevels and using $|B|\le\pi$ above $s_0$.

As in the question, a maximal unit-separated subset of $A$ has size at most $V/b-N+1$ by adjoining it to $X$ and using (1). Its unit balls cover $A$, so the integral of $1/w$ over $A$ is at most $C_2(V/b-N+1)$. Weighted Cauchy–Schwarz now gives
$$
 f_0\le\frac{C_2(V/b-N+1)}{V}
 \int |\Psi(x,X)|^2 w(x;X)\,dx\,dX
 \le \frac{C_2(V/b-N+1)}{V}\frac{\varepsilon V}{N}.
$$
The last step uses symmetry and (2). This proves the claim, uniformly over all ground states in particular.

## Matching states without ground-state optimality

Fix $0<\varepsilon<1/4$ and take $n$ sufficiently large at fixed $\varepsilon$. Fit a finer triangular grid of $m^2$ sites with $m=n+\lfloor\varepsilon n/4\rfloor$ on the same torus. Its spacing is
$$
 d=na/m\ge (1+\varepsilon/2)/(1+\varepsilon/4)\ge 1+\varepsilon/5,
 \qquad m^2-N\ge\varepsilon N/3 .
$$
Choose an even $K=2\lfloor\varepsilon N/64\rfloor$ of mutually nonadjacent grid points (greedy selection excludes at most seven per step). Reserve these as large orbitals and discard their nearest neighbors. There remain at least $m^2-7K\ge N$ other points; use $N-K/2$ as small orbitals.

Use translated nonnegative normalized smooth bumps supported inside radii $1/8$ at the large points and $\varepsilon/20$ at the small ones, scaling a fixed profile. Any pair involving a large orbital has center distance at least $\sqrt3 d$ and any two small ones at least $d$. Thus occupying each orbital at most once ensures strict separation throughout the joint support.

Fill all small orbitals and take the equal positive superposition of normalized bosonic occupation states filling $K/2$ of the $K$ large orbitals, over all subsets of that size. These states are orthogonal. This is a symmetric smooth compactly supported state in the allowed configuration space. Its kinetic energy per particle is at most $C\varepsilon^{-2}$ by scaling and disjoint orbital supports. For distinct large orbitals $i,j$ the one-body occupation matrix element $\langle a_i^\dagger a_j\rangle$ is
$$
 \binom{K-2}{K/2-1}/\binom K{K/2}=\frac{K}{4(K-1)}.
$$
All large orbitals have the same fixed positive integral $I_0$. Since all occupation matrix elements are nonnegative, retaining just these ordered off-diagonal terms gives
$$
 f_0\ge\frac{I_0^2 K^2}{4NV}\ge c_*\varepsilon^2.
$$
Thus the power two is optimal for the all-state bound, even with a kinetic bound of the indicated order. This does not show that the minimizing energy allows the same distribution of free space.
