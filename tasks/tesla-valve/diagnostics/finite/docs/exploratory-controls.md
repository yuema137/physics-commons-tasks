# Additional bounded control

The coarse-mesh narrow-throat mask

```text
...##...
........
...##...
...##...
```

(rows bottom to top) was tested at inertia 10 with
`certify(Model(rows,1),10,+1)`. Its 435-unknown nonlinear root was enclosed,
but the subsequent sufficient energy test returned
`energy-stability certificate inconclusive`. It is not a passing design.
This does not establish that its continuum flow is unstable. The result
illustrates why the mathematical energy condition is part of the supported
finite design class rather than an implicit assumption about all geometries.
