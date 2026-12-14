FROM rust:1.97.1-bookworm@sha256:0e2bcaef56d041a486784e54104a81aebe0da44bd03019bd70bc0401e42e4a97 AS native_builder
WORKDIR /build
COPY native/inertia.rs .
RUN rustc --edition=2021 -O -C panic=abort -C strip=symbols inertia.rs -o inertia_native

FROM python:3.12-slim-bookworm@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /task
COPY . .
COPY --from=native_builder /build/inertia_native /task/verifier/inertia_native
USER 65534:65534
ENTRYPOINT ["python", "verifier/check.py"]
CMD ["/submission"]
