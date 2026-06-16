# Spark

> The distributed analytics engine you'll meet most often at biomedical
> data scale > 100 GB. Mature, multi-language, broad ecosystem.

## What Spark is

[Apache Spark](https://spark.apache.org/) is a distributed compute
engine for batch and streaming workloads. The execution model is RDDs
(Resilient Distributed Datasets) under the hood, with a high-level
DataFrame / SQL API on top. Most modern Spark code is DataFrame /
Spark SQL, not RDD.

Original paper: Zaharia et al. (2010),
[*Spark: Cluster Computing with Working Sets*](https://www.usenix.org/legacy/event/hotcloud10/tech/full_papers/Zaharia.pdf).

## The execution model

1. **Driver** runs your program; builds a logical query plan.
2. **Catalyst** optimises into a physical plan (joins, filter pushdown,
   column pruning).
3. **Tungsten** compiles parts of the plan into JVM bytecode for
   performance.
4. **Executors** run tasks in parallel on cluster nodes.
5. **Shuffles** exchange data between executors at stage boundaries
   (joins, aggregations).

The dominant performance lever is *avoiding shuffles*. Filter early,
project early (drop columns you don't need), broadcast-join small
tables.

## A worked biomedical example

```python
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("cohort").getOrCreate()

person = spark.read.parquet("s3://biodata/silver/person/")
condition = spark.read.parquet("s3://biodata/silver/condition/")

t2dm_codes = spark.read.parquet("s3://biodata/vocab/t2dm_concept_ids/")

cohort = (
    condition
    .join(F.broadcast(t2dm_codes), "concept_id")
    .groupBy("person_id")
    .agg(F.min("onset_date").alias("index_date"))
    .join(person.select("person_id", "year_of_birth"), "person_id")
    .filter(F.year("index_date") - F.col("year_of_birth") >= 18)
)

cohort.write.mode("overwrite").parquet("s3://biodata/gold/t2dm_cohort/")
```

Three deliberate choices:

- `F.broadcast(t2dm_codes)` because that table is small (~5k rows) and
  fits everywhere; broadcasting avoids the shuffle on the join.
- `groupBy().agg()` before the second join — fewer rows survive into
  the second join.
- Write Parquet, partitioned by something the consumer queries on (not
  shown; in this example the cohort is one row per person and doesn't
  need partitioning).

## When Spark is the right tool

- Datasets > 100 GB.
- The dominant operation is wide-join or aggregation.
- The cluster is already there (Databricks, EMR, Dataproc).
- The data lives in an open table format (Iceberg / Delta).

When it's not:

- Single-node-sized data (< 100 GB). DuckDB or Polars is faster, cheaper,
  and simpler.
- Streaming with low latency. Flink is better.
- Per-subject pipelines (genomics, imaging). Snakemake / Nextflow are
  better.

## Common skew patterns

- **Key skew.** One patient has 100k observations; others have 100.
  Detect with per-partition row counts; fix by salting the join key
  or by handling the heavy patient separately.
- **Group skew.** `GROUP BY concept_id` has one giant group (the
  default unmapped `0`).
- **Skewed file sizes.** An Iceberg compaction may produce
  variable-sized files. Stage a compaction step that targets a
  reasonable target (256 MB to 1 GB per Parquet file is the usual
  sweet spot).

## Reading the Spark UI

Open `localhost:4040` (or your cluster's UI). The screens to know:

- **Jobs** — per-action timing.
- **Stages** — per-stage timing; *task distribution histograms* reveal
  skew.
- **SQL** — per-query plan + per-operator metrics.
- **Storage** — what's cached.
- **Environment** — what version, what configs.

A 30-minute habit of opening the SQL tab after every job teaches you
more about Spark than any tutorial.

## Spark-on-Iceberg / Spark-on-Delta

In modern stacks Spark reads and writes Iceberg or Delta tables, not
raw Parquet. The table-format layer gives you ACID writes, schema
evolution, and time travel; Spark is just the execution engine.

A typical config:

```python
spark = (
    SparkSession.builder
    .config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions")
    .config("spark.sql.catalog.lake", "org.apache.iceberg.spark.SparkCatalog")
    .config("spark.sql.catalog.lake.type", "rest")
    .config("spark.sql.catalog.lake.uri", "https://catalog.example/")
    .getOrCreate()
)

spark.sql("SELECT * FROM lake.gold.cohort_t2dm").show()
```

## Where to next

[Streaming](streaming.md) — Spark Structured Streaming and its
alternatives.
