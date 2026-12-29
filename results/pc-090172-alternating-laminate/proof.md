# A deeper alternating laminate for the transverse MC support

**Partial result.** For the [three-dimensional problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-090172/) with \(a=-4+i,\ b=4+3i,\ f=2/5\), I obtain
\[
 H_* \ge H(z)>0.254331280964.
\]
This improves the certified 0.254140543 lower bound of [Q. Qian, witness 2](https://github.com/OpenRSI-Foundation/physics-commons/issues/2296). It gives neither an improved upper bound nor a reduction to laminates. The exact supremum remains open.

## Construction and admissibility

Use triples \((f,x,y)\) recording the phase-a fraction and entries 2 and 3 of a diagonal tensor. For a laminate normal to coordinate \(j\) with second constituent share \(p\), take the arithmetic mean \(A_p(u,v)=(1-p)u+pv\) of the fractions and of each tangential entry, and the harmonic mean \(B_p(u,v)=1/A_p(1/u,1/v)\) of the normal entries. Indeed tangential fields and normal flux are constant across layers. Positive imaginary parts are preserved by both means, so no denominator vanishes. Entry 1 need not be tracked: it never feeds into the other entries. Write \(S(f,x,y)=(f,y,x)\), implemented by interchanging coordinates 2 and 3.

These operations apply in the periodic closure at the indicated fractions. For clarity, start with finite periodic cells for the two children. Give each slab its prescribed rational width and tile it with the corresponding cell scaled by \(1/N\), with \(N\) a multiple of the width denominators. The total amount is exact at every such \(N\). As \(N\) increases, periodic homogenization in each open slab gives the piecewise constant child tensors. This uses the usual local periodic homogenization theorem: after multiplication by \(-i\), the real part of the scalar coefficient is at least 1 and its modulus is uniformly bounded (equivalently use the coercive real two-component system). More explicitly, the periodic correctors are bounded in \(H^1\) and the fluxes in \(L^2\); the local constitutive law identifies their weak limits off the interfaces, hence almost everywhere. The global divergence equation passes to the limit and uniqueness fixes the mean flux. For children in the closure, first take this limit with fixed approximants, then let the approximants converge: the layer problem depends continuously on the two constant tensors by coercivity. A diagonal sequence gives the asserted torus closure. Pure phases start the induction; all widths below are rational. This is the separated-scale laminate construction (see also G. W. Milton, *The Theory of Composites*, [Ch. 9](https://doi.org/10.1017/CBO9780511613357)).

## Finite specification

The method builds on the multilevel chains in [Qian's pinned materials](https://github.com/QingyunQian/OpenProblemHunter/tree/425c82b0a977f232ae6f7b662298d8c910676180/problems/PC-090172-uniaxial-permittivity-laminates-barriers), for the direction specified in [the proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/1906) based on [Deshmukh and Milton](https://arxiv.org/abs/2507.09398v1). Here a regular tree permits one independently tunable swapped child at each step, with relative rather than absolute weights. The successive step counts from root to leaves are \(24,8,4,3,2,0\). I optimized these weights by reverse differentiation and depth-scaled L-BFGS-B, then rounded and pruned zero-share children. The search is not part of the proof.

`tree.json` (SHA-256 `356cea5e3e9faf443f630c489f0970c99bd7a0b2b7d2fe78cd4d113f90eae960`) specifies the entire witness. Every integer weight means that integer divided by 100000. Read each node as `[p, [r,t,child], ...]`:

1. Start with phase-a share \(p\) in a simple laminate normal to 3, i.e. \((p,A_p(b,a),B_p(b,a))\).
2. For each step in order, laminate the current state with the swapped child \(S(\mathrm{child})\) at share \(r\), normal to 1. Both transverse entries therefore mix arithmetically. Skip this part if \(r=0\) and the child is null.
3. In that same step laminate the result with pure \(b\) at share \(t\), normal to 3. Only the last root step has null \(t\): if the fraction just before this operation is \(g\), set \(t=1-(2/5)/g\). Exact arithmetic gives \(0.05227<t<0.05228\), so this is a positive dilution to precisely \(2/5\).

Finally laminate the root with its swapped copy in equal shares normal to 1. The fraction stays fixed and the resulting tensor is \(\operatorname{diag}(\lambda,z,z)\) with \(z=(x+y)/2\). A path crosses at most \(2(24+8+4+3+2)\) step operations, one initial simple laminate and one final symmetrization, hence rank at most 84.

## Exact projection

Run `python3 -B verify.py` beside `tree.json`. Complex numbers are Gaussian integer quotients, so inversion exchanges numerator and denominator. All fraction comparisons are exact. With \(M=(-22+46i)/13,\ C=(244+3071i)/485,\ d=C-M\), subtracting \(M\) instead of the midpoint does not change the real projection since \(d/(2id)\) is imaginary. Thus
\[
 H(z)=\frac{\Re d\,\Im(z-M)-\Im d\,\Re(z-M)}{|d|^2}.
\]
The strict enclosures, in units of \(10^{-12}\), are

|quantity|lower endpoint|upper endpoint|
|---|---:|---:|
|real part of \(z\)|-1297268144434|-1297268144433|
|imaginary part of \(z\)|5503510722645|5503510722646|
|\(H(z)\)|254331280964|254331280965|

The comparison is for a realizable limiting tensor, not for an abstract spectral relaxation or a sampled fit to a conjectured boundary.
