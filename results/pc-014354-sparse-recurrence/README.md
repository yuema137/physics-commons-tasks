# PC-14354 · P4-v1 · partial result

The [English proof](proof.md) is a translation. The [Chinese source](original-zh.txt) controls. It proves sparse recurrence on a fixed lattice over an open radius interval via visible arcs, and on a smooth noncircular family via separation, a grazing orbit and a wavefront estimate. See [references](SOURCES.md) and [evidence history](log.md).

## Translation and changes

Only the identifying first line of the Chinese text was replaced. Lines 2–205 are unchanged. English headings carry the source line ranges. L2–21 states both results; L23–31 supplies the common cell argument; L33–106 covers the open interval; L108–130 is only for 4.7; L132–187 treats the smooth family; L189–205 is split between §6, SOURCES and these notes. Draft labels and internal verification directions are not part of the English argument. The final reference to a replay note in the original is historical, not a bundled file.

- L134: the listed inradii belong to the **original polygons**. The disks remain conservative inner inclusions, not specified exact inradii of the smoothed bodies.
- L139: **outside the union** of the shifted kernel supports r=ε, and **somewhere** r>ε. Nonconstancy is on the full circle, not separately on the complement or on each support.

Neither clarification changes the parameter intervals, quantifiers, order of limits or conclusions. No excluded-word assertion is imported.

## Reproduction and evidence boundary

From this directory run `shasum -a 256 -c SHA256SUMS`. For the author's five local checks, set `file="$PWD/Proof.lean"` here, then in a prepared Mathlib checkout at `56a005855ea17e0b0958f73ec801ae140b0a1679` with Lean 4.35.0 run `lake env lean -j2 -DwarningAsError=true "$file"`.

`windows` bounds square roots and orders angle windows; `visibility` checks three rational endpoint estimates; `turning` checks three tangent differences, not radian differences; `returning` proves a conditional real inequality after lowering the tangent; `exterior` checks projection constants. For p=tan(angle/2), `c` and `s` give cosine and sine. The file's S and M use an upper enclosure. These checks do not prove the real-geometric reductions, uniform choice within each table, minimization, all-lift clearance, cell injection, entropy limit, frequency theorem or unstable-line integration. Those are written arguments or cited results. An independent review separately reported eight local Lean checks, not eight additional author theorems. Neither constitutes an official verdict. The five declarations in the attached file were rechecked with Lean 4.35.0. The reported axiom dependencies were limited to `propext`, `Classical.choice` and `Quot.sound`.
