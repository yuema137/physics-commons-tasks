# A passive fluidic diode with a small forward pressure cost

Design the solid obstacles inside a periodically repeated channel so that the
same flow rate needs more pressure in the reverse direction. Keep the forward
pressure drop at most 80. Maximize the reverse-to-forward pressure-drop ratio.
This is a finite-element design problem for the two-dimensional, steady,
incompressible Navier–Stokes equations, inspired by IYPT 2018 problem 10.
The mathematical objective is the fixed Galerkin model below.

## Geometry and answer

The channel has period 4 in the horizontal direction and height 2. Divide one
period into eight columns and four rows of square pixels of side 1/2. Each pixel
is either fluid or an impermeable, stationary solid. The upper and lower walls
and every solid boundary have no slip. Velocity and pressure fluctuations are
periodic horizontally.

Submit `design.json`:

```json
{"schema":1,"rows":["........","...#....","...##...","........"]}
```

Rows run **bottom to top**, and characters run left to right. `.` means fluid
and `#` means solid. The first and last columns must be fluid, at least twenty
pixels must be fluid, and the fluid must be connected and admit a through-path
across repeated cells. These limits leave room for one or more split-and-rejoin
flow paths, bound the solid area, and fix the smallest feature size. The file may
contain only `schema` and `rows`, and must be at most 8192 bytes.

## Fluid model

Let \(s=+1\) denote forward flow and \(s=-1\) reverse flow. In dimensionless
units the continuum equations motivating the discretization are

\[
-\Delta u+10(u\cdot\nabla)u+\nabla p=g e_x,
\qquad \nabla\cdot u=0,\qquad
\int_\Omega u_x\,dA=4s.
\]

The last equation fixes the mean cross-sectional flux at \(Q=s\).
The coefficient 10 is the flux-based Reynolds number. The unknown \(g\) is the
mean driving pressure gradient. The pressure drop per repeated cell is
\(P_s=4s g_s>0\).

Use the following **fixed finite-dimensional model** to define the task value:

1. Split every fluid pixel into four equal square subcells. Split each subcell
   into four triangles by joining its center to its corners. Thus reflection
   of a geometry also reflects its mesh.
2. Use continuous quadratic velocity and continuous linear pressure on this
   mesh (Taylor–Hood P2/P1). Identify periodic nodes and set all wall velocity
   nodes to zero. Fix pressure to zero at the lexicographically first pressure
   vertex to remove its additive gauge.
3. With \(c(a,b,v)=\tfrac12\int_\Omega[(a\cdot\nabla)b\cdot v
   -(a\cdot\nabla)v\cdot b],dA\), solve, for every velocity test function
   \(v\) and pressure test function \(q\),

   \[
   \int_\Omega\nabla u:\nabla v\,dA+10c(u,u,v)
      -\int_\Omega p\,\nabla\cdot v\,dA
      -g\int_\Omega v_x\,dA=0,
   \qquad \int_\Omega q\,\nabla\cdot u\,dA=0,
   \]

   together with the flux equation. Omit the divergence equation associated
   with the fixed pressure vertex. Integrate all polynomial coefficients
   exactly over each triangle.
4. In both directions, require the symmetric part of the velocity Jacobian of
   the viscous-plus-convective residual to be positive definite. This energy
   condition gives a unique, attracting steady velocity in this finite model.

All dimensions, pixel restrictions, the inertia coefficient and the pressure
budget are this task's specified operating conditions.

## Objective and verification

The objective is

\[
D=\frac{P_{-1}}{P_{+1}},\qquad P_{+1}\le80.
\]

Larger \(D\) is better. The straight channel has \(P_{+1}=P_{-1}=6\) and
\(D=1\). The asymmetric example above illustrates the format; it is not an
optimized design or a published record.

Run:

```sh
python verifier/check.py /path/to/submission
```

The checker reads the geometry, assembles rational element coefficients, solves
both directions, certifies their roots and energy condition, and prints
enclosures for both pressure drops and \(D\). It reports whether the forward
budget and \(D>1\) are established. Comparisons must use these same equations
and geometry limits. There are no level labels or 0–100 score conversion, and
no global-optimality proof is required.

The certified quantity belongs to this stated finite Galerkin model. Refinement
checks and the connection to physical Tesla valves are documented in
`docs/validation.md` and `docs/literature.md`.
