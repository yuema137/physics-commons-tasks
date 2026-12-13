FROM python:3.11-slim@sha256:7032841967d07aa3353905945dc186901c89b6b319c61425f4439f677a4a8a34
WORKDIR /task
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY verifier ./verifier
COPY tests ./tests
COPY examples ./examples
RUN python -m unittest discover -s tests -p 'test_*.py'
ENTRYPOINT ["python", "verifier/check.py"]
CMD ["examples/square"]
