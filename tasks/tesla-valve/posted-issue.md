### Origin

Newly posed from my own research

### Field

Fluid mechanics; passive fluidic devices, continuum shape optimization and verified computation.

### Statement

A Tesla valve has fixed walls and no moving parts. Its shape can make fluid harder to push backward than forward. Design a channel that produces a large backward-to-forward pressure-drop ratio at equal flow magnitude, while keeping the forward pressure drop within a fixed budget.

**Geometry and operating condition.** Use a two-dimensional incompressible Newtonian fluid in a horizontal channel of height 2 and period 4. A design is any finite collection of simple, positive-area polygons with rational vertices in [0,4] × [0,2]. Their solid union repeats every 4 units. Obstacles may overlap, touch the walls or meet a periodic seam. There is no prescribed grid, vertex count or minimum feature size. All walls and solid surfaces impose zero velocity.

Choose a positive rational Reynolds parameter Re. It measures inertia relative to viscosity at the reference flow rate. Compare designs at the same Re; changing Re defines another operating condition. All lengths, fluxes and pressure drops below are dimensionless: the pressure budget 80 is not 80 Pa, and unit flux is not 1 litre/second.

**Continuum equations.** For signed flux t, find velocity u=(u_x,u_y), periodic pressure fluctuation p and constant mean driving pressure gradient g satisfying, in the fluid,

\[
-\Delta u+\mathrm{Re}(u\cdot\nabla)u+\nabla p=g e_x,
\qquad \nabla\cdot u=0.
\]

Velocity and p are 4-periodic horizontally. Total pressure is p−gx. Extend velocity by zero inside solids and require

\[
\int_0^2 u_x(x,y)\,dy=t\quad\text{for every }x.
\]

Velocity is continuous on the closed strip, twice continuously differentiable in the fluid, and has finite viscous energy per cell; p is continuously differentiable in the fluid and square-integrable per cell. The velocity and its first derivatives are square-integrable and are genuine weak derivatives: the usual integration-by-parts identities hold against periodic continuously differentiable scalar tests.

The same momentum equation must also hold in its standard weak form. If Ω is one fluid cell and ω(u)=∂_x u_y−∂_y u_x, then every admissible periodic, divergence-free, no-slip finite-energy test velocity w, including tests with nonzero flux, satisfies

\[
\int_\Omega\nabla u:\nabla w
+\mathrm{Re}\int_\Omega\omega(u)(-u_yw_x+u_xw_y)
=g\int_\Omega w_x.
\]

Here admissible tests are continuous, have actual first partial derivatives in the fluid representing their square-integrable weak derivatives, and satisfy the same periodic and no-slip kinematic conditions. These are equations and derivative identities, rather than assumed energy or uniqueness estimates. The supplied Lean definitions specify this class exactly.

**Which forward and reverse flows?** Use one continuous, locally unique primary steady branch t↦(u_t,p_t,g_t) for −1≤t≤1, passing through u_0=0 and g_0=0. Continuity is measured by

\[
d^2((u,g),(v,h))=\int_\Omega(|u-v|^2+|\nabla u-\nabla v|^2)+(g-h)^2.
\]

At every t, there must be positive flux and state neighbourhoods such that any actual steady solution at a nearby flux s, sufficiently close to (u_t,g_t), has the same velocity and mean gradient as (u_s,g_s). This gives the two directions a common branch-selection rule when several steady solutions coexist. The problem concerns steady flow; time-dependent stability and three-dimensional device performance are separate questions.

**Objective.** The forward and reverse pressure drops across one period are

\[
F=4g_1,\qquad R=-4g_{-1},\qquad D=R/F.
\]

Submit positive rational bounds F∈[F_lo,F_hi] and R∈[R_lo,R_hi], with F_hi≤80. The certified score is R_lo/F_hi, a guaranteed lower bound on D. Find shapes and proofs giving larger scores at a chosen Re, aiming in particular for D>1. An answer consists of an explicit geometry, operating parameter and certified pressure bounds; proving a global shape optimum is optional.

The materials accept `design.json` and a Lean proof `Candidate.solution : TeslaInstance.claim` of this complete continuum claim, including the branch. Input JSON and proof source each have an 8 MiB budget; geometry processing has 300 seconds. Each compilation has 600 seconds, two workers and a 4096 MiB memory limit; sequential kernel replays share 600 seconds. These execution budgets allow the geometric representation to grow with available computation.

### Best known result

The supplied classical reference is the empty straight channel at Re=1/100. Its family is u_t=(3t y(2−y)/4,0), p_t=0 and g_t=3t/2. The complete primary-branch claim has been proved and accepted by the public checker: F=R=6 and D=1 exactly, including branch continuity and local uniqueness. All 20 local proof/instance/audit modules passed independent Lean-kernel replay, using only the standard foundational axioms.

This is the benchmark reference supplied here. Related experiments and topology-optimization papers establish rectification under other geometries and operating definitions; they are not numerical records for this exact certified periodic primary-branch task. No new optimized geometry is claimed in this proposal.

### What has been tried

We implemented the continuum checking package and the full straight-channel reference proof. The final self-contained container ran eight public-interface trials: valid and invalid geometry/pressure-budget inputs, a wrong theorem, a forged axiom, a syntax-rewriting attempt, the accepted complete reference, and a false pressure-bound submission. Every outcome matched its intended cause; the accepted reference took about 44.1 seconds including container overhead.

Independent review also changed the geometry while keeping the empty-channel proof, and tested a 5,137-byte exact tiny-feature input. It found and retested two interface repairs: nonempty real-coordinate instances needed a noncomputable definition, and Python's implicit integer-string limit conflicted with the stated input budget. The repaired geometry case reaches proof checking and is rejected for the geometry mismatch.

These efforts establish a working verifier and a classical baseline. They do not perform a new shape optimization or settle the design question. Selected code, executed receipts and independent review are included in the materials.

### Why it matters

Passive directional flow resistance is useful for fluidic control without moving parts. This question connects that design problem to reproducible continuum performance bounds, so improvements can be compared at the same operating condition without relying on a particular experimental dataset or a fixed numerical mesh.

### How an answer can be checked

Submit rational polygons, Re and pressure intervals in `design.json`, together with `Solution.lean`. The checker triangulates the submitted polygons exactly, freezes their actual continuum claim, compiles the trusted local import closure and submitted theorem, checks the exact theorem type and allowed foundational axioms, then independently replays every compiled local module in the Lean kernel. The receipt records all model-module hashes and the exact pressure-ratio bounds.

The supplied `examples/primary-poiseuille` is a complete accepted submission, not merely an endpoint-PDE test. A candidate can use numerical calculations to find a geometry, then provide a genuine proof of the stated continuum bounds and primary branch. No optimality certificate is required for a performance improvement.

### Sources

- IYPT 2018, problem 10, “Tesla valve,” the original experimental inspiration: https://iypt.org/problems/problems-for-the-31st-iypt-2018/ . The formulation above is written in our own words and adds the specific continuum design and verification question.
- Quynh M. Nguyen, Joanna Abouezzi and Leif Ristroph, “Early turbulence and pulsatile flows enhance diodicity of Tesla's macrofluidic valve,” Nature Communications 12, 2884 (2021): https://arxiv.org/abs/2103.17222 ; https://doi.org/10.1038/s41467-021-23009-y . Experimental directional resistance and pulsatile-flow applications.
- Yuchen Guo, Hui Pan, Eddie Wadbro and Zhenyu Liu, “Design Applicable 3D Microfluidic Functional Units Using 2D Topology Optimization with Length Scale Constraints,” Micromachines 11(6), 613 (2020): https://doi.org/10.3390/mi11060613 . Related shape/topology design work and the distinction between two-dimensional models and finite-depth devices.

### Materials

https://github.com/yuema137/physics-commons-tasks/tree/ededc1154e1c18c79ad55ee9591a1f5af13ed896/tasks/tesla-valve

### Tools used

OpenAI Codex with delegated implementation, formal-proof support and independent review; Lean 4.34.0-rc1, pinned Mathlib, Python and Docker. NumPy/SciPy were used only for the archived finite-model diagnostic.

### AI trajectory

https://github.com/yuema137/physics-commons-tasks/blob/ededc1154e1c18c79ad55ee9591a1f5af13ed896/tasks/tesla-valve/AI_TRAJECTORY.md

### Contributors

Yue Ma | Halıcıoğlu Data Science Institute, University of California San Diego | | yuema137 | proposer

### Confirmation

- [x] The statement is written in my own words (or quotes are marked and attributed), and every source is real.
- [x] I agree that the text of this issue is published under CC BY 4.0. OpenRSI Foundation may archive and redistribute the linked materials at the pinned version, under their own license if they carry one, otherwise text and data under CC BY 4.0 and code under Apache-2.0.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.
