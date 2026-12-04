import { VERSION } from '../version.js';
import {
  APIConnectionError,
  APITimeoutError,
  OctowayError,
  RateLimitError,
  makeAPIError,
  readErrorBody,
} from './errors.js';

export const DEFAULT_BASE_URL = 'https://api.octoway.ai';

export interface ClientOptions {
  /** Defaults to the `OCTOWAY_API_KEY` environment variable. */
  apiKey?: string;
  /** Defaults to `https://api.octoway.ai` (or `OCTOWAY_BASE_URL`). A trailing `/v1` is ignored. */
  baseURL?: string;
  /** Per-request timeout in ms (default 600000). For streams it only covers waiting for the response headers. */
  timeout?: number;
  /** Max retries for retryable errors (default 2). Submitting POSTs are retried on 429 only — see the README, "Retries". */
  maxRetries?: number;
  /** Custom fetch (proxy, test double). Defaults to the global fetch. */
  fetch?: typeof fetch;
  defaultHeaders?: Record<string, string>;
  /** Using the SDK in a browser exposes your API key to every visitor; you must opt in explicitly. */
  dangerouslyAllowBrowser?: boolean;
}

export interface RequestOptions {
  timeout?: number;
  maxRetries?: number;
  signal?: AbortSignal;
  headers?: Record<string, string>;
}

export interface InternalRequest {
  method: 'GET' | 'POST';
  path: string;
  query?: Record<string, string | number | boolean | undefined>;
  body?: unknown;
  form?: FormData;
  /** Send no Authorization header (public endpoints such as /v1/models). */
  noAuth?: boolean;
  /** Streaming: return the raw Response without reading the body. */
  stream?: boolean;
}

const env = (name: string): string | undefined =>
  typeof process !== 'undefined' ? process.env?.[name] : undefined;

const isBrowser = (): boolean => typeof window !== 'undefined' && typeof document !== 'undefined';

export const sleep = (ms: number, signal?: AbortSignal): Promise<void> =>
  new Promise((resolve, reject) => {
    if (signal?.aborted) return reject(signal.reason ?? new Error('Aborted'));
    const t = setTimeout(() => {
      signal?.removeEventListener('abort', onAbort);
      resolve();
    }, ms);
    const onAbort = () => {
      clearTimeout(t);
      reject(signal?.reason ?? new Error('Aborted'));
    };
    signal?.addEventListener('abort', onAbort, { once: true });
  });

export class HttpClient {
  readonly baseURL: string;
  readonly timeout: number;
  readonly maxRetries: number;
  private readonly apiKey?: string;
  private readonly fetchImpl: typeof fetch;
  private readonly defaultHeaders: Record<string, string>;

  constructor(opts: ClientOptions = {}) {
    if (isBrowser() && !opts.dangerouslyAllowBrowser) {
      throw new OctowayError(
        'This looks like a browser. An API key shipped to a browser is visible to every visitor. ' +
          'Call Octoway from your server, or pass dangerouslyAllowBrowser: true if you understand the risk.',
      );
    }
    this.apiKey = opts.apiKey ?? env('OCTOWAY_API_KEY');
    this.baseURL = (opts.baseURL ?? env('OCTOWAY_BASE_URL') ?? DEFAULT_BASE_URL)
      .replace(/\/+$/, '')
      .replace(/\/v1$/, '');
    this.timeout = opts.timeout ?? 600_000;
    this.maxRetries = opts.maxRetries ?? 2;
    const f = opts.fetch ?? (typeof fetch !== 'undefined' ? fetch : undefined);
    if (!f) throw new OctowayError('No global fetch found (Node 18+ required). Pass the `fetch` option.');
    this.fetchImpl = f.bind(globalThis);
    this.defaultHeaders = opts.defaultHeaders ?? {};
  }

  private url(path: string, query?: InternalRequest['query']): string {
    const u = new URL(this.baseURL + path);
    for (const [k, v] of Object.entries(query ?? {})) if (v !== undefined) u.searchParams.set(k, String(v));
    return u.toString();
  }

  /** Send a request and parse the body as JSON (or text). With `stream: true` the raw Response is returned. */
  async request<T = unknown>(req: InternalRequest, opts: RequestOptions = {}): Promise<T> {
    const res = await this.send(req, opts);
    if (req.stream) return res as unknown as T;
    return (await this.parse(res)) as T;
  }

  private async send(req: InternalRequest, opts: RequestOptions): Promise<Response> {
    if (!req.noAuth && !this.apiKey) {
      throw new OctowayError(
        'Missing API key. Pass `apiKey` to the client or set the OCTOWAY_API_KEY environment variable.',
      );
    }
    const maxRetries = opts.maxRetries ?? this.maxRetries;
    // A submitting POST may already have created a task / charged credits on the server: connection errors,
    // timeouts and 5xx must not be blindly re-sent. Only 429 (rejected before processing) is retried for POST.
    const idempotent = req.method === 'GET';
    const timeout = opts.timeout ?? this.timeout;

    const headers: Record<string, string> = { Accept: 'application/json', ...this.defaultHeaders, ...opts.headers };
    if (!req.noAuth) headers.Authorization = `Bearer ${this.apiKey}`;
    if (req.body !== undefined) headers['Content-Type'] = 'application/json';
    if (!isBrowser()) {
      headers['User-Agent'] ??= `octoway-node/${VERSION} node/${typeof process !== 'undefined' ? process.version : '?'}`;
    }
    const init: RequestInit = {
      method: req.method,
      headers,
      body: req.form ?? (req.body !== undefined ? JSON.stringify(req.body) : undefined),
    };
    const url = this.url(req.path, req.query);

    for (let attempt = 0; ; attempt++) {
      const ctl = new AbortController();
      const onUserAbort = () => ctl.abort(opts.signal?.reason);
      if (opts.signal?.aborted) onUserAbort();
      opts.signal?.addEventListener('abort', onUserAbort, { once: true });
      let timedOut = false;
      const timer = setTimeout(() => {
        timedOut = true;
        ctl.abort();
      }, timeout);

      let res: Response;
      try {
        res = await this.fetchImpl(url, { ...init, signal: ctl.signal });
      } catch (e) {
        clearTimeout(timer);
        opts.signal?.removeEventListener('abort', onUserAbort);
        if (opts.signal?.aborted) throw e; // cancelled by the caller: rethrow untouched
        const err = timedOut
          ? new APITimeoutError()
          : new APIConnectionError(`Connection error: ${(e as Error)?.message ?? e}`, { cause: e });
        if (idempotent && attempt < maxRetries) {
          await sleep(backoff(attempt));
          continue;
        }
        throw err;
      }
      clearTimeout(timer);
      opts.signal?.removeEventListener('abort', onUserAbort);

      if (res.ok) return res;

      // Error response: read the details, then retry or throw
      const body = await this.parse(res, true);
      const info = readErrorBody(body);
      const code = info.code;
      const retryable =
        res.status === 429 ||
        (idempotent && (res.status === 408 || (res.status >= 500 && code !== 'model_temporarily_offline')));
      if (retryable && attempt < maxRetries) {
        await sleep(retryDelay(res, attempt));
        continue;
      }
      const err = makeAPIError({
        status: res.status,
        message: info.message ?? `HTTP ${res.status}`,
        code,
        type: info.type,
        body,
        requestId: res.headers.get('x-request-id') ?? undefined,
      });
      if (err instanceof RateLimitError) err.retryAfter = retryAfterSeconds(res);
      throw err;
    }
  }

  private async parse(res: Response, forError = false): Promise<unknown> {
    const text = await res.text();
    let body: unknown = text;
    if (text) {
      try {
        body = JSON.parse(text);
      } catch {
        /* not JSON: keep the text */
      }
    } else body = undefined;
    // `/api/octoway/*` business failure: HTTP 200 + { code: not 200, msg }
    if (!forError && body && typeof body === 'object') {
      const b = body as Record<string, unknown>;
      if (typeof b.code === 'number' && b.code !== 200 && typeof b.msg === 'string') {
        throw makeAPIError({
          status: b.code,
          message: b.msg,
          body,
          requestId: res.headers.get('x-request-id') ?? undefined,
        });
      }
    }
    return body;
  }
}

function backoff(attempt: number): number {
  const base = Math.min(500 * 2 ** attempt, 8000);
  return base * (0.75 + Math.random() * 0.5);
}

function retryAfterSeconds(res: Response): number | undefined {
  const h = res.headers.get('retry-after');
  if (!h) return undefined;
  const n = Number(h);
  if (Number.isFinite(n)) return n;
  const d = Date.parse(h);
  return Number.isNaN(d) ? undefined : Math.max(0, (d - Date.now()) / 1000);
}

function retryDelay(res: Response, attempt: number): number {
  const ra = retryAfterSeconds(res);
  return ra !== undefined && ra <= 60 ? ra * 1000 : backoff(attempt);
}
