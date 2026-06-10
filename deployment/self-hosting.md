# Self-Hosting Blocklog

Blocklog is designed to be fully deployable in your own environment. This is the recommended path for enterprises with strict data residency requirements or those who want absolute control over the immutable ledger.

## Prerequisites

To run Blocklog in production, you will need:
*   **Docker & Docker Compose** (for single-node deployments) or **Kubernetes** (for scaled deployments).
*   **PostgreSQL 14+** for operational data storage.
*   **Redis 6+** for Celery task queuing and distributed rate limiting.
*   An **EVM-compatible RPC URL** (e.g., Infura, Alchemy) for blockchain anchoring.
*   A funded **Ethereum Wallet Private Key** to pay for anchoring gas fees.

## Docker Compose Quickstart

The easiest way to self-host Blocklog is using our provided Docker Compose configuration.

### 1. Environment Setup

Clone the repository and create your environment configuration:

```bash
git clone https://github.com/blocklog-sec/blocklog.git
cd blocklog/Backend
cp .env.production.example .env
```

### 2. Configure Secrets

Edit the `.env` file and set the following critical variables:

```env
# Security
JWT_SECRET_KEY="generate_a_long_random_string"
API_KEY_SALT="generate_another_random_string"

# Database
DATABASE_URL="postgresql://user:password@db_host:5432/blocklog"

# Redis
REDIS_URL="redis://redis_host:6379/0"

# Blockchain Anchoring
RPC_URL="https://eth-mainnet.g.alchemy.com/v2/YOUR_API_KEY"
PRIVATE_KEY="your_wallet_private_key_without_0x"
```

### 3. Start the Services

Run the migrations and start the stack behind the included Nginx proxy:

```bash
# Run database migrations
make migrate

# Start the stack
make prod-up
```

This starts the following services:
*   `api`: The core FastAPI application serving endpoints on port 8000.
*   `worker`: Celery workers processing background tasks (e.g., hash chaining).
*   `beat`: The Celery scheduler that triggers periodic batch sealing and anchoring.
*   `nginx`: A reverse proxy handling TLS and forwarding traffic to the API.

## Immutable Storage Fallback

By default, Blocklog writes a secondary, append-only JSONL copy of every log to a local file (`exports/immutable_ledger.jsonl`). 

In a production self-hosted environment, you **must** configure a process to ship this file to WORM-compliant object storage (like AWS S3 with Object Lock enabled). This guarantees that even if your PostgreSQL database is completely compromised, you retain a cryptographically verifiable copy of your log history.
