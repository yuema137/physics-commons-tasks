# PC-90311: a collinear (3,2) lens with 42 regular images

Result: $42\le N_{\rm col}(3,2)$. The previous lower bound was 40 (#2879). The upper bound 52 is from #2879 and is not re-proved here. Partial result: neither sharp count is determined, and nothing new is claimed for $(2,2,2)$.

Lens, in the recursion of the problem statement:

| plane | $\epsilon$ | $(a,m)$ |
|---|---|---|
| 1 | 0 | $(-25111/10000,\,643/10000)$, $(9819/10000,\,20551/5000)$, $(-211/125,\,8101/10000)$ |
| 2 | 463/10000 | $(3743/10000,\,1283/10000)$, $(-2053/10000,\,2073/10000)$ |

It has at least 12 regular images on the line and 15 nonreal conjugate pairs, together 42.

## Certificate

`verify.py` rounds the parameters to denominator 10000 (the table above) and works in 300-bit ball arithmetic. For each listed approximate root it does a Newton refinement and then a Krawczyk test on a small box. The test proves that the box contains exactly one zero, that no denominator vanishes on the box, and that the real Jacobian determinant is nonzero there. The boxes are pairwise disjoint. A box centred on the axis is symmetric under conjugation, so its unique zero is real. The other boxes lie strictly above the axis and are counted twice.

    pip install python-flint
    python verify.py lens42.txt 10000

Output: `check_output.txt`. The signed count is +2.

`check_independent.py` is a separate floating-point count written directly from the recursion in the statement (600,000 Newton starts). It also finds 42 images, 12 of them real, with $|\det J|\ge0.0201$. This suggests, but does not prove, that 42 is the full count for this lens.

## How it was found

`search.cpp`: evolutionary search over the parameters, with the image count from many Newton starts. Seed 12 found the lens in a run of 900 s. At denominator 1000 only 38 images survive, so the parameter region is small.
