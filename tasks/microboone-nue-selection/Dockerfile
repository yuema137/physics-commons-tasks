# docker build -t microboone-nue .        then: docker run --rm --network none microboone-nue
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 g++ && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements.txt
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HOME=/tmp
WORKDIR /package
COPY . /package
CMD ["sh", "-c", "python -m pytest -q -p no:cacheprovider tests && python conformance/run.py && python conformance/mutate.py && sh conformance/second/run.sh"]
