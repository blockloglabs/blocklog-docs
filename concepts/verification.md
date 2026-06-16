# Verification

Verification is the process of proving that a log stored in Blocklog is authentic, hasn't been tampered with, and existed at the time it was recorded.

Unlike traditional systems where you must trust the system administrator's word, Blocklog allows you to independently verify the mathematical proof of any log using tools completely outside of the Blocklog ecosystem.

## Types of Verification

Blocklog provides several layers of verification:

### 1. Internal Hash Chain Verification
Every log is cryptographically linked to the preceding log. Blocklog runs background tasks (`detect_integrity_drift`) to continuously verify that the internal hash chain remains unbroken. You can manually trigger this check via the API.

### 2. Signature Verification
If your application signs logs at the source before sending them to Blocklog (using `log_signature` and `public_key_id`), verification ensures that the log originated from your trusted application and hasn't been altered in transit or at rest.

### 3. Merkle Proof Verification (Zero-Knowledge)
To prove a specific log exists in an anchored batch without revealing the entire batch, Blocklog generates a Merkle Proof. This proof consists of the log's hash and the necessary sibling hashes to reconstruct the Merkle Root.

### 4. Blockchain Verification
The ultimate proof of integrity involves taking the Merkle Root (verified via the Merkle Proof) and checking that it exists in a specific transaction on a public blockchain.

## How to Verify a Log

### Using the Dashboard
The Blocklog Dashboard provides built-in verification tools. Navigate to any log details page and click **"Verify Integrity"**. The dashboard will automatically fetch the Merkle proof, reconstruct the root, and check the blockchain anchor.

### Using the API
You can programmatically verify a log using the `/verify` endpoint:

```bash
curl -X GET "https://blocklogsecurity/api/v1/logs/{log_id}/verify" \
     -H "X-API-Key: YOUR_API_KEY"
```

The response will include the mathematical proof bundle.

### Offline / Independent Verification
For true zero-trust verification, you do not need to rely on the Blocklog API.

1.  **Export the Proof Bundle:** Download the cryptographic proof bundle for a log or batch.
2.  **Calculate the Hash:** Calculate the SHA-256 hash of the raw log data yourself.
3.  **Reconstruct the Root:** Use a standard Merkle tree library to apply the sibling hashes from the proof bundle to your log's hash.
4.  **Query the Blockchain:** Query an independent blockchain node (e.g., via Infura or Alchemy) for the transaction hash provided in the proof bundle. Ensure the reconstructed Merkle root matches the payload of the blockchain transaction.

This offline verification process is the gold standard for compliance and forensic audits.
