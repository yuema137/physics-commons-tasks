# Research log (retrospective, 2026-12-29 UTC)

The time references are to the accompanying excerpts, not a continuous diary.

- 04:02: an initial exploration considered regularizing a subcritical rotating disk. This is not an existence proof.
- 12:02: SymPy was unavailable. The fallback checked a radial chain rule at 500 rational inputs. The paired return only reports file verification; the two output lines are separate in `trace/v82.txt`.
- 14:34: the floating calculation and its rational retry both failed. The radial term required (2/s)f′ instead of 2f′; the corrected calculation gave 120 cancellations.
- 15:12: after correcting the rational division in the second-jet calculation, 48 exact jets agreed.
- 15:18–15:26: v156 corrected the area and transmission calculations; v157 tracked flux directly rather than extracting a rate from compactness. v158 fixed the order of taking the sequence and cylinder limits.

The excerpts retain paired timestamps. Some inputs are portions of edits; directory prefixes and private context are omitted. No tool output certifies the full proof.
