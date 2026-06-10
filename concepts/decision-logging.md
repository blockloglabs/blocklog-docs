# Decision Logging

While traditional logging systems are built around unstructured text lines or operational metrics (CPU usage, latency), Blocklog is optimized for **Decision Logging**.

Decision logs record *why* a system took a specific action, what data it used to make that choice, and who (or what) authorized it. This is critical for systems where accountability is paramount, such as financial trading algorithms, access control systems, and AI agents.

## Why Decision Logging?

When an AI agent approves a loan, or a human operator overrides a security policy, a standard log like `[INFO] User X approved transaction Y` is insufficient for a compliance audit.

A **Decision Log** must capture:

1.  **The Context:** The state of the world at the time of the decision.
2.  **The Inputs:** The exact data points evaluated.
3.  **The Policy:** The rule or prompt that guided the decision.
4.  **The Outcome:** The action taken.
5.  **The Actor:** The identity (human or machine) responsible.

Blocklog ensures that this complete context is immutably recorded and cryptographically verifiable.

## Structuring Decision Logs

Blocklog accepts arbitrary JSON payloads, giving you the flexibility to define schemas that fit your domain. However, we recommend adopting a consistent structure for decision logs to maximize the utility of the Blocklog Dashboard and Verification tools.

### Recommended Schema

```json
{
  "event_type": "loan_approval_decision",
  "actor": {
    "id": "agent-123",
    "type": "ai_model",
    "version": "gpt-4-turbo-2024-04-09"
  },
  "context": {
    "application_id": "app-8891",
    "credit_score": 720,
    "requested_amount": 50000
  },
  "policy": {
    "id": "policy-v2.1",
    "description": "Approve loans under 100k if credit score > 700"
  },
  "decision": {
    "action": "APPROVED",
    "confidence_score": 0.98,
    "reasoning": "Credit score meets minimum threshold for requested amount."
  }
}
```

## Human-in-the-Loop (HITL)

Blocklog is designed to support workflows where machine decisions require human oversight.

When an AI agent flags an action as ambiguous or high-risk, you can use Blocklog to record the pending decision. A human operator can then review the context (immutably preserved in Blocklog) and record their final authorization. Both the agent's initial assessment and the human's final approval are cryptographically linked, creating a complete, unbroken chain of custody for the decision.

See the **[API Reference](../api/reference.md)** for details on querying and updating incident states.
