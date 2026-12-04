import { Octoway, type ClientOptions } from '../src/index.js';

export interface Call {
  url: string;
  method: string;
  headers: Record<string, string>;
  body: any;
  form?: FormData;
}

export type Reply = Response | ((call: Call) => Response | Promise<Response>);

export const json = (body: unknown, init: ResponseInit = {}): Response =>
  new Response(JSON.stringify(body), { status: 200, headers: { 'content-type': 'application/json' }, ...init });

export const sse = (chunks: string[], init: ResponseInit = {}): Response => {
  const enc = new TextEncoder();
  return new Response(
    new ReadableStream({
      start(c) {
        for (const s of chunks) c.enqueue(enc.encode(s));
        c.close();
      },
    }),
    { status: 200, headers: { 'content-type': 'text/event-stream' }, ...init },
  );
};

/** 按顺序回放 replies 的假 fetch；记录每次调用。 */
export function mockFetch(replies: Reply[]) {
  const calls: Call[] = [];
  let i = 0;
  const fn = (async (input: any, init: any = {}) => {
    const headers = Object.fromEntries(Object.entries(init.headers ?? {}).map(([k, v]) => [k.toLowerCase(), String(v)]));
    const isForm = init.body instanceof FormData;
    const call: Call = {
      url: String(input),
      method: init.method ?? 'GET',
      headers,
      body: !isForm && typeof init.body === 'string' ? JSON.parse(init.body) : undefined,
      form: isForm ? init.body : undefined,
    };
    calls.push(call);
    const r = replies[Math.min(i++, replies.length - 1)];
    if (init.signal?.aborted) throw init.signal.reason ?? new DOMException('Aborted', 'AbortError');
    return typeof r === 'function' ? r(call) : r.clone();
  }) as unknown as typeof fetch;
  return { fetch: fn, calls };
}

export function client(replies: Reply[], opts: ClientOptions = {}) {
  const m = mockFetch(replies);
  const c = new Octoway({ apiKey: 'sk-test', fetch: m.fetch, maxRetries: 2, ...opts });
  return { c, calls: m.calls };
}
