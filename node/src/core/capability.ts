import { OctowayError } from './errors.js';
import type { HttpClient, RequestOptions } from './http.js';
import { Task, extractTaskId, normalizeResult, type TaskResult, type WaitOptions } from './task.js';

/** A file to upload: a Blob / File, or raw bytes (optionally with a filename). */
export type Uploadable = Blob | ArrayBuffer | Uint8Array | { data: Blob | ArrayBuffer | Uint8Array; filename: string };

export type CapabilityMode = 'async' | 'sync' | 'raw-async';

/** Generated from the spec: a static description of how to call one capability. */
export interface Descriptor {
  id: string;
  mode: CapabilityMode;
  method: 'POST' | 'GET';
  /** May contain `{var}`, filled from the parameter of the same name (parameters marked `x-in: path`). */
  path: string;
  /** Query path of an async capability; `{id}` is the task id. */
  queryPath?: string;
  contentType: 'application/json' | 'multipart/form-data';
  /** `task` value that must always be sent in the body (Suno). */
  task?: string;
  /** Path variable names: taken out of the body and substituted into the path. */
  pathVars?: string[];
  /** Property name -> form field name (multipart `image` -> `image[]`). */
  formNames?: Record<string, string>;
}

/** Envelope `{code:200,msg,data}`: returns `data`; any other shape is returned unchanged. */
export function unwrapEnvelope(body: any): any {
  if (body && typeof body === 'object' && typeof body.code === 'number' && typeof body.msg === 'string' && 'data' in body) {
    return body.data;
  }
  return body;
}

function toBlob(v: Blob | ArrayBuffer | Uint8Array): Blob {
  return v instanceof Blob ? v : new Blob([v as BlobPart]);
}

function buildForm(params: Record<string, unknown>, formNames: Record<string, string> = {}): FormData {
  const form = new FormData();
  const append = (key: string, v: unknown): void => {
    if (v === undefined || v === null) return;
    if (v instanceof Blob) form.append(key, v);
    else if (v instanceof ArrayBuffer || v instanceof Uint8Array) form.append(key, toBlob(v));
    else if (typeof v === 'object' && 'data' in (v as object) && 'filename' in (v as object)) {
      const f = v as { data: Blob | ArrayBuffer | Uint8Array; filename: string };
      form.append(key, toBlob(f.data), f.filename);
    } else if (typeof v === 'object') form.append(key, JSON.stringify(v));
    else form.append(key, String(v));
  };
  for (const [k, v] of Object.entries(params)) {
    const key = formNames[k] ?? k;
    if (Array.isArray(v)) for (const item of v) append(key, item);
    else append(key, v);
  }
  return form;
}

/** Substitute path variables and split off the request body. */
function prepare(d: Descriptor, params: Record<string, unknown>): { path: string; body: Record<string, unknown> } {
  const body: Record<string, unknown> = { ...params };
  if (d.task && body.task === undefined) body.task = d.task;
  let path = d.path;
  for (const v of d.pathVars ?? []) {
    const val = body[v];
    if (val === undefined || val === null || val === '') {
      throw new OctowayError(`${d.id}: missing required parameter "${v}" (used in the request path).`);
    }
    path = path.replace(`{${v}}`, encodeURIComponent(String(val)));
    delete body[v];
  }
  return { path, body };
}

async function call(http: HttpClient, d: Descriptor, params: Record<string, unknown>, opts?: RequestOptions) {
  const { path, body } = prepare(d, params ?? {});
  if (d.contentType === 'multipart/form-data') {
    return http.request({ method: d.method, path, form: buildForm(body, d.formNames) }, opts);
  }
  return http.request({ method: d.method, path, body }, opts);
}

/** Synchronous capability: one request returns the result directly (sync image generation, TTS, downloads, ...). */
export class SyncCapability<Req, Res = any> {
  constructor(
    private readonly http: HttpClient,
    readonly descriptor: Descriptor,
  ) {}

  run(params: Req, opts?: RequestOptions): Promise<Res> {
    return call(this.http, this.descriptor, params as Record<string, unknown>, opts).then(unwrapEnvelope);
  }
}

/** Asynchronous capability: submit to get a task, then poll for the result. */
export class AsyncCapability<Req> {
  constructor(
    private readonly http: HttpClient,
    readonly descriptor: Descriptor,
  ) {}

  /** Submit only and return a `Task` right away (use `task.wait()` / `task.get()` for the result). */
  async submit(params: Req, opts?: RequestOptions): Promise<Task> {
    const body = await call(this.http, this.descriptor, params as Record<string, unknown>, opts);
    const id = extractTaskId(body);
    if (!id) throw new OctowayError(`${this.descriptor.id}: the response did not contain a task id.`);
    return new Task(id, (tid, o) => this.query(tid, o), body);
  }

  /** Submit and wait for completion (the common case). Throws `TaskFailedError` if the task fails. */
  async run(params: Req, opts?: RequestOptions & WaitOptions): Promise<TaskResult> {
    const task = await this.submit(params, opts);
    return task.wait(opts);
  }

  /** Rebuild a `Task` from its id (for example to keep waiting in another process). */
  task(id: string): Task {
    return new Task(id, (tid, o) => this.query(tid, o));
  }

  private async query(id: string, opts?: RequestOptions): Promise<TaskResult> {
    const q = this.descriptor.queryPath;
    if (!q) throw new OctowayError(`${this.descriptor.id}: this capability has no task query endpoint.`);
    const body = await this.http.request({ method: 'GET', path: q.replace('{id}', encodeURIComponent(id)) }, opts);
    return normalizeResult(id, body);
  }
}
