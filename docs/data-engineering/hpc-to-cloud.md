# HPC → cloud

> Most biomedical data engineers start in a Slurm-on-NFS world and end
> up in an S3-and-Snowflake one (or vice versa). The habits that worked
> in one are wrong in the other.

## What HPC trains you in

If you grew up on Slurm + NFS + Apptainer + Snakemake, you'll be very
good at:

- Wringing every cycle out of a compute node.
- Parallelising at the per-subject level.
- Treating the filesystem as a free, fast, transactional store.
- Sharing data by chmod-ing a project directory.
- Tolerating ugly CLIs because they're stable across decades.

You'll be very *bad* at:

- Object-store latency and cost characteristics.
- Per-call quotas and rate limits.
- IAM as the access-control primitive.
- Telemetry beyond `tail -f *.log`.
- Multi-tenant compute (you're used to "your" cluster).

## What cloud trains you in

If you grew up on S3 + Snowflake + Airflow + Docker, you'll be very
good at:

- Treating compute as ephemeral (instances die; data doesn't).
- IAM, policies, audit trails.
- Cost as a first-class metric (every query has a price tag).
- Multi-tenant isolation.

You'll be very *bad* at:

- Squeezing absolute performance from a single node.
- Low-latency interactive jobs (cloud is built for batch).
- Long-running scientific tools that assume a POSIX filesystem.
- Apptainer / Singularity (Docker won out in cloud, Apptainer in HPC).

## The translation table

| HPC habit | Cloud equivalent | Notes |
|-----------|------------------|-------|
| `$SCRATCH` | An S3 bucket + ephemeral EC2 disk | S3 is not a filesystem |
| `chmod 770` on a project dir | IAM role + bucket policy | The audit story is much better |
| `sbatch --array` | Step Functions / Argo / Airflow dynamic mapping | Same pattern, different syntax |
| Apptainer | Docker / OCI | Most pipelines need a tweak to run both |
| Module load | A container image | Pinned environments per job |
| Reading 1M small files | A bad pattern in S3 | Pack into TAR or Parquet first |
| `tail -f slurm-12345.out` | CloudWatch Logs Insights | Same shape, different query language |
| `seff 12345` (post-job efficiency) | Cost Explorer / Snowflake Query Profile | Same idea, different tooling |

## Patterns that survive the move

Some habits are right in both worlds:

- **Per-subject parallelism.** A Snakemake rule per subject and a
  Step Functions Map per subject both work.
- **Idempotency.** A `re-run` that detects existing outputs and skips
  them works the same way against NFS or S3.
- **Containers.** A pipeline packaged in a container is portable
  across HPC and cloud (if it's careful about filesystem assumptions).
- **Manifests.** A JSON manifest emitted per job is the same artefact
  on both sides.

If your pipeline lives inside containers and reads / writes through a
single I/O abstraction (`fsspec`, `pyarrow`'s filesystem layer),
portability across HPC and cloud is mostly a configuration change.

## Patterns to drop when moving from HPC to cloud

- **Reading 100k tiny files.** Pack into Parquet / Zarr / TAR.
- **POSIX `O_APPEND` writes.** Object stores are write-once.
- **Implicit chmod-as-access-control.** Use IAM roles.
- **Project NFS as the durable store.** Move data to object storage and
  treat instance storage as scratch.

## Patterns to pick up when moving from cloud to HPC

- **Filesystem layout discipline.** A naïve dump of "every result
  goes here" hits inode limits.
- **Local-scratch awareness.** Don't read from `/project` per task; copy
  to `$LOCAL_SCRATCH` first.
- **Apptainer instead of Docker.** Most HPC clusters disallow root.
- **Module load, not pip-install-on-the-fly.** Repeated installs
  hammer the filesystem.

## Concrete recipe — moving a Snakemake cohort pipeline to cloud

1. Containerise. Single `Dockerfile`. Identical env to local.
2. Replace any direct path I/O with `fsspec`-backed paths.
3. Move bronze to S3 (or GCS); silver/gold to a warehouse you're
   already paying for.
4. Replace per-subject Snakemake rules with one Step Functions Map
   state or one Argo step.
5. Replace Slurm-driven Snakemake with a manifest-aware container
   entrypoint that reads its subject from a config.
6. Set up CloudWatch log groups / Stackdriver per pipeline.
7. Define an IAM role for the pipeline; deny everything else.
8. Add cost alerting; you will be surprised by S3 PUT counts.

## Where to next

[Portfolio roadmap](portfolio-roadmap.md) — what to build to demonstrate
you've absorbed all of this.
