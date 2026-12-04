# Getting started

Octoway is one API gateway for chat, image, video, music, speech and media-processing models. These SDKs wrap it for Node.js, Python and Java. All three have the same shape: a client, resources for the chat protocols, and one method per documented model capability.

> **Status:** pre-release. The package names (`octoway` on npm and PyPI, `ai.octoway:octoway-sdk` on Maven) are reserved placeholders until the first release. Until then install from source as shown below.

## 1. Get an API key

Create a key in the [Octoway console](https://octoway.ai) and put it in the environment:

```bash
export OCTOWAY_API_KEY=sk-...
```

Every SDK also accepts the key explicitly. `OCTOWAY_BASE_URL` (default `https://api.octoway.ai`) overrides the server; a trailing `/v1` is ignored.

## 2. Install

| Language | From source | Requires |
| --- | --- | --- |
| Node.js | `cd node && npm install && npm run build` | Node 18+ |
| Python | `pip install ./python` | Python 3.9+ |
| Java | `cd java && mvn install` | Java 8+ |

## 3. First call: chat

**Node.js**

```ts
import { Octoway } from 'octoway';

const client = new Octoway();
const res = await client.chat.completions.create({
  model: 'claude-sonnet-5',
  messages: [{ role: 'user', content: 'Say hello in one sentence.' }],
});
console.log(res.choices[0].message.content);
```

**Python**

```python
from octoway import Octoway

client = Octoway()
res = client.chat.completions.create(
    model="claude-sonnet-5",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
)
print(res["choices"][0]["message"]["content"])
```

**Java**

```java
try (Octoway client = Octoway.create()) {
    JsonNode res = client.chat().completions().create(Params.of(
            "model", "claude-sonnet-5",
            "messages", Arrays.asList(Params.of("role", "user", "content", "Say hello in one sentence."))));
    System.out.println(res.get("choices").get(0).get("message").get("content").asText());
}
```

Chat is available over three protocols: OpenAI chat completions (`client.chat.completions`), Anthropic messages (`client.messages`) and OpenAI responses (`client.responses`). Any chat model works on any protocol. List models with `client.models.list()`; that call needs no key.

## 4. Second call: generate a video

Media generation is asynchronous: you submit a job, then poll until it finishes. `run` does both.

**Node.js**

```ts
const result = await client.video.kling.textToVideo.run({
  model: 'kling-2.6',
  prompt: 'A paper boat drifting down a rainy street, cinematic',
});
console.log(result.resultUrl);
```

**Python**

```python
result = client.video.kling.text_to_video.run(
    model="kling-2.6",
    prompt="A paper boat drifting down a rainy street, cinematic",
)
print(result.result_url)
```

**Java**

```java
TaskResult result = client.video().kling().textToVideo().run(
        VideoApi.KlingTextToVideo.Request.builder()
                .model("kling-2.6")
                .prompt("A paper boat drifting down a rainy street, cinematic")
                .build());
System.out.println(result.getResultUrl());
```

Read [Tasks](tasks.md) to understand waiting, timeouts and what happens when a task fails.

## Naming across languages

The same capability has the same name everywhere; only the case style differs.

| Node.js | Python | Java |
| --- | --- | --- |
| `client.video.kling.textToVideo.run({...})` | `client.video.kling.text_to_video.run(...)` | `client.video().kling().textToVideo().run(request)` |
| request parameters keep the API's own names (`negativePrompt`, `imageUrls`) | same | same, as builder methods |

Every capability and its parameters are listed in the [reference](reference/). The [errors](errors.md) page lists what can go wrong.

## Not covered yet

If a model has no generated method, use the generic task API (`client.tasks.submit(model, body)`), which works for every model on the `/api/octoway/generator/{model}` endpoint.
