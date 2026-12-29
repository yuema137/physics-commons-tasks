# A quantitative upper bound for the twist threshold

For [PC-91232](https://github.com/OpenRSI-Foundation/physics-commons/issues/10828)
I obtain, for all sufficiently large bend moduli,
\[
                         \kappa(K)\le C K^{-1/1944}.                 \tag{1}
\]
The power is not proposed as sharp. This gives a decaying upper
bound without restrictions on symmetry or singularities. It does
not match the lower bound of order \(K^{-5}(\log K)^{-2}\) in
[Kuang's submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/12062).

I use the free-centre energy identities and flux inequality of
[B. Rubtsov, Sections 2 and 4](https://doi.org/10.5281/zenodo.25564308),
whose compactness argument gives convergence to zero without a rate.
The replacement for the compactness step is a transport estimate
for the deviation from an umbilical gradient, tested against functions
of both position and director. This gives an approximate version of
the directional sign condition in
[P. Bochard and R. Ignat, *Kinetic formulation of vortex vector fields*](https://arxiv.org/abs/1602.02961).
We prove the quantitative reconstruction needed here directly.

## 1. Reduction to an estimate on the bad set

Write \(e_p(x)=(x-p)/r_p,\ r_p=|x-p|,\ e=e_0\). Extend any competitor
by \(e\) outside the unit ball. We allow translations and dilations,
so fields equal some \(e_{p_0}\) outside a bounded set. Write
\[
 N_{ij}=\partial_j u_i,\quad \sigma=\operatorname{tr}N,\quad
 b=Nu,\quad \tau=u\cdot\operatorname{curl}u,\quad
 D_p=\int_{\mathbb R^3}|\nabla(u-e_p)|^2,\quad
 Z_p=\int_{\{u\cdot e_p<.8\}} r_p^{-2}.
\]
Here \(|b|=|u\times\operatorname{curl}u|\). For the original
extension the excess \(X\) is \(E_{\lambda,K}-16\pi\); under
\(u(x)\mapsto u(q+sx)\) the excess scales by \(1/s\), as do
\(D_p,Z_p\) with the centres transformed accordingly.
The cited identities, with \(J_p=\int |u-e_p|^2/r_p^2\), give
\[
 D_p=\int[(\sigma-2/r_p)^2+\tau^2+|b|^2],\qquad J_p\le4D_p,
\quad X+2J_p=\int[(\sigma-2/r_p)^2+\lambda\tau^2+K|b|^2].
\]
For \(K\ge500\) the cited flux bound is
\[
 X\ge\int_{\{u\cdot e_p\ge.8\}}(1-u\cdot e_p)r_p^{-2}
                 +\lambda\int\tau^2+(K/2)\int|b|^2-17Z_p .
\]

Suppose \(X<0,\ 0<\lambda\le1\). Then \(J_p\le38Z_p\), and
\(\lambda D_p\le 2J_p\) for every \(p\). The infimum of \(D_p\)
is positive: a sequence with \(D_p\to0\) cannot escape to infinity
since then \(\nabla u=0\) locally everywhere; a finite limiting
centre gives \(u=e_p\) by local continuity of translations in
\(H^1\) and the asymptotics at infinity, contradicting \(X<0\).
Translate a centre within twice the infimum to zero and dilate
to arrange
\[
 D_0=1,\quad D_p\ge1/2,\quad
 \int |b|^2\le8/K,\quad \int |u-e|^6\le C,\qquad
                         \lambda\le152 Z_p\quad\text{for all }p.     \tag{2}
\]
The fourth estimate is Sobolev's inequality; the difference decays
as \(O(1/|x|)\) at infinity. Unspecified integrals are over space.

Put \(\epsilon=K^{-1/48},\ L=\epsilon^{-1/81}\).
For Sections 2–4 use the **rescaled** field \(u(Lx)\), again called
\(u\), and its corresponding \(N,b\). Thus
\[
 \|b\|_2\le C\epsilon^{24},\quad
 \int|u-e|^6\le C L^{-3},\qquad
 \|N\|_{L^2(B_R)}\le C\sqrt R\quad(R\ge1).                         \tag{3}
\]
The last bound follows from \(D_0=1/L\) in these coordinates.

## 2. Testing the transverse gradient along negative rays

Let \(P=I-u\otimes u,\ A=N-\sigma P/2\). For each component and
smooth scalar \(\varphi(x,v)\) supported in \(|x|\le10\) for
\(v\in S^2\), we claim
\[
              \left|\int A_{ij}\varphi(x,u)\right|
                   \le C\epsilon^4\|\varphi\|_{C^1}.                \tag{4}
\]
The derivatives in \(v\) can be taken tangentially. For a compactly
supported bounded \(H^1\) scalar \(F\),
\[
 \left|\int A_{ij}\,u\cdot\nabla F\right|
       \le C\int |b|(|\nabla F|+|N||F|).                           \tag{5}
\]
Indeed with divergence acting on the transport index,
\[
 \operatorname{div}(uN_{ij})=\partial_j b_i+(\sigma N-N^2)_{ij},
 \quad \operatorname{div}(u\sigma)=\operatorname{div}b+
                                      \sigma^2-\operatorname{tr}N^2 .
\]
These product identities follow by mollification. In a frame with
last axis \(u\), \(N\) has upper blocks \(M,b_\perp\) and bottom
row zero. By the two-dimensional characteristic identity,
\(\sigma N-N^2-(\sigma^2-\operatorname{tr}N^2)P/2=O(|N||b|)\).
Test the second identity with \(P_{ij}F/2\) and subtract from
the first tested with \(F\); \(u\cdot\nabla P=O(|b|)\).
This proves (5), with the bounded Sobolev tests justified by
bounded smooth approximation converging a.e. and in \(H^1\).

Normalize the test norm to one and set
\[
 \Psi(x,v)=-\int_0^\infty\varphi(x+sv,v)\,ds .
\]
Then \(v\cdot\nabla_x\Psi=\varphi\), and on \(B_{2R}\)
\(|\Psi|+|\nabla_x\Psi|\le C,\ |\nabla_v\Psi|\le CR\), since the
ray visits the support for bounded length. Take
\(F=\chi_R(x)\Psi(x,u)\) in (5), cutting off from 1 on \(B_R\)
to 0 outside \(B_{2R}\) with gradient \(O(1/R)\).
By (3) the right side is at most \(C\epsilon^{24} R^{3/2}\);
the chain-rule error involving \(A_{ij}\nabla_v\Psi\cdot b\)
has the same bound. On the cutoff annulus, \(\Psi(x,u)\ne0\)
requires \(x\cdot u<0\) for \(R>20\). This set has volume at
most \(C\) by (3). The cutoff error is therefore at most
\(C R^{-1}\|N\|_{L^2(B_{2R})}\le C R^{-1/2}\).
Taking \(R=\epsilon^{-8}\) proves (4).

## 3. Nearly one-dimensional signs

Use probability surface measure \(d\xi\) on \(S^2\). Write
\(\chi_\xi(x)={\bf1}_{u(x)\cdot\xi>0}\). There are binary functions
\(f_\xi(t)\), measurable jointly, with
\[
 E_\xi=\int_{B_4}|\chi_\xi(x)-f_\xi(x\cdot\xi)|\,dx,\qquad
                         \int E_\xi\,d\xi\le C\epsilon.             \tag{6}
\]
To prove this let \(H_\epsilon\) be a smooth step from 0 to 1 in
\([-\epsilon,\epsilon]\), derivatives of orders 1,2 bounded by
\(C/\epsilon,C/\epsilon^2\). Smooth \(H_\epsilon(u\cdot\xi)\)
also in space by a unit-mass mollifier of radius \(\epsilon\),
obtaining \(g_\xi\). Its mean \(L^1(B_7)\) difference from
\(\chi_\xi\) is \(O(\epsilon)\): the transition belt has direction
measure \(\epsilon\) at each point, and the mean spatial gradient
before convolution is bounded in \(L^1(B_8)\) by \(C\int_{B_8}|N|\).

For a unit \(a\perp\xi\), before convolution the derivative is
\[
 H_\epsilon'(u\cdot\xi)
       [\xi^T A a-\tfrac12\sigma(u\cdot\xi)(u\cdot a)] .
\]
The second term has mean \(L^1(B_8)\) norm \(O(\epsilon)\) by the
same belt estimate. After convolution the first term has
\(L^1(B_7)\) norm at most \(C\epsilon^2\) for **each** direction:
test against any scalar bounded by one supported in \(B_7\),
move the convolution to this test, and apply (4) with the smoothed
test times \(H_\epsilon'(v\cdot\xi)\). Its \(C^1\) norm is
\(O(\epsilon^{-2})\). Thus the mean transverse gradient norm is
\(O(\epsilon)\). Apply the disk \(L^1\) Poincare inequality on
the sections of the cylinder \(|x\cdot\xi|\le4,\
|x-(x\cdot\xi)\xi|\le4\) inside \(B_7\); round the sectional
averages at \(1/2\). Rounding at most doubles the error relative
to a binary function. This proves (6).

## 4. From slices to one centre

We show that for some \(|p|\le1/16\),
\[
                        \int_{B_{1/4}}|u-e_p|\le C\epsilon^{1/9}.    \tag{7}
\]
First take an orthonormal pair \(\xi,\eta\) and put
\(\zeta=(\xi+\eta)/\sqrt2\). In coordinates \(t=x\cdot\xi,\
s=x\cdot\eta\), set \(f=f_\xi,\ g=f_\eta,\ h=f_\zeta\).
On \([-2,2]^2\) the area where
\[
                  f(t)=g(s)\ne h((t+s)/\sqrt2)
\]
is at most \(C(E_\xi+E_\eta+E_\zeta)=:D\). Indeed thicken the
square by the interval \([-1,1]\) in its normal direction inside
\(B_4\); the three true signs cannot violate the displayed
implication that equal input signs give the same sum sign.

For \(0<d<1/2\) let \(I(d)\) be the length of the set of \(t\)
with \(t,t+d\in[-1/4,1/4]\) and \(f(t)=1,\ f(t+d)=0\).
Let \(J(d)\) count by length the \(s\) with \(s,s+d\in[-2,2]\)
and \(g(s)=0,\ g(s+d)=1\). Then \(I(d)J(d)\le2D\), since
\((t,s+d)\) and \((t+d,s)\) have the same sum and one must
violate the sign rule.

If \(E_\eta\) is smaller than an absolute constant and \(L\) is
large, \(J(d)\ge d/2\) simultaneously for all such \(d\).
Indeed on \([-2,-1/2]\) the integral of \(g\), and on \([1/2,2]\)
that of \(1-g\), are bounded by \(C(E_\eta+L^{-3})\):
use a transverse unit disk, where the radial sign has a uniform
margin, and (3). For \(l\in[-2,-1]\), \(r\in[1,2]\),
\[
 J(d)\ge\int_l^{r-d}(g(s+d)-g(s))\,ds
            =\int_{r-d}^r g-\int_l^{l+d}g .
\]
Averaging \(l,r\) gives the claim. If \(E_\eta\) is larger,
the trivial bound suffices. In either case
\(\int_0^{1/2} d I(d)\,dd\le C D\).

Choose \(a_\xi\in[-1/4,1/4]\) so the step
\({\bf1}_{t>a_\xi}\) has the same integral as \(f\) on that
interval. If the mass of ones to its left is \(m\), the mass
of zeros to its right is also \(m\). These inversions alone
contribute at least \(m^3\) to the last weighted integral:
on each side the distance moment is at least \(m^2/2\).
Thus \(2m\le C D^{1/3}\). Averaging over rotated frames, all
three directions have uniform marginal distribution. By (6)
and Jensen,
\[
 F_\xi=\int_{B_{1/4}}
     |\chi_\xi-{\bf1}_{x\cdot\xi>a_\xi}|,\qquad
                      \int F_\xi\,d\xi\le C\epsilon^{1/3}.           \tag{8}
\]

Choose an orthonormal basis \(\xi_i\) with
\(\sum_i F_{\xi_i}\le C\epsilon^{1/3}\) by averaging, and with
the zero sets of \(u\cdot\xi_i\) null by Fubini. Put
\(p=\sum_i a_{\xi_i}\xi_i\). Each \(|a_{\xi_i}|<1/32\) for
small \(\epsilon\): otherwise on the slab with signed axial
coordinate between \(1/64\) and \(1/32\) in the direction of
the shift, inside \(B_{1/4}\), the step opposes the radial sign
with a fixed radial margin, contradicting (3) and (8) for the
chosen basis. In particular \(|p|\le1/16\).

For any \(\xi\) put \(q=|a_\xi-p\cdot\xi|\). If the threshold
is above \(p\cdot\xi\), in the octant based at \(p\) with signs
of the coordinates of \(\xi\), take a cube of side \(q/8\)
starting at \(p\). It lies in \(B_{1/4}\) since \(q\le5/16\).
Except for the basis errors, \(u\cdot\xi>0\) there, while the
shifted step is zero. For a lower threshold use the opposite
octant and reversed signs. Hence
\[
                 (q/8)^3\le F_\xi+\sum_i F_{\xi_i}.
\]
The volume between the two parallel cuts in the ball is at most
\(Cq\); averaging gives mean sign disagreement with \(e_p\) at
most \(C\epsilon^{1/9}\). For two unit vectors the probability
of sign disagreement is their angle divided by \(\pi\), controlling
their Euclidean distance. This proves (7).

## 5. Returning to the original scale

Inside \(B_{1/4}\) the bad set for \(p\) has volume at most
\(C\epsilon^{1/9}\) by (7). Its integral of \(r_p^{-2}\) is
at most \(C\epsilon^{1/27}\), by splitting at radius equal to
the cube root of the volume. Outside \(B_{1/4}\), \(r_p\ge3/16\)
and \(|e-e_p|\le2|p|/|x|\le1/2\); the bad set therefore
requires \(|u-e|\ge\sqrt{.4}-1/2>0\). Its weighted contribution
is \(O(L^{-3})\) by (3). Undoing the dilation, (2) now gives
\[
              \lambda\le C L(\epsilon^{1/27}+L^{-3})
                       \le C\epsilon^{2/81}=C K^{-1/1944}.
\]
This was necessary for any strictly negative excess at
\(0<\lambda\le1\). Monotonicity in twist and the definition
of the threshold give (1).
