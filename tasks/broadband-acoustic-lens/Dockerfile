FROM python:3.12-slim@sha256:2c941e860699f878900b0edc2403613c234d4b32eda3cc9fa7036991a2a63c4a
ENV PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
WORKDIR /task
RUN pip install --no-cache-dir --only-binary=:all: --no-deps python-flint==0.8.0
COPY verifier ./verifier
COPY comparison.json ./comparison.json
COPY benchmarks/certify_pixel_control.py benchmarks/192-sequential_phase_lp_from_cylindrical_elliptic_rank.npz benchmarks/reference-aperture.json benchmarks/reference-192-continuum.json benchmarks/reference-192-witness.json ./benchmarks/
COPY general-controls/reference192.json ./examples/reference192.json
RUN python -m unittest discover -s verifier -p 'test_geometry.py'
USER 65534:65534
ENTRYPOINT ["python","verifier/check.py"]
CMD ["examples/reference192.json"]
