# Contributing to `rapidsai/docker`

## Requirements

Building the images requires `docker` `>=18.09` with [`buildkit`](https://docs.docker.com/build/buildkit/).

## Building the images locally

To build the images locally, you may use the following snippets.

```sh
# one of ('amd64', 'arm64')
export CPU_ARCH=amd64

# CUDA, Python, and Linux versions from the newest CUDA entry in matrix.yaml
eval "$(
  ci/compute-matrix.sh \
    | jq -r '.include | max_by(.CUDA_VER | split(".") | map(tonumber)) | to_entries[] | select(.value | type == "string") | "export \(.key)=\(.value)"'
)"

# Version in {major}.{minor}, from the most recent git tag
export RAPIDS_VER=$(git describe --tags --abbrev=0 | sed -E 's/^v([0-9]+\.[0-9]+).*/\1/')

# rapidsai/base
docker build $(ci/compute-build-args.sh) \
    --target=base \
    -t rapidsai/base:local \
    -f Dockerfile \
    context/

# rapidsai/cuvs-bench
docker build $(ci/compute-build-args.sh) \
    -t rapidsai/cuvs-bench:local \
    -f ./cuvs-bench/gpu/Dockerfile \
    context/

# rapidsai/cuvs-bench-cpu
docker build $(ci/compute-build-args.sh) \
    -t rapidsai/cuvs-bench-cpu:local \
    -f ./cuvs-bench/cpu/Dockerfile \
    context/

# rapidsai/notebooks
docker build $(ci/compute-build-args.sh) \
    --target=notebooks \
    -t rapidsai/notebooks:local \
    -f Dockerfile \
    context/
```

## Cleaning Up

Every build first writes images to the https://hub.docker.com/r/rapidsai/staging repo on DockerHub,
then pushes them on to the individual repos like `rapidsai/base`, `rapidsai/notebooks`, etc.

A scheduled job regularly deletes old images from that `rapidsai/staging` repo.
See https://github.com/rapidsai/workflows/blob/main/.github/workflows/cleanup_staging.yaml for details.

If you come back to a pull request here after more than a few days and find that jobs are failing with errors
that suggest that some necessary images don't exist, re-run all of CI on that pull request to produce new images.
