# Cryptographic Signing

Cryptographic signing establishes non-repudiation and tamper-evidence for every log entry recorded by Blocklog. By signing log data, Blocklog prevents retrospective history rewrites—even in the event of a total database compromise.

## Source vs. Server Signing

Blocklog supports two cryptographic signing architectures depending on the trust boundary of your infrastructure.

### 1. Source Signing (Zero-Trust)

If your application runs in an environment with access to a secure key management system (KMS), you can sign logs at the source before transmitting them over the network. 

When you initialize the SDK with a `signing_key` parameter (or the `BLOCKLOG_SDK_SIGNING_KEY` environment variable), the SDK automatically signs the SHA-256 payload hash of every log using the Ed25519 private key.

The payload sent to `/api/v1/logs` includes:
- `log_signature`: The Ed25519 signature of the payload.
- `public_key_id`: The identifier of the corresponding public key registered in Blocklog.

The Blocklog backend verifies the signature against the registered public key before committing the log. This guarantees that the log has not been modified in transit or by the Blocklog backend itself.

### 2. Server-Side Signing (Managed)

If your client application cannot securely store a private key, signing is handled server-side. Once logs are ingested and hash-chained, Blocklog seals them into batches and signs the Merkle Root of the batch using a tenant-specific HSM or KMS-backed Ed25519 key.

## Algorithmic Specifications

Blocklog utilizes the **Ed25519** signature scheme (Ed25519 / Edwards-curve Digital Signature Algorithm over Curve25519) for all signatures.

- **Fast Verification**: Allows high-frequency verification of log chains without bottlenecking read pipelines.
- **Compact Size**: Ed25519 signatures are 64 bytes, and public keys are 32 bytes, minimizing payload bloat in high-volume logging environments.

## Manual Sealing and Signing

In managed deployments, sealing and signing happen on a fixed schedule (e.g., hourly). For self-hosted instances, you can trigger a sealing and signing run via the API:

```bash
# Seal the current queue into a batch and compute the Merkle Root
curl -X POST "https://blocklogsecurity/api/v1/batches/seal" \
     -H "X-API-Key: YOUR_API_KEY"
```

## Signature Verification Flow

To independently verify a signature:
1. Fetch the raw log payload and the corresponding signature from the database or API.
2. Reconstruct the signed message format (canonical JSON serialization of the log payload).
3. Verify the signature against the registered public key using any standard Ed25519 library.
