# HPC and Slurm

> The substrate of academic biomedical research compute. Decades-old
> conventions, lots of moving parts, immense throughput once you know
> the patterns.

## What an HPC cluster looks like

```
login nodes  ─►  scheduler (Slurm / SGE / LSF / PBS)
                      │
                      ▼
compute nodes  ◄──► shared filesystem (NFS / Lustre / GPFS / BeeGFS)
                                     ▲
                                     └─► home, project, scratch
```

A user logs into a login node, queues a job, and the scheduler places
it on a compute node when resources are free.

## Slurm in 60 seconds

The dominant scheduler in 2026. Three commands cover 90% of usage:

```bash
sbatch myjob.sh           # submit a batch script
squeue -u $USER           # see your jobs
scancel 12345             # cancel job
```

A minimal Slurm script:

```bash
#!/bin/bash
#SBATCH --job-name=cohort
#SBATCH --time=04:00:00
#SBATCH --cpus-per-task=8
#SBATCH --mem=32G
#SBATCH --output=logs/%x-%j.out
#SBATCH --error=logs/%x-%j.err

set -euo pipefail
module load python/3.11
source .venv/bin/activate

python -m biodata_handbook.cohort \
    --input  fixtures/synthea-tiny \
    --output outputs/$SLURM_JOB_ID
```

Submit:

```bash
sbatch slurm/cohort.sh
```

## Per-subject parallelism with arrays

The natural shape for per-subject biomedical pipelines:

```bash
#SBATCH --array=1-100%10        # 100 subjects, max 10 concurrent
SUB=$(sed -n "${SLURM_ARRAY_TASK_ID}p" subjects.txt)
python pipeline.py --subject "$SUB"
```

100 subjects, 10 running at a time, the scheduler manages the rest.

## GPU jobs

```bash
#SBATCH --partition=gpu
#SBATCH --gres=gpu:1            # one GPU
```

For multi-GPU:

```bash
#SBATCH --gres=gpu:a100:4       # four A100s
#SBATCH --ntasks-per-node=4
```

## Filesystem layers

A typical HPC cluster has three storage tiers:

| Tier | Path | Purpose | Backup? |
|------|------|---------|---------|
| Home | `/home/$USER` | Configs, small files | Often yes |
| Project | `/project/<grant>` | Long-term data | Often yes |
| Scratch | `/scratch/$USER` or `$LOCAL_SCRATCH` | Job-local; cleared regularly | No |

Read inputs from `/project`, write hot intermediates to `$LOCAL_SCRATCH`,
copy final outputs back to `/project`. Doing all I/O against `/project`
hammers the shared filesystem and slows everyone.

## Containers on HPC

Apptainer is the standard.

```bash
module load apptainer
apptainer run \
    --bind /project/cohort:/data \
    docker://ghcr.io/your-org/cohort-pipeline:1.2.0 \
    --input /data/synthea-tiny --output /data/out
```

Or pre-build a SIF:

```bash
apptainer build cohort-1.2.0.sif docker://ghcr.io/your-org/cohort-pipeline:1.2.0
apptainer run --bind /project:/project cohort-1.2.0.sif ...
```

## Workflow managers on HPC

Snakemake and Nextflow both integrate natively with Slurm:

```bash
snakemake --executor slurm --jobs 100 --use-apptainer
nextflow run main.nf -profile slurm,apptainer
```

The workflow manager translates DAG nodes into Slurm jobs, parallelises
over the cluster, and handles retries.

## HPC-specific traps

- **Login-node abuse.** Long-running compute on a login node — never
  do it. Pollutes the shared resource; admins will kill the process and
  email you.
- **Forgetting `--mem`.** Default memory caps are low; OOM-killed jobs
  fail silently mid-pipeline.
- **Forgetting `--time`.** Default time limits are short; long jobs get
  cut off.
- **`module load` inside the container.** The container has its own
  userspace; HPC modules don't apply inside.
- **Lustre / GPFS small-file storm.** Loading 100k tiny files from a
  parallel filesystem can take an hour. Pack into TAR / Parquet first.
- **Environment differences between login and compute.** The login node
  may have CPU `avx512` and compute nodes don't, or vice versa. Build
  on the same architecture you run.
- **Permissions.** Project directories often have group permissions for
  a grant's team; getting them right takes some `chmod g+s`.

## Operational hygiene

- Job efficiency post-mortem: `seff <jobid>` shows actual vs. requested
  CPU / memory.
- Periodic check on long-running jobs (`squeue -u $USER --start`).
- Account-level quota awareness — you have only so much core-time per
  grant.
- A `sbatch` template per pipeline, not per run.

## Where to next

[Cloud](cloud.md) — the increasingly-common counterpart.
