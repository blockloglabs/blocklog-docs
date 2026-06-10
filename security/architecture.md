# Blocklog Architecture

Blocklog is designed to be highly available, tamper-evident, and cryptographically verifiable. This document details the system architecture and the request lifecycle.

## System Components

At a high level, Blocklog consists of the following components:

1. **API / Edge:** A FastAPI application serving ingestion, verification, and dashboard requests.
2. **Workers:** Celery workers responsible for background processing, particularly the continuous hash chaining of ingested logs.
3. **Scheduler (Beat):** Triggers periodic cron jobs, specifically sealing batches and initiating blockchain anchoring.
4. **Primary Datastore:** PostgreSQL, housing operational data, user configurations, and the easily-queryable representation of logs.
5. **Immutable Ledger:** A local JSONL file serving as a secondary, append-only source of truth.
6. **Cache / Rate Limiter:** Redis, used for Celery brokering and distributed rate limiting.

## Request Flow: Log Ingestion

When your application sends a log to Blocklog, the following lifecycle occurs:

```mermaid
sequenceDiagram
    participant App as Developer App
    participant API as Blocklog API
    participant DB as PostgreSQL
    participant Worker as Background Worker
    participant Ledger as Immutable Ledger JSONL

    App->>API: POST /api/v1/logs (Log Payload)
    activate API
    API->>API: Validate X-API-Key & Rate Limits
    API->>DB: Insert Log (Status: UNCHAINED)
    API->>Ledger: Append Raw Payload
    API-->>App: 200 OK (log_id)
    deactivate API

    Note over Worker: Background Processing
    Worker->>DB: Fetch UNCHAINED logs
    Worker->>Worker: Calculate SHA-256(Payload + prev_hash)
    Worker->>DB: Update Log (Status: CHAINED, save hash)
```

### 1. Ingestion & Immediate Persistence
To ensure high availability and low latency, the API performs minimal synchronous work. It validates the API key, enforces rate limits, immediately appends the raw payload to the `immutable_ledger.jsonl`, and inserts the log into PostgreSQL with a status of `UNCHAINED`. It then immediately returns a `200 OK` to the client.

### 2. Asynchronous Chaining
Celery workers constantly poll the database for `UNCHAINED` logs. They fetch the previous log's hash, calculate the new hash for the current log, and update the database, changing the status to `CHAINED`. This decoupling ensures that hash calculation does not impact ingestion latency.

## Request Flow: Batching and Anchoring

To provide public verification, Blocklog periodically bundles logs together and anchors them to a blockchain.

```mermaid
sequenceDiagram
    participant Beat as Scheduler
    participant Worker as Background Worker
    participant DB as PostgreSQL
    participant Blockchain as EVM Network

    Beat->>Worker: Trigger Batch Seal Task
    activate Worker
    Worker->>DB: Find logs since last batch
    Worker->>Worker: Compute Merkle Tree
    Worker->>DB: Create Batch (Status: SEALED, save root)
    deactivate Worker

    Beat->>Worker: Trigger Anchor Task
    activate Worker
    Worker->>DB: Find SEALED batches
    Worker->>Blockchain: Submit TX with Merkle Root
    Blockchain-->>Worker: TX Hash
    Worker->>DB: Update Batch (Status: ANCHORED, save tx_hash)
    deactivate Worker
```

### 3. Sealing the Batch
Based on the company's configuration (e.g., hourly), the Scheduler triggers a "Seal Batch" task. A worker gathers all `CHAINED` logs since the last batch, constructs a Merkle Tree from their hashes, and saves the resulting Merkle Root to the database. The logs are now logically grouped into a `SEALED` batch.

### 4. Anchoring to the Blockchain
A separate background task picks up `SEALED` batches. It constructs an Ethereum transaction containing the Merkle Root in the `data` payload and submits it to the configured RPC node. Once the transaction is broadcast, the batch status updates to `ANCHORED`. Blocklog will continue to monitor the transaction until it reaches sufficient block confirmations, at which point it becomes `FINALIZED`.

## Security Guarantees and Failure Modes

### What happens if Redis goes down?
If the distributed Redis rate limiter fails, Blocklog API nodes gracefully degrade to an in-memory, process-local rate limiter to prevent the database from being overwhelmed. Celery workers will pause processing until Redis returns, but ingestion will continue.

### What happens if the Blockchain RPC goes down?
Batches will remain in the `SEALED` state. Blocklog will continuously retry the anchoring task with exponential backoff until the RPC node recovers. No logs are lost.

### What happens if the Postgres DB is wiped?
If the primary PostgreSQL database is compromised or deleted, the system can be completely reconstructed from the `exports/immutable_ledger.jsonl` file. This is why shipping the JSONL file to off-site WORM storage is a critical production checklist item.
