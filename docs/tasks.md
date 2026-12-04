# Tasks

Image, video, music and FFmpeg jobs take seconds to minutes, so the API is asynchronous: you submit a job, receive a task id, and poll for the result. The SDKs wrap this in three levels.

| You want | Call |
| --- | --- |
| Submit and wait in one call | `run(...)` |
| Submit now, wait later (or elsewhere) | `submit(...)` → `task.wait()` |
| Resume a task you only have the id of | `capability.task(id)` or `client.tasks.task(model, id)` |

A few capabilities are **synchronous** (GPT-Image generation, Gemini image generation, text to speech): one request returns the result, `run` is a single call and there is nothing to poll. The [reference](reference/) marks each capability as synchronous or asynchronous.

## The result

`run` and `wait` return the same object in every language:

| Field | Meaning |
| --- | --- |
| status | `pending`, `running`, `succeeded` or `failed`. The channels use different words (`success`, `queued`, `PROCESSING`...); the SDKs normalize them. |
| result URL(s) | First result and the full list. A job can produce several files (images, songs). |
| progress | Whatever the channel reports, if anything (0-100 for most, 0-1 for a few). Do not use it to decide that a task is done; use status. |
| raw | The complete server response, for channel-specific data (Suno clips, FFmpeg probe data). |

## Waiting

Polling starts at 3 seconds and slows gradually to 15 seconds. The wait gives up after 30 minutes by default. All three are options on `wait` / `run`.

- A **timeout does not cancel the task.** It keeps running on the server and you can query it again with the same id.
- A **failed task** raises `TaskFailedError` / `TaskFailedException` and is refunded automatically. The error carries the task id and the reason.
- Use the progress callback (`onUpdate` / `on_update`) to drive a progress bar.

## Retries

Submitting a task creates work and may charge credits, so the SDKs are careful:

- **Submitting requests are retried only on 429** (rejected before processing). After a timeout, a dropped connection or a 5xx the job may already exist; the SDK does not re-send it. If you need at-least-once delivery, retry in your own code and de-duplicate by checking your recent tasks.
- **Queries (polling) are retried** on network errors, 408, 429 and 5xx. A model that is temporarily offline (503 `model_temporarily_offline`) is never retried; nothing is charged and no task is created.

## Webhooks

Several FFmpeg operations accept a `webhookUrl` and call it when the job ends. Polling still works for those jobs.
