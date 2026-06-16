# Distributed systems

> The conceptual ground under Spark, Flink, distributed file systems,
> and every cloud warehouse. You don't have to derive Paxos to use them
> well; you do have to know what they're trading off.

## The eight fallacies

L Peter Deutsch's classic list — believing any of them silently breaks
distributed systems:

1. The network is reliable.
2. Latency is zero.
3. Bandwidth is infinite.
4. The network is secure.
5. Topology doesn't change.
6. There is one administrator.
7. Transport cost is zero.
8. The network is homogeneous.

For biomedical engineers moving from HPC, the first three are the
common-bite. An S3 PUT *can* fail and you must retry; the round-trip to
a managed warehouse *is* visible; egress bandwidth *is* metered and
billed.

## CAP, then PACELC

[Brewer's CAP theorem](https://www.cs.berkeley.edu/~brewer/cs262b-2004/PODC-keynote.pdf)
says a partitioned system must choose between consistency and
availability. PACELC (Abadi 2012,
[10.1109/MC.2012.33](https://doi.org/10.1109/MC.2012.33)) extends it:
in normal operation you trade between latency and consistency.

What this means in practice:

- A globally-replicated warehouse (BigQuery, Snowflake) is *eventually*
  consistent across regions; reads after writes can return stale data
  for seconds.
- A strongly-consistent OLTP system (Postgres, Spanner) pays latency
  for that guarantee.
- A FHIR API can return a stale read after a write because the index it
  reads from isn't synchronously updated.

In biomedical settings, this matters when an audit query "show me all
accesses to patient X in the last hour" might miss the most recent
access because the audit log is eventually consistent.

## Replication and consensus

- **Single leader.** One node writes, others replicate. Postgres,
  MySQL default. Simple; the leader is a single point of failure.
- **Multi-leader.** Multiple write nodes; conflict resolution required.
  Galera, Cassandra.
- **Leaderless.** Any node accepts writes; quorum reads. Dynamo,
  Cassandra, DynamoDB.
- **Consensus algorithms.** Paxos and Raft underpin distributed
  agreement. Etcd, Spanner, CockroachDB use Raft.

For biomedical engineers, the operationally useful read is: choose a
storage that fits your access pattern (analytic vs. transactional vs.
strict ledger), don't try to fight its consistency model.

## Sharding and partitioning

- **Horizontal partitioning.** Split rows across nodes by a key
  (`person_id % N`).
- **Vertical partitioning.** Split columns across stores (Parquet does
  this implicitly).
- **Shard rebalancing.** Adding a node requires moving data. Cheap with
  consistent hashing, expensive otherwise.

Iceberg, Delta, and Hudi do file-level partitioning over object
storage. Snowflake / BigQuery do internal micro-partitioning you don't
manage directly.

## Failure modes

What goes wrong in distributed systems:

- **Network partition.** Two halves of the cluster can't see each
  other; both think the other has failed.
- **Slow node.** A "straggler" makes a job wait forever. Spark
  speculation re-runs slow tasks elsewhere.
- **Clock skew.** Two nodes disagree about the time. Affects ordering,
  TTL, lease renewal. Synchronise with NTP / chrony / Spanner's
  TrueTime.
- **Byzantine failures.** A node lies, intentionally or due to bit-flips.
  Most data-engineering tooling assumes non-Byzantine.

## Worked applications in biomedical data

- **Site-federated genomic studies.** Several biobanks each hold a slice
  of data; a query must run partially at each site. The
  [GA4GH Beacon](../../standards/ga4gh.md) protocol is the canonical
  example; PALANTIR Foundry / Cosmos for N3C is another.
- **Multi-region warehouse.** A pharma's EU and US analytic stores must
  not cross borders without legal review (GDPR Article 46). Distributed
  query, federated SQL (Trino, Snowflake cross-cloud), or
  data-residency boundaries are the technical patterns.
- **Eventual consistency in HL7v2 routing.** A patient ADT update
  arrives at the lab system seconds before it arrives at the registry.
  Cross-system reports must tolerate this skew.

## Reading list

- Kleppmann, *Designing Data-Intensive Applications* (O'Reilly, 2017).
  The canonical text. Read it.
- [Distributed Systems for Fun and Profit](https://book.mixu.net/distsys/single-page.html)
  (Mikito Takada, 2013) — free.
- Tanenbaum & Van Steen, *Distributed Systems* (3rd ed., 2017) — free
  PDF from the authors.

## Where to next

[Spark](spark.md) — the most-deployed distributed analytics engine.
