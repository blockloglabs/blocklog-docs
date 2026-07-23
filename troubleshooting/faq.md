# Frequently Asked Questions (FAQ)

### What happens if the Blocklog API goes down?
The Blocklog SDKs (like the Python SDK) include built-in resiliency features. If the API is unreachable, the SDK will queue logs in an in-memory buffer and automatically retry ingestion with exponential backoff when the API returns.

### Can I delete a log once it's ingested?
**No.** Blocklog is designed as an append-only, immutable ledger. Once a log is ingested and a successful 200 response is returned, it cannot be deleted or modified via the API. This is the core of our integrity guarantee.

### Can I use Blocklog for standard application logging (like Nginx logs)?
While technically possible, Blocklog is optimized and priced for high-value **Decision Logging** and audit trails, not high-volume debug logging. We recommend using traditional observability tools (Datadog, CloudWatch) for debug logs, and integrating Blocklog specifically where integrity and non-repudiation are required.

### What is the "Immutable Ledger Fallback"?
For extreme fault tolerance, Blocklog writes a secondary copy of every log to a flat JSONL file. We recommend configuring a sidecar process to automatically ship this file to WORM-compliant storage (like AWS S3 Object Lock). This ensures that even if your database is irrecoverably corrupted, your compliance data is safe.
