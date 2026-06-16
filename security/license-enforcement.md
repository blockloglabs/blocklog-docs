# Blocklog License Enforcement

This document tracks the current server-side enforcement surface for VPC/self-hosted deployments.

## Runtime Validation

- Startup validation loads the mounted `license.json`, verifies the signature with the embedded public key or active key ring, checks expiration, and loads entitlements.
- Periodic revalidation runs in the background and updates the in-memory entitlement state.
- Invalid licenses block startup for VPC deployments and disable premium feature checks at runtime.

## Protected Routes

| Area | Route | Enforcement |
| --- | --- | --- |
| AI provenance | `POST /api/v1/ai/actions` | `require_license_feature("ai_provenance")` |
| HITL | `POST /api/v1/hitl/request` | `require_license_feature("hitl")` |
| HITL | `POST /api/v1/hitl/reject` | `require_license_feature("hitl")` |
| HITL | `POST /api/v1/hitl/escalate` | `require_license_feature("hitl")` |
| Seat limits | `POST /api/v1/auth/signup` | `max_users` entitlement check |
| Workspace limits | `create_owned_team(...)` | `max_workspaces` entitlement check |

## Admin Licensing

- License issuance, renewal, upgrade, revocation, and download are database-backed.
- Generated deployment packages are derived from the database record and export the signed `license.json` artifact for customer VPC deployments.

## Notes

- SDK behavior remains unchanged.
- License enforcement is server-side only.
- The legacy key-validation path is still available during migration through the license provider abstraction.
