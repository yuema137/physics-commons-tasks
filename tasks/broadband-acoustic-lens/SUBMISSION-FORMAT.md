# Geometry submission and replay

Submit one UTF-8 JSON file, at most 1 MiB. Coordinates are integers or exact decimal/fraction strings; floating JSON numbers and exponent notation are not supported. Coordinates are raw planar coordinates: the evaluator computes their total open area B and divides every coordinate by sqrt(B). The resulting dimensionless opening must fit in the unit disk, corresponding to the 30 mm support radius and 900 mm² open area.

A rectangle-union design is:

```json
{"version":2,"kind":"rectangles","rectangles":[["-1/2","1/2","-1/2","1/2"]]}
```

Each row is `[xmin,xmax,ymin,ymax]`. Width and height must be positive. Interiors must not overlap; shared boundaries are permitted. This simple example illustrates the format and is not a completed answer.

For general polygons use:

```json
{"version":2,"kind":"contours","contours":[[["-1/2","-1/2"],["1/2","-1/2"],["1/2","1/2"],["-1/2","1/2"]]]}
```

Each contour lists vertices cyclically without repeating its first vertex. Contours must be simple, and distinct boundaries must neither intersect nor touch. Nesting parity determines openings, holes and islands; orientation does not alter membership. Multiple outer contours are allowed.

An optional `integration_cover` object can supply `rectangles` in the same raw coordinates, or `auto_depth` (0 through 12). The cover affects numerical efficiency, not the opening. The evaluator proves its interior rectangles lie inside the opening and includes all uncovered area in its rigorous error bound. Finer covers and parameter cells can improve the bound within resource limits.

Replay from this directory:

```sh
docker build -t iypt-broadband-scan .
docker run --rm --network none --read-only --memory 3g --cpus 1 --pids-limit 64 --tmpfs /tmp:rw,noexec,nosuid,size=16777216 --mount type=bind,source=/absolute/path/aperture.json,target=/submission/aperture.json,readonly iypt-broadband-scan /submission/aperture.json
```

The image entrypoint computes the answer; it does not run submitted code. Exit 0 means verified improvement. A valid design with an insufficient lower bound returns exit 1 and its enclosure. Exit 2 reports an incomplete/resource-limited attempt. Parameter-cell counts `--nf`, `--nx`, `--ny` and `--budget` control computational effort. The evaluator fixes the physical instance, reference and strict threshold independently of the file.
