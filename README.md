# Octoway SDKs

Official SDKs for the [Octoway](https://octoway.ai) API gateway: chat, image, video, music, speech and media-processing models behind one API key.

| Language | Directory | Requires | Concurrency |
| --- | --- | --- | --- |
| Node.js / TypeScript | [`node/`](node/) | Node 18+ | promises |
| Python | [`python/`](python/) | Python 3.9+ | blocking and `asyncio` |
| Java | [`java/`](java/) | Java 8+ | blocking, thread-safe |

> **Status: pre-release (0.1.0).** The packages are not published yet. The names `octoway` (npm, PyPI) and `ai.octoway:octoway-sdk` (Maven) are placeholders. See each directory's README for installing from source.

## What you get

- **Chat** over three protocols (OpenAI chat completions, Anthropic messages, OpenAI responses), with streaming.
- **129 model capabilities** for image, video, music, speech recognition, text to speech and FFmpeg, each a typed method with every documented parameter.
- **Async jobs in one call.** `run` submits a job and waits for the result; `submit` gives you a task you can resume later. Failures and timeouts are typed errors.
- **Safe retries.** Requests that create paid work are never re-sent after a timeout or a server error; only rate-limit rejections are retried.

## A taste

```python
from octoway import Octoway

client = Octoway()  # reads OCTOWAY_API_KEY
video = client.video.kling.text_to_video.run(model="kling-2.6", prompt="A paper boat on a rainy street")
print(video.result_url)
```

```ts
const video = await client.video.kling.textToVideo.run({ model: 'kling-2.6', prompt: 'A paper boat on a rainy street' });
console.log(video.resultUrl);
```

```java
TaskResult video = client.video().kling().textToVideo().run(
        VideoApi.KlingTextToVideo.Request.builder().model("kling-2.6").prompt("A paper boat on a rainy street").build());
```

## Documentation

- [Getting started](docs/getting-started.md)
- [Tasks](docs/tasks.md): how asynchronous jobs, waiting and retries work
- [Errors](docs/errors.md)
- [Substation](docs/substation/README.md) (pre-release): run your own branded API and billing site on Octoway. [Deployment](docs/substation/deployment.md), [operations](docs/substation/operations.md), [troubleshooting](docs/substation/troubleshooting.md)
- [Reference](docs/reference/): every capability and parameter ([image](docs/reference/image.md), [video](docs/reference/video.md), [music](docs/reference/music.md), [speech recognition](docs/reference/asr.md), [text to speech](docs/reference/tts.md), [FFmpeg](docs/reference/ffmpeg.md))
- [Examples](examples/)
- For AI assistants: [`llms.txt`](llms.txt) and [`llms-full.txt`](llms-full.txt)

API documentation for the gateway itself: <https://octoway.ai/docs>.

## How this repository is built

One machine-readable spec, [`spec/openapi.json`](spec/openapi.json), is exported from the same configuration that renders the public API docs. The method tables and request types in all three SDKs, and the reference pages in [`docs/`](docs/), are generated from it. The HTTP runtimes (auth, retries, errors, streaming, task polling) are written by hand once per language, with the same behavior and the same tests. See [`AGENTS.md`](AGENTS.md) for the layout and the commands.

## License

[MIT](LICENSE).
