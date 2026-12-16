# Checker, tests and trials use only the Python standard library.
FROM python:3.11-slim@sha256:7032841967d07aa3353905945dc186901c89b6b319c61425f4439f677a4a8a34
ENV PYTHONDONTWRITEBYTECODE=1
WORKDIR /task
COPY . .
RUN python -m unittest discover -s tests -p 'test_*.py'
USER 65534:65534
ENTRYPOINT ["python", "verifier/check.py"]
CMD ["examples/published-pz-n20", "--expect-n", "20"]
