# What is Blocklog?

Blocklog is a tamper-evident, multi-tenant logging platform designed for applications that require cryptographic proof of their execution history. Whether you are building AI agents, fintech infrastructure, or compliance-heavy enterprise software, Blocklog ensures that once a log is written, it can never be silently altered or deleted.

## The Problem

Traditional logging systems (e.g., Elasticsearch, Datadog, CloudWatch) are designed for **observability** and **debugging**. They answer the question: *"Why did the system crash?"*

However, they are not designed for **accountability** or **integrity**. An attacker, or even a privileged insider, can easily delete or modify logs in these systems to cover their tracks. When a regulator, auditor, or customer asks, *"How do we know this decision wasn't tampered with?"*, traditional logs cannot provide a mathematically provable answer.

## The Blocklog Solution

Blocklog is built specifically for **integrity**. It answers the question: *"How can we prove to a third party that this event occurred exactly as recorded?"*

Blocklog achieves this through three core mechanisms:

1.  **Cryptographic Chaining:** Every log ingested is hashed together with the previous log in the chain. This means you cannot alter a past log without breaking every subsequent hash in the chain.
2.  **Merkle Batching:** Logs are periodically sealed into "Batches" using a Merkle tree. This allows for efficient, zero-knowledge proofs that a specific log was part of a specific batch.
3.  **Blockchain Anchoring:** The Merkle root of a sealed batch is periodically anchored to a public blockchain (e.g., Ethereum). This provides a decentralized, immutable timestamp and proof of existence that even Blocklog administrators cannot forge.

## Core Concepts

To get the most out of Blocklog, familiarize yourself with these core concepts:

-   **[Decision Logging](decision-logging.md):** How to structure your logs for human-in-the-loop (HITL) review and AI agent accountability.
-   **[Anchoring](anchoring.md):** The process of committing your log batches to a public ledger.
-   **[Verification](verification.md):** How you, or a third-party auditor, can mathematically verify the integrity of your logs.
-   **[Audit Trails](audit-trails.md):** How Blocklog tracks internal changes, API key usage, and administrative actions.

## Getting Started

Ready to see it in action?

1.  Check out our **[Quickstart](../quickstart.md)** to ingest your first tamper-evident log in under 5 minutes.
2.  Explore the **[Python SDK](../sdk/python.md)** to see how easy it is to add integrity to your existing codebase.
3.  Read the **[Architecture Overview](../security/architecture.md)** to understand the system's request flow and trust model.
