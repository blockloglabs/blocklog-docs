# Self-Hosting Blocklog

Blocklog is designed to be fully deployable in your own environment. This is the recommended path for enterprises with strict data residency requirements or those who want absolute control over the immutable ledger.

> **Data guarantee:** When self-hosted, your logs never leave your infrastructure. Blocklog does not have access to your data.

---

## Prerequisites

To run Blocklog in production, you will need:

- **Docker & Docker Compose** (for single-node deployments) or **Kubernetes** (for scaled deployments)
- **PostgreSQL 14+** for operational data storage
- **Redis 6+** for Celery task queuing and distributed rate limiting
- **Blocklog License Key** — provided after purchase

Blockchain anchoring is **optional**. If enabled, you will additionally need:
- An EVM-compatible RPC URL (e.g., Infura, Alchemy)
- A funded Ethereum wallet private key for gas fees

---

## Architecture Overview

A full self-hosted Blocklog deployment consists of three repos:

| Repo | Description | Visibility |
|---|---|---|
| `blocklog-backend` | Core API, workers, PostgreSQL, Redis | Private |
| `blocklog-dashboard` | Engineer dashboard + compliance console | Public (open-source) |
| `blocklog-website` | Marketing site | Private |

---

## Docker Compose Quickstart

### 1. Backend Setup

```bash
git clone https://github.com/blocklog-sec/blocklog-backend
cd blocklog-backend
cp .env.example .env
```

Edit `.env` and set the required values:

```env
# License
BLOCKLOG_LICENSE_KEY=bl_live_your_key_here

# Security
JWT_SECRET_KEY=generate_a_long_random_string
API_KEY_SALT=generate_another_random_string

# Database
DATABASE_URL=postgresql://user:password@db_host:5432/blocklog

# Redis
REDIS_URL=redis://redis_host:6379/0

# CORS — add your dashboard domain here
CORS_ORIGINS=http://localhost:3000,https://your-dashboard-domain.com

# Blockchain Anchoring (optional — leave blank to disable)
ANCHORING_ENABLED=false
RPC_URL=
```

> **Security note:** Never store wallet private keys in a `.env` file in production. Use AWS Secrets Manager, HashiCorp Vault, or your cloud provider's secrets service.

### 2. Start the Backend

```bash
# Run database migrations
make migrate

# Start the stack
make prod-up
```

This starts the following services:

- `api` — Core FastAPI application on port 8000
- `worker` — Celery workers for background tasks (hash chaining, sealing)
- `beat` — Celery scheduler for periodic batch sealing and anchoring
- `nginx` — Reverse proxy handling TLS and traffic forwarding

### 3. Dashboard Setup

```bash
git clone https://github.com/blocklog-sec/blocklog-dashboard
cd blocklog-dashboard
cp .env.example .env.local
```

Edit `.env.local`:

```env
NEXT_PUBLIC_BLOCKLOG_API_BASE_URL=https://your-backend-url/api/v1
```

Start the dashboard:

```bash
docker-compose up -d
```

Dashboard is available at `http://localhost:3000`.

### 4. Verify the Deployment

```bash
# Check backend services
docker compose ps
docker compose logs -f api

# Test the API
curl http://localhost:8000/health

# Open the dashboard
open http://localhost:3000
```

### 5. Updating to a New Version

**Backend:**
```bash
cd blocklog-backend
docker compose pull
docker compose up -d
```

**Dashboard:**
```bash
cd blocklog-dashboard
git pull
docker-compose up -d --build
```

---

## Secrets Management

Storing sensitive credentials in `.env` files is acceptable for evaluation deployments. For production, use a secrets manager:

**AWS Secrets Manager (recommended for AWS deployments):**

```bash
aws secretsmanager create-secret \
  --name blocklog/jwt-secret \
  --secret-string "your_jwt_secret"
```

Reference secrets in your ECS task definition or inject via your deployment pipeline. Never commit `.env` files containing real credentials to version control.

---

## Blockchain Anchoring (Optional)

Anchoring periodically writes Merkle roots to a public blockchain, providing independent tamper-evident proof of log existence.

To enable:

```env
ANCHORING_ENABLED=true
RPC_URL=https://eth-mainnet.g.alchemy.com/v2/YOUR_API_KEY
```

For the wallet private key, use your secrets manager rather than the `.env` file directly. Anchoring is disabled by default. Your audit trails are cryptographically verifiable via hash chaining regardless of whether anchoring is enabled.

---

## Deploying Inside a VPC

Recommended topology:
Internet
|
[Load Balancer]  ← HTTPS only, internal to your org
|
[Private Subnet]
|
+-------------------------------+
|         Blocklog              |
|                               |
|  blocklog-backend  :8000      |
|  blocklog-dashboard:3000      |
|  PostgreSQL        :5432      |
|  Redis             :6379      |
+-------------------------------+

Outbound access is required only for:
- Blocklog license validation (`licenses.blocklog.dev`) — no log data sent
- Blockchain anchoring RPC endpoint (only if anchoring is enabled)

All customer log data stays within your subnet.

---

## CORS Configuration

The dashboard and backend must be on the same allowed origins list. In your backend `.env`:

```env
CORS_ORIGINS=http://localhost:3000,https://your-dashboard-domain.com
```

If you change the dashboard domain, update `CORS_ORIGINS` in the backend and restart.

---

## What Blocklog Can and Cannot See

| | Blocklog (Cloud) | Your Self-Hosted Instance |
|---|---|---|
| Your agent logs | ✗ Never | ✓ Yes |
| Your trace data | ✗ Never | ✓ Yes |
| Instance version | ✓ Telemetry only | — |
| License status | ✓ Valid/invalid | — |
| Log content | ✗ Never | ✓ Yes |

---

## Hardware Requirements

### Evaluation
- 2 vCPU / 4 GB RAM / 50 GB SSD

### Production
- 4 vCPU / 8 GB RAM / 100+ GB SSD

### High-Volume
- 8+ vCPU / 16+ GB RAM / Managed PostgreSQL (RDS or equivalent)

---

## Backup Recommendations

- Daily PostgreSQL backups
- Database replication for production
- Immutable ledger exports to WORM storage
- 30+ day retention policy

---

## Troubleshooting

**Services won't start:**
```bash
docker compose logs api
# Check for missing env variables or DB connection errors
```

**Database migration fails:**
```bash
docker compose logs db
make migrate
```

**License validation fails:**
```bash
# Ensure outbound access to licenses.blocklog.dev is not blocked
docker compose logs api | grep license
```

**Dashboard can't reach backend (CORS error):**
```bash
# Add your dashboard URL to CORS_ORIGINS in backend .env
# then restart backend
docker compose restart api
```

**Charts not rendering:**
```bash
# Ensure the dashboard container has enough memory
# Add to docker-compose.yml under dashboard service:
# mem_limit: 512m
```

---

## Support

For deployment support, contact support@blocklog.dev or open an issue at github.com/blocklog-sec/blocklog-dashboard.