# Frequently Asked Questions (FAQ)

### What happens if the Blocklog API goes down?
The Blocklog SDKs (like the Python SDK) include built-in resiliency features. If the API is unreachable, the SDK will queue logs in an in-memory buffer and automatically retry ingestion with exponential backoff when the API returns.

### Can I delete a log once it's ingested?
**No.** Blocklog is designed as an append-only, immutable ledger. Once a log is ingested and a successful 200 response is returned, it cannot be deleted or modified via the API. This is the core of our integrity guarantee.

### What blockchain does Blocklog use for anchoring?
By default, managed Blocklog instances anchor to the Ethereum Mainnet (or Arbitrum/Optimism for high-throughput tenants). If you self-host Blocklog, you can configure the EVM-compatible network of your choice by providing a custom RPC URL in your environment variables.

### How much does anchoring cost?
In the managed Blocklog cloud, anchoring fees are included in your subscription tier. If you self-host, you are responsible for funding the wallet used for anchoring transactions. The cost depends on the gas prices of the configured network and how frequently you configure your batches to seal.

### Can I use Blocklog for standard application logging (like Nginx logs)?
While technically possible, Blocklog is optimized and priced for high-value **Decision Logging** and audit trails, not high-volume debug logging. We recommend using traditional observability tools (Datadog, CloudWatch) for debug logs, and integrating Blocklog specifically where integrity and non-repudiation are required.

### What is the "Immutable Ledger Fallback"?
For extreme fault tolerance, Blocklog writes a secondary copy of every log to a flat JSONL file. We recommend configuring a sidecar process to automatically ship this file to WORM-compliant storage (like AWS S3 Object Lock). This ensures that even if your database is irrecoverably corrupted, your compliance data is safe.
