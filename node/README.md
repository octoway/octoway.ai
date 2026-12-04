# Octoway for Node.js

Official Node.js / TypeScript SDK for the [Octoway](https://octoway.ai) API gateway — chat, image, video, music, speech and media-processing models behind one API key.

- **One client, every modality.** Chat (OpenAI and Anthropic protocols), image, video, music, speech recognition, text-to-speech and FFmpeg processing.
- **Async jobs made simple.** Submit, poll and get the result with one call; failures and timeouts are typed errors.
- **Typed.** Request types for every documented model parameter, generated from the same spec as the [API docs](https://octoway.ai/docs).
- **No runtime dependencies.** Uses the built-in `fetch` (Node 18+).

## Install

```bash
npm install octoway
```

Create an API key in the [console](https://octoway.ai) and expose it as `OCTOWAY_API_KEY` (or pass `apiKey` to the client).

## Quick start

```ts
import { Octoway } from 'octoway';

const client = new Octoway(); // reads OCTOWAY_API_KEY

const res = await client.chat.completions.create({
  model: 'claude-sonnet-5',
  messages: [{ role: 'user', content: 'Say hello in one sentence.' }],
});
console.log(res.choices[0].message.content);
```

Browse available models with `client.models.list()` (public, no key needed) or on the [models page](https://octoway.ai/models).

## Chat

```ts
// Streaming
const stream = await client.chat.completions.create({
  model: 'claude-sonnet-5',
  messages: [{ role: 'user', content: 'Count to five.' }],
  stream: true,
});
for await (const chunk of stream) process.stdout.write(chunk.choices[0]?.delta?.content ?? '');

// Anthropic protocol — works with any chat model
const msg = await client.messages.create({
  model: 'claude-sonnet-5',
  max_tokens: 256,
  messages: [{ role: 'user', content: 'Hi' }],
});

// OpenAI Responses protocol
const r = await client.responses.create({ model: 'claude-sonnet-5', input: 'Hi' });
```

## Image, video, music, speech and media

Every capability documented on [octoway.ai/docs](https://octoway.ai/docs) is a method at `client.<category>.<model>.<capability>`:

```ts
// Asynchronous: submit + wait for the result
const video = await client.video.kling.textToVideo.run({
  model: 'kling-2.6',
  prompt: 'A paper boat drifting down a rainy street, cinematic',
});
console.log(video.resultUrl);

// Or keep control of the task
const task = await client.video.kling.textToVideo.submit({ model: 'kling-2.6', prompt: '…' });
const result = await task.wait({ onUpdate: (r) => console.log(r.status, r.progress) });

// Continue later, even in another process
const same = client.video.kling.textToVideo.task(task.id);
console.log((await same.get()).status);

// Synchronous: the result comes back in one request
const img = await client.image.gptImage.syncCall.run({ model: 'gpt-image-2', prompt: 'A red fox' });

// Uploads (multipart): pass Blobs, File objects or bytes
import { readFile } from 'node:fs/promises';
await client.image.gptImage.syncCallEdits.run({
  prompt: 'Add a small hat',
  image: [{ data: await readFile('fox.png'), filename: 'fox.png' }],
});

// Media processing
const out = await client.ffmpeg.compress.run({ inputUrl: 'https://…/in.mp4' });
```

The editor autocompletes every model, capability and parameter. For a model that has no generated method yet, use the generic task API:

```ts
const task = await client.tasks.submit('some-new-model', { prompt: '…' });
const result = await task.wait();
```

### Task results

`wait()` and `run()` resolve with a `TaskResult`:

| Field | Meaning |
| --- | --- |
| `status` | `pending` · `running` · `succeeded` · `failed` (the channels' own words are normalized) |
| `resultUrl` / `resultUrls` | First / all result URLs |
| `progress` | Whatever the channel reports, if anything. Use `status` to decide whether a task is done |
| `raw` | The complete server response (Suno clips, FFmpeg probe data, …) |

`wait({ pollInterval, maxPollInterval, timeout, signal, onUpdate })` polls with a gentle back-off (3 s → 15 s) and gives up after 30 minutes by default. A timeout does **not** cancel the task; you can keep querying it.

## Errors

All errors extend `OctowayError`.

| Class | When |
| --- | --- |
| `AuthenticationError` | 401 — missing or invalid API key |
| `InsufficientCreditsError` | 402 — not enough credits |
| `PermissionDeniedError` | 403 — this key may not use the model |
| `NotFoundError` | 404 — unknown or permanently retired model |
| `RateLimitError` | 429 — has `retryAfter` (seconds) |
| `ModelOfflineError` | 503 `model_temporarily_offline` — nothing is charged, retry later |
| `BadRequestError`, `InternalServerError`, `APIError` | other API errors (`status`, `code`, `type`, `body`, `requestId`) |
| `APIConnectionError`, `APITimeoutError` | network failure / request timeout |
| `TaskFailedError`, `TaskTimeoutError` | an async task failed (it is refunded automatically) / `wait()` ran out of time |

```ts
import { InsufficientCreditsError, TaskFailedError } from 'octoway';

try {
  await client.video.kling.textToVideo.run({ model: 'kling-2.6', prompt: '…' });
} catch (e) {
  if (e instanceof InsufficientCreditsError) console.log('Top up your credits.');
  else if (e instanceof TaskFailedError) console.log(`Task ${e.taskId} failed: ${e.message}`);
  else throw e;
}
```

## Retries and timeouts

`maxRetries` (default 2) and `timeout` (default 10 minutes) can be set on the client and overridden per call.

- **GET requests** (queries, `models.list`) are retried on network errors, 408, 429 and 5xx.
- **POST requests that create work** (chat, submitting a task, generating an image) are retried **only on 429**. After a timeout, a dropped connection or a 5xx the request may already have been processed and charged, so the SDK never re-sends it for you. If you need at-least-once semantics, retry in your own code.
- `ModelOfflineError` (503) is never retried.

## Configuration

```ts
const client = new Octoway({
  apiKey: '…',                 // default: process.env.OCTOWAY_API_KEY
  baseURL: 'https://api.octoway.ai', // default; also OCTOWAY_BASE_URL. A trailing /v1 is ignored
  timeout: 600_000,
  maxRetries: 2,
  fetch: customFetch,          // proxies, tests
});
```

The SDK refuses to run in a browser unless you pass `dangerouslyAllowBrowser: true`: an API key shipped to a browser is visible to every visitor. Call Octoway from your server.

## Use the official OpenAI or Anthropic SDK instead

Octoway speaks both protocols, so their SDKs work by changing the base URL:

```ts
import OpenAI from 'openai';
const openai = new OpenAI({ apiKey: process.env.OCTOWAY_API_KEY, baseURL: 'https://api.octoway.ai/v1' });
```

This SDK adds what those do not cover: image / video / music / speech / FFmpeg jobs, task polling and typed errors for the gateway.

## Requirements

Node.js 18 or newer. ESM and CommonJS are both supported.

## Development

The files under `src/generated/` are generated from [`spec/openapi.json`](../spec/openapi.json). Regenerate them with `npm run generate`; do not edit them by hand.

```bash
npm install
npm run generate
npm run typecheck
npm test
npm run build
```

## License

Not yet decided — see the repository root.
