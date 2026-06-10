# Security Model

Security is foundational to Blocklog. We employ defense-in-depth strategies to protect your data, ensure tenant isolation, and maintain the integrity of the platform.

## Tenant Isolation

Blocklog is a multi-tenant platform. We utilize logical separation to ensure that data from one company (`company_id`) is strictly isolated from another.
*   **Row-Level Security (RLS):** Where applicable, database queries are scoped to the authenticated `company_id`.
*   **API Key Scoping:** API keys are strictly bound to a specific company and cannot interact with data outside that scope.

## Authentication and Authorization

*   **User Authentication:** Dashboard access is secured via JWT (JSON Web Tokens). Passwords are hashed using bcrypt.
*   **Machine Authentication:** Ingestion and verification APIs use high-entropy Bearer Tokens (`X-API-Key`).
*   **Role-Based Access Control (RBAC):** Users are assigned roles (e.g., Admin, Auditor, Developer) that restrict access to sensitive endpoints and dashboard views.

## Rate Limiting and DoS Protection

To protect the platform from abuse and ensure availability:
*   A distributed Redis-backed rate limiter is enforced across all instances.
*   Default API limits are strictly enforced (e.g., 100 requests/second per API key; 1000 logs/minute for ingestion).
*   If the distributed limiter fails, a process-local fallback limiter automatically activates to prevent overwhelming the application servers.

## Secret Handling

*   API keys are generated using cryptographically secure random number generators (CSPRNG).
*   Sensitive configuration values (e.g., Blockchain RPC URLs, Private Keys, JWT Secrets) are injected via environment variables and are never stored in the source code or database.
*   Evidence signing keys are securely managed and isolated from general application secrets.

## Network Security

*   **HTTPS Enforcement:** All API endpoints and dashboard traffic must occur over TLS (HTTPS).
*   **Trusted Hosts:** The API strictly validates the `Host` header against an `ALLOWED_HOSTS` configuration to prevent host header injection attacks.
*   **CORS Policy:** Cross-Origin Resource Sharing is restricted to a strict allowlist of known dashboard domains.
