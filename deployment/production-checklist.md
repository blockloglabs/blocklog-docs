# Production Checklist

Before routing live traffic to a self-hosted Blocklog instance, ensure you have completed the following checklist. This is the exact list our own operations team uses to provision managed tenants.

## Infrastructure
- [ ] **Database Backups:** PostgreSQL provisioned with automated Point-in-Time Recovery (PITR) backups enabled.
- [ ] **Redis Persistence:** Redis provisioned with persistence (AOF) or a clear recovery plan.
- [ ] **Ingress:** HTTPS ingress configured and tested.
- [ ] **Immutable Storage:** An object storage bucket (e.g., AWS S3 Object Lock) is provisioned for the `immutable_ledger.jsonl` export.

## Security & Secrets
- [ ] **Secrets Rotated:** `JWT_SECRET_KEY` and `API_KEY_SALT` rotated from defaults to high-entropy strings.
- [ ] **Wallet Security:** Blockchain private keys injected securely via a secret manager (e.g., AWS Secrets Manager, HashiCorp Vault), never hardcoded.
- [ ] **Network Isolation:** Database and Redis ports are not exposed to the public internet.

## Application Configuration
- [ ] **HTTPS Enforcement:** `ENFORCE_HTTPS=true` is set.
- [ ] **Schema Locks:** `AUTO_CREATE_TABLES=false` is set (migrations must be run via `alembic upgrade head`).
- [ ] **CORS Settings:** `CORS_ORIGINS` limited to explicit frontend origins.
- [ ] **Host Headers:** `ALLOWED_HOSTS` limited to explicit API domains.

## Observability
- [ ] **Metrics:** Prometheus scraping configured for `/api/v1/metrics`.
- [ ] **Dashboards:** Dashboards created tracking ingestion latency, HTTP 500s, and API rate limits.
- [ ] **Alerting:** PagerDuty/Slack alerts configured specifically for **Integrity Failures** (via `integrity_drift` metrics).

## Smoke Testing
Execute the following manual checks:
- [ ] Verify `GET /api/v1/health` returns `200 OK`.
- [ ] Complete a user signup and login flow via the API.
- [ ] Create an API key.
- [ ] Ingest 10 logs using the API key.
- [ ] Manually seal the batch (`POST /api/v1/batches/seal`).
- [ ] Manually anchor the batch (`POST /api/v1/batches/{batch_id}/anchor`).
- [ ] Verify the proof bundle for the anchored batch (`GET /api/v1/verify/batch/{batch_id}`).
