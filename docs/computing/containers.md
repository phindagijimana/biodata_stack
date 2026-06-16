# Containers (Docker, Apptainer)

> The unit of portable, reproducible packaging. If your pipeline runs
> in a container, it runs everywhere.

## What containers are

A *container* is a process that runs in an isolated namespace
(filesystem, network, PID) with a packaged userspace. Compared to a
VM, it shares the host kernel — lighter, faster to start.

The OCI (Open Container Initiative) standard makes images portable
across runtimes: Docker, Podman, containerd, CRI-O, Apptainer.

## A minimum Dockerfile for a biomedical pipeline

```dockerfile
FROM python:3.11-slim

# System deps for nibabel, pydicom, dcm2niix
RUN apt-get update && apt-get install -y --no-install-recommends \
        dcm2niix git \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install lockfile-pinned deps for reproducibility
COPY pyproject.toml uv.lock ./
RUN pip install --no-cache-dir uv && \
    uv pip install --system --requirements uv.lock

COPY src/ ./src/
COPY examples/ ./examples/

ENTRYPOINT ["python", "-m", "biodata_handbook"]
```

Properties:

- Tiny base image (`python:3.11-slim`).
- Distinct layers: system deps, Python deps, code. Cache invalidates
  only when a layer's inputs change.
- Lock-file pinned dependencies (covered in
  [Dependency management](dependencies.md)).
- Explicit ENTRYPOINT.

## Docker vs. Apptainer

| Aspect | Docker | Apptainer (Singularity) |
|--------|--------|--------------------------|
| Privilege model | Root daemon | User-space; no daemon |
| HPC compatibility | Hard (root required) | Yes (designed for HPC) |
| Cloud / k8s | Default | Conversion required |
| Image format | OCI | OCI + SIF (Apptainer-native) |
| Bind mounts | `-v src:dst` | `-B src:dst` |

A pipeline destined for both HPC and cloud should be designed Docker-
first, then convert to SIF (`apptainer build`) for HPC use. The
biomedical ecosystem largely standardises on Docker for build, SIF for
HPC execution.

## BioContainers

[BioContainers](https://biocontainers.pro/) auto-builds Docker images
for ~10k bioinformatics tools, with stable versioned tags. If a tool
you need is BioConda-packaged, it's also BioContainerised.

Use them as base images or run them directly:

```bash
docker run --rm -v $PWD:/data \
    quay.io/biocontainers/dcm2niix:1.0.20240202--h714b62f_0 \
    -o /data/out /data/in
```

## Container registries

| Registry | Use |
|----------|-----|
| Docker Hub | Public; rate-limited |
| GHCR (GitHub Container Registry) | Public + private; aligned with repo |
| AWS ECR / GCP Artifact Registry / Azure ACR | Private cloud-native |
| Quay.io | Public + private; BioContainers home |
| Harbor | Self-hosted |

For biomedical / clinical use, a private registry inside the
organisation's VPC, with image-signing (cosign) and vulnerability
scanning (Trivy, Grype), is the right setup.

## Containerising research

Research code that publishes a container with the *exact* image used in
the published analysis is the gold standard for reproducibility. Tag the
image with the commit SHA + a meaningful version:

```
ghcr.io/your-org/cohort-pipeline:1.2.0-f3a9c7b
ghcr.io/your-org/cohort-pipeline:1.2.0-f3a9c7b@sha256:abcd...
```

The `@sha256:` digest is the strongest pin — bytes-identical content.

## Common traps

- **Image size.** A naive `FROM ubuntu:22.04` + CUDA + PyTorch image is
  10 GB. Slim base + multi-stage builds + careful layer ordering can
  cut this in half.
- **Caching surprises.** `COPY .` before installing deps invalidates
  cache on every code change. Install deps first, then COPY source.
- **Secrets in layers.** A `RUN curl -H "Authorization: Bearer X"` leaves
  the token in the image history. Use `--mount=type=secret` (BuildKit).
- **Root inside the container.** Default is root. Add a non-root user
  and `USER`. Most clinical-grade Kubernetes clusters refuse root.
- **GPU drivers.** The host has the NVIDIA driver; the container has the
  CUDA toolkit. Use the NVIDIA Container Runtime; see
  [GPUs](gpus.md).

## Where to next

[HPC and Slurm](hpc-slurm.md) or [Cloud](cloud.md) — the substrates
that run the container.
