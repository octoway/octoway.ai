# Errors

Every error the SDKs raise extends one base class: `OctowayError` (Node.js, Python) or `OctowayException` (Java). Catch the base class for "anything from this SDK", or a subclass to react to a specific case.

| Situation | Node.js / Python | Java |
| --- | --- | --- |
| 400, bad request | `BadRequestError` | `BadRequestException` |
| 401, missing or invalid API key | `AuthenticationError` | `AuthenticationException` |
| 402, not enough credits | `InsufficientCreditsError` | `InsufficientCreditsException` |
| 403, this key may not use the model | `PermissionDeniedError` | `PermissionDeniedException` |
| 404, unknown or permanently retired model | `NotFoundError` | `NotFoundException` |
| 429, rate limited (has a retry-after in seconds) | `RateLimitError` | `RateLimitException` |
| 503 `model_temporarily_offline` | `ModelOfflineError` | `ModelOfflineException` |
| Other 5xx | `InternalServerError` | `InternalServerException` |
| Any other API error | `APIError` | `ApiException` |
| No response (DNS, reset) | `APIConnectionError` | `ApiConnectionException` |
| Request timed out | `APITimeoutError` | `ApiTimeoutException` |
| A task ended in failure | `TaskFailedError` | `TaskFailedException` |
| `wait` ran out of time | `TaskTimeoutError` | `TaskTimeoutException` |

API errors carry `status`, `code` (machine-readable, for example `invalid_api_key` or `insufficient_quota`), `type`, the parsed `body` and the `requestId` (quote it when contacting support).

## Two error shapes, one error type

The gateway answers in two ways: `/v1/*` endpoints return `{"error": {"message", "type", "code"}}` with a non-2xx status, and the generator endpoints return `{"code", "msg", "data"}`, where a business failure can arrive with HTTP 200. The SDKs normalize both: a `{code: 500, msg: ...}` envelope on a 200 response is raised as an API error with that status.

## What is not an error

- A task that is still running. Poll again.
- A timeout of `wait`. The task is fine; the SDK just stopped watching.

## Streaming

An error event inside a stream (OpenAI `data: {"error": ...}`, Anthropic `event: error`) is raised as an API error from the iterator, after the chunks that arrived before it.
