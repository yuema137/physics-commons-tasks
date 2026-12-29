# Sharp equilibrium counts for arbitrarily many aligned Newtonian rings

**Partial answer to [PC-91156](https://github.com/OpenRSI-Foundation/physics-commons/issues/10275).** There are absolute constants \(K,C\) with the following property. Take any \(k\ge K\), any \(s\ge1\), and \(s\) concentric aligned regular \(k\)-gons about the rotation origin, with radii
\[
 0<R_1<\cdots<R_s,\qquad \log(R_{j+1}/R_j)\ge C/k .
\]
Each vertex of polygon \(j\) carries the same mass \(m_j>0\), arbitrary and independent across polygons. Allow either a positive central mass or none. For the prescribed potential \(|q|^2/2+\sum m_i/|q-a_i|\), the **sharp maxima within these classes** are

| centers | maximum number of equilibria |
|---|---|
| \(n=sk+1\), including the center | \((3s+2)k\) |
| \(n=sk\), no center | \(3sk+1\) |

The upper counts apply even to distinct degenerate equilibria, and examples realizing the maxima have invertible Hessians throughout. Sharpness allows the radii and masses to vary. There is no bound on \(s\) in terms of \(k\). In particular with one ring and a central mass the bound is exactly \(5n-5\) for every sufficiently large polygon order, and multiple aligned rings in this regime cannot improve it.

[Arustamyan, Cox, Lundberg, Perry and Rosen, Theorem 3.2](https://arxiv.org/abs/2106.11416v1) give a lower count for the single-ring construction, not an upper count. I use the angular lemma and the sign construction of [Zhang and Cui, Sections 11–12](https://github.com/DelicateNorman/newtonian-balance-count/blob/6e4513a6da7c622ecfa8a33a6abc06d1b361681c/proof.md). Their general upper bound is exponential. [Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/10773) resolves two arbitrary centers. The new ingredient here is a uniform bound of two radial inflections per ring on the bisecting ray, including when the other rings have unrestricted total mass. The constants below are existential. No assertion is made for arbitrary centers, staggered polygons or closer spacing.

## 1. Reduction to two rays

Write \(U_k(t)\) for the potential from unit masses on the unit polygon along a halfway ray:
\[
 U_k(t)=\sum_{j\ {\rm odd}\bmod 2k}(1+t^2-2t\cos(\pi j/k))^{-1/2}.
\]
The angular lemma in Zhang and Cui gives strictly positive derivative of each ring potential with respect to \(\cos(k\theta)\) away from sites, with vertex rays at \(\theta=0\bmod 2\pi/k\). Positive summation preserves this property. Thus all noncentral equilibria lie on vertex or halfway rays, with nonzero angular second derivative and zero mixed derivative there.

On a vertex ray each ring has strictly positive radial second derivative on either side of its radius. Indeed inside the unit circle expand \((1-te^{i\theta})^{-1/2}(1-te^{-i\theta})^{-1/2}\) by the binomial series and sum rotations: only pairs of powers congruent modulo \(k\) survive, with positive coefficients, including a positive quadratic coefficient. Outside, use inversion \(t^{-1}U(1/t)\) for the corresponding vertex potential. The total radial derivative is therefore strictly increasing on every gap. Its limits at each site from left and right are \(+\infty,-\infty\); at infinity it tends to \(+\infty\). With a central mass it starts at \(-\infty\), otherwise at zero. This gives \(s+1\) or \(s\) roots per vertex ray, respectively. Without central mass the origin itself is a strict nondegenerate minimum by rotational symmetry and positive trace.

On the halfway ray the radial second derivative is
\[
 G(r)=1+2m_0/r^3+\sum_{j=1}^s m_j R_j^{-3}U_k''(r/R_j)
\]
with \(m_0\ge0\). We prove that it has at most \(2s\) distinct zeros.

## 2. The limiting curvature at a ring

For \(x=(k/\pi)\log t\) put \(H_k(x)=(\pi/k)^3U_k''(e^{\pi x/k})\). Locally in \(C^2(\mathbb R)\),
\[
 H_k(x)\longrightarrow H(x)=
 2\sum_{j=1,3,5,\ldots}\frac{2x^2-j^2}{(x^2+j^2)^{5/2}} .
\]
Indeed choose representatives \(-k<j\le k\). Each scaled summand tends with two derivatives to the displayed individual kernel by expanding the squared distance \((t-1)^2+2t(1-\cos(\pi j/k))\). For \(x\) in a fixed compact set this distance is at least \(c j^2/k^2\) in squared units. The \(m\)-th radial derivative of inverse distance is bounded by a constant times distance to power \(-1-m\), by homogeneity. The chain rule thus bounds each scaled summand and its first two \(x\)-derivatives by \(C|j|^{-3}\), giving the convergence.

The limit is even, \(H(0)<0,\ H''(0)>0\), and \(H'(x)>0\) for \(0<x\le1\): the individual first derivatives are \(3x(3j^2-2x^2)/(x^2+j^2)^{7/2}\). Also
\[
                          H(x)>0\qquad (x\ge1).
\]
For \(1\le x\le3\) the first term before doubling is at least \(17/10^{5/2}\) by its derivative. The negative tail costs at most \(1/27+1/125+1/343+1/196\), strictly smaller, by integral comparison starting after 7. For \(x\ge3\) use the midpoint sum of step two on \([0,\infty)\) for \(f(y)=(2x^2-y^2)/(x^2+y^2)^{5/2}\). Its integral is \(1/x^2\) by \(y=x\tan\theta\); the error is at most the total variation, since each half-cell has length one. The minimum occurs at \(2x\), giving variation \((2+4/5^{5/2})/x^3<3/x^3\). This proves the claim.

## 3. Uniform control outside the ring scale

We need the following joint limit: if \(k\to\infty,\ |x|\to\infty\), then eventually \(H_k(x)>0\) and
\[
          (|H_k'(x)|+|H_k''(x)|)/H_k(x)\longrightarrow0. \tag{1}
\]
Pass to subsequences with \(t=e^{\pi x/k}\) converging in \([0,\infty]\). For a limit in \([0,1)\), the angular averages \(U_k/k\) converge through four radial derivatives on compact subintervals to the circular average. Its binomial expansion has positive even coefficients and strictly positive second derivative including at zero. The factors \(t\partial_t\) remain controlled, and \(\partial_x=(\pi/k)t\partial_t\). For a limit in \((1,\infty]\) use inversion: with \(z=1/t\), \(U_k''(t)/k=t^{-3}(2u_k+4zu_k'+z^2u_k'')\), \(u_k=U_k/k\) at \(z\). The bracket is uniformly positive in the limit and has two bounded derivatives there.

It remains to consider \(\delta=|t-1|\to0,\ k\delta\to\infty\). Then
\[
 \frac{\delta^2}k U_k''(t)\to\frac1\pi,\qquad
 \frac1k|U_k^{(m)}(t)|=O(\delta^{-m})\quad(m=3,4).
\]
In fact rescale the angles in \((-\pi,\pi]\) by \(y=\theta/\delta\); the mesh is \(2\pi/(k\delta)\to0\). The second derivative of one term multiplied by \(\delta^3\) tends locally uniformly to \((2-y^2)/(1+y^2)^{5/2}\), since \(t-\cos\theta=\pm\delta+O(\delta^2y^2)\). For orders \(m=2,3,4\) the terms scaled by \(\delta^{m+1}\) are bounded by \(C(1+y^2)^{-(m+1)/2}\) by the distance estimate. These integrable decreasing tails bound the mesh sums uniformly outside large compact intervals. The limiting second derivative integral is 2 on the whole line, with normalization \(1/(2\pi)\). The two derivative ratios in (1) are therefore \(O(1/(k\delta))\) and \(O(1/(k\delta)^2+1/(k^2\delta))\), as required.

Combining (1) with compact convergence and the strict positivity of \(H\) for \(|x|\ge1\) gives \(H_k>0\) on **all** \(|x|\ge1\) for sufficiently large \(k\). Also, for any \(\epsilon>0\), by increasing \(K,L\) one has \(|H_k'|+|H_k''|\le\epsilon H_k\) whenever \(k\ge K,\ |x|\ge L\). Both conclusions follow by contradiction with sequences.

## 4. Superposing arbitrary positive masses

Use \(C=\pi(L+2)\), taking \(L>1\). The windows \(|(k/\pi)\log(r/R_j)|\le1\) are disjoint; outside them \(G>0\). In window \(j\) use \(x=(k/\pi)\log(r/R_j)\) and divide \(G\) by \(m_jR_j^{-3}(k/\pi)^3\). The result is \(H_k(x)+D(x)\), where \(D>0\) and
\[
                 |D'|+|D''|\le\epsilon D .
\]
Indeed every other ring is a positive multiple of a translate in the far range, and the constant and central terms satisfy the same bound for large \(k\) since \(r^{-3}\) gives an exponential with slope \(-3\pi/k\). No mass ratio or number of terms enters this comparison.

Fix \(0<a<1\) so \(H''>0\) on \([-a,a]\); \(H'\) is strictly negative on \([-1,-a]\) and positive on \([a,1]\). These three strict bounds persist with fixed margins for large \(k\). If there is a zero in the window then \(\sup D\le e^{2\epsilon}\sup_{[-1,1]}|H_k|\) by integrating the logarithmic derivative from that zero. Choose \(\epsilon\) small enough that the derivative errors are smaller than all three margins, using the uniform compact bound on \(H_k\), then choose \(K,L\) as above. The perturbed function decreases on the left, is strictly convex in the middle, and increases on the right. It has at most two zeros. This proves the claimed \(2s\) bound.

By Rolle the radial derivative on a halfway ray has at most \(2s+1\) zeros with central mass, or \(2s\) positive zeros without it since the origin is also a zero. Adding the vertex count and any origin proves the table.

## 5. Attainment

Fix \(k,s\) in the theorem. There is \(0<b<1\) with \(U_k'(b)>0\) since \(U_k'(0)=0,\ U_k''(0)=k/2\); \(U_k'(1)<0\) term by term. Set \(R_j=T^j,\ m_j=\lambda R_j^2\), and take \(m_0=\lambda\) or zero. Before adding the centrifugal derivative and after dividing by \(\lambda\), the derivative at \(r=uR_j\), \(u=b,1\), is
\[
 U_k'(u)+\sum_{h\ne j}U_k'(uT^{j-h})-\frac{m_0/\lambda}{u^2R_j^2}.
\]
All other terms tend to zero as \(T\to\infty\) since \(U_k'\) vanishes at zero and infinity. Choose finite \(T\) large enough for the spacing, \(bT>1\), and strict alternating signs \(+,-\) at each ordered pair. Then choose finite \(\lambda\) large enough that adding \(r/\lambda\) preserves these signs. The derivative ends positive at infinity and starts negative with central mass. Thus all the allowed positive roots occur. None can have zero radial second derivative: Rolle between consecutive roots already uses the entire \(2s\) budget, including the interval from zero in the center-free case. Vertex roots are simple by strict convexity. Together with the angular signs and the origin check, this proves nondegeneracy without perturbing out of the class.
