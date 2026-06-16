# Blocklog API Reference

Welcome to the Blocklog API Reference. This API is organized around REST. Our API has predictable resource-oriented URLs, accepts JSON-encoded request bodies, returns JSON-encoded responses, and uses standard HTTP response codes, authentication, and verbs.

## Authentication

The Blocklog API uses API keys to authenticate requests. You can view and manage your API keys in the Blocklog Dashboard.

```bash
curl -H "X-API-Key: YOUR_API_KEY" https://blocklogsecurity/api/v1/...
```

## Endpoints

### Liveness probe

**GET** `/api/v1/health/live`

#### Responses

- **200**: Successful Response
  - *any* 

---

### Readiness probe

**GET** `/api/v1/health/ready`

#### Responses

- **200**: Successful Response
  - *any* 

---

### Full health check

**GET** `/api/v1/health`

#### Responses

- **200**: Successful Response
  - *any* 

---

### Metrics

**GET** `/api/v1/metrics`

#### Responses

- **200**: Successful Response
  - *any* 

---

### Check Company Exists

**GET** `/api/v1/auth/companies/{company_id}/exists`

#### Parameters

- `company_id` (path) *string* (**required**): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Signup User

**POST** `/api/v1/auth/signup`

#### Request Body

- `username` *string* (**required**) 
- `email` *string* (**required**) 
- `password` *string* (**required**) 
- `company_id` *any* (optional) 
- `workspace_name` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `access_token` *string* (**required**) 
  - `token_type` *string* (optional) 
  - `expires_in` *integer* (**required**) 
  - `user_id` *integer* (**required**) 
  - `company_id` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Login User

**POST** `/api/v1/auth/login`

#### Request Body

- `email` *string* (**required**) 
- `password` *string* (**required**) 

#### Responses

- **200**: Successful Response
  - `access_token` *string* (**required**) 
  - `token_type` *string* (optional) 
  - `expires_in` *integer* (**required**) 
  - `user_id` *integer* (**required**) 
  - `company_id` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Forgot Password

**POST** `/api/v1/auth/forgot-password`

#### Request Body

- `email` *string* (**required**) 

#### Responses

- **200**: Successful Response
  - `message` *string* (**required**) 
  - `reset_token` *any* (optional) 
  - `expires_in` *any* (optional) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Reset Password

**POST** `/api/v1/auth/reset-password`

#### Request Body

- `token` *string* (**required**) 
- `password` *string* (**required**) 

#### Responses

- **200**: Successful Response
  - `status` *string* (**required**) 
  - `message` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Current User

**GET** `/api/v1/auth/me`

#### Parameters

- `Authorization` (header) *string* (**required**): 

#### Responses

- **200**: Successful Response
  - `user_id` *integer* (**required**) 
  - `username` *string* (**required**) 
  - `email` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `is_active` *boolean* (**required**) 
  - `is_admin` *boolean* (optional) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Create Api Key

**POST** `/api/v1/auth/api_keys`

#### Parameters

- `Authorization` (header) *string* (**required**): 

#### Request Body

- `name` *string* (optional) 
- `expires_in_days` *any* (optional) 
- `rate_limit_per_minute` *integer* (optional) 
- `role` *string* (optional) 
- `permissions` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `key_id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_by_user_id` *any* (optional) 
  - `name` *string* (**required**) 
  - `key_prefix` *string* (**required**) 
  - `api_key` *string* (**required**) 
  - `created_at` *string* (**required**) 
  - `expires_at` *any* (optional) 
  - `rate_limit_per_minute` *integer* (**required**) 
  - `role` *string* (**required**) 
  - `permissions` *any* (optional) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### List Api Keys

**GET** `/api/v1/auth/api_keys`

#### Parameters

- `Authorization` (header) *string* (**required**): 

#### Responses

- **200**: Successful Response
  - Array items:
    - `key_id` *string* (**required**) 
    - `name` *string* (**required**) 
    - `key_prefix` *string* (**required**) 
    - `created_by_user_id` *any* (optional) 
    - `created_at` *string* (**required**) 
    - `last_used_at` *any* (optional) 
    - `revoked_at` *any* (optional) 
    - `expires_at` *any* (optional) 
    - `revoked` *boolean* (**required**) 
    - `usage_count` *integer* (**required**) 
    - `rate_limit_per_minute` *integer* (**required**) 
    - `role` *string* (**required**) 
    - `permissions` *any* (optional) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Revoke Api Key

**DELETE** `/api/v1/auth/api_keys/{key_id}`

#### Parameters

- `key_id` (path) *string* (**required**): 
- `Authorization` (header) *string* (**required**): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Admin Overview

**GET** `/api/v1/admin/overview`

#### Parameters

- `Authorization` (header) *string* (**required**): 

#### Responses

- **200**: Successful Response
  - `company_count` *integer* (**required**) 
  - `active_company_count` *integer* (**required**) 
  - `suspended_company_count` *integer* (**required**) 
  - `api_key_count` *integer* (**required**) 
  - `revoked_api_key_count` *integer* (**required**) 
  - `log_count` *integer* (**required**) 
  - `batch_count` *integer* (**required**) 
  - `anchored_batch_count` *integer* (**required**) 
  - `recent_admin_actions` *array of AdminOverviewAction* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### List Companies

**GET** `/api/v1/admin/companies`

#### Parameters

- `Authorization` (header) *string* (**required**): 

#### Responses

- **200**: Successful Response
  - Array items:
    - `company_id` *string* (**required**) 
    - `company_name` *string* (**required**) 
    - `status` *string* (**required**) 
    - `created_at` *string* (**required**) 
    - `monthly_event_limit` *integer* (**required**) 
    - `pilot_status` *string* (**required**) 
    - `refund_status` *string* (**required**) 
    - `notes` *any* (optional) 
    - `api_key_count` *integer* (**required**) 
    - `active_api_key_count` *integer* (**required**) 
    - `log_count` *integer* (**required**) 
    - `batch_count` *integer* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### List Api Keys

**GET** `/api/v1/admin/companies/{company_id}/api-keys`

#### Parameters

- `company_id` (path) *string* (**required**): 
- `limit` (query) *integer* (optional): 
- `offset` (query) *integer* (optional): 
- `Authorization` (header) *string* (**required**): 

#### Responses

- **200**: Successful Response
  - `company_id` *string* (**required**) 
  - `keys` *array of APIKeyPublic* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Update Company Controls

**PATCH** `/api/v1/admin/companies/{company_id}/controls`

#### Parameters

- `company_id` (path) *string* (**required**): 
- `Authorization` (header) *string* (**required**): 

#### Request Body

- `company_name` *any* (optional) 
- `status` *any* (optional) 
- `monthly_event_limit` *any* (optional) 
- `pilot_status` *any* (optional) 
- `refund_status` *any* (optional) 
- `notes` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `company_id` *string* (**required**) 
  - `company_name` *string* (**required**) 
  - `status` *string* (**required**) 
  - `monthly_event_limit` *integer* (**required**) 
  - `pilot_status` *string* (**required**) 
  - `refund_status` *string* (**required**) 
  - `notes` *any* (optional) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Trigger Kill Switch

**POST** `/api/v1/admin/companies/{company_id}/kill-switch`

#### Parameters

- `company_id` (path) *string* (**required**): 
- `Authorization` (header) *string* (**required**): 

#### Request Body

- `reason` *any* (optional) 
- `revoke_api_keys` *boolean* (optional) 
- `suspend_company` *boolean* (optional) 

#### Responses

- **200**: Successful Response
  - `company_id` *string* (**required**) 
  - `company_status` *string* (**required**) 
  - `revoked_api_keys` *integer* (**required**) 
  - `message` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### List Companies

**GET** `/api/v1/companies`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - Array items:
    - `company_id` *string* (**required**) 
    - `company_name` *string* (**required**) 
    - `status` *string* (**required**) 
    - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Register Company

**POST** `/api/v1/companies`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `company_id` *any* (optional) 
- `company_name` *string* (**required**) 

#### Responses

- **201**: Successful Response
  - `company_id` *string* (**required**) 
  - `company_name` *string* (**required**) 
  - `status` *string* (**required**) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Company

**GET** `/api/v1/companies/{company_id}`

#### Parameters

- `company_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - `company_id` *string* (**required**) 
  - `company_name` *string* (**required**) 
  - `status` *string* (**required**) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Dashboard

**GET** `/api/v1/compliance/dashboard`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Reports

**GET** `/api/v1/compliance/reports`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Generate Report

**POST** `/api/v1/compliance/reports`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `title` *string* (**required**) 
- `report_kind` *string* (optional) 
- `scope_type` *string* (optional) 
- `replay_session_id` *any* (optional) 
- `trace_id` *any* (optional) 
- `session_id` *any* (optional) 
- `workflow_id` *any* (optional) 
- `token_id` *any* (optional) 
- `schedule_frequency` *any* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Report Detail

**GET** `/api/v1/compliance/reports/{report_id}`

#### Parameters

- `report_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Share Report Endpoint

**POST** `/api/v1/compliance/reports/{report_id}/share`

#### Parameters

- `report_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `recipients` *array of string* (**required**) 
- `note` *any* (optional) 
- `create_auditor_api_key` *boolean* (optional) 
- `expires_in_days` *any* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Export Report

**GET** `/api/v1/compliance/reports/{report_id}/export`

#### Parameters

- `report_id` (path) *string* (**required**): 
- `download` (query) *boolean* (optional): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Retention Policy

**GET** `/api/v1/policy/retention`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Public Verify

**GET** `/api/v1/public/verify/{proof_id}`

#### Parameters

- `proof_id` (path) *string* (**required**): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Ingest Log

**POST** `/api/v1/logs`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `event_type` *string* (**required**) 
- `timestamp` *any* (optional) 
- `data` *object* (optional) 
- `source` *string* (optional) 
- `idempotency_key` *any* (optional) 
- `log_signature` *any* (optional) 
- `public_key_id` *any* (optional) 
- `trace_id` *any* (optional) 
- `session_id` *any* (optional) 
- `workflow_id` *any* (optional) 
- `parent_event_id` *any* (optional) 
- `root_event_id` *any* (optional) 
- `span_id` *any* (optional) 
- `attempt_no` *integer* (optional) 
- `causality_type` *any* (optional) 
- `schema_version` *string* (optional) 
- `event_version` *string* (optional) 
- `agent_type` *any* (optional) 
- `agent_id` *any* (optional) 
- `agent_metadata` *object* (optional) 

#### Responses

- **200**: Successful Response
  - `log_id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `event_type` *string* (**required**) 
  - `source` *string* (**required**) 
  - `idempotency_key` *any* (optional) 
  - `timestamp` *any* (optional) 
  - `created_at` *string* (**required**) 
  - `trace_id` *any* (optional) 
  - `session_id` *any* (optional) 
  - `workflow_id` *any* (optional) 
  - `parent_event_id` *any* (optional) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### List Logs Endpoint

**GET** `/api/v1/logs`

#### Parameters

- `cursor` (query) *string* (optional): 
- `limit` (query) *integer* (optional): 
- `event_type` (query) *string* (optional): 
- `source` (query) *string* (optional): 
- `trace_id` (query) *string* (optional): 
- `session_id` (query) *string* (optional): 
- `workflow_id` (query) *string* (optional): 
- `integrity` (query) *string* (optional): 
- `q` (query) *string* (optional): 
- `from` (query) *string* (optional): 
- `to` (query) *string* (optional): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Ingest Logs Batch

**POST** `/api/v1/logs/batch`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `logs` *array of LogIngestRequest* (**required**) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Recent Ingestion Debug

**GET** `/api/v1/logs/debug/recent`

#### Parameters

- `limit` (query) *integer* (optional): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Export Log Proof

**GET** `/api/v1/logs/export-proof`

#### Parameters

- `from` (query) *string* (**required**): 
- `to` (query) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Verify Log Chain

**GET** `/api/v1/logs/{log_id}/verify`

#### Parameters

- `log_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Log

**GET** `/api/v1/logs/{log_id}`

#### Parameters

- `log_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Seal Batch Api

**POST** `/api/v1/batches/seal`

#### Parameters

- `interval_minutes` (query) *integer* (optional): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Batch

**GET** `/api/v1/batches/{batch_id}`

#### Parameters

- `batch_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### List Batches

**GET** `/api/v1/batches`

#### Parameters

- `limit` (query) *integer* (optional): 
- `offset` (query) *integer* (optional): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Batch Status

**GET** `/api/v1/batches/{batch_id}/status`

#### Parameters

- `batch_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Finalize Batch

**POST** `/api/v1/batches/{batch_id}/finalize`

#### Parameters

- `batch_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Batch Proof Bundle

**GET** `/api/v1/batches/{batch_id}/proof-bundle`

#### Parameters

- `batch_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Anchor Batch

**POST** `/api/v1/batches/{batch_id}/anchor`

#### Parameters

- `batch_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Anchor Proof

**GET** `/api/v1/anchors/{batch_id}`

#### Parameters

- `batch_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Alert Rules

**GET** `/api/v1/alerts/rules`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Post Alert Rule

**POST** `/api/v1/alerts/rules`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `name` *string* (**required**) 
- `event_type` *string* (**required**) 
- `severity` *string* (optional) 
- `channels` *array of string* (optional) 
- `threshold` *any* (optional) 
- `cooldown_seconds` *integer* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Alert Events

**GET** `/api/v1/alerts/events`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Post Alert Event

**POST** `/api/v1/alerts/events`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `event_type` *string* (**required**) 
- `severity` *string* (optional) 
- `payload` *object* (optional) 
- `trace_id` *any* (optional) 
- `session_id` *any* (optional) 
- `log_id` *any* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Verify Batch Api

**GET** `/api/v1/verify/batch/{batch_id}`

#### Parameters

- `batch_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Verify Log Inclusion Api

**GET** `/api/v1/verify/log/{log_id}`

#### Parameters

- `log_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Create Export

**POST** `/api/v1/exports/{batch_id}`

#### Parameters

- `batch_id` (path) *string* (**required**): 
- `include_payload` (query) *boolean* (optional): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **202**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Export Status

**GET** `/api/v1/exports/{export_id}`

#### Parameters

- `export_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Download Export

**GET** `/api/v1/exports/{export_id}/download`

#### Parameters

- `export_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Execution Policies

**GET** `/api/v1/execution/policies`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Create Policy

**POST** `/api/v1/execution/policies`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `name` *string* (**required**) 
- `processor` *string* (optional) 
- `action_type` *string* (**required**) 
- `description` *any* (optional) 
- `active` *boolean* (optional) 
- `shadow_mode` *boolean* (optional) 
- `priority` *integer* (optional) 
- `token_ttl_seconds` *integer* (optional) 
- `rule_set` *object* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Issue Execution Token

**POST** `/api/v1/execution/authorize`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `processor` *string* (**required**) 
- `action_type` *string* (**required**) 
- `amount_minor` *integer* (**required**) 
- `currency` *string* (**required**) 
- `idempotency_key` *string* (**required**) 
- `subject_reference` *string* (**required**) 
- `transaction_reference` *any* (optional) 
- `request_log_id` *any* (optional) 
- `trace_id` *any* (optional) 
- `session_id` *any* (optional) 
- `workflow_id` *any* (optional) 
- `context` *object* (optional) 
- `approval` *object* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Verify Execution Token

**POST** `/api/v1/execution/verify`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `token` *string* (**required**) 
- `processor` *string* (**required**) 
- `action_type` *string* (**required**) 
- `amount_minor` *integer* (**required**) 
- `currency` *string* (**required**) 
- `idempotency_key` *string* (**required**) 
- `subject_reference` *string* (**required**) 
- `transaction_reference` *any* (optional) 
- `execution_reference` *any* (optional) 
- `enforce` *boolean* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Fetch Execution Receipt

**GET** `/api/v1/execution/receipts/{receipt_id}`

#### Parameters

- `receipt_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Counterfactual Simulation

**POST** `/api/v1/execution/simulations`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `token_id` *string* (**required**) 
- `scenarios` *array of CounterfactualScenario* (**required**) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Create Forensics Replay

**POST** `/api/v1/forensics/replays`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `trace_id` *any* (optional) 
- `session_id` *any* (optional) 
- `workflow_id` *any* (optional) 
- `token_id` *any* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Forensics Replay

**GET** `/api/v1/forensics/replays/{replay_session_id}`

#### Parameters

- `replay_session_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Run Replay Counterfactuals

**POST** `/api/v1/forensics/replays/{replay_session_id}/counterfactuals`

#### Parameters

- `replay_session_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `token_id` *string* (**required**) 
- `scenarios` *array of CounterfactualScenario* (**required**) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Replay Timeline

**GET** `/api/v1/forensics/replays/{replay_session_id}/timeline`

#### Parameters

- `replay_session_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Replay Causal Graph

**GET** `/api/v1/forensics/replays/{replay_session_id}/causal-graph`

#### Parameters

- `replay_session_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Replay Root Cause

**GET** `/api/v1/forensics/replays/{replay_session_id}/root-cause`

#### Parameters

- `replay_session_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Replay Staleness

**GET** `/api/v1/forensics/replays/{replay_session_id}/staleness`

#### Parameters

- `replay_session_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Replay Divergence

**GET** `/api/v1/forensics/replays/{replay_session_id}/divergence`

#### Parameters

- `replay_session_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Compare Replays

**POST** `/api/v1/forensics/compare`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `baseline_session_id` *string* (**required**) 
- `candidate_session_id` *string* (**required**) 

#### Responses

- **200**: Successful Response
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `baseline_session_id` *string* (**required**) 
  - `candidate_session_id` *string* (**required**) 
  - `differences` *array of object* (**required**) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Replay Comparison

**GET** `/api/v1/forensics/compare/{comparison_id}`

#### Parameters

- `comparison_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `baseline_session_id` *string* (**required**) 
  - `candidate_session_id` *string* (**required**) 
  - `differences` *array of object* (**required**) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Integrity Status

**GET** `/api/v1/integrity/status`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Integrity Report

**GET** `/api/v1/integrity/report`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Usage Stats

**GET** `/api/v1/usage`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### List Webhook Events

**GET** `/api/v1/webhooks/events`

#### Responses

- **200**: Successful Response
  - *any* 

---

### Register Webhook

**POST** `/api/v1/webhooks`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `event_type` *string* (optional) 
- `target_url` *string* (**required**) 
- `signing_secret` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `webhook_id` *string* (**required**) 
  - `event_type` *string* (**required**) 
  - `target_url` *string* (**required**) 
  - `is_active` *boolean* (**required**) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Ingest Agentic Action

**POST** `/api/v1/ai/actions`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `action` *object* (**required**) 
- `provenance` *object* (**required**) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Traces Index

**GET** `/api/v1/traces`

#### Parameters

- `trace_id` (query) *string* (optional): 
- `session_id` (query) *string* (optional): 
- `workflow_id` (query) *string* (optional): 
- `source` (query) *string* (optional): 
- `event_type` (query) *string* (optional): 
- `from` (query) *string* (optional): 
- `to` (query) *string* (optional): 
- `limit` (query) *integer* (optional): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Trace Detail

**GET** `/api/v1/traces/{trace_id}`

#### Parameters

- `trace_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Session Timeline

**GET** `/api/v1/sessions/{session_id}/timeline`

#### Parameters

- `session_id` (path) *string* (**required**): 
- `cursor` (query) *string* (optional): 
- `limit` (query) *integer* (optional): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Onboarding Status

**GET** `/api/v1/onboarding/status`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Langchain Onboarding

**GET** `/api/v1/onboarding/langchain`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### List Schemas

**GET** `/api/v1/schemas`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Create Schema

**POST** `/api/v1/schemas`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `event_type` *string* (**required**) 
- `schema_version` *string* (**required**) 
- `schema_document` *object* (**required**) 
- `is_backward_compatible` *boolean* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Create Session

**POST** `/api/v1/replay/sessions`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `trace_id` *any* (optional) 
- `session_id` *any* (optional) 
- `workflow_id` *any* (optional) 
- `token_id` *any* (optional) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Session

**GET** `/api/v1/replay/sessions/{replay_session_id}`

#### Parameters

- `replay_session_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Incidents

**GET** `/api/v1/incidents`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - Array items:
    - `severity` *string* (optional) 
    - `owner` *any* (optional) 
    - `status` *string* (optional) 
    - `linked_replay_id` *any* (optional) 
    - `root_cause` *any* (optional) 
    - `remediation_notes` *any* (optional) 
    - `title` *string* (**required**) 
    - `description` *any* (optional) 
    - `id` *string* (**required**) 
    - `company_id` *string* (**required**) 
    - `created_at` *string* (**required**) 
    - `updated_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Create Incident

**POST** `/api/v1/incidents`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `severity` *string* (optional) 
- `owner` *any* (optional) 
- `status` *string* (optional) 
- `linked_replay_id` *any* (optional) 
- `root_cause` *any* (optional) 
- `remediation_notes` *any* (optional) 
- `title` *string* (**required**) 
- `description` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `severity` *string* (optional) 
  - `owner` *any* (optional) 
  - `status` *string* (optional) 
  - `linked_replay_id` *any* (optional) 
  - `root_cause` *any* (optional) 
  - `remediation_notes` *any* (optional) 
  - `title` *string* (**required**) 
  - `description` *any* (optional) 
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
  - `updated_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Incident

**GET** `/api/v1/incidents/{incident_id}`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - `severity` *string* (optional) 
  - `owner` *any* (optional) 
  - `status` *string* (optional) 
  - `linked_replay_id` *any* (optional) 
  - `root_cause` *any* (optional) 
  - `remediation_notes` *any* (optional) 
  - `title` *string* (**required**) 
  - `description` *any* (optional) 
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
  - `updated_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Update Incident

**PATCH** `/api/v1/incidents/{incident_id}`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `severity` *any* (optional) 
- `owner` *any* (optional) 
- `status` *any* (optional) 
- `linked_replay_id` *any* (optional) 
- `root_cause` *any* (optional) 
- `remediation_notes` *any* (optional) 
- `title` *any* (optional) 
- `description` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `severity` *string* (optional) 
  - `owner` *any* (optional) 
  - `status` *string* (optional) 
  - `linked_replay_id` *any* (optional) 
  - `root_cause` *any* (optional) 
  - `remediation_notes` *any* (optional) 
  - `title` *string* (**required**) 
  - `description` *any* (optional) 
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
  - `updated_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Workspace Items

**GET** `/api/v1/incidents/{incident_id}/workspace`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - Array items:
    - `item_type` *string* (**required**) 
    - `name` *string* (**required**) 
    - `value` *any* (optional) 
    - `payload` *any* (optional) 
    - `id` *string* (**required**) 
    - `incident_id` *string* (**required**) 
    - `company_id` *string* (**required**) 
    - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Add Workspace Item

**POST** `/api/v1/incidents/{incident_id}/workspace`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `item_type` *string* (**required**) 
- `name` *string* (**required**) 
- `value` *any* (optional) 
- `payload` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `item_type` *string* (**required**) 
  - `name` *string* (**required**) 
  - `value` *any* (optional) 
  - `payload` *any* (optional) 
  - `id` *string* (**required**) 
  - `incident_id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Annotations

**GET** `/api/v1/incidents/{incident_id}/annotations`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - Array items:
    - `author` *string* (**required**) 
    - `content` *string* (**required**) 
    - `annotation_type` *string* (optional) 
    - `id` *string* (**required**) 
    - `incident_id` *string* (**required**) 
    - `company_id` *string* (**required**) 
    - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Add Annotation

**POST** `/api/v1/incidents/{incident_id}/annotations`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `author` *string* (**required**) 
- `content` *string* (**required**) 
- `annotation_type` *string* (optional) 

#### Responses

- **200**: Successful Response
  - `author` *string* (**required**) 
  - `content` *string* (**required**) 
  - `annotation_type` *string* (optional) 
  - `id` *string* (**required**) 
  - `incident_id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Assign Incident

**POST** `/api/v1/incidents/{incident_id}/assign`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `assignee` *string* (**required**) 
- `notes` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `severity` *string* (optional) 
  - `owner` *any* (optional) 
  - `status` *string* (optional) 
  - `linked_replay_id` *any* (optional) 
  - `root_cause` *any* (optional) 
  - `remediation_notes` *any* (optional) 
  - `title` *string* (**required**) 
  - `description` *any* (optional) 
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
  - `updated_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Resolve Incident

**POST** `/api/v1/incidents/{incident_id}/resolve`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `resolution_summary` *string* (**required**) 
- `root_cause` *any* (optional) 
- `remediation_actions` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `severity` *string* (optional) 
  - `owner` *any* (optional) 
  - `status` *string* (optional) 
  - `linked_replay_id` *any* (optional) 
  - `root_cause` *any* (optional) 
  - `remediation_notes` *any* (optional) 
  - `title` *string* (**required**) 
  - `description` *any* (optional) 
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
  - `updated_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Close Incident

**POST** `/api/v1/incidents/{incident_id}/close`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `closure_notes` *string* (**required**) 
- `approval_status` *string* (optional) 
- `final_evidence_package` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `severity` *string* (optional) 
  - `owner` *any* (optional) 
  - `status` *string* (optional) 
  - `linked_replay_id` *any* (optional) 
  - `root_cause` *any* (optional) 
  - `remediation_notes` *any* (optional) 
  - `title` *string* (**required**) 
  - `description` *any* (optional) 
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
  - `updated_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Generate Report

**POST** `/api/v1/incidents/{incident_id}/report`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `incident_id` *string* (**required**) 
  - `status` *string* (**required**) 
  - `report_metadata` *any* (optional) 
  - `export_links` *any* (optional) 
  - `checksum` *any* (optional) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Report

**GET** `/api/v1/incidents/{incident_id}/report`

#### Parameters

- `incident_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `incident_id` *string* (**required**) 
  - `status` *string* (**required**) 
  - `report_metadata` *any* (optional) 
  - `export_links` *any* (optional) 
  - `checksum` *any* (optional) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Decisions

**GET** `/api/v1/decisions`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - Array items:
    - `actor` *any* (optional) 
    - `model` *any* (optional) 
    - `prompt` *any* (optional) 
    - `inputs` *any* (optional) 
    - `outputs` *any* (optional) 
    - `tools` *any* (optional) 
    - `policies` *any* (optional) 
    - `evidence_links` *any* (optional) 
    - `status` *any* (optional) 
    - `id` *string* (**required**) 
    - `company_id` *string* (**required**) 
    - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Create Decision

**POST** `/api/v1/decisions`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `actor` *any* (optional) 
- `model` *any* (optional) 
- `prompt` *any* (optional) 
- `inputs` *any* (optional) 
- `outputs` *any* (optional) 
- `tools` *any* (optional) 
- `policies` *any* (optional) 
- `evidence_links` *any* (optional) 
- `status` *any* (optional) 

#### Responses

- **200**: Successful Response
  - `actor` *any* (optional) 
  - `model` *any* (optional) 
  - `prompt` *any* (optional) 
  - `inputs` *any* (optional) 
  - `outputs` *any* (optional) 
  - `tools` *any* (optional) 
  - `policies` *any* (optional) 
  - `evidence_links` *any* (optional) 
  - `status` *any* (optional) 
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Decision

**GET** `/api/v1/decisions/{decision_id}`

#### Parameters

- `decision_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - `actor` *any* (optional) 
  - `model` *any* (optional) 
  - `prompt` *any* (optional) 
  - `inputs` *any* (optional) 
  - `outputs` *any* (optional) 
  - `tools` *any* (optional) 
  - `policies` *any* (optional) 
  - `evidence_links` *any* (optional) 
  - `status` *any* (optional) 
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `created_at` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Verify Decision

**GET** `/api/v1/decisions/{decision_id}/verify`

#### Parameters

- `decision_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Decision Timeline

**GET** `/api/v1/decisions/{decision_id}/timeline`

#### Parameters

- `decision_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Decision Evidence

**GET** `/api/v1/decisions/{decision_id}/evidence`

#### Parameters

- `decision_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Decision Replay

**GET** `/api/v1/decisions/{decision_id}/replay`

#### Parameters

- `decision_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### List Hitl Overrides

**GET** `/api/v1/hitl/overrides`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Hitl Override

**GET** `/api/v1/hitl/overrides/{override_id}`

#### Parameters

- `override_id` (path) *integer* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Reject Hitl

**POST** `/api/v1/hitl/reject`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `reviewer` *string* (**required**) 
- `rejection_reason` *string* (**required**) 

#### Responses

- **200**: Successful Response
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `action` *string* (**required**) 
  - `reviewer` *string* (**required**) 
  - `target_reviewer` *any* (optional) 
  - `reason` *any* (optional) 
  - `timestamp` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Escalate Hitl

**POST** `/api/v1/hitl/escalate`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `current_reviewer` *string* (**required**) 
- `escalation_target` *string* (**required**) 
- `escalation_reason` *string* (**required**) 

#### Responses

- **200**: Successful Response
  - `id` *string* (**required**) 
  - `company_id` *string* (**required**) 
  - `action` *string* (**required**) 
  - `reviewer` *string* (**required**) 
  - `target_reviewer` *any* (optional) 
  - `reason` *any* (optional) 
  - `timestamp` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Hitl Audit Trail

**GET** `/api/v1/hitl/audit-trail`

#### Parameters

- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Responses

- **200**: Successful Response
  - Array items:
    - `id` *string* (**required**) 
    - `company_id` *string* (**required**) 
    - `action` *string* (**required**) 
    - `reviewer` *string* (**required**) 
    - `target_reviewer` *any* (optional) 
    - `reason` *any* (optional) 
    - `timestamp` *string* (**required**) 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Delete Log

**POST** `/api/v1/logs/{log_id}/delete`

#### Parameters

- `log_id` (path) *string* (**required**): 
- `X-API-Key` (header) *string* (optional): 
- `Authorization` (header) *string* (optional): 

#### Request Body

- `reason` *string* (**required**) 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Get Override Challenge

**GET** `/api/v1/request-override/{log_id}`

#### Parameters

- `log_id` (path) *string* (**required**): 

#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

### Approve Hitl

**POST** `/api/v1/hitl/approve`

#### Parameters

- `log_id` (query) *string* (**required**): 

#### Request Body


#### Responses

- **200**: Successful Response
  - *any* 
- **422**: Validation Error
  - `detail` *array of ValidationError* (optional) 

---

