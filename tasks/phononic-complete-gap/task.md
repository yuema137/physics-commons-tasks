# A general method for designing complete elastic band gaps from two materials

## Physical background

Vibration can carry energy through a solid as an elastic wave. Such waves can
transmit machinery vibration along a supporting structure or carry ultrasonic
signals through a component. In a longitudinal wave, displacement is parallel
to the direction of propagation in a homogeneous isotropic solid; in a
transverse wave, displacement is perpendicular to that direction. These motions can couple in a heterogeneous
structure, so controlling one polarization or direction need not control the
others.

A periodic composite repeats a material pattern in three spatial directions.
The two constituents are specified by their density, Young's modulus and
Poisson ratio. Waves reflect and transmit at their interfaces.
Interference between waves scattered by different interfaces, together with
local motions of the structure, changes the frequencies that can propagate.
Consequently, the spatial arrangement matters even when the constituent
materials are fixed.

For some arrangements, there is a frequency interval with no elastic Bloch
eigenmode at any real wave vector. This is a **complete band gap**. It covers
all propagation directions and all displacement polarizations. A gap seen only
along one direction or for one polarization can still leave other routes for
elastic-wave propagation.

Wide complete gaps provide a useful design target for structural vibration
control, elastic-wave filters and ultrasonic devices. In a finite specimen,
gap-frequency motion can penetrate as a spatially decaying field, and its
transmission also depends on specimen thickness and boundaries. This task
studies the bulk spectrum of the infinite periodic material, providing a
common property with which to compare different designs.

## Research objective

Develop a reusable design method that takes the properties of **any given pair
of stable isotropic linear-elastic solids** and chooses a three-dimensional
periodic arrangement with as wide a certified relative complete band gap as
possible. The same method must accept different material inputs and may adapt
its geometry, search strategy and proof parameters to those inputs. An
explanation of how material contrast influences the chosen structures is part
of the scientific contribution.

A design consists of a repeat cell and three translation vectors: copying the
cell by their integer combinations fills space. Choose material proportions,
lattice vectors, and the shapes and connectivity of the material regions.
Oblique cells, multiple inclusions, asymmetric patterns, connected networks
and larger repeat patterns are allowed. The gap may lie between any adjacent
bands. Neither a fixed geometry for all pairs nor a fixed small design grid
is prescribed.

The physical model is three-dimensional, lossless, small-strain isotropic
linear elasticity with perfectly bonded interfaces. The two solids fill the
cell. Within this model, each phase is specified completely by density rho,
Young's modulus E and Poisson ratio nu. Admissible inputs satisfy
`rho>0`, `E>0`, `-1<nu<1/2`, including negative Poisson ratios. Voids, fluids,
material anisotropy, dispersion, prestress and damping require other models.

The research aim is a method that adapts across the material domain. The
checked construction problem and the broader research contribution have
separate deliverables:

| Contribution | Deliverable | Evaluation |
|---|---|---|
| Certified construction, the main task | For a given external material pair, a geometry, a gap interval and a certificate | The checker verifies the continuous gap; compare certified relative widths for the same input pair. |
| Reusable design method | A runnable program, complete cross-material results and an explanation of how the structure responds to the parameters | Replay the same program on stated inputs and assess coverage, cost and physical insight. Each positive-gap result is checked separately. |
| Uniform performance theorem, a separate proof problem | A parameter-domain partition, certified reference designs and exact transfer bounds | The [uniform proof checker](proof-task/task.md) proves a bandwidth guarantee at every real point in the stated domain. |

A certified construction can be submitted on its own. A reusable-method
submission additionally supplies the program and complete case record.
Neither construction acceptance nor method evaluation requires a global
optimality proof. The separate [uniform guarantee problem](proof-task/task.md)
now has a concrete theorem and script checker: the selected design has
relative gap at least G for every real material parameter in an externally
specified box. A globally optimal method over all materials would require a
stronger, separately formulated theorem.

## Performance

For each material instance with a positive-gap claim, submit a geometry and a certified open interval `(a,b)`, with `0<a<b`, containing
no Bloch eigenfrequency. Its relative bandwidth is

    g = 2 (b-a)/(b+a).

The score measures the blocked frequency span relative to its center
frequency. For example, solely to illustrate the metric, intervals of
100–200 kHz and 200–400 kHz both have relative width 2/3. In this model,
doubling every length of a structure halves the corresponding frequencies.
Its relative gap therefore stays the same, so a uniform size change alone
cannot improve the score.

The endpoints can lie
strictly inside a larger gap. You do not have to determine exact band edges or
prove that no other geometry performs better. The gap may occur between any
two adjacent bands, not a prescribed pair.

## Material inputs, units and the homogeneous limit

The evaluator supplies the two material parameter sets in a separate
`instance.json`, with density in kg/m³, Young's modulus in GPa and dimensionless
Poisson ratio. Material indices A and B refer to this input. The designer
chooses the arrangement, not replacement material constants. Exact integers
or rational/decimal strings define the mathematical input; no measured wave
transmission data are required.

The elastic moduli used in the equations are

    mu = E/[2(1+nu)],   K = E/[3(1-2nu)],   lambda = K-2mu/3.

The checker normalizes material A's shear modulus and density to one. Use
normalized angular frequency omega. With reference length L0 in metres, the
physical frequency in Hz is
`omega*sqrt(mu_A_SI/rho_A_SI)/(2*pi*L0)`. Relative bandwidth is unchanged.
There is no fixed volume fraction or frequency window.

For relative-gap design, common stiffness and density scales can be removed.
The independent material inputs can consequently be expressed as
`E_B/E_A`, `rho_B/rho_A`, `nu_A`, `nu_B`. The method should investigate how
structure changes across these four quantities. Absolute scales still matter
when converting the chosen gap to physical frequency.

A positive gap is not guaranteed for every input. If both parameter triples
are identical, the medium is uniform regardless of the labeled arrangement.
At every positive frequency it admits a real plane wave, so no complete gap
exists and the optimum relative width is zero. The checker recognizes this
case exactly. If the two phases share shear modulus and density, transverse plane waves
also propagate at every positive frequency even when bulk moduli differ:
their divergence is zero, so the bulk-modulus contrast does not affect them.
The current zero-gap certificate recognizes the identical-triples special
case. For other inputs, failure to find or certify a gap is reported as an
unresolved case, not as a proof that the optimum is zero.

The retained calibrated reference pair is:

| Material | Density (kg/m³) | Young's modulus (GPa) | Poisson ratio |
|---|---:|---:|---:|
| Epoxy | 1180 | 4.3438 | 0.3679 |
| Tungsten carbide | 13800 | 387.5559 | 0.3459 |

These exact decimal values come from Lu et al. (2017) and define
`instances/epoxy-wc.json`. Additional synthetic parameter sets test negative
Poisson ratios, near-incompressibility, high contrast and the homogeneous
limit. They are not claims about measured substances or known positive gaps,
and they do not restrict the allowed material domain.

## Geometry

Supply three linearly independent rational lattice vectors and a finite,
conforming tetrahedral partition of the corresponding periodic cell. Vertices
are given in fractional cell coordinates. Every tetrahedron is assigned one
of the two materials. Opposite faces have matching triangulations. The
partition specifies the actual polyhedral material geometry, not an
approximation whose error is ignored.

There is no scientific cap on the number of tetrahedra, inclusions, handles,
or field degrees of freedom. Refining a partition can represent more complex
geometries and more accurate certificates. The implementation has configurable
time, work, and input-size budgets. Exhausting them leaves a claim unresolved.
Curved interfaces may be studied through explicitly specified polyhedral
designs; a certificate for one such design refers to that design.

## Verification

The wave vector describes how the phase of a wave varies in space.
Bloch theory represents a displacement field as `exp(i*k.x)*v(x)`, where the
amplitude `v` is periodic on the repeat cell. Let `C(x)` be the isotropic
elasticity tensor determined by the material at x, and let `rho(x)` be its
density. For each real wave vector `k`, an eigenfrequency `omega` has a nonzero
periodic amplitude `v` satisfying the continuous weak eigenproblem

    integral epsilon_k(v)* : C(x) : epsilon_k(w)
        = omega^2 integral rho(x) v* . w,
    epsilon_k(v) = sym(gradient(v) + i v tensor k).

The equation must hold for every periodic test displacement `w` with
square-integrable first derivatives. The star denotes complex conjugation,
and `sym` takes the symmetric part of a matrix. The weak formulation expresses
the perfectly bonded interface conditions without differentiating a material
coefficient across its jump.

All eigenvalues are ordered with multiplicity. In particular, the three
translation modes at `k=0` remain in the ordering.

Choose an integer `j>=1`. Your certificate must prove, throughout a reciprocal
fundamental region,

    omega_j(k) < a < b <= omega_(j+1)(k).

One certificate uses exact rational displacement and symmetric-stress fields
to bound the continuous eigenvalues at selected wave vectors. A proven bound
on how fast frequencies can change with `k` extends these bounds over boxes.
A binary partition covers a box containing a full reciprocal fundamental
region, so directions between samples are checked as well.

A second certificate compares a cell with its exterior fixed against a
mathematically modified free-cell problem. These give an upper and a lower
bound on the periodic frequencies for every propagation direction at once.
The lower calculation includes an explicit bound on the error from the
finite mesh. The modification and the proof are in
[docs/cell-bracket.md](docs/cell-bracket.md).

Ordinary numerical eigensolvers can generate trial answers. Acceptance uses
rational geometric checks, exact polynomial integrals, and proved matrix
inequalities. The optional native accelerator checks a guaranteed
backward-error bound for its own factorization. A numerical eigenvalue or a
claim that a mesh has converged is insufficient. The mathematical
justification starts in [docs/verification.md](docs/verification.md).

## Submission and reference control

For the main construction task, submit `structure.json` and `certificate.json`
for the external material instance. These files are sufficient for the
independent gap check.

For a reusable-method contribution, also submit the design program, running
instructions, an account of the method and a complete record of all material
instances attempted. Use the interface

    python3 method/design.py --instance INSTANCE_JSON --output OUTPUT_DIRECTORY

The program reads the externally supplied pair and writes `structure.json`
and `certificate.json`, following [docs/format.md](docs/format.md). It may use
numerical solvers or search internally; the independent checker verifies its
outputs without executing the submitted design program:

    python3 verifier/check.py OUTPUT_DIRECTORY --instance INSTANCE_JSON

Record the design time, computing resources and random seeds, if any. For a
chosen evaluation suite, run the same program and configuration on every
listed case. Report all cases, including failures and exhausted budgets.
More material inputs may be added without changing the physical problem.
Performance is reported separately for each material pair; a width for one
pair is not a competing score for a different pair. A finite suite checks the
listed designs and demonstrates transfer; it does not prove universal or
global optimality. See [docs/general-method.md](docs/general-method.md) for
the method contract and [instances/review-suite.json](instances/review-suite.json)
for a starting suite, not a closed benchmark domain. The full isolated replay
and fresh-material workflow is in [docs/method-evaluation.md](docs/method-evaluation.md).

An unoptimized classical cube-inclusion control has passed the main checker
with a certified relative bandwidth of 1/50 (2%). It is a verification
control, not a new design discovery or a claim that the entire physical gap
is only 2% wide. Published numerical optimized widths are useful comparisons
but do not automatically constitute certificates for this checker. For each material pair the task
asks for the widest certified gap; no performance levels or global
optimality proof are required. See [STATUS.zh.md](STATUS.zh.md) for replay
and review status.

## References

- Lu, Yang, Guest and Srivastava, *3-D phononic crystals with ultra-wide band
  gaps*, Scientific Reports 7, 43407 (2017).
  https://www.nature.com/articles/srep43407
- Hoang, Plum and Wieners, *A computer-assisted proof for photonic band gaps*
  (2008). This supplies a precedent for rigorous wave-vector coverage, in a
  different, scalar photonic model.
  https://publikationen.bibliothek.kit.edu/1000007941/246229
- Vejchodsky, *Flux reconstructions in the Lehmann–Goerisch method for lower
  bounds on eigenvalues*. The complementary-energy method is adapted and
  derived for the elastic model in the verification document.
  https://arxiv.org/abs/1801.02561
