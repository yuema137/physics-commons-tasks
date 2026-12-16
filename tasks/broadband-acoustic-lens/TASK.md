# How can a fixed ultrasound receiver hear an entire scan region?

A small scattering target can probe an ultrasound field one position at a time, while a larger receiver measures the scattered sound. In their [2015 experiment](https://arxiv.org/pdf/1410.6451), Clement and colleagues placed a binary aperture between the target and receiver so that waves passing through the openings added constructively. They moved the target, aperture and receiver together during a scan.

Consider a practical variation: keep the aperture and receiver fixed and move only the small target. This reduces the components that must move with the scan. It also changes the design problem. An aperture that gives a strong signal from the central position may give a weak signal from the side. Changing frequency also changes how the waves add and cancel. We want the receiver to retain a strong signal throughout a scan region and a frequency band.

## What has previous research achieved?

[Binary acoustic holograms in 2016](https://doi.org/10.1121/1.4944758) produced lines, squares and multiple foci. A [2026 aperture-plate study](https://doi.org/10.1016/j.ultras.2026.108041) demonstrated dual-frequency designs. Wide-angle focusing has also advanced through [wide-field-of-hearing lenses](https://doi.org/10.1038/s41467-024-47050-9) and [ultrasonic metalenses](https://doi.org/10.1016/j.ultras.2026.108201). Acoustic reciprocity makes these transmission and focusing methods useful starting points for reception design.

Maintaining sensitivity along a scan has a practical role. [Chen and colleagues' 2022 photoacoustic microscope](https://pmc.ncbi.nlm.nih.gov/articles/PMC9589025/) used an acoustic focal line about 9 mm long with fast optical scanning. This illustrates why reception coverage and sensitivity need to be considered together. The present task uses a specified airborne-ultrasound model to make designs directly comparable and verifiable.

The target here is precise: with one fixed binary aperture and one fixed finite receiver, improve the weakest received signal over every position in a continuous scan strip and every frequency in a continuous band. Optimized ring, stripe and multipoint-holographic baselines have already been tested; a strong reference design is frozen for comparison. See [the literature](LITERATURE.md) and [actual benchmark results](BENCHMARKS.zh.md).

## What should you design?

Choose the shapes, positions and number of openings in one passive aperture to maximize the minimum receive power. Test one equal-strength point source at a time; vary its position and frequency throughout the prescribed domain.

## Fixed setup

The aperture plane is 133 mm after the source plane and 133 mm before the receiver plane. The receiver is a uniformly sensitive coherent disk of radius 2.5 mm, centered on the aperture axis.

| Parameter | Value |
|---|---|
| Available aperture support | disk of radius 30 mm |
| Open area | 900 mm² |
| Source scan strip | centered rectangle 9 mm by 1 mm, long side along x |
| Frequency band | every f from 360 to 440 kHz |
| Sound speed | 345 m/s |
| Open/opaque transmission | 1/0 in the specified scalar thin-screen model |

The apparatus dimensions and air sound speed follow the idealized airborne experiment. The scan strip and frequency band are common benchmark conditions.

Choose the shapes, locations and number of openings. Multiple connected components and opaque islands are allowed. The admissible class and its exact encoding are stated below under "Admissible geometry and area normalization". Neither a fixed pixel grid, concentric rings nor reflection symmetry is required.

## Propagation model (exact definition of the score)

The following equations are the complete mathematical problem. The evaluator rigorously encloses exactly these quantities; it does not use a different or sampled model.

**Coordinates and constants.** The aperture lies in the plane $\zeta=0$, with the aperture axis at the transverse origin. A point source lies in the plane $\zeta=-d$ at transverse position $\mathbf{x}_s=(x_s,y_s)$; the receiver face is the disk $|\mathbf{y}|\le a$ in the plane $\zeta=+d$, centered on the axis. The $x$ axis is the long side of the scan strip. Let

```math
d=0.133\ \text{m},\quad R=0.030\ \text{m},\quad a=0.0025\ \text{m},\quad c=345\ \text{m/s},\quad k=\frac{2\pi f}{c},\quad \lambda=\frac{c}{f}.
```

The domains are closed: $f\in F=[360,440]\ \text{kHz}$ and $\mathbf{x}_s\in S=[-4.5,4.5]\ \text{mm}\times[-0.5,0.5]\ \text{mm}$.

**Screen.** The screen is an infinitely thin scalar screen in the plane $\zeta=0$ with transmission $t_A(\mathbf{x})=1$ for $\mathbf{x}\in A$ and $t_A(\mathbf{x})=0$ otherwise (Kirchhoff boundary conditions, obliquity factor 1). The opening $A$ lies in the support disk $|\mathbf{x}|\le R=30$ mm, and the screen is opaque everywhere outside $A$, in particular everywhere outside the support disk. The open area is $|A|=R^2=900\ \text{mm}^2$.

**Paraxial Fresnel propagation.** We use time dependence $e^{-i\omega t}$ and a unit-strength monopole source. In the paraxial Fresnel approximation, with amplitude $1/r$ replaced by $1/d$, the incident field on the screen is

```math
p_{\mathrm{inc}}(\mathbf{x};f,\mathbf{x}_s)=\frac{e^{ikd}}{d}\,\exp\!\Big(\frac{ik}{2d}\,|\mathbf{x}-\mathbf{x}_s|^2\Big).
```

The field in the receiver plane is the Fresnel diffraction integral over the opening only:

```math
p_A(\mathbf{y};f,\mathbf{x}_s)=\frac{e^{ikd}}{i\lambda d}\int_{A} p_{\mathrm{inc}}(\mathbf{x};f,\mathbf{x}_s)\,\exp\!\Big(\frac{ik}{2d}\,|\mathbf{y}-\mathbf{x}|^2\Big)\,d^2\mathbf{x}.
```

The receiver output is the coherent (complex) average over its face, taken before the modulus is squared:

```math
P_A(f,\mathbf{x}_s)=\frac{1}{\pi a^2}\int_{|\mathbf{y}|\le a} p_A(\mathbf{y};f,\mathbf{x}_s)\,d^2\mathbf{y}.
```

**Reference.** $P_{\mathrm{ref}}(f)$ is the output of the same receiver with no screen and the source on the axis, $\mathbf{x}_s=\mathbf{0}$, at the same frequency. In the same paraxial approximation the free field at the receiver plane is $e^{2ikd}(2d)^{-1}\exp(ik|\mathbf{y}|^2/4d)$. This also equals the Fresnel integral above taken over the whole plane. Hence

```math
P_{\mathrm{ref}}(f)=\frac{1}{\pi a^2}\int_{|\mathbf{y}|\le a}\frac{e^{2ikd}}{2d}\exp\!\Big(\frac{ik|\mathbf{y}|^2}{4d}\Big)d^2\mathbf{y}=\frac{e^{2ikd}}{2d}\,e^{i\beta}\,\frac{\sin\beta}{\beta},\qquad \beta=\frac{ka^2}{8d}.
```

Over the band, $0.0385\le\beta\le0.0471$, so $0.99963\le|P_{\mathrm{ref}}|\,2d\le0.99976$. The same on-axis reference is used for **every** source position; it is not the no-screen response at the off-axis position.

**Score.** Sources are tested one at a time with equal strength, never superposed:

```math
G_A(f,\mathbf{x}_s)=\left|\frac{P_A(f,\mathbf{x}_s)}{P_{\mathrm{ref}}(f)}\right|^2,\qquad J(A)=\min_{f\in F,\ \mathbf{x}_s\in S} G_A(f,\mathbf{x}_s).
```

$G_A$ is continuous on the compact set $F\times S$, so the minimum is attained. It is taken over the continuum: there is no frequency or position sampling in the definition. Replacing $e^{-i\omega t}$ by $e^{+i\omega t}$ conjugates every field and leaves $G_A$ and $J$ unchanged.

**Equivalent dimensionless form used by the evaluator.** Put $\mathbf{u}=\mathbf{x}/R$, $\mathbf{v}=\mathbf{y}/a$, $\mathbf{s}=\mathbf{x}_s/R\in[-\tfrac{3}{20},\tfrac{3}{20}]\times[-\tfrac{1}{60},\tfrac{1}{60}]$, $\varepsilon=a/R=1/12$ and $z=kR^2/d=2\pi fR^2/(cd)\in[44.366,54.226]$. Let $\hat A=A/R$, which has area 1. Then

```math
\frac{P_A}{P_{\mathrm{ref}}}=\frac{z}{i\pi D(z)}\,e^{iz|\mathbf{s}|^2/2}\,S_A(z,\mathbf{s}),\qquad
S_A(z,\mathbf{s})=\int_{\hat A} e^{iz(|\mathbf{u}|^2-\mathbf{s}\cdot\mathbf{u})}\,H_z(|\mathbf{u}|)\,d^2\mathbf{u},
```

```math
H_z(|\mathbf{u}|)=\frac{1}{\pi}\int_{|\mathbf{v}|\le1}e^{iz(\varepsilon^2|\mathbf{v}|^2/2-\varepsilon\,\mathbf{u}\cdot\mathbf{v})}\,d^2\mathbf{v}=\int_0^1 e^{iz\varepsilon^2 t/2}\,J_0\!\big(z\varepsilon |\mathbf{u}|\sqrt{t}\big)\,dt,\qquad
D(z)=\int_0^1 e^{iz\varepsilon^2 t/4}\,dt,
```

```math
G_A=\frac{z^2\,|S_A(z,\mathbf{s})|^2}{\pi^2\,|D(z)|^2}.
```

The factor $e^{iz|\mathbf{s}|^2/2}$ is a global phase and does not affect $G_A$.

## Admissible geometry and area normalization

**Mathematical class.** $A$ is a bounded open set whose boundary is a finite union of line segments with rational endpoints, i.e. a finite union of rational polygons, possibly with holes. It may have any number of connected components and any number of opaque islands. After the normalization below, it must lie in the closed support disk of radius 30 mm. Boundaries have zero area and do not affect the score.

**Encodings.** A submission is one UTF-8 JSON object of at most 1 MiB with `"version": 2` and exactly one of two encodings, which cannot be mixed in one file. Both encodings are accepted by the evaluator.

1. Rectangle unions: `{"version":2,"kind":"rectangles","rectangles":[[xmin,xmax,ymin,ymax],...]}`. Each rectangle is axis-aligned with `xmin<xmax` and `ymin<ymax`, and $A$ is the union of the rectangles. Open interiors must be pairwise disjoint: rectangles may share edges or corners, but any positive-area overlap, including a duplicate, is rejected. Raw area: $B=\sum(x_{\max}-x_{\min})(y_{\max}-y_{\min})$. Separate rectangles give separate components. An opaque island is any region enclosed by open rectangles but not covered, for example the center of a four-rectangle frame.
2. Rational polygonal contours: `{"version":2,"kind":"contours","contours":[[[x,y],...],...]}`. Each contour lists at least 3 distinct vertices cyclically, without repeating the first. Each contour must be simple: non-adjacent edges may not meet, and adjacent edges may not overlap or backtrack. Collinear intermediate vertices are allowed. Its enclosed area must be nonzero. The boundaries of any two contours must be disjoint, with no crossing or touching, even at one point. **Openings and islands are encoded by nesting parity:** a point is open if it lies inside an odd number of contours. Thus a top-level contour bounds an opening, a contour inside it bounds an opaque island, a contour inside that island bounds another opening, and so on. Several top-level contours give several components. Vertex orientation (clockwise or counterclockwise) is ignored. Raw area: $B=\sum_i(-1)^{\mathrm{depth}_i}\,\mathrm{area}_i$, where $\mathrm{depth}_i$ is the number of other contours containing contour $i$. Two openings that touch at a single point cannot be written as contours. Use the rectangle encoding or separate them.

Coordinates are JSON integers or strings of the form `"p"`, `"p/q"` or `"d.ddd"`, with an optional sign and exact rational value. JSON floating-point numbers, exponents and zero denominators are rejected. Duplicate JSON keys are rejected. Any other top-level fields, including claimed scores, are ignored. An optional `integration_cover` field may supply interior rectangles, a dyadic `auto_depth` from 0 to 12, or a `grid`. It only tightens the numerical bound and never changes $A$. The evaluator proves it lies inside $A$ and counts all uncovered area in the error.

**Area normalization: automatic rescaling, not an input constraint.** The raw open area $B>0$ may be any positive rational; the input is not required to have area 900 mm². The evaluator computes $B$ exactly. It then applies the homothety centered at the raw origin,

```math
\mathbf{x}_{\text{physical}}=\frac{R}{\sqrt{B}}\;\mathbf{x}_{\text{raw}},\qquad R=30\ \text{mm},
```

so the physical open area is exactly $R^2=900\ \text{mm}^2$. The raw origin is the aperture axis and the raw $x$ axis is the long side of the scan strip. Uniform scaling of a file therefore does not change its score, but translation or rotation does.

**Support disk: checked after rescaling, never enforced by shrinking.** After normalization every rectangle corner or contour vertex must satisfy $x^2+y^2\le B$ in exact rational arithmetic, so its physical radius is at most 30 mm. The disk is closed, so vertices exactly on the circle are accepted. Because the disk is convex, this is equivalent to $A$ lying in the disk. A design violating it is rejected as invalid geometry. It is not shrunk or recentered. Everything outside $A$, including the whole plane outside the 30 mm disk, is opaque.

## Objective and completion criterion

$P_A(f,\mathbf{x}_s)$ and $P_{\mathrm{ref}}(f)$ are defined by the integrals above, and $J(A)$ is the continuous minimum of $G_A=|P_A/P_{\mathrm{ref}}|^2$ over every source position in the 9 mm × 1 mm strip and every frequency from 360 to 440 kHz. The common on-axis reference is nonzero over the band and is used at **every** source position.

Maximize J(A). The task asks for a certified improvement over the strong, frozen comparison aperture shipped with the final task: the submitted design's certified lower bound must exceed that reference's certified upper bound. Admissible geometry alone is not an improvement. The comparison uses the exact threshold 5484789/1000000, rounded upward from the reference upper bound. The candidate continuous-domain lower bound must strictly exceed this threshold. Reference hashes and the rule are in `comparison.json`; optimization attempts are recorded in `BENCHMARKS.zh.md`. The evaluator pins that comparison independently of the submission.

A global-optimality proof is a separate contribution, not required for a construction.

## Submission and verification

Submit the aperture geometry in one of the two encodings above. The evaluator checks admissibility exactly and rescales the opening to 900 mm². It then independently encloses the receive-power score over the full continuous position-frequency domain, including spatial integration, series truncation, rounding and parameter-cover errors. Its lower bound uses $|D(z)|\le1$, which is conservative by at most 0.074 %. A verified lower bound strictly above 5.484789 completes the construction task. Invalid geometry never scores. Resource exhaustion leaves the attempt incomplete.

The receiver coherently averages pressure over its finite face before power is calculated, so phase cancellation within that face affects the score. The same equations, in dimensionless form, are in the [mathematical model](MATHEMATICAL-MODEL.md). See the [submission format](SUBMISSION-FORMAT.md) and [verification details](VERIFICATION.md) for the runnable interface and controls.
