# GPUs and accelerators

> The expensive resource. Where most ML compute lives in 2026.

## What you'll meet

| GPU | Memory | Common use |
|-----|--------|------------|
| NVIDIA H100 | 80 GB / 94 GB | Frontier training and inference |
| NVIDIA A100 | 40 / 80 GB | Mainstream training (still very common) |
| NVIDIA L40 / L40S | 48 GB | Inference + light training |
| NVIDIA H200 | 141 GB | Frontier 2024-2025 |
| NVIDIA B100 / B200 | larger | Frontier 2025+ |
| NVIDIA RTX 6000 / 4090 | 24-48 GB | Workstation, dev |
| AMD MI300X | 192 GB | ROCm; gaining traction |
| Google TPU v4/v5 | host-attached | Google-only |
| AWS Trainium / Inferentia | host-attached | AWS-only |

The dominant runtime is still NVIDIA CUDA; AMD and TPU are growing but
the software ecosystem (CUDA libraries, custom kernels) keeps NVIDIA
dominant.

## When you need a GPU

- Deep-learning training of any non-trivial model.
- Inference at throughput.
- Large-batch image preprocessing (pathology tiling, GPU-accelerated
  registration).
- Some genomic tools (Parabricks, NVIDIA's DRAGEN-equivalent).

When you *don't*:

- Tabular ML — boosting on CPUs is usually faster.
- SQL analytics — warehouses are CPU-bound.
- Most DE pipelines.

A "throw a GPU at it" reflex when the bottleneck is I/O wastes money.

## Memory is the binding constraint

Modern foundation models don't fit on smaller GPUs. Mitigations:

- **Quantisation** — 4-bit / 8-bit weights. A 70B model fits in ~40 GB
  at 4-bit.
- **Model parallelism** — split layers across GPUs (tensor / pipeline
  parallelism).
- **Activation checkpointing** — recompute activations on backward
  pass; saves memory at the cost of compute.
- **LoRA fine-tuning** — keep the base model frozen and quantised;
  only update small adapters.

## Multi-GPU training

For training on multiple GPUs:

- **DDP** (Distributed Data Parallel) — replicate the model, split
  the data. The default.
- **FSDP / DeepSpeed ZeRO** — shard the model parameters across GPUs.
  Required for models that don't fit on one GPU.
- **Tensor parallelism** — split tensors within a layer across GPUs.
  Used at very-large scale.

PyTorch FSDP is the modern default for biomedical training that
needs more than a single GPU.

## Inference serving

For deployed models:

- **vLLM** — high-throughput LLM serving with PagedAttention.
- **TensorRT-LLM** — NVIDIA-optimised LLM inference.
- **Triton Inference Server** — multi-framework serving.
- **Ray Serve** — Python-native serving for arbitrary models.

For clinical models, latency matters: a sepsis-prediction model with
30 s end-to-end latency is too slow. Profile.

## Sharing GPUs

- **MIG** (Multi-Instance GPU) on A100 / H100 — physical partitioning
  into 7 smaller GPUs. Useful for dev environments.
- **Time-sharing** — multiple jobs queue on one GPU. Slurm's
  `--gres=gpu:1` enforces serial; Kubernetes device plugins similar.
- **Per-process memory caps** in PyTorch (`torch.cuda.set_per_process_memory_fraction`)
  can let two small jobs co-locate.

## Power and thermal

A modern frontier GPU draws 700-1000 W. Eight in one chassis is 5-8 kW.
Data centre cooling and power become real constraints. For on-prem,
this drives PUE planning, rack density, and sometimes liquid cooling.

## Operational hygiene

- Tag GPU resources by user / project. Idle GPUs are the most expensive
  thing in your cloud bill.
- Auto-stop policies on dev instances (1 hour idle → stop).
- Spot / preemptible instances for batch training (60-90% cheaper, but
  must checkpoint).
- Profile training: `torch.profiler`, NVIDIA Nsight Systems. Saturating
  the GPU at 30% means you're I/O-bound.

## Biomedical-specific notes

- **Reproducibility on GPU.** Floating-point ordering on GPU can differ
  across runs. Set `torch.use_deterministic_algorithms(True)` for
  exact reproducibility; pay a performance cost.
- **PHI on shared GPU.** A shared GPU running multiple jobs shares
  memory across contexts. For high-sensitivity PHI workloads, use
  exclusive-access scheduling.
- **Tenant separation in cloud GPU.** Confidential computing on GPU
  (NVIDIA Confidential Compute) is emerging; not widely deployed yet.

## Where to next

[Trusted research environments](tres.md) — the deployment pattern
that often hosts the GPU clusters.
