# Local audit of the general-material extension

This is the implementing agent's derivation and regression audit, not a new
independent committee review. Earlier committee reports cover the fixed-pair
core. The native arithmetic kernel and geometry checker are unchanged.

## Model and stability

Admissible parameters satisfy rho>0, E>0, -1<nu<1/2. Thus
mu=E/[2(1+nu)]>0 and K=E/[3(1-2nu)]>0. Lambda=K-2mu/3 may be negative.
The energy on a symmetric strain is 2mu|dev epsilon|²+K|tr epsilon|²,
so all such material pairs have positive strain energy. Normalizing by
positive mu_A and rho_A preserves stability and relative bandwidth.

## Places where fixed positive lambda had mattered

1. The old comparator used min(lambda), min(mu). Combining these minima
   across phases need not give a stable tensor for auxetic inputs. The new
   comparator uses min(K), min(mu), max(rho), all positive. Its two transverse
   branches use mu_min/rho_max; the longitudinal branch uses
   (K_min+4mu_min/3)/rho_max. The strain-energy decomposition proves the
   required form comparison. The longitudinal coefficient exceeds the shear
   coefficient, so the existing finite Fourier search radius remains valid.
2. Homotopy transport now compares K and mu ratios, rather than lambda
   ratios. Positive K and mu stay positive under the existing affine Lamé
   interpolation. The energy and mass inequalities retain their direction.
3. The modified free-cell form satisfies, pointwise for s<=min(mu),
   b_s-s|grad U|²=2(mu-s)|dev sym grad U|²+(K+s/3)|div U|²>=0.
   Its interpolation constant therefore remains valid even if lambda+s<0.
   The all-k null-Lagrangian identity only needs global constant s.
4. The stress compliance denominator 3lambda+2mu=3K stays positive.
   The complementary proof is unchanged. Independent complex stress/field
   quadrature exercises a negative-lambda pair at an intermediate stage.
5. The rank-one strain energy is
   mu|v|²|h|²+(lambda+mu)|v.h|². Since lambda+mu=K+mu/3>0,
   the existing Lipschitz coefficient max((lambda+2mu)/rho) remains valid.

## Input binding and scope

Material instances are external to the design and certificate. The parser
rejects unstable values, floats, Boolean numerical values, wrong units/keys
and a wrong number of phases. Each accepted receipt contains exact material
values and a hash independent of names. Both verifier branches and local
matrix caches use the supplied pair. Caches do not persist across pairs.
The bulk/shear corrections apply to both constituent stages.

All code defaults retain the epoxy/WC instance for compatibility. The public
general-case command and suite helper pass the evaluator instance explicitly.
A full reference replay confirms the classical geometry still passes at 1/50;
using identical constituents rejects that same positive-gap certificate.

The homogeneous no-gap path checks exact equality of both normalized triples.
For an identical pair the continuum is uniform, and a transverse plane wave
with |q|=omega*sqrt(rho/mu) exists at every omega>0. Folding q by a reciprocal
vector gives a Bloch eigenmode for any chosen lattice. Hence every possible
positive frequency interval contains spectrum, independently of the labeling
geometry. The zero-gap path is rejected for unequal pairs.

A positive-gap certificate only checks one material input. The method source,
reproducibility record and coverage across inputs are scientific deliverables;
the suite helper cannot prove universal performance or global optimality.
It lists missing outputs and rejected certificates rather than dropping them.
No positive gap is inferred from an ordinary numerical spectrum, and no
absence theorem is inferred from a failed search or an exhausted budget.

## Evidence and limits

See `trials/unit-tests-material-generalization.txt` (36 passing tests),
`trials/material-generalization-replay.json` and the new CLI logs.
The synthetic near-incompressible, auxetic and high-contrast cases test
parameter handling and forms; they are not accepted positive-gap solutions.
The general design method itself remains the open problem.
