# Octoway for Python

Official Python SDK for the [Octoway](https://octoway.ai) API gateway — chat, image, video, music, speech and media-processing models behind one API key.

- **One client, every modality.** Chat (OpenAI and Anthropic protocols), image, video, music, speech recognition, text-to-speech and FFmpeg processing.
- **Async jobs made simple.** Submit, poll and get the result with one call; failures and timeouts are typed exceptions.
- **Typed.** Every documented model parameter is a keyword argument with a type and a docstring, generated from the same spec as the [API docs](https://octoway.ai/docs).
- **Blocking and asyncio.** `Octoway` and `AsyncOctoway` have the same surface.
- **One dependency:** [`httpx`](https://www.python-httpx.org/). Python 3.9+.

## Install

```bash
pip install octoway
```

Create an API key in the [console](https://octoway.ai) and expose it as `OCTOWAY_API_KEY` (or pass `api_key=`).

## Quick start

```python
from octoway import Octoway

client = Octoway()  # reads OCTOWAY_API_KEY

res = client.chat.completions.create(
    model="claude-sonnet-5",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(res["choices"][0]["message"]["content"])
```

Browse available models with `client.models.list()` (public, no key needed) or on the [models page](https://octoway.ai/models).

## Chat

```python
# Streaming
with client.chat.completions.create(
    model="claude-sonnet-5",
    messages=[{"role": "user", "content": "Count to five."}],
    stream=True,
) as stream:
    for chunk in stream:
        print(chunk["choices"][0]["delta"].get("content") or "", end="")

# Anthropic protocol — works with any chat model
msg = client.messages.create(
    model="claude-sonnet-5",
    max_tokens=256,
    messages=[{"role": "user", "content": "Hi"}],
)

# OpenAI Responses protocol
r = client.responses.create(model="claude-sonnet-5", input="Hi")
```

Responses are plain `dict`s (typed with loose `TypedDict`s), so any field the gateway returns is available.

## Image, video, music, speech and media

Every capability documented on [octoway.ai/docs](https://octoway.ai/docs) is a method at `client.<category>.<model>.<capability>`. Parameter names are exactly the ones in the docs and in the HTTP API (for example `firstFrameUrl`), so docs, curl examples and code line up.

```python
# Asynchronous: submit + wait for the result
video = client.video.kling.text_to_video.run(
    model="kling-2.6",
    prompt="A paper boat drifting down a rainy street, cinematic",
)
print(video.result_url)

# Or keep control of the task
task = client.video.kling.text_to_video.submit(model="kling-2.6", prompt="…")
result = task.wait(on_update=lambda r: print(r.status, r.progress))

# Continue later, even in another process
same = client.video.kling.text_to_video.task(task.id)
print(same.get().status)

# Synchronous: the result comes back in one request
img = client.image.gpt_image.sync_call.run(model="gpt-image-2", prompt="A red fox")

# Uploads (multipart): bytes, paths, open binary files or (filename, bytes)
client.image.gpt_image.sync_call_edits.run(
    prompt="Add a small hat",
    image=["fox.png", ("second.png", open("second.png", "rb").read())],
)

# Media processing
out = client.ffmpeg.compress.run(inputUrl="https://…/in.mp4")
```

Anything the docs do not list can still be sent as an extra keyword argument. For a model that has no generated method yet, use the generic task API:

```python
task = client.tasks.submit("some-new-model", {"prompt": "…"})
result = task.wait()
```

### Task results

`wait()` and `run()` return a `TaskResult`:

| Field | Meaning |
| --- | --- |
| `status` | `pending` · `running` · `succeeded` · `failed` (the channels' own words are normalized) |
| `result_url` / `result_urls` | First / all result URLs |
| `progress` | Whatever the channel reports, if anything. Use `status` to decide whether a task is done |
| `raw` | The complete server response (Suno clips, FFmpeg probe data, …) |

`wait(poll_interval=3, max_poll_interval=15, timeout=1800, on_update=None)` polls with a gentle back-off. `run()` takes the same options as `poll_interval`, `max_poll_interval`, `wait_timeout`, `on_update`. A timeout does **not** cancel the task; you can keep querying it.

## asyncio

```python
import asyncio
from octoway import AsyncOctoway

async def main():
    async with AsyncOctoway() as client:
        video = await client.video.kling.text_to_video.run(model="kling-2.6", prompt="A paper boat")
        print(video.result_url)

        stream = await client.chat.completions.create(model="claude-sonnet-5", messages=[...], stream=True)
        async for chunk in stream:
            ...

asyncio.run(main())
```

## Errors

All exceptions derive from `octoway.OctowayError`.

| Class | When |
| --- | --- |
| `AuthenticationError` | 401 — missing or invalid API key |
| `InsufficientCreditsError` | 402 — not enough credits |
| `PermissionDeniedError` | 403 — this key may not use the model |
| `NotFoundError` | 404 — unknown or permanently retired model |
| `RateLimitError` | 429 — has `retry_after` (seconds) |
| `ModelOfflineError` | 503 `model_temporarily_offline` — nothing is charged, retry later |
| `BadRequestError`, `InternalServerError`, `APIError` | other API errors (`status`, `code`, `type`, `body`, `request_id`) |
| `APIConnectionError`, `APITimeoutError` | network failure / request timeout |
| `TaskFailedError`, `TaskTimeoutError` | an async task failed (it is refunded automatically) / `wait()` ran out of time |

```python
from octoway import InsufficientCreditsError, TaskFailedError

try:
    client.video.kling.text_to_video.run(model="kling-2.6", prompt="…")
except InsufficientCreditsError:
    print("Top up your credits.")
except TaskFailedError as e:
    print(f"Task {e.task_id} failed: {e}")
```

## Retries and timeouts

`max_retries` (default 2) and `timeout` (default 600 s) can be set on the client; `request_options={"timeout": 30, "max_retries": 0}` overrides them per call.

- **GET requests** (queries, `models.list`) are retried on network errors, 408, 429 and 5xx.
- **POST requests that create work** (chat, submitting a task, generating an image) are retried **only on 429**. After a timeout, a dropped connection or a 5xx the request may already have been processed and charged, so the SDK never re-sends it for you. If you need at-least-once semantics, retry in your own code.
- `ModelOfflineError` (503) is never retried.

## Configuration

```python
client = Octoway(
    api_key="…",                       # default: OCTOWAY_API_KEY
    base_url="https://api.octoway.ai",  # default; also OCTOWAY_BASE_URL. A trailing /v1 is ignored
    timeout=600,
    max_retries=2,
    http_client=httpx.Client(proxy="http://localhost:8080"),
)
```

## Use the official OpenAI or Anthropic SDK instead

Octoway speaks both protocols, so their SDKs work by changing the base URL:

```python
from openai import OpenAI
client = OpenAI(api_key=os.environ["OCTOWAY_API_KEY"], base_url="https://api.octoway.ai/v1")
```

This SDK adds what those do not cover: image / video / music / speech / FFmpeg jobs, task polling and typed exceptions for the gateway.

## Development

The file `src/octoway/_generated.py` is generated from [`spec/openapi.json`](../spec/openapi.json). Regenerate it with `node ../scripts/gen/index.mjs python`; do not edit it by hand.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
pytest
mypy
```

## License

Not yet decided — see the repository root.
