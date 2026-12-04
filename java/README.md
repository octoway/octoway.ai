# Octoway for Java

Java SDK for the [Octoway](https://octoway.ai) API gateway: chat, image, video, music, speech and media-processing models behind one API key.

- **Java 8 and newer.** Two dependencies: OkHttp and Jackson.
- **Typed requests.** Every documented model parameter is a method on a builder, generated from the same spec as the [API docs](https://octoway.ai/docs). Required parameters are checked before any request is sent.
- **Async jobs made simple.** `run` submits and waits; failures and timeouts are typed exceptions.
- **Thread-safe.** Create one `Octoway` and share it.

> Status: pre-release. Until the first release install from source: `mvn install` in this directory.

## Install

```xml
<dependency>
  <groupId>ai.octoway</groupId>
  <artifactId>octoway-sdk</artifactId>
  <version>0.1.0</version>
</dependency>
```

Create an API key in the [console](https://octoway.ai) and expose it as `OCTOWAY_API_KEY` (or call `.apiKey(...)` on the builder).

## Quick start

```java
import ai.octoway.Octoway;
import ai.octoway.Params;
import com.fasterxml.jackson.databind.JsonNode;
import java.util.Arrays;

try (Octoway client = Octoway.create()) { // reads OCTOWAY_API_KEY
    JsonNode res = client.chat().completions().create(Params.of(
            "model", "claude-sonnet-5",
            "messages", Arrays.asList(Params.of("role", "user", "content", "Say hello in one sentence."))));
    System.out.println(res.get("choices").get(0).get("message").get("content").asText());
}
```

Chat responses are Jackson `JsonNode`s, so every field the gateway returns is available. `client.models().list()` is public and needs no key.

## Chat

```java
// Streaming: close the stream when you are done
try (EventStream stream = client.chat().completions().stream(Params.of(
        "model", "claude-sonnet-5",
        "messages", Arrays.asList(Params.of("role", "user", "content", "Count to five."))))) {
    for (JsonNode chunk : stream) {
        JsonNode delta = chunk.get("choices").get(0).get("delta").get("content");
        if (delta != null) System.out.print(delta.asText());
    }
}

// Anthropic protocol (works with any chat model) and OpenAI Responses
client.messages().create(Params.of("model", "claude-sonnet-5", "max_tokens", 256, "messages", messages));
client.responses().create(Params.of("model", "claude-sonnet-5", "input", "Hi"));
```

## Image, video, music, speech and media

Every capability is a method at `client.<category>().<model>().<capability>()`. Its request type is `<Category>Api.<Model><Capability>.Request`:

```java
import ai.octoway.api.VideoApi;

// Asynchronous: submit and wait
TaskResult video = client.video().kling().textToVideo().run(
        VideoApi.KlingTextToVideo.Request.builder()
                .model("kling-2.6")
                .prompt("A paper boat drifting down a rainy street, cinematic")
                .duration(5)
                .build());
System.out.println(video.getResultUrl());

// Or keep control of the task
Task task = client.video().kling().textToVideo().submit(request);
TaskResult result = task.waitFor(WaitOptions.create().onUpdate(r -> System.out.println(r.getStatus())));

// Continue later, even in another process
TaskStatus status = client.video().kling().textToVideo().task(task.getId()).get().getStatus();

// Synchronous: the result comes back in one request
JsonNode img = client.image().gptImage().syncCall().run(
        ImageApi.GptImageSyncCall.Request.builder().model("gpt-image-2").prompt("A red fox").build());

// Uploads (multipart)
client.image().gptImage().syncCallEdits().run(
        ImageApi.GptImageSyncCallEdits.Request.builder()
                .model("gpt-image-2")
                .prompt("Add a small hat")
                .image(Upload.ofFile(Paths.get("fox.png")))
                .build());
```

Builder notes:

- Integer, number and boolean parameters take primitives, so `.duration(5)` just works.
- A parameter the SDK does not know yet can be added with `.put("name", value)`.
- For a model with no generated method use the generic API: `client.tasks().submit("some-new-model", Params.of("prompt", "..."))`.

`TaskResult` has `getStatus()` (`PENDING`, `RUNNING`, `SUCCEEDED`, `FAILED`), `getResultUrl()`, `getResultUrls()`, `getProgress()`, `getErrorMessage()` and `getRaw()`. `waitFor(WaitOptions)` polls with a gentle back-off (3 s to 15 s) and gives up after 30 minutes; a timeout does not cancel the task.

## Errors

All exceptions extend `OctowayException` (unchecked). See [errors](../docs/errors.md) for the full list: `AuthenticationException` (401), `InsufficientCreditsException` (402), `PermissionDeniedException` (403), `NotFoundException` (404), `RateLimitException` (429, `getRetryAfter()`), `ModelOfflineException` (503 `model_temporarily_offline`), `ApiConnectionException`, `ApiTimeoutException`, `TaskFailedException` and `TaskTimeoutException`.

```java
try {
    client.video().kling().textToVideo().run(request);
} catch (InsufficientCreditsException e) {
    System.out.println("Top up your credits.");
} catch (TaskFailedException e) {
    System.out.println("Task " + e.getTaskId() + " failed: " + e.getMessage());
}
```

## Retries and timeouts

`maxRetries` (default 2) and `timeout` (default 10 minutes) can be set on the builder and overridden per call with `RequestOptions`.

- **GET requests** (queries, `models().list()`) are retried on network errors, 408, 429 and 5xx.
- **POST requests that create work** (chat, submitting a task, generating an image) are retried **only on 429**. After a timeout, a dropped connection or a 5xx the request may already have been processed and charged, so the SDK never re-sends it for you.
- `ModelOfflineException` (503) is never retried.

## Configuration

```java
Octoway client = Octoway.builder()
        .apiKey("...")                       // default: OCTOWAY_API_KEY
        .baseUrl("https://api.octoway.ai")   // default; also OCTOWAY_BASE_URL. A trailing /v1 is ignored
        .timeout(Duration.ofMinutes(10))
        .maxRetries(2)
        .httpClient(myOkHttpClient)          // proxy, TLS, interceptors (you close it yourself)
        .build();
```

## Development

The classes under `src/main/java/ai/octoway/api/` are generated from [`spec/openapi.json`](../spec/openapi.json). Regenerate them with `node ../scripts/gen/index.mjs java`; do not edit them by hand.

```bash
mvn test
```

## License

Not yet decided; see the repository root.
