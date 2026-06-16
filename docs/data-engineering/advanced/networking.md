# Networking essentials

> The layer beneath. You don't need to subnet a /16 to do biomedical
> data engineering; you do need to know what a VPC, NAT gateway, and
> presigned URL actually do.

## OSI and TCP/IP in 60 seconds

| Layer | Examples |
|-------|----------|
| Physical / link | Ethernet, Wi-Fi |
| Network | IP (routing) |
| Transport | TCP, UDP, QUIC |
| Application | HTTP, gRPC, DICOM-DIMSE, HL7v2-MLLP |

For data engineering, you live mostly at transport and application
layers.

## Cloud VPC vocabulary

- **VPC** — a private isolated network in your cloud account.
- **Subnet** — a slice of the VPC's IP range, in one AZ.
- **Route table** — what subnet talks to what.
- **NAT gateway** — outbound internet for private subnets; *not* an
  inbound entry point.
- **Internet gateway** — outbound internet for public subnets.
- **VPC endpoint** — private connectivity to a cloud-provider service
  (e.g., S3) without going over the public internet.
- **VPC peering / Transit Gateway** — inter-VPC connectivity.
- **Security group** — instance-level stateful firewall.
- **Network ACL** — subnet-level stateless firewall.

A typical biomedical platform:

```
VPC (10.0.0.0/16)
├── Public subnet (10.0.1.0/24)        # NAT + ALB
├── Private app subnet (10.0.10.0/24)  # services
├── Private data subnet (10.0.20.0/24) # warehouses, databases
└── Private mgmt subnet (10.0.30.0/24) # bastion, secrets
```

Data subnet has no route to the public internet; VPC endpoints to
S3 / Snowflake / Secrets Manager. Public IPs are reserved for the load
balancer.

## DNS

- **Public DNS.** What users see (`api.example.com`).
- **Private DNS.** VPC-internal (`db.internal.example.com`).
- **Service discovery** in container orchestrators (ECS, Kubernetes
  Services).
- **DNS records.** A, AAAA, CNAME, TXT, MX.
- **TTL.** How long downstream caches the answer. Low TTL = faster
  changes, more lookups.

## TLS and certificates

- **Let's Encrypt.** Free; 90-day rotation; widely supported.
- **AWS Certificate Manager / Google CCM / Azure Certificate Manager.**
  Cloud-native certificate issuance + rotation.
- **mTLS.** Mutual TLS — both client and server present certificates.
  Required by some hospital integrations.
- **Pinning.** Avoid unless you control both ends.

For a FHIR or HL7 integration with a hospital, plan for mTLS and
allow-listed source IPs. The hospital security team will require both.

## HTTP / gRPC

Most modern biomedical APIs are HTTP-based — FHIR, ClinicalTrials.gov,
PhysioNet, dbGaP. gRPC appears in newer microservice meshes (and in
HAPI FHIR's internal communication).

Things worth knowing:

- HTTP/2 multiplexing.
- HTTP keepalive — reduces round-trip overhead.
- Connection pooling — your client library should reuse connections.
- Retry headers (`Retry-After`).
- Cache headers (`Cache-Control`, `ETag`, `If-Modified-Since`).

For pulling FHIR at scale, an HTTP client that handles connection
pooling and respects `Retry-After` makes the difference between a
working ingest and a flaky one.

## Presigned URLs

A presigned URL is "I, the bucket owner, sign a URL that grants you
limited-time access to this object". Used by:

- GA4GH DRS (object delivery via cloud-native presigned URLs).
- FHIR Bulk Data Export (the result-set NDJSON URLs are presigned).
- Most "upload your file" web flows.

Generated with `boto3.s3.generate_presigned_url(...)` etc. The
duration (5 minutes to 7 days) and the scoped action (GET only, PUT
only) matter. Long-duration presigned URLs are a credential leak
risk.

## Egress costs

Cross-region and cross-cloud egress is expensive. A research
collaboration that copies a 10 TB bronze layer between AWS regions
spent $900 they didn't budget. Plan data placement to minimise
egress.

## On-prem connectivity

For hospital integrations:

- **VPN.** IPsec tunnel from on-prem to your VPC.
- **AWS Direct Connect / GCP Interconnect / Azure ExpressRoute.**
  Dedicated private circuit; lower latency, higher cost.
- **Transit / aggregator partners.** [InVita](https://invitae.com/) etc.,
  for cross-institution clinical data exchange.

The networking gets political fast; the hospital's CISO will ask for
documents.

## Things that go silently wrong

- **MTU mismatches.** Cross-VPN traffic sees fragmented packets and
  silent slowdowns.
- **DNS TTL spikes.** A misconfigured TTL causes a stampede on a
  popular endpoint.
- **NAT gateway scaling.** A single NAT gateway has port limits;
  thousands of outbound connections from concurrent jobs can exhaust.
- **Spillover to public internet.** A misconfigured VPC endpoint
  routes "VPC-local" traffic over public internet, with cost and
  audit implications.

## Where to next

[Org-level DE](org.md) — the people side of biomedical data
engineering.
