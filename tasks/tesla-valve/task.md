# Design a channel that resists backward flow

A Tesla valve is a channel with fixed walls and no moving parts. Its shape can make fluid harder to push in one direction than in the other. The pressure drop is inlet pressure minus outlet pressure along the direction of flow: a larger drop means more pressure is needed to maintain the same flow rate. Design such a channel: at equal forward and backward flow rates, make the backward pressure drop as large as possible relative to the forward pressure drop. The forward pressure drop must stay at or below 80 in the dimensionless units below.

## What you can change

Use a two-dimensional channel of height 2. A length-4 section repeats indefinitely along the horizontal direction. Put any finite collection of solid polygonal obstacles inside [0,4] × [0,2]; their copies repeat with the channel. Vertices have rational coordinates. Each polygon is simple and has positive area. Different obstacles may overlap or meet the walls or the ends of the repeating section. There is no prescribed grid, feature size, or number of vertices.

Choose a positive Reynolds parameter Re for your submission. Re is the coefficient measuring the importance of inertia relative to viscosity at the reference flow rate. Compare designs at the **same Re**. Changing Re changes the flow regime and gives a different instance of the design question.

## Flow and pressure

The fluid is incompressible and Newtonian. Velocity is zero on the channel walls and solid obstacles. In the fluid, solve the dimensionless steady Navier–Stokes equations

    −Δu + Re (u·∇)u + ∇p = g eₓ,     ∇·u = 0.

Here u is velocity, p is the pressure variation within a repeating section, and g is the mean pressure gradient that drives the flow. Both u and p repeat every 4 units horizontally. Total pressure is p − gx, so its drop across a section is 4g.

The signed flow rate t is the horizontal velocity integrated across the channel height: ∫₀² uₓ(x,y) dy = t at every x. Extend velocity by zero inside solids. We compare t = 1 and t = −1. The same fixed Re appears in the equations as t is varied.

Select both flows by starting at rest, t = 0, and following the same continuous, locally unique family of steady solutions to t = ±1. This matters because one channel can have several steady flows at the same rate. Choosing unrelated solutions at the two endpoints would no longer compare the two directions along the same branch. “Locally unique” means that any sufficiently nearby steady solution at a nearby flow rate has the velocity and mean pressure gradient prescribed by this family. The family must vary continuously in H¹ velocity and g; H¹ continuity measures changes in velocity and its first spatial derivatives together.

Velocity is continuous up to walls and solids, twice continuously differentiable in the fluid, and has finite viscous energy per section. The periodic pressure variation is continuously differentiable in the fluid and square-integrable per section. The same equations must also hold in their standard weak form: the stated velocity derivatives satisfy integration by parts, and momentum holds after testing against the admissible periodic, no-slip, divergence-free finite-energy test fields. This includes the behavior at walls and solid surfaces. `lean/PrimaryDefinitions.lean` and `lean/WeakVelocity.lean` give the exact mathematical conditions. The task concerns steady two-dimensional flow; it does not ask for time-dependent stability or a three-dimensional device model.

## Objective and submission

Write ΔP_forward = 4g(1), ΔP_reverse = −4g(−1), and D = ΔP_reverse / ΔP_forward. A value D > 1 means that reverse flow needs more pressure. For example, forward and reverse drops of 20 and 30 would give D = 1.5. The forward budget prevents increasing both pressure drops without limit by nearly blocking the channel.

Submit positive rational bounds [F_lower,F_upper] and [R_lower,R_upper] for the two pressure drops, with F_upper ≤ 80. Your certified score is R_lower/F_upper, a guaranteed lower bound on D. Improve this score at a chosen Re. A global optimality proof is optional.

The submission consists of `design.json` containing the polygons, Re and pressure bounds, and `Solution.lean` proving `Candidate.solution : TeslaInstance.claim`. Lean is a proof assistant that checks the logical steps of a mathematical proof. This theorem must establish the steady family and its endpoint pressure bounds for your exact geometry. The checker converts polygons to triangles using rational arithmetic, generates the corresponding claim, checks the theorem's axioms, and replays its proof in the Lean kernel. Numerical flow calculations can guide a design; the submitted bounds need the stated proof.

Input JSON and proof source each have an 8 MiB budget. Geometry processing has a 300-second budget. Each Lean compilation has a 600-second timeout and uses two workers with a 4096 MiB memory limit. Kernel replays run sequentially and share a 600-second wall-clock budget; they currently have no separate memory cap. These execution budgets leave the geometry representation free to grow with available resources.
