/** Base class of every error thrown by this SDK. */
export class OctowayError extends Error {
  constructor(message: string, options?: { cause?: unknown }) {
    super(message, options as ErrorOptions);
    this.name = new.target.name;
  }
}

/** Network-level failure (DNS, connection reset, ...). The request may or may not have reached the server. */
export class APIConnectionError extends OctowayError {}

/** The request exceeded `timeout`. */
export class APITimeoutError extends APIConnectionError {
  constructor(message = 'Request timed out.') {
    super(message);
  }
}

export interface ErrorInfo {
  status: number;
  message: string;
  /** Machine-readable code such as `invalid_api_key`, `insufficient_quota`, `model_temporarily_offline`. */
  code?: string;
  type?: string;
  body?: unknown;
  requestId?: string;
}

/** The server answered with an error: a non-2xx HTTP status, or a `{code,msg}` envelope whose code is not 200. */
export class APIError extends OctowayError {
  readonly status: number;
  readonly code?: string;
  readonly type?: string;
  readonly body?: unknown;
  readonly requestId?: string;

  constructor(info: ErrorInfo) {
    super(info.message);
    this.status = info.status;
    this.code = info.code;
    this.type = info.type;
    this.body = info.body;
    this.requestId = info.requestId;
  }
}

export class BadRequestError extends APIError {}
/** 401: the API key is missing or invalid. */
export class AuthenticationError extends APIError {}
/** 402: not enough credits. */
export class InsufficientCreditsError extends APIError {}
/** 403: this key is not allowed to use the model. */
export class PermissionDeniedError extends APIError {}
/** 404: the model does not exist or has been permanently retired (`model_not_found`). */
export class NotFoundError extends APIError {}
export class RateLimitError extends APIError {
  /** Seconds the server asked you to wait (`Retry-After`). */
  retryAfter?: number;
}
/** 503 + `model_temporarily_offline`: the model is temporarily offline. Nothing is charged and no task is created; retry later. */
export class ModelOfflineError extends APIError {}
export class InternalServerError extends APIError {}

/** The task was created but ended in failure (failed tasks are refunded automatically). */
export class TaskFailedError extends OctowayError {
  readonly taskId: string;
  readonly raw: unknown;
  constructor(taskId: string, message: string, raw?: unknown) {
    super(message);
    this.taskId = taskId;
    this.raw = raw;
  }
}

/** `wait()` gave up before the task finished. The task itself keeps running and can still be queried. */
export class TaskTimeoutError extends OctowayError {
  readonly taskId: string;
  constructor(taskId: string, ms: number) {
    super(`Task ${taskId} did not finish within ${ms} ms.`);
    this.taskId = taskId;
  }
}

/** Map a response to the matching error class. `status` is the HTTP status or the envelope code. */
export function makeAPIError(info: ErrorInfo): APIError {
  const { status, code } = info;
  if (status === 400) return new BadRequestError(info);
  if (status === 401) return new AuthenticationError(info);
  if (status === 402) return new InsufficientCreditsError(info);
  if (status === 403) return new PermissionDeniedError(info);
  if (status === 404) return new NotFoundError(info);
  if (status === 429) return new RateLimitError(info);
  if (status === 503 && code === 'model_temporarily_offline') return new ModelOfflineError(info);
  if (status >= 500) return new InternalServerError(info);
  return new APIError(info);
}

/**
 * Read the error details from a response body. Two shapes exist:
 *  - `/v1/*`:      `{ error: { message, type, code } }`
 *  - `/api/octoway/*`: `{ code, msg, data }` (a business failure can arrive with HTTP 200)
 */
export function readErrorBody(body: unknown): { message?: string; code?: string; type?: string } {
  if (!body || typeof body !== 'object') return {};
  const b = body as Record<string, any>;
  if (b.error && typeof b.error === 'object') {
    return { message: b.error.message, code: b.error.code, type: b.error.type };
  }
  if (typeof b.error === 'string') return { message: b.error };
  if (typeof b.msg === 'string') return { message: b.msg };
  if (typeof b.message === 'string') return { message: b.message };
  // RFC 7807-style problem bodies, e.g. the ones Cloudflare returns when the origin is unreachable
  if (typeof b.title === 'string') {
    return { message: typeof b.detail === 'string' ? `${b.title}: ${b.detail}` : b.title };
  }
  return {};
}
