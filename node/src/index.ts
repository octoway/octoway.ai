export { Octoway } from './client.js';
export { VERSION } from './version.js';

export type { ClientOptions, RequestOptions } from './core/http.js';
export {
  OctowayError,
  APIConnectionError,
  APITimeoutError,
  APIError,
  BadRequestError,
  AuthenticationError,
  InsufficientCreditsError,
  PermissionDeniedError,
  NotFoundError,
  RateLimitError,
  ModelOfflineError,
  InternalServerError,
  TaskFailedError,
  TaskTimeoutError,
} from './core/errors.js';
export { Task, type TaskResult, type TaskStatus, type WaitOptions } from './core/task.js';
export { Stream } from './core/sse.js';
export type { Uploadable, AsyncCapability, SyncCapability } from './core/capability.js';
export type * from './resources/types.js';
export type * from './generated/capabilities.js';
