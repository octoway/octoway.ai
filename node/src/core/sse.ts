import { OctowayError, makeAPIError, readErrorBody } from './errors.js';

/**
 * A streaming response: `for await (const chunk of stream)`.
 * Breaking out early cancels the underlying request; you can also call `stream.abort()`.
 * Each `data:` line of the chat protocols (OpenAI / Anthropic) is parsed as JSON and yielded; `data: [DONE]` ends it.
 */
export class Stream<T> implements AsyncIterable<T> {
  private consumed = false;

  constructor(private readonly response: Response) {}

  abort(): void {
    void this.response.body?.cancel().catch(() => undefined);
  }

  async *[Symbol.asyncIterator](): AsyncIterator<T> {
    if (this.consumed) throw new OctowayError('Cannot iterate a Stream twice; create a new request.');
    this.consumed = true;
    const body = this.response.body;
    if (!body) return;
    const reader = body.getReader();
    try {
      for await (const ev of parseSSE(reader)) {
        if (ev.data === '[DONE]') return;
        let json: any;
        try {
          json = JSON.parse(ev.data);
        } catch (e) {
          throw new OctowayError(`Could not parse stream event: ${ev.data.slice(0, 200)}`, { cause: e });
        }
        // errors inside the stream: OpenAI sends data:{error:{...}}, Anthropic sends `event: error`
        if (ev.event === 'error' || (json && typeof json === 'object' && json.error && !json.choices)) {
          const info = readErrorBody(json);
          throw makeAPIError({
            status: this.response.status,
            message: info.message ?? 'Stream error',
            code: info.code,
            type: info.type,
            body: json,
          });
        }
        yield json as T;
      }
    } finally {
      reader.releaseLock?.();
      void body.cancel().catch(() => undefined);
    }
  }
}

export interface SSEEvent {
  event?: string;
  data: string;
}

/** Parse Server-Sent Events one event at a time (handles \n and \r\n, joins multi-line data with \n, skips comments). */
export async function* parseSSE(reader: ReadableStreamDefaultReader<Uint8Array>): AsyncGenerator<SSEEvent> {
  const decoder = new TextDecoder();
  let buf = '';
  let event: string | undefined;
  let data: string[] = [];

  const flush = (): SSEEvent | undefined => {
    if (!data.length) {
      event = undefined;
      return undefined;
    }
    const out = { event, data: data.join('\n') };
    event = undefined;
    data = [];
    return out;
  };

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    buf += decoder.decode(value, { stream: true });
    let nl: number;
    while ((nl = buf.search(/\r\n|\n|\r/)) >= 0) {
      const sep = buf.startsWith('\r\n', nl) ? 2 : 1;
      const line = buf.slice(0, nl);
      buf = buf.slice(nl + sep);
      if (line === '') {
        const ev = flush();
        if (ev) yield ev;
      } else if (line.startsWith(':')) {
        // comment / keep-alive
      } else {
        const i = line.indexOf(':');
        const field = i < 0 ? line : line.slice(0, i);
        let val = i < 0 ? '' : line.slice(i + 1);
        if (val.startsWith(' ')) val = val.slice(1);
        if (field === 'event') event = val;
        else if (field === 'data') data.push(val);
      }
    }
  }
  buf += decoder.decode();
  if (buf.startsWith('data:')) data.push(buf.slice(5).replace(/^ /, ''));
  const last = flush();
  if (last) yield last;
}
