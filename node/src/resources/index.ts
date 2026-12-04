import type { HttpClient, RequestOptions } from '../core/http.js';
import { Stream } from '../core/sse.js';
import { Task, extractTaskId, normalizeResult, type TaskResult } from '../core/task.js';
import { OctowayError } from '../core/errors.js';
import type {
  ChatCompletion,
  ChatCompletionChunk,
  ChatCompletionCreateParams,
  Message,
  MessageCreateParams,
  MessageStreamEvent,
  ModelInfo,
  ModelList,
  ResponseCreateParams,
} from './types.js';

const SSE: Record<string, string> = { Accept: 'text/event-stream' };
const streamOpts = (opts?: RequestOptions): RequestOptions => ({ ...opts, headers: { ...SSE, ...opts?.headers } });

/** POST a JSON body and return either the parsed object or a Stream, depending on `stream`. */
async function createMaybeStream<P extends { stream?: boolean }, R, C>(
  http: HttpClient,
  path: string,
  params: P,
  opts?: RequestOptions,
): Promise<R | Stream<C>> {
  if (params.stream) {
    const res = await http.request<Response>({ method: 'POST', path, body: params, stream: true }, streamOpts(opts));
    return new Stream<C>(res);
  }
  return http.request<R>({ method: 'POST', path, body: params }, opts);
}

export class Completions {
  constructor(private readonly http: HttpClient) {}
  create(params: ChatCompletionCreateParams & { stream: true }, opts?: RequestOptions): Promise<Stream<ChatCompletionChunk>>;
  create(params: ChatCompletionCreateParams & { stream?: false }, opts?: RequestOptions): Promise<ChatCompletion>;
  create(params: ChatCompletionCreateParams, opts?: RequestOptions): Promise<ChatCompletion | Stream<ChatCompletionChunk>>;
  create(params: ChatCompletionCreateParams, opts?: RequestOptions) {
    return createMaybeStream<ChatCompletionCreateParams, ChatCompletion, ChatCompletionChunk>(
      this.http,
      '/v1/chat/completions',
      params,
      opts,
    );
  }
}

/** `POST /v1/chat/completions` (OpenAI protocol). */
export class Chat {
  readonly completions: Completions;
  constructor(http: HttpClient) {
    this.completions = new Completions(http);
  }
}

/** `POST /v1/messages` (Anthropic protocol). Works with any chat model; non-Claude models are converted by the gateway. */
export class Messages {
  constructor(private readonly http: HttpClient) {}
  create(params: MessageCreateParams & { stream: true }, opts?: RequestOptions): Promise<Stream<MessageStreamEvent>>;
  create(params: MessageCreateParams & { stream?: false }, opts?: RequestOptions): Promise<Message>;
  create(params: MessageCreateParams, opts?: RequestOptions): Promise<Message | Stream<MessageStreamEvent>>;
  create(params: MessageCreateParams, opts?: RequestOptions) {
    return createMaybeStream<MessageCreateParams, Message, MessageStreamEvent>(this.http, '/v1/messages', params, opts);
  }
}

/** `POST /v1/responses` (OpenAI Responses protocol). */
export class Responses {
  constructor(private readonly http: HttpClient) {}
  create(params: ResponseCreateParams & { stream: true }, opts?: RequestOptions): Promise<Stream<Record<string, unknown>>>;
  create(params: ResponseCreateParams & { stream?: false }, opts?: RequestOptions): Promise<Record<string, any>>;
  create(params: ResponseCreateParams, opts?: RequestOptions) {
    return createMaybeStream<ResponseCreateParams, Record<string, any>, Record<string, unknown>>(
      this.http,
      '/v1/responses',
      params,
      opts,
    );
  }
}

/** Model catalog (public, no API key needed). */
export class Models {
  constructor(private readonly http: HttpClient) {}

  list(opts?: RequestOptions): Promise<ModelList> {
    return this.http.request<ModelList>({ method: 'GET', path: '/v1/models', noAuth: true }, opts);
  }

  /** The id may contain a slash (for example `anthropic/claude-x`). */
  retrieve(id: string, opts?: RequestOptions): Promise<ModelInfo> {
    const p = id.split('/').map(encodeURIComponent).join('/');
    return this.http.request<ModelInfo>({ method: 'GET', path: `/v1/models/${p}`, noAuth: true }, opts);
  }
}

/**
 * Generic async task API: `/api/octoway/generator/{model}` + `/api/octoway/info/{model}`.
 * Prefer the typed methods such as `client.video.kling.imageToVideo`; this is the fallback for new models
 * that have no generated method yet.
 */
export class Tasks {
  constructor(private readonly http: HttpClient) {}

  async submit(model: string, body: Record<string, unknown>, opts?: RequestOptions): Promise<Task> {
    const res = await this.http.request({ method: 'POST', path: `/api/octoway/generator/${encodeURIComponent(model)}`, body }, opts);
    const id = extractTaskId(res);
    if (!id) throw new OctowayError('The response did not contain a task id.');
    return new Task(id, (tid, o) => this.get(model, tid, o), res);
  }

  async get(model: string, id: string, opts?: RequestOptions): Promise<TaskResult> {
    const res = await this.http.request(
      { method: 'GET', path: `/api/octoway/info/${encodeURIComponent(model)}`, query: { id } },
      opts,
    );
    return normalizeResult(id, res);
  }

  /** Rebuild a `Task` from an existing task id. */
  task(model: string, id: string): Task {
    return new Task(id, (tid, o) => this.get(model, tid, o));
  }
}
