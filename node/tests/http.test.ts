import { describe, expect, it, vi } from 'vitest';
import {
  APIConnectionError,
  APITimeoutError,
  AuthenticationError,
  BadRequestError,
  InsufficientCreditsError,
  InternalServerError,
  ModelOfflineError,
  NotFoundError,
  Octoway,
  OctowayError,
  PermissionDeniedError,
  RateLimitError,
  VERSION,
} from '../src/index.js';
import { client, json } from './helpers.js';
import pkg from '../package.json' with { type: 'json' };

const err = (status: number, code: string, type = 'invalid_request_error') =>
  json({ error: { message: `msg ${code}`, type, code } }, { status });

describe('client basics', () => {
  it('keeps VERSION in sync with package.json', () => {
    expect(VERSION).toBe(pkg.version);
  });

  it('sends Bearer auth, JSON body and a User-Agent', async () => {
    const { c, calls } = client([json({ id: 'x', choices: [] })]);
    await c.chat.completions.create({ model: 'm', messages: [{ role: 'user', content: 'hi' }] });
    expect(calls[0].url).toBe('https://api.octoway.ai/v1/chat/completions');
    expect(calls[0].headers.authorization).toBe('Bearer sk-test');
    expect(calls[0].headers['content-type']).toBe('application/json');
    expect(calls[0].headers['user-agent']).toMatch(/^octoway-node\//);
    expect(calls[0].body.model).toBe('m');
  });

  it('ignores a trailing /v1 and slash on baseURL', async () => {
    const { c, calls } = client([json({ data: [] })], { baseURL: 'https://gw.example.com/v1/' });
    await c.models.list();
    expect(calls[0].url).toBe('https://gw.example.com/v1/models');
  });

  it('models.list needs no API key and sends none', async () => {
    const { c, calls } = client([json({ object: 'list', data: [] })], { apiKey: undefined });
    const prev = process.env.OCTOWAY_API_KEY;
    delete process.env.OCTOWAY_API_KEY;
    try {
      await c.models.list();
    } finally {
      if (prev) process.env.OCTOWAY_API_KEY = prev;
    }
    expect(calls[0].headers.authorization).toBeUndefined();
  });

  it('fails clearly (before any request) when an authenticated call has no key', async () => {
    const prev = process.env.OCTOWAY_API_KEY;
    delete process.env.OCTOWAY_API_KEY;
    const { c, calls } = client([json({})], { apiKey: undefined });
    try {
      await expect(c.chat.completions.create({ model: 'm', messages: [] })).rejects.toThrow(/Missing API key/);
    } finally {
      if (prev) process.env.OCTOWAY_API_KEY = prev;
    }
    expect(calls).toHaveLength(0);
  });

  it('encodes slashes in model ids correctly', async () => {
    const { c, calls } = client([json({ id: 'anthropic/claude-x' })]);
    await c.models.retrieve('anthropic/claude-x');
    expect(calls[0].url).toBe('https://api.octoway.ai/v1/models/anthropic/claude-x');
  });
});

describe('error mapping', () => {
  const cases: Array<[number, string, any]> = [
    [400, 'invalid_request', BadRequestError],
    [401, 'invalid_api_key', AuthenticationError],
    [402, 'insufficient_quota', InsufficientCreditsError],
    [403, 'model_not_allowed', PermissionDeniedError],
    [404, 'model_not_found', NotFoundError],
  ];
  for (const [status, code, cls] of cases) {
    it(`${status} ${code} -> ${cls.name}`, async () => {
      const { c, calls } = client([err(status, code)]);
      const e = await c.models.list().catch((x) => x);
      expect(e).toBeInstanceOf(cls);
      expect(e.status).toBe(status);
      expect(e.code).toBe(code);
      expect(e.message).toBe(`msg ${code}`);
      expect(calls).toHaveLength(1); // 4xx 不重试
    });
  }

  it('uses the title/detail of a Cloudflare-style problem body as the message', async () => {
    const { c } = client([json({ title: 'Error 502: Bad gateway', detail: 'The origin returned an invalid response.' }, { status: 502 })], {
      maxRetries: 0,
    });
    const e = await c.models.list().catch((x) => x);
    expect(e).toBeInstanceOf(InternalServerError);
    expect(e.message).toBe('Error 502: Bad gateway: The origin returned an invalid response.');
  });

  it('503 model_temporarily_offline -> ModelOfflineError and is NOT retried', async () => {
    const { c, calls } = client([err(503, 'model_temporarily_offline', 'server_error')]);
    await expect(c.models.list()).rejects.toBeInstanceOf(ModelOfflineError);
    expect(calls).toHaveLength(1);
  });

  it('turns a {code,msg} envelope failure on HTTP 200 into an APIError', async () => {
    const { c } = client([json({ code: 500, msg: 'model no longer supported', data: null })]);
    const e = await c.tasks.submit('kling', { prompt: 'x' }).catch((x) => x);
    expect(e).toBeInstanceOf(InternalServerError);
    expect(e.status).toBe(500);
    expect(e.message).toBe('model no longer supported');
  });
});

describe('retries', () => {
  it('retries 429 on a POST (nothing was processed) and honors success afterwards', async () => {
    vi.useFakeTimers();
    const { c, calls } = client([
      json({ error: { message: 'slow down', code: 'rate_limited' } }, { status: 429, headers: { 'retry-after': '1' } }),
      json({ id: 'ok', choices: [] }),
    ]);
    const p = c.chat.completions.create({ model: 'm', messages: [] });
    await vi.advanceTimersByTimeAsync(1500);
    await expect(p).resolves.toMatchObject({ id: 'ok' });
    expect(calls).toHaveLength(2);
    vi.useRealTimers();
  });

  it('gives up after maxRetries and surfaces RateLimitError with retryAfter', async () => {
    vi.useFakeTimers();
    const { c, calls } = client([json({ error: { message: 'x' } }, { status: 429, headers: { 'retry-after': '2' } })], {
      maxRetries: 1,
    });
    const p = c.chat.completions.create({ model: 'm', messages: [] }).catch((e) => e);
    await vi.advanceTimersByTimeAsync(5000);
    const e = await p;
    expect(e).toBeInstanceOf(RateLimitError);
    expect((e as RateLimitError).retryAfter).toBe(2);
    expect(calls).toHaveLength(2);
    vi.useRealTimers();
  });

  it('does NOT retry a POST on 5xx — the task or charge may already exist', async () => {
    const { c, calls } = client([err(502, 'bad_gateway', 'server_error'), json({ code: 200, data: 't1' })]);
    await expect(c.tasks.submit('kling', { prompt: 'x' })).rejects.toBeInstanceOf(InternalServerError);
    expect(calls).toHaveLength(1);
  });

  it('DOES retry a GET on 5xx', async () => {
    vi.useFakeTimers();
    const { c, calls } = client([err(500, 'boom', 'server_error'), json({ object: 'list', data: [] })]);
    const p = c.models.list();
    await vi.advanceTimersByTimeAsync(2000);
    await expect(p).resolves.toMatchObject({ object: 'list' });
    expect(calls).toHaveLength(2);
    vi.useRealTimers();
  });

  it('does NOT retry a POST after a connection error', async () => {
    let n = 0;
    const { c } = client([
      () => {
        n++;
        throw new TypeError('fetch failed');
      },
    ]);
    await expect(c.tasks.submit('kling', {})).rejects.toBeInstanceOf(APIConnectionError);
    expect(n).toBe(1);
  });

  it('times out with APITimeoutError', async () => {
    const hang = (call: any) => new Promise<Response>(() => undefined);
    const f = ((_: any, init: any) =>
      new Promise((_res, rej) => init.signal.addEventListener('abort', () => rej(new DOMException('x', 'AbortError'))))) as any;
    const c = new Octoway({ apiKey: 'k', fetch: f, timeout: 20, maxRetries: 0 });
    void hang;
    await expect(c.tasks.get('kling', 'id')).rejects.toBeInstanceOf(APITimeoutError);
  });

  it('refuses to run in a browser without dangerouslyAllowBrowser', () => {
    (globalThis as any).window = {};
    (globalThis as any).document = {};
    try {
      expect(() => new Octoway({ apiKey: 'k', fetch: (() => undefined) as any })).toThrow(OctowayError);
      expect(() => new Octoway({ apiKey: 'k', fetch: (() => undefined) as any, dangerouslyAllowBrowser: true })).not.toThrow();
    } finally {
      delete (globalThis as any).window;
      delete (globalThis as any).document;
    }
  });
});
