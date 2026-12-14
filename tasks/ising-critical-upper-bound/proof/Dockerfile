FROM iypt-batch-lean:4.34.0-rc1
WORKDIR /task
COPY proof /task/proof
COPY verifier /task/verifier
ARG EXTRA_MATHLIB_IMPORTS=""
RUN python3 proof/prepare_imports.py /opt/mathlib ${EXTRA_MATHLIB_IMPORTS}
ENV ISING_MATHLIB_ROOT=/opt/mathlib PYTHONDONTWRITEBYTECODE=1
ENTRYPOINT ["python3", "verifier/check_proof.py"]
