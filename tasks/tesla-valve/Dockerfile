ARG LEAN_BASE=iypt-batch-lean:4.34.0-rc1
FROM ${LEAN_BASE}
WORKDIR /task
ENV IYPT_MATHLIB_ROOT=/opt/mathlib PYTHONDONTWRITEBYTECODE=1
COPY . .
ARG CACHE_MODULES=""
RUN python3 tools/preload_mathlib.py "$CACHE_MODULES"
RUN python3 -m unittest discover -s tests -v
ENTRYPOINT ["python3", "verifier/check.py"]
CMD ["examples/primary-poiseuille"]
