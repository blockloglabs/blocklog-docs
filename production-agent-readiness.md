# Production AI agent readiness checklist

Use this checklist for each agent and deployment environment. Record owner, evidence link, date and pass/fail/not applicable for each item. A missing critical control is a release blocker, not a score to average away.

| Area | Acceptance evidence |
| --- | --- |
| Identity | Distinct agent credentials; tenant isolation and revocation tested |
| Authorization | Least privilege; direct bypass attempts denied at the actual action boundary |
| Tool contracts | Schema validation; malformed inputs and untrusted tool outputs tested |
| Reliability | Timeouts, bounded retries, idempotency and crash recovery tested |
| Resource limits | Enforced cost, concurrency, execution time and step limits |
| Context | Access-scoped retrieval; injection and stale context tests |
| Evaluation | Versioned datasets, regression thresholds and failure cases |
| Observability | Correlated execution IDs, redaction, latency and error metrics |
| Human oversight | Approval identity, expiry and fail-closed behavior tested |
| Evidence | Integrity checks and independent trust roots; outcome claims distinguished |
| Incident response | Named owner, alert delivery, kill switch and rollback rehearsal |
| Deployment | Staging parity, dependency inventory, backups and restoration tested |

## Release decision

- No-go: critical controls missing, untested or bypassable.
- Restricted pilot: explicitly bounded workload, documented residual risks, human oversight and rollback.
- Production: workload-specific acceptance evidence, operational ownership and approved residual risk.

Reassess after changes to models, tools, policies, credentials or deployment infrastructure.

Try the [failure lab](failure-lab/README.md) for local examples of duplicate execution and retry behavior.
