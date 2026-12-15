# Continuous scan-region verification

This note documents the continuous-domain bounds, their original creator-control calibration, and the implemented general-geometry entrypoint and isolated worker. Sections 1–6 develop the shared integral bounds; sections 7–8 describe the general submission path.

## 1. Two-leg Fresnel model and normalization

The aperture lies at longitudinal coordinate 0. A unit-strength point source lies at -d, with transverse position R s. The receiver lies at +d, with transverse position a v, |v|≤1. Set R=0.030 m, a=0.0025 m, d=0.133 m, c=345 m/s, epsilon=a/R=1/12 and z=2 pi f R²/(c d). The benchmark has 360000≤f≤440000 Hz and s in [-3/20,3/20] × [-1/60,1/60]. This is a 9 mm × 1 mm source scan region.

The sum of the two paraxial propagation phases is

    z (|u-s|² + |u-epsilon v|²)/2
      = z (|u|²-s.u+|s|²/2+epsilon²|v|²/2-epsilon u.v).

The source-dependent |s|²/2 term is a common phase and is removed without changing receive power. For an open region A of area 1 in the unit disk, write

    H_z(r) = integral_0^1 2 rho exp(i z epsilon² rho²/2)
                              J_0(z epsilon r rho) d rho,
    S_A(z,s) = integral_A exp(i z (|u|²-s.u)) H_z(|u|) du,
    D(z) = integral_0^1 exp(i z epsilon² t/4) dt,
    G_A(f,s) = z² |S_A(z,s)|² / (pi² |D(z)|²),
    J(A) = min_(f,s in the specified closed domains) G_A(f,s).

D is the no-plate response for an **on-axis** source at the same frequency. It is the same nonzero reference for every scan position. It is not the response without a plate at each off-axis position. Thus a directivity zero of the latter cannot create an artificial gain. All source positions use the same prescribed source strength.

Each position is tested with one source at a time. Arbitrary unknown simultaneous coherent sources are not part of the objective.

## 2. Implemented control geometry

`benchmarks/certify_pixel_control.py` accepts an internal NPZ control. Its geometry decoder maps the stored cell side h and positive-quadrant centres to exact rationals using the documented denominator bounds, then validates that every selected centre belongs to the exact regular grid. Each selected cell and its x/y reflections are open. Selected cells have disjoint interiors, with exact total area 4 h² N=1. The exact outer-corner disk check places each whole square in the disk, by convexity. The fixed 128-control has h=1/64 and 1024 positive-quadrant open cells.

This is a benchmark subset. The proposed scientific design space is not restricted to reflection symmetry or this grid. A future general-polygon checker must independently read arbitrary contours and compute mixed moments, or validate an interior rectangle cover with an explicit symmetric-difference error. It cannot simply regard an arbitrary polygon as this NPZ control.

## 3. Receiver series and its remainder

Write alpha=z epsilon²/2 and B=z² epsilon²/4. Expanding the receiver exponential and Bessel function and integrating rho gives

    H_z(r) = sum_(j,m≥0)
       (-B)^j r^(2j) (i alpha)^m / [j!² m! (j+m+1)].

The code retains j≤22 and m≤16. It uses the uniform rational limits 40≤z≤60, alpha≤60 epsilon²/2 and B≤60² epsilon²/4. For the j tail, the ratio of successive absolute terms is at most B/(24²); for the m tail it is at most alpha/18. Geometric tails bound both the sum and the index-weighted sum. Differentiating a term with respect to z multiplies it by (2j+m)/z; the index-weighted tails and z≥40 therefore also enclose the derivative remainder. `tail_bounds()` implements these positive sums and products. No host Bessel or complex exponential is trusted for this enclosure.

All coefficient arithmetic, Legendre nodes/weights, trigonometric functions, exponentials and matrix products use python-flint 0.8.0 Arb/Acb balls at 90-bit working precision. The polynomial receiver approximation is widened through the explicit remainder, not assumed exact.

## 4. Spatial Gauss error

A 3-point Gauss-Legendre rule is used in each square coordinate. Its integral remainder on an interval of length h is

    h^7 (3!)^4 / [7 (6!)^3] sup |F^(6)|.

After dividing by the interval length, the relative factor is h^6 (3!)^4/[7(6!)^3]. The tensor-product error is the sum of the two one-dimensional errors, since the normalized Gauss weights are positive and sum to one.

For the real two-leg phase, differentiated in one aperture coordinate, the absolute linear Taylor coefficient is below 140 and the quadratic coefficient is at most 60 throughout the full source/receiver/aperture domain. Consequently

    sup |F^(m)| ≤ m! [t^m] exp(140 t + 60 t²).

The normalized phase q minus the constant gauge C=3/5 has absolute value below Rq=3/4. Its aperture-coordinate Taylor coefficients are bounded by (3/4, 7/3, 1). This gives the derivative majorant for q_z exp(i z(q-C)). Multiplication by u_j uses the majorant (1+t); a source derivative adds the factor z≤60. `quadrature_errors()` therefore encloses values, z derivatives and both source-coordinate derivatives.

## 5. Whole frequency/source cells

Let T=z exp(-i z C) S/pi, so G=|T|²/|D|². The fixed reflection control has even receive power in each source coordinate. Cover only the positive source quadrant with closed rectangles; the reflected domains are identical.

At each cell midpoint, the code encloses T and its three first derivatives in z,sx,sy. Independently of the submitted square pattern,

    |T_zz| ≤ (2 Rq+60 Rq²)/pi,
    |T_z,sj| ≤ (2*60+60² Rq)/pi,
    |T_si,sj| ≤ 60³/pi.

These follow by differentiating under the original unit-modulus receiver/aperture integral. For cell half-widths hz,hx,hy, the complex Taylor remainder is at most

    Mzz hz²/2 + Mzs hz(hx+hy) + Mss(hx+hy)²/2.

Subtracting the midpoint derivative terms, this remainder and all quadrature/series errors from |T| gives a lower bound valid everywhere in the cell. Since |D|≤1, its nonnegative square is already a valid lower bound for G. The final square is performed within Arb before converting the lower endpoint outward to binary64.

For a candidate upper bound on J, evaluate a specific midpoint. The inequality sinc(x)≥1-x²/6 supplies a positive lower bound on |D|. The minimum of these pointwise upper bounds is an upper bound for the candidate's continuous minimum. It is **not** an upper bound on the best possible aperture.

## 6. Actual replay and review

The 128-cell control has a dense numerical estimate about 5.4264. The independent continuous-domain run with 129 frequency slabs, 161 sx cells and 25 sy cells completed in 32.87 seconds and encloses its true model minimum in [4.8911427091, 5.4623229464]. See `benchmarks/certificate-129-161-25.json`; it binds the fixed source and input hashes. A coarser cover returned a wider interval, as expected.

The independent audit in `independent-audit/PIXEL-CONTROL-MATH-AUDIT.md` found no false-acceptance step in this control calculation, within its stated arithmetic/model scope. Empty, wrong-area and out-of-disk controls were rejected. An insufficient budget returns resource_incomplete with no continuous lower bound. A source hash changed during the final outward-square repair, so earlier receipts carrying 02898219... are historical; the final receipt carries 10840474....

## 7. General geometry implementation

The runnable entry is `verifier/check.py`. It supports rational contour forests with holes and islands, and unions of rational axis-aligned rectangles with disjoint interiors. Contour boundaries must be simple and mutually disjoint, including at isolated points. Rectangle components may share edges. There is no required reflection symmetry or physical pixel grid.

The checker computes exact raw area B and scales coordinates by B^(-1/2) using Arb. An optional union of interior rectangles is an integration certificate. Its inclusion is checked exactly: for polygons, no boundary segment may enter a cover cell's open interior, and membership is checked by nesting parity. This detects a hole contained entirely inside a cover cell. Without a supplied cover the checker constructs one by dyadic subdivision.

For omitted normalized area eta, the kernel and first-derivative errors are bounded respectively by eta, Rq*eta and zmax*eta. These are added to integration errors before the continuous Taylor cover. Cover reflection symmetry can accelerate the integral even when the full opening is asymmetric: the omitted area's uniform signed-domain error remains included. Arbitrary covers use complex exponentials and the full signed source domain.

The Arb kernel was extracted with unchanged function bodies from the separately audited control; `verifier/arb-kernel-extraction.json` records the comparison. The general entry independently validates geometry, computes the continuous enclosure, and binds the evaluator-owned exact comparison threshold and reference artifacts. Candidate fields claiming a score or threshold carry no authority.

## 8. Worker contract and evidence

The Dockerfile pins Python 3.12 slim and python-flint 0.8.0. Run the worker unprivileged, read-only, without network, with bounded memory and one CPU. Candidate JSON is mounted as data at a separate path. The trusted comparison and verifier remain inside the image. Input is limited to 1 MiB; geometry work, integration allocation, worker CPU and wall time are bounded. Duplicate JSON fields and nonfinite numeric constants are rejected.

Exit 0 means `task_completed:true`: the certified lower bound strictly exceeds 5484789/1000000. Exit 1 includes a completed enclosure that does not establish improvement, and invalid input/geometry. Exit 2 denotes resource exhaustion or checker failure. `status:continuous_minimum_enclosed` describes the integration result and does not itself mean task completion.

The same strongest-reference geometry has been replayed through the general JSON entry at 65 by 81 by 13 parameter cells, reproducing [4.006937988017922,5.514158320117792]. A separate certified point gives the tighter reference upper 5.484788834957482. Final image and adversarial receipts are under `general-controls/`; final independent reviews are under `independent-audit/`. These checks certify the specified Fresnel model, not an experimental device or the optimum over all apertures.
