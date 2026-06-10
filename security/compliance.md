# Compliance & Audit Readiness

Blocklog is designed to accelerate and simplify your compliance audits (SOC 2, ISO 27001, HIPAA, GDPR). By integrating Blocklog into your critical paths, you transform subjective "trust me" conversations with auditors into objective, mathematical proofs.

## How Blocklog Maps to Compliance Frameworks

### SOC 2 (Security, Availability, Processing Integrity, Confidentiality, Privacy)
*   **Logical Access Controls:** Blocklog's internal [Audit Trails](../concepts/audit-trails.md) immutably record every API key creation, role change, and login. You can mathematically prove to an auditor that no unauthorized access occurred, or if it did, exactly when.
*   **Processing Integrity:** By logging the inputs and outputs of your core business logic into Blocklog, you can prove that your system behaved exactly as designed, and that no records were altered post-processing.

### HIPAA (Health Insurance Portability and Accountability Act)
*   **Audit Controls (§ 164.312(b)):** HIPAA requires mechanisms to record and examine access to Electronic Protected Health Information (ePHI). Blocklog provides a tamper-evident audit log of every ePHI access event.
*   **Integrity (§ 164.312(c)(1)):** Blocklog's hash chaining and anchoring directly satisfy the requirement to implement policies to protect ePHI from improper alteration or destruction.

### AI Risk Management Frameworks (NIST AI RMF)
*   **Traceability and Transparency:** As autonomous AI agents take actions on behalf of users, regulatory scrutiny is increasing. Blocklog acts as the "flight data recorder" for AI agents, immutably linking the LLM prompt, the context, and the final decision. 

## The Auditor Portal Experience

Instead of manually gathering database dumps and log exports during an audit, Blocklog provides a streamlined workflow:

1.  **Grant Access:** Create a read-only `Auditor` role for your external compliance team.
2.  **Self-Serve Verification:** Auditors can log into the Blocklog Dashboard, view the relevant log batches, and click "Verify". 
3.  **Independent Verification:** For absolute assurance, auditors can download the cryptographic proof bundles and verify the Merkle roots against the public blockchain using their own independent scripts.

This level of transparency drastically reduces the time and cost associated with evidence collection during an audit.
