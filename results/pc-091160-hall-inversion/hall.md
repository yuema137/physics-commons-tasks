# An alternating laminate giving isotropic Hall inversion below contrast 35.1142

**Partial result.** For the [two-phase periodic problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-091160/) in three dimensions,
$$
25\ \le\ k_c\ <\ \frac{175571}{5000}=35.1142 .
$$
The new part is the upper bound. The lower bound and the passage from trace inversion to an exactly isotropic cell are due to Xinglang Zhang and Zhiqing Cui, [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/10337), [fixed proof, §§3–13](https://github.com/DelicateNorman/isotropic-hall-inversion/blob/dffec65f48e4e89f1589e9b866a7abe9578bee49/proof.md). Their four-interface example, based on [Kern, §IV](https://arxiv.org/abs/2310.08404v2), gave an upper endpoint near 53.17556. The construction below uses **49 binary interfaces in a hierarchy**, not 49 parallel layers. It is not an optimality claim even among laminates.

## Field rule

Write $L=(I,0)$, $H=(kI,I)$ for the poor and good phases, respectively, in zero-field conductivity and first-order Hall conductivity coordinates. Let $M(U,V;p,n)$ denote a laminate of $U=(A,S)$ and $V=(B,T)$, with first fraction $p$, second fraction $q=1-p$, and normal $n$. Define
$$
d=n^T(qA+pB)n,\quad Z=nn^T(B-A)/d,\quad F=I+qZ,\quad G=I-pZ .
$$
These are the two local field loadings for imposed identity mean: tangential jump vanishes, $pF+qG=I$, and $n^TAF=n^TBG$. For a single laminate one obtains the periodic potentials by integrating the mean-zero alternating normal corrections as functions of $n\cdot x\bmod 1$ for integer $n$. The homogenized pair is
$$
M=\left(pAF+qBG,\quad p\,\operatorname{cof}(F)^T S+q\,\operatorname{cof}(G)^T T\right).
$$
Indeed for the perturbation $[Se]_\times$ in a layer with applied magnetic field $e$, testing against the unperturbed fields gives the first variation by congruence; $F^T[v]_\times F=[\operatorname{cof}(F)^T v]_\times$. No coaxial assumption is made.

The recursion is in the closure of periodic responses at fixed contrast. We invoke the composition result of Zhang and Cui §§8–10: with constant coarse loadings in polyhedral regions satisfying the interface equations, successively finer periodic realizations give the composed tensors. In particular this includes the cofactor average, since the corrector error tends to zero in $L^2$ and the minors are quadratic. Fractions average linearly.

## The ladder and the certificate

Start with $C_0=H$. In order, take the 16 rows $(a,x,z,b,c,u,v)$ of the integer table `DATA` in the accompanying **hall.py**. With $D=10000$ use
$$
U_j=M(L,C_{j-1};a/D,(x,0,z)),\quad
V_j=M(L,H;b/D,(0,1,0)),\quad
C_j=M(U_j,V_j;c/D,(u,0,v)).
$$
The normals of the low-phase additions and of the joins rotate in the same plane; the freshly introduced two-phase branch has a transverse normal at every step. This repeats, rather than merely retunes, the low-layer and transverse-branch operations. Close the ladder by
$$
X=M(C_{16},L;10^{-8},(-9989,0,-466)).
$$
The small positive final fraction is part of the certificate. To explain the design, if the core is $(A,S)$ and the closing fraction is $p$, the resulting Hall trace divided by $p$ is
$$
\frac{|n|^2\operatorname{tr}S+(1-p)n^T(A-I)S n}
{n^T((1-p)A+pI)n}.
$$
This follows by expanding the transposed cofactor of the rank-one correction. The numerator at $p=0$, normalized by $|n|^2$ and the core's good-phase fraction, was used as a search objective. The actual sign check never substitutes a zero fraction.

Run `python3 -B -IS -W error hall.py` with standard-library Python. At $k=175571/5000$ it checks by fractions that
$$
0<f_X<1,\quad 1<\operatorname{tr} A_X/3<k,\quad
-5\cdot10^{-17}<\operatorname{tr}S_X/3<-4\cdot10^{-17}.
$$
The small sign is decided before conversion to floating point. For orientation the three numbers are approximately $2.95028009\cdot10^{-9}$, $1.00000001724848$, and $-4.89189844\cdot10^{-17}$. The same tree at $35.1141$ has **positive** Hall trace, a control and not an exclusion for other geometries.

At every node the program also checks the magnetic derivative using a different formula. For nonsymmetric inputs the effective conductivity is $pA+qB-pq(A-B)nn^T(A-B)/d$. For each Cartesian magnetic direction $e$ substitute derivatives $[Se]_\times,[Te]_\times$. The derivative of $d$ vanishes by skew symmetry. The two differentiated numerator terms are checked entry by entry against the skew matrix from the cofactor recursion. A separate leaf expansion at the target contrast gives 50 leaves, with the weighted mean loading and mean cofactor both equal to $I$, the energy matrix equal to $A_X$, and the same active cofactor trace.

## Why the sign holds in an exactly isotropic periodic cell

The pair $X$ itself need not be isotropic. We apply Zhang and Cui §§11–12, based on Schulgasser averaging, as follows. Diagonalize $A_X$ by proper rotation in the closure. Successive equal mixtures with half-turned copies about axes 1 and 2 leave $A_X$ fixed and remove off-diagonal Hall entries. Exchanging two slots by a quarter turn and laminating normal to the untouched axis gives plain arithmetic averaging of both diagonal lists because the normal rows of the conductivities agree. Average slots 1 and 2 equally, mix with the copy exchanging 1 and 3 with weight $1/3$ on that copy, then average 2 and 3 equally. This gives both scalar tensors in the closure, with their own respective traces divided by three.

Finally tile the centered torus cube by the 24 images of a fundamental polyhedral sector under proper signed permutations. Insert rotated copies of a common periodic approximant with the same integer refinement in every sector. Every resulting indicator is invariant under that group, so **both** effective tensors are exactly scalar by covariance, even before taking limits. The common limiting coarse field is the identity with constant scalar flux. The cited composition estimate gives a diagonal sequence converging to the scalar pair; therefore sufficiently late finite members have strict negative Hall scalar and nontrivial fraction. No numerical bound on the scale separation is required or asserted.

Keeping such a symmetric indicator fixed preserves isotropy at nearby contrasts. Its corrector is continuous in $L^2$ by ellipticity and subtraction of the weak equations, hence its Hall scalar is continuous. Thus inversion also occurs at some strictly smaller contrast. The other endpoint follows from the cited necessary condition $(1-f)(k-1)>24$. The remaining interval cannot be excluded by this construction.
