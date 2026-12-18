# NVIDIA CUDA-X Data Science

## Overview

The NVIDIA CUDA-X libraries for data science execute end-to-end data science and analytics pipelines entirely on GPUs. They rely on NVIDIA® CUDA® primitives for low-level compute optimization, and expose GPU parallelism and high-bandwidth memory speed through user-friendly Python interfaces.

Visit [NVIDIA CUDA-X Data Science](https://developer.nvidia.com/topics/ai/data-science/cuda-x-for-data-science) for more information.

**NOTE:** Review our [platform support requirements](https://docs.nvidia.com/datascience/platform-support/) to ensure you have a compatible system!

### Current Version - v27.02

Libraries included in the images:

- `cuDF`
- `cuDF-Polars`
- `cuML`
- `cuGraph`
- `cuVS`
- `cuCIM`
- `Dask-CUDA`
- `nvForest`
- `RMM`
- `UCXX`
- `XGBoost`

### Image Types

These images are based on [`nvidia/cuda`](https://hub.docker.com/r/nvidia/cuda).
They provide `amd64` & `arm64` architectures [where supported](https://docs.nvidia.com/datascience/platform-support/).

There are two types:

- `rapidsai/base` - contains an environment ready for use.
  - **TIP: Use this image in pipelines and production workflows.**
- `rapidsai/notebooks` - extends `rapidsai/base` by adding a [`jupyterlab` server](https://jupyter.org/), example notebooks, and dependencies.
  - **TIP: Use this image to explore the libraries through notebooks and examples.**

### Image Tag Naming Scheme

The tag naming scheme incorporates key platform details into the tag as shown below:

```text
27.02-cuda13
^         ^
|         |
|         |
|         CUDA major version
|
Version
```

**Note: Nightly builds append an `a` to the version (e.g., `27.02a-cuda13`).**

**Note on CUDA versioning**:
- **25.12 and later**: CUDA version tags are major-only (e.g., `cuda12`, `cuda13`).
- **25.10**: Both major.minor version tags (e.g., `cuda12.9`, `cuda13.0`) and major version tags (e.g., `cuda12`, `cuda13`). The major version tags are created by retagging the latest minor version builds.
- **25.08 and older**: CUDA version tags are major.minor (e.g., `cuda12.9`).

## Usage

The `rapidsai/base` image starts with an [`ipython` shell](https://ipython.org/) by default.

The `rapidsai/notebooks` image starts with the [JupyterLab notebook server](https://jupyter.org/) by default.

### Container Ports

`rapidsai/notebooks` exposes port `8888` for the [JupyterLab notebook server](https://jupyter.org/).

### Environment Variables

The following environment variables can be passed to the `docker run` commands:

- `EXTRA_CONDA_PACKAGES` - used to install additional `conda` packages in the container. Use a space separated list of values
- `CONDA_TIMEOUT` - how long (in seconds) the `conda` command should wait before exiting
- `EXTRA_PIP_PACKAGES` - used to install additional `pip` packages in the container. Use a space separated list of values
- `PIP_TIMEOUT` - how long (in seconds) the `pip` command should wait before exiting

Example:

```sh
$ docker run \
    --rm \
    -it \
    --pull always \
    --gpus all \
    --shm-size=1g --ulimit memlock=-1 --ulimit stack=67108864 \
    -e EXTRA_CONDA_PACKAGES="jq" \
    -e EXTRA_PIP_PACKAGES="beautifulsoup4" \
    -p 8888:8888 \
    rapidsai/notebooks:27.02-cuda13
```

### Bind Mounts

Mounting files/folders to the locations specified below provide additional functionality for the images.

- `/home/rapids/environment.yml` - a YAML file that contains a list of dependencies that will be installed by `conda`. The file should look like:

```yml
dependencies:
  - beautifulsoup4
  - jq
```

Example:

```sh
$ docker run \
    --rm \
    -it \
    --pull always \
    --gpus all \
    --shm-size=1g --ulimit memlock=-1 --ulimit stack=67108864 \
    -v $(pwd)/environment.yml:/home/rapids/environment.yml \
    rapidsai/base:27.02-cuda13
```

### Use JupyterLab to Explore the Notebooks

The `rapidsai/notebooks` container includes example notebooks in `/home/rapids/notebooks`.

### Extending the Images

All images use `conda` as their package manager, and all packages are available in the `base` conda environment. These images run as the `rapids` user.

### Access Documentation within Notebooks

You can check API documentation inside the JupyterLab notebook using a `?` command, like this:
```
[1] ?cudf.read_csv
```
This prints the function signature and its usage documentation. If this is not enough, you can see the full code for the function using `??`:
```
[1] ??cudf.read_csv
```
Check out the [documentation](https://docs.nvidia.com/datascience/) for more detailed information.

## More Information

Check out the [User Guides](https://docs.nvidia.com/datascience/user-guide/) and [XGBoost](https://xgboost.readthedocs.io/en/latest/) API docs.

## Where can I get help or file bugs/requests?

Please submit issues with the container to this GitHub repository: [https://github.com/rapidsai/docker](https://github.com/rapidsai/docker/issues/new)

For issues with individual libraries like cuDF, cuML, RMM, or others, file an issue in the related GitHub project.

Additional help can be found on [Stack Overflow](https://stackoverflow.com/tags/rapids).
