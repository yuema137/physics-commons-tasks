# Shared Lean environment

The two proof tasks share Lean 4.34.0-rc1 and Mathlib commit
`de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`.
The release archive is checked against the SHA-256 value in the official
Lean release metadata, for either Linux amd64 or arm64. Toolchain installation
is confined to the container.

Build once from the batch directory:

```sh
docker build -f container/Dockerfile.lean -t iypt-batch-lean:4.34.0-rc1 container
```

Then build the task-specific proof images using each package's README.
Downloading the toolchain and Mathlib cache needs network access at build
time. Verification runs from the resulting images without network access.
