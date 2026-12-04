import { TaskFailedError, TaskTimeoutError } from './errors.js';
import { sleep, type RequestOptions } from './http.js';

/** Unified task state. Channels use different raw words (`succeeded` / `success`, `queued` / `PROCESSING`, ...). */
export type TaskStatus = 'pending' | 'running' | 'succeeded' | 'failed';

export interface TaskResult {
  id: string;
  status: TaskStatus;
  /** First result URL once succeeded (image / video / audio / report ...). */
  resultUrl?: string;
  /** All result URLs (multiple images, several songs, ...). */
  resultUrls: string[];
  /** Whatever the channel reports (usually 0-100, a few use 0-1); undefined if absent. Use `status`, not this, to decide whether a task is done. */
  progress?: number;
  error?: { code?: string; message: string };
  /** The raw server response. Channel-specific fields (Suno clips, FFmpeg probe data, ...) live here. */
  raw: any;
}

export interface WaitOptions extends Pick<RequestOptions, 'signal'> {
  /** First polling interval in ms (default 3000); it slows down gradually up to `maxPollInterval`. */
  pollInterval?: number;
  maxPollInterval?: number;
  /** Total time to wait in ms (default 30 minutes). On expiry `TaskTimeoutError` is thrown; the task itself is unaffected. */
  timeout?: number;
  /** Called after every poll, e.g. to drive a progress bar. */
  onUpdate?: (r: TaskResult) => void;
}

const SUCCESS = new Set(['succeeded', 'success', 'successful', 'completed', 'complete', 'done', 'finished']);
const FAILED = new Set(['failed', 'fail', 'failure', 'error', 'errored', 'cancelled', 'canceled']);
const PENDING = new Set(['pending', 'queued', 'queueing', 'submitted', 'waiting', 'created']);

export function normalizeStatus(raw: unknown): TaskStatus {
  const s = String(raw ?? '').trim().toLowerCase();
  if (SUCCESS.has(s)) return 'succeeded';
  if (FAILED.has(s)) return 'failed';
  if (PENDING.has(s)) return 'pending';
  return 'running';
}

/** `resultUrl` may be a single URL, a comma-separated list, or a JSON array string. */
export function parseResultUrls(v: unknown): string[] {
  if (v == null || v === '') return [];
  if (Array.isArray(v)) return v.flatMap(parseResultUrls);
  const s = String(v).trim();
  if (s.startsWith('[')) {
    try {
      return parseResultUrls(JSON.parse(s));
    } catch {
      /* treat as a plain string */
    }
  }
  // split only where a comma is followed by http(s):// so query strings containing commas survive
  return s.split(/,(?=https?:\/\/)/).map((x) => x.trim()).filter(Boolean);
}

/** Task id from a submit response: envelope `{data: "<id>"}` / `{data: {id|taskId}}`, or top-level `task_id` / `id`. */
export function extractTaskId(body: any): string | undefined {
  if (body == null) return undefined;
  if (typeof body === 'string') return body;
  const d = body.data;
  if (typeof d === 'string' && d) return d;
  if (d && typeof d === 'object') {
    const id = d.id ?? d.taskId ?? d.task_id;
    if (id) return String(id);
  }
  const top = body.task_id ?? body.taskId ?? body.id;
  return top ? String(top) : undefined;
}

/** Turn any channel's query response into a TaskResult. */
export function normalizeResult(id: string, body: any): TaskResult {
  // envelope channels keep the task in `data`; /v1/videos is flat
  const t = body && typeof body === 'object' && body.data && typeof body.data === 'object' ? body.data : (body ?? {});
  const status = normalizeStatus(t.status);
  const urls = parseResultUrls(t.resultUrl ?? t.video_url ?? t.result_url ?? t.url);
  // the envelope's own msg is "success" even when the task failed, so it is no use as a failure reason
  const envelopeMsg = typeof body?.msg === 'string' && body.msg.toLowerCase() !== 'success' ? body.msg : undefined;
  const failMsg =
    t.errorMsg ?? t.error_msg ?? t.error?.message ?? (typeof t.error === 'string' ? t.error : undefined) ?? envelopeMsg;
  return {
    id,
    status,
    resultUrl: urls[0],
    resultUrls: urls,
    progress: typeof t.progress === 'number' ? t.progress : undefined,
    error:
      status === 'failed'
        ? { code: t.error?.code ? String(t.error.code) : undefined, message: String(failMsg ?? 'Task failed') }
        : undefined,
    raw: body,
  };
}

/** A submitted asynchronous task. */
export class Task {
  constructor(
    readonly id: string,
    private readonly fetchOnce: (id: string, opts?: RequestOptions) => Promise<TaskResult>,
    /** The raw submit response. */
    readonly submitted?: unknown,
  ) {}

  /** Query the current state once. */
  get(opts?: RequestOptions): Promise<TaskResult> {
    return this.fetchOnce(this.id, opts);
  }

  /**
   * Poll until the task ends. Resolves with the `TaskResult` on success, throws `TaskFailedError` if the task
   * failed (failed tasks are refunded automatically) and `TaskTimeoutError` once `timeout` elapses.
   */
  async wait(opts: WaitOptions = {}): Promise<TaskResult> {
    const timeout = opts.timeout ?? 30 * 60_000;
    const max = opts.maxPollInterval ?? 15_000;
    let interval = opts.pollInterval ?? 3_000;
    const deadline = Date.now() + timeout;
    while (true) {
      const r = await this.get({ signal: opts.signal });
      opts.onUpdate?.(r);
      if (r.status === 'succeeded') return r;
      if (r.status === 'failed') throw new TaskFailedError(this.id, r.error?.message ?? 'Task failed', r.raw);
      const left = deadline - Date.now();
      if (left <= 0) throw new TaskTimeoutError(this.id, timeout);
      await sleep(Math.min(interval, left), opts.signal);
      interval = Math.min(Math.round(interval * 1.3), max);
    }
  }
}
