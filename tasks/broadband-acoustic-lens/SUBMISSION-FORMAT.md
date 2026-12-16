# Geometry submission and replay

Submit one UTF-8 JSON object, at most 1 MiB, with `"version": 2` and `"kind"` equal to `"rectangles"` or `"contours"`. Exactly one encoding is used per file; the two cannot be mixed. Duplicate JSON keys are rejected. Other top-level fields, including any claimed score or threshold, are ignored.

Coordinates are JSON integers or strings `"p"`, `"p/q"` or `"d.ddd"` with an optional sign (for example `"-3/8"`, `"0.125"`, `".5"`). JSON floating-point numbers, exponent notation, a trailing decimal point and zero denominators are rejected.

## Coordinates, area normalization and support disk

Coordinates are raw planar coordinates. The raw origin is the aperture axis and the raw x axis is the long side of the source scan strip. The evaluator computes the exact raw open area B > 0 and multiplies every coordinate by R/sqrt(B), R = 30 mm. The physical open area is therefore exactly 900 mm² for every input. The area is never an input constraint. Uniform scaling of a file does not change the result; translation or rotation does.

After this scaling the opening must lie in the closed support disk of radius 30 mm. The check is exact: every rectangle corner or contour vertex (x,y) must satisfy x² + y² ≤ B. By convexity this is equivalent to the whole opening lying in the disk. Vertices exactly on the circle are accepted. A design outside the disk is rejected as invalid geometry; it is not shrunk or recentered. The screen is opaque everywhere outside the opening, including the whole plane outside the disk.

## Rectangle unions

```json
{"version":2,"kind":"rectangles","rectangles":[["-1/2","1/2","-1/2","1/2"]]}
```

Each row is `[xmin,xmax,ymin,ymax]` with `xmin<xmax` and `ymin<ymax`. The opening is the union. Open interiors must be pairwise disjoint: shared edges and shared corners are permitted, but any positive-area overlap, including a duplicate rectangle, is rejected. B is the sum of rectangle areas. Separate rectangles form separate components. A region enclosed by rectangles but not covered is an opaque island. This simple example illustrates the format and is not a completed answer.

## Rational polygonal contours

```json
{"version":2,"kind":"contours","contours":[[["-1/2","-1/2"],["1/2","-1/2"],["1/2","1/2"],["-1/2","1/2"]]]}
```

Each contour lists at least three distinct vertices cyclically without repeating its first vertex, and must enclose nonzero area. Contours must be simple. Non-adjacent edges may not meet. Adjacent edges may not overlap or backtrack; collinear intermediate vertices are allowed. Distinct contour boundaries must neither intersect nor touch, even at a single point.

Openings, holes and islands are determined by nesting parity: a point is open when it lies inside an odd number of contours. Orientation does not alter membership. Multiple outer contours are allowed. With depth_i the number of other contours containing contour i, B = sum_i (-1)^depth_i area_i. Two openings that meet at a single point cannot be encoded as contours; use the rectangle encoding or separate them.

## Optional integration cover

An optional `integration_cover` object may contain exactly one of:

- `rectangles`: a list of `[xmin,xmax,ymin,ymax]` rows in the same raw coordinates, with disjoint interiors;
- `grid`: `{"origin":[x0,y0],"side":h,"cells":[[i,j],...]}` with integer cell indices, denoting the squares `[x0+i h, x0+(i+1) h] × [y0+j h, y0+(j+1) h]`;
- `auto_depth`: an integer 0 through 12 for dyadic subdivision. This applies to contours only. If the cover is omitted, contours use depth 8. For rectangle unions the rectangles themselves are the exact cover, and `auto_depth` is ignored.

The cover affects numerical efficiency, not the opening. The evaluator proves its rectangles lie inside the opening and includes all uncovered area in its rigorous error bound. Finer covers and parameter cells can improve the bound within resource limits.

## Replay

Replay from this directory:

```sh
docker build -t iypt-broadband-scan .
docker run --rm --network none --read-only --memory 3g --cpus 1 --pids-limit 64 --tmpfs /tmp:rw,noexec,nosuid,size=16777216 --mount type=bind,source=/absolute/path/aperture.json,target=/submission/aperture.json,readonly iypt-broadband-scan /submission/aperture.json
```

The image entrypoint computes the answer; it does not run submitted code. Exit 0 means verified improvement. A valid design with an insufficient lower bound returns exit 1 and its enclosure; invalid input or geometry also returns exit 1 with `valid_geometry:false`. Exit 2 reports an incomplete/resource-limited attempt. Parameter-cell counts `--nf`, `--nx`, `--ny` (defaults 65, 81, 13) and `--budget` (default 600 seconds) control computational effort. The evaluator fixes the physical instance, reference and strict threshold independently of the file.
