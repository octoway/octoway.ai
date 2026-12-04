import { describe, expect, it } from 'vitest';
import { APIError } from '../src/index.js';
import { client, sse } from './helpers.js';

const frame = (o: unknown) => `data: ${JSON.stringify(o)}\n\n`;

describe('streaming', () => {
  it('yields OpenAI chunks until [DONE] and sends Accept: text/event-stream', async () => {
    const { c, calls } = client([
      sse([
        frame({ id: '1', object: 'chat.completion.chunk', choices: [{ index: 0, delta: { content: 'Hel' }, finish_reason: null }] }),
        frame({ id: '1', object: 'chat.completion.chunk', choices: [{ index: 0, delta: { content: 'lo' }, finish_reason: null }] }),
        'data: [DONE]\n\n',
      ]),
    ]);
    const stream = await c.chat.completions.create({ model: 'm', messages: [], stream: true });
    let text = '';
    for await (const ch of stream) text += ch.choices[0].delta.content ?? '';
    expect(text).toBe('Hello');
    expect(calls[0].headers.accept).toBe('text/event-stream');
    expect(calls[0].body.stream).toBe(true);
  });

  it('copes with events split across network chunks, CRLF line endings and comments', async () => {
    const whole = `: keep-alive\r\n\r\n${frame({ n: 1 })}`.replace(/\n/g, '\r\n') + frame({ n: 2 }) + 'data: [DONE]\n\n';
    const parts = [whole.slice(0, 17), whole.slice(17, 40), whole.slice(40)];
    const { c } = client([sse(parts)]);
    const out: any[] = [];
    for await (const ev of await c.messages.create({ model: 'm', max_tokens: 5, messages: [], stream: true })) out.push(ev);
    expect(out).toEqual([{ n: 1 }, { n: 2 }]);
  });

  it('joins multi-line data fields', async () => {
    const { c } = client([sse(['data: {"a":\ndata: 1}\n\n', 'data: [DONE]\n\n'])]);
    const out: any[] = [];
    for await (const ev of await c.responses.create({ model: 'm', stream: true })) out.push(ev);
    expect(out).toEqual([{ a: 1 }]);
  });

  it('throws an APIError for an Anthropic `event: error`', async () => {
    const { c } = client([
      sse([`event: error\ndata: ${JSON.stringify({ type: 'error', error: { type: 'overloaded_error', message: 'busy' } })}\n\n`]),
    ]);
    const s = await c.messages.create({ model: 'm', max_tokens: 5, messages: [], stream: true });
    await expect(
      (async () => {
        for await (const _ of s) void _;
      })(),
    ).rejects.toBeInstanceOf(APIError);
  });

  it('cannot be iterated twice', async () => {
    const { c } = client([sse(['data: [DONE]\n\n'])]);
    const s = await c.chat.completions.create({ model: 'm', messages: [], stream: true });
    for await (const _ of s) void _;
    await expect(
      (async () => {
        for await (const _ of s) void _;
      })(),
    ).rejects.toThrow(/twice/);
  });
});
