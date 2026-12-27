# Tests, data preparation, example and scoring. Models with other needs: add their packages in an image of your own.
FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76
RUN apt-get update && apt-get install -y --no-install-recommends libgomp1 ca-certificates && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
ENV HOME=/tmp USER=user PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /package
