# Build with an immutable base image reference:
# docker build -f replication/Dockerfile --build-arg PYTHON_BASE_IMAGE=python:3.13-slim@sha256:<digest> .
ARG PYTHON_BASE_IMAGE
FROM ${PYTHON_BASE_IMAGE}
WORKDIR /workspace
COPY replication/requirements.lock.txt /tmp/requirements.lock.txt
RUN python -m pip install --no-cache-dir --require-hashes -r /tmp/requirements.lock.txt
COPY . .
RUN python -m pip install --no-cache-dir --no-deps -e .
CMD ["python", "-m", "pytest", "-q"]
