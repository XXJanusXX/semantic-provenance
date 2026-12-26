# Reproducibility package

This directory contains the build and execution scaffold. It is not yet a complete replication release: a hash-pinned dependency lock, immutable base image digest, licensed dataset package and externally approved frozen SAP must be supplied before an independent rerun.

## 1. Freeze dependencies

Use a clean Python 3.13 environment and install pip-tools. Compile the input constraints into a fully pinned, hash-verified lock:

    python -m pip install pip-tools
    pip-compile --generate-hashes --resolver=backtracking \
      --output-file=replication/requirements.lock.txt replication/requirements.in

Review and commit the generated lock file. Do not substitute an unpinned pip freeze output for a reviewed hash lock without recording the environment from which it was produced.

## 2. Pin the container base image

Resolve the selected Python base image to its immutable SHA-256 digest. Build:

    docker build -f replication/Dockerfile \
      --build-arg PYTHON_BASE_IMAGE='python:3.13-slim@sha256:<verified-digest>' \
      -t semantic-provenance-replication:local .

The placeholder must be replaced with a verified registry digest. Tags alone are not reproducible identifiers.

## 3. Prepare the governed inputs

Provide a dataset manifest with its verified manifest_digest, source_references and source_registry_digest; the matching source-register JSON; an experiment manifest bound to the dataset digest and exact Git revision; a frozen SAP JSON document with its approval reference and verified digest; the committed hash-pinned dependency lock; and the immutable container image reference.

The repository does not bundle third-party datasets. Confirm licence rights, citation requirements, access conditions and redistribution permissions before including data in a replication package.

## 4. Run preflight

    python replication_preflight.py \
      --dataset-manifest path/to/dataset-manifest.json \
      --experiment-manifest path/to/experiment-manifest.json \
      --sap-plan path/to/frozen-sap.json \
      --environment-lock replication/requirements.lock.txt \
      --container-image 'python:3.13-slim@sha256:<verified-digest>' \\\n      --source-register research/source-register.json

Preflight verifies manifest digests, source-register digest, registered source IDs, record identifiers, exact citation matches and source admission status, dataset/experiment linkage, exact code revision, frozen SAP status, lock-file presence and immutable container pinning. It does not authorise an experiment or validate dataset licensing.

## 5. Independent rerun

After preflight, an independent researcher should build the container, execute the protocol-approved benchmark command, preserve stdout/stderr and generated manifests, calculate output digests, and compare them against the declared reproducibility criteria. Record deviations rather than silently correcting them. Do not execute SCI-12 pilot or confirmatory conditions without separate explicit authorisation under the applicable protocol and SAP.
