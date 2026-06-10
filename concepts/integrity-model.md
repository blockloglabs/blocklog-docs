# Integrity Model

Blocklog's primary value proposition is providing absolute, mathematical certainty about the history of your application's events. This is achieved through a multi-layered integrity model.

## Layer 1: Immutable Storage

At the lowest level, Blocklog enforces append-only semantics. 
1. **API Enforcement:** The Blocklog API does not expose endpoints to modify or delete existing logs.
2. **Database Level:** Blocklog uses PostgreSQL for operational querying, but the source of truth is written to an append-only JSONL ledger (`exports/immutable_ledger.jsonl`).
3. **Infrastructure Level:** For production deployments, this ledger should be synced to an object storage bucket (like AWS S3) configured with **WORM (Write Once, Read Many)** retention policies, preventing even a rogue database administrator from deleting data.

## Layer 2: Hash Chaining

Every log ingested by Blocklog is cryptographically linked to the previous log.

When Log N is ingested, Blocklog calculates its hash based on:
`SHA256(Log N Data + Hash of Log N-1)`

If Log N-1 is altered, its hash changes. This invalidates the hash of Log N, which invalidates Log N+1, and so on. Any tampering immediately breaks the chain, raising a high-priority integrity violation alert.

## Layer 3: Merkle Batching

While hash chains are great for internal consistency, they are difficult to verify efficiently. Blocklog uses Merkle Trees to solve this.

Periodically, a set of logs is "sealed" into a batch. A Merkle Tree is constructed from the hashes of these logs. The resulting **Merkle Root** is a single 32-byte hash that mathematically represents every log in that batch. This allows Blocklog to generate extremely lightweight, zero-knowledge proofs demonstrating that a specific log was part of the batch without revealing the contents of the other logs.

## Layer 4: Blockchain Anchoring

The final layer is anchoring. The Merkle Root is submitted as a transaction to a public, decentralized blockchain (e.g., Ethereum). 

Once confirmed, the blockchain provides:
1. **Decentralized Immutability:** No single entity, not even Blocklog, can rewrite the blockchain's history.
2. **Cryptographic Timestamping:** The transaction block provides a verifiable timestamp proving the logs existed at that exact moment.

## Conclusion

This multi-layered approach ensures that your data is secure against API vulnerabilities, database breaches, malicious insiders, and even systemic failures within Blocklog itself.
