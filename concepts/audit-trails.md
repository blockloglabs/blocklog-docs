# Audit Trails

In addition to securing your application's logs, Blocklog applies the same rigorous integrity standards to its own internal operations through **Admin Audit Trails**.

## What is Tracked?

Blocklog automatically tracks and creates tamper-evident records for all administrative actions within a tenant workspace. This includes:

*   **API Key Management:** Creation, rotation, and revocation of API keys.
*   **User Management:** User signups, role changes, and logins.
*   **Company Settings:** Changes to retention policies, anchoring schedules, and webhook configurations.
*   **Billing Events:** Upgrades, downgrades, and payment processing events.

## Why it Matters

For compliance frameworks like SOC 2, ISO 27001, and HIPAA, demonstrating that access to sensitive systems is tightly controlled and monitored is a strict requirement. 

If a malicious actor manages to steal an admin's credentials and revoke a critical API key to disrupt your logging pipeline, that action is recorded in the immutable audit trail. The attacker cannot delete the record of their actions.

## Accessing Audit Trails

You can view the administrative audit trail in the Blocklog Dashboard under **Console > Audit Trail**.

You can also query these events programmatically using the API (coming soon).
