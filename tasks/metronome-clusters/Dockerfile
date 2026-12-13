FROM iypt-batch-lean:4.34.0-rc1
WORKDIR /task
ENV IYPT_MATHLIB_ROOT=/opt/mathlib
COPY . .
ARG CACHE_MODULES=""
RUN python3 tools/preload_mathlib.py "$CACHE_MODULES"
RUN python3 -m unittest discover -s tests -v
RUN python3 tools/check_environment.py
ENTRYPOINT ["python3", "verifier/check.py"]
CMD ["examples/false-proof"]
