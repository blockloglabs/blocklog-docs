# Anchoring

Anchoring is the process that gives Blocklog its "tamper-evident" properties. While internal hash chaining prevents silent alteration of logs, anchoring guarantees that the entire history of logs existed at a specific point in time and hasn't been rewritten from scratch.

## How it Works

Blocklog uses a periodic batching and anchoring mechanism to balance performance with security:

1.  **Ingestion:** As logs are ingested, they are cryptographically chained together using SHA-256 hashes (`previous_hash` and `chain_hash`).
2.  **Sealing a Batch:** Periodically (e.g., every hour, or after 10,000 logs), the current chain of logs is "Sealed" into a Batch.
3.  **Merkle Root Calculation:** Blocklog computes a Merkle tree over all logs in the sealed batch. The resulting **Merkle Root** is a single 32-byte hash that cryptographically represents every log in the batch.
4.  **Blockchain Anchoring:** The Merkle Root is then submitted as a transaction to a public blockchain (e.g., Ethereum). This transaction creates an immutable timestamp and a permanent, public record of the Merkle Root.

## The Trust Guarantee

Once a batch is anchored, its integrity is backed by the security of the public blockchain.

If a malicious actor attempts to alter a log from an anchored batch:
1.  The hash of the altered log will change.
2.  The Merkle Root of the batch will change.
3.  The new Merkle Root will no longer match the Merkle Root permanently anchored on the public blockchain.

This discrepancy proves unequivocally that the log was tampered with.

## Managing Anchors

### Automatic vs. Manual Anchoring
In managed environments, Blocklog handles the periodic sealing and anchoring of batches automatically based on your configured retention and security policies.

In self-hosted environments or for specific high-value events, you can manually seal and anchor a batch using the Blocklog API:

```bash
# 1. Seal the current batch
curl -X POST "https://api.blocklog.dev/v1/batches/seal" -H "X-API-Key: YOUR_API_KEY"

# 2. Anchor the sealed batch
curl -X POST "https://api.blocklog.dev/v1/batches/{batch_id}/anchor" -H "X-API-Key: YOUR_API_KEY"
```

### Supported Networks
Blocklog supports anchoring to various EVM-compatible networks. The specific network and smart contract used for your tenant can be found in the Blocklog Dashboard under **Settings > Anchoring**.
