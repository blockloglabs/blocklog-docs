# API Errors

The Blocklog API uses conventional HTTP response codes to indicate the success or failure of an API request. In general:

*   **2xx** codes indicate success.
*   **4xx** codes indicate an error that failed given the information provided (e.g., a required parameter was omitted, a payload was malformed, etc.).
*   **5xx** codes indicate an error with Blocklog's servers (these are rare).

## Standard Error Schema

When an API error occurs, Blocklog returns a JSON object containing details about the error:

```json
{
  "error": {
    "code": "rate_limit_exceeded",
    "message": "You have exceeded your allotted request quota.",
    "details": {
      "limit": 1000,
      "remaining": 0,
      "reset_time": "2026-06-10T14:00:00Z"
    }
  }
}
```

## Common Error Codes

### `400 Bad Request`
The request was unacceptable, often due to missing a required parameter or a malformed JSON payload.
*   **Resolution:** Check the `details` field in the response for the specific validation error. Ensure your request body matches the [API Reference](../api/reference.md).

### `401 Unauthorized`
No valid API key provided.
*   **Resolution:** Ensure you are passing your API key in the `X-API-Key` header. If using the Dashboard API, ensure your Bearer token is valid and hasn't expired.

### `403 Forbidden`
The API key doesn't have permissions to perform the request.
*   **Resolution:** Check the roles assigned to your API key. Keys scoped to a specific company cannot access resources belonging to another company.

### `429 Too Many Requests`
You have hit your rate limit.
*   **Resolution:** Blocklog enforces limits on both API requests per second and log ingestions per minute. Inspect the `X-RateLimit-Remaining` header. You must back off and retry the request after the limit resets.

### `409 Conflict`
The request conflicts with the current state of the resource.
*   **Resolution:** This often happens when attempting to anchor a batch that is already `ANCHORED` or `FINALIZED`. Check the resource's current status via a GET request before attempting state transitions.
