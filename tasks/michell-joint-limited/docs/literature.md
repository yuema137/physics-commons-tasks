# Literature and the published baselines

Literature checked 2026-12-15.

## Primary source (baselines)

H. Fairclough and M. Gilbert, *Layout optimization of simplified trusses using
mixed integer linear programming with runtime generation of constraints*,
Structural and Multidisciplinary Optimization 61 (2020) 1977–1999.
CC BY 4.0, open access.

* DOI: https://doi.org/10.1007/s00158-019-02449-7
* Repository copy used here (published version):
  https://eprints.whiterose.ac.uk/152827/8/Fairclough-Gilbert2020_Article_LayoutOptimizationOfSimplified.pdf
* Online Resource 1 (joint-limited layouts, 9 text files):
  https://static-content.springer.com/esm/art%3A10.1007%2Fs00158-019-02449-7/MediaObjects/158_2019_2449_MOESM1_ESM.zip
* Online Resource 2 (angle-limited layouts):
  `..._MOESM2_ESM.zip` at the same location.

Section 4.2 sets up the Michell cantilever: Fig. 9, a 99-node fully connected
ground structure, load 2Q, and V_T = 39.43Qd from Chan's equations. A
global MILP on that grid counts crossover joints through lazy constraints.
The paper then applies a local geometry optimisation (GO, He & Gilbert
2015). Table 2 lists the "MILP+GO" volumes for joint limits 3–11:
+31.9, +16.8, +10.5, +4.3, +3.9, +2.9, +2.8, +2.6 and +1.6% above V_T.
It also gives two rows outside the joint-limit series: +1.5% with 12 joints,
from forbidding crossovers without a limit, and +0.8% with 20 joints, from
continuous layout optimisation. Table 3 gives angle-limited results
(+5.4% at 45° to +1.3% at 15°).

The MILP is globally optimal only for the 0.5d grid. GO is local, and the
paper says so: the non-convex GO "cannot be proven to identify a global
optimum". Hence for k ≥ 4 the published values are good designs, not
proven optima. For k = 3 the only topology is two bars from the supports
to the load. Its volume is exactly 52 = 1.3188 V_T, so that instance is a
closed control.

**Table 2's last column, "Optimal for joint costs".** This column gives
the range of a constant cost per joint, c_j as a percentage of V_T, over
which each design minimises volume + c_j × joints. The ranges are
3: 15.11%–∞, 4: 6.25–15.11%, 5: 6.24–6.25%, 6: 0.69–6.24%, 8: 0.45–0.69%,
and 11: 0.09–0.45%. The 11-joint range assumes the next optimal design is
the continuous layout solution. The 7-, 9- and 10-joint designs are marked
**N/A**: for no joint cost are they the cheapest design. The paper notes
that the 7-joint design has a higher cost than the 6- and 8-joint designs
at c_j = 0.7%.

Geometrically, (k, V) for k = 7, 9 and 10 lies above the lower convex hull
of the published points. Each of these designs saves less volume per joint
added than its neighbours. This does not prove these designs are
suboptimal for their own k. It is a sign that they may be weaker baselines.

The paper says its 3-, 6- and 11-joint forms agree with Prager (1977).
Its asymmetric 8-joint form resembles Mazurek, Baker & Tort (2011, fig. 22).

H. E. Fairclough, *Layout Optimization of Structures: Novel Methods and
Applications*, PhD thesis, University of Sheffield (2019),
https://etheses.whiterose.ac.uk/25515/. Table 6.4 repeats Table 2 unchanged;
no improved joint-limited values were found there. Section 7.5.3 treats the
same cantilever with other element types. It reaches 1.016 V_T but does not
limit joints, so it is not a baseline here.

## Theoretical minimum V_T

A. S. L. Chan, *The design of Michell optimum structures*, College of
Aeronautics Cranfield, Report 142 (1960). This is the source cited for
V_T = 39.43Qd. The creator did not obtain this report. The package treats
39.43 as a rounded published value and checks it only by the
ground-structure convergence in `verification.md`. The h = 0.5, 0.25 and
0.125 LP volumes 40.452, 39.824 and 39.581 extrapolate to about 39.43. Closed
forms for this two-pin cantilever also appear in Lewiński, Zhou & Rozvany,
Int. J. Mech. Sci. 36 (1994) 375–398, "Extended exact solutions for
least-weight truss layouts — Part I". The creator has not used them.

A. G. M. Michell, *The limits of economy of material in frame-structures*,
Phil. Mag. 8 (1904) 589–597.

## Historical limited-joint results

* W. Prager, *Optimal layout of cantilever trusses*, J. Optim. Theory Appl.
  23 (1977) 111–117. Prager uses a fixed cost per joint and a mesh-wise
  constant strain field. Fairclough & Gilbert (footnote 1) note that
  Prager's 11-joint volume 36.41Qd is impossible because it is below V_T.
  Prager's 11-joint form is nevertheless the paper's 11-joint form. **Prager's
  number is not used as a baseline.**
* W. Prager, *Optimal layout of trusses with finite numbers of joints*,
  J. Mech. Phys. Solids 26 (1978) 241–250. Extends the joint rules to
  σ_T ≠ σ_C. That is not this task's case.
* A. Mazurek, W. F. Baker, C. Tort, *Geometrical aspects of optimum
  truss like structures*, Struct. Multidisc. Optim. 43 (2011) 231–242.
  They optimise joint positions directly. Their rule is that the angles
  between members at every unsupported joint are equal.
* Y. Kanno, S. Fujita (2018), Optim. Eng. 19:327–358. They limit node
  counts for compliance problems and do not count crossings. The objective
  differs, so the paper is not a baseline.

## Search for later results

Web searches for later joint-limited Michell cantilever results, including
the thesis, found no publication reporting lower volumes for this exact
setup. The creator cannot exclude such a result in unindexed or paywalled
sources. Check the literature again at submission time.

## Which k are scored, and against what

k = 3 is a closed control: the only topology is the 2-bar truss, V = 52.
k = 4…11 are scored. The threshold for each k is the stronger of two
values. The first is the published Table 2 value, taken at the lower end of
its rounding band; beating it means strictly below, with no extra margin.
The second is the task builders' disclosed internal pilot result, labelled
"Internal (not a published record)"; beating it means
V ≤ V_pilot·(1 − 10⁻⁶) (relative margin, inclusive). Only k = 3…11 have published layouts. The 12- and
20-joint rows of Table 2 have no layout.

## Pilot searches

The task builders' pilot searches have their own document,
`docs/pilot-searches.md`. It covers the method, scope, compute, convergence
and results, and the internal thresholds for k = 9 and 10.

## The angle-limited variant (not scored)

Table 3 and Online Resource 2 give minimum-angle results. The creator
re-solved each layout's forces by LP. Most volumes agree with Table 3:
45° +5.40%, 40° +4.63%, 35° +4.22%, 30° +2.53%, 25° +1.75%, 20° +1.58%.
The 15° layout gives +1.09% versus the published +1.3%. The 30°
length-limited file is not balanced as rounded, and the rounded layouts
slightly violate their own angle limits, for example 44.93° in the 45°
design. Several of these designs also contain near-zero members, with
areas down to 0.01. A fair scored variant would need a precise angle rule
at crossings, exact comparison with an irrational cos μ, and
reconstructions that strictly respect the limit. It is left as an open
decision rather than included half-done.
